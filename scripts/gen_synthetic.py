#!/usr/bin/env python3
# OT Security Handbook (v1.2) - synthetic PCAP generator
# Copyright (c) 2026 Dr. Sulaiman Alhasawi - ZeronTek
# Licence for this script: to be confirmed by the author (see LICENSE.md, "Code and technical files").
#
# Usage:  python3 gen_synthetic.py  [output_dir]
# Writes three SYNTHETIC captures (not recordings of any real plant or of LabShock).
"""Generate SYNTHETIC educational PCAPs (clearly labelled as simulated in the guide).
1) water_plant_modbus_synthetic.pcap  - HMI polling + legit operator write + anomalous writes from unknown host
2) iec104_synthetic.pcap              - SCADA master <-> RTU: STARTDT, GI, measurements, single command
3) mqtt_synthetic.pcap                - edge gateway publishing telemetry, broker, rogue wildcard subscriber
"""
import os, struct, random, sys
from scapy.all import Ether, IP, TCP, Raw, wrpcap, Dot1Q

random.seed(7)
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(OUT, exist_ok=True)
T0 = 1767254400.0  # 2026-01-01 08:00:00 UTC (fixed, synthetic)


class Flow:
    def __init__(self, cip, sip, cport, sport, cmac, smac, t):
        self.c, self.s = (cip, cport, cmac), (sip, sport, smac)
        self.cseq, self.sseq = random.randint(1000, 9_000_000), random.randint(1000, 9_000_000)
        self.pkts = []
        self.t = t
        self._add(self.c, self.s, 'S', b'', self.cseq, 0); self.cseq += 1
        self._add(self.s, self.c, 'SA', b'', self.sseq, self.cseq, dt=0.0004); self.sseq += 1
        self._add(self.c, self.s, 'A', b'', self.cseq, self.sseq, dt=0.0002)

    def _add(self, a, b, flags, payload, seq, ack, dt=0.0):
        self.t += dt
        p = Ether(src=a[2], dst=b[2]) / IP(src=a[0], dst=b[0], ttl=64) / TCP(sport=a[1], dport=b[1], flags=flags, seq=seq, ack=ack, window=8192)
        if payload:
            p = p / Raw(payload)
        p.time = self.t
        self.pkts.append(p)

    def req(self, payload, t=None, rtt=0.004):
        if t is not None:
            self.t = t
        self._add(self.c, self.s, 'PA', payload, self.cseq, self.sseq); self.cseq += len(payload)
        return rtt

    def resp(self, payload, dt=0.004):
        self._add(self.s, self.c, 'PA', payload, self.sseq, self.cseq, dt=dt); self.sseq += len(payload)
        self._add(self.c, self.s, 'A', b'', self.cseq, self.sseq, dt=0.0003)

    def close(self):
        self._add(self.c, self.s, 'FA', b'', self.cseq, self.sseq, dt=0.01); self.cseq += 1
        self._add(self.s, self.c, 'FA', b'', self.sseq, self.cseq, dt=0.0004); self.sseq += 1
        self._add(self.c, self.s, 'A', b'', self.cseq, self.sseq, dt=0.0002)


def mbap(tid, unit, pdu):
    return struct.pack('>HHHB', tid, 0, len(pdu) + 1, unit) + pdu


# ---------------- 1) Water plant Modbus ----------------
HMI = ('10.10.20.10', '00:1b:1b:aa:20:10')     # SCADA/HMI server (Level 2)
EWS = ('10.10.20.30', '00:1b:1b:aa:20:30')     # engineering workstation
PLC = ('10.10.10.11', '00:0e:8c:10:10:11')     # chemical dosing PLC (Level 1)
ROGUE = ('10.10.20.66', '00:50:56:66:66:66')   # unknown host
pkts = []
regs = [182, 0, 180, 5, 2, 14, 0, 0, 0, 0]  # HR0 chlorine ppm*100 (1.82), HR2 dosing setpoint (1.80 ppm * 100)
f = Flow(HMI[0], PLC[0], 49152, 502, HMI[1], PLC[1], T0)
tid = 0
for sec in range(0, 600):
    t = T0 + 1 + sec * 1.0 + random.uniform(-0.01, 0.01)
    tid = (tid + 1) % 65536
    f.req(mbap(tid, 1, struct.pack('>BHH', 3, 0, 10)), t=t)
    regs[0] = max(150, min(210, regs[0] + random.choice([-1, 0, 0, 1])))
    f.resp(mbap(tid, 1, struct.pack('>BB', 3, 20) + b''.join(struct.pack('>H', r) for r in regs)), dt=random.uniform(0.003, 0.006))
    if sec == 240:  # legitimate operator setpoint change 1.80 -> 1.85 ppm
        tid = (tid + 1) % 65536
        f.req(mbap(tid, 1, struct.pack('>BHH', 6, 2, 185)), t=t + 0.4)
        f.resp(mbap(tid, 1, struct.pack('>BHH', 6, 2, 185)))
        regs[2] = 185
