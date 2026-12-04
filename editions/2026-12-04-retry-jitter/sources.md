# Sources and claim ledger — retry backoff and jitter

- Primary category / established track: `Engineering / The Builder's Workbench`
- Topic: `APIs`
- Reading layers: [Visual brief](brief.md) · [Full guide](index.html)
- Edition title: `Why add randomness before retrying a failed request?`
- Reporting as of (America/Chicago): `2026-12-04`
- Last fact checked: `2026-12-04`

| Claim or section | Status (confirmed/prototype/inference/foundation) | Primary source URL | Source publication/update date | Access date | Notes, competing evidence and uncertainty |
| --- | --- | --- | --- | --- | --- |
| Plain exponential backoff can leave retry calls clustered; adding jitter spreads calls and reduced work in the article's contention simulation. | Confirmed simulation and operational pattern | https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/ | Published 2015-03-04; updated 2023-05 | 2026-12-04 | The article models one contention scenario. Its graphs support the mechanism, not a universal latency or throughput guarantee. |
| AWS SDK standard retry mode uses exponential backoff with jitter for retryable transient or throttling errors. | Confirmed vendor behavior | https://docs.aws.amazon.com/sdkref/latest/guide/feature-retry-behavior.html | Undated live documentation | 2026-12-04 | SDK defaults and supported modes vary by SDK and version; prefer the client's supported policy over reimplementing it casually. |
| Google Cloud Storage recommends exponential backoff with jitter only for requests meeting response and idempotency criteria. | Confirmed vendor guidance | https://docs.cloud.google.com/storage/docs/retry-strategy | Undated live documentation | 2026-12-04 | This is product-specific guidance. Other APIs define different retryable statuses, limits, and server instructions. |
| An HTTP method is idempotent when multiple identical requests have the same intended server effect as one; clients should not automatically retry non-idempotent requests without an independent safety guarantee. | Internet standard | https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2 | Published 2022-06 | 2026-12-04 | Idempotence concerns intended effect, not identical responses. Application semantics or an idempotency key can provide stronger context than the method name alone. |
| A `503 Service Unavailable` response can include `Retry-After` to suggest how long a client should wait. | Internet standard | https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.4 | Published 2022-06 | 2026-12-04 | The header is advisory and does not by itself make a request safe to repeat. |
| The four-client timestamp example, retry card, and sample windows. | Invented teaching example | n/a | 2026-12-04 | 2026-12-04 | No measured traffic is shown. Random placement can still collide and does not guarantee fairness or success. |

## Artifacts and validation

- Visual: `assets/retry-jitter.svg`; original conceptual timeline, with invented clients and no measured request counts.
- Practice: `retry-schedule-card.md`; paper-only. Success is defining retry permission, an overall budget, randomized windows, and duplicate-effect protection.
- Review: pre-draft and exact-final sequential review across facts, domain, teaching, accessibility/design, and safety/minimalism.
- Checks actually run: recorded in the pull request after exact-file link, SVG/XML, markup, word-budget, coverage, test, and rendering checks. Any check not completed remains explicitly unverified.
