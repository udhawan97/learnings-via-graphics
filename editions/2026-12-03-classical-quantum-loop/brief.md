# Why does a quantum computer still need a classical computer?

[Front page](../../README.md) · [Resource index](../../archive.md)

**Frontier technology / The Horizon · Quantum systems · Edition 2026-12-03 · Foundation with current NIST, IBM Quantum and Microsoft guidance**

Visual brief: 4 minutes · Optional practice: 20 minutes

> **The takeaway:** A quantum processor is a specialized part of a larger loop. Classical computers frame the problem, translate it for the hardware, send control instructions, collect measurements, and interpret or reuse the results. The quantum processor handles the qubit operations. This partnership does not prove a speedup or make every problem quantum-suitable.

## See the handoff loop

![A four-step loop: a classical computer maps and compiles a problem, control electronics translate instructions, a quantum processor applies qubit operations and measures, and the classical computer aggregates results and decides whether to repeat.](assets/classical-quantum-loop.svg)

[Open the full-size diagram](assets/classical-quantum-loop.svg). A **QPU** is a quantum processing unit: hardware that manipulates qubits. It does not replace the ordinary computer around it. Classical software maps a useful question into circuits, optimizes those circuits for a particular QPU, and turns measurement results into a chart, estimate, or next set of parameters.

## Follow one invented experiment

Suppose a researcher wants to compare two parameter settings. A classical program proposes setting A and compiles its circuit. The QPU runs that circuit 1,000 times because one measurement is only one sample. The classical program counts the returned bit strings and estimates a score. It proposes setting B, then repeats the loop. The QPU performs the quantum steps; the classical computer organizes the experiment and comparison.

## Keep this artifact

Use the [20-minute hybrid-job map](hybrid-job-map.md). Label each task **classical**, **quantum**, or **interface**, then draw the feedback arrow. Success means explaining every handoff and naming what evidence would justify another run.

**Limit:** The diagram is a conceptual workflow, not a claim of quantum advantage. Current QPUs are error-prone; useful results depend on the algorithm, hardware, noise, repetitions, and comparison with strong classical methods.

## Try and check

Before opening the answer, place these tasks: compile a circuit, apply qubit gates, measure qubits, count returned bit strings.

**Quick check:** Which task belongs only on the QPU?

<details>
<summary>Answer</summary>

Applying the qubit gates is the quantum-processing task. Circuit compilation and counting results are classical. Measurement crosses the boundary: the QPU produces classical outcomes that control and readout hardware deliver to classical software.

</details>

## Keep exploring

Open [NIST's Quantum Computing Explained](https://www.nist.gov/quantum-information-science/quantum-computing-explained) and look for the sections on measurement limits and why quantum computers are expected to work with, not replace, classical computers. It is a written beginner resource, so no video alternative is needed.

[Full illustrated guide](index.html) · [Evidence and limitations](sources.md)
