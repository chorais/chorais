# ADR-0103 Commission Record — Resource Architecture

**Commission:** ADR-0103 Commission Record (Resource Architecture)
**Received:** Authority chat direction, 2026-10-27
**Authority basis:** Following AD-ADR-0102-RATIFICATION-01 (per commission header; no new AD- disposition ID minted for this commission — gap recorded per established handling)
**Predecessors:** ADR-0101 Plugin Distribution, Manifest & Identity — **Ratified** (AD-ADR-0101-RATIFICATION-01, 2026-10-27); ADR-0102 Capability & Trait Architecture — **Ratified** (AD-ADR-0102-RATIFICATION-01, 2026-10-27)
**Phase directory:** `ADR-0103-DRAFTING/` (this record)

---

## 1. Commission Receipt

ADR-0103 (Resource Architecture) is formally commissioned as the next successor ADR under the ratified ADR-0101/ADR-0102 pair. The commission defines purpose, inputs, problem statement, scope, explicit out-of-scope, consumed decisions (CD-1…CD-4), architectural questions (AQ-1…AQ-10), initial authority positions (AP-1…AP-7), anticipated rejections (AR-1…AR-7), expected deliverable, success criteria, and drafting process (§12).

Per commission §12: **drafting is gated** — "The ADR draft will be supplied separately by the authority and reviewed against this commission. No drafting is requested as part of this commission acceptance." This record provides that confirmation and acceptance. No ADR-0103 draft has been produced by the executor.

## 2. Input Verification (Observed, 2026-10-27)

All designated inputs verified present:

| Input class | Artefact | Location | Verified |
|---|---|---|---|
| Ratified ADR | ADR-0006 Registry Version Compatibility Model | `docs/adr/0006-registry-version-compatibility-model.md` | ✓ |
| Ratified ADR | ADR-0095 Semantic Resolution Domains | `docs/adr/ADR-0095-semantic-resolution-domains.md` | ✓ |
| Ratified ADR | ADR-0096 Deterministic Selection & Identity Freeze | `docs/adr/ADR-0096-deterministic-selection-identity-freeze.md` | ✓ |
| Ratified ADR | ADR-0097 RegistryHub Architectural Role | `docs/adr/ADR-0097-registryhub-architectural-role.md` | ✓ |
| Ratified ADR | ADR-0098 Semantic Resolution Participation Model | `docs/adr/ADR-0098-semantic-resolution-participation-model.md` | ✓ |
| Ratified ADR | ADR-0099 Common Resolution Vocabulary | `docs/adr/ADR-0099-common-resolution-vocabulary.md` | ✓ |
| Ratified ADR | ADR-0100 Architectural Identity Model | `docs/adr/ADR-0100-architectural-identity-model.md` | ✓ |
| Ratified ADR | ADR-0101 Plugin Distribution, Manifest & Identity | `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md` (Status: Ratified) | ✓ |
| Ratified ADR | ADR-0102 Capability & Trait Architecture | `docs/adr/ADR-0102-capability-trait-architecture.md` (Status: Ratified, §23 Filed footer) | ✓ |
| Authority Discussion | Topic 3 Shared Understanding | `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/RESOURCES-AND-EXPOSURE-SHARED-UNDERSTANDING-01.md` — header confirms "Topic 3 - Resources & Exposure", Status: Shared Understanding Reached, Pre-ADR / non-ratified | ✓ |
| Evidence | D1–D7 ECOS-E Preparatory Evidence Review | `ECOS-E-PREPARATORY-EVIDENCE-REVIEW/D1-EXECUTIVE-SUMMARY.md` … `D7-ECOS-E-READINESS-ASSESSMENT.md` — all seven present; D2-TOPIC-BY-TOPIC-REVIEW.md covers Topic 3 | ✓ |
| Programme | ADR Programme Record | `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md` | ✓ |

Numbering validation (Observed): ADR-0103 is the next sequential number after ADR-0102; no collision in `docs/adr/` (directory listing verified — ADR-0101 and ADR-0102 present, no ADR-0103 file). Proposed draft filename per convention, matching commission §13 expected artefact: `ADR-0103-resource-architecture.md` (Recommended — draft not yet provided).

## 3. Consistency Checks

**Scope boundaries (Observed, consistent):** Commission §5 maps out-of-scope concerns exactly to the successor boundaries recorded in the ratified ADR-0102 ratification act and programme record — Capability/Trait/Capability Dependencies/Capability Matching/Capability Registration/Capability Hydration → ADR-0102 (consumed, not redefined); Selection/Resolution/Admission/Scheduling/Candidate Sets/Resolution Outcomes → ADR-0104; Trust/Integrity/Governance Consequences/Trust Evaluation → ADR-0105; Query Syntax/Operators/Collection Semantics/Language Surfaces → ADR-0106. The filtering/selection split (§5 ADR-0104, AP-3, CD-3) is internally consistent: ADR-0103 may define Resource Filtering (candidate reduction); it may not define Resource Selection or any selection behaviour.

