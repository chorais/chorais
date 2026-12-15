# CL-D1 — WS-3 Acceptance Matrix

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01 (§3, §11 CL-D1)
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Workstream:** WS-3
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-15 · **Implementation authority:** NONE — this document assesses; it does not close

> **Assessment posture.** Each area below is classified SATISFIED / SATISFIED WITH QUALIFICATIONS / PARTIALLY SATISFIED / UNSATISFIED, per commission §3. Classifications rest on the **accepted** WS3-A/B/C/D evidence and the accepted H1–H4 hardening and CLI alignment packages; the Executor does not upgrade any accepted evidence classification (DIRECT / COMPOSED / COMPONENT / STRUCTURAL) and makes no R5 claim. Carried concerns are referenced by their MVP residual-concerns register identifiers (`MVP-RESIDUAL-CONCERNS-REGISTER-01.md`); full concern detail is in CL-D5.

---

## Matrix

| Area | Required determination | Classification | Basis (accepted evidence) | Qualification / carried concern |
|---|---|---|---|---|
| WS3-A | Qualified reference resolution and governance | **SATISFIED WITH QUALIFICATIONS** | WS3-A ACCEPTED AND COMPLETE WITH CARRIED CONCERNS; qualified `${...}` reference resolution with governance-safe binding; C-8a (unresolved interpolation) resolved and CLOSED within accepted WS3-A scope | Authoring ergonomics deferred to the declared-binding language phase (RC-WS3A-1, R-12); governance-boundary residual RC-WS3A-2 / MVP-GOV1-01 OPEN (R-13, R-15); C-8a closure explicitly did not establish join-selected result accessibility, interpolator-chain runtime consumption, persistent memory binding, declared-binding syntax or persona-specific value scopes |
| WS3-B | Participant and join-result accessibility | **SATISFIED WITH QUALIFICATIONS** | WS3-B accepted; participant-qualified and join-selected result access under ALL/FIRST/ANY/QUORUM implemented and evidenced (C-8b obligation WS3-C8B-01..10) | C-8b's FCQR Stream G row has not been currency-corrected post-acceptance (recommendation in CL-D6); underlying record governs per FCQR convention |
| WS3-C | Typed interpolator and filter consumption | **SATISFIED WITH QUALIFICATIONS** | WS3-C accepted; typed interpolator chains and filters consume resolved values with type preservation; RC-WS3C-1 (default/exists absence semantics) RESOLVED AND CLOSED by Authority determination (WS3-D Final Acceptance Disposition §4) | Chord language evolution for interpolation surface remains OPEN (RC-WS3C-2, R-22) |
| WS3-D1 | Memory governance | **SATISFIED WITH QUALIFICATIONS** | Governed memory access accepted in WS3-D: `memory.` reference resolution passes through governance mechanisms; refused values are not disclosed (CLI-A11 / CP-06 / SP-H4-04) | MVP governance concern RC-WS3A-2 / MVP-GOV1-01 remains OPEN and bounds the generality of the governance claim |
| WS3-D2 | Memory references | **SATISFIED** | `memory.` reference resolution accepted; slot-paired output and memory-write behaviour evidenced; retrieval consumed in later stages (integrated journey) | None carried beyond the general WS3-D residual set |
| WS3-D3 | Cross-execution persistence | **SATISFIED** | In-memory versus SQLite storage accepted; independent-process retrieval demonstrated (integrated journey, System Probe execution across a persistence boundary) | None. (Recovery/checkpointing is explicitly OUT OF SCOPE — persistence is not checkpointing, REC-P1; ADR-0162 remains IMPLEMENTATION PENDING) |
| WS3-D4 | Absence semantics | **SATISFIED** | Missing, null and empty-value treatment; `default` and `exists` accepted; typed fallback, chained transformation, provenance and replay evidenced; RC-WS3C-1 CLOSED | None carried |
| WS3-D5 | Canonical composition output | **SATISFIED** | Declarative composition output accepted; declared outputs trace-independent (CLI-A10 / CP-11); no-output compositions preserve accepted behaviour (CLI-A13 / CP-08) | None carried |
| WS3-D6 | CLI and programmatic presentation | **SATISFIED WITH QUALIFICATIONS** | H4 CLI alignment ACCEPTED WITH RESIDUAL CONCERNS: per-command `--output text\|json\|yaml` (Option C), T2 text presentation, backwards-compatible `--output-format`, explicit invalid-format failures | Single CLI-A qualification (CLI-A16, residuals R1–R4) preserved as R-26 — NOT promoted to PASS; R1/R2 out-of-schedule/pinned pending separate approval; R4 ratification reserved to the final WS-3 preservation act |
| WS3-D7 | End-to-end System Probe evidence | **SATISFIED** | Integrated journey 18 passing tests (14 DIRECT, 2 COMPOSED); SP-H4-01..05 end-to-end evidence through both canonical CLIs; no System Probe modification required or performed | Evidence classification preserved: IE-12 and IE-13 remain COMPOSED, never promoted to DIRECT |
| WS3-D8 | Provenance and replay attribution | **SATISFIED WITH QUALIFICATIONS** | Provenance retained across memory write, retrieval and transformation (E2E/IE family); replay attribution evidenced; replay-path exit behaviour assessed and dispositioned (CLI-A15, H4-D7) | Replay/recovery remain distinct (REC-P2): no recovery capability is claimed; concurrent-replay golden-digest preservation remains RC-WS4-5's concern (outside WS-3) |
| WS3-D9 | Fixture corpus | **SATISFIED WITH QUALIFICATIONS** | WS3 fixtures and parity matrix (CP-01..CP-12) green; chord-sanity 141/141 | Legacy test-estate population (golden single failure + `-k`-filtered legacy failures: HITL-3 M/N, admission pipeline, roundtrip G26) is the ledgered RC-WS3C-3 accepted-as-drift population — owned by maintenance/test-estate triage, NOT a WS-3 regression (R-23) |
| WS3-D10 | Documentation matrices | **SATISFIED** | `docs/examples-matrix.md`, `docs/walkthrough-matrix.md`, `docs/tutorials-matrix.md` updated additively with WS-3 content (see CL-D7); designator identifiers preserved; accepted evidence linked; recovery limitations documented; ECOS-J retains documentation ownership | The future docs-examples skill remains unimplemented (R-20, ECOS-J) |
| WS3-D11 | Regression and XM8 preservation | **SATISFIED WITH QUALIFICATIONS** | Full unit regression 10,541 passed / 12 skipped / 0 failed (exact baseline match); dark-pipeline 766/0; lockdown 18 failed / 3 passed / 385 subtests all attributed, zero unexplained drift; manifest digest unchanged | Consolidated XM8 re-freeze is PREPARED (READY FOR RE-FREEZE, XM8-D8) but NOT EXECUTED — preservation execution is the separate Authority act; see CL-D3 and CL-11 |

---

## Classification totals

- SATISFIED: 6 (WS3-D2, WS3-D3, WS3-D4, WS3-D5, WS3-D7, WS3-D10)
- SATISFIED WITH QUALIFICATIONS: 8 (WS3-A, WS3-B, WS3-C, WS3-D1, WS3-D6, WS3-D8, WS3-D9, WS3-D11)
- PARTIALLY SATISFIED: 0
- UNSATISFIED: 0

No area is classified UNSATISFIED. Every qualification maps to an explicitly recorded, individually owned concern in CL-D5 — no qualification is silently absorbed into a PASS.

## Boundary

This matrix is the Executor's assessment of accepted evidence. WS-3 closure itself is AUTHORITY-RESERVED (commission §13); the Executor does not self-certify closure (CL-18).
