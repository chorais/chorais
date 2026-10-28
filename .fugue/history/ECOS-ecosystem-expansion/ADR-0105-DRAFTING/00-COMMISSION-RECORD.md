# ADR-0105 Commission Record — Provenance, Trust & Integrity

**Commission:** ADR-0105 Commission Record (Provenance, Trust & Integrity)
**Received:** Authority chat direction, 2026-10-27
**Authority basis:** Following AD-ADR-0104-RATIFICATION-01 — **ENACTED** (ADR-0104 ratified and post-ratification actions executed; commit `4dfebf66`). Drift note (Inferred): the commission header states "Following completion of ADR-0104 ratification package preparation", which reflects the package-preparation state at authoring time; at receipt the ratification act is already enacted and supersedes. Recorded drift; not a blocker.
**Predecessors:** ADR-0101 Plugin Distribution, Manifest & Identity — **Ratified** (AD-ADR-0101-RATIFICATION-01, 2026-10-27); ADR-0102 Capability & Trait Architecture — **Ratified** (AD-ADR-0102-RATIFICATION-01, 2026-10-27); ADR-0103 Resource Architecture — **Ratified** (AD-ADR-0103-RATIFICATION-01, 2026-10-27); ADR-0104 Resolution, Selection, Admission & Candidate Sets — **Ratified** (AD-ADR-0104-RATIFICATION-01, 2026-10-27)
**Phase directory:** `ADR-0105-DRAFTING/` (this record)

---

## 1. Commission Receipt

ADR-0105 (Provenance, Trust & Integrity) is formally commissioned as the fifth successor ADR under the ratified ADR-0101/0102/0103/0104 baseline. The commission describes ADR-0105 as consuming Identity (ADR-0101), Capability/Trait (ADR-0102), Resource (ADR-0103) and Candidate Sets/Selection/Resolution/Admission (ADR-0104) without redefining any of them. The commission defines purpose (§1), inputs (§2, including the instruction to "Use actual verified filenames"), problem statement (§3), scope (§4), explicit out-of-scope (§5), a mandatory Foundation-vs-Policy separation (§6, FA-1…FA-6: ADR-0105 establishes governance/trust/integrity **participation and evaluation surfaces**, not governance policy, trust decisions, or organisation-specific integrity rules), architectural questions (AQ-1…AQ-12), initial authority positions (AP-1…AP-7: all participate-not-own; auditability mandatory; provenance first-class; external composability), a Forward Architectural Concerns mechanism (§9/§10 — record-but-do-not-resolve: organisation-specific governance policy, admission policy frameworks, trust scoring schemes, reputation systems, federated governance models, cross-domain governance, risk models, operational exception models, human approval workflows), a Post-ADR-0106 Cleanup Directive (§11 — a programme-level "Plugin Architecture Open Questions Review" after ADR-0105/0106 ratification, explicitly not part of ADR-0105 and not blocking ratification), success criteria (§12: Trust ≠ Resolution, Governance ≠ Admission, Integrity ≠ Identity), and drafting process (§13).

Per commission §13: **drafting is gated** — the ADR-0105 lifecycle follows the ADR-0101 through ADR-0104 precedent and the draft is supplied separately by the authority. This record provides that confirmation and acceptance. No ADR-0105 draft has been produced by the executor.

## 2. Input Verification (Observed, 2026-10-27)

### 2.1 Ratified baseline

