# Why add randomness before retrying a failed request?

[Front page](../../README.md) · [Resource index](../../archive.md)

**Engineering / The Builder's Workbench · APIs · Edition 2026-12-04 · Foundation with current AWS, Google Cloud and HTTP guidance**

Visual brief: 4 minutes · Optional practice: 20 minutes

> **The takeaway:** Backoff makes each retry wait longer; jitter chooses a random wait inside that growing window. Together they spread clients that failed at the same moment, reducing another synchronized burst. This only controls timing: retries still need limits, retryable errors, timeouts, and operations that are safe to repeat.

## See the retry crowd

![Three clients retry at the same fixed backoff times in the top timeline, creating three request spikes. In the bottom timeline, jitter places each retry at a different time inside the same growing windows.](assets/retry-jitter.svg)

[Open the full-size diagram](assets/retry-jitter.svg). **Backoff** means waiting between attempts, usually with a larger maximum wait after each failure. **Jitter** adds randomness to the chosen wait. If every client uses the same exact delays, their clocks stay aligned. Randomized waits make another collision less likely.

## Follow one invented schedule

Four checkout clients receive the same temporary `503` response at 10:00:00. With fixed delays of 1, 2, and 4 seconds, all four retry at `:01`, `:03`, and `:07`: twelve retry requests arrive in three clumps. With full jitter, each client draws a wait from 0–1 second, then 0–2, then 0–4. The same attempts can land across each window instead of one instant. The exact spacing is random; the example predicts dispersion, not guaranteed fairness.

## Keep this artifact

Use the [20-minute retry schedule card](retry-schedule-card.md). Mark the retryable failures, set a total deadline and attempt cap, draw three backoff windows, then place sample waits inside them. Success means explaining both the timing rule and the stop rule.

**Limit:** Jitter cannot make a duplicate side effect safe. Before automatically repeating a request, verify its semantics are idempotent—repeating it has the same intended effect—or use an application guarantee such as an idempotency key. Respect a server's `Retry-After` instruction when applicable.

## Try and check

Three clients fail together. Choose the schedule least likely to create another synchronized spike: all wait exactly 2 seconds, or each draws a wait between 0 and 2 seconds.

**Quick check:** What problem does jitter solve that an attempt cap does not?

<details>
<summary>Answer</summary>

Jitter spreads retry timing across clients; an attempt cap limits how many retries each client can make. A resilient policy needs both because spreading an unlimited retry loop still creates unbounded work.

</details>

## Keep exploring

Open AWS's [Exponential Backoff and Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) and compare its no-jitter and full-jitter graphs. Look for the empty gaps and request clusters that remain with plain exponential backoff. It is a written walkthrough with simulation details, so no video alternative is needed.

[Full illustrated guide](index.html) · [Evidence and limitations](sources.md)
