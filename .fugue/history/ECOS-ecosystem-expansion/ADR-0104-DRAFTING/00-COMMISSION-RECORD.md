# ADR-0104 Commission Record — Resolution, Selection, Admission & Candidate Sets

**Commission:** ADR-0104 Commission Record (Resolution, Selection, Admission & Candidate Sets)
**Received:** Authority chat direction, 2026-10-27
**Authority basis:** Following AD-ADR-0103-RATIFICATION-01 (per commission header; no new AD- disposition ID minted for this commission — gap recorded per established handling)
**Predecessors:** ADR-0101 Plugin Distribution, Manifest & Identity — **Ratified** (AD-ADR-0101-RATIFICATION-01, 2026-10-27); ADR-0102 Capability & Trait Architecture — **Ratified** (AD-ADR-0102-RATIFICATION-01, 2026-10-27); ADR-0103 Resource Architecture — **Ratified** (AD-ADR-0103-RATIFICATION-01, 2026-10-27)
**Phase directory:** `ADR-0104-DRAFTING/` (this record)

---

## 1. Commission Receipt

ADR-0104 (Resolution, Selection, Admission & Candidate Sets) is formally commissioned as the fourth successor ADR under the ratified ADR-0101/0102/0103 baseline. The commission describes ADR-0104 as the convergence point of the preceding ADRs, consuming Identity (ADR-0101), Capability/Trait (ADR-0102) and Resource (ADR-0103) without redefining any of them. The commission defines purpose, inputs (§2, including the instruction "Use exact filenames where they exist"), problem statement (§3), scope (§4), explicit out-of-scope (§5), consumed decisions (CD-1…CD-5), architectural questions (AQ-1…AQ-13), initial authority positions (AP-1…AP-9), anticipated rejections (AR-1…AR-8), boundary expectations (§10), expected deliverable (§11), success criteria (§12), and drafting process (§13).

Per commission §13: **drafting is gated** — "The draft will be supplied separately by the authority. No drafting is requested as part of commission acceptance." This record provides that confirmation and acceptance. No ADR-0104 draft has been produced by the executor.

## 2. Input Verification (Observed, 2026-10-27)

### 2.1 Ratified baseline

| Input class | Artefact | Location | Verified |
|---|---|---|---|
| Ratified ADR | ADR-0006 Registry Version Compatibility Model | `docs/adr/0006-registry-version-compatibility-model.md` | ✓ |
| Ratified ADR | ADR-0095 Semantic Resolution Domains | `docs/adr/ADR-0095-semantic-resolution-domains.md` | ✓ |
| Ratified ADR | ADR-0096 Deterministic Selection & Identity Freeze | `docs/adr/ADR-0096-deterministic-selection-identity-freeze.md` | ✓ |
| Ratified ADR | ADR-0097 RegistryHub Architectural Role | `docs/adr/ADR-0097-registryhub-architectural-role.md` | ✓ |
| Ratified ADR | ADR-0098 Semantic Resolution Participation Model | `docs/adr/ADR-0098-semantic-resolution-participation-model.md` | ✓ |
| Ratified ADR | ADR-0099 Common Resolution Vocabulary | `docs/adr/ADR-0099-common-resolution-vocabulary.md` | ✓ |
| Ratified ADR | ADR-0100 Architectural Identity Model | `docs/adr/ADR-0100-architectural-identity-model.md` | ✓ |
| Ratified ADR | ADR-0101 Plugin Distribution, Manifest & Identity | `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md` (Status: Ratified; Filed footer ADR-A names ADR-0104–0106 as consumers) | ✓ |
| Ratified ADR | ADR-0102 Capability & Trait Architecture | `docs/adr/ADR-0102-capability-trait-architecture.md` (Status: Ratified; Filed footer ADR-B) | ✓ |
| Ratified ADR | ADR-0103 Resource Architecture | `docs/adr/ADR-0103-resource-architecture.md` (Status: Ratified; Filed footer ADR-C names ADR-0104–0106 as consumers) | ✓ |

### 2.2 Authority discussion inputs

