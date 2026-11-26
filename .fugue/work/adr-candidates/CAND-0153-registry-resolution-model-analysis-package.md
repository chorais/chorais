# Architecture Analysis Package — Registry Resolution Model
## CAND-0153 Analysis Package (Deliverable D-RES-2)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption
**ADR:** ADR-RES-01 — Registry Resolution Model
**Artefact:** CAND-0153-registry-resolution-model-analysis-package.md
**Commission Deliverable:** D-RES-2 (`adr-res-01-analysis.md`) per ADR-RES-01-COMMISSION-01 §6
**Status:** SUBMITTED
**Date:** 2026-11-25
**Executor:** ZED
**Tech Lead:** Authority

**Candidate Number:** 0153 (reserved; see discovery package header)

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-RES-01-COMMISSION-01
- Input: CAND-0153-registry-resolution-model-discovery-package.md (D-RES-1)
- Source Refs: ADR-RES-01-COMMISSION-01; AD-ADR-ID-01-SUBMISSION-01; AD-ADR-ADDR-01-SUBMISSION-01; ADR-0151; ADR-0152; AD-PRR-01-01; AD-RA-FED-5-CLOSURE-01; RA-FED:5 RF-1/RF-2 Reconciliation Memorandum; D-ADR-1 (adr-catalogue-01.md)
- Disposition Authority: external

**Evidence-class discipline:** this package uses the analysis taxonomy
(E-1 Observed / E-2 Measured / E-3 Referenced / E-4 Experienced /
E-5 Assumed / E-6 Speculative). The discovery package's house classes
map onto it as follows, and per-claim citations carry the discovery
package's locators (K-n / U-n / A-n from D-RES-1 §5):

```text
Discovery E-1 (code observation)      → Analysis E-1 Observed
Discovery E-2 (ratified ADR doctrine) → Analysis E-3 Referenced
Discovery E-3 (reconciliation record) → Analysis E-3 Referenced
Discovery E-4 (programme doctrine)    → Analysis E-3 Referenced
Discovery E-5 (authority instrument)  → Analysis E-3 Referenced
                                        (constraint, not justification)
Discovery E-6 (informative example)   → Analysis E-5 Assumed or
                                        E-6 Speculative (labelled)
Analysis E-4 items are marked inline with their justification.
No E-2 (measured) evidence exists for this decision; none is
required at architecture grade.
```

Citation shorthand below (K-n, U-n, A-n, R1-R5, O-1..O-5) refers to
the Resolution Evidence Matrix, Unknown/Assumed items, the five
observed regimes, and regime observations of the discovery package
(D-RES-1 §4-§8).

**Governance note (AP-10):** adopted programme doctrine and authority
instruments appear throughout as constraints with references. The
architectural reasoning for each recommendation is stated in
evidence-architecture terms; governance alignment is confirmation,
not justification.

---

# 1. Problem Statement (Bounded)

The problem, bounded per the commission's governing question and §8
constraints:

```text
Adopted doctrine fixes WHAT a registry declaration is (ADR-0151),
HOW it is referenced and located (ADR-0152), and HOW candidates are
constructed (ADR-0126) — but no ratified doctrine exists for HOW an
identity or locator becomes a committed, usable resolution result.

The estate exhibits five coexisting resolution regimes with three
"latest" semantics, two negotiation polarities, and both loud and
silent failure postures (RR-03; K-1). The regime-consistency question
(RC-04) and the silent-fallback question (RC-05) were routed here
unresolved. The ED-30 contextual-resolution residue (RIA-08/09) is
routed here. PRR-01 Stream A records that the silent-fallback conflict
"must resolve in INV-2's favour" (K-17).

The analysis must produce a coherent resolution model that:
  (a) leaves identity, addressability and discovery untouched
      (commission §8; ADR-0151/0152; ADR-0126);
  (b) makes resolution an authority consultation, never an authority
      grant (DIS-3, CRI-1, ADR-0152 B-1/B-2);
  (c) reconciles the five observed regimes into one canonical regime
      taxonomy without inventing new semantics (RC-04);
  (d) selects ONE doctrine-consistent negotiation polarity (catalogue
      ADR-RES-01 entry; commission RQ-4);
  (e) issues an explicit determination posture on silent fallback
      consistent with INV-2, OC-01B and FR-CAN-1 (RC-05; commission
      RQ-5);
  (f) preserves the ADR-0152 locator failure classification —
      FF-classified, typed, fail-closed, no new classes
      (ADR-0152 determination §12);
  (g) leaves the AP-M / INV-2 precedence-overlay mechanics to
      ADR-RES-02 (ED-33; K-18) — this ADR sets the model, not the
      overlay reconciliation.
```

The problem is bounded: every axis has ratified constraints on at
least one side, and every mandatory question has discoverable
evidence. One sub-problem is bounded only by routing, not by
doctrine: contextual-resolution scope (U-4) has a ratified pointer
(K-8) but no adopted determination; the analysis bounds it by its
ED-30/PRR-01 routing and treats an "implementation-class only"
outcome as a genuine option.

