# DPI-WP-1 / W1 — Governance Inventory

**Work Package:** DPI-WP-1 (Demonstration Provenance Integrity)
**Stream:** DPI-W1 — Governance Inventory
**Authority Basis:** DPI-WP-1-COMMISSION-01
**Classification:** Inventory Evidence (read-only survey; no records modified)
**Date:** 2026-11-24
**Counts verified:** 2026-11-24, repository root `chorais`

---

## 1. Purpose

Catalogue the candidate authoritative governance sources that the DPI-A
Governance Record Surface may expose. This inventory is a survey of what
already exists (T-4); it creates no records and modifies nothing (AC-6).

Allow-list eligibility is classified per source: the surface must traverse
only fixed record-class roots, never arbitrary filesystem paths.

---

## 2. Source Estate (`.fugue/`)

The governance estate lives at repository root under `.fugue/`. Observed
structure (verified 2026-11-24):

```text
.fugue/
├── history/     — immutable historical records (T-3 corpus)
├── programmes/  — programme index
├── state/       — active programme/tranche state
├── work/        — working artefacts (candidates, extraction)
├── future/      — unestablished future-direction notes
└── root docs    — architecture, config, roadmap, maps
```

### 2.1 History Root — `.fugue/history/`

| Record Class | Location | Verified Count | DPI-A Eligible | Notes |
|---|---|---|---|---|
| Authority determinations | `history/**/AUTHORITY-*.md` | 28 | YES | The authoritative decision corpus (WS closures, P6/P7, AL:1/AL:2, programme open). |
| Tranche/programme record sets | `history/<PROGRAMME>/*.md` | 2,038 files across 24 programme dirs | YES (per-programme root) | Includes closures, evidence, completion records. |
| Session logs | `history/**/*session-log*.md` | 190 files | YES | Append-only execution history. |
| History root misc | `history/*.md` (root level) | 1 | NO | Single root file; not a governance record class. |

Programme directories present (with markdown counts): ALPHA-DEMO (53),
BRANCH-0_core-runtime (209), CIET-2.5 (16), CIET-2.6 (8),
CIET-2.9_cognition-engine-integration-tests (56), CIET-2.10 (121),
DEMO-ALIGNMENT (55), DX-developer-experience (0), ECOS-ecosystem-expansion
(1150), GOV-governance-integration (0), HITL (37),
HITL-2_initial-integration (1), HITL-3 (144), PERSONA_capability-routing (0),
RC-Journey (3), RC-release-candidate (0), REGRESSION_concerns (2),
RELEASE-V1.0_path (1), SUTARTI_distributed-runtime (0),
B3_observability-milestone (0), COMPILER_regeneration (0),
VERIFICATION_safety-compliance (0), general-misc (1), governance (238).

### 2.2 DEMO-ALIGNMENT Programme Corpus

The programme of record for DPI-WP-1:

| Record Class | Location | Count | Notes |
|---|---|---|---|
| Authority determinations | `history/DEMO-ALIGNMENT/AUTHORITY-*.md` | 15 | AD-DA-01..03, AL:1 (WS1/WS3/P6/P7 chain incl. WP7), AL:2 closure, programme open. |
| Tranche record sets | `history/DEMO-ALIGNMENT/DEMO-AL-1/` | 12 | WS-1, WS-3, P6, P7, Phase-4 completion bundle. |
| Tranche record sets | `history/DEMO-ALIGNMENT/DEMO-AL-2/` | 12 | Beat inventory, methodology, E-2/E-3A/final-cycle completions, closure bundle. |
| Programme records | `history/DEMO-ALIGNMENT/programme-*.md` | 4 | charter, completion-model, debt-register, map. |
| Work-package session log | `history/DEMO-ALIGNMENT/DPI-WP-1/session-log.md` | 1 | This work package's append-only log (§1 = commission receipt). |

### 2.3 Programmes Index — `.fugue/programmes/`

