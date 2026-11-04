# AS-T1-D4 — Repository & Artefact Mapping Proposal

## ADR-SKILLS / AS-T1 — ADR Capability Suite Design & Specification

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Tranche | AS-T1 — ADR Capability Suite Design & Specification |
| Deliverable | AS-T1-D4 — Repository & Artefact Mapping (commission Deliverables; Charter PO-5) |
| Status | PROPOSED — Design Determination Proposal; authority-authored and recorded verbatim; determination awaits authority ratification |
| Type | Design Determination Proposal |
| Proposed Determination | MODEL B — Candidate / Accepted Split |
| Authority Basis | AS-T1 Opening Commission; DECOR-ADR-SKILLS.T1 (R8 — D4 determines, never assumes); AS-T1-D1 (B-05); AS-T1-D2; AS-T1-D3; AS-T1-D3A |
| Author | Programme authority (user), 2026-11-04 |
| Recorded By | Fugue agent (executor session ADR-SKILLS-T1-OPEN-01), 2026-11-04 |
| Record Date | 2026-11-04 |

---

# Recording Note

Authority content below (§1–§11) is verbatim; §12 is executor-added repository evidence verification performed this session, informational and non-authoritative. Status is PROPOSED, not COMPLETE: the deliverable renders a proposed determination (Model B) which remains subject to authority ratification. Per R8 and D1 B-05 the model is determined from evidence, not assumed — the executor verification in §12 confirms the proposed surfaces against the live repository.

---

# 1. Purpose

D4 determines:

- Where ADRs live
- How ADRs move through lifecycle states
- Who owns each stage
- What repository surfaces exist
- How skills interact with ADR artefacts

without assuming a repository model in advance.

This deliverable answers DQ-04 and DQ-05.

# 2. Evaluation Criteria

The preferred repository model shall satisfy:

- Governance Independence
- ADR Discoverability
- Repository Simplicity
- Tool Compatibility
- Promotion Traceability
- Approval Separation
- Low Operational Friction

and remain compatible with:

ADR-DISCOVER, ADR-ANALYSE, ADR-DRAFT, ADR-QUALITY, ADR-DECOR, ADR-DETERMINE, ADR-GOVERNANCE, ADR-LIFECYCLE.

# 3. Candidate Models

## Model A — Direct Publication

`docs/adr/` contains Draft, Review, Accepted and Superseded ADRs.

- **Advantages:** Simple; Industry Familiar; Low Overhead
- **Disadvantages:** Accepted and unaccepted ADRs mixed; Approval boundaries unclear; Lifecycle difficult to infer
- **Assessment: Rejected** — insufficient separation between candidate and accepted records.

## Model B — Candidate / Accepted Split

`.fugue/work/adr-candidates/` and `docs/adr/`.

```text
Candidate
    ↓
Review
    ↓
Acceptance
    ↓
Promotion
```

- **Advantages:** Clear Promotion Model; Accepted ADR Corpus Remains Clean; Supports Review Workflow; Supports Governance Independence
- **Disadvantages:** Two Repository Locations
- **Assessment: Preferred**

## Model C — Full Lifecycle Segregation

`adr-candidates/`, `adr-review/`, `docs/adr/`, `adr-superseded/`.

- **Advantages:** Maximum Visibility
- **Disadvantages:** Operational Complexity; Additional Maintenance; Weak Benefit Relative To Cost
- **Assessment: Rejected** — over-engineered for expected ADR volume.

# 4. Recommended Repository Model

## Determination

Preferred model: **Model B**.

## Candidate ADR Location

`.fugue/work/adr-candidates/`

Purpose: Draft Generation; Draft Revision; Review Activity; Quality Assessment; DECOR Assessment.

Candidate ADRs are not authoritative architectural records.

## Accepted ADR Location

`docs/adr/`

Purpose: Accepted ADR Corpus; Architectural Record; Decision Reference.

Only accepted ADRs shall be promoted here.

## Superseded ADR Location

Remain in `docs/adr/` with lifecycle metadata indicating SUPERSEDED.

Reasoning: Historical decisions remain useful. Superseded ADRs remain part of architectural history.

# 5. ADR Lifecycle Mapping

