# ADR-0159: Registry Family Federation Model — Ratified Family Federation Doctrine for Registry Architecture

**Status:** Accepted — AD-ADR-FAM-02-SUBMISSION-01 (2026-11-26; AC-FAMFED-1..17 all SATISFIED; O-FAMFED-1 Family Structural Participation Model ADOPTED; Family Federation ESTABLISHED — establishes NO capability, structural only per the Capability Clarification; Family Structural Participation DETERMINED; Cross-Level References DETERMINED; FFM-06/FFM-07/FFM-08 and NEST W-2 DISCHARGED; per-relationship residue CONSUMED by ADR-0156 §19; No New Failure Classes CONFIRMED; Family Architecture Corpus COMPLETE; Wave 3 IN PROGRESS)
**Date:** 2026-11-26
**Category:** Registry Architecture — Family Federation
**Depends On:** ADR-0151 Registry Identity Model · ADR-0152 Registry Addressability Model · ADR-0153 Registry Resolution Model · ADR-0154 Declaration Admission Governance · ADR-0155 Federation Architecture Model · ADR-0156 Registry Discovery Model · ADR-0157 Registry Trust And Provenance Model · ADR-0158 Family Governance Model · TM-1 Domains Own · FM-7 Families Hold · TP-1/TP-3 Only Families Hold / Objects Participate · FM-5 No Grouping Above Family · FED-1/FED-2/FED-4 · DIS-5 · RL-3 (record plane, consumed unchanged) · AD-ADR-ADDR-01-SUBMISSION-01 §14 Fabric Scope Clarification · CON-2 · TR-LAYER-1 · FR-CAN-1
**Blocks:** None directly; completes the Family Architecture corpus (ADR-FAM-01 + ADR-FAM-02); ADR-MESH-01 (mesh participation) remains a future concern; CRI-LT-1 (empirical validation) remains ungated
**Supersedes:** None (ratification and disposition ADR; no adopted doctrine reopened — ADR-0151..0158, TM-1, FM-7, TP-1, TP-3, FM-5, FED-1/FED-2/FED-4, DIS-5, RL-3 and the ADDR-01 Fabric Scope Clarification are consumed unchanged; no source record is amended; the sub-lattice, flattening, replication and delegation determinations are layered over ratified doctrine)
**Origin:** REGISTRY-ARCHITECTURE — Architecture Adoption — Wave 3 — ADR-FAM-02-COMMISSION-01 (Authority: Tech Lead)
**Ratification:** AD-ADR-FAM-02-SUBMISSION-01 — Authority Determination "Family Federation Model Submission Review" (Tech Lead, 2026-11-26): disposition ACCEPTED; promoted from candidate CAND-0159. O-FAMFED-1 Family Structural Participation Model adopted as standing architecture (§5); the Family Federation definition adopted — the consumption of declared family structure as governed declared state within federated interactions, with three ratified negations (not a federation regime, not a federation mechanism, not a participant class) (§6); the Capability Clarification adopted and incorporated at D-1 — Family Federation establishes NO capability and remains structural only, establishing neither authority, trust, ownership, visibility, participation nor compatibility; declared family structure may be consumed by other concerns and grants nothing (§7); the sub-lattice determination adopted — a family forms neither a lattice nor a sub-lattice in the authority sense, the only adopted sub-lattice model remaining the ADDR-01 Fabric Scope Clarification consumed unchanged, FFM-06 DISCHARGED (§8); the flattening determination adopted — flattening is not an architectural mechanism, flattened representations are rendering-class projections, and architectural obligations apply to outcomes, equivalent understanding, provenance and failure classification rather than projection shape, encoding or rendering, FFM-07 DISCHARGED (§9); the replication determination adopted — visibility projections and candidate knowledge may be held locally while authoritative declarations, authority grants, trust verdicts and acceptance decisions may never replicate as authoritative state, under the governing principle Replication ≠ Federation, FFM-08 partially dispositioned through replication (§10); the delegation determination adopted — governance, membership and lifecycle administration may be delegated while authority, authority evaluation, use evaluation, resolution authority and ownership may never be delegated, and cross-family delegation does not exist as an architectural regime, FFM-08 FULLY DISCHARGED (§11); the cross-level reference model adopted — permitted governance-plane references (Domain → Family; Family → Structure; Domain → Family Membership; Peer Domain ↔ Peer Domain) with prohibited references (family ownership, family authority and family trust claims; family-as-boundary substitution), RL-3 confirmed unchanged at the record plane, NEST W-2 DISCHARGED (§12); the federation-participation determination adopted — Authority Domains are the only federation participants, family structures cross boundaries only as declared state, and only FED-4 determines federation engagement (§13); the visibility/discovery determination adopted — family structure participates as governed declared state with no new discovery filter, discovery surface or visibility regime, ADR-0156 complete and unchanged (§14); the trust/provenance determination adopted — family structures are not trust subjects (trust subjects remain authority claims and capabilities), family structure crossing authority boundaries carries standard provenance under the ADR-0157 carriage model and must not travel as trust verdicts or authority grants (§15); failure semantics adopted through FR-CAN-1 with no new classes (FF-8/FF-3/FF-9/FF-10) and ADR-0153 ownership precedence unchanged (§16); family-federation-scope CON-2 adopted with equivalent projection shape, replication posture, rendering and trust outcomes NOT required (§17); the surface model adopted — Family Structural Participation and the Cross-Level Reference Model architectural, the fabric-scope designation addressability-class, and flattening, replication/caching/mirroring/exchange/delegation mechanics and staleness policies implementation-class (§18). Routing disposition: FFM-06, FFM-07, FFM-08 and NEST W-2 DISCHARGED; per-relationship residue CONSUMED by ADR-0156 §19; no additional routing required (§19). Deliverables D-FAMFED-1/D-FAMFED-2/D-FAMFED-3 RECEIVED; ADR-FAM-02 ACCEPTED (§20). Family Federation ESTABLISHED (§21). Family Architecture Corpus COMPLETE; ADR-FAM-01 and ADR-FAM-02 COMPLETE (§22). Wave 3 IN PROGRESS (§23).

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-FAM-02-COMMISSION-01 (Authority: Tech Lead)
- Source Refs:
  - Discovery Package: `.fugue/work/adr-candidates/CAND-0159-registry-family-federation-model-discovery-package.md` (D-FAMFED-1)
  - Analysis Package: `.fugue/work/adr-candidates/CAND-0159-registry-family-federation-model-analysis-package.md` (D-FAMFED-2)
  - Fixed registry doctrine (Wave 1/2/3): `docs/adr/ADR-0151-registry-identity-model.md`; `docs/adr/ADR-0152-registry-addressability-model.md` (authority designation; designation-not-grant); `docs/adr/ADR-0153-registry-resolution-model.md` (RG-1..RG-5; RG-6 rejected; failure-ownership precedence; scope non-widening); `docs/adr/ADR-0154-resolution-overlay-reconciliation.md` (§15 ordering-clarification pattern); `docs/adr/ADR-0155-federation-architecture-model.md` (FED-4 test; never-transfer triad; Multi-Authority Peer; §7 not-federation clarification; §15 Boundary-Constructs Clarification; §17 Topology Clarification); `docs/adr/ADR-0156-registry-discovery-model.md` (per-relationship visibility §19; two canonical filters; three surface classes); `docs/adr/ADR-0157-registry-trust-and-provenance-model.md` (TR-LAYER-1; six-element carriage floor; §11 MUST-NOT arm); `docs/adr/ADR-0158-registry-family-governance-model.md` (§7 Family reconciliation; §9 Membership Independence; §10–11 Family Boundary Clarification; §12 relationships; §14 Steward Clarification; §15 TM-1 authority claim; §16/§17 membership separations; §20 delegation restated-not-new)
  - Programme doctrine: TM-1 and FM-7 definitions — `.fugue/history/REGISTRY-ARCHITECTURE/RA-TAX-2/registry-taxonomy-v1.md`; settled family/peer positions — `.fugue/history/REGISTRY-ARCHITECTURE/RA-REL-3/registry-relationship-model-v1.md` (RL-3 record-plane Family→Family rejection L311–329); federation settled inputs — `.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/registry-federation-model-v1.md` (FED-1 L404–450; FED-2 L622–664; FED-4 L805–870) and `registry-discovery-model-v1.md` (DIS-5 L645–700)
  - Authority instruments: ADR-FAM-02-COMMISSION-01; AD-ADR-FAM-01-SUBMISSION-01; AD-ADR-ADDR-01-SUBMISSION-01 (§14 Fabric Scope Clarification); AD-ADR-FED-01/DISC-01/TRUST-01-SUBMISSION-01
  - Programme records: ED-29 — `.fugue/future/ED-29-registry-family-federation-model.md` (FFM-06/07/08 original language L349–408) and `.fugue/future/future-concern-register.md` (L780–813); PRR-01 — `.fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md` (§5 A-3 NEST residue L385–400; §12 L941); catalogue — `.fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/adr-catalogue-01.md` (§6 FAM-02 inventory L772–815; routing table L1048–1059)
  - Disposition: AD-ADR-FAM-02-SUBMISSION-01 (`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-ADR-FAM-02-SUBMISSION-01.md`)

