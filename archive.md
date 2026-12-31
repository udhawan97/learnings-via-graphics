# Browse the library

[Front page](README.md) · [How to read or run a lab](docs/reading-guide.md) · [How categories work](docs/editorial-standards.md#choose-one-home)

**32 completed editions across four sections.** Each has a visual brief, an original diagram, a practice activity and a dated source ledger. Some Engineering editions also have Python labs. The dates identify when each edition appeared.

[Engineering](#engineering) · [Frontier technology](#frontier-technology) · [Everyday life](#everyday-life) · [Work & money](#work-and-money)

## Newsletter issues

[December 28, 2026 · What hasn’t happened yet?](issues/2026-12-28.md) — Decide what proves a cup lifted and what pays a bill in Frontier technology and Work & money.

[December 23, 2026 · No reply. Should you send it again?](issues/2026-12-23.md) — Catch a pickup mix-up and avoid a duplicate poster order in Everyday life and Engineering.

[December 22, 2026 · A fan, a clock and a traffic gate](issues/2026-12-22.md) — three prediction-and-reveal puzzles across Everyday life, Frontier technology and Engineering.

[November 15, 2026 · A hill, a heat pump and a book fair](issues/2026-11-15.md) — three reader puzzles across Everyday life, Frontier technology and Work & money.

## Engineering

*The Builder's Workbench — build, debug, test, and understand technical systems.*

### Cloud

**[Why can a server be alive but not ready for traffic?](editions/2026-12-12-alive-ready-health-checks/brief.md)** · December 12, 2026 · Foundation with current Kubernetes and AWS guidance

- **Read:** [visual brief](editions/2026-12-12-alive-ready-health-checks/brief.md) · [full guide (HTML)](editions/2026-12-12-alive-ready-health-checks/index.html)
- **See:** [liveness and readiness controller decisions](editions/2026-12-12-alive-ready-health-checks/assets/alive-ready.svg)
- **Try:** [20-minute probe decision card](editions/2026-12-12-alive-ready-health-checks/probe-decision-card.md)
- **Check:** [sources and limitations](editions/2026-12-12-alive-ready-health-checks/sources.md)

### Databases

**[Why can a database index speed up reads but slow down writes?](editions/2026-11-25-database-index-tradeoff/brief.md)** · November 25, 2026 · Foundation with current PostgreSQL and SQLite guidance

- **Read:** [visual brief](editions/2026-11-25-database-index-tradeoff/brief.md) · [full guide (HTML)](editions/2026-11-25-database-index-tradeoff/index.html)
- **See:** [index read/write trade-off](editions/2026-11-25-database-index-tradeoff/assets/index-tradeoff.svg)
- **Try:** [20-minute database-index decision card](editions/2026-11-25-database-index-tradeoff/index-decision-card.md)
- **Check:** [sources and limitations](editions/2026-11-25-database-index-tradeoff/sources.md)

### Testing

**[Why can a test pass alone but fail in the full suite?](editions/2026-11-21-test-isolation/brief.md)** · November 21, 2026 · Foundation with current testing guidance

- **Read:** [visual brief](editions/2026-11-21-test-isolation/brief.md) · [full guide (HTML)](editions/2026-11-21-test-isolation/index.html)
- **See:** [test-order state diagram](editions/2026-11-21-test-isolation/assets/test-order.svg)
- **Try:** [20-minute isolation worksheet](editions/2026-11-21-test-isolation/worksheet.md)
- **Check:** [sources and limitations](editions/2026-11-21-test-isolation/sources.md)

### APIs

**[Why add randomness before retrying a failed request?](editions/2026-12-04-retry-jitter/brief.md)** · December 4, 2026 · Foundation with current AWS, Google Cloud and HTTP guidance

- **Read:** [visual brief](editions/2026-12-04-retry-jitter/brief.md) · [full guide (HTML)](editions/2026-12-04-retry-jitter/index.html)
- **See:** [fixed backoff and jittered retry schedules](editions/2026-12-04-retry-jitter/assets/retry-jitter.svg)
- **Try:** [20-minute retry schedule card](editions/2026-12-04-retry-jitter/retry-schedule-card.md)
- **Check:** [sources and limitations](editions/2026-12-04-retry-jitter/sources.md)

**[Why can retrying one request create two orders?](editions/2026-11-17-idempotency-key/brief.md)** · November 17, 2026 · Foundation with current draft context

- **Read:** [visual brief](editions/2026-11-17-idempotency-key/brief.md) · [full guide (HTML)](editions/2026-11-17-idempotency-key/index.html)
- **See:** [retry window timeline](editions/2026-11-17-idempotency-key/assets/retry-window.svg)
- **Try:** [15-minute retry-contract worksheet](editions/2026-11-17-idempotency-key/index.html#try)
- **Check:** [sources and limits](editions/2026-11-17-idempotency-key/sources.md)

### Files & reliability

**[Why can a checksum spot changed bytes but not prove who sent them?](editions/2026-11-30-checksum-origin/brief.md)** · November 30, 2026 · Foundation with current NIST, Python and Sigstore guidance

- **Read:** [visual brief](editions/2026-11-30-checksum-origin/brief.md) · [full guide (HTML)](editions/2026-11-30-checksum-origin/index.html)
- **See:** [checksum and publisher-origin gates](editions/2026-11-30-checksum-origin/assets/checksum-two-gates.svg)
- **Try:** [15-minute download-verification card](editions/2026-11-30-checksum-origin/download-verification-card.md)
- **Check:** [sources and limitations](editions/2026-11-30-checksum-origin/sources.md)

**[Safe Saves: atomic replacement vs durability](editions/2026-10-13-safe-saves/brief.md)** · October 13, 2026 · Foundation

See why replacing a complete file and surviving a power loss are different guarantees.

- **Read:** [visual brief](editions/2026-10-13-safe-saves/brief.md) · [full guide (HTML)](editions/2026-10-13-safe-saves/index.html)
- **See:** [save protocol](editions/2026-10-13-safe-saves/assets/save-flow.svg) · [interruption comparison](editions/2026-10-13-safe-saves/assets/interruption-windows.svg)
- **Try:** [20-minute Python lab](editions/2026-10-13-safe-saves/save_lab.py) · [tests](editions/2026-10-13-safe-saves/test_save_lab.py)
- **Check:** [sources and limits](editions/2026-10-13-safe-saves/sources.md)

### AI & retrieval

**[RAG that knows when to say “I don't know”](editions/2026-10-12-rag-that-can-abstain/brief.md)** · October 12, 2026 · Foundation with dated product context

Trace authorized evidence through retrieval, support checks, citations, and abstention.

- **Read:** [visual brief](editions/2026-10-12-rag-that-can-abstain/brief.md) · [full guide (HTML)](editions/2026-10-12-rag-that-can-abstain/index.html)
- **See:** [evidence pipeline](editions/2026-10-12-rag-that-can-abstain/assets/evidence-pipeline.svg) · [trust boundary](editions/2026-10-12-rag-that-can-abstain/assets/trust-boundary.svg)
- **Try:** [18-minute Python lab](editions/2026-10-12-rag-that-can-abstain/offline_rag_lab.py) · [tests](editions/2026-10-12-rag-that-can-abstain/test_offline_rag_lab.py)
- **Check:** [sources and limits](editions/2026-10-12-rag-that-can-abstain/sources.md)

## Frontier technology

*The Horizon — chips, quantum, robotics, energy, and infrastructure; distinguish research, pilots, and deployed capability.*

### Satellite navigation

**[Why can one microsecond of GPS timing error mean about 300 metres?](editions/2026-12-15-gps-timing-error/brief.md)** · December 15, 2026 · Foundation with current FAA, GPS.gov and NIST guidance

- **Read:** [visual brief](editions/2026-12-15-gps-timing-error/brief.md) · [full guide (HTML)](editions/2026-12-15-gps-timing-error/index.html)
- **See:** [timing-to-range scale](editions/2026-12-15-gps-timing-error/assets/timing-to-range.svg)
- **Try:** [15–20 minute GPS timing-error card](editions/2026-12-15-gps-timing-error/gps-timing-card.md)
- **Check:** [sources, calculation audit and limitations](editions/2026-12-15-gps-timing-error/sources.md)

### AI accelerator memory

**[Why can a faster AI chip still wait on memory?](editions/2026-12-07-memory-bandwidth/brief.md)** · December 7, 2026 · Foundation with current Berkeley Lab, NVIDIA and AMD guidance

- **Read:** [visual brief](editions/2026-12-07-memory-bandwidth/brief.md) · [full guide (HTML)](editions/2026-12-07-memory-bandwidth/index.html)
- **See:** [compute and memory ceiling comparison](editions/2026-12-07-memory-bandwidth/assets/memory-roofline.svg)
- **Try:** [20-minute memory-bound estimate card](editions/2026-12-07-memory-bandwidth/memory-bound-card.md)
- **Check:** [sources and limitations](editions/2026-12-07-memory-bandwidth/sources.md)

### Quantum systems

**[Why does a quantum computer still need a classical computer?](editions/2026-12-03-classical-quantum-loop/brief.md)** · December 3, 2026 · Foundation with current NIST, IBM Quantum and Microsoft guidance

- **Read:** [visual brief](editions/2026-12-03-classical-quantum-loop/brief.md) · [full guide (HTML)](editions/2026-12-03-classical-quantum-loop/index.html)
- **See:** [classical–quantum handoff loop](editions/2026-12-03-classical-quantum-loop/assets/classical-quantum-loop.svg)
- **Try:** [20-minute hybrid quantum-job map](editions/2026-12-03-classical-quantum-loop/hybrid-job-map.md)
- **Check:** [sources and limitations](editions/2026-12-03-classical-quantum-loop/sources.md)

### Electric-grid infrastructure

**[Why must the power grid keep supply and demand in balance?](editions/2026-11-26-grid-balance/brief.md)** · November 26, 2026 · Foundation with current EIA, DOE and NERC guidance

- **Read:** [visual brief](editions/2026-11-26-grid-balance/brief.md) · [full guide (HTML)](editions/2026-11-26-grid-balance/index.html)
- **See:** [grid-balance signal](editions/2026-11-26-grid-balance/assets/grid-balance.svg)
- **Try:** [20-minute grid-balance observation card](editions/2026-11-26-grid-balance/grid-balance-card.md)
- **Check:** [sources and limitations](editions/2026-11-26-grid-balance/sources.md)

### Robotics

**[Why can a robot see a cup but still miss the pick?](editions/2026-11-22-robot-grasp-pipeline/brief.md)** · November 22, 2026 · Foundation with current NIST benchmarking context

- **Read:** [visual brief](editions/2026-11-22-robot-grasp-pipeline/brief.md) · [full guide (HTML)](editions/2026-11-22-robot-grasp-pipeline/index.html)
- **See:** [four-gate grasp pipeline](editions/2026-11-22-robot-grasp-pipeline/assets/grasp-pipeline.svg)
- **Try:** [20-minute robot pick review card](editions/2026-11-22-robot-grasp-pipeline/review-card.md)
- **Check:** [sources and limitations](editions/2026-11-22-robot-grasp-pipeline/sources.md)

### Energy storage

**[Why does EV fast charging slow near full?](editions/2026-11-19-ev-charge-taper/brief.md)** · November 19, 2026 · Foundation with current public guidance

- **Read:** [visual brief](editions/2026-11-19-ev-charge-taper/brief.md) · [full guide (HTML)](editions/2026-11-19-ev-charge-taper/index.html)
- **See:** [illustrative charge-taper curve](editions/2026-11-19-ev-charge-taper/assets/charge-taper.svg)
- **Try:** [15-minute paper session](editions/2026-11-19-ev-charge-taper/index.html#try)
- **Check:** [sources and limitations](editions/2026-11-19-ev-charge-taper/sources.md)

### Chip packaging

**[Why split a processor into chiplets?](editions/2026-11-15-chiplets/brief.md)** · November 15, 2026

- **Read** the [visual brief](editions/2026-11-15-chiplets/brief.md) or the [full guide for offline reading](editions/2026-11-15-chiplets/index.html).
- **See** the original illustration. [Compare one large die with a modular package](editions/2026-11-15-chiplets/assets/chiplet-boundaries.svg)
- **Try** the [prediction and answer on GitHub](editions/2026-11-15-chiplets/brief.md) or use the offline worksheet. [Budget a chiplet boundary](editions/2026-11-15-chiplets/index.html#try)
- **Check** the [evidence and limitations](editions/2026-11-15-chiplets/sources.md) and continue with the [UCIe Consortium’s chiplet overview](https://www.uciexpress.org/post/how-ucie-will-enable-broad-chiplet-adoption).

### Heating and energy

**[Where do the other two units of heat come from?](editions/2026-11-15-heat-pump/brief.md)** · November 15, 2026

- **Read** the [visual brief](editions/2026-11-15-heat-pump/brief.md) or the [full guide for offline reading](editions/2026-11-15-heat-pump/index.html).
- **See** the original illustration. [Follow the two energy inputs](editions/2026-11-15-heat-pump/assets/heat-balance.svg)
- **Try** the [prediction and answer on GitHub](editions/2026-11-15-heat-pump/brief.md) or use the offline controls. [Change the heat collected outside](editions/2026-11-15-heat-pump/index.html#try)
- **Check** the [evidence and limitations](editions/2026-11-15-heat-pump/sources.md) and keep exploring with [DOE’s beginner explainer](https://www.energy.gov/articles/pump-your-savings-heat-pumps).

## Everyday life

*Dad's Field Notes — home skills, communication, habits, nature, and practical safety.*

### Road safety

**[Why can twice the speed need much more than twice the stopping room?](editions/2026-12-13-stopping-distance/brief.md)** · December 13, 2026 · Foundation with FHWA and NHTSA guidance

- **Read:** [visual brief](editions/2026-12-13-stopping-distance/brief.md) · [full guide (HTML)](editions/2026-12-13-stopping-distance/index.html)
- **See:** [reaction and braking distance comparison](editions/2026-12-13-stopping-distance/assets/stopping-distance.svg)
- **Try:** [15–20 minute stopping-margin card](editions/2026-12-13-stopping-distance/stopping-margin-card.md)
- **Check:** [sources and limitations](editions/2026-12-13-stopping-distance/sources.md)

### Communication

**[Why repeat an instruction back in your own words?](editions/2026-11-27-check-back/brief.md)** · November 27, 2026 · Foundation with current AHRQ and FAA guidance

- **Read:** [visual brief](editions/2026-11-27-check-back/brief.md) · [full guide (HTML)](editions/2026-11-27-check-back/index.html)
- **See:** [check-back communication loop](editions/2026-11-27-check-back/assets/check-back-loop.svg)
- **Try:** [15-minute check-back card](editions/2026-11-27-check-back/check-back-card.md)
- **Check:** [sources and limitations](editions/2026-11-27-check-back/sources.md)

### Winter surfaces

**[Why do road crews salt before snow—and why does more salt stop helping?](editions/2026-11-24-road-salt-timing/brief.md)** · November 24, 2026 · Foundation with current public guidance

- **Read:** [visual brief](editions/2026-11-24-road-salt-timing/brief.md) · [full guide (HTML)](editions/2026-11-24-road-salt-timing/index.html)
- **See:** [salt-timing decision](editions/2026-11-24-road-salt-timing/assets/salt-timing.svg)
- **Try:** [15-minute winter-surface decision card](editions/2026-11-24-road-salt-timing/winter-surface-card.md)
- **Check:** [sources and limitations](editions/2026-11-24-road-salt-timing/sources.md)

### Home

**[Why can a fan cool you without cooling the room?](editions/2026-12-05-fan-person-room/brief.md)** · December 5, 2026 · Foundation with current U.S. Department of Energy and CDC guidance

- **Read:** [visual brief](editions/2026-12-05-fan-person-room/brief.md) · [full guide (HTML)](editions/2026-12-05-fan-person-room/index.html)
- **See:** [body cooling and room-air comparison](editions/2026-12-05-fan-person-room/assets/fan-person-room.svg)
- **Try:** [15-minute fan-use decision card](editions/2026-12-05-fan-person-room/fan-use-card.md)
- **Check:** [sources and limitations](editions/2026-12-05-fan-person-room/sources.md)

**[Why does the inside of a window fog up?](editions/2026-11-20-window-condensation/brief.md)** · November 20, 2026 · Foundation with current moisture guidance

- **Read:** [visual brief](editions/2026-11-20-window-condensation/brief.md) · [full guide (HTML)](editions/2026-11-20-window-condensation/index.html)
- **See:** [dew-point threshold at a window](editions/2026-11-20-window-condensation/assets/window-dew-point.svg)
- **Try:** [20-minute condensation map](editions/2026-11-20-window-condensation/index.html#try)
- **Check:** [sources and limitations](editions/2026-11-20-window-condensation/sources.md)

### Safety

**[Why should you unplug a wet charging port instead of forcing it to charge?](editions/2026-12-02-wet-charging-port/brief.md)** · December 2, 2026 · Foundation with current Apple, Google and Samsung guidance

- **Read:** [visual brief](editions/2026-12-02-wet-charging-port/brief.md) · [full guide (HTML)](editions/2026-12-02-wet-charging-port/index.html)
- **See:** [wet-port response flow](editions/2026-12-02-wet-charging-port/assets/wet-port-flow.svg)
- **Try:** [15-minute wet-port response card](editions/2026-12-02-wet-charging-port/wet-port-response-card.md)
- **Check:** [sources and limitations](editions/2026-12-02-wet-charging-port/sources.md)

**[What does that smoke-alarm chirp mean?](editions/2026-11-16-smoke-alarm-chirp/brief.md)** · November 16, 2026

- **Read** the [visual brief](editions/2026-11-16-smoke-alarm-chirp/brief.md) or the [full guide for offline reading](editions/2026-11-16-smoke-alarm-chirp/index.html).
- **See** the original decision tree. [Respond without disabling protection](editions/2026-11-16-smoke-alarm-chirp/assets/chirp-response.svg)
- **Try** the [quick check on GitHub](editions/2026-11-16-smoke-alarm-chirp/brief.md) or use the offline inspection card. [Identify one alarm safely](editions/2026-11-16-smoke-alarm-chirp/index.html#try)
- **Check** the [evidence and limitations](editions/2026-11-16-smoke-alarm-chirp/sources.md) and review [U.S. Fire Administration smoke-alarm guidance](https://www.usfa.fema.gov/prevention/home-fires/prepare-for-fire/smoke-alarms/).

### Map reading

**[Which path climbs more steeply?](editions/2026-11-15-reading-contours/brief.md)** · November 15, 2026

- **Read** the [visual brief](editions/2026-11-15-reading-contours/brief.md) or the [full guide for offline reading](editions/2026-11-15-reading-contours/index.html).
- **See** the original illustration. [Compare the two paths](editions/2026-11-15-reading-contours/assets/contours.svg)
- **Try** the [prediction and answer on GitHub](editions/2026-11-15-reading-contours/brief.md) or use the offline controls. [Stretch the climb](editions/2026-11-15-reading-contours/index.html#try)
- **Check** the [evidence and limitations](editions/2026-11-15-reading-contours/sources.md) and keep exploring with [Ordnance Survey’s illustrated guide](https://osmaps.com/discover/guides/understanding-map-contour-lines-for-beginners/).

<a id="work-and-money"></a>
## Work & money

*Career & Independence — careers, portfolios, negotiation, business economics, and financial literacy.*

### Careers

**[How do you turn a job posting into an evidence map?](editions/2026-11-28-job-evidence-map/brief.md)** · November 28, 2026 · Foundation with current U.S. Department of Labor resources

- **Read:** [visual brief](editions/2026-11-28-job-evidence-map/brief.md) · [full guide (HTML)](editions/2026-11-28-job-evidence-map/index.html)
- **See:** [job-evidence map](editions/2026-11-28-job-evidence-map/assets/job-evidence-map.svg)
- **Try:** [20-minute job-evidence worksheet](editions/2026-11-28-job-evidence-map/job-evidence-map.md)
- **Check:** [sources and limitations](editions/2026-11-28-job-evidence-map/sources.md)

### Portfolios

**[What makes a portfolio case study believable?](editions/2026-11-18-portfolio-evidence-chain/brief.md)** · November 18, 2026 · Foundation and editorial synthesis

- **Read:** [visual brief](editions/2026-11-18-portfolio-evidence-chain/brief.md) · [full guide (HTML)](editions/2026-11-18-portfolio-evidence-chain/index.html)
- **See:** [portfolio evidence chain](editions/2026-11-18-portfolio-evidence-chain/assets/evidence-chain.svg)
- **Try:** [20-minute evidence-card worksheet](editions/2026-11-18-portfolio-evidence-chain/index.html#try)
- **Check:** [sources and limitations](editions/2026-11-18-portfolio-evidence-chain/sources.md)

### Pay & benefits

**[Why can a bigger first-year offer pay less over two years?](editions/2026-12-01-offer-time-window/brief.md)** · December 1, 2026 · Foundation with current BLS, IRS and Department of Labor guidance

- **Read:** [visual brief](editions/2026-12-01-offer-time-window/brief.md) · [full guide (HTML)](editions/2026-12-01-offer-time-window/index.html)
- **See:** [two-year offer timeline](editions/2026-12-01-offer-time-window/assets/offer-time-window.svg)
- **Try:** [20-minute offer comparison card](editions/2026-12-01-offer-time-window/offer-comparison-card.md) · [five-offer median practice](editions/2026-12-01-offer-time-window/five-offer-median-card.md)
- **Check:** [sources and limitations](editions/2026-12-01-offer-time-window/sources.md)

**[Where did the rest of my paycheck go?](editions/2026-11-23-read-a-pay-stub/brief.md)** · November 23, 2026 · Foundation with current federal guidance

- **Read:** [visual brief](editions/2026-11-23-read-a-pay-stub/brief.md) · [full guide (HTML)](editions/2026-11-23-read-a-pay-stub/index.html)
- **See:** [invented pay-stub flow](editions/2026-11-23-read-a-pay-stub/assets/pay-stub-flow.svg)
- **Try:** [20-minute pay-stub review card](editions/2026-11-23-read-a-pay-stub/pay-stub-review-card.md)
- **Check:** [sources and limitations](editions/2026-11-23-read-a-pay-stub/sources.md)

### Financial literacy

**[Why can you pay a credit-card statement in full and still see a balance?](editions/2026-12-09-statement-balance/brief.md)** · December 9, 2026 · Foundation with current CFPB guidance and Regulation Z

- **Read:** [visual brief](editions/2026-12-09-statement-balance/brief.md) · [full guide (HTML)](editions/2026-12-09-statement-balance/index.html)
- **See:** [statement snapshot versus live tally](editions/2026-12-09-statement-balance/assets/statement-snapshot.svg)
- **Try:** [15–20 minute balance-map card](editions/2026-12-09-statement-balance/balance-map-card.md)
- **Check:** [sources and limitations](editions/2026-12-09-statement-balance/sources.md)

**[Where does interest on interest come from?](editions/2026-11-15-compound-interest/brief.md)** · November 15, 2026

- **Read** the [visual brief](editions/2026-11-15-compound-interest/brief.md) or the [full guide for offline reading](editions/2026-11-15-compound-interest/index.html).
- **See** the original illustration. [Compare simple and compound growth](editions/2026-11-15-compound-interest/assets/growth-paths.svg)
- **Try** the [prediction and answer on GitHub](editions/2026-11-15-compound-interest/brief.md) or use the offline worksheet. [Calculate three years](editions/2026-11-15-compound-interest/index.html#try)
- **Check** the [evidence and limitations](editions/2026-11-15-compound-interest/sources.md) and test another scenario with [Investor.gov’s compound interest calculator](https://www.investor.gov/financial-tools-calculators/calculators/compound-interest-calculator).

### Business cash flow

**[How can a business show a profit and still run out of cash?](editions/2026-12-06-profit-cash-gap/brief.md)** · December 6, 2026 · Foundation with current SEC, SBA and IRS guidance

- **Read:** [visual brief](editions/2026-12-06-profit-cash-gap/brief.md) · [full guide (HTML)](editions/2026-12-06-profit-cash-gap/index.html)
- **See:** [profit and cash timing comparison](editions/2026-12-06-profit-cash-gap/assets/profit-cash-gap.svg)
- **Try:** [20-minute profit-and-cash timing card](editions/2026-12-06-profit-cash-gap/cash-timing-card.md)
- **Check:** [sources and limitations](editions/2026-12-06-profit-cash-gap/sources.md)

### Small business costs

**[Which booklet pays for the table?](editions/2026-11-15-zine-table/brief.md)** · November 15, 2026

- **Read** the [visual brief](editions/2026-11-15-zine-table/brief.md) or the [full guide for offline reading](editions/2026-11-15-zine-table/index.html).
- **See** the original illustration. [Sort the proceeds of one sale](editions/2026-11-15-zine-table/assets/table-fee.svg)
- **Try** the [prediction and answer on GitHub](editions/2026-11-15-zine-table/brief.md) or use the offline controls. [Run the book table](editions/2026-11-15-zine-table/index.html#try)
- **Check** the [evidence and limitations](editions/2026-11-15-zine-table/sources.md) and keep exploring with [SBA’s break-even calculator](https://bec.www.sba.gov/).

---

**For authors:** [contribution checklist](CONTRIBUTING.md) · [editorial standards](docs/editorial-standards.md) · [brief template](editions/_template/brief.md) · [illustrated guide template](editions/_template/index.html) · [source ledger template](editions/_template/sources.md)

**For maintainers:** [default-branch delivery and recovery](docs/default-branch-delivery.md)

<!-- List each completed, reviewed edition once under its primary topic, newest first within that topic. Merge its archive entry together with the edition. -->