| Commission §2 name | On-disk artefact | Self-identification | Verified |
|---|---|---|---|
| `RESOLUTION-AND-SELECTION-SHARED-UNDERSTANDING-01.md` | `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/RESOLUTION-SELECTION-AND-RUNTIME-ADMISSION-SHARED-UNDERSTANDING-01.md` | "Topic 5 - Resolution, Selection, Runtime Admission & Scheduling"; Status: Shared Understanding Reached | ✓ |
| `CANDIDATE-SETS-SHARED-UNDERSTANDING-01.md` | `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/CANDIDATE-SETS-AND-QUERY-SURFACES-SHARED-UNDERSTANDING-01.md` | "Topic 6 - Candidate Sets, Query Surfaces & Chord Integration"; Status: Shared Understanding Reached | ✓ |
| FB-3 Topic Discussions | No standalone artefact under this name — see §2.4 | — | Located |
| Failure Behaviour Discussions | No standalone artefact under this name — see §2.4 | — | Located |
| Admission Discussions | No standalone artefact under this name — see §2.4 | — | Located |
| Programme record | `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md` | — | ✓ |

**Filename drift (Observed):** both named SU inputs differ from the on-disk filenames. Per commission §2 ("Use exact filenames where they exist"), the on-disk artefacts govern and are recorded above.

### 2.3 Evidence inputs

D1–D7 all present at `ECOS-E-PREPARATORY-EVIDENCE-REVIEW/`: `D1-EXECUTIVE-SUMMARY.md`, `D2-TOPIC-BY-TOPIC-REVIEW.md`, `D3-BLAST-RADIUS-MATRIX.md`, `D4-CHORD-IMPACT-MATRIX.md`, `D5-ADR-RECOMMENDATION-MATRIX.md`, `D6-IMPLEMENTATION-SEQUENCE-PROPOSAL.md`, `D7-ECOS-E-READINESS-ASSESSMENT.md` (plus `00-COMMISSION-RECORD.md`).