**Evidence classes used in this ADR:**

```text
E-1  implementation evidence (conformance posture, never justification)
E-2  measured evidence
E-3  ratified doctrine (docs/adr/ and adopted programme determinations)
E-4  experienced judgement (declared where used)
E-5  authority determinations
E-6  informative/illustrative material (never evidence)
```

---

## Status

Accepted (Ratified) — AD-ADR-FAM-02-SUBMISSION-01, 2026-11-26.

This ADR was produced by the commissioned sequence Discover →
Analyse → Draft (ADR-FAM-02-COMMISSION-01 §14), submitted as
D-FAMFED-1/D-FAMFED-2/D-FAMFED-3, reviewed and ACCEPTED by
AD-ADR-FAM-02-SUBMISSION-01. All seventeen acceptance criteria
(AC-FAMFED-1..AC-FAMFED-17) were determined SATISFIED. The Authority
adopted O-FAMFED-1 Family Structural Participation Model as standing
architecture and determined Family Federation ESTABLISHED —
establishing NO capability and remaining structural only per the
adopted Capability Clarification — with Family Structural
Participation DETERMINED, Cross-Level References DETERMINED, the
sub-lattice, flattening, replication and delegation concerns
DISCHARGED. Registry Architecture now possesses ratified doctrine for
Identity, Addressability, Resolution, Declaration Admission
Governance, Federation, Discovery, Trust, Family Governance and
Family Federation; the Family Architecture corpus is COMPLETE.