**Out of scope (commission §8 + routing):** identity redefinition
(ADR-0151); addressability redefinition including locator grammar
and locator failure classification (ADR-0152); discovery evaluation
mechanics and query grammar (ADR-0126; ADR-DISC-01); RegistryHub
precedence-overlay mechanics (ED-33 → ADR-RES-02, no silent
migration, AD-PRR-01-01 §8); transport protocols; storage layout;
implementation authorisation.

---

# 2. Constraints

```text
C-1   Identity = {namespace, name, version}; canonical
      namespace/name@version — fixed (ADR-0151 §6; commission §8).
      Version-selection semantics operate over identities; they
      never alter the tuple.
C-2   Declared-tuple stability: reorganisation does not create new
      identity; tuple change does (ADR-0151 D-3). A regime that
      selects "another version" selects another identity; regime
      semantics must therefore be recorded, deterministic policy —
      never ambient behaviour (ADR-0151 D-3/D-4).
C-3   Identity-first resolution: resolution determines routing,
      determines authority, extracts identity, consults authority,
      continues under resolution doctrine (ADR-0152 determination
      §10, B-1).
C-4   A locator never grants authority; it only designates it
      (ADR-0152 B-2). Resolution outcomes derive authority from
      authority domains (FED-1/FED-4), never from placement,
      designation syntax or topology (Fabric Scope Clarification,
      ADR-0152 determination §14).
C-5   Discovery widens candidate SOURCES; resolution cannot widen
      authority SCOPE (ADR-0152 D-D).
C-6   Discovery results are reference-based candidate sets; the
      discovery/resolution boundary is determinism of intent —
      Discovery Expression ≠ Locator (ADR-0126 DD-6/D-3; ADR-0152
      determination §15).
C-7   Selection consumes Candidate Sets; Resolution consumes
      Selection outcomes (ADR-0104 NR-2/NR-3). Synthesis of
      registry outcomes is forbidden (ADR-0104 §11.5).
C-8   Failures are conditions, not records; fail-closed; seven-gate
      chain must pass at the moment of use (INV-2, OC-01B, K-7).
C-9   Every locator failure classifies into FR-CAN-1 FF-1..FF-10;
      typed; fail-closed; no additional classes (FR-CAN-1, K-9;
      ADR-0152 determination §12, B-3).
C-10  Trust is layered: Authority Trust (TR-1..TR-4) is established
      upstream of the exercise chain; Use Trust (INV-2 gate 6) at
      the moment of use (TR-LAYER-1, K-13).
C-11  Compatibility is a declared-policy, use-time, typed evaluation
      with absence → UNKNOWN, fail-closed (CMP-2, K-12). Regime
      mechanics never substitute for compatibility evaluation.
C-12  Conformance is semantic, never syntactic (ADR-0151 D-8;
      CON-2). Regime conformance is behavioural, not syntactic.
C-13  ADR-0006 semver is reaffirmed as evidenced policy vocabulary
      with major-match semantics (CMP-3 determination, RA-API:4
      session log §3 work item 2, K-12 context).
C-14  Freeze/replay doctrine: byte-identity and replay equality
      consume whatever selection and resolution freeze into
      execution context (ADR-0096; D3 P2 hidden coupling, K-11).
      Regime outcomes must be recordable for replay.
C-15  No silent migration of RegistryHub overlay mechanics
      (AD-PRR-01-01 §8; ED-33, K-18). This analysis sets the
      model; ADR-RES-02 reconciles the overlay.
```

---

# 3. Resolution Regime Analysis

(RQ-1, RQ-3; RC-04; commission §7 explicit review areas.)

## 3.1 The Five Observed Regimes (E-1/E-3)

Restated from D-RES-1 §6 with their load-bearing differences:

```text
R1  Runtime hub       exact-key lookup; no expansion;
                      synthesis forbidden
R2  Cognition         expansion + ordering; x.y prefix
    resolver          candidate generation; ordering-based
                      "latest"
R3  Plugin shorthand  loud typed resolution;
                      "no silent default"
R4  Abyss             registered-max "latest"; silent
                      default-to-1 for never-registered;
                      supplied version used as-is,
                      unvalidated; min-based negotiation,
                      unvalidated
R5  Envelope          silent fallback (unavailable→default;
                      default→max-of-available); max-based
                      semver polarity; differing majors FAIL
```

Observations O-1 (three "latest" semantics), O-2 (two polarities),
O-3 (loud vs silent), O-4 (hub does no expansion), O-5 (tension with
ADR-0144 AF-09) frame the divergence (K-1).

## 3.2 Regime-Model Options

### O-PT — Per-Implementation Regimes Legitimate (Status Quo)

```text
Position:  the five regimes are five legitimate
           implementation-class behaviours; no canonical
           taxonomy is adopted; each implementation declares
           its own regime.

Gains:     zero migration cost; zero doctrine surface;
           every existing code path stands.

Surrenders: CON-2 (equivalent understanding requires
           equivalence of resolution and failure outcomes —
           three "latest" semantics and two polarities make
           equivalent understanding unreachable across
           implementations, K-1/O-1/O-2 vs C-12);
           RC-04 remains open forever (K-2);
           CRI-LT-1 equivalent-understanding criteria
           (SC-6) cannot be evidenced;
           the catalogue's committed scope ("regime taxonomy
           reconciliation; polarity to ONE posture") is
           abandoned (K-10).

Verdict:   rejected — fails C-12, abandons the routing
           that commissioned this ADR.
```

