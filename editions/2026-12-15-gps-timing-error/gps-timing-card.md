# GPS timing-error card

[Visual brief](brief.md) · [Full guide](index.html) · [Evidence](sources.md)

Use this 15–20 minute paper exercise to separate a timing-to-range calculation from a complete GPS accuracy claim.

## Reference

- Speed of light: **299,792,458 metres per second**
- 1 nanosecond (ns): **0.000000001 second**
- 1 microsecond (µs): **1,000 ns**
- Simple model: **range error = speed of light × timing error**

## Calculate

For each timing error:

1. Convert the time to seconds.
2. Multiply by 299,792,458 m/s.
3. Round the result to one decimal place.
4. Label it **one-range error**, not position accuracy.

| Timing error | Seconds | One-range error |
| --- | ---: | ---: |
| 10 ns |  |  |
| 100 ns |  |  |
| 1 µs |  |  |

<details>
<summary>Check the calculations</summary>

| Timing error | Seconds | One-range error |
| --- | ---: | ---: |
| 10 ns | 0.000000010 s | about 3.0 m |
| 100 ns | 0.000000100 s | about 30.0 m |
| 1 µs | 0.000001000 s | about 299.8 m |

</details>

## Add the missing context

Circle one factor that the simple multiplication leaves out:

- satellite geometry
- atmospheric delay
- reflected signals near buildings
- receiver design

Write one sentence explaining why your chosen factor could change the final position even when the clock calculation is correct.

## Success check

You are done when you can say both:

- “This timing offset corresponds to about ___ metres of error in one measured range.”
- “That is not automatically the same as ___ metres of final position error.”

**Boundary:** This is an educational calculation, not a navigation, surveying or safety tool.