One clarification was adopted by the ratifying act and is
incorporated at its determination: the Capability Clarification
(family federation establishes no capability and remains structural
only; it does not establish authority, trust, ownership, visibility,
participation or compatibility; declared family structure may be
consumed by other concerns and grants nothing — incorporated at
D-1). FFM-06, FFM-07, FFM-08 and NEST W-2 are DISCHARGED by this
ADR; the per-relationship residue is CONSUMED by ADR-0156 §19; no
additional routing is required. No new failure classes are
established. Wave 3 is IN PROGRESS. No implementation is authorised;
no doctrine was reopened; no source record is amended.

---

# 1. Title

```text
ADR-0159 — Registry Family Federation Model

Family Federation is the consumption of declared family
structure as governed declared state within federated
interactions — not a federation regime, not a federation
mechanism, not a participant class. It establishes no
capability and remains structural only: it grants no
authority, trust, ownership, visibility, participation or
compatibility. Families form neither lattice nor
sub-lattice in the authority sense; flattening is not an
architectural mechanism; visibility projections and
candidate knowledge may be held locally while
authoritative state never replicates; delegation extends
only to governance administration within declared rules.
Authority domains remain the only federation
participants; only FED-4 determines federation
engagement. Family structure crosses boundaries as
declared state with standard provenance — never as trust
verdicts or authority grants.
```

---

# 2. Status

```text
Accepted (Ratified) — AD-ADR-FAM-02-SUBMISSION-01,
2026-11-26.

Produced by the commissioned sequence
Discover → Analyse → Draft (D-FAMFED-1, D-FAMFED-2,
D-FAMFED-3); reviewed and ACCEPTED; O-FAMFED-1 ADOPTED
(Family Structural Participation Model); Family
Federation ESTABLISHED — establishes NO capability,
structural only per the Capability Clarification; Family
Structural Participation DETERMINED; Cross-Level
References DETERMINED; FFM-06/FFM-07/FFM-08 and NEST W-2
DISCHARGED; per-relationship residue CONSUMED by
ADR-0156 §19; No New Failure Classes CONFIRMED; Family
Architecture Corpus COMPLETE.

Wave 3 IN PROGRESS. No implementation authorised. No
doctrine reopened. No source record amended.
```

---

# 3. Context

Wave 1 established Identity (ADR-0151), Addressability
(ADR-0152), Resolution (ADR-0153) and Declaration Admission
Governance (ADR-0154). Wave 2 established Federation
(ADR-0155), Discovery (ADR-0156), Trust (ADR-0157) and Family
Governance (ADR-0158). ADR-0158 established how related
authority domains are governed as families but explicitly routed
FFM-06 (sub-lattice), FFM-07 (flattening), FFM-08
(replication/delegation mechanics) and NEST W-2 (cross-level
references) to ADR-FAM-02. The commission's Authority
Observation (§2, §13) framed the remaining question: ADR-0155
answered how authority domains federate; ADR-0158 answered how
families are governed; ADR-FAM-02 determines how governance
structures participate in federation — without creating new
forms of authority, trust or ownership unless explicitly
determined.

