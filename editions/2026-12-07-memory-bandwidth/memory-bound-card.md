# Memory-bound estimate card

[Visual brief](brief.md) · [Full guide](index.html) · [Evidence](sources.md)

Use this paper exercise to compare an ideal compute time with an ideal memory-transfer time. Estimated time: 20 minutes. It is a first-pass model, not a benchmark or purchasing recommendation.

## 1. Record the workload

| Input | Value | Evidence or assumption |
| --- | ---: | --- |
| Bytes read from external accelerator memory |  |  |
| Bytes written to external accelerator memory |  |  |
| Useful operations |  |  |
| Sustained or peak memory bandwidth |  |  |
| Sustained or peak compute throughput |  |  |

Keep units consistent. Convert TB/s to GB/s before dividing gigabytes. Mark vendor peaks as **peak**, measurements as **measured**, and guesses as **assumed**.

## 2. Estimate both ideal floors

- Total bytes moved = bytes read + bytes written.
- Ideal memory time = total bytes moved ÷ memory bandwidth.
- Ideal compute time = useful operations ÷ compute throughput.
- Perfect-overlap lower bound = the larger of the two ideal times.

For the lesson’s invented values: 24 GB ÷ 3,000 GB/s = 0.008 s = 8 ms. If compute takes 3 ms, the ideal lower bound is 8 ms.

## 3. Stress the explanation

Change one assumption at a time:

1. Halve bytes with a lower-precision representation.
2. Reuse one fetched block across four requests.
3. Reduce effective bandwidth to 70% of the advertised peak.
4. Add a separate host-to-device or device-to-device transfer.

Recalculate and note whether the likely constraint changes.

## 4. Choose an observable next check

Pick one: profile bytes transferred, compare achieved with peak bandwidth, inspect cache hit behavior, measure a fused kernel, or repeat the run with a larger batch. Do not infer the bottleneck from utilization or a product specification alone.

## Answer guidance

A memory-bound estimate improves when useful work rises without proportional external data movement, or when effective bandwidth rises. More peak arithmetic alone does not reduce an 8 ms data-transfer floor.

**Observable success:** You can show both calculations, label every input as peak/measured/assumed, identify the slower ceiling, and propose one measurement that could disprove your diagnosis.
