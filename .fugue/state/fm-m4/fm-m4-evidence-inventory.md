# FM-M4 Evidence Inventory
## Governance Methodology Discovery and Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | Fugue Methodology (FM) |
| Tranche | FM-M4 |
| Document Type | Evidence Inventory |
| Status | Baseline Established (Working State) |
| Authority | FM-M4 Programme Record |
| Record Class | Working State (`.fugue/state/fm-m4/`) |
| Stage | Evidence Review Preparation |
| Classification | Constitutional |
| Discipline | Inventory before analysis; hypotheses remain unproven |

---

# 1. Evidence Summary

FM-M4 is preparing for **Governance Evidence Review**. This inventory establishes the evidence baseline by locating, verifying and classifying every evidence source defined in the FM-M4 Evidence Catalogue (`.fugue/history/governance/FM-M4/FM-M4-evidence-catalogue.md`).

Headline findings:

- **Primary Evidence is complete.** All six ADRs (ADR-0101 through ADR-0106) exist in `docs/adr/`, are `Status: Ratified`, and are committed to git with their ratification packages.
- **Governance Evidence is substantially present.** Every GE category in the Evidence Catalogue has at least one located artefact. Structural variation exists across the six ADR lifecycles (detailed in §3 and Appendix B) — this variation is itself evidence of governance maturation and must not be normalised away.
- **Three conflicts were detected** during baseline formation, including a material mislabeling of Primary Evidence subjects in the Evidence Catalogue (C-01). These are recorded first-class in Appendix B and must be dispositioned before analysis begins.
- **The FM-M4 Programme Record and Tranche Charter are not present in the repository**; they exist in conversation record only (C-03).

Confidence in this inventory:

```text
Confidence Score: 88
Confidence Level: HIGH

Basis: Every inventory entry below was verified by direct repository
observation (directory listing, file read, grep, git) during this
session. No entry relies on assumption. The readiness determination
carries residual uncertainty from three unresolved conflicts, reflected
in the READY_WITH_GAPS state rather than in this score.
```

---

# 2. Consistency Validation (Charter ↔ Programme Record ↔ Shared Understanding ↔ Evidence Catalogue)

## 2.1 Consistent Points (Fact, verified by direct comparison)

| Dimension | Charter | Programme Record | Shared Understanding | Evidence Catalogue | Verdict |
|---|---|---|---|---|---|
| Purpose (methodology analysis, not architecture) | §1 | §1 | §1, B-01 | §1 | CONSISTENT |
| ADR programme treated as read-only evidence | §1, §5 | §6.4 | B-03 | §12 | CONSISTENT |
| ECOS ≠ FM-M4 separation | §4 | §3 | B-02 | — (implicit) | CONSISTENT |
| FM-M4 working state at `.fugue/state/fm-m4` | — | §3.1 (standing override) | B-05 | — | CONSISTENT |
| Evidence → Analysis → Model → Recommendation discipline | §9 execution sequence | §2 | §5 (hypotheses unproven) | §2 | CONSISTENT |
| Candidate-only outputs; no binding governance | §11 | §10, §13 | B-04 | §7 (Derived Evidence) | CONSISTENT |
| Hypotheses GP-H1…H7 ↔ EH-01…EH-07 | — | — | §5 | Initial Evidence Hypotheses | CONSISTENT (1:1 correspondence, minor rewording) |

## 2.2 Inconsistent Points

Three conflicts detected. Recorded first-class in **Appendix B**; summarised here:

- **C-01 (material):** Evidence Catalogue PE-02 through PE-06 subject labels contradict the authoritative Topic→ADR mapping and the actual ADR files.
- **C-02 (moderate):** Evidence Catalogue §11 declares Governance Evidence uniformly "AVAILABLE"; repository verification shows structural non-uniformity across the six ADR lifecycles.
- **C-03 (procedural):** The FM-M4 Programme Record and Tranche Charter are not present in the repository.

---

# 3. Primary Evidence Inventory