The corpus fixed what federation IS (interaction between
independent authority domains across an authority boundary,
tested per interaction by FED-4) and what a family IS (a declared
governance grouping holding declared structure and nothing
else). The remaining work was therefore disposition, not new
mechanism: determine whether family federation establishes any
capability (commission §11) and discharge the four routed
concerns.

---

# 4. Problem Statement

The governing question (commission §4):

```text
How do declared family structures
participate in federated architectures?
```

while preserving:

```text
Authority Locality
Trust Locality
Governance Locality
Equivalent Understanding
Fail-Closed Behaviour
```

The problem decomposed into the twelve mandatory questions
FFQ-1..FFQ-12 (commission §6) plus the four §7 routing
obligations (FFM-06, FFM-07, FFM-08, NEST W-2), addressed by
determinations D-1..D-14 below. Commission §11 required an
explicit answer on whether family federation establishes any
capability; any authority, trust or ownership conclusion would
have required explicit justification.

---

# 5. Decision Drivers

```text
DD-1  ADR-0155's never-transfer triad (authority, ownership,
      trust never transfer), the FED-4 per-interaction test and
      the Multi-Authority Peer topology are fixed; family
      federation must not become a bypass, gate, participant
      class or substitute for any of them.
DD-2  ADR-0158's Membership Independence Clarification (§9)
      established that membership establishes structure only;
      the commission §11 capability question extends that
      principle to federation scope.
DD-3  ADDR-01 §14 fixed the estate's only adopted sub-lattice
      model: a fabric-scoped designation (locator context/
      scope/operational boundary), never authority; authority
      derives from Authority Domains under FED-1/FED-4, not
      fabric placement, lattice membership or topology.
DD-4  FED-2 and DIS-5 fix that state does not propagate and
      authoritative state remains authoritative at source;
      replication must not contradict either.
DD-5  ADR-0157 fixed the six-element provenance carriage floor
      and the MUST-NOT arm (trust verdicts, authority grants,
      interpretations, acceptance decisions never travel as
      provenance); family structure crossing boundaries is
      bound by the same floor.
DD-6  ADR-0156 fixed per-relationship visibility (declaration/
      evaluation planes), two canonical filters and three
      surface classes; family structure must not become a new
      filter or surface class.
DD-7  RL-3's record-plane Family→Family edge rejection stands;
      any cross-level reference model must be governance-plane
      declared structure, not record-class edges.
DD-8  ADR-0153's failure ownership precedence and ADR-0155's
      Boundary-Constructs Clarification must be preserved
      without new failure classes (FR-CAN-1 closed).
DD-9  Commission §7 requires FFM-06, FFM-07, FFM-08 and NEST
      W-2 each to be DETERMINED or FURTHER ROUTED — none may
      remain implicitly unresolved; CRI-LT-1 remains ungated.
```

---

# 6. Options Considered

```text
O-FAMFED-1  Family Structural Participation Model — ADOPTED.
O-FF-A      Family-as-federation-participant model (families
            participate directly as federation parties) —
            rejected (a family is not an authority domain;
            contradicts ADR-0155 participation and ADR-0158 §6;
            would make family-boundary traversal federation-
            relevant against ADR-0158 §11).
O-FF-B      Authority-sub-lattice model (families form nested
            authority hierarchies) — rejected (contradicts
            FED-1, ADR-0155 §16, FM-5, RL-3 and ADDR-01 §14;
            re-introduces the grouping layer).
O-FF-C      Architectural flattening/replication layer —
            rejected (contradicts FED-2, DIS-5 and the
            restated CRI-1 position; flattening and
            authoritative-state replication are not
            architectural mechanisms).
O-FF-D      Cross-family delegation regime — rejected (no
            family holds anything to delegate except declared
            structure; cross-family arrangements are peer-domain
            governance coordination under FED-1).

(Detail: analysis package §§1–9.)
```

---

# 7. Decision

The Authority adopted determinations D-1 through D-14 as standing
architecture (AD-ADR-FAM-02-SUBMISSION-01 §§5–21).

## D-1 — Family Federation Definition (FFQ-1; AC-FAMFED-1) — ADOPTED

```text
Family Federation

=

Consumption Of Declared Family Structure
As Governed Declared State
Within Federated Interactions
```

Family Federation is not a federation regime, not a federation
mechanism and not a participant class (ratified negations,
determination §6).