### O-SR — Single Canonical Regime (Exact Only)

```text
Position:  only exact identity resolution is architectural;
           all non-exact behaviour is implementation-class
           sugar outside doctrine.

Gains:     maximal determinism; minimal doctrine; regimes
           collapse to identity lookup.

Surrenders: observed, load-bearing behaviour is real —
           latest/bounded/policy-constrained selection
           exists across the estate (R2/R4/R5, K-1) and is
           demanded by the commission's own regime list
           (version-specific, latest, bounded,
           policy-constrained, federated, RQ-3);
           forcing it out of doctrine recreates RC-04 one
           layer down as undocumented divergence — worse
           than the recorded divergence because it is now
           unrecorded.

Verdict:   rejected — doctrinally insufficient and
           evidence-contrary.
```

### O-CR — Canonical Regime Set With Implementation Projections (Recommended)

```text
Position:  a small canonical regime set is architectural
           doctrine; each observed regime is a conforming
           projection, a non-conforming projection (requiring
           rework), or a mixture, determined per regime
           against the canonical semantics.

Canonical set (each regime defined against C-1..C-13):

  RG-1  Exact (version-specific)
        identity resolved to its declared version; no
        expansion; the only regime with no selection
        freedom.

  RG-2  Preferred (latest)
        resolution to the authority's currently-preferred
        version for the identity under a recorded,
        deterministic rule. "Latest" means the authority's
        declared preference — never "max of whatever the
        caller happens to observe" (O-1's three semantics
        collapse here; see §4.3).

  RG-3  Bounded
        resolution constrained to a declared range or
        constraint set; outcome deterministic under the
        recorded bound; empty satisfaction → typed failure,
        never a fall-through.

  RG-4  Policy-Constrained
        resolution where a declared policy (CMP-2 vocabulary)
        governs selection among candidates; policy absence →
        UNKNOWN, fail-closed (C-11); the regime never
        substitutes for the compatibility gate.

  RG-5  Federated
        resolution whose authority designation crosses a
        federation boundary (FED-4); proceeds only after
        Authority Trust (TR-4, C-10); cannot widen authority
        scope (C-5); outcome must satisfy equivalent
        understanding (CON-2).

  R1 → RG-1 projection (conforming; hub performs no
       expansion — consistent with O-4).
  R2 → RG-1 + RG-2 projection (ordering must be shown to
       implement the RG-2 recorded rule; conformance
       question, not architecture question).
  R3 → RG-1 projection with loud posture (conforming; the
       plugin contract's "no silent default" is the posture
       the canonical model generalises).
  R4 → non-conforming as observed (silent default-to-1;
       unvalidated supplied versions; unvalidated min-based
       negotiation violate C-2/C-8/C-9) — see §5.
  R5 → partially conforming (max-based polarity and
       major-mismatch failure align with C-13; the silent
       fallback chain violates C-8) — see §5.

Gains:     one taxonomy (RC-04 resolved); every observed
           regime accounted for without invention; conformance
           is behavioural (C-12) so Python/Go/Lattice can
           implement any conforming projection (CRI-LT-1
           readiness, SC-4/SC-6); replay recordability
           (C-14) holds because every regime outcome is a
           recorded rule application.

Surrenders: regimes R4/R5 require behaviour change in the
           estate (migration pressure — a cost, recorded in
           §9); the canonical set is new doctrine surface
           requiring precision in the draft.

Verdict:   recommended — the only option that satisfies
           C-2, C-12, the commission's regime list, and the
           routing record simultaneously.
```

## 3.3 Resolution-Responsibility Options (RQ-1)

```text
O-RL  Resolution Layer performs resolution; all other
      surfaces contribute.
      - Authority Domain: contributes authoritative
        declared state and the recorded regime rule;
        it is consulted, it does not resolve (CRI-1:
        resolution consults authority — authority remains
        local, K-14).
      - Discovery Layer: contributes candidate sets; it
        never resolves (ADR-0126; C-6).
      - Registry Entrypoint: contributes lookup and
        validation mechanics (R1 evidence, O-4 — the hub
        is a conforming RG-1 access surface, not the
        resolver).
      - Selection Surface: contributes the chosen
        candidate; resolution consumes selection outcomes
        (NR-3, C-7).
      Evaluation: matches C-3 (identity-first consultation),
      C-5, C-7, and the evidence O-4 (expansion already
      lives resolver-side, not hub-side — the estate
      already trends toward a resolution layer).

O-RD  Authority Domain performs resolution.
      Evaluation: collapses CRI-1's "consults authority"
      into "executes at authority", which contradicts the
      adopted locality position (authority remains local;
      resolution is the consumer-side act of consulting —
      K-14) and would make resolution a distributed
      authority function, contradicting FED-4's boundary
      model. Rejected.

O-RH  Registry Entrypoint performs resolution (hub as
      resolver).
      Evaluation: contradicts O-4 (the hub does no
      expansion — the estate itself locates resolution
      elsewhere) and would embed regime semantics into an
      implementation surface, violating C-12. Rejected.

O-RS  Selection Surface performs resolution (merge
      selection and resolution).
      Evaluation: violates NR-2/NR-3 consumption ordering
      (C-7) and the ADR-0099 definition boundary
      (resolution ≠ selection, K-4). Rejected.

Recommended: O-RL. A distinct Resolution Layer performs
resolution as authority consultation; every other surface
contributes (K-4, K-5, K-6, K-14; E-3/E-4).
```

