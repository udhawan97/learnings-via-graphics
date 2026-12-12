# Sources and claim ledger — liveness and readiness health checks

- Primary category / established track: `Engineering / The Builder's Workbench`
- Topic: `Cloud`
- Reading layers: [Visual brief](brief.md) · [Full guide](index.html)
- Edition title: `Why can a server be alive but not ready for traffic?`
- Reporting as of (America/Chicago): `2026-12-12`
- Last fact checked: `2026-12-12`

| Claim or section | Status (confirmed/prototype/inference/foundation) | Primary source URL | Source publication/update date | Access date | Notes, competing evidence and uncertainty |
| --- | --- | --- | --- | --- | --- |
| Kubernetes liveness failures can restart a container; readiness failures mark a Pod not ready and stop traffic from matching Services. | Confirmed platform behavior | https://kubernetes.io/docs/concepts/workloads/pods/probes/ | Live documentation; page date not stated | 2026-12-12 | The diagram generalizes the decision model. Exact actions and thresholds depend on the orchestrator and configuration. |
| Startup probes delay liveness and readiness checks until startup succeeds. | Confirmed platform behavior | https://kubernetes.io/docs/concepts/workloads/pods/probes/ | Live documentation; page date not stated | 2026-12-12 | A startup probe is not required for every workload; it is useful when startup needs a distinct allowance. |
| Incorrect liveness checks can create cascading failures; a readiness check may include required back-end availability, while a liveness check should represent the app's own health. | Confirmed guidance | https://kubernetes.io/docs/concepts/workloads/pods/probes/ | Live documentation; page date not stated | 2026-12-12 | Kubernetes cautions that wrong liveness implementation can amplify load. Required dependencies are application-specific. |
| AWS guidance warns that readiness checks tied to shared external dependencies can make all pods unready and propagate an outage; liveness checks should not depend on external factors. | Confirmed vendor guidance | https://docs.aws.amazon.com/prescriptive-guidance/latest/ha-resiliency-amazon-eks-apps/probes-checks.html | Live documentation; page date not stated | 2026-12-12 | This guidance targets EKS applications. Other platforms use different terms and fail-open/fail-closed behavior. |
| Application Load Balancer checks use configurable intervals and consecutive-failure/success thresholds to remove and restore targets. | Confirmed vendor behavior | https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html | Live documentation; page date not stated | 2026-12-12 | AWS Application Load Balancer can fail open when every target is unhealthy; do not assume another load balancer behaves the same way. |
| The three-replica catalog incident, two-success recovery rule, diagram, and decision-card scenarios. | Invented teaching examples | n/a | 2026-12-12 | 2026-12-12 | No measured production behavior or universal threshold is claimed. |

## Artifacts and validation

- Visual: `assets/alive-ready.svg`; original conceptual decision flow with an invented cache-warming example and no measured values.
- Practice: `probe-decision-card.md`; paper-only. Success is mapping each signal to one intended controller action, threshold, recovery path, and all-replicas-fail analysis.
- Review: pre-draft and exact-final sequential review across facts, domain, teaching, accessibility/design, and safety/minimalism.
- Checks actually run: recorded in the pull request after exact-file link, SVG/XML, markup, word-budget, coverage, test, and rendering checks. Any check not completed remains explicitly unverified.