The Capability Clarification (determination §7) is incorporated
here: Family Federation establishes NO capability and remains
STRUCTURAL ONLY. It does not establish authority, trust,
ownership, visibility, participation or compatibility. Declared
family structure may be consumed by other concerns — visibility
policy, discovery, trust evaluation as declared-state input,
addressability context — and grants nothing. This is the
consistent extension of the ADR-0158 Membership Independence
Clarification to federation scope, delivered in direct answer to
commission §11: no authority, trust or ownership conclusion is
justified by the corpus, so none is created.

Family federation never transfers authority, ownership or trust;
the ADR-0155 never-transfer triad holds unchanged at family scope.

## D-2 — Sub-Lattice Model (FFQ-2; FFM-06; AC-FAMFED-2, AC-FAMFED-13) — ADOPTED

```text
A Family forms NEITHER a lattice NOR a sub-lattice
in the authority sense.
```

The estate's only adopted sub-lattice model remains the ADDR-01
Fabric Scope Clarification, consumed unchanged: family addresses
may participate in locator construction as locator context, scope
or operational boundary — never as authority. Authority derives
from Authority Domains under FED-1/FED-4, not from fabric
placement, lattice membership or topology. Family structure is a
declared governance overlay over the Multi-Authority Peer
topology; membership changes nothing about member peerage.
Topology presents but does not invent authority (PRR-01 NEST C-2,
EXPLAINED by FED-4).

```text
FFM-06  DISCHARGED (determination §§8, 19)
```

## D-3 — Flattening Model (FFQ-3; FFM-07; AC-FAMFED-3, AC-FAMFED-14) — ADOPTED

```text
Flattening is NOT an architectural mechanism.
```

No flattening layer exists in the architecture and none is
adopted. Flattened representations are rendering-class
projections of federated visibility and candidate knowledge —
implementation-class, consistent with ADR-0155 §17.
Architectural obligations apply to outcomes — equivalent
understanding, provenance and failure classification — and not to
projection shape, encoding or rendering (ADR-0154 §15
ordering-clarification pattern). No layer at which flattening is
"allowed" is adopted, because no flattening mechanism exists to
allow.

```text
FFM-07  DISCHARGED (determination §§9, 19)
```

## D-4 — Replication Model (FFQ-4; FFM-08 part; AC-FAMFED-4) — ADOPTED

```text
MAY BE HELD LOCALLY (never authoritative):
  visibility projections
  candidate knowledge

MAY NEVER REPLICATE AS AUTHORITATIVE STATE:
  authoritative declarations (FED-2; DIS-5)
  authority grants
  trust verdicts
  acceptance decisions

Governing principle:
  Replication ≠ Federation — replicas and caches are
  not federation merely by existing (ADR-0155 §7);
  they participate in federation only when an
  interaction crosses an authority boundary
```

Declared family structure is declared state of the governing
domain: it may be exchanged as governed declared state on
consultation and held in visibility/candidate projections subject
to the same constraints — never copied as authoritative state.
Constraints on local holding: provenance preserved and extended,
never replaced; consumed read-only, never a substitute for
consultation; staleness is an evaluation-time condition
classified through existing classes.

```text
FFM-08  PARTIALLY DISPOSITIONED through Replication
        (determination §10)
```

## D-5 — Delegation Model (FFQ-5; FFM-08 part; AC-FAMFED-5) — ADOPTED

```text
MAY BE DELEGATED:
  governance administration
  membership administration
  lifecycle administration
  (within a family's declared governance rules, by
  governed declaration; mechanics implementation-class
  per ADR-0158 §20)

MAY NEVER BE DELEGATED:
  authority (TM-1 O-1 singular per concern; scope
    non-widening)
  authority evaluation (Layer A)
  use evaluation (Layer B)
  resolution authority (RG-1..RG-5 complete; RG-6
    rejected)
  ownership (families own nothing)
```

Cross-family delegation does not exist as an architectural regime
(determination §11): a family holds only declared structure, so a
family cannot delegate to another family. Where domains across two
families coordinate governance, that is peer-domain governance
coordination between authority domains under FED-1 — declared and
governed as such, not family delegation. The only authority
delegation remains TM-1 O-2 delegated definition authority,
granted by a Domain and held locally; it never transfers
meaning-authority away from the granting domain.

```text
FFM-08  FULLY DISCHARGED (determination §§10–11, 19)
```

## D-6 — Cross-Level Reference Model (FFQ-6; NEST W-2; AC-FAMFED-6, AC-FAMFED-16) — ADOPTED

