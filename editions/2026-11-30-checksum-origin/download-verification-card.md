# Download-verification card

[Visual brief](brief.md) · [Full guide](index.html) · [Evidence](sources.md)

Use this 15-minute worksheet with an invented or non-sensitive download. It separates two questions: “Do these bytes match the expectation?” and “Why do I trust that expectation?” Do not execute an unfamiliar file just to complete the exercise.

## 1. Identify the artifact

- File and version: ______________________________________________
- Expected publisher: ___________________________________________
- Download URL or channel: ______________________________________
- Why this channel is believed to be official: ___________________

## 2. Check the bytes

- Digest algorithm named by the publisher: ______________________
- Expected digest: ______________________________________________
- Locally calculated digest: ____________________________________
- Exact match? `yes / no`

**Stop on mismatch.** Do not rename, repair or run the file. Reacquire it from a trusted source and repeat the calculation.

## 3. Check the origin

| Evidence | Observation |
| --- | --- |
| Where did the expected digest come from? |  |
| Is signed metadata or a signature bundle available? |  |
| Expected key or certificate identity |  |
| Expected issuer or trust root |  |
| Verification result and tool |  |

## 4. Write two separate conclusions

- **Byte-match conclusion:** _____________________________________
- **Publisher-origin conclusion:** _______________________________
- Remaining limitation before use: ______________________________

**Success:** the first conclusion never claims publisher identity, and the second names the trust evidence actually checked.
