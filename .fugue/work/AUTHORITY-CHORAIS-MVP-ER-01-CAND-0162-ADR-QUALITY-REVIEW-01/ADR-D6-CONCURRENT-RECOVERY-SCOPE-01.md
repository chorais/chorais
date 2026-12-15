# ADR-D6 — Concurrent Recovery Scope Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory scope determination per commission §7. If safe concurrent recovery cannot be established within the minimum viable architecture, the candidate SHALL explicitly exclude it — this document makes that exclusion explicit.

## Capability-by-capability assessment

| Capability (commission §7) | Current support (verified) | Minimum-viable disposition |
|---|---|---|
| Pending participant reconstruction | Deferred-participant queue lives in the stage executor; not captured by RuntimeState or reserved keys (`runtime_classes.py:468–490`, `stage_executor.py:75–84`). | **EXCLUDED** — no reconstruction. Checkpoint SHALL NOT be taken while the deferral queue is non-empty; explicit refusal (REC-AD-08 option b). |
| Completed participant preservation | Completed participants are recorded in accumulated stage outputs / join evidence — persisted estate. | **PRESERVED** — recovered runs retain completed-participant results and join evidence (REC-G5/REC-G9). |
| Abandoned participant handling | Freeze/abandon semantics exist in the join machinery (WS3-B realisation); abandonment is terminal in current behaviour. | **EXCLUDED from recovery** — an abandoned participant remains abandoned; recovery does not resurrect or re-poll it. |
| Join decision preservation | Join evidence recorded per completed stage. | **PRESERVED** — join decisions recorded before suspension carry forward; not re-evaluated (REC-G9 basis). |
| Late-result exclusion | Late results after freeze are excluded by existing WS3-B semantics. | **UNCHANGED** — recovery introduces no new late-result pathway; since no deferral exists at checkpoint time (guard), there is no recovery-side late-result surface. |
| Cancellation state | Cancellation is execution-terminal today. | **EXCLUDED** — a cancelled execution is not recoverable; explicit behaviour, declared. |
| Partial / freeze-timeout behaviour | Freeze timeout resolves deferrals to abandonment. | **UNCHANGED / EXCLUDED** — timeouts are pre-suspension semantics; recovery never observes a mid-timeout state because checkpoints refuse during deferrals. |

## Determination

**Safe concurrent recovery CANNOT be established within the minimum viable architecture, and the candidate therefore explicitly excludes it.** The fail-closed guard (REC-AD-08 option b) makes the exclusion enforceable rather than aspirational: any composition that would require participant reconstruction at recovery time fails explicitly with an attributable refusal (REC-G12), and REC-P8 (join eligibility and participant identity preserved in concurrent recovery) is preserved trivially — no concurrent state is ever reconstructed, so none can be corrupted.

**Queue-journaling (REC-AD-08 option c)** is recorded as the named first bounded extension for the Runtime Resilience destination: journal the deferred queue into the checkpoint so a later implementation can reconstruct pending participants without checkpoint-schema change. It is NOT recommended for a first implementation: the reconstruction of pending participants, join re-evaluation and cancellation revival each require their own governance and REC-P8 analysis.

**Posture:** no concurrent-recovery claim is made beyond the fail-closed exclusion. CAND-0162 remains CANDIDATE / PROPOSED ONLY. No implementation performed.
