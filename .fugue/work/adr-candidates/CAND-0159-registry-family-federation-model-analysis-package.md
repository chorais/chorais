# ANALYSIS PACKAGE — Family Federation Model
## CAND-0159 (Deliverable D-FAMFED-2)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption — Wave 3
**ADR:** ADR-FAM-02 — Family Federation Model
**Artefact:** CAND-0159-registry-family-federation-model-analysis-package.md
**Commission Deliverable:** D-FAMFED-2 (`adr-fam-02-analysis.md`) per ADR-FAM-02-COMMISSION-01 §8
**Status:** SUBMITTED — ANALYSIS, RECOMMENDATION VOICE
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:** consumes CAND-0159 discovery package (D-FAMFED-1;
evidence matrix K-1..K-30, U-1..U-10, A-1..A-3) plus the same
doctrine base. Recommends; adopts nothing.

**Binding constraints (commission §10):** no redefinition of
Identity, Addressability, Resolution, Federation, Discovery, Trust
or Family Governance; no implementation; no new authority ownership.

---

# 1. Federation Analysis (FFQ-1, FFQ-7, FFQ-8, FFQ-9; U-1, U-8, U-9)

## Family Federation Definition (FFQ-1; AC-FAMFED-1)

The corpus fixes what federation IS: interaction between independent
authority domains across an authority boundary, tested per
interaction by FED-4 (K-3, K-7). ADR-0158 fixed what a family IS: a
declared governance grouping holding declared structure and nothing
else (K-14). The commission §11 principle asks whether family
federation establishes any capability or remains structural only.

**Recommended determination:** family federation is NOT a federation
regime. It is the declared governance structure's participation in
already-ratified federation — as governed declared state consumed
under existing doctrine:

```text
Family Federation

=

The Consumption Of Declared Family
Structure As Governed Declared State
In Interactions That Federate
```

Family federation never transfers authority, ownership or trust
(ADR-0155 §6 triad unchanged at family scope — K-5). Families are
not federation participants; authority domains are (K-7). The FED-4
test applies unchanged; a family boundary gates nothing (K-16).

**Recommended capability answer (commission §11):** family
federation ESTABLISHES NO CAPABILITY. It remains STRUCTURAL ONLY —
the consistent extension of the Membership Independence
Clarification (K-15). Family structure may be consumed by existing
evaluative concerns (visibility policy, discovery, trust evaluation
as declared-state input, addressability context); it grants,
gates and widens nothing. No authority, trust or ownership
conclusion is justified by the corpus; commission §11's explicit
justification requirement is therefore met by NOT creating any.

**What family federation is NOT:**

```text
Not a federation regime
Not a federation mechanism
Not a federation participant class
Not a topology
Not an authority, trust or ownership source
Not a substitute for FED-4
```

## Federation Participation (FFQ-7; AC-FAMFED-7)

Options:

```text
O-PART-A  families participate directly as federation
          parties — RECOMMENDED AGAINST: contradicts K-7
          (participants are Authority Domains), K-14 (a
          family is not an authority domain), and would
          make family boundary traversal federation-
          relevant against K-16
O-PART-B  only member domains participate; family
          structure crosses boundaries as declared state
          consumed by participants — RECOMMENDED:
          consistent with K-7, K-16, K-20; family
          structure is consumed like any governed
          declared state (K-29 admission pipeline where
          declarations enter the exercise estate)
O-PART-C  membership is a federation precondition —
          RECOMMENDED AGAINST: contradicts K-20
          (authorities may federate without membership;
          members may refuse)
```

Membership's only interaction with federation participation:
declared membership MAY be declared state that participants' local
policy consumes; it is never input to FED-4 and never substitutes
for it (K-20).

## Visibility And Discovery (FFQ-8; AC-FAMFED-8)

Family structure, membership and boundaries participate in
visibility/discovery exactly as ADR-0156 and ADR-0158 already
determine:

```text
- family structure is declared state subject to
  per-relationship visibility policy (K-10): what is
  declared visible may include membership and declared
  family structure; declared family structure may vary by
  relationship on the declaration plane; evaluation
  remains requester-relative
- discoverable ⊆ visible ∩ operation scope — unchanged;
  family structure cannot make hidden state discoverable
- family structure is NOT a discovery filter class — the
  two canonical filters (governance, collection) stand
  unchanged (K-11); family membership may be an input
  those filters consume where declared policy says so,
  never a third filter class
- no family discovery surface class exists — surfaces are
  Local/Distributed/Federated execution scopes (K-11
  context); family structure never forms a fourth
- the family boundary adds no visibility or discovery
  semantics (K-16: crossing changes nothing)
```

