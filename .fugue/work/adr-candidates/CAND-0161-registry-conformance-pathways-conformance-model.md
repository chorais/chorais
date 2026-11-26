# Registry Conformance Model — Registry Conformance Pathways
## CAND-0161 Conformance Model (Deliverable D-CON-1)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Realisation
**Assessment:** CON-01 — Registry Conformance Pathways
**Artefact:** CAND-0161-registry-conformance-pathways-conformance-model.md
**Commission Deliverable:** D-CON-1 (Registry Conformance Model — shared document) per AUTHORITY-CONFORMANCE-01-COMMISSION-01 §4
**Status:** SUBMITTED
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Realisation / AUTHORITY-CONFORMANCE-01-COMMISSION-01, issued under AD-IMP-01-SUBMISSION-01 (Conformance Pathways established as a distinct programme concern; Lattice = Additive Realisation, Chorais = Corrective Realisation)
- Consumes: AUTHORITY-PROGRAMME-DIRECTION-01 (corpus FROZEN); REGISTRY-ARCHITECTURE-CORPUS-SUMMARY; ADR-0151..0159 (docs/adr/); CAND-0160 IMP-01 deliverables D-IMP-1/D-IMP-2/D-IMP-3 (evidence matrix L-1..L-30 / C-1..C-27, divergence register LD/CD/XD, migration scope M-L1..M-L7 / M-C0..M-C7, risk register R-1..R-7, grades and postures); effectual estate doctrine consumed per commission §2 (§2 below)
- Disposition Authority: external

**Voice note.** This document is a PLANNING ARTEFACT per commission
§5. It plans, orders and validates. It does not create doctrine,
amend doctrine or override doctrine. The corpus ADR-0151..0159 is
FROZEN per AUTHORITY-PROGRAMME-DIRECTION-01 and is consumed as the
fixed conformance baseline; the estate doctrines consumed per
commission §2 are consumed as effectual inputs, never as amendment
targets. Nothing herein authorises implementation; every sequence
herein is a recommendation for Authority disposition (AC-CON-7).

**Companion deliverables:**

```text
D-CON-2  CAND-0161-...-lattice-pathway.md   (Lattice-specific)
D-CON-3  CAND-0161-...-chorais-pathway.md   (Chorais-specific)
```

---

# 1. Purpose

This model fulfils the shared foundation of the commissioned
sequence:

```text
Discover   →  doctrine + evidence consumption (§2)
Plan       →  dependency graph + conformance rules (§3, §5)
Sequence   →  per-estate pathways (D-CON-2, D-CON-3)
Validate   →  validation strategy (§7)
```

It answers CPQ-1 (dependency graph), CPQ-4 (shared dependency
semantics), CPQ-5 (traceability) and CPQ-8 (validation strategy)
at corpus scope; CPQ-2/CPQ-3 (per-estate sequences), CPQ-6
(stable points) and the estate halves of CPQ-4/CPQ-7 are answered
in the companion pathways.

---

# 2. Doctrine Consumption (Discover stage)

## 2.1 Primary baseline — frozen Registry Architecture corpus

Consumed unchanged from the corpus summary (D-IMP-1 §2 restates the
per-ADR baselines; principles P-1..P-10 are cross-cutting conformance
criteria). The corpus is FROZEN; it is a grading and ordering
baseline only.

## 2.2 Additional estate doctrine (commission §2)

The commission names six doctrine areas. These map to effectual
ratified records in `docs/adr/` (ECOS-F corpus, ADR-0115..0144):

```text
Registry Object Doctrine ...... ADR-0116 Knowledge Assertion Model
                                (canonical knowledge objects: identity,
                                lifecycle, authority, immutability);
                                object-model records ADR-0121/0122/0123
                                (perspective/lens, engram, understanding)
Registry Lifecycle Doctrine ... ADR-0136 Knowledge Lifecycle And
                                Storage Tiering (six-state lifecycle)
Registry Contract Doctrine .... ADR-0140 Canonical Lattice Object
                                Schema (contract authority; derivation
                                rule; contract conformance ≠ authorised)
Registry Behaviour Doctrine ... ADR-0117 Fact Status And Behaviour
                                Profiles (fact status, behaviour profiles)
Registry Collection Doctrine .. ADR-0125 Collection Model
                                (collections, membership semantics)
Registry Record Doctrine ...... ADR-0140 + ADR-0116 (record classes,
                                identity/state on every record; derived
                                Canonical Contract Register)
```