pkts += f.pkts
# anomaly: rogue host at sec ~420: device id read, then write setpoint 900 (9.00 ppm) and write multiple
r = Flow(ROGUE[0], PLC[0], 51515, 502, ROGUE[1], PLC[1], T0 + 421.2)
r.req(mbap(1, 1, bytes([0x2B, 0x0E, 0x01, 0x00])), t=T0 + 421.25)
r.resp(mbap(1, 1, bytes([0x2B, 0x0E, 0x01, 0x01, 0x00, 0x00, 0x03]) + b'\x00\x0aDemoVendor' + b'\x01\x06PLC-CH' + b'\x02\x05V2.10'))
r.req(mbap(2, 1, struct.pack('>BHH', 3, 0, 10)), t=T0 + 423.0)
r.resp(mbap(2, 1, struct.pack('>BB', 3, 20) + b''.join(struct.pack('>H', x) for x in regs)))
r.req(mbap(3, 1, struct.pack('>BHH', 6, 2, 900)), t=T0 + 425.7)
r.resp(mbap(3, 1, struct.pack('>BHH', 6, 2, 900)))
r.req(mbap(4, 1, struct.pack('>BHHB', 16, 3, 2, 4) + struct.pack('>HH', 99, 1)), t=T0 + 427.9)
r.resp(mbap(4, 1, struct.pack('>BHH', 16, 3, 2)))
r.close()
pkts += r.pkts
pkts.sort(key=lambda p: p.time)
wrpcap(os.path.join(OUT, 'water_plant_modbus_synthetic.pcap'), pkts)

# ---------------- 2) IEC 60870-5-104 ----------------
MASTER = ('10.20.0.10', '00:1b:1b:bb:00:10'); RTU = ('10.20.5.21', '00:1b:1b:bb:05:21')
def apci_u(code):
    return bytes([0x68, 4, code, 0, 0, 0])
def apci_i(ns, nr, asdu):
    return bytes([0x68, len(asdu) + 4]) + struct.pack('<HH', ns << 1, nr << 1) + asdu
def asdu(typeid, sq_num, cot, ca, ioa_payloads):
    b = bytes([typeid, sq_num, cot, 0]) + struct.pack('<H', ca)
    for ioa, payload in ioa_payloads:
        b += struct.pack('<I', ioa)[:3] + payload
    return b
f = Flow(MASTER[0], RTU[0], 50010, 2404, MASTER[1], RTU[1], T0)
f.req(apci_u(0x07), t=T0 + 0.1); f.resp(apci_u(0x0B))                      # STARTDT act/con
ns_m = nr_m = 0; ns_r = 0
f.req(apci_i(ns_m, ns_r, asdu(100, 1, 6, 1, [(0, b'\x14')])), t=T0 + 0.3); ns_m += 1   # C_IC_NA_1 GI act
f.resp(apci_i(ns_r, ns_m, asdu(100, 1, 7, 1, [(0, b'\x14')]))); ns_r += 1                 # act con
f.resp(apci_i(ns_r, ns_m, asdu(1, 2, 20, 1, [(1001, b'\x01'), (1002, b'\x00')]))); ns_r += 1  # M_SP_NA_1 breaker states (inrogen)
f.resp(apci_i(ns_r, ns_m, asdu(13, 1, 20, 1, [(2001, struct.pack('<f', 11.02) + b'\x00')]))); ns_r += 1  # M_ME_NC_1 kV
f.resp(apci_i(ns_r, ns_m, asdu(100, 1, 10, 1, [(0, b'\x14')]))); ns_r += 1                # act term
for k in range(1, 30):
    tt = T0 + 0.3 + k * 2.0
    f.req(b'', t=tt) if False else None
    f.t = tt
    f.resp(apci_i(ns_r, ns_m, asdu(13, 1, 3, 1, [(2001, struct.pack('<f', 11.0 + random.uniform(-0.05, 0.05)) + b'\x00')])), dt=0); ns_r += 1  # spontaneous
    if k % 5 == 0:
        f.req(struct.pack('<BBHH', 0x68, 4, 0x01, ns_r << 1), t=tt + 0.1)  # S-frame ack
