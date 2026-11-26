# ADR-0153: Registry Resolution Model

**Status:** Accepted — AD-ADR-RES-01-SUBMISSION-01 (2026-11-25; AC-RES-1..10 all SATISFIED; O-RES-1 Authority Consultation Under Canonical Regimes ADOPTED; RC-04 RESOLVED; RC-05 RESOLVED — Silent Fallback ELIMINATED; RG-2 Clarification ADOPTED; Failure Ownership Clarification ADOPTED; Resolution Model ESTABLISHED)
**Date:** 2026-11-25
**Category:** Registry Architecture — Resolution
**Depends On:** ADR-0151 Registry Identity Model · ADR-0152 Registry Addressability Model · ADR-0099 Common Resolution Vocabulary · ADR-0104 Candidate Lifecycle · ADR-0126 Discovery Model · ADR-0096 Freeze/Replay Doctrine · ADR-0144 Preservation Doctrine
**Blocks:** None
**Supersedes:** None (closes RR-03, RC-04, RC-05 and the ED-30 RIA-08/09 resolution residue, without amending settled doctrine; ADR-0099 and ADR-0104 are layered, not amended)
**Origin:** REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-RES-01-COMMISSION-01 (Authority: Tech Lead)
**Ratification:** AD-ADR-RES-01-SUBMISSION-01 — Authority Determination "Registry Resolution Model Submission Review" (Tech Lead, 2026-11-25): disposition ACCEPTED; promoted from candidate CAND-0153. O-RES-1 adopted as standing architecture; RC-04 RESOLVED (canonical regime taxonomy RG-1..RG-5); RC-05 RESOLVED (silent fallback ELIMINATED); RG-2 Clarification adopted (Recorded Rule ≠ Recorded Outcome; incorporated at D-3); Failure Ownership Clarification adopted (earliest-applicable-layer precedence, single classification; incorporated at D-6).

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-RES-01-COMMISSION-01 (Authority: Tech Lead)
- Source Refs:
  - Context Package: `.fugue/work/adr-candidates/CAND-0153-registry-resolution-model-discovery-package.md` (D-RES-1)
  - Analysis Package: `.fugue/work/adr-candidates/CAND-0153-registry-resolution-model-analysis-package.md` (D-RES-2)
  - Fixed inputs: `docs/adr/ADR-0151-registry-identity-model.md` (identity = `{namespace, name, version}`); `docs/adr/ADR-0152-registry-addressability-model.md` (authority designation; locator failure classification; discovery boundary)
  - Ratified doctrine: ADR-0099 (resolution/selection vocabulary); ADR-0104 (NR-2/NR-3 consumption ordering; §11.5 synthesis prohibition); ADR-0126 (candidate construction); ADR-0096 (freeze/replay recordability); ADR-0144 (AF-09 — layered, not amended)
  - Programme doctrine (RA-API:4 / RA-FED:5 closure): INV-2, INV-3, INV-4, DIS-3, DIS-5, DIS-8, FED-1, FED-4, CON-2, TR-LAYER-1, TR-1..TR-4, CMP-2
  - Failure posture: FR-CAN-1 Canonical Failure Registry (FF-1..FF-10); OC-01B (fail closed)
  - Routed residuals: RR-03 (five observed regimes); RC-04 (regime consistency); RC-05 (silent fallback); ED-30 RIA-08/09 contextual-resolution residue — routed by AD-PRR-01-01
  - Disposition: AD-ADR-RES-01-SUBMISSION-01 (`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-ADR-RES-01-SUBMISSION-01.md`)
- Disposition Authority: external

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

Accepted (Ratified) — AD-ADR-RES-01-SUBMISSION-01, 2026-11-25.

