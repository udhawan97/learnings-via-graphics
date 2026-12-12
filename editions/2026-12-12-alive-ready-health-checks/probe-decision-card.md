# Probe decision card

[Visual brief](brief.md) · [Full guide](index.html) · [Evidence](sources.md)

Use this paper exercise to design a health signal from the action you want, not from an endpoint name. No cluster or cloud account is required. Estimated time: 20 minutes.

## Scenario

An invented catalog service has three replicas. Each process can answer a cheap internal request, needs a local configuration file before serving, and calls a shared inventory service for one optional page section.

## 1. Choose the action first

For each condition, choose **wait**, **stop new traffic**, **restart**, or **degrade gracefully**. More than one answer may be defensible; write the assumption that makes yours safe.

| Condition | Desired action | Why this action helps |
| --- | --- | --- |
| Process deadlock: no progress |  |  |
| Configuration is still loading |  |  |
| Optional inventory panel is unavailable |  |  |
| Shared database is unavailable to every replica |  |  |

## 2. Match one signal to each action

Fill in a low-cost signal, threshold, and recovery path.

| Decision | Signal | Fail/pass threshold | Recovery path |
| --- | --- | --- | --- |
| Startup complete? |  |  |  |
| Alive and making progress? |  |  |  |
| Ready for new traffic? |  |  |  |

Avoid a liveness signal that depends on a remote service: restarting this process cannot repair that remote service. For readiness, decide whether a shared dependency failure should remove every replica or produce a limited response instead.

## 3. Check the failure mode

Answer all four questions:

- What happens if the signal gives one false failure?
- What happens if every replica fails it together?
- How does a recovered instance re-enter traffic?
- Which dashboard or log proves the controller took the intended action?

## Answer guidance

- A deadlock is a liveness candidate when restart is a tested recovery.
- Loading configuration is usually a startup or readiness condition: wait or withhold traffic rather than restart a process that is progressing.
- An optional dependency can often degrade gracefully instead of removing the whole instance.
- A shared database failure is dangerous in readiness: ejecting every replica may turn a partial failure into a total outage. The safe response depends on whether any useful request can succeed.

**Observable success:** You can point from each signal to one controller action, name its threshold, and explain both recovery and the all-replicas-fail case.
