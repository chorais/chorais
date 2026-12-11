# SYN-EC2 — Candidate Equivalence Matrix (ADDENDUM-02 SYN-EC2)

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · ADDENDUM-01 §8 / ADDENDUM-02 · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Equivalence definition of record (ADDENDUM-02)

Two candidates are **equivalent** when source inputs, conditioning, understanding and governance context are equivalent — even if identifiers, timestamps or salts differ.

## 2. Matrix

| Scenario | Candidate A | Candidate B | Equivalent | Explanation |
|---|---|---|---|---|
| **Fixture A — re-formation without data change** (battery `01` vs `20`; package `TestFixtureAEquivalence`; CLI `TestSynthesisRunDeterministic`) | Unconditioned run over the Blue estate: result `a8611f90…0ff0d6`, Engram Candidate `f62b1604…883381c`, event `fa-understanding-event-syn-fe38f66e…c66ea` | Independent re-execution over a pristine copy of the same estate, identical declared inputs | **Yes — byte-identical** (stronger than required) | Identical declared inputs derive identical event identities and identical digests at every stage; the CLI output is byte-identical (`40-replay-identity.txt`). Permitted differences (ID, timestamp, salt) are empty by construction — the model carries none. The candidate is a reconstructable understanding state, not a snapshot (SYN-I4 §3) |
| **Fixture A (conditioned variant)** (battery `02` vs `21`) | Conditioned run (lens `fa-lens-001`): result `f2d4058a…267066`, lens conditioning digest `0264971f…a72a98` | Re-execution over the pristine copy, identical inputs | **Yes** | All six replay stage pins match; zero divergence. Conditioning equivalence is part of the equivalence definition and is reproduced identically |
| **Fixture B — source-content mutation** (battery `01` vs `10`, `41-fixture-b-echo-posture.txt`; package `TestFixtureBSourceContentMutation`) | Unconditioned run, Blue content behind `asrt-bob-001` | Same identifiers, content Red | **Yes — identical digests** (the honest echo posture of record) | The formation chain consumes declared references verbatim; estate content behind identifiers never enters formation under the deterministic echo provider (WS-D-UR-01 C5). Identical declared inputs ⇒ equivalent candidates. Flagged for Authority determination (SYN-I4 §4, SYN-I6 §7) — no widening performed, no divergence claimed silently |

## 3. Determination (Fact + Inference)

Equivalence is **proven and byte-exact** for every scenario executed, across both the package surface and the CLI surface, on independent estates. The equivalence definition of ADDENDUM-02 is satisfied strictly: not only are identifiers/timestamps/salts permitted to differ — they do not exist. **AC-SYN-14/15/21/29 SATISFIED.**

The Fixture B row is recorded as equivalence *by the echo boundary*, not as a failed divergence test: the divergence expectation of ENG-EQ-2 is discharged through the mutation channels that enter formation (SYN-EC3).
