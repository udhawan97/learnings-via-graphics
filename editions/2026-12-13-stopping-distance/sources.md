# Sources and claim ledger — stopping distance and speed

- Primary category / established track: `Everyday life / Dad's Field Notes`
- Topic: `Road safety`
- Reading layers: [Visual brief](brief.md) · [Full guide](index.html)
- Edition title: `Why can twice the speed need much more than twice the stopping room?`
- Reporting as of (America/Chicago): `2026-12-13`
- Last fact checked: `2026-12-13`

| Claim or section | Status (confirmed/prototype/inference/foundation) | Primary source URL | Source publication/update date | Access date | Notes, competing evidence and uncertainty |
| --- | --- | --- | --- | --- | --- |
| Stopping sight distance combines distance traveled during perception-reaction time and distance traveled during braking. | Confirmed engineering foundation | https://www.fhwa.dot.gov/publications/research/safety/17098/004.cfm | January 2018 | 2026-12-13 | FHWA presents a roadway-design model based on AASHTO criteria. It is not a guaranteed stopping distance for one vehicle. |
| On a level grade, the FHWA/AASHTO model makes reaction distance proportional to speed and braking distance proportional to speed squared when time and deceleration stay fixed. | Confirmed mathematical relationship | https://www.fhwa.dot.gov/publications/research/safety/17098/004.cfm | January 2018 | 2026-12-13 | The model uses a 2.5-second design reaction time. The lesson teaches the relationship, not a universal driver value. |
| NHTSA training material lists 30 mph as 66 ft reaction + 40 ft braking = 106 ft, and 60 mph as 132 + 160 = 292 ft. | Confirmed training example | https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/core_instructor_manual-smd-2018.pdf#page=19 | September 2018 | 2026-12-13 | The chart states a 0.75 drag factor; accompanying material uses approximately 1.5 seconds for perception and reaction. Motorcycles and heavy vehicles can differ. |
| Reaction time, deceleration, braking efficiency, tire-pavement adhesion, surface condition, visibility, vehicle characteristics, and grade can change stopping distance. | Confirmed guidance | https://highways.fhwa.dot.gov/safety/speed-management/guidelines-use-variable-speed-limit-systems-wet-weather/chapter-2-driver | Page date not stated | 2026-12-13 | Wet-weather guidance emphasizes that fixed design values describe predetermined assumptions, not every driver, vehicle, or road. |
| The queue incident, diagram layout, and stopping-margin exercise. | Invented teaching devices | n/a | 2026-12-13 | 2026-12-13 | No road-design or following-distance decision should be based on the invented scenario. |

## Artifacts and validation

- Visual: `assets/stopping-distance.svg`; original explanatory graphic using the NHTSA training example. Numeric values are sourced; the road layout and callouts are editorial.
- Practice: `stopping-margin-card.md`; paper-only. Success is separating the two phases, calculating the example multipliers, and naming model limits.
- Review: pre-draft and exact-final sequential review across facts, domain, teaching, accessibility/design, and safety/minimalism.
- Checks actually run: recorded in the pull request after exact-file link, fragment, unique-ID, SVG/XML, markup, word-budget, coverage, test, and rendering checks. Any check not completed remains explicitly unverified.