| State | Location / disposition | Owner |
|---|---|---|
| IDEA | Exists as Question, Proposal or Analysis Artefact. No repository placement required. | — |
| CANDIDATE | `.fugue/work/adr-candidates/` | ADR-DRAFT |
| UNDER REVIEW | `.fugue/work/adr-candidates/`; additional artefacts (Quality Review, DECOR Review, Determination Review) may exist beside the candidate | Review capabilities |
| ACCEPTED | Promotion `.fugue/work/adr-candidates/` → `docs/adr/` | Architectural Corpus |
| REJECTED | Remain in `.fugue/work/adr-candidates/` with disposition recorded | — |
| DEFERRED | Remain in `.fugue/work/adr-candidates/` with determination recorded | — |
| SUPERSEDED | Remain in `docs/adr/` with supersession metadata | — |

# 6. Promotion Workflow

```text
Stage 1  ADR-DRAFT creates Candidate ADR
Stage 2  ADR-QUALITY evaluates ADR quality
Stage 3  (Optional) ADR-DECOR evaluates strategic architecture
         — absence does not block progress
Stage 4  ADR-DETERMINE produces readiness recommendation
Stage 5  External authority determines:
         Accepted / Deferred / Rejected / Requires Revision
Stage 6  Accepted ADR promoted into docs/adr/
```

# 7. Skill Interaction Model

| Capability | Reads | Writes/Produces |
|---|---|---|
| ADR-DISCOVER | `docs/adr/`; `.fugue/work/adr-candidates/` | Context Package |
| ADR-ANALYSE | Candidate ADRs; Existing ADRs | Architecture Analysis Package |
| ADR-DRAFT | — | Writes `.fugue/work/adr-candidates/` only |
| ADR-QUALITY | Candidate ADRs; Analysis Package | Review Artefacts |
| ADR-DECOR | Candidate ADRs; Analysis Package | DECOR Assessment |
| ADR-DETERMINE | — | Readiness Recommendation only |
| ADR-GOVERNANCE | — | Traceability only |
| ADR-LIFECYCLE | — | Lifecycle State Guidance only |

# 8. Governance Independence Validation

A candidate ADR shall remain capable of existing independently of ADR-GOV, ADR-SKILLS, FM-M5 and the Programme Registry.

An architect shall be able to Draft, Review and Approve an ADR entirely outside programme structures.

Repository placement shall not require programme ownership.

# 9. Repository Ownership Model

| Artefact class | Owner | Status |
|---|---|---|
| ADR Candidates | Current Authoring Activity | Working Artefacts |
| Accepted ADRs | Architectural Corpus | Authoritative Records |
| Governance Records | Governance Corpus | Consume By Reference |

No ADR becomes governance-owned.

# 10. DQ Responses

| # | Response |
|---|---|
| DQ-04 | Generated ADRs reside in `.fugue/work/adr-candidates/` until accepted. |
| DQ-05 | Accepted ADRs are promoted into `docs/adr/` through authority approval. |

# 11. Success Criteria Assessment

| Item | Assessment |
|---|---|
| SC-05 | Satisfied — repository placement, lifecycle placement, promotion workflow, ownership model and skill interaction model defined without requiring implementation |

## Proposed Determination

**MODEL B** — Candidate / Accepted Split

```text
.fugue/work/adr-candidates/
        ↓
docs/adr/
```

provides the best balance of Architectural Clarity, Governance Independence, Reviewability, Operational Simplicity and Traceability — while remaining compatible with the architecture defined by AS-T1-D1 through AS-T1-D3A.

---

# 12. Executor Repository Evidence Verification (informational, non-authoritative)

Performed this session to satisfy R8 (determine, never assume) before ratification.

