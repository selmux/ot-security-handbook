# Contributing

Thank you for considering a contribution. The OT Security Handbook welcomes community contributions. The project is new, so expect the process below to evolve.

## What you can contribute

| Type | How |
|---|---|
| Scientific or technical corrections | Open an issue that names the chapter and section, quotes the passage briefly, explains the error, and links an authoritative source. |
| Suggested improvements | Open an issue describing the improvement and who benefits. |
| Educational PCAP files | Open a pull request that adds the file under `pcaps/` together with its documentation (see below). |
| Detection rules | Add rules under `detection-rules/` with a test PCAP and the **actual** results of your test run. |
| Labs | Describe the lab, required tools, setup steps and expected learning outcomes under `labs/`. |
| References | Propose sources with full citation and the date you accessed them. Prefer official, governmental and academic sources. |
| Translation | Improve the Arabic text or propose a translation into another language (open an issue first so the work can be coordinated). |
| Case studies | Propose a case with technical sources; focus on techniques, evidence, detection, protection and process impact. |

## Requirements for every contribution

1. **No sensitive data.** Never submit captures, logs, screenshots, configurations or documents taken from an industrial facility, a company or any third-party network without written authorisation, even if anonymised.
2. **Label synthetic material.** Synthetic or lab data must be described as synthetic or lab data. Do not call it a "real-world capture".
3. **Licences.** Only submit material you have the right to share. State the licence of any third-party file and its source.
4. **Test what you claim.** Rules, scripts and expected findings must be backed by a test you actually ran; state tool versions.
5. **Neutrality.** Keep the content vendor-neutral and politically neutral. Do not add marketing for products or services.
6. **Safety.** Contributions must not encourage testing systems without authorisation. Offensive techniques must be framed for isolated labs.

## Documentation required for a PCAP

Filename; protocol; source; licence; synthetic or real capture; scenario; learning objectives; required tools; analysis instructions; expected findings; observed findings (if tested); known limitations; related handbook section.

## Documentation required for a rule

Purpose; supported protocol; required software and version; rule version (`rev`); SID (use the local range 1000000–1999999); test PCAP; expected alerts; actual test results; known limitations; false positive considerations.

## Licence of contributions

By contributing text, diagrams or templates you agree that your contribution is published under CC BY-NC-SA 4.0, like the rest of the content. The licence for code and rules has not yet been decided by the author (see [LICENSE.md](LICENSE.md)); contributions of code will follow that decision.

## Contact

Open an issue in this repository, or write to alhasawi@gmail.com.