**Pre-anchored boundary (Observed):** This commission arrives at a boundary the ratified baseline already anticipates. ADR-0102 pre-anchors ADR-0103 ownership of resource concerns at multiple locations: header `Blocks: ADR-0103, ADR-0104, ADR-0105, ADR-0106`; §4 Decision ("Resources remain a separate dimension governed by ADR-0103"); §4A NR-3 Resource Separation ("Resource ownership remains with ADR-0103"); §5.3 Resource ("Probing or observing whether a resource exists is Resource Observation and remains owned by ADR-0103 (BC-1)"); §16 Relationship To ADR-0103 (explicit ownership list); §17A BC-1 Resource Boundary ("These concerns belong exclusively to ADR-0103"); §21 RA-9. Commission §5 and §13 are consistent with all of these.

**Consumed decisions (Observed, consistent):**
- CD-1 (ADR-0101 identity ownership; resources do not define or alter identity and are not identity) — matches ADR-0101 boundary ownership and the identity/compatibility separation.
- CD-2 (resources architecturally distinct from Capability and Trait) — matches ADR-0102 §4, NR-3, §5.3, and RA-9.
- CD-3 (resource participation must not collapse Matching and Selection) — matches ADR-0102 §11.4 matching model, in which resource filtering operates as candidate reduction rather than selection, and ADR-0102 §16, which anticipated that matching may eventually consume Resource information while selection remains with ADR-0104.
- CD-4 (ADR-0100 identity constraints; resource architecture shall not introduce identity-resolution mechanisms) — matches ADR-0100 A5 and the reserved-concerns set.

**Problem statement (Observed, consistent):** Commission §3 aligns with the ECOS-E preparatory evidence findings recorded during the ADR-0101/0102 lineage (D9/D10 heritage) — resource declaration and observation are materially absent or implementation-specific in the estate, with no formal resource architecture, while exposure mechanisms and capability surfaces exist as adjacent but distinct concerns.

**Initial positions and anticipated rejections (Observed, consistent):** AP-1 (resources are observed, not assumed), AP-2 (resources belong to execution environments and nodes; not Capability/Trait/Identity), AP-3 (filtering participates; selection prohibited), AP-4 (freshness state model: Current/Recent/Unknown/Unavailable), AP-5 (federation federates observations, not assumptions), AP-6 (observation surfaces and availability surfaces separate), and AP-7 (exposure mechanisms such as REST/CLI/Web/Sutarti are not themselves Resources) are consistent with the ratified baseline and the Topic 3 shared understanding. AP-7 is additionally consistent with ADR-0102 §5.3's boundary treatment. AR-1…AR-7 are consistent with CD-1…CD-4, ADR-0100 A5, and the ratified Capability/Trait/Resource separation.

## 4. Commission ACCEPTED

```text
ADR-0103 Commission — Resource Architecture

Status:     ACCEPTED
Date:       2026-10-27
Accepted by: Current Fugue Executor

All designated inputs verified present and readable.
All scope, consumed-decision, and boundary structures
verified consistent with the ratified baseline,
including the ADR-0102 pre-anchored ADR-0103 boundary.

ADR-0103 is accepted for the drafting phase.
```

## 5. Drafting Posture

Per commission §12, the ADR-0103 lifecycle follows the ADR-0101/ADR-0102 precedent (Commission → Manual Draft → Draft Review → Amendment Cycle → Validation → Ratification Package → Authority Ratification), and **the draft will be supplied separately by the authority**. The executor has **not** drafted ADR-0103 and will not do so absent explicit direction that drafting is the executor's task.

Upon receipt of the draft (or an explicit drafting direction), the anticipated pipeline — subject to authority direction — follows the established precedent:

```text
Draft provided
    ↓
Draft review (evidence-based, estate-aligned)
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

- ADR-0101 remains governing authority for Plugin Identity, Distribution, Manifest, Registration — consumed, not redefined.
- ADR-0102 remains governing authority for Capability, Trait, Capability Dependencies, Capability Registration, Capability Matching, Capability Hydration — consumed, not redefined.
- ADR-0100 A5 remains binding: no generic resolver; resources introduce no identity-resolution mechanisms.
- Resource Filtering is owned by ADR-0103; Resource Selection, Resolution, Admission, Scheduling, and Candidate Sets are not (ADR-0104).
- Trust/Integrity (ADR-0105), Query Syntax/Grammar/Operators/Collection Semantics (ADR-0106), and Compatibility (ADR-0006) remain out of scope.
- Observation is distinguished from assumption; federation federates observations, not truth (AP-1, AP-5, AR-5, AR-7).
- No ADR status changes, no `docs/adr/README.md` updates, and no commits absent explicit authority direction.