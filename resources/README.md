# Post Quantum Encryption Project Learning References

Primary references for lesson development. Last checked December 3, 2026, except library APIs and tools, which will be selected and verified when implementation begins.

- [NIST plain-language introduction to PQC](https://www.nist.gov/cybersecurity-and-privacy/what-post-quantum-cryptography) — threat, timing uncertainty, and harvest now, decrypt later.
- [NIST PQC FAQ](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) — symmetric cryptography, quantum attacks, and implementation context.
- [FIPS 203 ML-KEM](https://csrc.nist.gov/pubs/fips/203/final) — standardized module-lattice key encapsulation. Read current errata before implementation.
- [NIST SP 800-227](https://csrc.nist.gov/pubs/sp/800/227/final) — recommendations for using key-encapsulation mechanisms.
- [FIPS 204 ML-DSA](https://csrc.nist.gov/pubs/fips/204/final) — post-quantum signatures. Read current errata.
- [KeePass security documentation](https://keepass.info/help/base/security.html) — distinguish vault encryption, key derivation, and application protections. This course does not claim KeePass compatibility.
- [Python tutorial](https://docs.python.org/3/tutorial/) — Python foundation reference.
- [Daniele Micciancio’s lattice introduction](https://cseweb.ucsd.edu/~daniele/Lattice/lattice.html) — geometric background.

At dependency-selection time, add official API documentation, exact version, release/source provenance, support status, license, transitive/native dependencies, parameter choices, and published test-vector sources. Do not substitute old Kyber examples for standardized ML-KEM without checking compatibility.

The original course pattern is [Bitcoin Wallet Lab](https://github.com/xrviv/bitcoin-wallet-lab).
