# Post Quantum Encryption Project Learning

Learn post-quantum cryptography by building a small encrypted vault in Python, step by step.

Drafted December 3, 2026. Patterned after [Bitcoin Wallet Lab](https://github.com/xrviv/bitcoin-wallet-lab): seven parts, twelve modules, progressive code snapshots, exercises, solutions, reference resources, and reproducibility checks. This is an educational project using fictional passwords.

## Start here

Read [Post-Quantum Reality Check](docs/post-quantum-reality-check.md) for a plain-language explanation of the recent announcements, the standards, and their practical implications. [Share the published page](https://xrviv.github.io/post-quantum-encryption-project-learning/post-quantum-reality-check.html).

1. Start [Lesson 1: Passwords, keys, encryption and signatures](docs/lessons/lesson-01.md).
2. Read [the course outline](COURSE_OUTLINE.md) and [the detailed lesson plan](POST_QUANTUM_LESSON_PLAN.md).
3. Follow the lesson and module completion checks before moving on.

Choose a five-minute review or a 30-minute session. Save a resume point when stopping. Planning this course does not start a lesson.

## What you will build

- A two-dimensional lattice demonstration with deliberate extra structure.
- A local vault protected using password-based key derivation and authenticated encryption.
- An ML-KEM key-establishment demonstration using an existing implementation.
- A separate encrypted export that Alice creates for Bob’s public key.
- Verification notes, failure tests, and a repeatable build procedure.

AES encrypts the stored data. ML-KEM establishes a secret for recipient-based encryption. ML-KEM does not replace a password derivation function or repair a weak master password.

## Folder map

- `docs/` — generated GitHub Pages site and homepage source.
- `code/` — planned progressive snapshots, created when lessons reach them.
- `exercises/` — planned independent practice tasks.
- `solutions/` — planned reference answers, after independent attempts.
- `tests/` — planned behavioral and published-vector checks.
- `resources/` — source links and later toolchain notes.
- `progress.md` — local learner bookmark, excluded from Git and the public site.

## Project status

Lesson 1 is published. Twelve modules are planned. Later lessons, implementation examples, and exercises will be developed progressively. Use fictional passwords and established cryptographic libraries. This course is not a production password manager.

## Repository and website

- [GitHub repository](https://github.com/xrviv/post-quantum-encryption-project-learning)
- [Course website](https://xrviv.github.io/post-quantum-encryption-project-learning/)

## Update the website

The outline, detailed plan, and references in this repository are the canonical sources. The site builder turns them into static pages in `docs/`.

```bash
python3 -m pip install -r requirements-site.txt
python3 scripts/build_site.py
```

Commit the updated source and generated pages together. GitHub Pages publishes `main` → `/docs`. Personal progress, vaults, keys, and local environments are excluded from version control.
