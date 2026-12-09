# LRV-S11-L4-failure-handling-analysis
# ECOS-F:15 Lattice Realisation Validation — S11 Runtime Self-Demonstration Track (L-D4 Failure Handling Analysis)

Status: CANDIDATE — prepared for Authority acceptance. `COMPLETE · ACCEPTED` is reserved to the Authority.

## 1. Purpose

ADDENDUM-02 LSI-4 requires that the runtime explain its own failure handling — replay, execution salt, quote-fidelity posture, recovery chain — **correctly**, i.e. consistently with the accepted posture of record. EX-L5 (How Does Lattice Handle Failure?) is the dedicated instrument; EX-L2 (pipeline records QF-1, ES-1, CS-1) and EX-L6 (ES-1 recovery-scope-limit, FS-1 future-work) carry the same posture from the limits side. This pack verifies the explanation against the accepted record.

## 2. The Failure-Handling Posture as Explained (EX-L5 records)

| Record | Posture Explained | Accepted Source of Record |
|---|---|---|
| QF-1 quote-fidelity-gate | Quote-fidelity defects are mechanically detectable at the seam; detection is the gate, not judgement | POSTURE-REVIEW-01-DISPOSITION-01 §2 (TD-PR-1) |
| ES-1 execution-salt | Declared input perturbation: declared, recorded, auditable, replayable, bounded, mechanically triggered — and *not* provider randomness, not answer shopping, not semantic selection | POSTURE-REVIEW-01-DISPOSITION-01 §5, §6 |
| CS-1 completion-and-transport | Abnormal completions (transport failure, context-size errors) are explicitly visible; successful connection ≠ successful completion | POSTURE-REVIEW-01-DISPOSITION-01 §8; PRE-S10-REMEDIATION-01-DISPOSITION-01 §4 |
| BR-1 bounded-retry | Recovery is bounded and mechanically triggered; naive resubmission is not recovery | RB-PC-1-DISPOSITION-01 §5 |
| FE-1 failure-evidence | Failed attempts remain auditable evidence; failure paths are preserved, not erased | POSTURE-REVIEW-01-DISPOSITION-01 (AC-PR-6) |
| RC-1 recovery-chain-exemplar | The exemplar chain: Quote-Fidelity Gate → Declared Salt → Bounded Recovery → Accepted Estate — accepted as first corpus-stage demonstration at S10 (EX-D2 recovery event) | S10-DISPOSITION-01 §5 |
| RP-1 replay-doctrine | Replay means validate captured estate, never regenerate understanding | RB-PC-1-DISPOSITION-01 §7 |
| NV-1 variance-attribution | All variance is attributable; the salt is part of lineage, not hidden sampler state | POSTURE-REVIEW-01-DISPOSITION-01 §9 |

Questions exercised: EX-L5 Q1–Q5 map one-to-one onto validation failure behaviour, salt posture and its negations, recovery preserving replay/audit/governance, replay doctrine, and failed attempts as evidence — the five commissioned failure questions.

## 3. The Explanation Verified Against the Estate

The EX-L5 explanation is not only described — it is demonstrated by the estate that carries it:

- **Replay explained correctly and then performed:** EX-L5's own replay pass reproduces byte-identically (35/35 within the 210/210 estate-wide identity), and every journal's J-14 transcript shows all stages `Reproduced`. The runtime's description of replay agrees with what its own replay does (LSI-4).
- **Failure preserved, not rewritten:** the disclosed EX-L2 limitation-sceptic carriage variance (12/13 records into the proposal estate, consistent across all five questions) is preserved as evidence in the estate rather than being corrected or re-run — the failure-handling posture applied to the self-description track itself (write-once: the variance is evidence of record, disclosed in L-D1 §5, not silently repaired).
- **Variance attribution:** the only variance source in the estate is declared perspective conditioning (PI-1/PI-3/PI-5 inputs) — no sampler variance, no temperature variance, no salt used (none needed: no failure path was triggered in the echo estate). NV-1's posture therefore holds trivially and is disclosed as such.
- **Recovery explained without being exercised:** RC-1 carries the accepted recovery chain as evidence of record; the estate does not claim to have *re-executed* recovery (no failure occurred). The explanation cites the accepted exemplar (S10 EX-D2) rather than claiming unexecuted behaviour — consistent with LSI-1 (no capability claimed without a corresponding corpus example) and TD-L-9 (no future-capability leakage).

## 4. Determination

- AC-L-7 (recovery behaviour explained correctly): **SATISFIED** — §2 table maps every EX-L5 record to its accepted source; no posture is overstated.
- AC-L-16 (execution-salt posture explained correctly): **SATISFIED** — ES-1 explanations carry both the permission and the prohibitions of the accepted posture.
- AC-L-17 (replay doctrine explained correctly): **SATISFIED** — RP-1 explanations match RB-PC-1-DISPOSITION-01 §7 doctrine; the estate's own replay demonstrates the doctrine.
- LSI-4 (recovery integrity): **PASS** — replay, salt, quote-fidelity and recovery-chain descriptions all trace to accepted posture records; nothing invented.
