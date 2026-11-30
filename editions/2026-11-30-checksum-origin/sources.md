# Sources and claim ledger — Checksums and publisher origin

- Primary category / established track: `Engineering / The Builder's Workbench`
- Topic: `Files & reliability`
- Reading layers: [Visual brief](brief.md) · [Full guide](index.html)
- Edition title: `Why can a checksum spot changed bytes but not prove who sent them?`
- Reporting as of (America/Chicago): `2026-11-30`
- Last fact checked: `2026-11-30`

| Claim or section | Status | Primary source URL | Source publication/update date | Access date | Notes, competing evidence and uncertainty |
| --- | --- | --- | --- | --- | --- |
| SHA-256 is one of the Secure Hash Standard algorithms; message digests can be used to detect whether messages changed after their digests were generated | Confirmed standard | [NIST FIPS 180-4 — Secure Hash Standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final) | August 2015; NIST announced a future revision March 7, 2023 | 2026-11-30 | This lesson uses SHA-256, not SHA-1. A digest comparison needs an expected digest whose trust is considered separately. |
| Digital signatures are used to detect unauthorized data modification and authenticate the signatory's identity | Confirmed standard | [NIST FIPS 186-5 — Digital Signature Standard](https://csrc.nist.gov/pubs/fips/186-5/final) | February 3, 2023; planning note May 12, 2025 | 2026-11-30 | Signature validation also requires appropriate assurance about the public key or certificate. A valid signature is not a security review of the signed program. |
| Python can calculate a file digest with `hashlib.file_digest` when a file is opened for binary reading; the helper was added in Python 3.11 | Confirmed language documentation | [Python — `hashlib` file hashing](https://docs.python.org/3/library/hashlib.html#file-hashing) | Living documentation; page undated | 2026-11-30 | Command availability and behavior depend on the installed Python version. The guide also gives common operating-system commands. |
| Cosign blob verification can check an artifact against a signature bundle while constraining the expected certificate identity and issuer; its signature payload includes the artifact digest | Confirmed project documentation | [Sigstore — Verifying signatures](https://docs.sigstore.dev/cosign/verifying/verify/) | Living documentation; page undated | 2026-11-30 | Cosign syntax and bundle formats are version-sensitive. This edition teaches the trust questions rather than prescribing Sigstore for every project. |

## Worked-example status

`tool.zip`, the unknown mirror, its checksum list and the signature-bundle scenario are invented teaching examples. No real project, digest, signature or compromise is asserted.

## Artifacts and validation

- Visual: `assets/checksum-two-gates.svg`; original conceptual decision flow. It has a title, description, labels and an adjacent text equivalent. No measured values are shown.
- Practice: `download-verification-card.md`; a 15-minute worksheet that keeps byte integrity and publisher-origin conclusions separate.
- Review: sequential pre-draft and exact-final review from facts, domain, teaching, accessibility/design, and safety/minimalism perspectives.
- Checks actually run: recorded in the delivery PR. Static parsing does not establish screen-reader behavior or appearance in every browser.

**Limit:** Hashes and signatures are verification mechanisms, not malware analysis, vulnerability assessment or a guarantee that the publisher itself is trustworthy.
