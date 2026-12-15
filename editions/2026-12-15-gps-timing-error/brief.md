# Why can one microsecond of GPS timing error mean about 300 metres?

[Front page](../../README.md) · [Resource index](../../archive.md)

**Frontier technology / The Horizon · Satellite navigation · Edition 2026-12-15 · Foundation with current FAA, GPS.gov and NIST guidance**

Visual brief: 4 minutes · Optional practice: 15–20 minutes

> **The takeaway:** GPS does not measure distance with a tape. It timestamps radio signals and multiplies travel time by the speed of light. Because light travels about 300 metres per microsecond, tiny timing errors become large range errors. Four or more satellites let a receiver solve position and its clock offset together.

## See the mechanism

![A satellite timestamp becomes a travel time, then a range. Ten nanoseconds corresponds to about 3 metres, 50 nanoseconds to about 15 metres, and one microsecond to about 300 metres.](assets/timing-to-range.svg)

[Open the full-size timing-to-range diagram](assets/timing-to-range.svg). It is an illustrative scale using the defined speed of light, not a claim about a phone's final accuracy.

A satellite broadcasts where it was and when it sent a signal. The receiver notes when the signal arrived. The difference is travel time. Multiply that time by 299,792,458 metres per second and you get a **pseudorange**: a distance-like measurement that still includes clock and propagation errors.

## Follow one example

Suppose one range calculation is late by 50 nanoseconds:

1. Convert: 50 ns = 0.000000050 s.
2. Multiply: 299,792,458 m/s × 0.000000050 s.
3. Result: about 15.0 metres of range error.

That does **not** guarantee a 15-metre position error. The final fix combines several ranges, and satellite geometry, the atmosphere, reflected signals and receiver design also matter.

## Keep this artifact

Use the [GPS timing-error card](gps-timing-card.md) to convert three timing offsets, label the result correctly, and name one factor the simple calculation leaves out. Success means you can explain why “better timing” and “better position” are related but not identical claims.

**Limit:** This model converts timing error to one line-of-sight range error. It is not a receiver-accuracy calculator and should not be used for navigation or safety decisions.

## Try and check

**Quick check:** If a receiver's timing error doubles from 100 ns to 200 ns, what happens to the simple range error?

<details>
<summary>Answer</summary>

It doubles: about 30 metres becomes about 60 metres. The relationship is linear because distance = speed × time. The final position error still depends on the other ranges and conditions.

</details>

## Keep exploring

Try the written [GPS.gov trilateration activity](https://www.gps.gov/trilateration). It uses circles and measured lengths to show how several ranges narrow a location. Look for the gap between the clean geometric model and real sources of error listed at the end.

[Full illustrated guide](index.html) · [Evidence and limitations](sources.md)
