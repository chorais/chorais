# Architecture Analysis Package — Registry Identity Model
## CAND-0151 Analysis Package (Deliverable D-ID-2)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption
**ADR:** ADR-ID-01 — Registry Identity Model
**Artefact:** CAND-0151-registry-identity-model-analysis-package.md
**Commission Deliverable:** D-ID-2 (`adr-id-01-analysis.md`) per ADR-ID-01-COMMISSION-01 §9
**Status:** SUBMITTED
**Date:** 2026-11-25
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-ID-01-COMMISSION-01
- Source Refs: CAND-0151 discovery package (D-ID-1); ADR-ID-01-COMMISSION-01; AD-PRR-01-01; adopted doctrine as cited
- Disposition Authority: external

**Evidence discipline:** every claim carries an evidence class
(E-1 Observed / E-3 Referenced / E-4 Experienced / E-5 Assumed / E-6
Speculative). No E-2 (measured) evidence exists in this analysis.
Governance-derived constraints appear as constraints with references,
never as justification on their own.

---

# 1. Problem Statement

Bounded:

```text
Ratify, in ADR form, what constitutes
the identity of a registry declaration;
decide the open stability axes that the
adopted grammar leaves unresolved
(identity stability under reorganisation,
reference churn obligations, issuance
posture, retirement posture,
ownership-in-identity posture); and
record the conformance posture of the
reference implementation toward the
ratified grammar.
```

Bounds:

```text
The grammar itself
(namespace/name@version, version-is-
identity, namespace-not-ownership)
is SETTLED and is not reopened
(D-ID-1 K-1, K-14).

The ADR defines no storage layout,
no transport protocol, and authorises
no implementation (commission §7).
```

The problem is bounded; analysis proceeds.

---

# 2. Decision Axes

The open surface decomposes into eight
axes, each mapped to commission questions
IQ-1..IQ-6 and discovery open questions
OQ-1..OQ-7:

```text
AX-1  Identity components and
      canonical-string reading
      (IQ-1, OQ-1)
AX-2  Ownership-in-identity
      (IQ-2, OQ-5)
AX-3  Stability policy per
      reorganisation class
      (IQ-3, OQ-2)
AX-4  Reference churn obligations
      (IQ-4, OQ-3)
AX-5  Issuance posture (OQ-4)
AX-6  Retirement posture (OQ-6)
AX-7  Federation behaviour of
      identity (IQ-5)
AX-8  Cross-language and storage
      neutrality (IQ-6)
```

Each axis is analysed below. A consolidated
recommendation appears in §11.

---

# 3. AX-1 — Identity Components And Canonical-String Reading

## Problem

What elements comprise identity, and how
is the canonical identity rendered —
given that the doctrinal grammar renders
`namespace/name@version` (D-ID-1 K-1, E-3)
while the implementation's canonical
identity string is `category:name@version`
with namespace carried in the identity
contract payload and hash (D-ID-1 K-16,
K-18, E-1)?

## Options

### AX-1-A — Ratify doctrine unchanged;
conformance divergence recorded

Identity comprises exactly:

```text
{namespace, name, version}
```

Canonical rendering:

```text
namespace/name@version
```

The implementation's rendering difference
is recorded as a conformance observation
routed to future RegistryHub alignment.

- Gains: zero doctrine churn; the ADR
  ratifies without reopening (commission
  AC-ID-8); the ADR remains honest about
  implementation state.
- Surrenders: no immediate string-level
  uniformity between doctrine and code.
- Made harder: future cross-implementation
  conformance checks must distinguish
  concept identity from rendered string.

### AX-1-B — Amend the grammar to match the
implementation rendering

Ratify `category:name@version` as the
canonical string.

- Gains: string-level alignment with the
  current implementation.