Where each influences implementation structure:

```text
LATTICE  — all six areas are the implementation's own governing
         corpus: record identity and immutability (object/record)
         shape every migration that touches records; the six-state
         lifecycle bounds when records may change (supersede-not-
         update); contract doctrine (ADR-0140) means identity/
         addressability/provenance schema changes must land as
         contract changes through the derivation rule and register
         revision, not as ad-hoc model edits; behaviour doctrine
         bounds behaviour-handler changes (M-L4 gate naming);
         collection doctrine bounds any membership-adjacent work
         (M-L7 family constructs must not conflate collection
         membership with family membership).
CHORAIS  — these areas currently have NO implementation carrier;
         they are consumed as the semantic target for the new
         constructs the pathway introduces (visibility consumption
         in discovery, record identity discipline, collection/
         family separation). They constrain WHAT the corrective
         path builds toward, not what it removes.
```

## 2.3 Chorais own-corpus doctrine (implementation-influencing)

Chorais's registry-series corpus (ADR-0001..0089) and engine corpus
remain effectual in the estate and actively drive the divergent
behaviour IMP-01 identified. The pathway consumes them as the
doctrine-of-record for the behaviour being reconciled:

```text
ADR-0002  canonical registry contract (register semantics)
ADR-0018  loader discovery security gate (the local trust
          evaluation that today emits portable verdicts)
ADR-0019  registry trust model (source of the trust-vocabulary
          divergence)
ADR-0047/0048  federation metadata / federation trust models
          (source of the partition trust_rank + average-consensus
          semantics)
ADR-0104  resolution selection admission candidate sets (owner of
          the CandidateSet machinery — must not be silently
          repurposed by discovery re-semantics)
ADR-0105  provenance trust integrity (source of trust-inside-
          provenance)
```

Reconciliation items in D-CON-3 therefore carry a dual citation:
the frozen corpus doctrine they build toward, and the estate corpus
doctrine they supersede-in-behaviour (behaviour supersession is an
implementation change, never a doctrine amendment — the estate
records themselves are not amended by these planning artefacts;
their conformance re-alignment is an Authority matter flagged in
D-CON-3 §8).

## 2.4 Architecture intent, not merely outcome (commission §2)

Each corpus doctrine's INTENT — the property the pathway must
preserve while realising it:

```text
DC-1 Identity       intent: identity independent of location,
                    address, authority, topology (P-8/P-9)
DC-2 Addressability intent: layered designation that grants
                    nothing (designation ≠ authority grant)
DC-3 Resolution     intent: authority consultation, never copy;
                    scope never widens
DC-4 Admission      intent: governance first, fail closed,
                    distinct from all evaluative concerns
DC-5 Federation     intent: interaction across a boundary under
                    FED-4; nothing transfers but governed declared
                    state and provenance
DC-6 Discovery      intent: governed narrowing of visible declared
                    state into references (candidate knowledge);
                    visibility precedes discoverability
DC-7 Trust          intent: local evaluation posture; provenance
                    federates, trust never does
DC-8 Family Gov     intent: declared structure only; membership
                    establishes nothing evaluative
DC-9 Family Fed     intent: structural participation; establishes
                    no capability
```

---

# 3. Corpus Dependency Graph (CPQ-1)

Doctrine concerns and their ordering constraints. These are
ARCHITECTURAL constraints derived from the frozen corpus chain —
they hold for any realisation, in either estate.

## 3.1 Concern graph

```text
DC-1 Identity
  │  (references and locators designate identities; provenance
  │   names authority origins as identities)
  ├──► DC-2 Addressability
  │      │  (consultation resolves designations; discovery
  │      │  expressions are the discovery-layer addressability
  │      │  form; family structure is addressable declared state)
  │      ├──► DC-3 Resolution
  │      │      │  (federated consultation crosses boundaries;
  │      │      │   RG-5 defines boundary-crossing consultation)
  │      │      └──► DC-5 Federation
  │      ├──► DC-6 Discovery
  │      └──► DC-8 Family Governance (reference machinery for
  │             │   membership/boundary declarations)
  │             └──► DC-9 Family Federation (structural
  │                    participation consumes federation concepts)
  ├──► DC-7 Trust And Provenance (provenance names authority
  │      │   origins; Layer A gates authority acceptance before
  │      │   any use)
  │      ├──► DC-3 (use-side evaluation consumes trust posture)
  │      └──► DC-5 (exchange carries governed provenance; trust
  │              remains local — ADR-0157 §11/§14)
  └──► DC-8 (members are authority domains — identity-bearing)

DC-4 Admission Governance
  │  (declarations admitted before resolvable or discoverable;
  │   governance filter is FIRST in the discovery pipeline)
  ├──► DC-3 (admitted declarations are the consultation substrate)
  └──► DC-6 (governance filter precedes discovery execution)

DC-6 Discovery
  └──► (consumes DC-2 expressions, DC-4 filters, and the
        visibility model — ADR-0133 remains effectual as the
        visibility substrate; ADR-0129/0130 remain effectual for
        distributed/federated surfaces when realised)
```