```text
PERMITTED (governance plane; declared, governed,
existing classes only):
  Domain → Family              Governs (steward; TM-1)
  Family → declared
    governance structure       Holds (TP-1 discipline at
                               governance scope)
  Domain → Family Membership   Participates (declared
                               membership)
  Peer Domain ↔ Peer Domain    Peers-With (FED-1; unchanged
                               by membership)
  Family structure → member
    declared state             consumed read-only as
                               declared governance
                               structure

PROHIBITED:
  family ownership claims
  family authority claims
  family trust claims
  family-as-boundary substitution
  any cross-level reference conferring authority, trust,
    visibility or resolution posture
```

RL-3 is confirmed unchanged (determination §12): record-plane
Family→Family edges remain rejected. The permitted references are
declared governance structure, not record-class edges — the
layered distinction ADR-0158 §7 established. The per-relationship
residue from PRR-01 §5 A-3 is CONSUMED by ADR-0156 §19
(declaration plane owns relationship variation); NEST conditions
C-1/C-2/C-3 remain EXPLAINED by FED-4/DIS-5.

```text
NEST W-2  DISCHARGED (determination §§12, 19)
```

## D-7 — Federation Participation (FFQ-7; AC-FAMFED-7) — ADOPTED

```text
The only federation participants are Authority Domains.
```

Family structures do not participate directly; they cross
boundaries only as declared state, consumed by participants. Only
FED-4 determines federation engagement (determination §13).
Declared membership may be declared state that participants'
local policy consumes; it is never input to FED-4 and never
substitutes for it. Authorities may federate without family
membership and family members may refuse federation (ADR-0158
§17 unchanged).

## D-8 — Visibility And Discovery (FFQ-8; AC-FAMFED-8) — ADOPTED

Family structure participates in visibility and discovery as
governed declared state (determination §14). No new discovery
filter, discovery surface or visibility regime is established;
ADR-0156 remains complete and unchanged:

```text
- family structure is declared state subject to
  per-relationship visibility policy (ADR-0156 §19);
  evaluation remains requester-relative
- discoverable ⊆ visible ∩ operation scope — unchanged;
  family structure cannot make hidden state discoverable
- family structure is not a discovery filter class; the
  governance and collection filters stand unchanged
- no family discovery surface class exists; surfaces
  remain Local/Distributed/Federated execution scopes
- the family boundary adds no visibility or discovery
  semantics (ADR-0158 §11: crossing changes nothing)
```

## D-9 — Trust And Provenance (FFQ-9; AC-FAMFED-9) — ADOPTED

```text
Family structures are NOT trust subjects.
```

Trust subjects remain authority claims and capabilities
(determination §15): TR-LAYER-1's gates evaluate an authority
claim (Layer A) and a capability's use (Layer B) — a family is
neither. Membership is not an input to Layer A or Layer B; family
federation adds no trust input, no trust subject class and no
trust posture. Where family structure crosses authority
boundaries it carries standard provenance under the ADR-0157
carriage model — the six-element chain must be answerable for the
family declaration's authority origin, domain, lineage, evidence,
delegation and integrity context; floor failure is FF-9. Family
structure must not travel as trust verdicts or authority grants
(ADR-0157 §11 MUST-NOT arm unchanged).

## D-10 — Failure Semantics (FFQ-10; AC-FAMFED-10) — ADOPTED

```text
No new failure classes.
```

All family-federation failures classify through FR-CAN-1 — typed,
fail-closed, conditions-not-records (determination §16):

```text
FF-8    Governance Failure — malformed family-federation
        constructs (undeclared cross-level reference;
        family construct used as a federation gate;
        replicated state presented as authoritative;
        family structure injected as a discovery filter
        class). The ADR-0155 §15 Boundary-Constructs
        Clarification extends unchanged: a malformed
        family-federation construct invalidates every
        downstream evaluation that depends upon it, and
        FF-8 takes precedence
FF-3    Authority Failure — family or family-federation
        claims exercising authority never granted
FF-9    Provenance Failure — family-structure carriage
        failing the ADR-0157 floor
FF-10   Trust Failure — any consumption of family
        structure or membership as a trust verdict
```

ADR-0153 ownership precedence remains unchanged: classify at the
earliest applicable layer; the same condition classified exactly
once.

## D-11 — Equivalent Understanding (FFQ-11; AC-FAMFED-11) — ADOPTED

```text
Equivalent Declared Family Structure
+
Equivalent Visibility
+
Equivalent Filters And Expressions
↓
Equivalent Candidate Sets
+
Equivalent Provenance
+
Equivalent Governance Outcomes
+
Equivalent Failure Classification
```

NOT required (determination §17):