| # | Finding | Evidence | Effect on proposal |
|---|---|---|---|
| V-1 | **`docs/adr/` exists as an active accepted-ADR corpus**: 106 ADRs (0001…ADR-0106) plus README, most recently modified 2026-10-28. | `docs/adr/` listing (this session) | Confirms Model B's accepted-side target is real and populated; promotion merges into an existing corpus. |
| V-2 | **`docs/adr/` is approval-gated** — Fugue Architecture v1 §4: "`archive/` is always protected; `docs/architecture/`, `docs/design/`, and `docs/adr/` require explicit approval before modification." | `.fugue/FUGUE_ARCHITECTURE_V1.md` L85–86 (read this session) | Confirms the Approval Separation criterion is a live repository rule, not hypothetical: Model B keeps unaccepted work outside the gate and routes Stage-5/6 promotion through explicit approval — consistent with IC-7 and DECOR protected-areas discipline. |
| V-3 | **`.fugue/work/` does not exist** and is not a class in the Fugue record-class model (v1 §3 recognises: Working State `.fugue/state/`; Programme Records `.fugue/history/` + `docs/`; Ratified Records; Archived Records `archive/`). | `.fugue/` listing (no `work/`); FUGUE_ARCHITECTURE_V1.md §3 (read this session) | Model B introduces a **new `.fugue/` top-level surface**. Not a contradiction — ADR candidates are repository working artefacts, not programme records — but it is a Fugue-overlay extension that should be recorded in the D5 implementation plan and, at application time, reflected in the Fugue governance core's repository model. Flagged as ratification-relevant (RV-1). |
| V-4 | **Accepted-corpus naming is mixed**: `0001-…` (numeric prefix) for 0001–0089 and later; `ADR-0090-…` style from 0090 onward; one duplicate-number incident (two `0064-*` files); one supporting-evidence companion file (`ADR-0093-supporting-evidence.md`). | `docs/adr/` listing (this session) | D4 does not set candidate file naming — correctly deferred. D5 (implementation plan) should define candidate naming and promotion renaming rules, including supersession metadata form, so new corpus entries do not deepen the existing inconsistency. |
| V-5 | **Architecture consistency verified.** Stage 3 optionality matches P-01/D3A (DECOR absence does not block); Stage 4 advisory recommendation matches D2 §9; Stage 5 external authority matches CR-05; lifecycle mapping uses the canonical D2 §3 states; REJECTED/DEFERRED candidates remaining in the candidates area preserves the accepted-corpus cleanliness criterion. | D4 §5–§6 vs D1/D2/D3A | None — proposal is internally consistent with the established architecture. |

## Ratification-Relevant Items (awaiting authority)

| # | Item |
|---|---|
| RV-1 | Ratification of **Model B** as the preferred repository model (this record's proposed determination) |
| RV-2 | Acknowledgement that **`.fugue/work/` is a new Fugue overlay surface** (working artefacts, not programme records) to be reflected in Fugue's repository model at application time |
| RV-3 | Note that **candidate naming and supersession metadata** are deferred to D5, given the mixed naming in the existing corpus (V-4) |

---

# Closure Addendum — RATIFIED AS AMENDED (AS-T1-CLOSE-01, 2026-11-04)

This proposal is superseded as a proposal: it was **RATIFIED AS AMENDED** by the Programme Authority via AS-T1-RC1 (RC1-D2/RC1-D3) and AS-T1-CLOSE-01 §4. Additive annotation only — the proposal content above is preserved unaltered.

| Aspect | Ratified position |
|---|---|
| RV-1 (Model B) | RATIFIED WITH AMENDMENT — Model B stands **as amended** by DA-1/DA-2 |
| RV-2 (`.fugue/work/` overlay surface) | RATIFIED WITH AMENDMENT — surface acknowledged; "repository-level" framing superseded by Project Working Artefacts ownership (DA-1) |
| RV-3 (naming deferred to D5) | RATIFIED AS DISCHARGED — resolved by D5-3 (DN-2/DN-4) |
| DA-1…DA-6 | RATIFIED — part of the authoritative ADR-SKILLS design baseline |
| Final D4 position | Model B candidate/accepted split: `.fugue/work/adr-candidates/` → `docs/adr/`, with Project-Owned Candidate ADRs, Mandatory Provenance, Authority-Gated Promotion, Preserved Supersession Traceability |

Authority basis: AS-T1-CLOSE-01 §4 (closure record: `AS-T1-CLOSE-01-closure-record.md`, this directory); AS-T1-RC1 §RC1-D2 (ratification assessment) and §RC1-D4 (D4 finalisation recommendation).

---

End of AS-T1-D4 Repository & Artefact Mapping Proposal. STATUS = RATIFIED AS AMENDED (was PROPOSED — PREFERRED MODEL = B; ratified via AS-T1-RC1 + AS-T1-CLOSE-01, 2026-11-04)