# Why can a server be alive but not ready for traffic?

[Front page](../../README.md) · [Resource index](../../archive.md)

**Engineering / The Builder's Workbench · Cloud · Edition 2026-12-12 · Foundation with current Kubernetes and AWS guidance**

Visual brief: 4 minutes · Optional practice: 20 minutes

> **The takeaway:** A running process can still be unable to serve useful requests. A liveness check asks whether restarting may recover it; a readiness check asks whether it should receive traffic now. Keep the decisions separate: a temporary dependency problem may justify removing an instance from routing, not restarting it. Poor checks can amplify outages.

## See the two decisions

![A liveness gate sends a stuck process to restart, while a readiness gate keeps a temporarily unready process running but out of traffic until it recovers.](assets/alive-ready.svg)

[Open the full-size diagram](assets/alive-ready.svg). A **probe** is a repeated diagnostic. A liveness probe answers “can this instance still make progress?” Failure can trigger a restart. A readiness probe answers “can this instance serve traffic now?” Failure can remove it from routing while the process keeps running and is checked again.

## Follow one invented incident

Three replicas serve a catalog. Replica B's process responds, but its required local cache is still warming. A liveness check that only verifies the process can make progress passes. A readiness check that verifies the serving path fails, so B receives no new requests. Replicas A and C continue serving. When B's readiness check passes twice under the team's invented policy, routing resumes without a restart.

## Keep this artifact

Use the [20-minute probe decision card](probe-decision-card.md). For each failure, write the desired action first—wait, stop routing, or restart—then choose the smallest signal that supports it. Success means the action, signal, threshold, and recovery path agree.

**Limit:** A readiness check can cause an outage if every replica tests the same failing dependency and all leave rotation. A liveness check tied to an external dependency can create restart loops. Probe behavior also varies by platform; verify the actual routing and restart contract.

## Try and check

An instance is alive, but a required configuration file is still loading. Choose: restart it immediately, or keep it running and withhold new traffic while readiness fails.

**Quick check:** Which check should normally own the decision to stop sending new requests without killing the process?

<details>
<summary>Answer</summary>

Readiness. It controls traffic eligibility while allowing the process to finish temporary work or recover. Restart only when the liveness signal represents a condition that a restart is expected to fix.

</details>

## Keep exploring

Read Kubernetes' [probe concepts](https://kubernetes.io/docs/concepts/workloads/pods/probes/) and compare the “When should you use” sections for startup, liveness, and readiness. Look for the different action attached to each failure. It is a written guide; no video alternative is needed.

[Full illustrated guide](index.html) · [Evidence and limitations](sources.md)
