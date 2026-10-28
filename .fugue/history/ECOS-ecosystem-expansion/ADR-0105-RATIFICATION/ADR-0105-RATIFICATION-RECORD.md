# ADR-0105 Ratification Record
# Provenance, Trust & Integrity

**Record status:** COMPLETED — ratification enacted
**Prepared:** 2026-10-27
**Enacted:** 2026-10-27 by AD-ADR-0105-RATIFICATION-01 (figurativelycthulhu, Technical Lead; Status: ENACTED)
**Commission:** ADR-0105 Ratification Package Commission
**Precedent:** ADR-0101, ADR-0102, ADR-0103, ADR-0104 ratification records

This record was prepared as determination text only and has since been ENACTED.
Authority disposition AD-ADR-0105-RATIFICATION-01 was filed 2026-10-27 with
Status: ENACTED. ADR-0105 is ratified effective 2026-10-27.

---

# 1. Identification

| Field | Value |
|---|---|
| ADR Number | ADR-0105 |
| ADR Title | Provenance, Trust & Integrity |
| Authority | figurativelycthulhu (Tech Lead) |
| Prepared Date | 2026-10-27 |
| Ratification Date | 2026-10-27 (ENACTED: AD-ADR-0105-RATIFICATION-01) |
| Status Change | Draft → Ratified (performed under AD-ADR-0105-RATIFICATION-01 §10) |
| ADR File | docs/adr/ADR-0105-provenance-trust-integrity.md |
| ADR Status At Preparation | Draft (1,157 lines; uncommitted working tree) |

At time of preparation:

- ADR-0105 Status: Draft (single occurrence, §header)
- Not ratified
- Not approved
- Not implementation authority
- Depends On (§header L7): ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101, ADR-0102, ADR-0103, ADR-0104
- Blocks (§header L8): ADR-0106

---

# 2. Inputs Considered

## Commission Record

ADR-0105 Commission Record
(`.fugue/history/ECOS-ecosystem-expansion/ADR-0105-DRAFTING/00-COMMISSION-RECORD.md`)
— commission ACCEPTED; Topic 4 Shared Understanding filename verified exact-match;
"D2 Topic 4 Review" verified drift-free at D2 L74.

## Topic 4 Shared Understanding

PROVENANCE-TRUST-AND-INTEGRITY-SHARED-UNDERSTANDING-01.md

## Authority Support Discussion

AUTHORITY-DISCUSSION-SUPPORT.md

## Draft Review

ADR-0105-DRAFTING/ADR-0105-DRAFT-REVIEW.md
Verdict: PASS WITH AMENDMENTS
(5 ratification-material amendments A-1…A-5; 8 clarification amendments A-6…A-13)

## Amendment Review

ADR-0105-DRAFTING/ADR-0105-AMENDMENT-REVIEW.md
Verdict: PASS
All 13 amendments applied. Zero missing. Zero partial applications.
Zero contradictions. Boundaries confirmed preserved.

## Ratified Dependencies

Predecessor ratification records and authority acts:

- AD-ADR-0101-RATIFICATION-01 (ADR-0101 Ratified)
- AD-ADR-0102-RATIFICATION-01 (ADR-0102 Ratified)
- AD-ADR-0103-RATIFICATION-01 (ADR-0103 Ratified)
- AD-ADR-0104-RATIFICATION-01 (ADR-0104 Ratified)

## Programme Record

PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md

## Evidence Inputs

- D1 Executive Summary
- D2 Topic 4 Review
- D3 Blast Radius Matrix
- D4 Chord Impact Matrix
- D5 ADR Recommendation Matrix
- D6 Implementation Sequence Proposal
- D7 ECOS-E Readiness Assessment

## Ratified Baseline Consumed

Per ADR-0105 §18C estate relationships (Observed):

- ADR-0005, ADR-0010, ADR-0011, ADR-0012, ADR-0013 — Consumed
- ADR-0020, ADR-0021, ADR-0022 — Consumed
- ADR-0007, ADR-0018 — Consumed
- ADR-0054 — Consumed
- ADR-0019 — Clarified
- ADR-0048 — Clarified

Plugin Architecture ratified baseline:

- ADR-0006 (compatibility ownership; §18D relationship recorded)
- ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100
- ADR-0101, ADR-0102, ADR-0103, ADR-0104

---

# 3. Ratification Basis

