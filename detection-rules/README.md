# Detection rules

Educational Suricata rules for the synthetic water-plant capture. They are examples for learning detection engineering, not production rules.

Files:

| File | Purpose |
|---|---|
| `suricata/ot-modbus.rules` | Four rules (SIDs 1900001–1900004) |
| `suricata/suricata-minimal.yaml` | Minimal configuration used for the test (Modbus parser enabled, `fast.log` and EVE alerts) |
| `suricata/test-results/fast.log` | Actual alerts from the test run |
| `suricata/test-results/eve.json` | Actual EVE JSON alerts from the test run |

## Common information

| Item | Value |
|---|---|
| Supported protocol | Modbus/TCP (port 502); rule 1900004 is plain TCP |
| Required software | Suricata 7.x with the Modbus application-layer parser enabled (tested with **Suricata 7.0.3**) |
| Rule version | `rev:1` for all rules |
| SID range | 1900001–1900004, inside the 1000000–1999999 range commonly reserved for local rules (in handbook v1.1 they were 9100001–9100004) |
| Test PCAP | `pcaps/synthetic/water_plant_modbus_synthetic.pcap` |

## Rules

| SID | Purpose | Logic |
|---|---|---|
| 1900001 | Modbus write from a host that is not on the allowlist (HMI 10.10.20.10, EWS 10.10.20.30) to the dosing PLC | `modbus: access write` from `![allowlist]` |
| 1900002 | Any Write Single Register (FC6) to the dosing PLC, to be checked against approved changes | `modbus: function 6` from any source |
| 1900003 | Read Device Identification (FC43/MEI 14) from a non-allowlisted host (reconnaissance) | `modbus: function 43` from `![allowlist]` |
| 1900004 | New TCP session to the dosing PLC from an unexpected host | `flags:S` to port 502 from `![allowlist]` |

## How to reproduce

```bash
# with the system configuration
suricata -r pcaps/synthetic/water_plant_modbus_synthetic.pcap \
  -S detection-rules/suricata/ot-modbus.rules -l /tmp/out -k none \
  --set app-layer.protocols.modbus.enabled=yes

# or with the minimal configuration (run from detection-rules/suricata/)
suricata -c suricata-minimal.yaml -r ../../pcaps/synthetic/water_plant_modbus_synthetic.pcap -l /tmp/out -k none
```

Timestamps in `fast.log` follow the time zone of the machine. The stored results were produced with `TZ=Asia/Kuwait` (UTC+3), the same as the handbook; the capture starts at 2026-01-01 08:00:00 UTC.

## Expected alerts

Six alerts: one for the legitimate operator write (rule 1900002), and five for the anomalous session from 10.10.20.66 (1900004, 1900003, 1900001, 1900002, 1900001).

## Actual test results

Tested on 2026-12-08 with Suricata 7.0.3, with both commands above. Both produced **6 alerts**, matching the expected list:

| Time (UTC+3) | SID | Source → destination | Meaning |
|---|---|---|---|
| 11:04:01.404397 | 1900002 | 10.10.20.10 → 10.10.10.11:502 | Legitimate operator setpoint change (**false positive** from an operational point of view) |
| 11:07:01.200000 | 1900004 | 10.10.20.66 → 10.10.10.11:502 | New session from unknown host |
| 11:07:01.254300 | 1900003 | 10.10.20.66 → 10.10.10.11:502 | Device identification read |
| 11:07:05.704300 | 1900001 | 10.10.20.66 → 10.10.10.11:502 | Write from non-allowlisted host (FC6, value 900) |
| 11:07:05.704300 | 1900002 | 10.10.20.66 → 10.10.10.11:502 | FC6 write |
| 11:07:07.904300 | 1900001 | 10.10.20.66 → 10.10.10.11:502 | Write from non-allowlisted host (FC16) |

## Known limitations

- **Value checks are not in the rules.** In our tests the Suricata Modbus `value`/address keyword did not match on this capture with Suricata 7.0.3, so the check "setpoint outside 1.0–2.5 mg/L" is done outside the IDS (see handbook section 4.16 for illustrative logic).
- Addresses and the allowlist are hard-coded for the scenario.
- Rule 1900004 matches only SYN packets; a session already established before the sensor started would not trigger it.

## False positive and false negative considerations

- **False positives:** 1900002 alerts on every FC6 write, including approved operator changes. Correlate with change tickets or restrict it to non-allowlisted sources once the baseline is known.
- **False negatives:** a compromised allowlisted host (for example the HMI) writing a dangerous value triggers only 1900002 and no allowlist-based rule. Writes through other functions (FC16) are not caught by 1900002. Traffic that does not cross the sensor's capture point is not seen at all.

## Safety

Test rules on recorded traffic or in a lab first. Do not deploy IPS (blocking) mode inside control loops; an incorrect block can stop a legitimate operational command.