## Trust And Provenance (FFQ-9; AC-FAMFED-9)

**Recommended determination: family structures CANNOT be trust
subjects.** TR-LAYER-1's gates evaluate an authority claim (Layer
A) and a capability's use (Layer B) — a family is neither an
authority nor a capability (K-14; family holds structure, owns
nothing). Trust subjects remain authority claims and capabilities.
Membership is not an input to Layer A or Layer B (K-19); family
federation adds no trust input, no trust subject class and no
trust posture.

Provenance: where declared family structure crosses an authority
boundary (as consumed declared state), it carries provenance under
the ADR-0157 carriage floor (K-12) like any declaration — the
six-element chain must be answerable for the family declaration's
authority origin (the steward Domain's TM-1 O-1/O-3 grant,
K-18/K-24), domain, lineage, evidence, delegation (O-2) and
integrity context. Floor failure = FF-9. Family structure never
travels as trust verdicts or authority grants (K-12 MUST NOT arm).

---

# 2. Sub-Lattice Analysis (FFQ-2; FFM-06; U-2; AC-FAMFED-2)

Options:

```text
O-SL-A  family = authority sub-lattice (nested authority
        hierarchy) — RECOMMENDED AGAINST: contradicts FED-1
        (federation unit = authority domain, K-1),
        ADR-0155 §16 (Multi-Authority Peer sole topology,
        K-8), FM-5 (nothing above a taxonomy Family, K-25),
        and re-introduces the grouping-layer analogue RL-3
        rejected at record plane (K-23); would also
        conflict with ADDR-01 §14 (authority does not
        derive from lattice membership, K-22)
O-SL-B  family = pure governance overlay; the only adopted
        sub-lattice model is ADDR-01's fabric-scope
        designation, consumed unchanged — RECOMMENDED
O-SL-C  no sub-lattice concept at family scope; route
        FFM-06 elsewhere — RECOMMENDED AGAINST:
        commission §7 requires determination or further
        routing, and nothing remains to route — the
        concern is fully consumable
```

**Recommended determination (O-SL-B):** a family forms NEITHER a
lattice NOR a sub-lattice in the authority sense. The estate's only
adopted sub-lattice model is addressability-scope fabric
designation (K-22), which FAM-02 consumes unchanged: family
addresses MAY participate in locator construction as locator
context/scope/operational boundary, never as authority. Family
structure is a declared governance overlay over the peer topology;
membership changes nothing about member peerage (K-17 Peers-With
unchanged by membership). Topology presents but does not invent
authority (NEST C-2, K-27). FFM-06 is DISCHARGED by determination.

---

# 3. Flattening Analysis (FFQ-3; FFM-07; U-3; AC-FAMFED-3)

The catalogue frames flattening as superseded in principle by
FED-2/DIS-5 (state does not propagate; authoritative state remains
local — K-2, K-4, K-28). The commission asks when, if ever,
flattening may occur, and what is preserved/lost.

**Recommended determination:** flattening is NOT an architectural
mechanism. No flattening layer exists in the architecture. What a
consumer receives is determined entirely by ratified planes:

```text
declared visibility (K-10)
  → governance filter → collection filter
  → discovery execution → candidate set (K-11)
  → consultation returns authoritative declared
    state (K-4)
```

"Flattened views," where an implementation offers them, are
RENDERING-CLASS projections of federated visibility and candidate
knowledge — implementation-class (consistent with ADR-0155 §17:
runtime/storage/network/execution layout never architectural).

```text
PRESERVED (architecturally):  equivalence obligations —
  equivalent visible state + equivalent filters
  → equivalent candidate sets, provenance and failure
  outcomes (CON-2 at discovery scope, K-11 context);
  provenance preserved and extended, never replaced
LOST (and irrelevant):  topology shape of the projection —
  nothing architectural depends on projection shape;
  identical enumeration/encoding/syntax NOT required
  (ADR-0154 §15 ordering-clarification pattern)
```

No layer at which flattening is "allowed" is adopted, because no
flattening mechanism exists to allow. FFM-07 is DISCHARGED by
determination.