```text
Equivalent projection shape
Equivalent replication posture
Equivalent rendering
Equivalent trust outcomes
```

Equivalence binds outcomes, not representations (ADR-0154 §15
pattern).

## D-12 — Family Federation Surface Model (FFQ-12; AC-FAMFED-12) — ADOPTED

```text
ARCHITECTURAL:
  Family Structural Participation — declared family
    structure as governed declared state consumed across
    authority boundaries (D-1 posture)
  Cross-Level Reference Model — the governance-plane
    declared reference classes at federated scope, with
    the permitted/prohibited boundary (D-6)

ADDRESSABILITY-CLASS (consumed, not new):
  Fabric-Scope Designation — ADDR-01 §14, consumed
    unchanged

IMPLEMENTATION-CLASS:
  Flattening
  Replication mechanics
  Caching mechanics
  Mirroring
  Exchange mechanics
  Delegation mechanics
  Staleness policies
```

## D-13 — FFM-08 Disposition Summary (AC-FAMFED-15) — ADOPTED

FFM-08 is dispositioned in full by its components:

```text
Replication            → D-4 (determined)
Local caching          → D-4 (determined)
Delegation             → D-5 (determined)
Mirroring / exchange   → implementation-class under the
                         D-4 constraints
```

```text
FFM-08  FULLY DISCHARGED (determination §11)
```

## D-14 — No Doctrine Reopened (AC-FAMFED-17) — ADOPTED

```text
This ADR reopens nothing (determination §3):

    Identity (ADR-0151)          not reopened
    Addressability (ADR-0152)    not reopened
    Resolution (ADR-0153)        not reopened
    Federation (ADR-0155)        not reopened
    Discovery (ADR-0156)         not reopened
    Trust (ADR-0157)             not reopened
    Family Governance
      (ADR-0158)                 not reopened
    TM-1 / FM-7 / TP-1 / TP-3 /
      FM-5 / FED-1 / FED-2 /
      FED-4 / DIS-5 / RL-3 /
      ADDR-01 Fabric Scope
      Clarification              not reopened

All determinations are layered over ratified doctrine
(ADR-0153 §8 precedent); no source record is amended. No
implementation change, no test change and no doctrine
change accompanied promotion.
```

---

# 8. Consequences

```text
Positive:
  - Registry scope possesses a single, ratified family
    federation doctrine completing the Family Architecture
    corpus: how declared family structures participate in
    federated architectures. Registry Architecture now
    possesses ratified doctrine for Identity, Addressability,
    Resolution, Declaration Admission Governance, Federation,
    Discovery, Trust, Family Governance and Family
    Federation.
  - Commission §11 is answered with a ratified negation:
    family federation establishes no capability and remains
    structural only — no new authority, trust or ownership
    construct was justified or created.
  - All four routed concerns (FFM-06, FFM-07, FFM-08, NEST
    W-2) are DISCHARGED by determination; no routed concern
    remains implicitly unresolved; no further family-scope
    routing remains.
  - The catalogue's FAM-02 inventory question (permitted
    local caching of visibility versus authoritative state)
    is answered: visibility projections and candidate
    knowledge may be held locally under constraints;
    authoritative state may never.
  - Failure semantics remain closed: no new classes, full
    FR-CAN-1 coverage, ownership precedence preserved with
    the boundary-constructs clarification.

Carried:
  - Family federation is structural only: it confers no
    capability and cannot be used as a substitute for any
    evaluative concern (deliberate, per determination §7).
  - Flattening, replication/caching/mirroring/exchange and
    delegation mechanics are implementation-class; any
    richer mechanism adoption is a future authority act.
  - Cross-family delegation does not exist as an
    architectural regime; cross-family governance
    coordination is peer-domain coordination under FED-1.
  - No serialization, envelope or transport selection is
    made here; those remain deferred to the future
    interchange/envelope ADR (per ADR-0157 §19).
  - ADR-MESH-01 (mesh participation) and CRI-LT-1 (empirical
    validation) remain future concerns; CRI-LT-1 unchanged
    and ungated.
```

---

# 9. Risks

```text
R-1  Sub-lattice drift — implementations may re-introduce
     nested authority lattices behind family language.
     Mitigation: D-2's determination plus FM-5, RL-3, FED-1
     and ADDR-01 §14 all independently reject it; FF-8 for
     malformed constructs.
R-2  Replica-as-authority — cached visibility/candidate
     projections presented as authoritative state.
     Mitigation: D-4's may-never list; FF-8 classification;
     read-only consumption; never a substitute for
     consultation.
R-3  Family as trust laundering — family structure consumed
     as a trust signal. Mitigation: D-1's structural-only
     posture, D-9's not-trust-subjects determination and
     FF-10 classification.
R-4  Delegation sprawl — declared cross-family arrangements
     re-emerging as authority delegation. Mitigation: D-5's
     may-never list and the ratified non-existence of
     cross-family delegation as an architectural regime.
R-5  Reference proliferation — richer vocabularies conferring
     de facto authority. Mitigation: D-6's prohibited list;
     ADR-0158 §12 richer-vocabulary rule unchanged.
```

