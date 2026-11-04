# ADR-GOV-CLARIFICATION-01 — Programme State Domain Normalisation

**Programme:** Repository Governance Clarification (top-level; not owned by any programme)
**Type:** Governance Clarification — repository structure only
**Status:** PROPOSED → **EXECUTED** under the authority directive "Proceed with ADR-GOV-CLARIFICATION-01" (adoption via execution; authority ratification confirmable later, per the D4 PROPOSED→ratified precedent in ADR-SKILLS AS-T1)
**Authority:** Repository Governance Clarification (user directive, verbatim commission, 2026-11-04)
**Execution Date:** 2026-11-04
**Registry:** `.fugue/programmes/INDEX.md` refresh 10

---

## 1. Purpose

Normalise repository state ownership so that every governed programme owns an
isolated state domain `.fugue/state/<programme-id>/`, eliminating the
mixture of programme-owned state and ECOS-specific state that previously
resided directly beneath `.fugue/state/`.

The pattern was established and exercised by the ADR-SKILLS programme
(`.fugue/state/adr-skills/` — active-tranche, tranche-map, programme-state,
closure records, programme-local reports), which proved easier to reconcile,
archive and retire than earlier root-level state ownership. This clarification
records the pattern as the repository rule and migrates ECOS onto it.

**Scope boundary:** repository structure only. No lifecycle semantics, no
authority semantics, no tranche semantics changed.

## 2. Clarification Rules

- **State Domain Rule.** Every governed programme owns a dedicated state
  domain `.fugue/state/<programme-id>/` (examples: `.fugue/state/ecos/`,
  `.fugue/state/adr-skills/`, `.fugue/state/adr-gov/` if required by
  programme activity).
- **Ownership Rule.** State ownership belongs to the **programme** — not to
  a tranche, work unit, or feature. Tranches operate within programme state;
  they do not own independent top-level state roots.
- **Governance implication.** Governed Work → Programme → Programme State
  Domain → Tranche → Execution. A programme is the normal container for
  governed work.

Recorded normatively in `.fugue/FUGUE_ARCHITECTURE_V1.md` §3.1 (Programme
State Domains).

## 3. Commissioned Work — Execution Evidence

### CL-01 ECOS State Reorganisation — EXECUTED

ECOS-owned state relocated from the `.fugue/state/` root into
`.fugue/state/ecos/`:

| Artefact | Old location | New location |
|---|---|---|
| Programme open report | `.fugue/state/programme-open-report.md` | `.fugue/state/ecos/programme-open-report.md` |
| Prior tranche (inter-tranche reference) | `.fugue/state/prior-tranche.md` | `.fugue/state/ecos/prior-tranche.md` |
| Tranche map | `.fugue/state/tranche-map.md` | `.fugue/state/ecos/tranche-map.md` |
| Programme inputs | `.fugue/state/programme-inputs.md` | `.fugue/state/ecos/programme-inputs.md` |
| ECOS Readiness evidence set (archived ECOS-specific working state — historical context, not live programme state) | `.fugue/state/ecos-readiness/` | `.fugue/state/ecos/ecos-readiness/` |

**Left in place at the `.fugue/state/` root (not ECOS-owned):**
`programme-close-report.md` and `programme-close-checklist.md` — HITL-3
retirement records (2026-10-14) held in place, as documented in the registry.

**Untouched domains:** `.fugue/state/adr-gov/` (OPEN · DORMANT),
`.fugue/state/adr-skills/` (CLOSED · RETIRED, held in place),
`.fugue/state/fm-m5/` (CLOSED · RETIRED, held in place),
`.fugue/state/fm-29-validation/` (adjacent working-state domain, not a
programme).

### CL-02 Reference Normalisation — EXECUTED

Live surfaces updated (only references affected by relocation):

| Surface | Change |
|---|---|
| `.fugue/programmes/INDEX.md` | ECOS row inter-tranche/tranche-map locators → `.fugue/state/ecos/…`; ECOS row placement note rewritten (programme state domain, relocated 2026-11-04); NOT-OPENED note locator → `.fugue/state/ecos/tranche-map.md`; adjacent-domains section updated (`ecos-readiness` path; "Root-level ECOS working state" paragraph replaced with "ECOS programme state domain"); refresh 10 appended |
| `.fugue/state/ecos/tranche-map.md` | Relocation annotation header added; cross-reference in `prior-tranche.md` updated |
| `.fugue/state/ecos/prior-tranche.md` | Relocation annotation header; self-locator and tranche-map locator updated to `.fugue/state/ecos/` |
| `.fugue/state/ecos/programme-inputs.md` | Relocation annotation header; S3 locator (`ecos-readiness`) and S5 locator (inter-tranche state → `.fugue/state/ecos/`, FM-29 workspace noted as remaining at `.fugue/state/fm-29-validation/`) updated |
| `.fugue/state/ecos/programme-open-report.md` | Relocation annotation header; §3 discovery-catalogue locator and §8 "Working state" locator updated |
| `.fugue/project-roadmap.md` | Phase-9 evidence locator (prior-tranche) and Appendix A programme-state corpus locators (prior-tranche, tranche-map) → `.fugue/state/ecos/…` with relocation annotations |
| `docs/design/resolution/ecos-resolution-alignment-guide.md` | L5 evidence-base locator → `.fugue/state/ecos/tranche-map.md` L106–129 (line range adjusted for the relocation header; old range L100–123 recorded) |