- Surrenders: reopens settled doctrine
  (I-3; ED-30 boundary "shall not reopen
  settled doctrine", D-ID-1 K-14, E-3);
  contradicts the ratified grammar
  namespace/name@version; category is a
  RegistryCategory (ownership partition,
  ADR-0100 Category 2, E-3), and moving it
  into the identity string conflates the
  identity-scoping concept (namespace) with
  the ownership-partition concept (category)
  that doctrine deliberately separates.
- Made harder: invalidates the ratified
  RA-CORE:1 record; destabilises ADDR-01/
  RES-01 which build on the grammar as
  adopted.

### AX-1-C — Define identity as the
implementation's identity-contract payload

Identity = the full contract payload
(canonical_id, category, name, namespace,
adapter_fingerprint, metadata snapshot).

- Gains: matches code exactly.
- Surrenders: couples architectural identity
  to an implementation schema
  (`x13.core.identity.v1`, D-ID-1 A-1, E-5)
  including an adapter fingerprint — identity
  would then change when adapter internals
  change, contradicting immutability (IP-2)
  and stability across implementations (IP-8).
- Made harder: every implementation would
  inherit the payload shape; violates
  commission §7 (no storage layout).

## Evaluation

AX-1-A is the only option consistent with
settled doctrine and the commission's
no-reopen constraint (E-3: registry-identity-v1
§I-3; ED-30 boundaries; commission §7).
AX-1-B and AX-1-C both require reopening or
redefining ratified doctrine.

## Recommendation

```text
AX-1-A
Ratify doctrine unchanged.
Record the rendering divergence as a
conformance observation and route
alignment to implementation activity.
```

Reasoning chain: grammar settled (K-1, E-3)
→ ADR cannot reopen (K-14, E-3; commission
AC-ID-8) → divergence is rendering, not
concept (K-16/K-18 vs K-1, E-1/E-3) →
ratify + record + route.

---

# 4. AX-2 — Ownership-In-Identity (KQ-05)

## Problem

May ownership participate in identity, and
how, without coupling identity to topology
(ED-30 KQ-05, D-ID-1 K-13, E-3)?

## Options

### AX-2-A — Reference-only participation

Ownership never enters identity. Identity
remains `{namespace, name, version}`.
Ownership is expressed through Domain
ownership (TM-1, E-3), lineage (I-9), and
provenance (TR-2) — all of which name
ownership outside the identity tuple.

- Gains: identity survives ownership
  migration unchanged (directly answering
  the RIA-10 ownership-migration pressure
  point, D-ID-1 §6.3); preserves
  namespace-not-ownership doctrine (K-1);
  preserves location-independence (IP-4).
- Surrenders: identity alone cannot answer
  "who owns this?" — an ownership query
  requires consulting ownership/authority
  surfaces.
- Made harder: nothing material. Ownership
  lookups were never an identity function
  under adopted doctrine (I-7: identity
  confers no authority).

### AX-2-B — Ownership encoded in identity

Add an ownership component to the identity
tuple (e.g. owner-scoped namespaces, owner
prefix in canonical form).

- Gains: identity self-describes ownership.
- Surrenders: couples identity to topology —
  every ownership migration becomes an
  identity-changing event (the exact failure
  RIA-10 registers, E-3); contradicts the
  settled doctrine that namespaces confer no
  authority and are not ownership domains
  (K-1, E-3); contradicts I-7.
- Made harder: family renaming and ownership
  migration (RIA-10 classes) now churn all
  references.

### AX-2-C — Constrained hybrid

Ownership may be encoded only in
explicitly-declared, authority-blessed
namespace vocabularies.

- Gains: flexibility for estates that want
  owner-shaped namespaces.
- Surrenders: reintroduces the coupling
  through the back door; a namespace
  vocabulary that encodes ownership makes
  namespace semantics ownership-dependent,
  eroding the namespace-not-ownership
  distinction without formally reopening it.
- Made harder: two meanings of namespace
  (scoping vs ownership) must be policed
  forever; conformance becomes ambiguous.

## Evaluation

AX-2-A is the only option consistent with
the settled namespace doctrine (K-1, E-3)
and the only option that keeps RIA-10's
ownership-migration class identity-preserving.
AX-2-C's ambiguity is the dangerous one: it
appears compatible while silently eroding
the settled distinction.

## Recommendation

```text
AX-2-A
Ownership participates in identity
only by reference.
Identity never encodes ownership.
```

Reasoning chain: namespace-not-ownership
settled (K-1, E-3) → identity confers no
authority (K-5, E-3) → encoding ownership
would make ownership migration identity-
changing (RIA-10 class, E-3) → the stable
answer is reference-only.

---

# 5. AX-3 — Stability Policy Per Reorganisation Class

## Problem

For each reorganisation event class, is the
declaration's identity preserved or does the
event constitute a new declaration (IQ-3;
RIA-10 classes, D-ID-1 §6.3, E-3)?

## Options

### AX-3-A — Declared-tuple principle

Identity is bound to the declared tuple
`{namespace, name, version}` — to the
declaration, not to its surroundings:

```text
Identity-preserving
  (identity kept; descent recorded
  by lineage where the event
  represents succession):
    Family renaming
    Ownership migration
    Hierarchy reorganisation
    Sub-lattice reorganisation
    Registry evolution that leaves
      the declared tuple intact

Identity-constituting
  (a new identity exists; the old
  identity persists per IP-2):
    Namespace change
    Name change
    Version change
```

- Gains: deterministic, implementable,
  cross-language policy; every RIA-10
  pressure point resolved by a single
  principle; consistent with version-is-
  identity (K-1), immutability (IP-2),
  lineage continuity (K-6), and
  location-independence (IP-4).
- Surrenders: no per-class special cases —
  an estate wanting family rename to change
  identity cannot have it.
- Made harder: lineage recording becomes
  the load-bearing carrier of succession
  (which AX-4 makes an obligation anyway).

### AX-3-B — Blanket preservation

Identity always preserved under any
reorganisation, including name/version
changes.

- Gains: maximal stability.
- Surrenders: contradicts version-is-identity
  (K-1, E-3) — version change would no longer
  produce new identity, breaking the ratified
  grammar.
- Made harder: versioning semantics collapse.

### AX-3-C — Blanket reconstitution

Any change of any kind yields a new identity.

- Gains: simplicity of rule.
- Surrenders: contradicts lineage continuity
  (K-6, E-3) and location-independence
  (IP-4); family renaming and ownership
  migration would mass-churn identity and
  references — the failure mode the
  architecture exists to prevent.
- Made harder: federation equivalent
  understanding (CON-2) becomes unstable
  under routine reorganisation.

## Evaluation

AX-3-A is the only option consistent with
all four relevant doctrine anchors
(K-1, K-6, IP-2, IP-4 — E-3). It converts
RIA-10's five event classes from open
questions into decided classifications with
one principle.

## Recommendation

```text
AX-3-A
Identity is bound to the declared tuple.
Reorganisation that leaves the tuple
intact preserves identity.
Tuple change constitutes a new identity;
the old identity persists (IP-2) and
succession is recorded by lineage.
```

Reasoning chain: version-is-identity (K-1)
→ identity tracks the declaration, not its
environment → topology events do not touch
the tuple → preserving identity under
reorganisation is the doctrine-consistent
reading; tuple changes are exactly the
identity-constituting events the grammar
already defines.

---

# 6. AX-4 — Reference Churn Obligations

## Problem

What do references owe when
identity-preserving and identity-changing
events occur (IQ-4), and what are the
failure semantics (RIA-10, D-ID-1 §7, E-3)?

## Options

### AX-4-A — Detection-only (fail-closed)

Stale or dangling references are loud typed
failures at use time. No proactive repair
obligation exists.

- Gains: minimal mechanism; consistent with
  I-11/G-1 (loud typed failure, K-8, E-3)
  and OC-01B fail-closed posture (E-3).
- Surrenders: succession discoverability —
  a consumer holding a reference to a
  superseded identity gets a failure, not a
  bridge to the successor.
- Made harder: consumers must track
  succession out of band unless lineage is
  resolvable (which doctrine already
  requires be recordable, K-6).

### AX-4-B — Mandatory proactive repair

Producers of identity-changing events must
enumerate and update all inbound references.

- Gains: references never go stale.
- Surrenders: architecturally impossible
  under adopted doctrine — IP-5/IP-6
  (locally generatable, centrally
  unallocated, K-2, E-3) mean no
  participant holds a global reference
  inventory; a repair obligation would
  require central allocation to enforce.
- Made harder: would silently abandon
  IP-5/IP-6 or make them unenforceable.

### AX-4-C — Detection + mandatory lineage
bridge

Detection-only failure semantics retained
as the backstop; additionally, every
identity-changing event must record lineage
(supersedes / derived_from) from the old
identity to the new, making succession
resolvable at use time.

- Gains: composition of the two evidence-
  backed mechanisms: fail-closed detection
  (I-11/G-1, OC-01B) plus lineage continuity
  (I-9/K-6); requires no global reference
  inventory; keeps IP-5/IP-6 intact; gives
  consumers a deterministic bridge without
  obligating anyone to enumerate references.
- Surrenders: not all failure modes disappear —
  a reference to an identity with no recorded
  successor still fails, loudly (by design).
- Made harder: lineage recording becomes
  mandatory at identity-changing events
  (a real but narrow obligation, already
  half-established by K-6).

## Evaluation

AX-4-B fails on doctrine (IP-5/IP-6, E-3).
AX-4-A is viable but leaves succession
unbridged. AX-4-C composes two already-
ratified mechanisms into the obligation
model, requiring no new mechanism — only a
mandatory-recording rule over an existing
one.

## Recommendation

```text
AX-4-C
References fail loudly and typed when
stale or dangling.
Identity-changing events must record
lineage (supersedes / derived_from)
to the successor identity.
No proactive reference-repair
obligation exists anywhere in the
architecture.
```

Reasoning chain: no central reference
inventory exists (IP-5/IP-6, E-3) →
proactive repair unenforceable (E-1/E-3) →
fail-closed detection is the coherent
failure semantics (I-11/G-1, OC-01B, E-3)
→ lineage recording supplies the bridge
(I-9, E-3) without any enumeration
obligation.

---

# 7. AX-5 — Issuance Posture

## Problem

Does the ADR reaffirm issuance as out of
scope, define mechanics, or adopt a
constrained posture statement (OQ-4;
I-10, D-ID-1 §4.1, E-3)?

## Options

### AX-5-A — Reaffirm out of scope, with a
constraint on future mechanics

Identity exists by declaration; no issuer is
required (IP-5/IP-6 stand without an issuer).
Any future issuance/reservation mechanics
must preserve IP-5/IP-6 and enter through
their own authority act.

- Gains: closes the catalogue's open question
  at the posture level without designing
  mechanics; keeps the ADR within scope.
- Surrenders: reservation/gazumping semantics
  remain unspecified at architecture level.
- Made harder: nothing — the implementation
  already exhibits protection-class guards
  (D-ID-1 K-23, E-1) that can be assessed at
  alignment time.

### AX-5-B — Define reservation mechanics now

Specify reservation, allocation and
retirement interactions.

- Gains: completeness.
- Surrenders: exceeds the commission's scope
  (identity model, not issuance design);
  drifts toward implementation design
  (commission §7, E-3).
- Made harder: premature mechanics would
  constrain RegistryHub and Lattice before
  either is aligned.

### AX-5-C — Silent omission

Say nothing about issuance.

- Gains: none.
- Surrenders: the catalogue explicitly lists
  issuance posture as an open question
  (adr-catalogue-01.md L231-235, E-3);
  omission would fail AC-ID-6's completeness
  expectation and leave ED-33-adjacent
  ambiguity.
- Made harder: downstream ADRs inherit an
  unbounded question.

## Evaluation

AX-5-A closes the question at the correct
level of ambition. Implementation defaults
(namespace "workspace", version "1.0",
D-ID-1 K-17/K-19, E-1) are recorded in the
conformance review as implementation-adjacent
issuance behaviour — noted, not ratified.

## Recommendation

```text
AX-5-A
Reaffirm: identity exists by declaration;
no issuer is architecturally required.
Future issuance mechanics must preserve
IP-5/IP-6 and enter by separate
authority act.
Implementation defaults are conformance
observations, not ratified architecture.
```

Reasoning chain: I-10 settled (K-7, E-3) →
commission forbids implementation design
(§7, E-3) → catalogue requires the question
addressed (E-3) → posture-level closure with
a binding constraint on successors.

---

# 8. AX-6 — Retirement Posture

## Problem

Is identity retirement routed as a future
concern or given a policy statement now
(OQ-6; U-2; ADR-0100 Future Concern 2, E-3)?

## Options

### AX-6-A — Single-principle policy, no
lifecycle design

Adopt one principle: retirement is not an
identity event. A retired declaration's
identity persists (IP-2); retirement alters
availability and exercise conditions — never
identity. Lifecycle mechanics remain future
work.

- Gains: resolves the G-4 open item's
  architectural core with one doctrine-
  consistent sentence; consistent with
  TR-LAYER-1 (use trust is contextual) and
  the convergence outcome model
  (availability as a non-authoritative
  condition, D-16 FO-2, E-3).
- Surrenders: no retirement lifecycle is
  defined (deliberately).
- Made harder: future lifecycle work must
  fit inside the principle — which is the
  intended constraint.

### AX-6-B — Route entirely as future concern

Follow the ADR-0100 precedent literally.

- Gains: precedent-consistent.
- Surrenders: the stability axis (this ADR's
  second decision axis per the adopted
  catalogue, E-3) would remain half-open;
  KQ-05/RIA-10 closure expects the ADR to
  take a position.
- Made harder: downstream FAM/TRUST ADRs
  inherit an unresolved edge.

### AX-6-C — Full retirement lifecycle

Define states, transitions, evidence
requirements.

- Gains: completeness.
- Surrenders: exceeds ADR-ID-01 scope;
  collides with FM-M5 lifecycle territory
  and the no-implementation constraint.
- Made harder: premature design.

## Evaluation

AX-6-A takes the smallest doctrine-consistent
step that closes the question at
architecture level; AX-6-B under-delivers
the commissioned axis; AX-6-C over-delivers
into forbidden scope.

## Recommendation

```text
AX-6-A
Retirement is not an identity event.
Retired identity persists; retirement
changes availability and exercise
conditions only.
Lifecycle mechanics remain future work
under separate authority.
```

Reasoning chain: IP-2 settled (K-2, E-3) →
identity cannot be destroyed → the only
coherent architectural reading is that
retirement operates on availability/exercise
layers (TR-LAYER-1, FO-2, E-3) → adopt the
principle, defer the mechanics.

---

# 9. AX-7 — Federation Behaviour Of Identity (IQ-5)

## Problem

How does identity behave across visibility,
discovery and resolution boundaries?

## Options

### AX-7-A — Restate settled doctrine as
identity-specific consequences

No new mechanism. Identity is declared
locally by the Authority Domain; visibility
federates (DIS-5, E-3); discovery returns
candidates (INV-4, E-3); resolution consults
authority and returns authoritative declared
state (DIS-3/DIS-8, E-3). Identity crosses
federation boundaries unchanged: equivalent
understanding (CON-2) requires equivalent
identity reading, not identity transfer.
FED-4 fixes the boundary: authority boundary
= federation boundary, so identity authority
never crosses it.

- Gains: zero new mechanism; the ADR makes
  the already-adopted federation doctrine
  answer IQ-5 explicitly.
- Surrenders: nothing.
- Made harder: nothing.

### AX-7-B — Federated identity minting or
identity-transfer protocol

Define cross-domain identity exchange or
translation.

- Gains: apparent convenience.
- Surrenders: contradicts FED-4 (authority
  does not cross the boundary, E-3) and
  DIS-5 (visibility without authority
  transfer, E-3); a translation layer would
  make identity estate-relative, breaking
  global uniqueness (IP-1) and stability
  across implementations (IP-8).
- Made harder: provenance (TR-2) would lose
  its object — provenance must identify
  something whose identity does not move.

## Evaluation

AX-7-A is the only doctrine-consistent
reading. AX-7-B re-introduces the
propagation-of-authority confusion that
FED-2/DIS-5 specifically resolved.

## Recommendation

```text
AX-7-A
Identity is declared by its Authority
Domain and never transfers.
Federation exchanges visibility,
candidates and provenance —
never identity authority.
Equivalent understanding includes
equivalent identity reading.
```

Reasoning chain: FED-4 (E-3) → authority,
and therefore identity authority, is local
→ DIS-5/DIS-8/CON-2 (E-3) supply the
boundary behaviour → the ADR restates these
as the identity-specific answer to IQ-5.

---

# 10. AX-8 — Cross-Language And Storage Neutrality (IQ-6)

## Problem

Can identity survive Python, Go, other
languages, and different storage models?

## Options

### AX-8-A — Semantic invariants only

The ADR ratifies semantic invariants
(the tuple, the properties IP-1..IP-8,
the stability principle, the lineage
obligation) and defines no encoding.

- Gains: any language/storage can conform;
  direct satisfaction of IP-8 and CON-2
  (equivalent understanding with differing
  encoding/storage/runtime, D-16 CON-2,
  E-3); commission §7 respected.
- Surrenders: no canonical wire encoding
  (out of scope anyway — transport).
- Made harder: conformance evaluation must
  test semantics, not bytes — which is
  exactly the CL-1..CL-11 gate pattern
  (E-3).

### AX-8-B — Canonical encoding defined

Specify byte-level or string-level encoding
as architecture.

- Gains: uniform rendering.
- Surrenders: violates commission §7 (no
  transport/storage definition); would
  re-enter the AX-1 rendering trap at
  normative level.
- Made harder: language runtimes would
  encode conformance as format-matching
  rather than semantics-matching.

## Evaluation

AX-8-A is the only option consistent with
the commission and with the programme's
cross-language doctrine.

## Recommendation

```text
AX-8-A
Identity is defined semantically.
No encoding is normative.
Equivalent implementations produce
equivalent identity semantics with
any encoding, storage, runtime.
```

Reasoning chain: IP-8 settled (K-2, E-3) →
CON-2 requires equivalent understanding
across encodings (E-3) → the ADR binds
conformance to semantics, not syntax.

---

# 11. Consolidated Recommendation

The eight axes compose into one coherent
decision:

```text
Identity is the declared tuple
{namespace, name, version}
rendered canonically as
namespace/name@version.

Identity never encodes ownership
or authority.

Identity is bound to the declaration,
not to its surroundings:
reorganisation preserves identity;
tuple change constitutes new identity,
with lineage recording succession.

References fail loudly and typed;
identity-changing events owe a
lineage bridge; no participant owes
reference repair.

Issuance is out of scope; future
mechanics must preserve IP-5/IP-6.

Retirement is not an identity event.

Identity does not cross federation
boundaries; visibility, candidates
and provenance do.

Identity is semantic, never
syntactic.
```

Recommendation strength: every axis
recommends the option that requires no new
mechanism and reopens no doctrine — the
evidence (E-3 doctrinal anchors, E-1 code
observations) uniformly supports the
conservative composition. The one genuine
discovery of this analysis is negative and
important: AX-4-B (proactive repair) is not
merely expensive but architecturally
impossible under IP-5/IP-6; the churn
question has only one doctrine-consistent
answer.

---

# 12. Alternatives Rejected (consolidated)

```text
AX-1-B  Amend grammar to implementation
        rendering — reopens settled
        doctrine (K-1, K-14)
AX-1-C  Identity = contract payload —
        implementation-coupled; violates
        IP-2/IP-8; violates commission §7
AX-2-B  Ownership encoded in identity —
        topology-coupled; contradicts
        namespace-not-ownership (K-1),
        I-7
AX-2-C  Ownership-shaped namespaces —
        ambiguity erodes the settled
        distinction without reopening it
AX-3-B  Blanket preservation — breaks
        version-is-identity (K-1)
AX-3-C  Blanket reconstitution — breaks
        lineage continuity (K-6), IP-4
AX-4-B  Proactive reference repair —
        architecturally impossible under
        IP-5/IP-6
AX-4-A  Detection-only without lineage
        bridge — viable but under-
        connects already-ratified
        lineage continuity (K-6)
AX-5-B  Issuance mechanics now — exceeds
        commission scope
AX-5-C  Silent omission — fails catalogue
        completeness (AC-ID-6 expectation)
AX-6-B  Full route as future concern —
        under-delivers the commissioned
        stability axis
AX-6-C  Full retirement lifecycle —
        exceeds scope; premature design
AX-7-B  Federated identity transfer —
        contradicts FED-4, DIS-5, IP-1
AX-8-B  Normative encoding — violates
        commission §7; semantic/syntactic
        conflation
```

---

# 13. Benefits (of the recommended composition)

```text
Zero doctrine reopened (AC-ID-8)
Every RIA-10 event class decided by
  one principle
KQ-05 answered: ownership by
  reference only
Churn obligations closed with a
  mechanism (lineage bridge) that
  already exists in doctrine
G-4 retirement edge closed at
  principle level
Federation, trust and family ADRs
  inherit a complete, bounded
  identity contract
Implementation divergence recorded
  honestly and routed, not buried
```

---

# 14. Risks

```text
R-1  The conformance divergence (AX-1)
     could be misread as doctrine having
     changed. Mitigation: the ADR states
     the divergence as an observation
     with a routing, never as adoption.
     (E-4 — experienced judgement:
     prior programme incidents show
     unlabelled observations migrate
     into doctrine by drift.)

R-2  The lineage-bridge obligation (AX-4)
     is a new mandatory-recording rule.
     Without enforcement design it could
     be under-exercised. Mitigation: the
     obligation is architectural; its
     enforcement belongs to validation
     (I-11/G-1 loud failure) and is
     explicitly flagged as an
     implementation-impact item for
     RegistryHub/Lattice alignment.

R-3  The retirement principle (AX-6)
     constrains future lifecycle work.
     If lifecycle mechanics eventually
     require identity effects, the
     principle would need authority
     revision. Mitigation: the ADR
     records this as an explicit
     amendment path, not an absolute.

R-4  Stability classifications could be
     applied by implementers to events
     the taxonomy does not anticipate.
     Mitigation: the declared-tuple
     principle is stated as the general
     rule, with the RIA-10 classes as
     illustrations — the principle, not
     the list, is normative.
```

---

# 15. Consequences

```text
Adopted:
  identity questions become answerable
  from one ADR (ADR-0100's success
  condition, extended to the open axes)

Preserved:
  all ratified doctrine; the grammar;
  IP-1..IP-8; lineage; loud-failure
  posture

Made possible:
  ADR-ADDR-01 can define locator
  discipline against a fixed identity
  concept; ADR-RES-01 can define
  resolution against fixed
  identity/reference structures;
  ADR-TRUST-01 can bind provenance
  to immutable identity objects

Foreclosed:
  ownership-in-identity encodings;
  proactive reference-repair
  obligations; identity transfer
  across federation boundaries;
  identity destruction via retirement
```

---

# 16. Dependencies

```text
Relies on:
  TM-1, TY-8, RL-M, AD-1, AP-M
  I-1..I-11 (registry-identity-v1)
  ADR-0100 (categories, amendments)
  ADR-0096 (freeze baseline)
  ADR-0097 (hub role)
  FED-1, FED-4, DIS-5, DIS-8, CON-2
  TR-2, TR-LAYER-1
  OC-01 / OC-01A / OC-01B

Affects (downstream consumers):
  ADR-ADDR-01, ADR-RES-01, ADR-RES-02,
  ADR-TRUST-01, ADR-FAM-01, ADR-FAM-02,
  ADR-MESH-01
  RegistryHub alignment activity
  Lattice greenfield implementation
  CRI-LT-1 validation programme
```

---

# 17. Constraints

```text
Technical:
  no storage layout, no transport
  protocol, no encoding is defined
  (commission §7)

Operational:
  implementations are validation
  targets only — never evidence for
  architecture claims (PRR-01 §14)

Governance:
  doctrine may not be reopened
  (commission §7; ED-30 boundaries)
  no implementation authorised
  no ADR self-acceptance — the
  candidate awaits external
  disposition (candidate-area
  README CM-2/AC-06)

Delivery:
  deliverables D-ID-1..D-ID-3 within
  the Discover → Analyse → Draft
  sequence (commission §10)
```

---

# 18. Authority Observation

The analysis converged faster than its
mandate anticipated: eight axes, fourteen
alternatives, and every rejected option
fails on the same small set of settled
anchors — version-is-identity,
namespace-not-ownership, lineage-continuity,
centrally-unallocated identity, and the
federation boundary. The stability axis that
ED-30 carried as open for months resolves
into one sentence: identity is bound to the
declaration, not to its surroundings.

No position is adopted. The recommendation
is submitted for Authority review.

---

END OF PACKAGE

Status: SUBMITTED