f.req(apci_i(ns_m, ns_r, asdu(45, 1, 6, 1, [(1001, b'\x80')])), t=T0 + 61.0); ns_m += 1   # C_SC_NA_1 select OFF breaker
f.resp(apci_i(ns_r, ns_m, asdu(45, 1, 7, 1, [(1001, b'\x80')]))); ns_r += 1
f.req(apci_i(ns_m, ns_r, asdu(45, 1, 6, 1, [(1001, b'\x00')])), t=T0 + 61.4); ns_m += 1   # execute OFF
f.resp(apci_i(ns_r, ns_m, asdu(45, 1, 7, 1, [(1001, b'\x00')]))); ns_r += 1
f.resp(apci_i(ns_r, ns_m, asdu(1, 1, 3, 1, [(1001, b'\x00')]))); ns_r += 1                # breaker now open
f.req(apci_u(0x43), t=T0 + 80); f.resp(apci_u(0x83))                                       # TESTFR
wrpcap(os.path.join(OUT, 'iec104_synthetic.pcap'), f.pkts)

# ---------------- 3) MQTT ----------------
def mqtt_str(s):
    b = s.encode(); return struct.pack('>H', len(b)) + b
def mqtt_pkt(t, flags, body):
    ln = len(body); rl = b''
    while True:
        d = ln % 128; ln //= 128
        rl += bytes([d | (0x80 if ln else 0)])
        if not ln:
            break
    return bytes([(t << 4) | flags]) + rl + body
BROKER = ('10.30.3.5', '00:1b:1b:cc:03:05'); GW = ('10.30.1.20', '00:1b:1b:cc:01:20'); SUB = ('10.30.4.99', '00:50:56:99:99:99')
g = Flow(GW[0], BROKER[0], 40001, 1883, GW[1], BROKER[1], T0)
g.req(mqtt_pkt(1, 0, mqtt_str('MQTT') + b'\x04\xc2\x00\x3c' + mqtt_str('edge-gw-01') + mqtt_str('gw01') + mqtt_str('S3cret!')), t=T0 + 0.1)
g.resp(mqtt_pkt(2, 0, b'\x00\x00'))
for k in range(20):
    payload = ('{"tank1_level_m": %.2f, "pump1_run": %s}' % (3.2 + random.uniform(-0.05, 0.05), 'true' if k % 7 else 'false')).encode()
    g.req(mqtt_pkt(3, 0, mqtt_str('plant/water/tank1/telemetry') + payload), t=T0 + 1 + k * 5)
s = Flow(SUB[0], BROKER[0], 52222, 1883, SUB[1], BROKER[1], T0 + 33)
s.req(mqtt_pkt(1, 0, mqtt_str('MQTT') + b'\x04\x02\x00\x3c' + mqtt_str('probe-7731')), t=T0 + 33.1)   # no username/password
s.resp(mqtt_pkt(2, 0, b'\x00\x00'))
s.req(mqtt_pkt(8, 2, b'\x00\x01' + mqtt_str('#') + b'\x00'), t=T0 + 33.4)                           # SUBSCRIBE '#'
s.resp(mqtt_pkt(9, 0, b'\x00\x01\x00'))
s.req(mqtt_pkt(3, 0, mqtt_str('plant/water/pump1/cmd') + b'{"run": false}'), t=T0 + 71.0)            # rogue publish to command topic
wrpcap(os.path.join(OUT, 'mqtt_synthetic.pcap'), sorted(g.pkts + s.pkts, key=lambda p: p.time))

print('wrote 3 synthetic captures to', os.path.abspath(OUT))
