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

## 4. Check what fits

Start the clock at the first attempt. Add time spent making requests as well as time spent waiting. Cross out any sampled retry that would exceed your attempt cap or whose wait plus reserved attempt time would exceed your deadline.

Try one fictional schedule. The total deadline is **1,250 ms**, the cap is **three attempts including the first**, and the policy reserves **300 ms** for each new attempt. The first attempt took 300 ms, the first wait was 200 ms, and the second attempt took 300 ms. It returned another retryable error. Assume the same idempotency key still protects the operation and there is no server instruction to wait longer.

1. If the next sampled wait is **300 ms**, would you make attempt three? Show the time check.
2. In a separate run with everything else the same, the sampled wait is **100 ms** instead. Does the third attempt fit? What if the cap is **two** attempts?

## Answer guidance

- A temporary `503` is a common retry candidate when the request is safe to repeat and the server has not told the client to stop.
- A `400` usually indicates a request problem and should not enter a blind retry loop.
- A timeout is ambiguous: the server might have completed the action. The contract or idempotency mechanism decides whether repeating it is safe.
- A pre-send network failure may be repeatable, but the client needs reliable evidence that no bytes were sent before relying on that distinction.
- A complete policy has permission, pacing, and budget: what may retry, when it retries, and when it stops.
- **300 ms wait:** Stop. You've already used 800 ms, and 800 + 300 + 300 = 1,400 ms exceeds the 1,250 ms deadline. The wait alone fits; the wait plus the attempt doesn't.
- **100 ms wait in the separate run:** 800 + 100 + 300 = 1,200 ms, so the third attempt fits the time budget. It is allowed with a cap of three and not with a cap of two. Don't redraw the first run's wait to make it fit; these are two separate examples.

**Observable success:** You can name what makes a retry safe, place waits inside their windows, and explain which retries you would skip because of the deadline or attempt cap.