| Input class | Artefact | Location | Verified |
|---|---|---|---|
| Ratified ADR | ADR-0006 Registry Version Compatibility Model | `docs/adr/0006-registry-version-compatibility-model.md` (legacy numeric filename — cited accurately) | ✓ |
| Ratified ADR | ADR-0095 Semantic Resolution Domains | `docs/adr/ADR-0095-semantic-resolution-domains.md` | ✓ |
| Ratified ADR | ADR-0096 Deterministic Selection & Identity Freeze | `docs/adr/ADR-0096-deterministic-selection-identity-freeze.md` | ✓ |
| Ratified ADR | ADR-0097 RegistryHub Architectural Role | `docs/adr/ADR-0097-registryhub-architectural-role.md` | ✓ |
| Ratified ADR | ADR-0098 Semantic Resolution Participation Model | `docs/adr/ADR-0098-semantic-resolution-participation-model.md` | ✓ |
| Ratified ADR | ADR-0099 Common Resolution Vocabulary | `docs/adr/ADR-0099-common-resolution-vocabulary.md` | ✓ |
| Ratified ADR | ADR-0100 Architectural Identity Model | `docs/adr/ADR-0100-architectural-identity-model.md` | ✓ |
| Ratified ADR | ADR-0101 Plugin Distribution, Manifest & Identity | `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md` (Status: Ratified; Filed footer ADR-A) | ✓ |
| Ratified ADR | ADR-0102 Capability & Trait Architecture | `docs/adr/ADR-0102-capability-trait-architecture.md` (Status: Ratified; Filed footer ADR-B) | ✓ |
| Ratified ADR | ADR-0103 Resource Architecture | `docs/adr/ADR-0103-resource-architecture.md` (Status: Ratified; Filed footer ADR-C) | ✓ |
| Ratified ADR | ADR-0104 Resolution, Selection, Admission & Candidate Sets | `docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md` (Status: Ratified; Filed footer ADR-D; ratified and committed at `4dfebf66`) | ✓ |

### 2.2 Authority discussion inputs

| Commission §2 name | On-disk artefact | Self-identification | Verified |
|---|---|---|---|
| `PROVENANCE-TRUST-AND-INTEGRITY-SHARED-UNDERSTANDING-01.md` | `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/PROVENANCE-TRUST-AND-INTEGRITY-SHARED-UNDERSTANDING-01.md` | "Topic 4 - Provenance, Trust & Integrity" (L3–4, L12); Status: Shared Understanding Reached; ends "Status: COMPLETE / Ready for: Topic 5 – Scheduling, Selection, Query Operators & Runtime Admission" (L964–966) | ✓ |
| "related authority-discussion support artefacts" | `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/AUTHORITY-DISCUSSION-SUPPORT.md` | — | ✓ |
| Programme record | `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md` | — | ✓ |

**No filename drift this cycle (Observed):** unlike the ADR-0104 commission, the named Topic 4 SU matches the on-disk filename exactly.

### 2.3 Evidence inputs

D1–D7 all present at `ECOS-E-PREPARATORY-EVIDENCE-REVIEW/`: `D1-EXECUTIVE-SUMMARY.md`, `D2-TOPIC-BY-TOPIC-REVIEW.md`, `D3-BLAST-RADIUS-MATRIX.md`, `D4-CHORD-IMPACT-MATRIX.md`, `D5-ADR-RECOMMENDATION-MATRIX.md`, `D6-IMPLEMENTATION-SEQUENCE-PROPOSAL.md`, `D7-ECOS-E-READINESS-ASSESSMENT.md` (plus `00-COMMISSION-RECORD.md`).

**"D2 Topic 4 Review" is drift-free this cycle (Observed):** the commission's evidence input maps directly to D2's own Topic 4 section at L74 — "Topic 4 — Provenance, Trust and Integrity (SU: PROVENANCE-TRUST-AND-INTEGRITY-SHARED-UNDERSTANDING-01)". This is the inverse of the ADR-0104 cycle, where the programme-ordinal label diverged from evidence-topic numbering; here the ADR-0105 domain is genuinely evidence Topic 4, consistent with the Topic-4 SU self-identification.

### 2.4 Predecessor ratification artefacts (Observed)

Ratification directories present under `ECOS-ecosystem-expansion/`: `ADR-0101-RATIFICATION/`, `ADR-0102-RATIFICATION/`, `ADR-0103-RATIFICATION/`, `ADR-0104-RATIFICATION/` — each holding the ratification RECORD and CHECKLIST. ADR-0104's lifecycle is complete; its artefacts are committed at `4dfebf66` and are not reopened by this commission.

## 3. Consistency Checks