This ADR was produced by the commissioned sequence
Discover → Analyse → Draft (ADR-RES-01-COMMISSION-01 §6/§12),
submitted as D-RES-1/D-RES-2/D-RES-3, reviewed and ACCEPTED by
AD-ADR-RES-01-SUBMISSION-01. All ten acceptance criteria
(AC-RES-1..AC-RES-10) were determined SATISFIED. The Authority
adopted O-RES-1 Authority Consultation Under Canonical Regimes as
standing architecture, RESOLVED RC-04 by adopting the canonical
regime taxonomy RG-1..RG-5 (observed implementation variants are
projections against it), and RESOLVED RC-05 by adopting the
recommended determination that silent fallback is ELIMINATED.
Two clarifications were adopted by the ratifying act and are
incorporated at their determinations: the RG-2 Clarification
(Recorded Rule ≠ Recorded Outcome — the rule is authoritative,
the outcome is derived; incorporated at D-3) and the Failure
Ownership Clarification (failures classify at the earliest
applicable layer — Discovery precedes Resolution precedes Trust
precedes Compatibility — and the same condition is never
classified across multiple ownership layers; incorporated at
D-6). Resolution is ESTABLISHED. Identity, addressability and
discovery doctrine are untouched; no implementation is
authorised and no silent migration of RegistryHub overlay
mechanics (ED-33, ADR-RES-02 scope) is authorised by this ADR.

---

# 1. Title

```text
ADR-0153 — Registry Resolution Model

Resolution is authority consultation under a canonical
regime, producing a committed, validated,
enforcement-cleared result — or a loud, typed,
fail-closed failure.
```

---

# 2. Status

```text
Accepted (Ratified) — AD-ADR-RES-01-SUBMISSION-01,
2026-11-25.

Produced by the commissioned sequence
Discover → Analyse → Draft (D-RES-1, D-RES-2,
D-RES-3); reviewed and ACCEPTED; O-RES-1 ADOPTED;
RC-04 RESOLVED; RC-05 RESOLVED (silent fallback
ELIMINATED); RG-2 Clarification ADOPTED; Failure
Ownership Clarification ADOPTED.

Resolution ESTABLISHED. No implementation
authorised. No doctrine reopened. No silent
migration authorised (ADR-RES-02 scope).
```

---

# 3. Context

## 3.1 The Doctrine Position

Adopted doctrine fixes what a registry declaration is and how it is
referenced, located and discovered:

```text
ADR-0151  Identity = {namespace, name, version};
          canonical namespace/name@version;
          declared-tuple stability; loud typed
          failure on dangling references [E-3]
ADR-0152  Four-layer addressability; authority
          designation as locator anchor; identity-first
          URI resolution; locator failures FF-classified,
          typed, fail-closed; Discovery Expression ≠
          Locator [E-3]
ADR-0126  Discovery = Candidate Knowledge Construction;
          results are reference-based candidate sets;
          fail-closed [E-3]
```

What no ratified doctrine fixes is how an identity or locator
becomes a **committed, usable resolution result** — the question this
ADR answers.

## 3.2 The Estate Position

The Chorais estate exhibits five coexisting resolution regimes
(R1 hub, R2 cognition resolver, R3 plugin shorthand, R4 abyss,
R5 envelope) with three distinct "latest" semantics, two negotiation
polarities, and both loud and silent failure postures [E-1/E-3;
RR-03; D-RES-1 §6]. The sharpest instance: the abyss resolves a
never-registered identity by silently fabricating version 1 [E-1;
RR-03 R4].

## 3.3 The Routed Questions

Three questions arrive at this ADR routed and unresolved [E-3/E-5]:

```text
RC-04  Regime consistency — five regimes, three
       "latest" semantics, two polarities (routed by
       registry-reconciliation-06 L80-93)
RC-05  Silent fallback vs loud failure — posture
       undetermined at recording; PRR-01 Stream A
       subsequently recorded that the conflict "must
       resolve in INV-2's favour" (prr-01-findings-v1
       L354-362)
ED-30  RIA-08/09 residue — the formal boundary/handoff
       between resolution layers, and contextual-
       resolution scope (routed by AD-PRR-01-01 §5)
```

## 3.4 The Settled Constraint Frame

The model must hold inside constraints already ratified: identity
tuple fixed; authority designation designates but never grants;
discovery widens candidate sources while resolution cannot widen
authority scope; failures are conditions not records, fail-closed,
typed through the canonical failure registry; trust is layered with
Authority Trust upstream of the exercise chain; compatibility is a
separate declared-policy gate; conformance is semantic, never
syntactic; regime outcomes must be recordable for replay [E-3;
D-RES-2 §2, C-1..C-15].

The RegistryHub precedence-overlay mechanics (ED-33) are explicitly
out of scope: AD-PRR-01-01 §8 requires an explicit authority
reconciliation with no silent migration, commissioned separately as
ADR-RES-02. This ADR sets the model that reconciliation will work
against [E-5].

