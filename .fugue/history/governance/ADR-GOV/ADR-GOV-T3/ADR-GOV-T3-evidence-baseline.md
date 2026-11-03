# ADR-GOV-T3 Evidence Baseline
## Governance Evidence Expansion

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T3 |
| Document Type | Tranche Evidence Baseline |
| Subject | Authorised evidence for authority and programme governance evidence assessment (T3-D4) |
| Status | COMPLETE |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |

---

# 1. Purpose

This baseline authorises the evidence population against which the T3-D4 Authority and Programme Evidence Assessment will be conducted (TO-12…TO-17; EQ-01…EQ-06). Everything outside this baseline is inadmissible for the evidence assessment.

This baseline enumerates and locates. The deep inventory, classification and sufficiency analysis belong to T3-D4 (C-02/R2) — the baseline does not analyse.

---

# 2. Authorised Evidence Tiers

## Tier A — Accepted Governance Corpus (dependencies, never re-adjudicated)

| Artefact | Role |
|---|---|
| `.fugue/history/governance/ADR-GOV/ADR-GOV-T1/ADR-GOV-0101-draft.md` + `ADR-GOV-0101-AUTHORITY-01.md` | Lifecycle governance; OQ-0101-01…09 active |
| `.../ADR-GOV-T1/ADR-GOV-0102-draft.md` + `ADR-GOV-0102-AUTHORITY-01.md` | Artefact governance; OQ-0102-01…09 active |
| `.../ADR-GOV-T1/ADR-GOV-0103-draft.md` + `ADR-GOV-0103-AUTHORITY-01.md` | Review and challenge governance (AD-07 preservation; AD-08 codifiability criterion); OQ-0103-01…08 active |
| `.../ADR-GOV-T2/ADR-GOV-0105-draft.md` + `ADR-GOV-0105-AUTHORITY-01.md` | Open Question Record Governance (AD-01…AD-10; NA-01…NA-12; residual risks §6); OQ-0105-01…08 active |

Drafts are cited as "`ADR-GOV-010X-draft.md` (adopted governance per ADR-GOV-010X-AUTHORITY-01)".

## Tier B — Programme and Tranche Lifecycle Artefacts (behaviour evidence)

### T1 chain (`.../ADR-GOV-T1/`)

| Artefact | Role |
|---|---|
| `ADR-GOV-010X-draft-review.md`, `amendment-pack-01.md`, `amendment-verification-01.md`, `ratification-review.md` (×3 each) | Full review/amendment/ratification behaviour record |
| `ADR-GOV-0102-DR-01-disposition.md` | Register-defect disposition behaviour |
| `ADR-GOV-T1-Reconciliation-Report.md` | First observed tranche reconciliation; §4 consolidated OQ register |
| `ADR-GOV-T1-Closure-Assessment.md` | First observed closure assessment |
| `ADR-GOV-T1-CLOSURE-01.md` | First observed tranche closure act; carry-forward record; successor recommendation |
| `session-log.md`, `DECOR.md`, `TRANCHE_OPEN_SUMMARY.md` | First observed commission-driven tranche opening |
| `ADR-GOV-T1-programme-record.md`, `-shared-understanding.md`, `-evidence-baseline.md` | T1 framing artefacts |

### T2 chain (`.../ADR-GOV-T2/`)

| Artefact | Role |
|---|---|
| `ADR-GOV-0105-draft-review.md`, `amendment-disposition-01.md`, `amendment-pack-01.md`, `amendment-verification-01.md`, `ratification-review.md` | Full 0105 review/amendment/ratification behaviour record |
| `ADR-GOV-T2-Reconciliation-Report.md` | Second reconciliation; 34-OQ consolidation; open-question governance impact assessment |
| `ADR-GOV-T2-Closure-Assessment.md` | Second closure assessment; successor recommendations (0104/0106 REQUIRE ADDITIONAL EVIDENCE) |
| `ADR-GOV-T2-CLOSURE-01.md` | Second closure act; carry-forward record; deferred disposition-shaped governance |
| `session-log.md`, `DECOR.md`, `TRANCHE_OPEN_SUMMARY.md` | Second tranche opening |
| `ADR-GOV-T2-programme-record.md`, `-shared-understanding.md`, `-evidence-baseline.md` | T2 framing artefacts |

### Programme-level artefacts (`.../ADR-GOV/` and `.fugue/state/adr-gov/`)

| Artefact | Role |
|---|---|
| `ADR-GOV-programme-record.md` | Programme constitution in force; opening declaration state transitions (incl. inter-tranche states) |
| `ADR-GOV-charter.md` | Programme charter (§6 SP-01…SP-03; §7 domains; §8 weakly-evidenced concerns; §10 ADR disposition) |
| `.fugue/state/adr-gov/tranche-map.md` | Expected topology (expectation, not binding plan) |
| `.fugue/state/adr-gov/programme-open-report.md`, `programme-inputs.md` | Programme opening record |
| Stage commissions (draft review, amendment, ratification, reconciliation, closure, opening) | Recorded in the tranche session logs and history files they commissioned; authority behaviour record — single authority issuing named commissions per stage |

## Tier C — FM-M4 Historical Evidence (immutable, cited by path + locator)

All under `.fugue/history/governance/FM-M4/`:

| Artefact | Role |
|---|---|
| `fm-m4-governance-pattern-analysis.md` (D3) | Observed governance patterns |
| `fm-m4-governance-primitives-analysis.md` (D4) | 44 candidate primitives |
| `fm-m4-governance-model-analysis.md` (D5) | Single composition; binding variants; object scales |
| `fm-m4-governance-gap-analysis.md` (D6) | 32 gaps — origin of the weak-evidence determination for 0104/0106 |
| `fm-m4-governance-risk-analysis.md` (D8) | Risks incl. structural singularity |
| `fm-m4-governance-institutionalisation-assessment.md` (D9) | IC-01…IC-06 conditions |
| `fm-m4-governance-adr-programme-recommendation.md` (D10) | Staged sequencing rationale (§7.3) |
| `FM-M4-D11-AUTHORITY-01.md` | §6: 0104 CONDITIONALLY APPROVED (L237–241); 0106 CONDITIONALLY APPROVED (L285–289) |
| `FM-M4-RECONCILIATION-01.md`, `FM-M4-CLOSURE-01.md` | FM-M4 close-out; open-item transfer |
| `archive/fm-m4-evidence-review-adr-010{1..6}.md` | Six trail files (underlying observations) |

## Tier D — Open Question Population (context, not evaluation subject)

```text
OQ-0101-01 … OQ-0101-09    9 active — register in ADR-GOV-0101-draft.md
OQ-0102-01 … OQ-0102-09    9 active — register in ADR-GOV-0102-draft.md
OQ-0103-01 … OQ-0103-08    8 active — register in ADR-GOV-0103-draft.md
OQ-0105-01 … OQ-0105-08    8 active — register in ADR-GOV-0105-draft.md
Total: 34 active open questions
```

Under adopted governance (0105 AD-01…AD-07) these remain registered, preserved, traceable, owned and unresolved. T3 does not evaluate, resolve or re-register them; they appear in this baseline as continuity context and as part of the observed preservation behaviour already characterised by ADR-GOV-0105.

---

# 3. Evidence Surfaces for TO-12 (authority-related behaviour)

The following corpus locations constitute the authority-behaviour inventory surfaces. Their evidence classification is T3-D4's work:

- The five authority determination acts: FM-M4-D11-AUTHORITY-01; ADR-GOV-0101/0102/0103-AUTHORITY-01; ADR-GOV-0105-AUTHORITY-01 — findings, adoption scopes, explicit non-adoptions, dispositions
- The two tranche closure acts: T1-CLOSURE-01, T2-CLOSURE-01 — closure findings, carry-forward records, successor recommendations, effects
- Commission behaviour throughout: opening commissions, draft-review commissions, amendment dispositions, ratification-review commissions, reconciliation and closure commissions — single authority, named stage actions, Status: Authorised
- Inter-tranche state declarations in the programme record opening declaration
- The 0103 authority act §4 AD-08 codifiability sufficiency criterion and 0105 §4 AD-10 — authority's explicit treatment of evidence sufficiency as governance content
- D9 institutionalisation conditions IC-01…IC-06 (FM-M4 baseline against which change is measured)

---

# 4. Evidence Surfaces for TO-13 (programme-level and inter-tranche behaviour)

- Programme record opening-declaration state transitions (including two OPEN/INTER-TRANCHE passages)
- The two reconciliation → closure-assessment → closure-act sequences (complete, twice)
- Tranche map expectations vs realised tranche identities (T-1→T1, T-2→T2, T-3→T3 refinement)
- Charter domain separation (§7) and its observance across two tranches
- Carry-forward records as the observed between-tranche transfer mechanism (IC-D surface)
- The T2-CLOSURE-01 successor recommendation behaviour — recommendation recorded without scope creation

---

# 5. Key Locators (verified)

## FM-M4-D11-AUTHORITY-01 §6 (conditional approvals)

```text
0104 CONDITIONALLY APPROVED   L237–241
0106 CONDITIONALLY APPROVED   L285–289
0105 condition text           L274 (verbatim; discharged by 0105)
```

## D6 gap groups (fm-m4-governance-gap-analysis.md)

```text
GG-02…GG-08   absent/uncodifiable areas    L41–51
GG-09…GG-12   weakly evidenced areas       L54–60
GG-20…GG-26   variant-related gaps         L75–84
```

## D8 risk locators (fm-m4-governance-risk-analysis.md)

```text
S-01 L39   S-02 L42   S-06 L46   S-07 L47
F-01 L56   F-06 L61   FR-02 L88  FR-07 L94
structural singularity  §7.1 L122
```

## D10 (fm-m4-governance-adr-programme-recommendation.md)

```text
§7.3 staged sequencing   L216–222
```

---

# 6. Weakly-Evidenced Concerns (visibility requirement)

```text
IC-A  Authority Continuity      — weakly evidenced (single-authority population)
IC-B  Authority Variation       — weakly evidenced (no observed transitions)
IC-C  Binding Selection Rules   — weakly evidenced
IC-D  Between-Cycle Governance  — weakly evidenced
IC-E  Governance Measurement    — weakly evidenced
```

IC-A, IC-B and IC-D are TO-14's re-evaluation subjects — their status after T3-D4 may remain weakly evidenced, and that is a valid outcome (TO-15). IC-C and IC-E remain carried and visible. None may be silently resolved (Charter §8).

---

# 7. Inadmissible Evidence

- ECOS governance or state artefacts
- `.fugue/state/` root files (prior programme)
- Any post-hoc content not recorded in the artefacts above
- FM-M4, T1 or T2 records as amended or reinterpreted — citation only, verbatim locators
- Analytical destination mappings treated as governance (per 0105 evaluation: recorded, non-governance)
- Session conversation content not captured in a recorded artefact

---

# 8. Baseline Integrity

This baseline is a tranche-level record. Amendments during T3 (e.g. new evidence admitted by an authority commission) shall be recorded as addenda within this file while T3 is open, each citing its authority.

---

End of Evidence Baseline