**Scope boundaries (Observed, consistent):** Commission §5 maps out-of-scope concerns exactly to ratified ownership — ADR-0101 (Plugin/Manifest/Identity/Registration), ADR-0102 (Capability/Trait/Matching/Dependencies), ADR-0103 (Resource/Observation/Federation/Filtering/Freshness), ADR-0104 (Candidate/Candidate Set/Selection/Resolution/Admission/Outcome Production/Replay — participation surfaces consumed only), ADR-0106 (Grammar/Syntax/Operators/Language Surfaces). This matches the non-ownership lists of the ADR-0102, ADR-0103 and ADR-0104 ratification acts, which all pre-anchor "Trust, Integrity, Governance Consequences → ADR-0105".

**Pre-anchored ADR-0105 boundaries (Observed):** The ratified baseline anticipates ADR-0105 at multiple locations, all consistent with commission §4/§5:

- ADR-0103 ratification record — ADR-0105 owns observation-transport integrity; §11.6 prohibits inheriting integrity-weakening transport postures (`verify_signatures=False` boundary consideration) without ADR-0105 governance; ADR-0103 resolves OQ-6 (trust-boundary exposure) and interacts with OQ-8 (observation authority) toward ADR-0105; ADR-0103 **receives** the provenance-relationship question OQ-5; NR-8 trust separation; §14.1 routes pipeline trust/governance-consequence evaluation ownership to ADR-0105.
- ADR-0104 — §14/§14.2 Trust & Governance Participation (participation surfaces only); §10.4 (trust/governance participate at admission; ownership remains ADR-0105); §15A; §18 (ADR-0103 §14.1 grant preserved — trust ownership remains ADR-0105); §19 untouched. Ratification act §11: ADR-0105 and ADR-0106 shall consume ADR-0104, not re-litigate Candidate/Candidate Set/Selection/Resolution/Admission/Failure Behaviour/Replay Composition.
- ADR-0102/0103/0104 ratification acts §7 — all pre-anchor Trust/Integrity/Governance Consequences ownership in ADR-0105.

**Foundation-vs-Policy structure (Observed, consistent):** Commission §6 (FA-1…FA-6) — establishing Governance Participation, Trust Evaluation Surfaces and Integrity Evaluation Surfaces without Governance Policy, Trust Decisions or organisation-specific Integrity Rules — is consistent with commission §4's SHALL-define list and with the ratified participation-only posture (ADR-0104 §14; AP-1…AP-7). Consistency at acceptance is recorded; the draft review verifies the surfaces-not-decisions boundary holds in the ADR text.

**Forward Architectural Concerns (Observed, consistent):** The §9/§10 record-but-do-not-resolve mechanism is consistent with the ratified separation of architectural foundation from governance policy and prevents future-GOV concerns contaminating the foundational ADR, per the commission's own §11 rationale.

**Post-ADR-0106 Cleanup Directive (Observed — recorded as programme follow-up):** Commission §11's "Plugin Architecture Open Questions Review" is explicitly not part of ADR-0105 and shall not block ratification. Recorded so it is not lost: it is a programme-level review to be performed after ADR-0105 and ADR-0106 ratification, to collect remaining OQs, future concerns and governance placeholders, eliminate duplication, and identify successor-programme candidates.

**Standing constraint from success criteria (Observed, consistent):** Commission §12's "Integrity ≠ Identity" must honour ADR-0100 A5 (no generic identity-resolution mechanisms) — recorded as a binding constraint on the draft.

**FB-3 disposition (Observed — not ADR-0105 material):** The FB-3 estate conflict lives at `chorais/execution/hub.py` L394–405 (`runtime_hub_fallback`); its disposition is ratified in ADR-0104 (act §8 AP-R6 — remediation is successor work). This commission does not assign FB-3 remediation to ADR-0105. Likewise ADR-0104's open questions OQ-2 (outcome taxonomy), OQ-4 (scheduling), OQ-6 (tie-breaks) and OQ-7 (policy precedence) remain ADR-0104's; only ADR-0103 OQ-5 (provenance relationship) and OQ-6 (trust-boundary exposure) route TO ADR-0105, alongside the §11.6 transport-integrity boundary, §14.1 pipeline trust ownership and the OQ-8 (observation authority) interaction.