---

# 10. Alternatives Rejected

```text
O-FF-A    Families-As-Federation-Participants — rejected:
          families would participate directly as federation
          parties, contradicting ADR-0155 participation
          (Authority Domains only), ADR-0158 §6 (a family is
          not an authority domain) and §11 (boundary traversal
          confers nothing); prohibited by D-7.
O-FF-B    Authority-Sub-Lattice — rejected: re-introduces the
          nested authority hierarchy contradicted by FED-1,
          ADR-0155 §16, FM-5, RL-3 and ADDR-01 §14; prohibited
          by D-2.
O-FF-C    Architectural Flattening/Replication Layer —
          rejected: contradicts FED-2, DIS-5 and the restated
          CRI-1 position; flattening is not an architectural
          mechanism and authoritative state never replicates
          (D-3, D-4).
O-FF-D    Cross-Family Delegation Regime — rejected: no family
          holds anything to delegate except declared
          structure; ratified as non-existent architecturally
          (D-5).
Membership-as-federation-precondition — rejected by ADR-0158
§17 and D-7: only FED-4 determines federation engagement.
Family-structure-as-trust-subject — rejected by D-9 and the
ADR-0157 trust model.

(Detail: analysis package §§1–9.)
```

---

# 11. Follow-On Considerations

```text
- Future Programme Direction Determination — the NEXT
  AUTHORITY EVENT (determination §23); the Family
  Architecture corpus is COMPLETE (ADR-FAM-01 and
  ADR-FAM-02 COMPLETE); subsequent direction is an
  Authority act.
- ADR-MESH-01 (mesh participation) — remains a future
  concern; consumes the family and peer model for
  participation semantics.
- Future Interchange / Envelope ADR — serialization,
  envelope and transport selection remain deferred
  (per ADR-0157 §19); family-structure carriage
  constraints here bind whatever envelope is later
  adopted.
- CRI-LT-1 — empirical validation remains outstanding
  (no deployment exists); unchanged and not gated.
- Implementation-class mechanics (flattening projections,
  replication/caching mechanics, delegation mechanics,
  staleness policies) — any architectural adoption would
  be a future authority act; nothing here authorises
  implementation.
```

---

# 12. Acceptance Criteria Assessment

All determined SATISFIED by AD-ADR-FAM-02-SUBMISSION-01 §4.

```text
AC-FAMFED-1   Family-federation definition determined ... D-1
AC-FAMFED-2   Sub-lattice model defined ................. D-2
AC-FAMFED-3   Flattening model defined .................. D-3
AC-FAMFED-4   Replication model defined ................. D-4
AC-FAMFED-5   Delegation model defined .................. D-5
AC-FAMFED-6   Cross-level reference model defined ....... D-6
AC-FAMFED-7   Federation-participation model defined .... D-7
AC-FAMFED-8   Visibility/discovery interaction
              defined ................................... D-8
AC-FAMFED-9   Trust/provenance interaction defined ...... D-9
AC-FAMFED-10  Failure semantics defined ................. D-10
AC-FAMFED-11  Equivalent-understanding model defined .... D-11
AC-FAMFED-12  Surface model defined ..................... D-12
AC-FAMFED-13  FFM-06 dispositioned ...................... D-2
AC-FAMFED-14  FFM-07 dispositioned ...................... D-3
AC-FAMFED-15  FFM-08 dispositioned ...................... D-13
AC-FAMFED-16  NEST W-2 dispositioned .................... D-6
AC-FAMFED-17  No doctrine reopened ...................... D-14
```

---

# 13. Governance Independence Note

```text
This ADR is an architectural doctrine record. It adopts no
implementation, selects no serialization, envelope or
transport, and creates no runtime obligation. The
implementation-class concerns enumerated at D-12 remain
implementation concerns; their adoption, construction or
alignment is subject to separate authority acts. Family
federation establishes no capability: every evaluative
concern — authority, trust, resolution, visibility,
discovery, compatibility, conformance — remains exactly
where ratified doctrine left it. No doctrine was reopened;
no source record is amended; no silent migration is
authorised.
```
