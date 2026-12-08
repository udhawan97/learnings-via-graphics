# Sources and claim ledger — accelerator memory ceilings

- Primary category / established track: `Frontier technology / The Horizon`
- Topic: `AI accelerator memory`
- Reading layers: [Visual brief](brief.md) · [Full guide](index.html)
- Edition title: `Why can a faster AI chip still wait on memory?`
- Reporting as of (America/Chicago): `2026-12-07`
- Last fact checked: `2026-12-07`

| Claim or section | Status (confirmed/prototype/inference/foundation) | Primary source URL | Source publication/update date | Access date | Notes, competing evidence and uncertainty |
| --- | --- | --- | --- | --- | --- |
| The Roofline model relates attainable performance to arithmetic intensity, memory bandwidth, and compute throughput; diagonal ceilings represent bandwidth limits. | Confirmed Berkeley Lab methodology | https://amcr.lbl.gov/departments/computer-science-department/ppan/roofline-performance-model/ | Live explainer; page does not display an update date | 2026-12-07 | A ceiling model bounds performance; it does not predict every cache, kernel, or software effect. |
| H100 supports HBM3/HBM2e, up to 3 TB/s memory bandwidth in the Hopper tuning guide, and a larger L2 cache than A100. | Confirmed vendor architecture guidance | https://docs.nvidia.com/cuda/hopper-tuning-guide/ | CUDA Hopper Tuning Guide 13.5; page does not display a publication date | 2026-12-07 | This is vendor documentation for one architecture, not a cross-product benchmark or guaranteed sustained rate. |
| MI300X documentation lists 192 GB HBM3 and 5.3 TB/s peak memory bandwidth, illustrating that vendors publish memory capacity and bandwidth separately from compute throughput. | Confirmed vendor documentation | https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/workload-optimization.html | Live AMD ROCm documentation; page does not display an update date | 2026-12-07 | Peak figures are architecture specifications; delivered workload performance depends on software and access patterns. |
| Arithmetic intensity can rise when useful work reuses data rather than fetching the same bytes repeatedly from external memory. | Foundation derived from Roofline definition | https://amcr.lbl.gov/departments/computer-science-department/ppan/roofline-performance-model/ | Live explainer; page does not display an update date | 2026-12-07 | Actual reuse depends on cache capacity, scheduling, layout, and the algorithm. |
| The 24 GB, 3 TB/s, 8 ms transfer, 3 ms compute, and four-request batching scenario. | Invented teaching example | n/a | 2026-12-07 | 2026-12-07 | No product benchmark, measured model, energy result, cost claim, or purchasing outcome is represented. |

## Artifacts and validation

- Visual: `assets/memory-roofline.svg`; original conceptual diagram using an invented estimate, not measured hardware data.
- Practice: `memory-bound-card.md`; paper-first ceiling comparison. Success is two unit-consistent calculations, an evidence label for each input, and one falsifiable measurement.
- Review: pre-draft and exact-final sequential review across facts, domain, teaching, accessibility/design, and safety/minimalism.
- Checks actually run: recorded in the pull request after exact-file link, fragment, ID, SVG/XML, markup, word-budget, coverage, whitespace, and rendering checks. Any check not completed remains explicitly unverified.