---

# 4. Version Selection Analysis

(RQ-4; commission §7 explicit review areas; RC-04 polarity axis.)

## 4.1 Valid Selection

```text
A version selection is valid exactly when:
  V-1  it selects an identity in canonical form
       (namespace/name@version — C-1);
  V-2  the selection rule is a recorded, deterministic
       regime rule (C-2 — a "latest" or bounded selection
       is a recorded rule application, not ambient
       behaviour);
  V-3  the selected candidate is validated against
       authoritative declared state (C-3 — identity-then-
       validate per ADR-0099);
  V-4  the outcome is recordable for replay (C-14).

Selection freedom exists only inside RG-2/RG-3/RG-4 and
only under their recorded rules. RG-1 has none.
```

## 4.2 Ambiguity And Absence

```text
Ambiguity  — after the regime rule is applied, more than
one candidate remains: typed failure, fail-closed (C-8).
An implicit pick would be unrecorded selection freedom,
violating C-2/C-14. Maps to FF-4 (authority consultation
cannot complete — the consultation cannot determine the
committed result) or FF-3 where the ambiguity stems from
contradicting authority claims (see §6).

Version absence — governed by regime, never by default:
  RG-1 exact, version absent        → typed failure (the
                                      identity tuple is
                                      incomplete; there is
                                      nothing to consult —
                                      C-1).
  RG-2 preferred, version absent    → valid; the regime
                                      rule is the point of
                                      the regime; outcome
                                      recorded (V-2/V-4).
  RG-3 bounded, version absent      → valid under the bound.
  RG-4 policy-constrained, absent   → policy absence →
                                      UNKNOWN, fail-closed
                                      (C-11).
  RG-5 federated                    → inherits the governing
                                      local regime plus the
                                      federation constraints
                                      (§7).
Silent defaulting in any of these slots is the RC-05
subject and is analysed in §5.
```

## 4.3 The "Latest" Semantics (O-1)

```text
Three observed semantics:
  L-1  resolver-side ordering (R2) — latest = head of a
       candidate ordering computed by the consumer.
  L-2  registered-max (R4) — latest = max registered
       version known to the abyss.
  L-3  max-of-available (R5) — latest = max of what is
       available at call time, with a silent fallback
       chain beneath it.

Analysis (E-1/E-3 → E-4 judgement; basis: the doctrine
constraints C-2/C-3/C-12/C-14 and the observed mechanics):
  L-1 and L-3 compute "latest" from consumer-side
  observations — the outcome depends on what the caller
  can see, not on authoritative declared state. That
  breaks C-3 (consultation at source) and C-14 (replay
  recordability degrades: two conforming implementations
  observing different availability produce different
  outcomes — CON-2 unreachable).
  L-2 consults a local registration set; closer, but the
  R4 expression of it is entangled with silent defaults
  (§5) and an unvalidated polarity (§4.4).

Recommended canonical semantics (RG-2): latest = the
authority's currently-preferred version for the identity,
determined by a recorded rule evaluated against
authoritative declared state. Consumer-side availability
may constrain which selected version is exerciseable, but
that is an availability condition (INV-3's
availability-only degradation, K-7 context; O-5's AF-09
layer), never a resolution outcome. This single semantics
absorbs L-1/L-2/L-3 as projections and is the only reading
consistent with C-3, C-12 and C-14.
```

## 4.4 Negotiation Polarity (O-2)

