# Why can a faster AI chip still wait on memory?

[Front page](../../README.md) · [Resource index](../../archive.md)

**Frontier technology / The Horizon · AI accelerator memory · Edition 2026-12-07 · Foundation with current Berkeley Lab, NVIDIA and AMD guidance**

Visual brief: 4 minutes · Optional practice: 20 minutes

> **The takeaway:** An accelerator can perform arithmetic faster than its memory system can deliver the needed bytes. When data movement takes longer than the math, more compute units do not remove the wait. Estimate both ceilings, then improve reuse, precision, layout, or batching before assuming a newer chip will fix the workload.

## See the two ceilings

![An invented workload needs three milliseconds of arithmetic but eight milliseconds to move twenty-four gigabytes through a three-terabyte-per-second memory path, so memory sets the lower bound.](assets/memory-roofline.svg)

[Open the full-size diagram](assets/memory-roofline.svg). **Memory bandwidth** is the amount of data a memory path can transfer per second. **Arithmetic intensity** is useful math performed per byte moved. Berkeley Lab’s Roofline model compares a compute ceiling with a bandwidth ceiling; the lower reachable ceiling constrains performance.

## Follow one invented estimate

Suppose one accelerator step must move 24 GB between high-bandwidth memory and compute. At an advertised peak of 3 TB/s, the transfer alone has an ideal floor of 8 ms: 24 GB ÷ 3,000 GB/s. If the arithmetic would take 3 ms, perfect overlap still cannot beat the slower 8 ms path.

Real transfers rarely sustain every advertised byte per second. Caches may reduce external traffic, while scattered access, synchronization, host transfers, or several devices may add delay. The numbers teach the comparison; they are not a product benchmark.

## Keep this artifact

Use the [20-minute memory-bound estimate card](memory-bound-card.md). Record bytes moved, bandwidth, operations, and compute throughput. Calculate both ideal times, circle the slower one, then name one change that reduces bytes rather than merely adding arithmetic capacity.

**Limit:** This estimate is a ceiling model. Cache reuse, compression, precision, kernel fusion, access patterns, interconnects, and software overhead can change the result. Vendor peak specifications do not guarantee application performance.

## Try and check

Predict before revealing: if batching reuses the same 24 GB across four requests while total math grows fourfold, which ceiling is more likely to improve?

**Quick check:** When is buying more peak compute least likely to help?

<details>
<summary>Answer</summary>

Reuse raises arithmetic intensity because more useful work is done per byte fetched from external memory. More peak compute is least likely to help when measured data movement already takes longer than the arithmetic and the workload cannot feed the added units.

</details>

## Keep exploring

Open Berkeley Lab’s written [Roofline Model explainer](https://amcr.lbl.gov/departments/computer-science-department/ppan/roofline-performance-model/). Focus on arithmetic intensity and the diagonal bandwidth ceiling. Then compare the memory-system notes in NVIDIA’s [Hopper Tuning Guide](https://docs.nvidia.com/cuda/hopper-tuning-guide/). No video alternative is needed.

[Full illustrated guide](index.html) · [Evidence and limitations](sources.md)
