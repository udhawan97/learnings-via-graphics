# Sources and claim ledger — GPS timing and range

- Primary category / established track: `Frontier technology / The Horizon`
- Topic: `Satellite navigation`
- Reading layers: [Visual brief](brief.md) · [Full guide](index.html)
- Edition title: `Why can one microsecond of GPS timing error mean about 300 metres?`
- Reporting as of (America/Chicago): `2026-12-15`
- Last fact checked: `2026-12-15`

| Claim or section | Status | Primary source URL | Source publication/update date | Access date | Notes, competing evidence and uncertainty |
| --- | --- | --- | --- | --- | --- |
| GPS receivers use signal send/receive time to compute range; four satellites let a receiver solve three-dimensional position and time without its own atomic clock. | Foundation | [FAA — GPS: How It Works](https://www.faa.gov/about/office_org/headquarters_offices/ato/service_units/techops/navservices/gnss/gps/howitworks) | Undated | 2026-12-15 | FAA describes atomic clocks, range from time difference, atmospheric delay and the fourth-satellite clock solution. |
| GPS ranging uses distance = rate × time and the defined speed of light, 299,792,458 m/s. | Confirmed calculation | [GPS.gov — Trilateration](https://www.gps.gov/trilateration) | Undated | 2026-12-15 | The worked 10 ns, 50 ns, 100 ns and 1 µs conversions are arithmetic from this constant. |
| GPS satellites carry atomic clocks; receivers compare broadcast and local times to derive distances. | Foundation | [NIST — How Do You Measure Your Location Using GPS?](https://www.nist.gov/how-do-you-measure-it/how-do-you-measure-your-location-using-gps) | 2026-05-27 | 2026-12-15 | NIST also explains that multiple satellites and clock synchronization underpin the position fix. |
| User accuracy depends on more than one timing calculation, including geometry, blockage, atmosphere and receiver design. | Foundation | [GPS.gov — GPS Accuracy](https://www.gps.gov/gps-accuracy) | Undated | 2026-12-15 | Range error and final position error are deliberately kept separate throughout the edition. |

## Calculation audit

Using the exact defined constant:

- 10 ns: 299,792,458 × 0.000000010 = 2.99792458 m → **3.0 m**
- 50 ns: 299,792,458 × 0.000000050 = 14.9896229 m → **15.0 m**
- 100 ns: 299,792,458 × 0.000000100 = 29.9792458 m → **30.0 m**
- 1 µs: 299,792,458 × 0.000001000 = 299.792458 m → **299.8 m**

## Artifacts and validation

- Visual: `assets/timing-to-range.svg`; original illustrative scale, 800 × 440 native canvas. Its values map to the audited calculations above.
- Practice: `gps-timing-card.md`; no account, download or equipment required; expected result is three conversions plus one stated accuracy factor.
- Review: sequential pre-draft and exact-final Facts / Domain / Education / Accessibility / Safety review.
- Checks completed in this run: current coverage and recent-delivery review; source URLs opened; archive/README paths and fragment targets reviewed; SVG source contains a title, description and text equivalent; arithmetic recomputed.
- Required acceptance still missing: exact final SVG render at 800 × 440 and 400 × 220; full page at 320 CSS pixels with default and 200% text; keyboard scrolling of the diagram and keyboard access to answer disclosures. The source PR must remain unmerged until those checks pass on its exact head.