## Provenance

Provenance is established as first-class architecture: the immutable record of
historical facts regarding plugin origin, publication, and evaluation history
(§6A.1 provenance chain, §6B provenance evaluation inputs, NR-10 immutability).
Historical provenance persists and is never rewritten by trust, integrity, or
governance (§6A.1; §8A event records are additive only).

## Trust

Trust is established as a current-state evaluation of a plugin or distribution
as participated into resolution and admission flows — distinct from provenance
(history) and from identity (P-2, §15). Trust does not own resolution; it
participates (§11.1; ADR-0104 §14.2 participation-only handoff accepted).

## Integrity

Integrity is established as evidence of consistency between declared and
observed state — distinct from Trust (P-3, §8.3) and from Identity (Integrity
≠ Identity per commission success criteria; no identity-resolution mechanism is
introduced, preserving ADR-0100 A5).

## Trust Evaluation

Trust Evaluation surfaces are established as architectural foundation (§4B
FA-1). ADR-0105 establishes trust evaluation surfaces; it does NOT establish
trust decisions (§4B FA-4). Composite trust layering is recorded: plugin
declares trust metadata, runtime evaluates trust, engines apply findings,
governance determines consequences (§7A).

## Integrity Evaluation

Integrity Evaluation surfaces are established (§4B FA-5). Organisation-specific
integrity rules are NOT established (§4B FA-6). Integrity evaluation inputs are
recorded (§8.2); integrity events are recorded as additive audit records
including original hash, current hash, integrity status, and failure reason
(§8A, NR-5 expanded).

## Governance Consequences

Governance Consequence is distinguished from Trust Evaluation (P-4, §9.2).
Governance consequences SHALL follow findings and SHALL NOT produce findings
(NR-9). The change-tolerance posture is recorded:
Integrity State → Governance Decision → Operational Consequence;
automatic execution prevention on integrity failure is REJECTED (RA-9).

## Transport Integrity

ADR-0105 accepts the Observation Transport Integrity handoff routed by
ADR-0103 §11.6 (§10.1), including the recorded estate hazard
`verify_signatures=False` (observed at
chorais/execution/distributed_registry_sync_engine.py L188–221). Signature
verification remains an integrity input; transport-integrity governance
responsibility is explicitly accepted by ADR-0105.

## Trust-Boundary Exposure

ADR-0105 accepts the Trust-Boundary Exposure concern routed by ADR-0103
(§10.2, resolving ADR-0103 OQ-6): federated observations crossing trust
boundaries are evaluated under ADR-0105 trust/integrity surfaces without
granting ADR-0103 ownership of trust.

## Auditability

Auditability is mandatory (AP-5; NR-5). Audit coverage spans trust evaluation,
integrity evaluation, provenance evaluation, and governance consequences
(§7A, §9A). Integrity and governance events are recorded as additive records
that do not rewrite provenance (§8A).

## Determinism Composition

Trust and integrity findings participate in resolution and admission as
recorded inputs, frozen at point of consumption (§18B). ADR-0096 replay
identity is preserved; ADR-0104 frozen-selection ownership is preserved; no
alternate replay logic is introduced. Replay is new execution, evaluated
under current trust and current governance (§6A.3; ADR-0104 ownership of
replay preserved).

## Boundary Enforcement

Foundation-versus-policy boundary is explicit (§4B FA-1…FA-6): participation
surfaces are established; trust decisions, governance policies, and
organisation-specific integrity rules are not. Estate trust/provenance
surfaces (RegistrySignature, trust_rank, TrustScale, SecurityLevel, provenance
chain machinery, governance-fatal machinery, attestation surfaces) are
acknowledged under the consumption-inventory guardrail (§18C) — consumed, not
redefined. Forward architectural concerns (§21A) are recorded-not-adopted.
Estate relationships are recorded (§18C): ADR-0005/0010/0011/0012/0013/
0020/0021/0022/0007/0018/0054 Consumed; ADR-0019/0048 Clarified. ADR-0006
compatibility relationship recorded (§18D): compatibility owned by ADR-0006,
consumed, not redefined.

---

# 4. Authority Determination

ENACTED by AD-ADR-0105-RATIFICATION-01, 2026-10-27 (figurativelycthulhu,
Technical Lead; Status: ENACTED).