---

# 4. Problem Statement

```text
What transforms an identity or locator into a committed,
usable resolution result?

Bounded by:
  (a) identity, addressability and discovery are fixed
      doctrine (ADR-0151/0152; ADR-0126);
  (b) resolution is an authority consultation, never an
      authority grant (DIS-3; CRI-1; ADR-0152);
  (c) the five observed regimes must reconcile into one
      canonical taxonomy without inventing new semantics
      (RC-04);
  (d) one doctrine-consistent negotiation polarity must be
      derived, not merely selected (commission RQ-4);
  (e) silent fallback must receive an explicit
      determination posture consistent with INV-2, OC-01B
      and FR-CAN-1 (RC-05; commission RQ-5);
  (f) the ADR-0152 locator failure classification is
      preserved — FF-classified, typed, fail-closed, no
      new classes;
  (g) the AP-M / INV-2 overlay mechanics belong to
      ADR-RES-02, not here.
```

The problem is bounded; every axis has ratified constraints on at
least one side. The one axis bounded only by routing is
contextual-resolution scope; an "implementation-class only" outcome
was carried as a genuine option and evaluated [E-3/E-5; D-RES-2 §1].

---

# 5. Decision Drivers

```text
DD-1  Determinism. Version is identity; any selection
      among identities is recorded, deterministic policy
      — never ambient behaviour (ADR-0151 declared-tuple
      stability) [E-3].
DD-2  Authority consultation. Resolution consults
      authority at source; authority remains local
      (DIS-3; CRI-1) [E-3/E-5].
DD-3  Failure integrity. Failures are conditions, not
      records; fail-closed; typed through FR-CAN-1
      (INV-2; OC-01B) [E-3/E-5].
DD-4  Equivalent understanding. Conformance is semantic:
      two implementations must reach equivalent
      resolution and failure outcomes (CON-2) [E-3].
DD-5  Replay recordability. Outcomes must be recordable;
      replay equality consumes what resolution freezes
      (ADR-0096) [E-3].
DD-6  Layered trust. Authority Trust is established
      upstream of the exercise chain; resolution must
      leave room for it (TR-LAYER-1; TR-4) [E-3/E-5].
DD-7  Separate gates. Regime mechanics never substitute
      for the CMP-2 compatibility gate (CMP-2; CMP-3's
      ADR-0006 semver reaffirmation) [E-3/E-5].
DD-8  Recorded routing direction. PRR-01 and the adopted
      catalogue both signal silent-fallback elimination
      in INV-2's favour — a direction to honour, not a
      disposition to self-grant (K-17; K-10) [E-5].
```

---

# 6. Options Considered

Full evaluation with trade-offs is in D-RES-2; the option set is
restated here as the decision basis [E-3, traceability per item].

## 6.1 Regime Model

```text
O-PT  Per-implementation regimes legitimate (status quo)
O-SR  Single canonical regime (exact only)
O-CR  Canonical regime set with implementation
      projections  ← carried to decision
```

## 6.2 Resolution Responsibility

```text
O-RL  A distinct Resolution Layer performs resolution;
      authority domains, discovery, registry entrypoints
      and selection surfaces contribute  ← carried
O-RD  Authority domain performs resolution
O-RH  Registry entrypoint performs resolution
O-RS  Selection surface performs resolution
```

## 6.3 Silent Fallback Posture

```text
O-QO  Status quo — posture stays undetermined
O-PC  Silent fallback permitted as declared policy
      carve-out
O-EF  Silent fallback eliminated; loud typed failure;
      degradation availability-only  ← carried
```

## 6.4 Resolution Context

```text
O-NC  No architectural resolution context
O-AC  Minimal architectural resolution context  ← carried
```

## 6.5 "Latest" Semantics And Polarity

```text
L-1 consumer-side ordering / L-2 registered-max /
L-3 max-of-available  → superseded by the
    authority-anchored preferred-version semantics
P-min min-based unvalidated negotiation /
P-max max-based semver with major-match failure
      → P-max derived from ratified doctrine
```

---

# 7. Decision

The recommended model, offered for Authority disposition. Each
determination below is a recommendation; the submission review
disposes.