**Topic-numbering drift (Observed — scoping-material):** commission §2 lists "D2 Topic 4 Review" as an evidence input. Under the ECOS-E evidence review's own numbering (verified in D2 headers), **Topic 4 = Provenance, Trust and Integrity** — the ADR-0105 domain, whose SU is `PROVENANCE-TRUST-AND-INTEGRITY-SHARED-UNDERSTANDING-01.md`. The ADR-0104 domain maps to **D2 Topic 5 (Resolution, Selection and Runtime Admission Pipeline)** and **D2 Topic 6 (Candidate Sets and Query Surfaces)**, including **D2 Part II (Dedicated Candidate Set Assessment, §II.1–II.5)**. The drift is in the commission's reference, not in the artefacts: both SUs self-identify as Topics 5 and 6. (Inferred: the commission label follows the ADR programme ordinal — 0104 is the programme's fourth ADR — which coincided with evidence-topic numbering through ADR-0103 and diverges here.) Resolution rule per commission §2: ADR-0104 review consumes D2 Topics 5 and 6 and the two on-disk SUs; D2 Topic 4 material remains routed to ADR-0105; the Topic 6 SU's query-surface portions remain routed to ADR-0106.

### 2.4 Named-but-absent discussion inputs — actual locations (Observed)

Three commission §2 inputs have no standalone artefact under the names given; their material is located as follows and shall be consumed at these locations:

- **FB-3 Topic Discussions** — FB-3 is defined in `ECOS-D/ECOS-D-4-PLUGIN-INJECTED-REGISTRY-INTAKE-AND-FALLBACK-CENSUS.md` §6 Contract-Gap Register ("Synthesis hardcodes identity fields. Version `(1,0,0)` and namespace `workspace` regardless of plugin category"; `hub.py` L397–405). The FB-3 discussion trail is carried through the ratified ADR-0101 artefacts: `ADR-0101-DRAFT-REVIEW/ADR-0101-DRAFT-REVIEW.md` (§3 C-2 fabrication-path/distinguishability conflict; §5.5 FB-3/§13 Flexibility Assessment; amendment A-11), `ADR-0101-DRAFT-REVIEW/ADR-0101-AMENDMENT-REVIEW.md` §3, `ADR-0101-DRAFT-REVIEW/ADR-0101-FINAL-VALIDATION-REVIEW.md` (Remaining Concerns; Ratification Readiness), and `ADR-0101-RATIFICATION/ADR-0101-RATIFICATION-RECORD.md` (Boundaries: "Resolution, Selection, Admission & Candidate Sets — including fabrication/failure outcome ownership (FB-3; §13.3 outcome taxonomy; OQ-5) → ADR-0104"). D1's T1 headline row also records the FB-3 fabrication path.
- **Failure Behaviour Discussions** — captured within the Topic 5 SU §12 "Candidate Failure Behaviour" (§12.1 Failure Handling; Admission Failure outcomes; Candidate Failure / Resolution Failure vocabulary) and in `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/AUTHORITY-DISCUSSION-SUPPORT.md` (C-A loud-failure guidance, including the ECOS-D:5 M-S9 loud-resolution direction and open question 4: "Unsatisfiable-requirement semantics: loud failure, and at which stage?").
- **Admission Discussions** — captured within the Topic 5 SU, whose discussion area is "Resolution, Selection, Runtime Admission & Scheduling".

## 3. Consistency Checks

**Scope boundaries (Observed, consistent):** Commission §5 maps out-of-scope concerns exactly to ratified ownership — ADR-0101 (Plugin/Manifest/Distribution/Identity/Registration), ADR-0102 (Capability/Trait/Dependencies/Matching — consumed, not redefined), ADR-0103 (Resource/Observation/Federation/Filtering/Freshness — consumed, not redefined), ADR-0105 (Trust — participation surfaces only), ADR-0106 (query/language surfaces). This matches the non-ownership lists in the ADR-0102 and ADR-0103 ratification acts, which both pre-anchor "Selection, Resolution, Admission, Scheduling, Candidate Sets → ADR-0104".

**Pre-anchored boundary (Observed):** The ratified baseline anticipates ADR-0104 at multiple locations, all consistent with commission §5/§10:

- ADR-0101 ratification record, Boundaries — Resolution/Selection/Admission/Candidate Sets, including fabrication/failure outcome ownership (FB-3; §13.3 outcome taxonomy; OQ-5) → ADR-0104.
- ADR-0101 §13.3 outcome-taxonomy deferral and §13.4 distinguishability constraint (fabricated registry-object identities must not become architecturally indistinguishable from resolved identities) — a standing constraint any ADR-0104 outcome model must honour.
- ADR-0102 header `Blocks:` list; §11.4 matching model (matching outputs consumed, not redefined); A-5 deferral of No Candidate / Unsatisfied Dependency / Prerequisite Failure outcomes to ADR-0104.
- ADR-0103 header `Blocks:` list; A-9 (candidate-set ownership remains ADR-0104); A-12 (determinism clause preserving ADR-0096 frozen-selection ownership and ADR-0104 ownership of frozen selection composition).

**Consumed decisions (Observed, consistent):**

- CD-1 (ADR-0101 identity definitions, ownership, version-as-identity) — matches ratified ADR-0101.
- CD-2 (ADR-0102 matching outputs consumed, not redefined) — matches ADR-0102 §11.4 and the A-5 deferral.
- CD-3 (ADR-0103 filtering outputs, freshness, observation federation consumed) — matches ADR-0103 A-9/A-12 handoffs.
- CD-4 (ADR-0096 determinism must compose; shall not be weakened) — matches ADR-0096 authority and the ADR-0103 A-12 determinism clause.
- CD-5 (ADR-0100 A5; no generic identity-resolution mechanisms) — matches ADR-0100 A5 and the reserved-concerns set.

**Problem statement (Observed, consistent):** Commission §3 aligns with D1's T5 headline row (discovery, selection, resolution, admission, scheduling all Exist as stages; matching is not a distinct stage; selection precedence implicit — lexicographic default; candidate-progression exists for providers, not registry candidates; determinism-begins-at-selection already Observed-aligned with ADR-0096) and T6 headline row (candidate sets exist as internal frozen tuples; no first-class runtime type, lifecycle, or query representation).

**Initial positions and anticipated rejections (Observed, consistent):** AP-1…AP-9 and AR-1…AR-8 are consistent with the ratified separations and the evidence findings. AP-4/AP-5 (determinism and replay mandatory, ADR-0096 authoritative) match CD-4; AP-6 and AR-5/AR-8 (failure outcomes first-class; "No Candidate is not an outcome" and "failure paths are exceptional architecture" rejected) match the Topic 5 SU §12 failure material and the AUTHORITY-DISCUSSION-SUPPORT C-A loud-failure direction; AP-7/AR-4 (trust participates, does not own) match the ratified ADR-0105 routing.

**Scheduling scope nuance (Observed — recorded for draft review):** Scheduling is routed to ADR-0104 by the ratified ADR-0102 and ADR-0103 ratification acts (both non-ownership lists) and is within the Topic 5 SU discussion area, but commission §4's SHALL-define list does not include Scheduling. Not a blocker at acceptance; recorded so the draft review verifies how scheduling is dispositioned (owned, deferred, or clarified) without silent divergence.

## 4. Commission ACCEPTED

```text
ADR-0104 Commission — Resolution, Selection, Admission & Candidate Sets

Status:      ACCEPTED
Date:        2026-10-27
Accepted by: Current Fugue Executor

All designated inputs verified present and readable.
Filename drift and topic-numbering drift recorded with
exact on-disk locations and resolution rules.
All scope, consumed-decision, and boundary structures
verified consistent with the ratified baseline, including
the pre-anchored ADR-0104 boundaries in ADR-0101,
ADR-0102 and ADR-0103.

ADR-0104 is accepted for the drafting phase.
```

## 5. Drafting Posture

Per commission §13, the ADR-0104 lifecycle follows the ADR-0101/0102/0103 precedent (Commission → Manual Draft → Draft Review → Amendment Cycle → Validation → Ratification Package → Authority Ratification), and **the draft will be supplied separately by the authority**. The executor has **not** drafted ADR-0104 and will not do so absent explicit direction that drafting is the executor's task.

Expected draft artefact per commission §14: `docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md` in Draft status. Verified absent at acceptance time (`find_path **/ADR-0104*` — no matches; `docs/adr/` listing — no ADR-0104 file). Numbering validated: 0104 is next sequential after ADR-0103; no collision in `docs/adr/`.

Upon receipt of the draft, the anticipated pipeline — subject to authority direction — follows the established precedent:

```text
Draft provided
    ↓
Draft review (evidence-based, estate-aligned; Observed/Inferred/Recommended labelling)
    ↓
Amendment review
    ↓
Amendment application (if directed)
    ↓
Final validation
    ↓
Ratification package (authority act)
```

Constraints carried into the drafting phase (binding):

- ADR-0101 remains governing authority for Plugin, Manifest, Distribution, Identity, Registration — consumed, not redefined.
- ADR-0102 remains governing authority for Capability, Trait, Capability Dependencies, Capability Matching — matching outputs consumed, not redefined.
- ADR-0103 remains governing authority for Resource, Resource Observation, Resource Federation, Resource Filtering, Resource Freshness — filtering outputs consumed, not redefined.
- ADR-0096 determinism is authoritative: ADR-0104 must compose with it and shall not weaken it (CD-4); Frozen Selection Composition and Deterministic Replay Inputs are ADR-0104 scope (§4; ADR-0103 A-12).
- ADR-0100 A5 remains binding: no generic resolver; ADR-0104 introduces no identity-resolution mechanisms (CD-5).
- Matching (ADR-0102) and Resource Filtering (ADR-0103) precede Selection (AP-8, AP-9); candidate-set ownership remains ADR-0104 (pre-anchored by ADR-0103 A-9).
- Trust participates via surfaces only; trust policy remains ADR-0105 (AP-7, AR-4).
- Query syntax, grammar, operators and collection semantics remain ADR-0106; Topic 6 SU query-surface material is consumed only as boundary context.
- Failure outcomes are first-class; the architecture shall not assume success (AP-6, AR-5, AR-8); the ADR-0101 §13.4 distinguishability constraint stands as a standing constraint on any fabrication-related outcome model.
- Input consumption follows the drift resolutions recorded in §2 (exact on-disk filenames; D2 Topics 5 and 6 for evidence).
- No ADR status changes, no `docs/adr/README.md` updates, and no commits absent explicit authority direction.