The prepared determination text below was accepted and enacted by the
authority act. ADR-0105 is ratified, effective 2026-10-27, and adopted into
the Chorais architectural baseline as Binding Architecture for successor
Plugin Architecture work.

---

PREPARED AND ENACTED DETERMINATION:

ADR-0105
Provenance, Trust & Integrity

is recommended for ratification on the basis that:

1. ADR-0105 faithfully captures the Topic 4 Shared Understanding
   (Provenance, Trust & Integrity) as confirmed by the draft review
   (PASS WITH AMENDMENTS) and amendment review (PASS).

2. The amendment set A-1 through A-13 is fully applied with zero missing,
   zero partial applications, and zero contradictions.

3. The mandatory separations hold:
   - Observation ≠ Trust (P-1, §17)
   - Identity ≠ Trust (P-2, §15; ADR-0100 A5 preserved)
   - Trust ≠ Integrity (P-3, §8.3)
   - Governance Consequence ≠ Trust Evaluation (P-4, §9.2, NR-9)

4. The foundation-versus-policy boundary is explicit (§4B FA-1…FA-6):
   surfaces established; decisions, policies, and organisation-specific
   rules not established.

5. The routed concerns from ADR-0103 (Observation Transport Integrity,
   Trust-Boundary Exposure, Provenance Relationship) and ADR-0104
   (Trust Participation, Admission Participation, Governance Participation,
   FB-3 Trust/Integrity/Governance implications) are accepted without
   redefining predecessor-owned concepts.

6. Determinism composition preserves ADR-0096 replay identity and ADR-0104
   frozen-selection ownership (§18B, §6A.3).

7. No ratification blockers remain.

ADR-0105 is ratified, effective 2026-10-27, and adopted as Binding
Architecture within the Chorais architectural baseline for all successor
Plugin Architecture work. Status change Draft → Ratified performed.

---

# 5. Ownership

Upon ratification, ADR-0105 owns:

| Concept | Basis in ADR |
|---|---|
| Provenance Evaluation | §6A, §6B |
| Trust Evaluation | §8, §7A |
| Integrity Evaluation | §8.2, §8.3, §8A |
| Governance Consequences | §9.2, NR-9 |
| Trust Participation | §11.1 (Resolution-time and Admission participation surfaces) |
| Integrity Participation | §11 surfaces |
| Governance Participation | §11.2, §11.3 |
| Transport Integrity Governance | §10.1 (ADR-0103 §11.6 handoff accepted) |
| Trust-Boundary Evaluation | §10.2 (ADR-0103 OQ-6 routed concern) |

Provenance itself is first-class architecture under NR-10 immutability; the
provenance chain machinery is consumed under the §18C guardrail while
provenance evaluation ownership is ADR-0105.

---

# 6. Explicit Non-Ownership

## ADR-0101

ADR-0105 does not own:

- Plugin
- Manifest
- Identity
- Registration
- Distribution

Identity remains ADR-0101/ADR-0100. Identity ≠ Trust is preserved (P-2, §15);
no identity-resolution mechanism is introduced (ADR-0100 A5 preserved).
Publisher identity and plugin-of-origin are consumed as provenance inputs
(§6B) with the recorded ADR-0101 implementation dependency note.

## ADR-0102

ADR-0105 does not own:

- Capability
- Trait
- Capability Matching
- Capability Dependencies

## ADR-0103

ADR-0105 does not own:

- Resource
- Observation
- Federation
- Filtering
- Freshness

Observation ≠ Trust is preserved (P-1, §17). ADR-0105 accepts routed concerns
(Transport Integrity, Trust-Boundary Exposure, Provenance Relationship) without
redefining observation architecture. ADR-0103 §14.1 ownership grant for
pipeline trust/governance-consequence is accepted (§11A).

## ADR-0104

ADR-0105 does not own:

- Candidate
- Candidate Set
- Selection
- Resolution
- Admission
- Failure Behaviour
- Scheduling

Participation ≠ Ownership is preserved (§11.1–11.3; ADR-0104 §14.2/§10.4).
FB-3 trust, integrity, and governance implications are accepted; FB-3 failure
behaviour, resolution behaviour, and outcome taxonomy remain ADR-0104.

## ADR-0106

ADR-0105 does not own:

- Query Syntax
- Operators
- Grammar
- Collection Semantics

## ADR-0006

ADR-0105 does not own:

- Compatibility

