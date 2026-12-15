# RAT-D6 — Implementation Commission Scope and Surface Schedule

**Status:** COMPLETE — scope prepared; implementation NOT begun (ratification §14 boundary: governance-skill modification begins only under the separately issued commission).
**Authority basis:** ratification disposition §6 (R-4 Option A), §14; Addendum FM-M8-SKILL-DISTRIBUTION-01 (dual-repository binding).
**Commission prepared:** `AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-01.md` (DRAFT FOR AUTHORITY ISSUE, same directory).

## 1. Scope

Operationalise the ratified FM-M8 directive (RAT-D2) through **bounded amendment of existing Fugue governance skills and supporting instructions** (Option A). No new skill, record class, disposition process or approval hierarchy.

## 2. Chorais integration surfaces (ratification §6)

| # | Surface | Role in FM-M8 operationalisation |
|---|---|---|
| S-1 | `.agents/skills/fugue-governance/SKILL.md` | Record-class/work-state boundaries; §8/§9 subsection per FM-D9 impact matrix |
| S-2 | `.agents/skills/fugue-governance/work-model.md` | Session-log rules S-1..S-5 (L77–80 region currently binds session-log) |
| S-3 | `.agents/skills/fugue-tranche-open/SKILL.md` | Alignment rules A-1..A-4 cross-reference; anti-bleed consistency (L574–586 region) |
| S-4 | `.agents/skills/fugue-reconcile/SKILL.md` | Preservation/retirement gates H/R cross-reference in reconciliation procedure |
| S-5 | `.fugue/work/README.md` | PWA-1..8 working-surface rules; E-2 narrow working-surface request pointer |

**Configuration:** `.fugue/fugue-config.yaml` — **no change authorised**; any necessity discovered during implementation returns an exact proposal for Authority consideration (ratification §6).

## 3. Fugue distribution counterpart surfaces (Addendum §3) — paths VERIFIED 2026-12-15

| Chorais integration | Fugue distribution counterpart (verified to exist) |
|---|---|
| `.agents/skills/fugue-governance/SKILL.md` | `/Users/calum.shaw-mackay/dev/fugue/agents/fugue-governance/SKILL.md` ✓ |
| `.agents/skills/fugue-governance/work-model.md` | `/Users/calum.shaw-mackay/dev/fugue/agents/fugue-governance/work-model.md` ✓ |
| `.agents/skills/fugue-tranche-open/SKILL.md` | `/Users/calum.shaw-mackay/dev/fugue/agents/fugue-tranche-open/SKILL.md` ✓ |
| `.agents/skills/fugue-reconcile/SKILL.md` | `/Users/calum.shaw-mackay/dev/fugue/agents/fugue-reconcile/SKILL.md` ✓ |
| `.fugue/work/README.md` | No equivalent governed document identified in `fugue/agents/` — remains **Chorais-specific** per Addendum §3; counterpart absence to be documented in SD-D2, not silently normalised |

Repository-specific notes discovered at schedule time (to be re-verified at implementation):

- The Fugue distribution skills live under `fugue/agents/` (no leading dot, no `skills/` subdirectory) — confirmed intentional per Addendum §1.
- The `fugue/agents/` directory is currently **untracked in the Fugue repository's git index** (`?? agents/` at HEAD `cb03c2f`). FM8-SD-12 (Git provenance per repository) will therefore require a local commit in the Fugue repo as part of implementation; **no remote push** (FM8-SD-13).
- The Fugue repo also contains `fugue-governance/` subdirectories (`contracts/`, `governance/`, `procedures/`) whose contents may reference work-state rules — the implementation commission shall inspect for consistency surfaces beyond the four files before amending (Addendum §5: existing distribution procedures take precedence).

## 4. Acceptance gates carried into the commission

- Ratification §14 matrix: FM8-I01..FM8-I16 (all mandatory).
- Addendum §6 matrix: FM8-SD-01..FM8-SD-14 (all mandatory; Chorais-local success alone does not satisfy acceptance).

## 5. Required pre-modification controls (ratification §14)

Record current skill and configuration digests; identify exact permitted surfaces; verify skill-maintenance conventions; prepare minimal amendments; preserve behaviour outside FM-M8; establish migration/regression tests; confirm specialised-lifecycle compatibility; record rollback and preservation requirements.

## 6. Publication boundary (Addendum §9)

Local implementation and validation only in both repositories. No remote pushes, package publication, end-user distribution, release tagging, unrelated skill upgrades, or architecture changes.
