# CL-D2 — End-to-End Realisation Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01 (§4, §11 CL-D2)
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Workstream:** WS-3
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-15 · **Implementation authority:** NONE

## Determination

**WS-3 COMBINED CAPABILITIES: R4 RUNTIME-REALISED.**

The combined WS3-A through WS3-D capabilities — qualified reference resolution, participant and join-result accessibility, typed interpolator and filter consumption, governed memory access, `memory.` references, cross-execution persistence, absence semantics (`default` / `exists`), declarative composition output, CLI and programmatic presentation, and provenance/replay attribution — are realised in the running runtime and demonstrated through real Chord execution with real System Probe invocation across an independent persistence boundary.

**No R5 END-USER-REALISED determination is made.** Per commission §4, no unsupported R5 claim is permitted. R5 is not claimed because:

1. **CLI-A16 residual (R-26)** — the single H4 qualification is preserved, not promoted; a bounded CLI help/behaviour qualification remains explicitly owned. Acceptance boundary from the H4 CLI Acceptance Disposition §6: residuals affecting output correctness, governance refusal, type preservation, CLI compatibility or exit-code integrity must return for additional Authority decision before final WS-3 closure. The recorded R-26 classification (no behavioural defect in the ratified scope) preserves that boundary without upgrading it.
2. **Entry-point parity precedent** — RC-WS4-4 establishes the programme's R5 convention: equivalent execution through all accepted entry points must be demonstrated before an R5 claim. The WS-3 parity evidence covers the two canonical run commands (CP-01..CP-12) plus programmatic paths; a broad end-user entry-point parity exercise has not been commissioned.
3. **Evidence classification discipline** — the accepted integrated journey preserves IE-12 and IE-13 as COMPOSED (§3 of the hardening acceptance; reaffirmed by the WS3-D Final Acceptance Disposition §2). Composed evidence is never promoted into direct observation.

## Evidence-class breakdown (commission §4)

| Class | Meaning | WS-3 population |
|---|---|---|
| **DIRECT** | Directly executed integrated evidence | Integrated journey tests IE-01..IE-11, IE-14, IE-15, IE-16 (14 tests) — real Chord source → System Probe → governed memory write → independent-process retrieval → transformation → declared output → CLI presentation |
| **COMPOSED** | Composed from separately verified elements | IE-12, IE-13 (2 tests) — preserved as COMPOSED per accepted classification |
| **COMPONENT** | Component/unit-level verification | Full unit regression 10,541 passed / 12 skipped / 0 failed (exact baseline match); WS3 conformance suites 238 passed / 46 subtests across 13 modules; CLI parity matrix CP-01..CP-12 (18 tests); SP-H4-01..05 (6 tests); H1/H2/H3/H4 packages |
| **STRUCTURAL** | Static/structural verification | XM8 lockdown 18 failed / 3 passed / 385 subtests — all 18 failing paths attributed, zero unexplained; manifest digest unchanged (`c29c6aeb…`, 397 members); digest re-verification of all 18 drift paths plus the five unpinned H4 surfaces (live-verified, zero drift since H4 close-out) |

## Classification discipline

The distinction between the four classes is **binding** and is preserved exactly as accepted. The Executor has not promoted composed evidence into direct observation, component evidence into integrated evidence, or structural verification into any realised-level claim. The WS3-D Final Acceptance Disposition §2 accepted this discipline ("The Authority recognises these capabilities as R4 RUNTIME-REALISED. No broader R5 determination is made."); this assessment reproduces it without extension.

## Recovery exclusion

R4 realisation of persistence does NOT extend to recovery. ADR-0162 (ratified with conditions) remains IMPLEMENTATION PENDING; REC-P1 (persistence is not checkpointing) governs: the accepted cross-execution memory retrieval does not establish suspension, rehydration or safe-restart capability, and no recovery test (REC-01..REC-14 / REC-G1..G12) is represented as passing.