All six catalogue Primary Evidence items (PE-01 … PE-06) located and verified. **Important:** the actual ADR subjects differ from the Evidence Catalogue's subject labels for PE-02–PE-06 (Conflict C-01). The table below records the *verified* subject from each ADR file itself, which matches the authoritative Topic→ADR mapping (`.fugue/history/ECOS-ecosystem-expansion/PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md` §4–§5).

| ID | Catalogue Subject (as written) | Verified Subject (ADR file L1–L2) | Repository Path | Status (verified) | Provenance |
|---|---|---|---|---|---|
| PE-01 | Plugin Distribution Manifest Identity | Plugin Distribution, Manifest & Identity | `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md` | Ratified (L4, §1) — AD-ADR-0101-RATIFICATION-01, 2026-10-27 | ADR-A, Topic 1 |
| PE-02 | Plugin Capability Declaration Governance | Capability & Trait Architecture | `docs/adr/ADR-0102-capability-trait-architecture.md` | Ratified (L4) — AD-ADR-0102-RATIFICATION-01, 2026-10-27 | ADR-B, Topic 2 |
| PE-03 | Plugin Discovery and Resolution Governance | Resource Architecture | `docs/adr/ADR-0103-resource-architecture.md` | Ratified (L4) — AD-ADR-0103-RATIFICATION-01, 2026-10-27 | ADR-C, Topic 3 |
| PE-04 | Plugin Scheduling and Execution Governance | Resolution, Selection, Admission & Candidate Sets | `docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md` | Ratified (L4) — AD-ADR-0104-RATIFICATION-01, 2026-10-27 | ADR-D, Topic 5 |
| PE-05 | Plugin Governance and Authority Boundaries | Provenance, Trust & Integrity | `docs/adr/ADR-0105-provenance-trust-integrity.md` | Ratified (L4) — AD-ADR-0105-RATIFICATION-01, 2026-10-27 | ADR-E, Topic 4 |
| PE-06 | Plugin Fabrication, Resolution and Failure Behaviour | Chord Query Surfaces & Collection Semantics | `docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md` | Ratified (L4) — AD-ADR-0106-RATIFICATION-01, 2026-10-27 | ADR-F, Topic 6 |

Verification evidence:

```text
Fact: All six ADR files exist in docs/adr/ and carry Ratified status.
      Evidence: file reads (ADR-0101 L4, ADR-0105 L4, ADR-0106 L4) and
      grep of `**/docs/adr/ADR-01*.md` status lines.
Fact: All six ratification packages are committed. Evidence: git log
      docs/adr/ — commits 781d0f40 (ADR-0101), 8723c479 (ADR-0102),
      d9daea88 (ADR-0103), 4dfebf66 (ADR-0104), 3d338334 (ADR-0105),
      f8dbed54 (ADR-0106); `git status --porcelain docs/adr/` empty;
      `git ls-files docs/adr/` = 110 files tracked.
Fact: ADR-0101's checklist-flagged pending commit (ADR-0101-RATIFICATION/
      ADR-0101-RATIFICATION-CHECKLIST.md L66–70) appears resolved — the
      working tree is clean. Inference (HIGH, 85): the commit was later
      executed; commit 781d0f40 "ADR-0101 - plugin distribution mainfests
      and identity ADR" is consistent with that resolution.
```

