# Hybrid quantum-job map

[Visual brief](brief.md) · [Full guide](index.html) · [Evidence](sources.md)

Use this paper exercise to separate the jobs in a classical–quantum workflow. No account, quantum hardware, or code is required. Estimated time: 20 minutes.

## Scenario

An invented research team wants to compare two settings of a small quantum circuit. For each setting, it will run the circuit many times, summarize the returned bit strings, and decide what to test next.

## Predict before mapping

Label each task **classical**, **quantum**, or **interface**:

| Task | Your label | Why? |
| --- | --- | --- |
| Choose a parameter setting |  |  |
| Convert the abstract circuit to gates supported by the target hardware |  |  |
| Turn gate instructions into physical control signals |  |  |
| Apply operations to qubits |  |  |
| Measure the qubits and return ordinary bits |  |  |
| Count bit strings and estimate a score |  |  |
| Decide whether to stop or propose another setting |  |  |

Draw one feedback arrow from the result that informs the next run.

## Add an evidence gate

Write one question the team must answer before claiming the quantum method helped:

`________________________________________________________________`

Examples include: Did the result repeat? How large is the uncertainty? Did a strong classical method do as well or better? Did noise change the conclusion?

## Answer guidance

- **Classical:** choose parameters, compile/optimize for the target, count results, estimate a score, and decide the next setting.
- **Quantum:** apply the qubit operations.
- **Interface:** translate instructions into control signals, then measure/read out the QPU into ordinary bits.
- **Feedback:** the classical score and stopping rule determine whether another circuit is sent.

There can be implementation-specific boundaries; for example, some control logic sits physically close to a QPU. The important distinction is the job being done, not the room or chip package containing it.

**Observable success:** Every task has a defensible home, the loop closes from interpreted result to next instruction, and the evidence gate prevents “the QPU ran” from becoming “the QPU was better.”
