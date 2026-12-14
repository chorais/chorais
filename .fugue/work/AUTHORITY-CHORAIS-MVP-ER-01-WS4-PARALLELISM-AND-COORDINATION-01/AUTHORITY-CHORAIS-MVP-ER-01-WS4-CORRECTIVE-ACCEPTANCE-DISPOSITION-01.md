AUTHORITY-CHORAIS-MVP-ER-01-WS4-CORRECTIVE-ACCEPTANCE-DISPOSITION-01
Authority Disposition: WS-4 Corrective Acceptance, RC-WS4-2 and RC-WS4-3 Closure

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-4, Scheduling, Parallelism and Coordination
Classification: Corrective acceptance and residual-concern disposition
Date: 13 December 2026
Status: DRAFT FOR AUTHORITY ISSUE

1. Purpose

The Authority considers the completed WS-4 corrective phase executed under Addenda WS4-B, WS4-C and WS4-D of commission AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01, including:

CD1 — RC-WS4-2 implementation and evidence report.
CD2 — RC-WS4-3 implementation and evidence report.
CD3 — Combined acceptance test matrix (130/130 WS-4 conformance).
CD4 — Chord-to-runtime traceability update.
CD5 — Regression and freeze reconciliation.
CD6 — Residual-concern register update.
CD7 — Authority closure recommendation (PASS WITH RESIDUAL CONCERNS).

The evidence records 130/130 combined WS-4 conformance tests passing, 10,136 unit tests passed with 12 skipped and zero failures, zero grammar/parser/Chord-AST/EffectiveIR modifications, no System Probe modifications and no XM8 manifest modifications by the Executor.

The Authority's review determination is recorded verbatim at WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01.md.

2. Determinations

The Authority determines:

| Item | Determination |
|---|---|
| RC-WS4-2: Zero-deferral wait | CLOSED |
| RC-WS4-3: Partial/freeze timeout consumption | CLOSED |
| Addenda WS4-B, WS4-C, WS4-D | ACCEPTED |
| F3c runtime-loop correction | ACCEPTED, subject to the authorised XM8 re-freeze |
| Drain-evidence correction (parallel_coordinator `_drain_stragglers`) | ACCEPTED |
| XM8 F2/F3/F4 re-freeze | Authorised as a separate instrument |
| WS-4 realisation classification | R4 RUNTIME-REALISED retained; no R5 claim |
| WS-4 closure | Pending preservation reconciliation |
| WS-5 | Not opened |

3. RC-WS4-2 Closure

RC-WS4-2 (zero-deferral wait) is CLOSED.

The concern is resolved through the Level-S wait-target validation correction in chorais/runtime/runtime_loop.py (ledger chain F3c): every authored wait is evaluated against the actual coordination scope; empty and unresolvable scopes fail loudly with the typed diagnostic runtime.join.wait_without_participants; completed dependencies satisfy waits only through authorised completion evidence; no synthetic completion is fabricated; W2-01..W2-12 pass including the canonical child-process demonstration (W2-11) and governance preservation (W2-12).

No successor concern is required. The wait-integrity behaviour is retained permanently under freeze control and W2 evidence remains the regression baseline.

4. RC-WS4-3 Closure

RC-WS4-3 (partial and freeze timeout consumption) is CLOSED.

The concern is resolved through operational runtime consumers for all three authored timeout modes matching the D3 §7 contract: continue preserved (T3-01); partial aggregates the completed successful subset with a distinguishable partial outcome, excluded participants attributable through bounded drain, late results never altering the join; freeze stops the join with an explicit attributed failure, late results never converting failure to success, no forced subprocess termination. Host-limit precedence is verified (authored timeouts may tighten but never relax the host ceiling); invalid modes are refused loudly before dispatch (T3-10, including correction of four latent flush-locus crash sites); governance refusal survives concurrency (T3-11); Level-I and Level-S scopes are covered (T3-13/T3-14a/b/c); the canonical child-process chain is demonstrated (T3-15); no strategy regression (T3-16).

No successor concern is required.

5. Architectural distinction preserved

The Authority records that the Level-S timeout AUTHORING gap is separate from the closed RC-WS4-3 consumption concern. The runtime consumes coordination-scope timeouts, but Chord cannot author a timeout on > wait or > aggregate. This gap is preserved as RC-WS4-6 — Chorais language evolution, PRIORITISED — routed to FCQR Stream G by the Authority's corrective-phase review. It is explicitly NOT a prerequisite for WS-4 closure. RC-WS4-3 is not reopened.

6. Residual-concern population

RC-WS4-1: OPEN, DEFERRED — Chorais language evolution (+ ECOS-J consultation). FCQR Stream G.
RC-WS4-2: CLOSED (this disposition).
RC-WS4-3: CLOSED (this disposition).
RC-WS4-4: OPEN, DEFERRED WITH ACCEPTANCE GATE — CHORAIS-MVP-ER-01 R5 validation successor. Blocks any R5 concurrency claim; does not block WS-4 closure. FCQR Stream G.
RC-WS4-5: OPEN, DEFERRED — Chorais replay/conformance successor. FCQR Stream G.
RC-WS4-6: OPEN, DEFERRED, PRIORITISED — Chorais language evolution. FCQR Stream G.

RC-I11-1 and RC-P4-1 retain their existing ECOS-J routing, untouched.

7. Preservation

The F3c runtime-loop correction and the drain-evidence correction are accepted subject to the separately authorised re-freeze instrument AUTHORITY-CHORAIS-MVP-ER-01-WS4-XM8-CONSOLIDATED-REFREEZE-01 covering F2, F3/F3c and F4/F4b. No manifest modification is authorised by this disposition. The thirteen standing pauses and the R-17-6 concern ledger remain preserved.

8. WS-4 posture

WS-4 remains IMPLEMENTATION ACCEPTED WITH RESIDUAL CONCERNS at R4 RUNTIME-REALISED. Closure conditions remain those of the acceptance disposition §10, now reduced to:

- XM8 preservation reconciliation under the authorised re-freeze act.
- Fully green lockdown and regression evidence following execution.
- Confirmation that WS4-A through WS4-M remain satisfied.
- Final closure-readiness assessment from the Executor.
- Explicit Authority closure determination.

9. Recording direction

The Executor SHALL record this disposition in programme history, preserve the corrected surfaces under their ledger chains, and return the final WS-4 closure-readiness assessment after the re-freeze executes.

The Executor SHALL NOT close WS-4, open WS-5, execute the re-freeze before formal issue, modify the parser or grammar, or extend System Probe.

Sign-off

Authority: figurativelycthulhu
Disposition: RC-WS4-2 CLOSED · RC-WS4-3 CLOSED · CORRECTIVE PHASE ACCEPTED
Realisation: R4 RUNTIME-REALISED RETAINED

End of Authority Disposition
