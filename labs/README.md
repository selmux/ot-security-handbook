# Labs

This folder explains how to run the hands-on part of the handbook (chapter 6, "Hands-on training", and the case study in section 6.5) with what is available today.

## Options

| Option | What you get | Cost | Notes |
|---|---|---|---|
| **A. Synthetic captures in this repository** | Real tool output on a scripted water-plant scenario, an IEC 104 session and an MQTT session | Free | Start here. See [`pcaps/README.md`](../pcaps/README.md) and [`detection-rules/README.md`](../detection-rules/README.md). |
| **B. Open-source lab** | An interactive environment you build yourself | Free (your own hardware or VMs) | OpenPLC (Runtime GPL-3.0, Editor GPL-2.0), GRFICSv2 (GPL-3.0), PyModbus (BSD-3-Clause), Node-RED (Apache-2.0) and Eclipse Mosquitto (EPL-2.0/EDL-1.0) for IIoT, Conpot (GPL-2.0). See [`resources/open-source-tools.md`](../resources/open-source-tools.md). |
| **C. LabShock (optional)** | Ready-made scenarios and guidance | A free plan and paid plans | An independent platform (https://labshocksecurity.com/), not fully open source, and not part of this project. Check its current labs and plans on its website. |

## Mapping to the handbook exercises (section 6.4)

| Exercise | Option A | Option B | Option C |
|---|---|---|---|
| 1 Understand the process | Read the scenario in `pcaps/README.md` | OpenPLC program + simple HMI, or GRFICS | A LabShock lab, for example Eastwater |
| 2–3 Asset inventory and Purdue map | Build the table from the capture | Docker/VM inventory | Lab inventory |
| 4 Passive vs active discovery | Passive only | Passive and (in the lab only) active | Passive and (in the lab only) active |
| 5–6 Capture and baseline | Section 3.12 steps | Capture on the lab bridge | Capture inside the lab |
| 7–8 Detect anomalies, test rules | Suricata rules in this repo | Suricata/Zeek on your lab traffic | Lab monitoring variants |
| 9 Threat hunting | Hypothesis on the Modbus capture | Your lab | Your lab |
| 10–12 Response, impact, report | Treat the 10.10.20.66 session as an incident | Your lab | Your lab |

## Rules for every lab

- Isolate the lab from any production or corporate network.
- Run offensive actions only inside your lab, never against systems you do not own or are not authorised in writing to test.
- Do not replay the synthetic captures onto a real network.
- Document what you actually observed. Do not present synthetic or lab results as real-world findings.

## Deferred

LabShock screenshots, captures, logs and dashboards, and a Zeek-based lab, are deferred to future releases; see [ROADMAP.md](../ROADMAP.md).
