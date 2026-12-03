# Post Quantum Encryption Project Learning

Understand the math. Build an encrypted vault. Learn where post-quantum cryptography belongs.

A practical Python course that moves from points on a grid to a local vault and an ML-KEM recipient-encrypted export. Seven parts, twelve modules, and small lessons you can work through at your own pace.

## Start with one idea

### Why this course exists

Recent encryption headlines can be unsettling. Read [Post-Quantum Reality Check](post-quantum-reality-check.md) for what the announcements mean, what the standards do, and how to prepare without panic. You can share that page directly or return to it from the site navigation.

### Begin the lessons

[Start Lesson 1: Passwords, keys, encryption and signatures](lessons/lesson-01.md).

Use a fictional vault to learn the four ideas behind the project. No installation or coding is needed for this first lesson.

[Explore the course outline](../COURSE_OUTLINE.md) to see the full path, or open [the detailed lesson plan](../POST_QUANTUM_LESSON_PLAN.md) for exercises and completion checks.

## The learning path

1. **Foundation** — understand the threat and practise Python byte handling.
2. **Lattice math** — explore repeating grids, extra structure, and noise.
3. **Vault cryptography** — learn keys, password derivation, and authenticated encryption.
4. **Post-quantum core** — use ML-KEM to encrypt a vault export for a recipient.
5. **Security** — explore signatures, identity, failures, and recovery.
6. **Reproducible builds** — verify dependencies, published vectors, and build outputs.
7. **Final app** — demonstrate the prototype and explain its limits.

## Learn by showing your work

Every module has an exercise, a completion question, and a reproducibility check. Progress depends on what you can explain and demonstrate, rather than a fixed calendar. Start with five minutes or choose a 30-minute session.

## What you will build

A small command-line vault with fictional records. AES protects the data. ML-KEM establishes a secret for recipient-based encryption. The course also includes a separate post-quantum signature exercise.

This is a draft educational project. Lesson 1 is available now. Later lessons and code examples will be added progressively. Use fictional passwords. The prototype is not intended to protect real credentials.

## Read the original sources

The [reference list](../resources/README.md) links to NIST standards, KEM guidance, and background material. The course structure follows [Bitcoin Wallet Lab](https://github.com/xrviv/bitcoin-wallet-lab).