## 3.2 Ordering constraints (the binding rules)

```text
OC-1  Identity precedes Addressability. No locator, designation
      or discovery expression may be defined against an identity
      that does not exist as the canonical triple.
OC-2  Addressability precedes Resolution-realisation. A
      consultation layer resolves designations; realising
      resolution without the designation layer recreates
      resolution-by-name.
OC-3  Addressability precedes Discovery-realisation. Discovery
      expressions are an addressability-layer construct
      (ADR-0152); discovery cannot precede its expression form.
OC-4  Admission Governance precedes Discovery and constrains
      Resolution. The governance filter is first and fail-closed
      (ADR-0156 §10); nothing unadmitted may become a candidate
      or a resolution outcome.
OC-5  Trust-carriage semantics precede Federation-realisation.
      Exchange carries governed provenance (ADR-0157 §11); a
      boundary-crossing realisation before the carriage floor is
      established risks re-introducing trust propagation.
OC-6  Family Governance precedes Family Federation. Nothing
      structural can participate before it is declared (ADR-0158
      membership; ADR-0159 participation-as-declared-state).
OC-7  Replication semantics precede Trust-carriage finalisation
      where both touch the same distributed substrate (the
      D-IMP-2 entanglement note): what crosses boundaries
      (M-C6 posture) determines what provenance must answer for
      (M-C4 carriage floor).
OC-8  Structural reconciliation precedes all corrective work on
      shared substrates (two registry generations and two
      boundary-adapter copies cannot receive divergent semantics
      twice).
OC-9  Visibility substrate precedes Discovery-realisation.
      Discoverable ⊆ visible requires a visibility determination
      to consume (ADR-0156 §9); a discovery layer built before
      the visibility substrate exists would fabricate one.
```

## 3.3 Constraint application per estate

```text
LATTICE  — OC-1..OC-4, OC-6, OC-9 bind (additive order);
         OC-5/OC-7 bind only when federation realisation is
         commissioned; OC-8 not applicable (single generation,
         single adapter).
CHORAIS  — OC-1..OC-9 all bind; OC-7 and OC-8 are the two
         heaviest constraints and drive the sequence shape.
```

---

# 4. Implementation Mapping

Doctrine concern → estate constructs → migration items (carried
from D-IMP-2 §4.2; full evidence in D-IMP-1 §5):

```text
DOCTRINE   LATTICE CONSTRUCTS            CHORAIS CONSTRUCTS
DC-1       contract class + ULID;        identity contracts; silent
           register revision             version default; aliasing
           → M-L1                        → M-C1
DC-2       RecordReference (reference    no layer; allowlist
           layer)                        analogue
           → M-L2                        → M-C2
DC-3       per-execution revalidated     dict lookup; KeyError;
           local consultation;           content-equality
           fail-closed seam stub         distributed
           → M-L3                        → M-C3
DC-4       five ordered fail-closed      security + admission
           gates (unnamed)               gates; conditional
           → M-L4                        fail-closed
                                         (relabel under M-C5;
                                          caveats under M-C0-era
                                          hardening — see D-CON-3)
DC-5       inert aligned schemas;        partition trust_rank;
           single local domain           average consensus;
           (no migration item until      replication-first
           commissioned)                 substrate
           → deferred (asset)            → M-C6
DC-6       full governed local           discovery-as-ingestion;
           pipeline                      no visibility/candidates
           → none (retained as           → M-C5 (phases 1+2)
           template)
DC-7       local use-posture trust;      portable verdicts in four
           lineage availability          carriers; trust in
           → M-L5 (+M-L6 observation)    provenance
                                         → M-C4 (TC-1..TC-5)
DC-8       register families             naming divergences only
           (taxonomy only)               → M-C7 (additive)
           → M-L7 (additive)
DC-9       conformant by absence         family absent;
           (SupportsReplication:false)   replication-first
           → none                        substrate
                                         → M-C6 (shared with DC-5)
```

