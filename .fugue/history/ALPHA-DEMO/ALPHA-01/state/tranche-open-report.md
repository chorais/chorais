# ALPHA-DEMO:1 — Tranche Open Report

**Date:** 2026-11-22
**Skill:** fugue-tranche-open v1.9 (bound by fugue-governance core v1.0)
**Outcome:** ALPHA-DEMO:1 OPENED — DECOR-ALPHA-DEMO.1

---

## 1. Summary of the Transition

ALPHA-DEMO transitioned OPEN · INTER-TRANCHE → OPEN · ACTIVE-TRANCHE (ALPHA-DEMO:1) under Directive ALPHA-D1 and the ALPHA-DEMO:1 Activation Confirmation, both received verbatim 2026-11-22. The Authority Confirmation also confirmed the open-report defaults (personnel, N-R1, DECOR anchor, record locations, read-only protected-area posture) and added two :1 assessment requirements (memorability analysis; Perspective C Critical Path), recorded in DECOR Design/Extensions and session-log §4/§6.

## 2. Evidence Sources Examined (priority-ordered)

1. `.fugue/state/ALPHA-DEMO/` domain state (tranche-map, programme-inputs, programme-open-report) — no active-tranche conflict, no dormancy marker (directory listings, 2026-11-22)
2. `.fugue/history/ALPHA-DEMO/programme-charter.md` (charter + CT-1 + AD-A1 + AD-AMD-01), `programme-completion-model.md`, `programme-map.md`, `programme-debt-register.md`
3. `.fugue/history/ALPHA-DEMO/DIRECTIVE-ALPHA-D1.md` (authority record, verbatim)
4. `.fugue/programmes/INDEX.md` (registry consult, refresh 41 — ALPHA-DEMO OPEN · INTER-TRANCHE; ECOS OPEN · DORMANT)
5. `.fugue/fugue-config.yaml`, `.fugue/codebase-guide.md` (protected areas, conventions)
6. Repository signals: chorais `git log/status/ls-files` (baseline `bb596dbe` pushed; programme artefacts tracked); lattice `git log/status` (baseline `a48b2e4` pushed, tree clean)
7. `fugue-governance/SKILL.md`, `fugue-governance/decor-model.md` (binding)

## 3. Charter Provenance

TIER-2 — documentary substitutes (no successor charter can exist for a programme's first tranche): programme-charter.md Successor Recommendation + §5 scope + §8 AD-SC-1…12; programme-map.md topology row; programme-completion-model.md; Directive ALPHA-D1; Activation Confirmation (N-R1). Recorded in active-tranche.md and session-log §1.

## 4. Preconditions Disposition (five-state)

| # | Precondition | State | Evidence |
|---|---|---|---|
| P1 | Programme artefacts present & consumed | MET | history + state artefact sets; `git ls-files` tracked at `bb596dbe` |
| P2 | AP-6 baseline committed & recoverable | MET | chorais `bb596dbe` pushed; lattice `a48b2e4` pushed, tree clean (DIRECTIVE-ALPHA-D1.md §Execution Evidence) |
| P3 | ALPHA-D1 disposition complete | MET | Same; hygiene-only |

No A3 decisions required. No queue remained at end of Phase 3.

## 5. Authority Grants (verbatim)

- **A1:** none required — no standing pause names ALPHA-DEMO:1 or tranche-opening (debt register §B1–B9). All pauses carried forward.
- **A2:** Directive ALPHA-D1 ("Immediately proceed with: fugue-tranche-open / Programme: ALPHA-DEMO / Tranche: ALPHA-DEMO:1 / Title: Opening Readiness Review and Demonstration Gap Assessment / including the FM-M3 Authority Context Review") + Recommendation ("Yes, proceed with ALPHA-DEMO:1. But commit and push Lattice 7:1 first.") + Activation Confirmation ("STATUS: APPROVED FOR ACTIVATION"). Full verbatim text: `.fugue/history/ALPHA-DEMO/DIRECTIVE-ALPHA-D1.md` and `ALPHA-01/session-log.md` §5.
- **A3:** none required — all preconditions MET.

## 6. Contradictions Surfaced

None detected during opening. (CT-1 was resolved pre-open by the Authority's CT-1-RECONCILIATION-DETERMINATION; registry refresh 41 agrees with observed state.)

## 7. Confidence Score

**55 (MEDIUM)** — signals: Tier-2 provenance +5/−10; explicit closure/lineage evidence +15; complete verbatim grants +10; all preconditions MET +15; consistent lineage +10; startup-state/repository agreement +10. Hard gates (no active tranche, no dormancy, evidenced lineage, complete grants) all satisfied — decoupling rule intact. Disclosed substitution: programme-open artefacts (today) serve as the startup-state evidence base; no separate fugue-startup re-run exists for this programme domain.

## 8. Artefacts Created

Working state:
- `.fugue/state/ALPHA-DEMO/active-tranche.md` (authoritative marker; A1/A2/A3, preconditions, pauses, FM-M3 context, confidence)
- `.fugue/state/ALPHA-DEMO/tranche-decor.md` (staged five-section DECOR)
- `.fugue/state/ALPHA-DEMO/tranche-map.md` (ALPHA-DEMO:1 → `[>]` OPENED)
- `.fugue/state/ALPHA-DEMO/tranche-open-report.md` (this file)

Promoted programme records:
- `.fugue/history/ALPHA-DEMO/ALPHA-01/session-log.md`
- `.fugue/history/ALPHA-DEMO/ALPHA-01/DECOR.md` (Status: ACTIVE)
- `.fugue/history/ALPHA-DEMO/ALPHA-01/TRANCHE_OPEN_SUMMARY.md` (FM-M1, informational)

Results directory:
- `tests/results/ALPHA-DEMO/ALPHA-01/` (created, empty; renamed from Tranche-1 per AUTHORITY-RENAME-ALPHA-01, 2026-11-22)

Programme-record annotation:
- `.fugue/history/ALPHA-DEMO/programme-debt-register.md` §A1 — disposition note added (dispositioned by ALPHA-D1, executed 2026-11-22).

No other programme's or tranche's records were touched. No implementation artefacts were modified.

*End of open report.*
