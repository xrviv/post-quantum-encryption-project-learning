# Post Quantum Encryption Project Learning Course Outline

Draft: seven parts and twelve modules. Module numbers are not calendar weeks. Suggested pace: three 30-minute sessions per module, extended whenever needed. Advance after demonstration, not elapsed time.

## Part 1 Foundation

- Start with [Lesson 1: Passwords, keys, encryption and signatures](docs/lessons/lesson-01.md).
- Module 1: **The project and the quantum threat.** Explain what the vault protects and what quantum computers threaten.
- Module 2: **Python and byte handling.** Read, encode, and save fictional data without confusing text and bytes.
- Reproducibility check: retain the lesson’s commands, inputs, versions, and observed results.

## Part 2 Lattice Math

- Module 3: **Points, vectors, and structured lattices.** Generate a small grid using whole-number combinations of two related moves.
- Module 4: **Noise and difficult problems.** See why a tiny noisy grid illustrates an idea but provides no cryptographic security.
- Reproducibility check: retain the lesson’s commands, inputs, versions, and observed results.

## Part 3 Vault Cryptography

- Module 5: **Keys, passwords, and authenticated encryption.** Distinguish random encryption keys, password derivation, salts, nonces, and authentication tags.
- Module 6: **Build the local vault.** Create, save, and unlock a small vault with fictional entries.
- Reproducibility check: retain the lesson’s commands, inputs, versions, and observed results.

## Part 4 Post Quantum Core

- Module 7: **ML-KEM with an existing implementation.** Establish matching secrets using key generation, encapsulation, and decapsulation.
- Module 8: **Encrypt a vault export for Bob.** Combine ML-KEM, key derivation, and authenticated encryption in a documented experiment.
- Reproducibility check: retain the lesson’s commands, inputs, versions, and observed results.

## Part 5 Security

- Module 9: **Identity and post-quantum signatures.** Understand public-key substitution and demonstrate signing separately from encryption.
- Module 10: **Failures, recovery, and hardening.** Reject altered files and preserve good data after failed operations.
- Reproducibility check: retain the lesson’s commands, inputs, versions, and observed results.

## Part 6 Reproducible Builds

- Module 11: **Dependencies, vectors, and repeatable builds.** Record the implementation, verify published vectors, and compare controlled builds.
- Reproducibility check: retain the lesson’s commands, inputs, versions, and observed results.

## Part 7 Final App

- Module 12: **Final demonstration and honest claims.** Demonstrate both vault modes and document evidence and limitations.
- Reproducibility check: retain the lesson’s commands, inputs, versions, and observed results.