**Corrected evidential-value mapping for PE-02–PE-06** (per verified subjects; supersedes the catalogue's PE evidential-value blocks pending catalogue amendment):

- PE-02 (Capability & Trait Architecture): capability model formation, normative requirement density, matching semantics.
- PE-03 (Resource Architecture): resource/concern separation, boundary discipline between capability and resource architecture.
- PE-04 (Resolution, Selection, Admission & Candidate Sets): pipeline governance, amendment-scale verification (15/15 sweep), inter-ADR dependency control.
- PE-05 (Provenance, Trust & Integrity): trust/provenance/governance separation discipline (Programme Record BR-5).
- PE-06 (Chord Query Surfaces & Collection Semantics): runtime-before-language sequencing (Programme Record PF-5/PF-6), programme-terminal ratification, open-question handoff (Blocks: Plugin Architecture Open Questions Review, L8).

---

# 4. Governance Evidence Inventory

Every GE category from the Evidence Catalogue is located. Locations are grouped by the ECOS-ecosystem-expansion history tree (read-only for FM-M4).

## 4.1 GE-01 — Shared Understanding Documents (LOCATED)

Six topic shared-understanding documents from the Plugin Architecture Authority Discussion phase:

```text
.fugue/history/ECOS-ecosystem-expansion/PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/
  PLUGIN-IDENTITY-SHARED-UNDERSTANDING-01.md
  CAPABILITY-VOCABULARY-AND-DEPENDENCIES-SHARED-UNDERSTANDING-01.md
  RESOURCES-AND-EXPOSURE-SHARED-UNDERSTANDING-01.md
  PROVENANCE-TRUST-AND-INTEGRITY-SHARED-UNDERSTANDING-01.md
  RESOLUTION-SELECTION-AND-RUNTIME-ADMISSION-SHARED-UNDERSTANDING-01.md
  CANDIDATE-SETS-AND-QUERY-SURFACES-SHARED-UNDERSTANDING-01.md
```

Corroborated by the ADR Programme Record §2 (Inputs), which lists all six. Each ADR's `Origin` header (e.g. ADR-0101 L10) ties it to its topic discussion — direct evidence of shared-understanding-before-drafting behaviour.

## 4.2 GE-02 — Evidence Review Reports (LOCATED)

```text
.fugue/history/ECOS-ecosystem-expansion/ECOS-E-PREPARATORY-EVIDENCE-REVIEW/
  00-COMMISSION-RECORD.md
  D1-EXECUTIVE-SUMMARY.md … D7-ECOS-E-READINESS-ASSESSMENT.md

.fugue/history/ECOS-ecosystem-expansion/PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION/
  00-COMMISSION-RECORD.md
  D1-PLUGIN-IDENTITY-REVIEW.md … D12-ADR-READINESS-ASSESSMENT.md
```

Two distinct evidence-review exercises, executed before and during ADR commissioning. Both corroborate the Evidence-Before-Authority pattern (GP-H1/EH-01) at the commissioning stage.

## 4.3 GE-03 — Programme Records (LOCATED)

```text
.fugue/history/ECOS-ecosystem-expansion/PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/
  PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md     ← authoritative ADR programme structure, mapping, ordering, boundaries
.fugue/history/ECOS-ecosystem-expansion/
  programme-charter.md, programme-completion-model.md,
  programme-debt-register.md, programme-map.md       ← ECOS programme-level records
```

The ADR Programme Record is the single richest programme-governance artefact: sequencing (§6), boundaries (§7), accepted findings (§3), and the explicit no-preselection posture on resolution fabrication (§8) — direct evidence of programme-level governance above document governance (GP-H7/EH-06).

## 4.4 GE-04 — Review Commissions (LOCATED, with structural variation)

```text
ADR-0101-DRAFT-REVIEW/00-COMMISSION-RECORD.md
ADR-0102-DRAFTING/00-COMMISSION-RECORD.md
ADR-0103-DRAFTING/00-COMMISSION-RECORD.md
ADR-0104-DRAFTING/00-COMMISSION-RECORD.md
ADR-0105-DRAFTING/00-COMMISSION-RECORD.md
ADR-0106-DRAFTING/00-COMMISSION-ACCEPTANCE-RECORD.md   ← naming variation
```

Observed structural facts:

- Commissions cite "Authority chat direction" as the receipt mechanism (e.g. ADR-0102 L4).
- Commissions explicitly record **gaps in disposition ID minting** ("no new AD- disposition ID minted for this commission — gap recorded per established handling", ADR-0102 L6) — direct evidence of self-documenting governance gap handling.
- Ratification-phase commission records exist only for ADR-0101 (`ADR-0101-RATIFICATION/00-COMMISSION-RECORD.md`); ADR-0102–0106 ratification folders have none.

## 4.5 GE-05 — Review Findings (LOCATED, with structural variation)

```text
ADR-0101-DRAFT-REVIEW/ADR-0101-DRAFT-REVIEW.md
ADR-0101-DRAFT-REVIEW/ADR-0101-FINAL-VALIDATION-REVIEW.md   ← unique to 0101
ADR-0102-DRAFTING/ADR-0102-DRAFT-REVIEW.md
ADR-0103-DRAFTING/ADR-0103-DRAFT-REVIEW.md
ADR-0104-DRAFTING/ADR-0104-DRAFT-REVIEW.md
ADR-0105-DRAFTING/ADR-0105-DRAFT-REVIEW.md
ADR-0106-DRAFTING/ADR-0106-DRAFT-REVIEW.md
```

Draft reviews exist for all six. A final-validation review exists only for ADR-0101 — the lifecycle was **not** uniform across the programme. Every ratification record reviewed in this session records the draft review outcome "PASS WITH AMENDMENTS" (e.g. ADR-0104 checklist L123), corroborating review-as-challenge (GP-H2/EH-02).

## 4.6 GE-06 — Amendment Packages / Amendment Reviews (LOCATED)

```text
ADR-0101-DRAFT-REVIEW/ADR-0101-AMENDMENT-REVIEW.md
ADR-0102-DRAFTING/ADR-0102-AMENDMENT-REVIEW.md
ADR-0103-DRAFTING/ADR-0103-AMENDMENT-REVIEW.md
ADR-0104-DRAFTING/ADR-0104-AMENDMENT-REVIEW.md
ADR-0105-DRAFTING/ADR-0105-AMENDMENT-REVIEW.md
ADR-0106-DRAFTING/ADR-0106-AMENDMENT-REVIEW.md
```

Uniform across all six. Ratification records quantify amendment scale and verification sweeps (ADR-0102: twelve amendments verified; ADR-0103: thirteen, A-1…A-13; ADR-0104: fifteen, A-1…A-15) — direct evidence of amendments as first-class, verified governance mechanisms (GP-H3/EH-03).

## 4.7 GE-07 — Ratification Reviews (LOCATED — as ratification checklists)

```text
ADR-0101-RATIFICATION/ADR-0101-RATIFICATION-CHECKLIST.md
ADR-0102-RATIFICATION/ADR-0102-RATIFICATION-CHECKLIST.md
ADR-0103-RATIFICATION/ADR-0103-RATIFICATION-CHECKLIST.md
ADR-0104-RATIFICATION/ADR-0104-RATIFICATION-CHECKLIST.md
ADR-0105-RATIFICATION/ADR-0105-RATIFICATION-CHECKLIST.md
ADR-0106-RATIFICATION/ADR-0106-RATIFICATION-CHECKLIST.md
```

The checklists function as pre-ratification readiness reviews: preparation-without-mutation discipline records ("preparation performed without modifying the ADR, README, or git state") appear verbatim in ADR-0102–0106 checklists — direct evidence of preparation/execution phase separation.

## 4.8 GE-08 — Ratification Packages (LOCATED — as ratification records)

```text
ADR-0101-RATIFICATION/ADR-0101-RATIFICATION-RECORD.md
ADR-0102-RATIFICATION/ADR-0102-RATIFICATION-RECORD.md
ADR-0103-RATIFICATION/ADR-0103-RATIFICATION-RECORD.md
ADR-0104-RATIFICATION/ADR-0104-RATIFICATION-RECORD.md
ADR-0105-RATIFICATION/ADR-0105-RATIFICATION-RECORD.md
ADR-0106-RATIFICATION/ADR-0106-RATIFICATION-RECORD.md
```

All six COMPLETED, each recording the authority act ID and date, inputs considered (including predecessor acts), authority determination, and ratification outcome.

## 4.9 GE-09 — Authority Acts (LOCATED, with structural variation — significant)

```text
Standalone act files (later lifecycle):
  ADR-0105-RATIFICATION/AD-ADR-0105-RATIFICATION-01.md
  ADR-0106-RATIFICATION/AD-ADR-0106-RATIFICATION-01.md

Embedded authority records (earlier lifecycle):
  AD-ADR-0101-RATIFICATION-01 — recorded within ADR-0101-RATIFICATION-RECORD.md
    (L3–4: "This record is the permanent authority record of ratification")
  AD-ADR-0102-RATIFICATION-01 — recorded within ADR-0102-RATIFICATION-RECORD.md (L3–4)
  AD-ADR-0103-RATIFICATION-01 — recorded within ADR-0103-RATIFICATION-RECORD.md (L3–4)
  AD-ADR-0104-RATIFICATION-01 — recorded within ADR-0104-RATIFICATION-RECORD.md (L3–4)

Commit-level corroboration:
  git log docs/adr/ — six ratification commits, each citing its act ID
  (781d0f40, 8723c479, d9daea88, 4dfebf66, 3d338334, f8dbed54)
```

**Observation (not yet analysis):** the authority act became a standalone artefact partway through the programme. Whether this reflects deliberate formalisation or incidental evolution is an open question for Governance Evidence Review — it bears directly on GP-H4/EH-04 and OQ-06. Recorded here as inventory, not conclusion.

## 4.10 GE-10 — Open Question Reviews (LOCATED)

```text
.fugue/history/ECOS-ecosystem-expansion/PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW/
  PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW-01.md
```

Corroborated by ADR-0106 L8 (`Blocks: Plugin Architecture Open Questions Review`) — direct evidence of deferred-concern handoff as a governed act (GP-H6/EH-05).

---

# 5. Supporting Evidence Inventory

| ID | Catalogue Category | Status | Located Artefacts |
|---|---|---|---|
| SE-01 | Architecture Discussion Records | LOCATED | `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/00-COMMISSION-RECORD.md`; `AUTHORITY-DISCUSSION-SUPPORT.md` |
| SE-02 | Evidence Collection Activities | LOCATED | `PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION/` D1–D12 review set (same artefacts serve GE-02; classified by use) |
| SE-03 | Blast Radius Analysis | LOCATED | `ECOS-E-PREPARATORY-EVIDENCE-REVIEW/D3-BLAST-RADIUS-MATRIX.md` (plus D4 Chord Impact Matrix as adjacent impact assessment) |
| SE-04 | Programme Correspondence | PARTIAL | No persisted correspondence artefact located. Commissions reference "Authority chat direction" (e.g. ADR-0102 Commission L4), implying conversational authority direction that is **not** itself persisted. Related Adjacent: `SINGLE-RESOLUTION-INTERPRETIVE-OBSERVATION.md` at the ECOS-ecosystem-expansion root (interpretive record, not correspondence). |

Additional located artefacts not named in the catalogue, held in reserve (inventory-only; classification proposed, not decided):

```text
.fugue/history/ECOS-ecosystem-expansion/SINGLE-RESOLUTION-INTERPRETIVE-OBSERVATION.md
docs/adr/README.md (ADR index — referenced by ratification checklists as a
  post-ratification action target; evidential value for lifecycle completeness)
docs/adr/ADR-0100-architectural-identity-model.md (predecessor ADR, Ratified
  AD-ECOS-C-6-B 2026-10-21 — context for the programme's starting point)
```

---

# 6. Missing Evidence Assessment

| # | Expected Evidence | Status | Assessment |
|---|---|---|---|
| M-01 | FM-M4 Programme Record (repository copy) | **DISPOSITIONED — filed, verification pending** | Filed 2026-10-28 at `.fugue/history/governance/FM-M4/FM-M4-programme-record.md` from session transcription, with a Filing Provenance header marking it PENDING AUTHORITY VERIFICATION. Closes when the authority resupplies verbatim or confirms the transcription. |
| M-02 | FM-M4 Tranche Charter (repository copy) | **DISPOSITIONED — filed, verification pending** | Filed 2026-10-28 at `.fugue/history/governance/FM-M4/FM-M4-tranche-charter.md` from session transcription, same verification condition as M-01. |
| M-03 | Standalone authority act files for ADR-0101–0104 | NOT MISSING — structural variation | Acts exist as embedded authority records within ratification records; IDs, dates and dispositions are fully traceable. Recorded as lifecycle variation evidence, not a gap. |
| M-04 | Ratification-phase commission records for ADR-0102–0106 | PARTIAL | ADR-0101 has one; the rest do not. Ratification proceeded via checklists + records. Variation, not a blocking gap; relevant to review-taxonomy analysis (later stage). |
| M-05 | Final validation reviews for ADR-0102–0106 | PARTIAL | Unique to ADR-0101. Variation, not a blocking gap. |
| M-06 | Persisted programme correspondence (SE-04) | PARTIAL | Authority direction arrived conversationally; the conversation is not a repository artefact. Catalogue exclusion rules do not bar its use as context, but it cannot carry verdict weight — corroborating artefacts exist for every authority outcome, so no verdict depends on it. |
| M-07 | Discrete "Review Briefs" (named in Shared Understanding SU-02) | PARTIAL | Commission records appear to fulfil the brief function; no separately named brief artefacts located. To be resolved during review-taxonomy analysis. |

**Derived Evidence (DE-01…DE-07):** correctly not yet produced, per the catalogue. Not a gap.

---

# 7. Evidence Sufficiency Assessment

| Category | Catalogue Claim (§11) | Verified Position | Sufficiency |
|---|---|---|---|
| Primary Evidence | AVAILABLE | 6/6 located, Ratified, committed, read-only | SUFFICIENT |
| Governance Evidence | AVAILABLE | 10/10 GE categories located; structural variation across lifecycles documented | SUFFICIENT (with structural-variation caveats, C-02) |
| Supporting Evidence | AVAILABLE | SE-01/02/03 located; SE-04 partial | SUFFICIENT for context; insufficient for verdict-bearing use of correspondence |
| Derived Evidence | NOT YET PRODUCED | Correctly not yet produced | N/A |

**Sufficiency for commencement of Governance Evidence Review: yes** — with the catalogue corrections (C-01) dispositioned first, because analysis that cites mislabelled PE subjects would propagate the error into every downstream pattern claim.

Per the FM-M4 discipline (Evidence → Analysis → Model → Recommendation), all hypotheses (GP-H1…H7, EH-01…EH-07) remain **unproven**. This inventory deliberately records observations (e.g. the authority-act structural shift in §4.9) as inventory facts only; no pattern, primitive, model, or recommendation is asserted here.

---

# 8. Evidence Risks

| # | Risk | Basis | Mitigation for Evidence Review |
|---|---|---|---|
| R-01 | **Catalogue misattribution propagation** — analysis citing PE-02–PE-06 as labelled would misattribute subjects (e.g. treating ADR-0103 Resource Architecture as "Discovery and Resolution") | C-01 | Amend catalogue before analysis; otherwise cite ADR files directly, never the catalogue labels |
| R-02 | **Retrospective rationalisation** (Programme Record R2) — lifecycle variation (embedded vs standalone acts; optional validation reviews) may be read back as deliberate design | §4.9, §6 M-03/M-05 | Treat structural variation as a first-class finding; date-order the evidence before claiming a "lifecycle emerged" |
| R-03 | **Sufficiency overstatement** — the catalogue's unqualified "AVAILABLE" could lead the review to assume uniform process where variation exists | C-02 | Analysis must work from located artefacts per ADR, not from the catalogue's uniformity claim |
| R-04 | **Conversation-only constitutional record** — FM-M4's own authority chain (charter, programme record) is not repository-durable; later sessions cannot re-derive authority | C-03, M-01/M-02 | File copies with user approval before or during early evidence review |
| R-05 | **Evidence mutation** — analysis pressure to "fix" ADR files or ECOS history during review | §6.4 constraint; governance core lifecycle rules | Hard rule: `docs/adr/`, ECOS history, and ratified records are read-only for FM-M4; findings route to FM-M4 outputs only |
| R-06 | **Single-programme bias** (Programme Record R1) — n=1 programme; every pattern observed has exactly one instantiation population | Evidence base structure | Evidence review should record per-ADR instantiation counts (e.g. draft reviews: 6/6; final-validation reviews: 1/6) to keep generalisation honest |

---

# 9. Recommended Additional Evidence Collection

| # | Recommendation | Priority | Rationale |
|---|---|---|---|
| REC-01 | Amend the Evidence Catalogue PE-02–PE-06 subject labels and evidential-value blocks to match the verified mapping in §3 (catalogue is an FM-M4 programme record, mutable while the tranche is open; amendment requires user approval) | **EXECUTED 2026-10-28** — authority disposition APPROVED | Prevents R-01 misattribution propagation through all downstream FM-M4 outputs |
| REC-02 | File repository copies of the FM-M4 Programme Record and FM-M4 Tranche Charter under `.fugue/history/governance/FM-M4/` (approval-gated write) | High — **EXECUTED 2026-10-28** | Closes C-03/M-01/M-02; makes FM-M4's authority chain repository-durable. Residual: transcription verification pending authority resupply/diff. |
| REC-03 | Optionally qualify catalogue §11 sufficiency statement to note structural variation across ADR lifecycles | **EXECUTED 2026-10-28** — authority disposition APPROVED | Aligns the catalogue with verified reality (C-02 resolved); combined with REC-01 in one catalogue amendment |
| REC-04 | During Governance Evidence Review, date-order the six lifecycle evidence trails before any lifecycle claim | Standard discipline — PENDING (applies at review stage) | Directly addresses R-02 |
| REC-05 | No collection of new ECOS artefacts required | — | Baseline is complete for the catalogue's defined scope; SE-04 correspondence cannot be retro-persisted without violating evidence-integrity principles |
| REC-06 | Authority verification of the filed FM-M4 Tranche Charter and FM-M4 Programme Record transcriptions (REC-02 remaining action, per CONDITIONALLY ACCEPTED disposition) | High — PENDING | Closes the last residual item of C-03; transcription files carry PENDING AUTHORITY VERIFICATION provenance headers |

---

# 10. Readiness Determination

```text
READY_WITH_GAPS
```

## Justification

**Ready** because:

- The complete Primary Evidence set (6/6 ADRs) is located, verified Ratified, committed, and read-only — the catalogue's own baseline declaration is satisfiable in full.
- All ten Governance Evidence categories and three of four Supporting Evidence categories have located artefacts with recorded paths and locators.
- Consistency between the four constitutional documents is confirmed on every substantive dimension (§2.1).
- The evidence discipline (Evidence → Analysis → Model → Recommendation) is satisfiable from this baseline without any speculative or unlocated evidence.

**With gaps** because:

- **C-01 is material and pre-analytical**: five of six Primary Evidence entries in the authoritative Evidence Catalogue are mislabelled. Analysis must not begin against a catalogue that misattributes its own primary sources. REC-01 dispositions this.
- **C-03 is procedural but constitutional**: FM-M4's authority chain is not repository-durable. REC-02 dispositions this.
- **C-02 requires a qualification**, dispositioned by REC-03.

None of the three conflicts blocks evidence *review* preparation from being declared; all three should be dispositioned before Governance Evidence Review conclusions are drawn.

```text
FM-M4
STATE = OPEN

Stage:
Evidence Review Preparation → COMPLETE (inventory produced)

Evidence Inventory:
ESTABLISHED

Next Stage:
Governance Evidence Review
(preconditions: REC-01, REC-02, REC-03 dispositioned by authority)
```

## Readiness Update (2026-10-28 — post-disposition)

Authority dispositions received: REC-01 APPROVED, REC-03 APPROVED, REC-02
CONDITIONALLY ACCEPTED (filing executed; transcription verification pending).

- C-01 → Resolved (REC-01 executed; catalogue amended, Amendment Record added)
- C-02 → Resolved (REC-03 executed; §11 qualified, variation note added)
- C-03 → Partially resolved (REC-02 executed; REC-06 verification pending)

```text
Readiness Determination Update:
READY

Residual Item:
REC-06 — authority verification of filed transcriptions
(non-blocking for review commencement; blocks only the final closure
of C-03)
```

Justification for upgrade from READY_WITH_GAPS: both material and moderate
preconditions (C-01, C-02) were dispositioned by recorded authority and
executed with amendment records; the sole remaining item is a verification
action on FM-M4's own constitutional filings, which does not affect the
ECOS evidence baseline. The upgrade is recorded as an amendment to this
inventory; the original READY_WITH_GAPS determination above is retained
as the historical record of the determination at baseline formation.

---

# Appendix A — Evidence Trail Verification Method

Every entry in this inventory was verified during a single session (2026-10-28) by direct repository observation:

```text
Location:    find_path / list_directory / grep across the repository
Content:     read_file of the FM-M4 Shared Understanding Document,
             FM-M4 Evidence Catalogue, PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01,
             ADR-0101 header, ADR-0105 header, ADR-0106 header
Status:      grep of ADR status lines across docs/adr
Provenance:  git status / git log / git ls-files on docs/adr
```

No evidence was accepted from session memory, prior conversation, or undocumented assumption. Where the conversation record and the repository disagree, the disagreement is recorded as a conflict (Appendix B), not silently resolved.

# Appendix B — Conflicts Detected (first-class records)

## C-01 — Evidence Catalogue PE subject mislabeling

```text
Conflict Detected

Confidence Impact: -20

Source A: .fugue/history/governance/FM-M4/FM-M4-evidence-catalogue.md
          §4, PE-02–PE-06 (L107–206)
Source B: .fugue/history/ECOS-ecosystem-expansion/
          PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/
          PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md §4–§5;
          docs/adr/ADR-0102..0106 file titles (L1–L2 each)

Reason For Conflict: The catalogue's subject labels for PE-02 through
PE-06 do not match the authoritative Topic→ADR mapping or the ADR files
themselves. Examples: PE-03 is labelled "Plugin Discovery and Resolution
Governance" but ADR-0103 is Resource Architecture; PE-05 is labelled
"Plugin Governance and Authority Boundaries" but ADR-0105 is Provenance,
Trust & Integrity; PE-06 is labelled "Plugin Fabrication, Resolution and
Failure Behaviour" but ADR-0106 is Chord Query Surfaces & Collection
Semantics. PE-01 matches correctly. The catalogue's evidential-value
blocks inherit the misalignment.

Resolution Status: Resolved 2026-10-28 — REC-01 executed under authority
disposition APPROVED (basis: FM-M4 Programme Record §6 Evidence Baseline).
Catalogue PE-02–PE-06 subjects and evidential-value blocks corrected;
amendment recorded in the catalogue's Amendment Record section.
Recommended Resolution: REC-01 (executed)
```

## C-02 — Catalogue sufficiency claim vs structural variation

```text
Conflict Detected

Confidence Impact: -10

Source A: .fugue/history/governance/FM-M4/FM-M4-evidence-catalogue.md
          §11 (L535–553) — Governance Evidence "AVAILABLE" (unqualified)
Source B: This inventory §4.4, §4.5, §4.9 — verified structural variation
          (standalone authority acts only for ADR-0105/0106; ratification
          commission records only for ADR-0101; final-validation review
          only for ADR-0101)

Reason For Conflict: The unqualified AVAILABLE claim implies uniform
process; the repository shows the process evolved across the programme.

Resolution Status: Resolved 2026-10-28 — REC-03 executed under authority
disposition APPROVED (basis: FM-M4 Programme Record §6 Evidence Baseline).
Catalogue §11 sufficiency assessment qualified; lifecycle variation note
added; amendment recorded in the catalogue's Amendment Record section.
Recommended Resolution: REC-03 (executed)
```

## C-03 — Programme Record / Charter absent from repository

```text
Conflict Detected

Confidence Impact: -5

Source A: Session statement — three FM-M4 documents manually added to
          the repository (Programme Record, Shared Understanding,
          Evidence Catalogue)
Source B: find_path and grep across the repository — only two FM-M4
          documents exist:
          .fugue/history/governance/FM-M4/FM-M4-shared-understanding.md
          .fugue/history/governance/FM-M4/FM-M4-evidence-catalogue.md
          No file containing the FM-M4 Programme Record or Tranche
          Charter body was located.

Reason For Conflict: The FM-M4 Programme Record and Tranche Charter
exist in conversation record only. Both in-repo FM-M4 artefacts cite the
Programme Record as their Authority while it has no repository presence.

Resolution Status: Partially resolved 2026-10-28 — both documents filed
under .fugue/history/governance/FM-M4/ from session transcription with
explicit PENDING AUTHORITY VERIFICATION provenance headers (REC-02,
approved by tranche authority). Fully resolved when the authority
verifies the transcriptions verbatim.
Recommended Resolution: REC-02 (executed)
```

---

End of Inventory