---

# 4. Replication Analysis (FFQ-4; FFM-08 part; U-4; AC-FAMFED-4)

Options:

```text
O-REP-A  replication of authoritative declared state —
         RECOMMENDED AGAINST: contradicts FED-2 (state
         does not propagate, K-2), DIS-5 (authoritative
         state remains authoritative at source, K-4),
         ADR-0155 §9 restated CRI-1
O-REP-B  replication of visibility and candidate knowledge
         only, as implementation-class local caching
         subject to architectural constraints — RECOMMENDED
O-REP-C  no local holding of anything — RECOMMENDED
         AGAINST: exceeds the doctrine (ADR-0156 already
         produces candidate sets; K-11), and the catalogue
         explicitly tasks this ADR with deciding "permitted
         local caching of visibility versus authoritative
         state" (K-28)
```

**Recommended determination (O-REP-B):**

```text
MAY BE HELD LOCALLY (never authoritative):
  visibility projections and candidate knowledge —
  discovery products (candidate sets with governed
  provenance) under ADR-0156

MAY NEVER REPLICATE / MAY NEVER BE PRESENTED AS:
  authoritative declared state (FED-2, DIS-5)
  trust verdicts or acceptance decisions (ADR-0157
    §11 MUST-NOT arm, K-12)
  authority grants

REPLICATION ≠ FEDERATION:
  replicas and caches are not federation merely by
  existing (K-6); they participate in federation only
  when an interaction crosses an authority boundary

FAMILY STRUCTURE:
  family declared structure is declared state of the
  governing domain; it may be exchanged as governed
  declared state on consultation and held in
  visibility/candidate projections subject to the same
  constraints — never copied as authoritative state

CONSTRAINTS on local holding:
  provenance preserved and extended, never replaced
    (K-11 context)
  consumed read-only; never a substitute for
    consultation
  staleness = evaluation-time condition classified
    through existing classes (no new class)
```

---

# 5. Delegation Analysis (FFQ-5; FFM-08 part; U-5; AC-FAMFED-5)

Options:

```text
O-DEL-A  family-scoped authority delegation (stewards
         delegate authority over member estates) —
         RECOMMENDED AGAINST: ADR-0158 §14 Steward
         Clarification and §15 (membership cannot modify
         authority/trust/resolution/visibility; K-18,
         K-19); TM-1 O-1 authority is singular per
         concern (K-24)
O-DEL-B  governance-role delegation within a family's
         declared governance rules; the only authority
         delegation remains TM-1 O-2 delegated definition
         authority, granted by a Domain and held locally —
         RECOMMENDED
O-DEL-C  cross-family authority delegation regime —
         RECOMMENDED AGAINST: no family holds anything to
         delegate except declared structure (K-14); any
         declared cross-family arrangement is peer-domain
         governance coordination, not authority
         delegation; FED-4/FED-1 unchanged
```

**Recommended determination (O-DEL-B):**

```text
MAY BE DELEGATED:
  governance acts within a family's declared governance
  rules — membership administration, lifecycle
  transitions, structure maintenance — by governed
  declaration, per the family's declared rules
  (mechanics implementation-class per ADR-0158 §20, K-21)

MAY NEVER BE DELEGATED:
  authority over any Domain's estate (TM-1 O-1 singular;
  scope non-widening)
  authority evaluation (Layer A) or use evaluation
    (Layer B) — trust remains local, sovereign
    (K-18; TR-LAYER-1)
  resolution (RG-1..RG-5 complete; RG-6 rejected)
  meaning-authority away from its granting Domain
    (TM-1 O-2 is delegated definition-authority HELD
    LOCALLY — it never transfers meaning-authority away
    from the granting domain)
  ownership (families own nothing; K-14)
```

Cross-family delegation: a family cannot delegate to another
family — a family holds only declared structure. Where domains
across two families coordinate governance, that is peer-domain
governance coordination between authority domains (FED-1 unchanged),
declared and governed as such — not family delegation. FFM-08's
delegation component is DISCHARGED: the architectural principle was
already restated by ADR-0158 (K-21); FAM-02 confirms no additional
architectural delegation regime and bounds it.

---

# 6. Reference Analysis (FFQ-6; NEST W-2; U-6, U-7; AC-FAMFED-6)