**Estate context for the later estate-alignment review (recorded, not acceptance-blocking):** Existing trust/provenance ADRs in the estate (`ADR-0005`, `ADR-0010`–`ADR-0013`, `ADR-0019`–`ADR-0022`, `ADR-0048`, `ADR-0054`) will require alignment assessment at draft review; ADR-0103 §12.5 inventory guardrail and X7CP25/X7CP26 future-provenance expectations (A-7) and the §9.3 runtime-state vocabulary guardrail are standing estate-side constraints.

## 4. Commission ACCEPTED

```text
ADR-0105 Commission — Provenance, Trust & Integrity

Status:      ACCEPTED
Date:        2026-10-27
Accepted by: Current Fugue Executor

All designated inputs verified present and readable.
The Topic 4 Shared Understanding matches its on-disk
filename exactly (no filename drift this cycle), and the
commission's "D2 Topic 4 Review" evidence reference is
drift-free (Topic 4 = Provenance, Trust and Integrity at
D2 L74).
All scope, foundation-vs-policy, forward-concerns and
boundary structures verified consistent with the ratified
baseline, including the pre-anchored ADR-0105 boundaries
in ADR-0103 and ADR-0104 and the Trust/Integrity/
Governance-Consequences routing in the ADR-0102, ADR-0103
and ADR-0104 ratification acts.
Authority-basis drift recorded: ADR-0104 ratification is
ENACTED (AD-ADR-0104-RATIFICATION-01, commit 4dfebf66)
and governs, superseding the commission header's
package-preparation wording.

ADR-0105 is accepted for the drafting phase.
```

## 5. Drafting Posture

Per commission §13, the ADR-0105 lifecycle follows the ADR-0101/0102/0103/0104 precedent (Commission → Manual Draft → Draft Review → Amendment Cycle → Validation → Ratification Package → Authority Ratification), and **the draft will be supplied separately by the authority**. The executor has **not** drafted ADR-0105 and will not do so absent explicit direction that drafting is the executor's task.

Expected draft artefact (anticipated name following the ADR-0103 short-slug convention; exact filename to follow the authority's supplied draft): `docs/adr/ADR-0105-provenance-trust-integrity.md` in Draft status. Verified absent at acceptance time (`docs/adr/` listing ends at ADR-0104 + README). Numbering validated: 0105 is next sequential after ADR-0104; no collision in `docs/adr/`.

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
- ADR-0102 remains governing authority for Capability, Trait, Capability Dependencies, Capability Matching — consumed, not redefined.
- ADR-0103 remains governing authority for Resource, Resource Observation, Resource Measurement, Availability Surfaces, Resource Federation, Resource Freshness, Resource Filtering — consumed, not redefined; its §11.6 transport-integrity boundary, §14.1 trust-ownership grant and OQ-5/OQ-6 routing are received material.
- ADR-0104 remains governing authority for Candidate, Candidate Set, Selection, Resolution, Admission, Outcome Production, Failure Outcomes, Frozen Selection Composition, Deterministic Replay Inputs — participation surfaces consumed, not redefined; ADR-0105 shall not re-litigate them.
- ADR-0096 determinism remains authoritative and shall not be weakened.
- ADR-0100 A5 remains binding: ADR-0105 introduces no identity-resolution mechanisms; "Integrity ≠ Identity" (§12) is honoured within this constraint.
- Trust participates, does not own (AP-1); Governance participates, does not own (AP-2); Integrity participates, does not own (AP-3); Admission consumes governance and trust outcomes while admission ownership remains ADR-0104 (AP-4).
- Surfaces, not decisions (FA-1…FA-6): governance participation and trust/integrity evaluation surfaces are in scope; governance policy, trust decisions and organisation-specific integrity rules are not.
- Auditability is mandatory (AP-5); Provenance is first-class architecture (AP-6); Trust/Governance/Integrity must remain externally composable (AP-7).
- Forward Architectural Concerns (§10) are recorded, not resolved or silently embedded.
- Evidence consumption follows the drift resolutions recorded in §2 (D2 Topic 4 for evidence; exact on-disk SU filename).
- The §11 Post-ADR-0106 Cleanup Directive is a programme follow-up, not ADR-0105 scope and not ratification-blocking.
- No ADR status changes, no `docs/adr/README.md` updates, and no commits absent explicit authority direction.