```text
Two observed polarities:
  P-min  abyss min-based negotiation — unvalidated
         (versioning.py L188-195; K-1).
  P-max  envelope max-based semver — "newer is preferred";
         differing majors FAIL (K-1).

Derivation from doctrine (not preference):
  - Version is identity (C-1/C-2). Negotiation across
    versions is selection among distinct identities; it
    must therefore be recorded, deterministic policy.
  - The only ratified version vocabulary is ADR-0006
    semver with major-match semantics, reaffirmed by
    CMP-3 (C-13). Major-match semantics already encode:
    differing majors are not silently interchangeable —
    they fail. P-max's "differing majors FAIL" is a
    direct conformance with C-13; P-min's unvalidated
    min-based negotiation is not.
  - CMP-2 (C-11) evaluates compatibility as a declared-
    policy gate with typed outcomes. A polarity that
    silently substitutes its own judgement for that gate
    (P-min as observed, unvalidated) double-tracks the
    compatibility model; a polarity that fails loudly on
    major mismatch hands off to the compatibility gate
    correctly.
  - CON-2 requires equivalent failure outcomes (C-12):
    "differing majors FAIL" is a crisp, teachable,
    equivalent-outcome posture; unvalidated min-based
    negotiation is not.

Recommended posture: P-max — within a compatible major,
newer is preferred under the recorded regime rule;
across majors, loud typed failure (never silent
negotiation). Where declared policy constrains selection
(RG-4), policy precedence governs and the polarity is the
policy's recorded content (CMP-2 framework), not a hard
semantic.

Open interaction honoured: the catalogue's CMP-2
interaction question (K-10/U-3) is answered by placement,
not absorption — polarity decides which candidate enters
the chain; CMP-2 still evaluates compatibility as its own
gate. The ADR must not let regime polarity swallow the
compatibility gate.
```

---

# 5. Silent Fallback Analysis (RC-05)

(RQ-5; commission §7 explicit review area.)

## 5.1 The Instances (E-1/E-3)

The silent-fallback instances are distinct behaviours and are
analysed separately (D-RES-1 §6.3 discipline):

```text
SF-1  abyss default-to-1 for never-registered objects
      (R4) — a fabricated version for an identity with no
      registered state.
SF-2  abyss supplied-version-used-as-is, unvalidated
      (R4) — resolution without validation.
SF-3  abyss min-based negotiation, unvalidated (R4) —
      §4.4.
SF-4  envelope unavailable→default fallback (R5) —
      silently substituting a different identity's
      version.
SF-5  envelope default→max-of-available fallback (R5) —
      consumer-availability determining identity.
SF-6  semver None-vs-max behaviours (R5) — version-absence
      handling by ambient convention.
```

## 5.2 Posture Options

```text
O-QO  Status quo — silent fallback permitted; posture
      stays undetermined.
      Gains: zero migration cost.
      Surrenders: INV-2 (C-8) — every silent path skips
      gates or fabricates outcomes; OC-01B; FR-CAN-1
      typing (C-9 — silent outcomes are unclassified
      failures); ADR-0151 D-4 (loud typed failure, no
      silent repair); ADR-0104 §11.5 (no synthesis — SF-1
      fabricates a version for an unregistered identity);
      CON-2 (C-12); PRR-01's recorded routing direction
      (K-17); the catalogue's committed elimination scope
      (K-10). Leaves RC-05 open forever.
      Rejected.

O-PC  Silent fallback permitted as declared policy
      carve-out.
      Position: localities may declare fallback policy.
      Gains: preserves R5-style convenience where
      declared.
      Surrenders: silently re-imports every rejected
      behaviour behind a policy veneer — SF-1 remains
      fabrication with better paperwork; C-8/C-9
      violations persist at exercise time (the gates are
      skipped regardless of who declared the skip);
      ambiguous against ADR-0104 §11.5. Also collides
      with the settled failure posture (failures are
      conditions, not records — a declared-silent failure
      is a record-shaped hole).
      Rejected.

O-EF  Silent fallback ELIMINATED; loud typed failure;
      degradation is availability-only (Recommended).
      Position: every silent-fallback instance is
      replaced by either (a) a loud typed failure
      classified through FR-CAN-1, or (b) an explicit,
      recorded regime rule (RG-2/RG-3/RG-4) whose outcome
      is deterministic and replay-recordable — with no
      fabricated versions and no availability-derived
      identity.
      Instance dispositions:
        SF-1  → loud FF-4 failure. Never-registered
               identity has no authoritative state to
               consult; fabricating version 1 is synthesis
               (ADR-0104 §11.5).
        SF-2  → validation is mandatory (C-3; ADR-0099
               identity-then-validate); unvalidated
               resolution is a conformance violation.
        SF-3  → §4.4 polarity posture; loud on major
               mismatch.
        SF-4  → loud typed failure; substituting another
               identity's version silently is identity
               replacement without the tuple change that
               C-2 requires to be loud.
        SF-5  → loud typed failure; availability constrains
               exercise (INV-3 availability-only), never
               identity selection (§4.3).
        SF-6  → §4.2 regime-governed absence; no ambient
               convention.
      Consistency: INV-2 (C-8), OC-01B, FR-CAN-1 (C-9),
      ADR-0151 D-4, ADR-0104 §11.5, CON-2 (C-12) — every
      ratified constraint points the same way; there is no
      ratified doctrine pointing the other way.
      The ADR-0144 AF-09 tension (O-5, K-3) resolves by
      layering: AF-09 degrade-or-suspend governs
      availability of preserved knowledge at the
      preservation layer; resolution semantics govern
      identity consultation. An unavailable resolved
      identity is an availability condition on a committed
      resolution — not a license to re-resolve silently to
      a different identity. The two doctrines operate on
      different layers and do not conflict once SF-5's
      distinction is drawn.
      Gains: RC-05 resolved with an explicit determination
      (AC-RES-6); equivalent failure outcomes across
      implementations (C-12; SC-6); the exercise chain's
      integrity (C-8) holds end to end.
      Surrenders: every silent path in the estate becomes
      a required behaviour change (migration pressure —
      R4/R5 rework; the catalogue already records that
      RegistryHub overlay tests will require rework, K-10,
      with the overlay mechanics themselves owned by
      ADR-RES-02 per C-15).
      Recommended — the only posture consistent with the
      ratified constraint set, and the direction already
      recorded by PRR-01 (K-17) and the catalogue (K-10).
```

