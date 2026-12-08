# The OT Security Handbook

<p align="center">
  <a href="https://zerontek.com"><img src="assets/logos/zerontek.png" alt="ZeronTek logo" height="120"></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.youtube.com/@icsarabiapodcast"><img src="assets/logos/ics-arabia-podcast.png" alt="ICS Arabia Podcast logo" height="120"></a>
</p>

<p align="center"><b>A Free Educational Initiative by ZeronTek &amp; ICS Arabia Podcast</b></p>

**English** | [العربية](README.ar.md)

**المرجع الشامل لأمن الأنظمة الصناعية** — from foundational concepts and hands-on practice to professional development and interview preparation.

> A free, community-driven ICS/OT cybersecurity handbook and practical reference covering industrial architectures, protocols, security standards, open-source tools, threat detection, incident response, hands-on labs, and career development. Initially available in Arabic. A free educational initiative by ZeronTek & ICS Arabia Podcast.

**Learn. Practice. Defend. Grow.**

| | |
|---|---|
| Version | 1.2 (December 2026) |
| Author | Dr. Sulaiman Alhasawi |
| Initiative | ZeronTek & ICS Arabia Podcast |
| Language | Arabic (first edition) |
| Formats | PDF and editable Word (.docx) |
| Content licence | [CC BY-NC-SA 4.0](LICENSE.md) |

---

## Project overview

The OT Security Handbook started as an Arabic interview-preparation guide for industrial control system (ICS) and operational technology (OT) cybersecurity, and grew into a broader educational and technical reference. Interview preparation remains one of its goals, alongside learning the fundamentals, practising in labs, and defending industrial environments.

The central idea of the handbook: **an OT security professional does not only protect devices and networks, but a physical industrial process that directly affects people, the environment, production and essential services.**

## Our Commitment to Free Knowledge

The OT Security Handbook extends the mission of ICS Arabia Podcast, which has been dedicated to sharing free knowledge and professional expertise in industrial cybersecurity since 2019.

Through interviews, technical discussions, educational content, and conversations with international experts, ICS Arabia Podcast promotes accessible education and knowledge sharing across the ICS/OT cybersecurity community.

Together with ZeronTek's research and technical development efforts, this initiative provides a free, practical, and evolving educational reference for students, engineers, researchers, and cybersecurity professionals.

We believe that access to knowledge should not be limited by financial barriers.