---

# 5. Conformance Rules

Rules every pathway stage must satisfy (validated at each stage
gate; violations block progression):

```text
CR-1  STABLE-STATE COMPLETION — every stage terminates in a
      complete semantic state for the concerns it touches (no
      half-migrated semantics, e.g. no intermediate with two
      coexisting identity contracts in active use).

CR-2  FAIL-CLOSED PRESERVATION — no stage may open a fail-open
      window; conditional fail-closed surfaces (Chorais
      ungoverned-context allowed=True) may not be introduced
      anywhere new, and their removal is scored as conformance
      progress.

CR-3  NO-DOCTRINE-CREATION — no stage defines, amends or
      overrides doctrine (AC-CON-7); where a stage's work would
      require a doctrinal determination, the stage routes the
      determination to the Authority and pauses (PL-0/PC-0
      pattern).

CR-4  FULL TRACEABILITY — every migration item cites ≥1 doctrine
      concern, ≥1 corpus principle, and its IMP-01 divergence and
      evidence keys (§6 matrix).

CR-5  PROVENANCE MONOTONICITY — provenance chains only extend,
      never replace (CON-2 at trust scope, ADR-0157 §15); no
      migration may destroy historical provenance records.

CR-6  NO NEW FAILURE CLASSES — all failures classify through
      FR-CAN-1 with the established FF classes; typed fail-closed
      failure surfaces are introduced where absent (resolution
      layer), never bypassed.

CR-7  EQUIVALENT UNDERSTANDING AT STAGE BOUNDARIES — each stage
      boundary must preserve CON-2: equivalent declared state +
      equivalent filters/expressions must still produce equivalent
      outcomes and failure classifications across the change.

CR-8  VERSIONED CONTRACT CHANGES — every contract-affecting
      migration lands as a versioned, gated contract change
      (Lattice: register revision + regeneration gate; Chorais:
      explicit contract-change act with test-contract rewrite),
      never as an in-place semantic swap.

CR-9  CONFORMANCE ≠ TOTAL REALISATION — a concern graded NOT
      IMPLEMENTED may remain so at completion where its absence is
      conformant (single-domain estate, no families declared,
      replication refused); conformance means no NON-CONFORMANT
      grade remains and every NOT IMPLEMENTED grade carries a
      recorded conformant-by-absence rationale.
```

---

# 6. Traceability Matrix (CPQ-5)

Doctrine → intent → principles → migration items → divergences →
evidence → validation owner. (Validation owner keys: L-Vx = D-CON-2
stage; C-Vx = D-CON-3 stage.)

```text
MIGRATION  DOCTRINE      INTENT           PRINCIPLES   DIVERGENCE  EVIDENCE      VALIDATION
M-L1       DC-1 0151   identity local/  P-8 P-9      LD-1        L-3..L-6      L-V1
           +0140 contract doctrine
M-L2       DC-2 0152   designation      P-3 P-8 P-9  LD-2        L-7..L-9      L-V2
           grants nothing
M-L3       DC-3 0153   consultation     P-1 P-9      LD-3*       L-11 L-12     L-V4
           never copy (*seam
           activation; separate
           commission)
M-L4       DC-4 0154   governance first P-9 P-10     LD-3        L-17          L-V3
M-L5       DC-7 0157   trust local,     P-2 P-5 P-9  LD-5        L-21 L-22     L-V5
           provenance federates
M-L6       DC-7 0157   P-5 precision    P-5          LD-6        L-23          L-V0 (Authority
                                                                             determination)
M-L7       DC-8/9      structure only   P-6 P-7      LD-7        L-25 L-26     L-V6
           0158/0159   establishes nothing
M-C0       (estate     single substrate —            CD-carrier  C-24 C-16     C-V1
           hygiene)    precondition for all
M-C1       DC-1 0151   identity fail-   P-8 P-9 P-10 CD-1        C-2 C-3 C-5   C-V2
           closed, pure triple
M-C2       DC-2 0152   designation      P-3 P-8      CD-2        C-6 C-20      C-V4
           grants nothing
M-C3       DC-3 0153   consultation     P-1 P-9      CD-3        C-5 C-11 C-21 C-V5
           never copy
M-C4       DC-7 0157   trust local,     P-1 P-2 P-4  CD-7 CD-9   C-6 C-10..C-15 C-V7
           provenance not trust         P-5 P-9
M-C5       DC-6 0156   discovery =      P-9 P-10     CD-6        C-7 C-17 C-20 C-V3/C-V6
           candidate knowledge;
           visibility first
M-C6       DC-5/9      replication ≠   P-1 P-7 P-8  CD-5 CD-8   C-11..C-14    C-V8
           0155/0159   federation;
           authoritative state
           never replicates
M-C7       DC-8/9      structure only   P-6 P-7      CD-10       C-9 C-18 C-23 C-V9
           0158/0159
```

