# Retry schedule card

[Visual brief](brief.md) · [Full guide](index.html) · [Evidence](sources.md)

Use this paper exercise to turn “retry it” into a bounded policy. No cloud account or code is required. Estimated time: 20 minutes.

## Scenario

An invented checkout client calls an inventory API. A request can succeed, receive a temporary `503 Service Unavailable`, time out without a response, or receive a permanent `400 Bad Request`. The operation is safe to repeat only when it carries the same idempotency key.

## 1. Draw the permission gate

For each result, mark **retry**, **stop**, or **investigate the contract**:

| Result | Your decision | Evidence you need |
| --- | --- | --- |
| `503 Service Unavailable` |  |  |
| `400 Bad Request` |  |  |
| Timeout after the server might have accepted the order |  |  |
| Network failure before any request bytes were sent |  |  |

Do not infer safety from a status code alone. Record whether the operation is idempotent, has an idempotency key, or has another way to detect whether the first attempt took effect.

## 2. Bound the policy

Fill in all four controls:

- Total deadline: `__________`
- Maximum attempts, including the first: `__________`
- Retryable results: `________________________________`
- Stop signal or server instruction: `________________________`

## 3. Spread the retries

Draw three growing windows. One paper-friendly example is 0–1 second, 0–2 seconds, and 0–4 seconds. For clients A, B, and C, choose one sample wait inside each window. Avoid copying one client's waits to the others.

| Client | Window 1: 0–1 s | Window 2: 0–2 s | Window 3: 0–4 s |
| --- | ---: | ---: | ---: |
| A |  |  |  |
| B |  |  |  |
| C |  |  |  |

Circle any collisions. Randomness reduces clustering; it does not promise that two samples never match.

## Answer guidance

- A temporary `503` is a common retry candidate when the request is safe to repeat and the server has not told the client to stop.
- A `400` usually indicates a request problem and should not enter a blind retry loop.
- A timeout is ambiguous: the server might have completed the action. The contract or idempotency mechanism decides whether repeating it is safe.
- A pre-send network failure may be repeatable, but the client needs reliable evidence that no bytes were sent before relying on that distinction.
- A complete policy has permission, pacing, and budget: what may retry, when it retries, and when it stops.

**Observable success:** You can point to a retry permission rule, a total budget, three randomized windows, and the duplicate-effect protection. If any is missing, the policy is unfinished.