| | Role |
|---|---|
| **Dr. Sulaiman Alhasawi** | Author & Researcher |
| **[ZeronTek](https://zerontek.com)** | Research & Technology |
| **[ICS Arabia Podcast](https://www.youtube.com/@icsarabiapodcast)** | Free Knowledge & Community Education |

The handbook is not marketing material for a training course or a commercial product. It is a free educational initiative that serves the technical community. Its principles are: free knowledge, accessible education, open-source first, community-driven development, knowledge sharing, Arabic technical content, practical learning and vendor neutrality. The joint identity does not change the authorship, copyright, intellectual property or licence of the handbook.

## Objectives

The handbook is organised around six themes:

1. **Learn**: core concepts (industrial environments, safety, the Purdue model, protocols, standards).
2. **Practice**: hands-on analysis with real tools on synthetic and public data, with measurable exercises.
3. **Defend**: segmentation, detection engineering, threats, incident response and forensics.
4. **Career**: role paths, certifications, interview questions, STAR stories, portfolio projects and a review plan.
5. **Open Source**: open-source tools, their licences and their limits.
6. **Contribute**: a structure that the community can improve over time.

## Target audience

- University and technical-college students
- Beginners in ICS/OT cybersecurity
- IT professionals moving into OT
- Control, automation and industrial network engineers
- SOC analysts and threat hunters
- Incident responders and digital forensics specialists
- Researchers and trainers
- Job applicants, and practitioners who want to review and extend their skills

## Available languages

| Language | Status |
|---|---|
| Arabic | Available (v1.2) |
| English | Not available. A possible future edition is listed in the [roadmap](ROADMAP.md). |

## Download

| File | Description |
|---|---|
| [OT-Security-Handbook-AR-v1.2.pdf](guides/ar/OT-Security-Handbook-AR-v1.2.pdf) | Arabic edition, PDF (searchable text) |
| [OT-Security-Handbook-AR-v1.2.docx](guides/ar/OT-Security-Handbook-AR-v1.2.docx) | Arabic edition, editable Word document |

## Handbook contents

| Chapter | Topic |
|---|---|
| Introduction | Philosophy, audience, principles, conventions, about the author |
| 1 | The industrial environment, IT vs OT, industrial safety (BPCS, SIS, SIF, SIL) |
| 2 | The Purdue model as a reference model, the Industrial DMZ, zones and conduits |
| 3 | Industrial protocols with real Wireshark screenshots and a worked baseline example |
| 4 | Securing industrial networks: inventory, exposure, segmentation, detection engineering |
| 5 | Practical scenarios and OT digital forensics |
| 6 | Hands-on training: LabShock (optional) and open-source alternatives, with a 9-phase case study |
| 7 | Standards and frameworks: IEC 62443, NIST SP 800-82, NIST CSF, MITRE ATT&CK for ICS |
| 8 | Threats and case studies (technical focus) |
| 9 | Mike Holcomb's nine interview questions, with answers written by the handbook author |
| 10 | Additional technical interview questions |
| 11 | Role paths, certifications, open-source tools and learning paths |
| 12 | STAR method and ten portfolio projects |
| 13 | Final review: 14-day plan, mock interviews, readiness self-assessment, glossary |
| Appendix A | Reference answers to the review questions |
| Appendix B | Learning resources and official links |

## Practical resources

| Folder | Contents |
|---|---|
| [`pcaps/`](pcaps/README.md) | Three **synthetic** captures (Modbus/TCP water plant, IEC 60870-5-104, MQTT), with documentation |
| [`detection-rules/`](detection-rules/README.md) | Educational Suricata rules and their actual test results |
| [`scripts/`](scripts/README.md) | The generator that reproduces the synthetic captures byte for byte |
| [`labs/`](labs/README.md) | How to run the handbook exercises with open-source tools or LabShock |
| [`templates/`](templates/) | Asset inventory, baseline, incident report and assessment report templates |
| [`diagrams/`](diagrams/) | Original diagrams used in the handbook |
| [`resources/`](resources/) | Open-source tool list with verified licences, and official links |
| [`assets/covers/`](assets/covers/) | Cover, social media images and QR code |
| [`assets/logos/`](assets/logos/) | Official ZeronTek and ICS Arabia Podcast logos (not covered by the content licence) |

All captures in this repository are **synthetic**. They are not recordings from a real plant or from LabShock.

## Repository structure

```text
ot-security-handbook/
├── README.md / README.ar.md
├── LICENSE.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── ROADMAP.md
├── THIRD-PARTY-NOTICES.md
├── RELEASE-NOTES-v1.2.md
├── guides/ar/            # PDF and Word editions
├── labs/                 # lab guide
├── pcaps/synthetic/      # synthetic PCAPs
├── detection-rules/suricata/   # rules, minimal config, test results
├── scripts/              # generator + requirements
├── diagrams/             # original diagrams (PNG)
├── templates/            # report and inventory templates
├── resources/            # tool licences and links
└── assets/
    ├── covers/           # cover, social images, QR code
    └── logos/            # ZeronTek and ICS Arabia Podcast logos
```

## Getting started

1. Download the PDF or Word edition from [`guides/ar/`](guides/ar/).
2. Read chapters 1 to 3, then open the synthetic Modbus capture in Wireshark and follow section 3.12.
3. Reproduce the detection results:

```bash
pip install -r scripts/requirements.txt
python3 scripts/gen_synthetic.py pcaps/regenerated      # optional: rebuild the captures
suricata -r pcaps/synthetic/water_plant_modbus_synthetic.pcap \
  -S detection-rules/suricata/ot-modbus.rules -l /tmp/out -k none \
  --set app-layer.protocols.modbus.enabled=yes
cat /tmp/out/fast.log    # expected: 6 alerts, see detection-rules/README.md
```

## Open-source first

The handbook aims to let learners apply as much of the material as possible without buying commercial security products or costly subscriptions. It is also **vendor-neutral** (industrial vendors are named only where explanation requires it), **politically neutral** (case studies focus on techniques, evidence, detection, protection and process impact), **safety first**, **community-oriented** and **free**. Open-source tools are listed with their licences and limitations in [`resources/open-source-tools.md`](resources/open-source-tools.md). A set of open-source tools does not automatically provide everything an integrated commercial platform offers.

## Safety and ethics

- Run all offensive experiments and active tests only in isolated labs that you own or in environments where you have written authorisation.
- The handbook is for education, research and defence.
- Real industrial systems can affect human life, the environment and property. The safety of the process takes priority in every testing and response decision.
- Do not use the files, tools or rules in this repository to test real infrastructure without authorisation.

## About the author

**Dr. Sulaiman Alhasawi** is an ICS/OT cybersecurity researcher, consultant and trainer. He holds a PhD in Computer Science from Liverpool John Moores University (UK) and has more than 25 years of experience in IT and cybersecurity, including more than 14 years in ICS/OT cybersecurity. He founded ZeronTek and the ICSRank project, hosts ICS Arabia Podcast, and co-authored the Arabic book *Digital Protection for Industrial Systems* (الحماية الرقمية للأنظمة الصناعية, Dar Qurtas, Kuwait, 2025). This handbook is a separate free project, not an electronic copy of that book.

## Official links

| | |
|---|---|
| Repository | https://github.com/selmux/ot-security-handbook |
| Website | https://zerontek.com |
| GitHub | https://github.com/selmux |
| ICSRank | https://www.icsrank.com/ |
| ICS Arabia Podcast | https://www.youtube.com/@icsarabiapodcast |
| Training | https://zerontek.com/zt/training-2 |
| Contact | alhasawi@gmail.com |

## License

The original educational content is licensed under **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**. See [LICENSE.md](LICENSE.md). The handbook is free to access, but it is not "open-source software". A separate licence for code, rules and technical files has not been chosen yet. Third-party material keeps its own licence; see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md). The ZeronTek and ICS Arabia Podcast logos and names are not covered by the content licence.

© 2026 Dr. Sulaiman Alhasawi — ZeronTek.

## Contributing

Corrections, improvements, licensed educational PCAPs, detection rules, labs, references, translation and case-study suggestions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Never submit sensitive data or files taken from industrial facilities without authorisation.