PRR-01 §5 A-3: NEST conditions C-1/C-2/C-3 EXPLAINED by FED-4/DIS-5
(one owning registry per entry; topology presents but does not
invent authority — K-27). The OPEN residue is W-2 cross-level
references. U-6: the "per-relationship nesting reading" residue
appears consumed by ADR-0156 §19 per-relationship visibility
(declaration plane owns relationship variation) — recommended:
record as consumed; W-2 is the remaining NEST item and is
determined here.

**Recommended cross-level reference model (governance plane):**

```text
PERMITTED (declared, governed, existing classes only):
  Domain → Family         Governs (steward; TM-1)
  Family → declared
    governance structure  Holds (TP-1 discipline at
                          governance scope)
  member Domain → Family  Participates (declared
                          membership)
  member Domain ↔ member  Peers-With (FED-1; unchanged
    Domain                by membership)
  Family structure →
    member declared state consumed read-only as declared
    governance structure (never as authority to evaluate
    or modify)

PROHIBITED:
  family-as-author of member evaluation
  family-as-owner of anything
  Family → Family record-plane edges (RL-3 unchanged;
    K-23)
  any cross-level reference conferring authority, trust,
    visibility or resolution posture (K-17: richer
    vocabularies confer nothing)
  family reference as authority-boundary substitute
    (K-16)
```

Record plane vs governance plane: RL-3's rejection of Family→Family
edges stands unchanged; the governance-plane declared references
above are declared governance structure, not record-class edges —
the layered distinction ADR-0158 §7 already established. W-2 is
DISCHARGED by determination.

---

# 7. Failure Analysis (FFQ-10; U-10; AC-FAMFED-10)

**Recommended determination: no new failure classes.** All
family-federation failures classify through FR-CAN-1 — typed,
fail-closed, conditions-not-records:

```text
FF-8    Governance Failure — malformed family-federation
        constructs: undeclared cross-level reference,
        family construct used as a federation gate,
        replicated state presented as authoritative,
        family structure injected as a discovery filter
        class. ADR-0155 §15 Boundary-Constructs
        Clarification extends unchanged (K-9): a malformed
        family-federation construct invalidates every
        downstream evaluation that depends upon it, and
        FF-8 takes precedence
FF-3    Authority Failure — family or family-federation
        claims exercising authority never granted
FF-9    Provenance Failure — family-structure carriage
        failing the ADR-0157 floor where declared family
        structure crosses authority boundaries (K-12)
FF-10   Trust Failure — any consumption of family
        structure or membership as a trust verdict
```

ADR-0153 ownership precedence unchanged: classify at the earliest
applicable layer; the same condition classified exactly once.
Staleness of locally held visibility/candidate projections is an
evaluation-time condition classified through existing classes at
the layer that consumes it — not a new class.

---

# 8. Equivalent Understanding (FFQ-11; AC-FAMFED-11)

**Recommended CON-2 expression at family-federation scope:**

```text
Equivalent Declared Family Structure
+
Equivalent Visibility Of That Structure
+
Equivalent Filters And Expressions
↓
Equivalent Candidate Sets
Equivalent Provenance
Equivalent Family Governance Outcomes
Equivalent Failure Classification
```

NOT required:

```text
Identical topology projection (flattening shape)
Identical replication/caching posture
Identical rendering or encoding
Equivalent trust outcomes or use decisions
```

The projection-shape independence mirrors ADR-0154 §15 (ordering
semantics > representational ordering): equivalence binds outcomes,
not representations.

---

# 9. Surface Model (FFQ-12; AC-FAMFED-12)

```text
ARCHITECTURAL:
  Family Structural Participation — declared family
    structure as governed declared state consumed across
    authority boundaries (D-1 posture)
  Cross-Level Reference Model — the governance-plane
    declared reference classes (Governs/Holds/
    Participates/Peers-With) at federated scope, with the
    permitted/prohibited boundary (FFQ-6 determination)

ADDRESABILITY-CLASS (consumed, not new):
  Sub-Lattice — ADDR-01 §14 fabric-scope designation,
    consumed unchanged (no redefinition; commission §10)

IMPLEMENTATION-CLASS:
  Flattening — rendering projections of federated
    visibility and candidate knowledge
  Replication/Caching — local-holding mechanics within
    the architectural constraints (what may never
    replicate is the architectural part; how holding is
    done is implementation)
  Mirroring/Exchange — mechanics within the same
    constraints
  Delegation Mechanics — election, quorum, steward
    appointment mechanics (ADR-0158 §20 unchanged)
  Staleness policies
```