Compatibility owned by ADR-0006; consumed, not redefined (§18D).

## Separately Preserved Positions

- FB-3 remediation implementation is successor work, not ADR-0105 ownership;
  ADR-0105 accepts only its trust, integrity, and governance implications
  (§11.4).
- Forward Architectural Concerns (§21A): nine concern classes plus DQ-1…DQ-7
  and SU OQ-3/OQ-4 are recorded-not-adopted.
- Open Questions OQ-1…OQ-7 remain open and Deferred (§21); the programme-level
  Plugin Architecture Open Questions Review follows after ADR-0106
  ratification per commission §11 and is not part of ADR-0105.
- Estate trust/provenance surfaces are acknowledged under the consumption
  guardrail (§18C), not adopted as ADR-0105 ownership.

---

# 7. Accepted Handoffs

## From ADR-0103

| Handoff | Acceptance in ADR-0105 | Status |
|---|---|---|
| Observation Transport Integrity | §10.1 incl. verify_signatures=False hazard; ADR-0103 §11.6 routing cited | Accepted |
| Trust-Boundary Exposure | §10.2 (ADR-0103 OQ-6) | Accepted |
| Provenance Relationship | §10.3 (ADR-0103 OQ-5) | Accepted |
| §14.1 pipeline trust/governance-consequence ownership grant | §11A | Accepted |

## From ADR-0104

| Handoff | Acceptance in ADR-0105 | Status |
|---|---|---|
| Trust Participation | §11.1 (Resolution-time + Admission surfaces; ADR-0104 §14.2 participation-only) | Accepted |
| Admission Participation | §11.3 (Admission consumes governance and trust outcomes; ownership remains ADR-0104) | Accepted |
| Governance Participation | §11.2 | Accepted |
| FB-3 Trust Implications | §11.4 | Accepted |
| FB-3 Integrity Implications | §11.4 | Accepted |
| FB-3 Governance Implications | §11.4 | Accepted |

FB-3 acceptance carries no ownership of Failure Behaviour, Resolution
Behaviour, or Outcome Taxonomy (ADR-0104 preserved).

---

# 8. Successor Relationships

## ADR-0106 (Chord Query Surfaces & Collection Semantics)

ADR-0105 hands toward ADR-0106:

- Trust Query Surfaces — exposure of trust findings/state to query surfaces
  (§7A, §11.1)
- Governance Query Surfaces — exposure of governance consequence records to
  query surfaces (§9A)
- Provenance Query Surfaces — exposure of provenance chain facts to query
  surfaces (§6A, §6B)
- Language-Level Collection Semantics — ADR-0106 owns grammar, syntax,
  operators, and collection semantics over these surfaces; ADR-0105 defines
  none of them

Per ADR-0105 §3A, illustrative examples in the ADR do not constitute query
language definitions; ADR-0106 boundary preserved.

---

# 9. Ratification Outcome

ENACTED.

Ratified by authority disposition AD-ADR-0105-RATIFICATION-01, filed
2026-10-27, Status: ENACTED, effective immediately upon filing.

The post-ratification actions authorised by the act (§10) have been executed:

1. ✅ ADR-0105 Status updated: Draft → Ratified
2. ✅ ADR-0105 §1 updated to record this disposition
3. ✅ Filed footer applied (ADR-E convention, following ADR-0101–ADR-0104)
4. ✅ ADR-0105-RATIFICATION-RECORD.md completed (this record; PREPARED → COMPLETED)
5. ✅ ADR-0105-RATIFICATION-CHECKLIST.md completed (post-ratification actions marked executed)
6. ✅ ADR-0105 added to docs/adr/README.md (after the ADR-0104 index entry)
7. ✅ Ratification package committed as a single ratification commit

---

# 10. Discipline Record

This record was prepared under the ADR-0105 Ratification Package Commission
with the following constraints honoured at preparation time:

- ADR-0105 not modified during package preparation
- ADR status not changed during package preparation (remained Draft)
- docs/adr/README.md not updated during package preparation
- No commits created during package preparation
- No implementation work performed
- No successor ADRs created
- No new architecture verdict issued (PASS verdict already exists from
  ADR-0105-AMENDMENT-REVIEW.md)

Upon enactment of AD-ADR-0105-RATIFICATION-01, the act's §10 authorised
post-ratification actions were executed as recorded in §9 above.