Principles P-1..P-10 are each covered by at least one migration in
each estate's pathway or by a conformant-by-absence rationale
(D-CON-2 §8 / D-CON-3 §8 record the per-principle disposition).
AC-CON-1 (full doctrine traceability) is satisfied by this matrix
plus the per-pathway stage maps.

---

# 7. Validation Strategy (CPQ-8)

## 7.1 Stage-gate validation (during execution)

Every pathway stage ends with a gate comprising:

```text
G-1  SEMANTIC COMPLETENESS — the stage's concern(s) satisfy
     CR-1 (no half-states); verified by inspection of the changed
     surfaces.
G-2  TEST SUITE — the estate's own suite passes with the stage's
     contract changes incorporated (Lattice: contracts/regeneration
     gate + per-WP fixtures; Chorais: unit/admission/golden suites
     with the OD-6 enforcer-tests deliberately rewritten where they
     encode superseded behaviour).
G-3  FAILURE-CLASS AUDIT — CR-6: no new failure classes; typed
     failures present on every touched resolution/discovery path.
G-4  CON-2 SPOT-CHECK — CR-7: equivalent-understanding expression
     re-evaluated for the touched concern.
G-5  TRACEABILITY UPDATE — §6 matrix updated with stage outcomes.
```

## 7.2 Completion validation (at pathway end)

```text
V-FIN-1  RE-GRADE — the IMP-01 method (D-IMP-1 evidence pass →
         D-IMP-3 grading) is re-executed against the frozen corpus.
         COMPLETION CRITERION: no NON-CONFORMANT grade remains for
         the estate, and every NOT IMPLEMENTED grade carries a
         recorded conformant-by-absence rationale (CR-9).
V-FIN-2  PRINCIPLE POSTURE RE-EVALUATION — P-1..P-10 re-graded per
         estate (D-IMP-3 §2/§3 method); all postures CONFORMANT or
         NOT-EVALUABLE-with-rationale.
V-FIN-3  DIVERGENCE REGISTER CLEARANCE — every LD/CD divergence
         from D-IMP-2 §3 dispositioned (remediated or
         conformant-by-absence).
```

## 7.3 Empirical validation (beyond this programme)

Static re-grading remains a static method (IMP-01 U-1). Runtime
conformance demonstration — executing the estates' conformance
tooling (Lattice cmd/conformance, certify; Chorais distributed test
surfaces) against the frozen corpus — is CRI-LT-1 Empirical
Validation, ungated and outside this commission's sequence. It is
RECOMMENDED as the validation instrument for any realisation
commission that executes these pathways, so that stage gates G-1..G-5
become executable rather than inspected. This recommendation
authorises nothing.

## 7.4 Validation authority

All completion judgements (acceptance of V-FIN results, any
conformance declaration) are Authority acts. The pathways validate;
the Authority determines.

---

# 8. Acceptance-Criteria Mapping (shared portions)

```text
AC-CON-1  Full doctrine traceability established .... §6 matrix
AC-CON-2  Implementation dependency graph produced ... §3
AC-CON-5  Migration sequencing justified ............ §3.2 constraints
           (per-estate justification in D-CON-2 §3 / D-CON-3 §3)
AC-CON-6  Validation strategy defined ................ §7
AC-CON-7  No architecture modified .................. voice note +
           §5 CR-3 (planning artefact; frozen baseline; nothing
           authorised)
AC-CON-3 / AC-CON-4 → D-CON-2 / D-CON-3
```

---

```text
END OF CONFORMANCE MODEL CAND-0161 (D-CON-1)
```