---

# 10. Risks

```text
R-1  Sub-lattice drift — implementations may re-introduce
     nested authority lattices behind family language.
     Mitigation: the D-2 determination + FM-5, RL-3, FED-1
     all independently reject it; FF-8 for malformed
     constructs.
R-2  Replica-as-authority — cached visibility/candidate
     projections presented as authoritative state.
     Mitigation: D-4 MUST-NEVER list; FF-8 classification;
     read-only consumption.
R-3  Family as trust laundering — family structure consumed
     as a trust signal. Mitigation: D-1 structural-only
     posture; FF-10; ADR-0158 §16 unchanged.
R-4  Cross-family delegation sprawl — declared cross-family
     arrangements re-emerging as authority delegation.
     Mitigation: D-5 may-never list; peer-domain
     coordination framing under FED-1.
R-5  Reference proliferation — richer vocabularies
     conferring de facto authority. Mitigation: D-6
     prohibited list; ADR-0158 §12 richer-vocabulary rule
     unchanged.
```

---

# 11. Recommendation Summary

```text
D-1   Family federation = consumption of declared family
      structure as governed declared state in federated
      interactions; establishes NO capability; structural
      only (FFQ-1; AC-FAMFED-1; commission §11)
D-2   Sub-lattice: family forms neither lattice nor
      sub-lattice in the authority sense; ADDR-01
      fabric-scope model consumed unchanged; FFM-06
      DETERMINED/DISCHARGED (FFQ-2; AC-FAMFED-2, 13)
D-3   Flattening: no architectural mechanism; rendering-
      class projections only; equivalence binds outcomes;
      FFM-07 DETERMINED/DISCHARGED (FFQ-3; AC-FAMFED-3, 14)
D-4   Replication: visibility/candidate knowledge may be
      held locally under constraints; authoritative state,
      verdicts, grants NEVER; replication ≠ federation;
      (FFQ-4; AC-FAMFED-4)
D-5   Delegation: governance-role delegation within declared
      rules only; TM-1 O-2 remains the sole authority
      delegation, held locally; may-never list fixed;
      FFM-08 delegation component DETERMINED (FFQ-5;
      AC-FAMFED-5)
D-6   Cross-level references: permitted/prohibited model;
      RL-3 unchanged at record plane; NEST W-2 DETERMINED/
      DISCHARGED; per-relationship residue consumed by
      ADR-0156 §19 (FFQ-6; AC-FAMFED-6, 16)
D-7   Participation: authority domains only; family
      structure crosses as declared state; FED-4 unchanged
      (FFQ-7; AC-FAMFED-7)
D-8   Visibility/discovery: declared state under
      per-relationship policy; no new filter or surface
      class (FFQ-8; AC-FAMFED-8)
D-9   Trust/provenance: family structures are NOT trust
      subjects; carriage floor applies where structure
      crosses boundaries (FFQ-9; AC-FAMFED-9)
D-10  Failures: FF-8/FF-3/FF-9/FF-10; no new classes;
      boundary-constructs precedence extends unchanged
      (FFQ-10; AC-FAMFED-10)
D-11  CON-2 expression at family-federation scope; outcome
      equivalence, not representation equivalence (FFQ-11;
      AC-FAMFED-11)
D-12  Surface model: Family Structural Participation and
      Cross-Level Reference Model architectural; sub-lattice
      addressability-class consumed; flattening/replication/
      delegation mechanics implementation-class (FFQ-12;
      AC-FAMFED-12)
D-13  FFM-08 disposition summary: replication (D-4), caching
      (D-4), delegation (D-5), mirroring/exchange
      (implementation-class under D-4 constraints) —
      FFM-08 DETERMINED/DISCHARGED (AC-FAMFED-15)
D-14  No doctrine reopened — layered; no source record
      amended (AC-FAMFED-17)
```

AC-FAMFED-1..17 coverage: complete. No concern remains implicitly
unresolved (commission §7): FFM-06/07/08 and NEST W-2 are each
DETERMINED (not further routed); CRI-LT-1 remains unchanged and
ungated.

---

```text
END OF ANALYSIS PACKAGE CAND-0159 (D-FAMFED-2)
```
