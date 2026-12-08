# Open-source and free tools for OT security learning

Licences were read from the licence file in each project's official repository on **2026-12-08** (shallow clone of the default branch). "Last commit" is the date of the latest commit on that branch at the time of the check, to show the project is maintained. Licences can change; check again before use.

**Categories used:** *Open source* = an OSI-approved licence. *Source-available* = code published under a licence that is not OSI-approved. *Community edition* = a free edition of a product that also has a commercial edition. Being free does not make a tool open source.

| Domain | Tool | Official repository | Licence (as read) | Category | Last commit |
|---|---|---|---|---|---|
| Packet analysis | Wireshark / TShark | https://github.com/wireshark/wireshark | GPL-2.0 | Open source | 2026-12-07 |
| Packet analysis | tcpdump | https://github.com/the-tcpdump-group/tcpdump | BSD | Open source | 2026-12-05 |
| Network security monitoring | Zeek | https://github.com/zeek/zeek | BSD-style | Open source | 2026-12-08 |
| Network security monitoring | Malcolm (CISA) | https://github.com/cisagov/Malcolm | Apache-2.0 (bundled components keep their own licences) | Open source | 2026-12-04 |
| Packet storage / search | Arkime | https://github.com/arkime/arkime | Apache-2.0 | Open source | 2026-12-07 |
| IDS | Suricata | https://github.com/OISF/suricata | GPL-2.0 | Open source | 2026-12-07 |
| IDS | Snort 3 | https://github.com/snort3/snort3 | GPL-2.0 (rule sets have separate licences) | Open source | 2026-12-01 |
| Security monitoring platform | Security Onion | https://github.com/Security-Onion-Solutions/securityonion | Elastic License 2.0 | Source-available, free; not OSI open source | 2026-11-02 |
| SIEM / log analysis | Wazuh | https://github.com/wazuh/wazuh | GPL and AGPL-3.0 for different parts (see its LICENSE) | Open source | 2026-12-04 |
| SIEM / log analysis | OpenSearch | https://github.com/opensearch-project/OpenSearch | Apache-2.0 | Open source | 2026-12-08 |
| Endpoint visibility / DFIR | Velociraptor | https://github.com/Velocidex/velociraptor | AGPL-3.0 | Open source | 2026-12-07 |
| Endpoint visibility | osquery | https://github.com/osquery/osquery | Apache-2.0 or GPL-2.0 (dual) | Open source | 2026-12-02 |
| Digital forensics | Autopsy | https://github.com/sleuthkit/autopsy | Apache-2.0 | Open source | 2026-05-04 |
| Memory forensics | Volatility 3 | https://github.com/volatilityfoundation/volatility3 | Volatility Software License 1.0 | Source-available (custom licence) | 2026-12-07 |
| Vulnerability assessment | Greenbone Community Edition (gvmd, openvas-scanner) | https://github.com/greenbone/gvmd | AGPL-3.0 (gvmd), GPL-2.0 (openvas-scanner) | Community edition, open source | 2026-12-07 |
| Network discovery | Nmap | https://github.com/nmap/nmap | Nmap Public Source License 0.95 | Source-available (not OSI-approved), free to use | 2026-12-06 |
| Threat intelligence | MISP | https://github.com/MISP/MISP | AGPL-3.0 | Open source | 2026-12-07 |
| Threat intelligence | OpenCTI | https://github.com/OpenCTI-Platform/opencti | Apache-2.0 for the Community Edition; Enterprise Edition under a separate licence | Community edition, open source | 2026-12-08 |
| Incident management | DFIR-IRIS | https://github.com/dfir-iris/iris-web | LGPL-3.0 | Open source | 2026-09-23 |
| Industrial simulation | OpenPLC Runtime v3 | https://github.com/thiagoralves/OpenPLC_v3 | GPL-3.0 | Open source | 2026-04-04 |
| Industrial simulation | GRFICSv2 | https://github.com/Fortiphyd/GRFICSv2 | GPL-3.0 | Open source | 2025-10-29 |
| PLC engineering | OpenPLC Editor | https://github.com/thiagoralves/OpenPLC_Editor | GPL-2.0 | Open source | 2025-11-06 |
| Modbus testing | PyModbus | https://github.com/pymodbus-dev/pymodbus | BSD-3-Clause | Open source | 2026-12-07 |
| Packet generation | Scapy | https://github.com/secdev/scapy | GPL-2.0 | Open source | 2026-12-07 |
| Reverse engineering | Ghidra | https://github.com/NationalSecurityAgency/ghidra | Apache-2.0 | Open source | 2026-12-07 |
| Firmware analysis | Binwalk | https://github.com/ReFirmLabs/binwalk | MIT | Open source | 2026-08-11 |
| Industrial visualisation | Node-RED | https://github.com/node-red/node-red | Apache-2.0 | Open source | 2026-12-07 |
| MQTT | Eclipse Mosquitto | https://github.com/eclipse-mosquitto/mosquitto | EPL-2.0 or EDL-1.0 | Open source | 2026-12-04 |
| OPC UA | open62541 | https://github.com/open62541/open62541 | MPL-2.0 | Open source | 2026-12-07 |
| Industrial honeypot | Conpot | https://github.com/mushorg/conpot | GPL-2.0 | Open source | 2026-12-04 |

## Limits of open-source tooling

- These tools are a starting point, not functional equivalents of an integrated commercial OT security platform. You do not automatically get a curated knowledge base of industrial devices and firmware, vulnerability matching against that inventory, a single console, or guaranteed support.
- Running them needs servers and storage, regular updates of rules and parsers, performance tuning, integration work and the skills to maintain them.
- Some licences (for example AGPL-3.0) add obligations when you offer the software as a service to others; check with your legal team before using any tool at work.
- Active tools (Nmap, Greenbone) must not be pointed at OT networks without authorisation, a risk assessment and coordination with operations.
