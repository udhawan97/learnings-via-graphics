# Why can a checksum spot changed bytes but not prove who sent them?

[Front page](../../README.md) · [Resource index](../../archive.md)

**Engineering / The Builder's Workbench · Files & reliability · Edition 2026-11-30 · Foundation with current NIST, Python and Sigstore guidance**

Visual brief: 4 minutes · Optional practice: 15 minutes

> **The takeaway:** A SHA-256 checksum is a compact fingerprint of a file. A match shows that your bytes produce the expected fingerprint, but it does not identify who supplied either value. Establish the expected checksum through a trusted channel—or verify a signature against a trusted identity—before treating a match as evidence about origin.

## Ask two separate questions

![A checksum comparison answers whether downloaded bytes match an expected digest, while a trusted signature or provenance check separately connects those bytes to a publisher identity.](assets/checksum-two-gates.svg)

[Open the full-size two-gate diagram](assets/checksum-two-gates.svg). **Text equivalent:** First, calculate a digest from the downloaded file and compare it with the expected digest. Matching values detect a byte difference relative to that expectation. Second, decide why the expectation is trusted. A verified signature can bind the artifact digest to a checked key or certificate identity. If an attacker replaces both an unsigned file and the checksum beside it, the first gate can still pass.

## Follow one invented download

You download `tool.zip` and `SHA256SUMS.txt` from the same unfamiliar mirror. Your calculated checksum matches the listed value. You have shown that the mirror's file matches the mirror's list—not that the original project published either one.

Now imagine the project provides a signature bundle. Your verifier checks the file digest, the signature and the expected publisher identity and issuer. That adds origin evidence; it does not make the software harmless.

## Keep this verification card

1. **Name the expected publisher** and official release location.
2. **Record the expected digest's channel:** independent trusted page, signed metadata or unknown.
3. **Calculate locally** from the file you will use.
4. **Compare exactly;** a mismatch means stop and reacquire.
5. **Verify origin when offered:** check the expected key or certificate identity and issuer.
6. **Keep the receipt:** file name, version, digest, source and verification result.

**Limit:** A valid signature proves only what the trusted identity signed. It does not prove the program is safe, bug-free or suitable, and trust in the key, certificate issuer and official account still matters.

## Try and check

Use the [15-minute download-verification card](download-verification-card.md) on an invented or non-sensitive download. Success is separating the byte-match result from the publisher-trust result.

**Quick check:** A file and its checksum came from one unknown mirror and match. What do you know?

<details>
<summary>Reveal the answer</summary>

You know the file produces the digest listed by that mirror. Without an independently trusted checksum or a signature checked against a trusted publisher identity, the match does not establish who created or published the file.

</details>

## Keep exploring

Python's [file-hashing example](https://docs.python.org/3/library/hashlib.html#file-hashing) shows how to calculate a digest locally. NIST's [digital-signature overview](https://csrc.nist.gov/Projects/digital-signatures) explains the separate origin and integrity assurances to look for.

[Full illustrated guide](index.html) · [Evidence and limitations](sources.md)