---

# 6. Failure Analysis

(RQ-7; preserves ADR-0152's taxonomy — no new classes, C-9.)

## 6.1 Failure Ownership Mapping

```text
Discovery-layer failures (before candidate commitment):
  FF-2  Discovery Failure — required candidates cannot
        be obtained (empty/route-failed candidate
        construction; ADR-0126 fail-closed).

Resolution-layer failures (candidate committed to
consultation, consultation cannot produce a committed
result):
  FF-4  Resolution Failure — authority consultation
        cannot complete: no authoritative state for the
        identity (SF-1/SF-2 outcomes), regime rule yields
        no candidate, ambiguity survives the rule
        (§4.2), consultation unreachable.
  FF-3  Authority Failure — authority cannot be verified
        or authority claims contradict (identity exists
        under contradicting authority claims; ambiguity
        originating in authority contradiction rather
        than consultation mechanics).

Trust-layer failures (post-consultation, per TR-LAYER-1):
  FF-9  Provenance Failure — required provenance cannot
        be obtained (federated consultation, RG-5).
  FF-10 Trust Failure — trust evaluation returns refusal
        (Authority Trust refused upstream of the chain).

Downstream exercise-chain failures (not resolution's):
  FF-6  Compatibility Failure — CMP-2 evaluation returns
        incompatible (its own gate, C-11).
  FF-7  Policy Failure — declared policy refuses
        federation.
  Access/use-trust/governance failures remain INV-2/INV-3
  concerns.

Classification discipline: exactly one FF class per
failure; typed; fail-closed; conditions, not records
(C-8/C-9). The mapping above is the analysis's
recommended placement of the ADR-0152-preserved
classification onto resolution behaviour; it creates no
new classes and does not reclassify locator failures
(B-3).
```

## 6.2 Boundary Cases

```text
Ambiguity → FF-4 by default; FF-3 where the ambiguity is
traceable to contradicting authority claims. The ADR must
state the decision rule (recommendation: trace the cause;
consultation-mechanical ambiguity is FF-4; authority-
contradiction ambiguity is FF-3).

Unvalidated supplied version (SF-2) is not a distinct
failure class — it is either a valid RG-1 resolution
(validated) or FF-4 (consultation cannot complete
because the claimed version has no authoritative
state).

Fabricated versions (SF-1) are not failures at all under
the recommended posture — they are prohibited behaviours;
their attempted path terminates in FF-4.
```

---

# 7. Resolution Context Analysis

(RQ-2; contextual-resolution residue, K-8/U-4.)

## 7.1 Context Options

```text
O-NC  No architectural resolution context — context is
      implementation-class entirely.
      Gains: zero new doctrine.
      Surrenders: ED-30's unowned residue (the formal
      boundary/handoff between layers) remains unowned —
      the exact gap PRR-01 routed here (K-8); federated
      resolution (RG-5) cannot be specified without
      naming what crosses (authority designation, regime
      rule, policy inputs — §4/§6 already require them).
      Rejected.

O-AC  Architectural minimal resolution context
      (Recommended).
      Position: a resolution context is architectural
      doctrine comprising exactly:
        RC-a  authority designation (ADR-0152 B-1/B-2 —
              designates, never grants);
        RC-b  the governing regime (RG-1..RG-5) and its
              recorded rule reference;
        RC-c  declared policy inputs where RG-4 applies
              (CMP-2 vocabulary).
      Everything else about context (representation,
      threading, storage) is implementation-class.
      Evaluation: matches C-3/C-4/C-5 (designation-based
      routing without authority grant), gives RG-5 a
      specifiable cross-boundary payload, satisfies the
      ED-30 residue (the boundary/handoff is now owned:
      discovery hands a candidate set; selection hands a
      chosen candidate; resolution hands a context-bound
      consultation), and preserves implementation freedom
      (C-12). Replay (C-14) holds: the context is exactly
      the recordable rule inputs.
      Gains: contextual resolution becomes doctrine
      (AC-RES-2 scope); federated resolution becomes
      specifiable; replay recordability is principled.
      Surrenders: new doctrine surface (small, bounded);
      R4/R5-style ambient context (thread-local defaults,
      implicit hubs) becomes non-conforming.

Recommended: O-AC.
```

## 7.2 Local And Federated Resolution

```text
Local resolution: context's authority designation names
a local authority domain; consultation is local; Authority
Trust is not a federation question (TR-LAYER-1 Layer A
inputs are trivially satisfied or inherited local
doctrine).

Federated resolution (RG-5): the designation crosses a
federation boundary (FED-4). Order of operations per the
adopted integrated flow (K-13):
  Verify Provenance → Authority Trust → (then) regime
  evaluation → committed result.
Resolution cannot widen authority scope (C-5): federation
changes which authority is consulted, never how much
authority the consumer holds. The outcome must satisfy
equivalent understanding (CON-2, C-12) — equivalent
regime rule reading, equivalent failure outcomes (§6).
```

---

# 8. Vocabulary Layering (U-6)

```text
The ADR-0099 process-sense (resolution = identity-then-
validate + enforcement) and the ADR-0104 stage-sense
(resolution = lifecycle stage consuming selection
outcomes) are reconciled by layering, not by redefinition
of either:

  Stage-sense Resolution (ADR-0104) is the lifecycle
  stage that applies process-sense Resolution (ADR-0099)
  to the selected outcome, within the resolution context
  (§7), under the governing regime (§3), producing the
  committed, validated, enforcement-cleared result or a
  typed failure (§6).

Neither ADR is reopened: ADR-0099's definition is the
process content; ADR-0104's is the pipeline position.
The recommendation is that the candidate ADR states this
layering explicitly as a determination for the Authority.
```

---

# 9. Benefits, Risks, Consequences

## 9.1 Benefits (of the recommended composite)

```text
B-1  RC-04 resolved: one canonical regime taxonomy; three
     "latest" semantics collapse to one authority-anchored
     semantics (§3.2 O-CR, §4.3).
B-2  RC-05 resolved with an explicit determination posture:
     silent fallback eliminated; loud typed failure;
     degradation availability-only (§5.2 O-EF) —
     AC-RES-6 satisfied by construction.
B-3  One negotiation polarity, derived from ratified
     doctrine (C-13, C-11) rather than selected by
     preference (§4.4).
B-4  Contextual resolution owned (§7.1 O-AC) — the ED-30
     residue closes.
B-5  Equivalent understanding becomes evidenceable across
     Python/Go implementations (C-12; CRI-LT-1 SC-4/SC-6)
     because every regime outcome is a recorded rule
     application with typed failures.
B-6  Replay integrity principled (C-14): context = the
     recordable rule inputs.
B-7  ADR-RES-02 receives a stable model to reconcile the
     RegistryHub overlay against (C-15) — without this
     ADR, the overlay reconciliation would reconcile
     against nothing.
```

## 9.2 Risks

```text
R-1  Migration pressure on the estate: R4/R5 silent
     paths require behaviour change (§5.2 O-EF surrender).
     RegistryHub overlay tests expected to require rework
     (catalogue inference, K-10). Mitigation: the overlay
     mechanics belong to ADR-RES-02 (C-15); this ADR
     authorises no implementation.
R-2  Polarity change impact: implementations relying on
     min-based negotiation (SF-3) or None-vs-max ambient
     behaviour (SF-6) must migrate; envelope major-mismatch
     behaviour is already conforming. (E-1; migration
     scope per-instance in §5.1.)
R-3  Ambiguity mapping (FF-4 vs FF-3) requires a traceable
     cause rule — imprecise drafting would recreate
     classification divergence (§6.2).
R-4  RG-2's authority-anchored "latest" requires
     authorities to hold a recorded preference rule —
     a new obligation on authority domains (E-4 judgement;
     basis: §4.3 derivation). Where an authority has no
     recorded rule, RG-2 must fail closed rather than
     guess — this must be explicit in the draft.
R-5  CMP-2 boundary erosion risk: regime polarity could
     be misread as absorbing the compatibility gate
     (§4.4); the draft must state the placement, not
     absorption.
R-6  Vocabulary layering (§8) may be read as amending
     ADR-0099/ADR-0104; the draft must state it as
     layering with neither ADR reopened.
R-7  E-5/E-6 residue: no measured (E-2) evidence exists;
     the regime conformance verdicts for R2 (ordering as
     RG-2 projection) are analytical, not measured —
     flagged for quality review (Q-07 discipline).
```

## 9.3 Consequences (costs and trade-offs, not benefits alone)

```text
C-16  Every silent convenience path in the estate becomes
      a migration item; short-term ergonomics regress
      where silent fallback masked missing registrations.
C-17  Authority domains gain a recorded-rule obligation
      for RG-2; absence of a rule is now a typed failure,
      which is stricter than today's behaviour.
C-18  The canonical regime set is new doctrine that future
      ADRs (ADR-FED-01, ADR-DISC-01, ADR-TRUST-01) must
      stay consistent with — a permanence cost if the set
      is later revised.
C-19  Contextual resolution doctrine constrains
      implementation context plumbing (ambient defaults
      out).
C-20  Positive consequence recorded for balance: the
      reconciliation corpus's resolution concerns (RR-03/
      RC-04/RC-05, ED-30 RIA-08/09) all terminate here or
      route forward explicitly — no orphan remains.
```

---

# 10. Recommended Option (Consolidated)

```text
O-RES-1  Resolution Model — Authority Consultation
         Under Canonical Regimes

  1. A distinct Resolution Layer performs resolution as
     authority consultation producing a committed,
     validated, enforcement-cleared result or a typed,
     FF-classified failure (§3.3 O-RL; ADR-0099 process
     sense; ADR-0104 stage sense layered per §8).
  2. Canonical regime set RG-1..RG-5 (exact, preferred,
     bounded, policy-constrained, federated); observed
     regimes are conforming projections, non-conforming
     projections, or mixtures (§3.2 O-CR).
  3. "Latest" = the authority's recorded-preference
     outcome; consumer availability constrains exercise,
     never identity (§4.3).
  4. Negotiation polarity: max-based within major; loud
     typed failure across majors; policy-constrained
     selection via CMP-2 vocabulary; polarity places
     candidates, never absorbs the compatibility gate
     (§4.4).
  5. Version absence and ambiguity: regime-governed; typed
     failure, fail-closed; no silent defaults anywhere
     (§4.2, §5.2 O-EF).
  6. Minimal architectural resolution context = authority
     designation + regime rule reference + declared policy
     inputs; all else implementation-class (§7.1 O-AC).
  7. Federated resolution: designation crossing FED-4;
     provenance → authority trust → regime → committed
     result; scope never widens (§7.2).
  8. Failure ownership map per §6.1; no new classes;
     ADR-0152 classification preserved (§6).
  9. Silent fallback ELIMINATED; degradation
     availability-only; AF-09 tension resolved by layer
     separation (§5.2).
```

The reasoning chain traces to: the ratified constraint set
(C-1..C-15), the observed estate evidence (K-1, O-1..O-5, R1-R5,
SF-1..SF-6), the recorded routing directions (K-2, K-3, K-8, K-10,
K-17), and the derivations in §3-§8. No recommendation rests on an
unlabelled assumption; A-1..A-4 from the discovery package carry
forward with their provenance.

---

# 11. Alternatives Rejected

```text
O-PT  Per-implementation regimes legitimate — fails CON-2
      (C-12); abandons the RC-04 routing (§3.2).
O-SR  Single canonical regime (exact only) — doctrinally
      insufficient; evidence-contrary; recreates RC-04
      unrecorded (§3.2).
O-RD  Authority domain performs resolution — contradicts
      CRI-1 locality and FED-4 (§3.3).
O-RH  Registry entrypoint performs resolution —
      contradicts O-4 evidence and C-12 (§3.3).
O-RS  Selection performs resolution — violates NR-2/NR-3
      and the ADR-0099 boundary (§3.3).
O-QO  Silent fallback tolerated, posture undetermined —
      violates C-8/C-9 and the recorded routing direction
      (§5.2).
O-PC  Silent fallback as declared policy carve-out —
      re-imports rejected behaviours behind a veneer;
      collides with ADR-0104 §11.5 (§5.2).
O-NC  No architectural resolution context — leaves the
      ED-30 residue unowned and RG-5 unspecifiable (§7.1).
```

Each rejection is architectural (AS-T1-D2 §2 O-1 discipline), not
preferential.

---

# 12. Dependencies

```text
Relies upon:
  ADR-0151 (identity; declared-tuple stability)
  ADR-0152 (addressability layers; authority designation;
    locator failure classification; discovery boundary)
  ADR-0099 (resolution/selection vocabulary)
  ADR-0104 (candidate lifecycle; NR-2/NR-3; §11.5)
  ADR-0126 (candidate sets; discovery pipeline)
  ADR-0096 (freeze/replay recordability)
  ADR-0144 (AF-09 — layered, not reopened)
  INV-2, INV-3, INV-4, DIS-3, DIS-5, DIS-8, FED-1, FED-4,
    CON-2, TR-LAYER-1, TR-1..TR-4, CMP-2, FR-CAN-1,
    OC-01B, CRI-1, AD-PRR-01-01

Affects:
  ADR-RES-02 (reconciles RegistryHub overlay against this
    model; ED-33; no silent migration)
  Wave 2 ADR-FED-01 / ADR-DISC-01 / ADR-TRUST-01
    (federated regime, discovery boundary, trust layer
    interfaces)
  CRI-LT-1 Stages 1-3 (resolution conformance evidence:
    identity, addressability, resolution, trust)
  RegistryHub alignment and Lattice greenfield paths
    (readiness identified, implementation not authorised)
```

---

# 13. Constraints (Consolidated)

See §2 (C-1..C-15). All options were evaluated against every
constraint; no option violates a constraint in its recommended form.
The composite recommendation satisfies AC-RES-1..10 as analysed
(responsibility §3.3; context §7; regimes §3.2; version selection
§4; RC-04 §3/§4; RC-05 §5; boundary §8 + §7.1; federated §7.2;
failures §6; neutrality C-12) — formal self-assessment belongs to
the candidate ADR (D-RES-3).

---

# 14. Authority Observation

Analysis is complete. Nine options were considered across four
analysis axes; one composite option is recommended with a traceable
reasoning chain; eight alternatives are rejected on architectural
grounds. RC-04 and RC-05 each carry an explicit determination
posture ready for Authority disposition. The Executor recommends
that the Authority direct drafting (D-RES-3) on the basis of this
package, or redirect.