**Deliberately NOT rewritten (frozen/historical — were true when written):**
all `.fugue/history/**` (including ECOS-A…ECOS-D records and preserved
`state/` copies), `archive/conversation_history/**`,
`.fugue/HISTORY_MIGRATION_REPORT.md`, retired state domains
(`adr-skills/`, `fm-m5/`, `fm-29-validation/`, `adr-gov/`), and registry
refresh-log entries 1–9. Legacy locators in these records resolve through
the mapping table in §4 below.

### CL-03 Governance Constitution Update — EXECUTED

- `.fugue/FUGUE_ARCHITECTURE_V1.md` — new §3.1 **Programme State Domains**:
  state ownership, programme responsibility, tranche relationship, expected
  directory layout, root-level-state rule, and explicit scope note (no new
  lifecycle/authority semantics; FM-M6 remains a recorded future concern).
- Skills — bounded, additive notes only (no semantic, lifecycle or
  behavioural changes; the skills already accommodated programme-local
  placement — ADR-SKILLS ran on `.fugue/state/adr-skills/` unmodified via
  documented substitution):
  - `.agents/skills/fugue-startup/SKILL.md` — domain-resolution note after version block
  - `.agents/skills/fugue-tranche-open/SKILL.md` — domain-resolution note after Phase-0 state-path block
  - `.agents/skills/fugue-reconcile/SKILL.md` — domain-resolution note after Fundamental Rules state-path paragraph
  - `.agents/skills/programme-open/SKILL.md` — note that programme-open output paths are created within the opening programme's state domain

### CL-04 Existing Programme Verification — EXECUTED

| Programme | Verification |
|---|---|
| **ADR-SKILLS** | **Compliant.** State domain `.fugue/state/adr-skills/` pre-dated this clarification (established at programme open); retired in place at ADR-SKILLS-CLOSE-01. Unmodified by this clarification. |
| **ECOS** | **Compliant after migration.** All ECOS operational state now within `.fugue/state/ecos/`; no ECOS-owned state remains at the `.fugue/state/` root. ECOS remains OPEN · INTER-TRANCHE — no state transition occurred. |
| **ADR-GOV** | **Unaffected.** Domain `.fugue/state/adr-gov/` untouched; OPEN · DORMANT posture unchanged. |
| **FM-M5** | **Unaffected.** Archival state `.fugue/state/fm-m5/` untouched; CLOSED · RETIRED posture unchanged. |

## 4. Legacy Locator Mapping Table

References written before this clarification resolve as follows:

| Legacy locator (pre-2026-11-04) | Current locator |
|---|---|
| `.fugue/state/tranche-map.md` (ECOS context) | `.fugue/state/ecos/tranche-map.md` |
| `.fugue/state/prior-tranche.md` (ECOS context) | `.fugue/state/ecos/prior-tranche.md` |
| `.fugue/state/programme-inputs.md` (ECOS context) | `.fugue/state/ecos/programme-inputs.md` |
| `.fugue/state/programme-open-report.md` (ECOS context) | `.fugue/state/ecos/programme-open-report.md` |
| `.fugue/state/ecos-readiness/` | `.fugue/state/ecos/ecos-readiness/` |
| `.fugue/state/` (root, ECOS working state) | `.fugue/state/ecos/` |
| `.fugue/state/programme-close-report.md` / `programme-close-checklist.md` | Unchanged (HITL-3 retirement records held in place) |
| `.fugue/state/adr-skills/`, `.fugue/state/fm-m5/`, `.fugue/state/adr-gov/`, `.fugue/state/fm-29-validation/` | Unchanged |

Historical records referencing the legacy paths remain as-written; this table
is the resolution surface.

## 5. Explicit Non-Goals — Honoured

Not done: no programmes created; no tranches created; no ECOS work opened; no
lifecycle semantics modified; no authority semantics modified; no programme
definitions modified; FM-M6 not opened; governance not redesigned beyond the
documented structure rule; `docs/adr/` untouched; global `~/.agents/skills/`
untouched.

## 6. Success Criteria Assessment

| Criterion | Result |
|---|---|
| ECOS state relocated | ✅ CL-01 — five artefacts/groups moved; root cleared of ECOS state |
| References updated | ✅ CL-02 — 7 live surfaces updated; frozen records intentionally preserved |
| Governance documentation updated | ✅ CL-03 — constitution §3.1 + 4 skill notes |
| No broken locators | ✅ Live locators verified; legacy locators resolve via §4 mapping table |
| No semantic changes | ✅ No lifecycle/authority/tranche semantics touched |
| No authority changes | ✅ Authority ownership unchanged; no authority acts created |
| No lifecycle changes | ✅ ECOS remains OPEN · INTER-TRANCHE; no programme or tranche state transitioned |

## 7. Execution Verification

- `git status` after execution shows changes confined to: the four skills
  (additive notes), `.fugue/FUGUE_ARCHITECTURE_V1.md`, `.fugue/programmes/INDEX.md`,
  `.fugue/project-roadmap.md`, `docs/design/resolution/…alignment-guide.md`,
  and the state relocation (old paths deleted, `.fugue/state/ecos/` added).
- Relocated files carry relocation annotation headers pointing back to this record.
- Registry refresh 10 (R-2 write point: this repository governance act)
  documents the relocation without amending refresh-log entries 1–9.

## 8. Record Standing

This is a repository-level governance clarification record, held in the
governance history root (`.fugue/history/governance/`) — not inside any
programme directory. ADR-GOV remains OPEN · DORMANT and is not modified by
this clarification.

**ADR-GOV-CLARIFICATION-01 — Status: EXECUTED (2026-11-04), pending authority ratification if separately directed.**

End of record.