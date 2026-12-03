# Sources and claim ledger — classical–quantum workflow

- Primary category / established track: `Frontier technology / The Horizon`
- Topic: `Quantum systems`
- Reading layers: [Visual brief](brief.md) · [Full guide](index.html)
- Edition title: `Why does a quantum computer still need a classical computer?`
- Reporting as of (America/Chicago): `2026-12-03`
- Last fact checked: `2026-12-03`

| Claim or section | Status (confirmed/prototype/inference/foundation) | Primary source URL | Source publication/update date | Access date | Notes, competing evidence and uncertainty |
| --- | --- | --- | --- | --- | --- |
| Quantum computers are expected to work with rather than replace classical computers; measurement extracts limited classical information from a quantum state. | Foundation and current maturity context | https://www.nist.gov/quantum-information-science/quantum-computing-explained | Created 2025-03-18; updated 2026-05-28 | 2026-12-03 | NIST also says current systems are rudimentary and error-prone and that some claimed advantages were later matched or exceeded classically. |
| A common workflow maps a problem, optimizes for target hardware, executes on the QPU, and post-processes results. | Confirmed vendor workflow | https://quantum.cloud.ibm.com/docs/en/guides/intro-to-patterns | Undated live documentation | 2026-12-03 | IBM's named stages describe its Qiskit pattern. Other platforms may divide or name stages differently. |
| Classical stages can send QPU jobs and post-process outputs; quantum execution can return per-shot bit strings or expectation values. | Confirmed vendor workflow | https://quantum.cloud.ibm.com/docs/en/managed-workflows/manage-quantum-classical-workflows | Undated live documentation | 2026-12-03 | The brief uses bit strings for one invented example and does not imply every quantum job returns the same output type. |
| Classical processors send instructions, capture measurements, and can use results to choose later instructions in hybrid algorithms. | Confirmed vendor explanation | https://learn.microsoft.com/en-us/azure/quantum/hybrid-computing-concepts | Updated 2024-09-16 | 2026-12-03 | The page describes several hybrid architectures. Physical placement and latency differ by system. |
| Quantum hardware needs classical control and readout electronics; superconducting systems may connect room-temperature electronics to cryogenic qubits. | Confirmed metrology and hardware context | https://www.nist.gov/programs-projects/flux-quantum-electronics | Created 2016-01-13; updated 2026-05-04 | 2026-12-03 | This is one hardware family, not a universal physical layout for trapped ions, photons, neutral atoms, or other qubit types. |
| The 1,000-shot parameter comparison and all worksheet tasks. | Invented example | n/a | 2026-12-03 | 2026-12-03 | Teaches task boundaries only. It contains no measured performance, accuracy, speedup, or hardware result. |

## Artifacts and validation

- Visual: `assets/classical-quantum-loop.svg`; original conceptual workflow, not a physical wiring diagram or measured benchmark.
- Practice: `hybrid-job-map.md`; paper-only. Success is assigning tasks, closing the feedback loop, and adding an evidence gate before any advantage claim.
- Review: pre-draft and exact-final sequential review across facts, domain, teaching, accessibility/design, and safety/minimalism.
- Checks actually run: recorded in the pull request after exact-file link, SVG/XML, markup, word-budget, coverage, test, and rendering checks. Any check not completed remains explicitly unverified.
