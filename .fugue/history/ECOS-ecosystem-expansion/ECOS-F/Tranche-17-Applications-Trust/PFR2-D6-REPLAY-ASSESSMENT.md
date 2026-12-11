# PFR2-D6 — Replay Assessment (E4)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Requirement

PFR2-E4: equivalent discovery state must produce equivalent outcomes. The commission inherits the established replay doctrine of the runtime (R1 deterministic recompute; witnessed disclosure; acceptable variance = none for score/band/identity under equivalent inputs).

## 2. Execution

Legs 04 and 05 re-execute the leg-01 discovery differential over pristine estate copies with byte-identical declared inputs (declared identity `pfr2-di-001`, never defaulted; fresh estate copies because discovery-record identity collisions fail closed, PF-E109 discipline).

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== REPLAY DETERMINISM (E4): leg01 vs leg04 vs leg05 (capture headers stripped) ===
BYTE-IDENTICAL — replay reproducibility holds (R1 deterministic recompute)
```

Three independent executions over fresh copies of the same estate produced byte-identical capture output modulo the capture header: the full governed DM-1 chain trace, the candidate set, the candidate digest, and the per-arm understanding digests.

## 3. Validity boundaries disclosed

- **Within-run discipline.** Estate builds are not byte-deterministic across builds (`persist` embeds timestamps into record content, so relationship content digests differ between build runs). All comparisons in this commission — differential, replay, attribution — are within-run, comparing executions over copies of the *same* build. Cross-build digest comparison is invalid and was not performed or relied upon. Within a build, the replay evidence above is exact.
- **Declared identities.** The differential identity is declared verbatim (`pfr2-di-001`); re-execution against an estate already holding that discovery record fails closed rather than defaulting — the replay model is recompute-over-equivalent-state, not record-replay.

## 4. Interaction with the determination

E4 holds for the discovery surface exactly as it holds for the tension primitive (TIT-3 replay consistency) and synthesis materialisation. Replayability of the whole chain — discovery, dereference, formation — is preserved, which means any *future* discovery influence, if one were ever introduced, would itself be replay-verifiable under the same discipline. The null determination is therefore not an artefact of nondeterminism: equivalent states provably produce equivalent outcomes.

## 5. E4 verdict

**DISCHARGED.** Replay reproducibility holds with byte-identity over equivalent estate copies; the acceptable-variance posture (none) is preserved.