## D-1 Resolution Responsibility (RQ-1)

```text
A distinct Resolution Layer performs resolution.

Resolution = authority consultation producing a
committed, validated, enforcement-cleared result —
or a loud, typed, fail-closed failure.

What contributes, and what does not:
  Authority Domain     contributes authoritative
                       declared state and the recorded
                       regime rule; it is consulted,
                       it does not resolve (CRI-1)
  Discovery Layer      contributes candidate sets;
                       never resolves (ADR-0126)
  Registry Entrypoint  contributes lookup and
                       validation mechanics; is a
                       conforming access surface, not
                       the resolver (estate evidence:
                       the hub performs no expansion)
  Selection Surface    contributes the chosen candidate;
                       resolution consumes selection
                       outcomes (NR-3)
```

[E-3/E-4; D-RES-2 §3.3. Basis: identity-first consultation
(ADR-0152 §10); consumption ordering NR-2/NR-3 (ADR-0104); the
estate's own evidence that expansion lives resolver-side.]

## D-2 Vocabulary Layering (RQ-1, explicit determination posture)

```text
ADR-0099's process-sense Resolution (identity-then-
validate + enforcement) and ADR-0104's stage-sense
Resolution (lifecycle stage consuming selection
outcomes) are layers of one concept, not rivals:

  Stage-sense Resolution is the lifecycle stage that
  applies process-sense Resolution to the selected
  outcome, within the resolution context (D-5), under
  the governing regime (D-3), producing the committed
  result or a typed failure.

Neither ADR is reopened, amended or superseded.
```

[E-3; D-RES-2 §8.]

## D-3 Canonical Regime Taxonomy (RQ-3; RC-04 determination posture)

```text
Five canonical regimes are architectural doctrine:

  RG-1  Exact (version-specific)
        resolution to the identity's declared version;
        no expansion; no selection freedom.

  RG-2  Preferred (latest)
        resolution to the authority's currently-
        preferred version under a recorded, deterministic
        rule. Where the authority holds no recorded rule,
        RG-2 fails closed — it never guesses.

        RG-2 Clarification (AD-ADR-RES-01-SUBMISSION-01
        §11, adopted): Recorded Rule ≠ Recorded Outcome.
        RG-2 requires a recorded RULE that determines how
        the authority-preferred version is selected; an
        authority may not satisfy RG-2 solely by
        publishing a current preferred outcome. The rule
        is authoritative; the outcome is derived. Replay,
        determinism and equivalent-understanding
        conformance depend upon the recorded rule rather
        than a transient outcome.

  RG-3  Bounded
        resolution constrained to a declared range or
        constraint set; deterministic under the bound;
        empty satisfaction → typed failure.

  RG-4  Policy-Constrained
        selection among candidates governed by declared
        policy (CMP-2 vocabulary); policy absence →
        UNKNOWN, fail-closed; this regime never
        substitutes for the compatibility gate.

  RG-5  Federated
        resolution whose authority designation crosses a
        federation boundary; proceeds only after
        Authority Trust (TR-4); cannot widen authority
        scope; outcome must satisfy equivalent
        understanding.

The five observed estate regimes are projections:
  R1 hub          → RG-1, conforming
  R2 cognition    → RG-1 + RG-2, conformance of the
                    ordering to the recorded rule is an
                    implementation conformance question
  R3 plugin       → RG-1 with loud posture, conforming
  R4 abyss        → non-conforming as observed
                    (D-6, D-7)
  R5 envelope     → partially conforming (polarity
                    conforming; fallback chain not)
```

[E-3/E-1; D-RES-2 §3.2 O-CR. This is the recommended RC-04
determination: one taxonomy, three "latest" semantics collapsed,
both polarities reconciled to one posture (D-4).]

## D-4 Version Selection, Polarity, Ambiguity, Absence (RQ-4)

```text
Valid selection:
  V-1  selects an identity in canonical form;
  V-2  applies a recorded, deterministic regime rule;
  V-3  validates the selected candidate against
       authoritative declared state;
  V-4  records the outcome for replay.

"Latest" semantics (one, canonical):
  The authority's recorded-preference outcome,
  evaluated against authoritative declared state.
  Consumer-side availability may constrain whether the
  selected version is exerciseable (availability-only
  degradation, INV-3); it never determines identity.

Negotiation polarity (one, derived):
  Max-based within a compatible major — newer is
  preferred under the recorded regime rule.
  Across majors — loud typed failure.
  Derivation: ADR-0006 semver major-match semantics,
  reaffirmed by CMP-3, already encode that differing
  majors are not silently interchangeable; unvalidated
  min-based negotiation double-tracks the CMP-2 gate
  and defeats equivalent failure outcomes.
  Placement rule: polarity places a candidate into the
  chain; CMP-2 still evaluates compatibility as its own
  gate. Polarity never absorbs compatibility.

Ambiguity:
  If the regime rule leaves more than one candidate,
  the resolution fails — typed, fail-closed. An
  implicit pick is unrecorded selection freedom.
  Failure class: FF-4 where the ambiguity is
  consultation-mechanical; FF-3 where it traces to
  contradicting authority claims.

Version absence:
  RG-1 with version absent   → typed failure (the
                             identity tuple is incomplete)
  RG-2/RG-3 version absent   → valid; the recorded rule
                             is the regime's purpose
  RG-4 version absent        → policy absence → UNKNOWN,
                             fail-closed (CMP-2)
  RG-5                       → inherits the governing
                             local regime plus federation
                             constraints (D-6)
```

[E-3/E-4; D-RES-2 §4. Basis: declared-tuple determinism;
CMP-3/ADR-0006; CMP-2 gate separation; CON-2 equivalent failure
outcomes.]

## D-5 Resolution Context (RQ-2; ED-30 residue determination posture)

```text
A minimal architectural resolution context is adopted
as doctrine. A resolution context comprises exactly:

  RC-a  authority designation (designates, never
        grants — ADR-0152)
  RC-b  the governing regime and a reference to its
        recorded rule
  RC-c  declared policy inputs where RG-4 applies

Everything else about context — representation, threading,
storage, ambient defaults — is implementation-class.

Boundary/handoff (the ED-30 residue, owned):
  Discovery hands a reference-based candidate set.
  Selection hands a chosen candidate.
  Resolution hands a context-bound consultation
  outcome — committed and validated, or typed failure.

Local vs federated:
  Local: designation names a local authority domain;
  consultation is local.
  Federated (RG-5): the designation crosses a federation
  boundary (FED-4); order of operations follows the
  adopted integrated flow — Verify Provenance →
  Authority Trust → regime evaluation → committed
  result. Resolution cannot widen authority scope;
  federation changes which authority is consulted,
  never how much authority the consumer holds.
```

[E-3; D-RES-2 §7. Basis: ADR-0152 designation semantics; TR-4
upstream placement; FED-4/DIS-5; ED-30 RIA-08/09 residue routing.]

## D-6 Failure Semantics (RQ-7)

```text
Failure ownership (no new classes; ADR-0152 locator
failure classification preserved untouched):

  Discovery layer   FF-2  required candidates cannot
                          be obtained
  Resolution layer  FF-4  authority consultation cannot
                          complete — no authoritative
                          state, regime rule yields no
                          candidate, unresolved
                          ambiguity, unreachable
                          consultation
                    FF-3  authority cannot be verified
                          or authority claims contradict
  Trust layer       FF-9  required provenance cannot be
                          obtained (RG-5)
                    FF-10 trust evaluation returns refusal
  Downstream        FF-6  compatibility evaluation
   (not                   returns incompatible (CMP-2)
   resolution's)    FF-7  declared policy refuses
                          federation
                    access / use-trust / governance
                    failures remain INV-2/INV-3 concerns

Discipline: exactly one FF class per failure; typed;
fail-closed; conditions, not records.

Failure Ownership Precedence (AD-ADR-RES-01-
SUBMISSION-01 §15, adopted): Discovery Failure
precedes Resolution Failure, which precedes Trust
Failure, which precedes Compatibility Failure. A
failure SHALL be classified at the earliest
applicable layer, and the same condition SHALL NOT
be classified multiple times across multiple
ownership layers — preserving equivalent failure
outcomes, single failure ownership and cross-
implementation consistency.

Decision rule for ambiguity class:
  trace the cause — consultation-mechanical ambiguity
  is FF-4; authority-contradiction ambiguity is FF-3.
```

[E-3; D-RES-2 §6. Basis: FR-CAN-1; ADR-0152 determination §12;
TR-LAYER-1; CMP-2.]

## D-7 Silent Fallback — RC-05 Determination Posture (RQ-5)

```text
Silent fallback is ELIMINATED from resolution.

Resolution failure is loud, typed, FF-classified,
fail-closed. Degradation is availability-only and
never re-resolves to a different identity.

Per-instance disposition:
  SF-1  abyss default-to-1 for never-registered
        identities      → loud FF-4. Fabricating a
        version for an identity with no registered
        state is synthesis (ADR-0104 §11.5).
  SF-2  supplied version used as-is, unvalidated
                        → validation is mandatory;
        unvalidated resolution is a conformance
        violation.
  SF-3  unvalidated min-based negotiation
                        → D-4 polarity posture; loud
        on major mismatch.
  SF-4  envelope unavailable→default fallback
                        → loud typed failure.
        Substituting another identity's version
        silently is identity replacement without the
        loud tuple-change event that declared-tuple
        stability requires.
  SF-5  envelope default→max-of-available
                        → loud typed failure.
        Availability constrains exercise (INV-3),
        never identity selection.
  SF-6  semver None-vs-max ambient behaviour
                        → D-4 regime-governed absence;
        no ambient convention.

ADR-0144 AF-09 tension, resolved by layering:
  degrade-or-suspend governs availability of preserved
  knowledge at the preservation layer. Resolution
  semantics govern identity consultation. An unavailable
  resolved identity is an availability condition on a
  committed resolution — not a license to re-resolve
  silently to a different identity. The doctrines
  operate on different layers and do not conflict.

Consistency chain: INV-2 (conditions, not records;
fail-closed), OC-01B, FR-CAN-1 typing, ADR-0151 D-4
(loud typed failure, no silent repair), ADR-0104 §11.5
(no synthesis), CON-2 (equivalent failure outcomes).
Every ratified constraint points the same way; no
ratified doctrine points the other way.
```

[E-3/E-1; D-RES-2 §5.2 O-EF. This is the recommended RC-05
determination, honouring the recorded PRR-01 direction
("must resolve in INV-2's favour") without self-adopting it —
the disposition is the Authority's.]

## D-8 Federated Resolution (RQ-8)

```text
RG-5 semantics:
  The authority designation crossing a federation
  boundary is a federation boundary crossing (FED-4).
  Order of operations: Verify Provenance → Authority
  Trust → regime evaluation → committed result
  (the adopted integrated flow, INV-2 preserved).
  Resolution cannot widen authority scope (ADR-0152
  D-D): federation changes which authority is
  consulted, never how much authority the consumer
  holds.
  Outcome requirement: equivalent understanding —
  equivalent regime-rule reading and equivalent
  failure outcomes across implementations (CON-2).
  Failures: FF-9 / FF-10 at the trust layer; FF-3 /
  FF-4 at consultation; per D-6.
```

[E-3; D-RES-2 §7.2.]

## D-9 What This ADR Does Not Decide

```text
- RegistryHub precedence-overlay mechanics (ED-33):
  owned by ADR-RES-02 under AD-PRR-01-01 §8; no silent
  migration. This ADR supplies the model, not the
  reconciliation.
- Discovery evaluation mechanics and query grammar:
  ADR-0126 / ADR-DISC-01.
- Locator grammar and locator failure classification:
  ADR-0152, preserved untouched.
- Any implementation, storage layout or transport:
  none authorised by this ADR.
```

---

# 8. Consequences

## 8.1 Gains

```text
G-1  RC-04 terminates: one canonical regime taxonomy;
     three "latest" semantics collapse to one
     authority-anchored semantics.
G-2  RC-05 terminates with an explicit determination
     posture: silent fallback eliminated; loud typed
     failure; degradation availability-only.
G-3  One negotiation polarity, derived from ratified
     doctrine rather than preference.
G-4  Contextual resolution is owned doctrine; the ED-30
     RIA-08/09 residue closes.
G-5  Equivalent understanding becomes evidenceable across
     Python and Go implementations — every regime
     outcome is a recorded rule application with typed
     failures (CRI-LT-1 SC-4/SC-6 readiness).
G-6  Replay integrity is principled: the resolution
     context is exactly the recordable rule inputs.
G-7  ADR-RES-02 receives a stable model to reconcile the
     RegistryHub overlay against.
```

## 8.2 Costs And Trade-Offs

```text
C-1  Every silent convenience path in the estate becomes
     a migration item; short-term ergonomics regress
     where silent fallback masked missing registrations.
C-2  Authority domains gain a recorded-rule obligation
     for RG-2; absence of a rule is now a typed failure
     — stricter than today's behaviour.
C-3  The canonical regime set is new permanence surface:
     Wave 2 ADRs must stay consistent with it.
C-4  Contextual-resolution doctrine constrains
     implementation context plumbing; ambient defaults
     become non-conforming.
C-5  R4/R5 behaviour change is required for conformance;
     this ADR authorises none of it — the change is
     future implementation work, and the overlay
     mechanics specifically route through ADR-RES-02.
```

## 8.3 Effects On The Wider Architecture

```text
E-1  Preserved: identity, addressability, discovery,
     selection, candidate lifecycle, failure registry,
     trust layering — all untouched.
E-2  Made possible: cross-implementation resolution
     conformance evidence; federated resolution with a
     specifiable cross-boundary payload; principled
     replay records.
E-3  Foreclosed: silent fallback in any resolution slot;
     consumer-availability-determined identity;
     unvalidated negotiation; regime mechanics absorbing
     the compatibility gate.
```

---

# 9. Risks

```text
R-1  Migration pressure. R4/R5 silent paths require
     behaviour change; RegistryHub overlay tests are
     expected to require rework (catalogue inference).
     Mitigation: overlay mechanics belong to ADR-RES-02;
     this ADR authorises no implementation.
R-2  Polarity migration impact on min-based and
     None-vs-max reliance. Envelope major-mismatch
     behaviour is already conforming; the abyss and
     ambient behaviours are not.
R-3  Ambiguity classification drift. The FF-4/FF-3
     decision rule must be drafted precisely or
     classification divergence recurs.
R-4  RG-2 authority obligation. Authorities without a
     recorded preference rule will fail closed where they
     previously silently succeeded — operationally visible
     and intended, but a behaviour change to socialise.
R-5  Gate-erosion misreading. Polarity could be misread
     as absorbing CMP-2; the draft states placement, not
     absorption (D-4).
R-6  Vocabulary-layering misreading. D-2 could be read as
     amending ADR-0099/ADR-0104; it amends neither.
R-7  Evidence residue. No measured (E-2) evidence exists;
     the R2 conformance verdict is analytical, not
     measured — flagged for quality review.
```

---

# 10. Alternatives Rejected

Each rejection is architectural, not preferential; full evaluation
with gains and surrenders is in D-RES-2 [E-3].

```text
O-PT  Per-implementation regimes legitimate (status quo)
      Why not: three "latest" semantics and two polarities
      make equivalent resolution and failure outcomes
      unreachable (CON-2); RC-04 would remain open
      forever; abandons the routing that commissioned
      this ADR.

O-SR  Single canonical regime (exact only)
      Why not: latest/bounded/policy-constrained
      selection is observed, load-bearing estate
      behaviour; forcing it out of doctrine recreates
      RC-04 one layer down as undocumented divergence.

O-RD  Authority domain performs resolution
      Why not: collapses "resolution consults authority"
      into "resolution executes at authority" —
      contradicts the adopted CRI-1 locality position
      and makes resolution a distributed authority
      function against FED-4.

O-RH  Registry entrypoint performs resolution
      Why not: the estate's own evidence locates
      expansion resolver-side, not hub-side; embedding
      regime semantics in an implementation surface
      violates semantic conformance.

O-RS  Selection surface performs resolution
      Why not: violates the ratified consumption
      ordering (selection consumes candidate sets;
      resolution consumes selection outcomes) and the
      ADR-0099 resolution/selection boundary.

O-QO  Silent fallback tolerated; posture undetermined
      Why not: every silent path skips gates or
      fabricates outcomes against INV-2, OC-01B and
      FR-CAN-1; unclassified failures; synthesis in the
      never-registered case; leaves RC-05 open forever.

O-PC  Silent fallback as declared policy carve-out
      Why not: re-imports every rejected behaviour
      behind a policy veneer; gate violations persist at
      exercise time regardless of who declared the skip;
      collides with the synthesis prohibition.

O-NC  No architectural resolution context
      Why not: leaves the ED-30 residue unowned and
      leaves federated resolution unspecifiable — the
      cross-boundary payload (designation, regime rule,
      policy inputs) is already required by the model.

L-1/L-3 consumer-side "latest" semantics
      Why not: outcomes would depend on what the caller
      observes rather than authoritative declared state —
      breaking authority consultation and replay
      recordability, and making equivalent understanding
      unreachable.

P-min min-based unvalidated negotiation
      Why not: contradicts the ratified semver
      major-match vocabulary; double-tracks the CMP-2
      compatibility gate; defeats equivalent failure
      outcomes.
```

---

# 11. Follow-On Considerations

## 11.1 Immediate

```text
F-1  ADR-RES-02 (AP-M / INV-2 reconciliation, ED-33)
     reconciles the RegistryHub precedence-overlay
     against this model. Explicit authority act required;
     no silent migration (AD-PRR-01-01 §8).
F-2  Wave 2 ADRs (ADR-FED-01, ADR-DISC-01,
     ADR-TRUST-01) inherit RG-5, D-5 and D-6 as
     fixed interfaces.
F-3  CRI-LT-1 Stages 1-3 consume resolution conformance
     evidence defined by this model (identity,
     addressability, resolution, trust).
```

## 11.2 Deferred

```text
F-4  Recorded-rule authoring for RG-2 at authority
     domains — implementation-era concern; no rule
     content is adopted here.
F-5  Regime-conformance evidence for R2's ordering
     against the RG-2 rule — implementation conformance
     activity.
F-6  Migration sequencing for SF-1..SF-6 — owned by
     future implementation/alignment activities, gated
     by ADR-RES-02 for overlay mechanics.
```

## 11.3 Acceptance Criteria Self-Assessment

Per ADR-RES-01-COMMISSION-01 §9; final disposition rests with the
Authority.

```text
AC-RES-1   Resolution responsibility defined
           → D-1 (layer performs; surfaces contribute)
           SATISFIED

AC-RES-2   Resolution context defined
           → D-5 (RC-a/RC-b/RC-c; handoff owned)
           SATISFIED

AC-RES-3   Resolution regimes defined
           → D-3 (RG-1..RG-5; projections mapped)
           SATISFIED

AC-RES-4   Version-selection doctrine defined
           → D-4 (V-1..V-4; latest; polarity;
             ambiguity; absence)
           SATISFIED

AC-RES-5   RC-04 dispositioned
           → D-3 + D-4 (explicit determination
             posture: one taxonomy; one latest
             semantics; one derived polarity)
           SATISFIED (posture offered; Authority
           disposes)

AC-RES-6   RC-05 dispositioned
           → D-7 (explicit determination posture:
             silent fallback ELIMINATED; per-instance
             dispositions; AF-09 layering)
           SATISFIED (posture offered; Authority
           disposes)

AC-RES-7   Discovery / Resolution boundary defined
           → D-5 handoff + D-2 layering; discovery
             ends at the candidate set; determinism
             of intent boundary preserved (ADR-0152)
           SATISFIED

AC-RES-8   Federated-resolution model defined
           → D-8 (FED-4 crossing; TR-4 order;
             scope never widens; CON-2 outcome)
           SATISFIED

AC-RES-9   Failure semantics defined
           → D-6 (FF ownership map; no new classes;
             ADR-0152 classification preserved;
             ambiguity decision rule)
           SATISFIED

AC-RES-10  Cross-language neutrality preserved
           → conformance is semantic (D-3 regimes are
             behavioural; D-1 responsibility is
             structural); no language, runtime,
             storage or transport binding anywhere
             in the model
           SATISFIED

Commission §8 constraints honoured:
  identity not redefined (ADR-0151 untouched)
  addressability not redefined (ADR-0152 untouched;
    locator failure classification preserved, D-6)
  discovery not redefined (ADR-0126 untouched)
  no implementation authorised (D-9)
```

---

# 12. Governance Independence Note

This ADR's reasoning stands without Fugue: the problem, options,
derivation and consequences are stated in registry-architecture
terms against ratified ADR doctrine and observed estate behaviour.
Provenance references identify origin only; no argument in §3-§11
depends on them.