| Record Class | Location | Count | Notes |
|---|---|---|---|
| Programme index | `programmes/INDEX.md` | 1 | YES — programme registry entry point. |

### 2.4 State Root — `.fugue/state/`

Active state (mutable; exposure must clearly distinguish state from
immutable history):

| Record Class | Location | Count | DPI-A Eligible | Notes |
|---|---|---|---|---|
| DEMO-ALIGNMENT state | `state/DEMO-ALIGNMENT/` | 4 | YES | prior-tranche, programme-inputs, programme-open-report, tranche-map. |
| Other programme states | `state/ALPHA-DEMO, adr-gov, adr-skills, ecos, fm-29-validation, fm-m5, fm-m6` | 6+7+10+10+5+9+5 | YES (read-only view) | Active governance state. |
| State root files | `state/*.md` | 4 | YES | Read-only view of current state records. |

### 2.5 Work Root — `.fugue/work/`

| Record Class | Location | Count | DPI-A Eligible | Notes |
|---|---|---|---|---|
| Work artefacts | `work/` (adr-candidates, adr-extraction, tranche-candidates, README, misc) | 122 files | LIMITED | Working estate, not ratified records. Expose only with an explicit "working artefact — not a ratified record" class marker, or defer. Decision in W3. |

### 2.6 Future Root — `.fugue/future/`

| Record Class | Location | DPI-A Eligible | Notes |
|---|---|---|---|
| Future-direction notes | `future/{dx,ecos,gov,post-1.0,rc,unestablished}/` | NO | Explicitly unestablished direction material; outside governance record scope for this surface. Excluded from allow-list. |

### 2.7 Root Governance Docs

| Record | Location | DPI-A Eligible | Notes |
|---|---|---|---|
| Fugue architecture | `.fugue/FUGUE_ARCHITECTURE_V1.md` | YES | Governing methodology document. |
| Configuration | `.fugue/fugue-config.yaml` | YES | Configuration evidence. |
| Repository map | `.fugue/repository-map.md` | YES | Orientation record. |
| Project roadmap | `.fugue/project-roadmap.md` | YES | Roadmap positioning (non-authoritative per Governance Core §8). |
| Other root reports | `.fugue/HISTORY_MIGRATION_REPORT.md`, `PROJECT-ROADMAP-INTEGRATION-PROPOSAL.md`, `READINESS_DETERMINE_PROJECT_ARTEFACT_INTEGRATION_REPORT.md`, `ROADMAP_ADDENDUM_CR1_RESOLUTION.md`, `codebase-guide.md` | YES (classified as reports) | Historical/integration reports; immutable corpus members. |

---

## 3. Governance Controls Deriving From This Inventory

1. **Allow-list roots (proposed for W3):** the surface may traverse only:
   - `history/` (immutable corpus; record classes: `AUTHORITY-*`,
     programme record sets, session logs)
   - `programmes/` (index)
   - `state/` (current state, clearly labelled as state, not history)
   - named root docs listed in §2.7
   - Explicit exclusions: `work/` (unless later classified),
     `future/`, `.git`, `outputs/` (owned by DPI-B), any dotfile or
     symlink escaping the corpus.
2. **Immutability (T-3/AC-6):** every DPI-A route is GET-only; the surface
   displays record content but never writes, renames, or moves it.
3. **State vs history labelling:** state records must be presented as
   current state; history records as immutable historical evidence. The
   distinction is part of the record-class metadata, not an inference.
4. **Counts as evidence:** counts in this document were verified by
   directory survey on 2026-11-24 and are the baseline the surface's
   inventory endpoints should reconcile against (any variance = variance,
   not silently corrected data).

---

## 4. Open Items For W3

- W3 must decide the disposition of `.fugue/work/` (expose with class
  marker vs exclude). Default proposal: exclude from v1 allow-list;
  revisit under DEMO-AL:4 intake if demonstration need arises.
- Trace schema cataloguing is owned by W2 (`DPI-PROVENANCE-INVENTORY.md`).

---

**END OF W1 INVENTORY**
