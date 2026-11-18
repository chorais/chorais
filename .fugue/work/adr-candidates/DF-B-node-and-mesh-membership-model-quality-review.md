DF-B
Node And Mesh Membership Model
Quality Review

Mode: Enhanced Membership-Architecture Scrutiny
Reviewer: ADR Quality Review (ECOS-F Architecture Completion Phase)
Date: 2026-11-12
Candidate: .fugue/work/adr-candidates/DF-B-node-and-mesh-membership-model.md
Expected promotion: ADR-0143

═══════════════════════════════════════════════════════════════════

# Verdict Summary

```text
Total Score:        57 / 60
Determination Band: Strong ADR (54–57)

DR-01:              PASS
                    (with one registered exception — RE-1,
                    eliminated upon MF-1 remediation)

D-3 Deep Review:    PASS
D-4 Deep Review:    PASS
D-5 Deep Review:    PASS (with MF-1 attached)
D-9 Deep Review:    PASS (with MF-1 attached)

Critical Findings:  0
Major Findings:     1   (MF-1)
Minor Findings:     3   (MN-1, MN-2, MN-3)

REVIEW RESULT:      CONDITIONAL PASS

                    The candidate's architecture survives enhanced
                    scrutiny in full. One evidence defect — an
                    unratified advertisement state reference —
                    requires remediation before readiness
                    determination.

Promotion           Return To Remediation (MF-1 mandatory;
Recommendation:     MN-1…MN-3 optional, authorised for
                    incorporation in the same pass)
```

The CONDITIONAL PASS is issued under the commission's verdict rules:
the score (57) and all four deep reviews sit in passing territory, but
one unresolved Major Finding exists. No Critical Finding is present.

═══════════════════════════════════════════════════════════════════

# Inputs Consumed

```text
DF-B Node And Mesh Membership Model (candidate, read in full)

Stage 5 Commission — DF-B (authorising act; rubric source)

Ratified corpus, focused verification against:
  ADR-0115  Knowledge Ontology and Stewardship Foundations
  ADR-0124  Governance Stewardship Model
  ADR-0129  Distributed Discovery Model
  ADR-0130  Federated Discovery Exchange Model
  ADR-0132  Mesh Re-Evaluation Model
  ADR-0133  Visibility Model
  ADR-0134  Federation Trust and Governance Alignment Model
  ADR-0135  Bridge Lattice Pattern
  ADR-0136  Knowledge Lifecycle and Storage Tiering
  ADR-0137  Preservation, Snapshot, Backup and Recovery
  ADR-0138  Operational Governance and Knowledge Health
  ADR-0140  Canonical Lattice Object Schema
  ADR-0141  Governance Framework Implementation Form
  ADR-0142  Distributed Fabric Foundations

ADR Register Sources (register rows; F10-OQ labels verified)

Implementation Feasibility Assessment (post-ADR-0138)

F:10 distributed-fabric-model.md — strictly as unratified
  shared understanding, consumed by reference
```

Citation verification performed against the corpus included: ADR-0142
D-9 routing text (F10-OQ2/OQ7 → DF-B, verified verbatim at lines
1010–1019), ADR-0142 FF-B boundary note and state set (lines 914–965 —
the ratified advertisement state set is exactly Active or Withdrawn),
ADR-0142 MN-3 wording (the mesh-admission trigger is membership
doctrine routed to DF-B, lines 529–535), ADR-0134 Determination 12
DF-B read-only contract (lines 1078–1082, verified verbatim), ADR-0135
Determination 12 DF-B read-only contract (lines 1210–1215, verified
verbatim, including "membership never implies exchange rights
(F:11.23)"), ADR-0129 partition input (dynamic partitions following
capability advertisement and availability), ADR-0132 closed trigger
set with the Node Reconnection trigger and the O-3 monitoring item
consuming DF-B membership and lease semantics, and the register's
F10-OQ1/OQ2/OQ7/OQ8 labels (all matching the candidate's usage).

═══════════════════════════════════════════════════════════════════

# DR-01 — Decision Reproducibility

```text
Result: PASS (with one registered exception)
```

A competent architect can reconstruct D-1 through D-11 from the
candidate, the ratified corpus and the cited evidence. The reasoning
chains are complete: every determination names its owning commission
question, its cited ratified anchors, and its verified negations. The
two routed resolutions (F10-OQ2, F10-OQ7) are reconstructable against
ADR-0142 D-9's recorded ownership and justifications. The FF-C grant
is reconstructable against ADR-0140's Inventory Closed By Derivation
rule with the candidate's load-bearing-history argument. The
composition determinations reconstruct verbatim against the two
Determination 12 successor contracts.

**Registered exception RE-1 (MF-1).** The advertisement posture
ratified for the Dormant state cites an "Inactive" advertisement
state. That state does not exist in FF-B's ratified state set
(Active or Withdrawn, ADR-0142 lines 943–947) and cannot be
reconstructed from the corpus. The defect is confined to three
occurrences (candidate lines 481, 854, 1216); the surrounding
semantics are fully reconstructable, and the correction is
mechanical. The exception is eliminated upon MF-1 remediation, at
which point DR-01 is unqualified PASS.

═══════════════════════════════════════════════════════════════════

# RQ-01 through RQ-11 Findings

## RQ-01 — Commission Execution

```text
PASS
```

CQ-01 through CQ-11 are answered 1:1 by D-1 through D-11, each with a
grade line. CQ-04 and CQ-05 carry their routed resolutions explicitly.
AB-01 through AB-06 are honoured: no ratified record is redefined
(MF-1 is a candidate-internal wording defect, not a ratified
redefinition — see the finding); no governance, trust, contract or
knowledge authority is created; no placement, topology, identity-
provider, network or transport doctrine is authored; no technology is
selected; the four commissioned membership negations are structurally
preserved; no concern is silently closed and no venue is created (the
routing ledger reconciles — see RQ-10).

## RQ-02 — Membership Identity Integrity (D-1)

```text
PASS
```

Identity, Membership, Participation and Authority remain distinct
concepts with explicit definitions and a verified-negations table
covering all commissioned boundaries plus Membership ≠ Health. The
load-bearing distinction — standing versus live exercise — is stated
structurally and consumed consistently by D-2, D-3 and D-9. Identity
issuance remains correctly deferred (F10-OQ1/F10-FC8).

## RQ-03 — Lifecycle Integrity (D-2)

```text
PASS
```

The closed seven-state set is justified against the registered
lifecycle material; bootstrap is correctly placed as pre-membership;
planned and unplanned transitions are distinguished with the
reconciliation-before-resumption obligation; "silence is not
retirement" is explicit; responsibilities belong to the mesh with the
assignment policy routed to DF-C. Lifecycle ≠ membership rights is
ratified. MN-2 (below) attaches to this determination's Unreachable
journaling wording.

## RQ-04 — Membership Semantics Integrity (D-3) — DEEP REVIEW

```text
D-3: PASS
```

Checklist results:

```text
D3-E1  Membership standing independently justified      SUPPORTED
        (estate-participation boundary, FF-C referent,
        distinct from participation and advertisement)
D3-E2  Non-membership independently justified           SUPPORTED
        (exhaustive three-clause enumeration; no other
        exit path; fail-closed join)
D3-E3  Participation independently justified            SUPPORTED
        (four-clause conjunction; explicitly partial and
        interruptible without membership change)
D3-E4  Identity / Membership / Participation /          INTACT
        Capability Advertisement four-way distinction
D3-E5  Lease expiry does not terminate membership       SUPPORTED
        (explicit; marked Unreachable instead)
D3-E6  Counterfactual — what breaks if lease expiry     ANSWERED
        terminates standing?                             (AR-4; see
                                                         ARQ-02)
D3-E7  Membership ≠ Advertisement structurally          PRESERVED
        preserved (distinct structures; member may
        withdraw all capabilities and retain standing)
D3-E8  Counterfactual — could FF-B carry membership     ANSWERED
        instead?                                         (Option B /
                                                         AR-1 / AR-5;
                                                         see ARQ-07
                                                         context)
D3-E9  Mesh admission trigger legitimately discharges   SUPPORTED
        ADR-0142 MN-3 (the routed event is defined; the
        actor condition is the membership contribution;
        admissibility/acceptance split consumed
        unchanged; verified against ADR-0142 lines
        529–535)
D3-E10 Membership ≠ Visibility remains true             SUPPORTED
        (contribution set, never the visibility
        determination; absence is safe consumed
        unchanged)
D3-E11 Membership ≠ Authority remains true              SUPPORTED
D3-E12 Membership ≠ Trust remains true                  SUPPORTED
```

The admission-trigger definition is the determination's strongest
element: it discharges the MN-3 route at exactly the routed grade —
the invariant-from-admission was ADR-0142's; the admission event is
this record's; neither is redefined.

## RQ-05 — Discovery Integrity (D-4) — DEEP REVIEW

```text
D-4: PASS
```

Checklist results:

```text
D4-E1  F10-OQ2 genuinely owned by DF-B                  SUPPORTED
        (ADR-0142 D-9 routing verified verbatim)
D4-E2  F10-OQ2 genuinely resolved                       SUPPORTED
        (mode set + per-mode semantics + invariants +
        operational-selection posture; the open
        question's "preferred mechanism" is answered at
        doctrine level: selection is operational)
D4-E3  Four discovery modes justified                   SUPPORTED
        (each mapped to the registered example set;
        architectural semantics per mode)
D4-E4  Counterfactual — why exactly four?               ANSWERED
        (the set covers infrastructure-anchored,
        peer-anchored and estate-anchored location plus
        composition; an open set would leave discovery
        to implementer invention; closure requires
        amendment)
D4-E5  Registry-Anchored creates no registry authority, SUPPORTED
        no registry membership, no registry governance
        (locator-function framing; F10-OQ1/F10-FC8
        deferred; no registry artefact class, D-9)
D4-E6  Introducer-Mediated creates no introducer        SUPPORTED
        authority (rendezvous point, not gatekeeper;
        standing arises only through the ratified join)
D4-E7  Federation-Carried creates no exchange rights,   SUPPORTED
        no membership rights (locates estates, not
        members; ADR-0135 consumed verbatim)
D4-E8  Discovery confers nothing                        SUPPORTED
D4-E9  Fail-closed discovery justified                  SUPPORTED
        (ADR-0126 discipline consumed at the discovery
        boundary)
D4-E10 No registry artefact created indirectly          SUPPORTED
D4-E11 Mode selection remains operational               SUPPORTED
        (invariant/mechanics split consumed)
```

The resolution is legitimate: the register's own F10-OQ2 text
enumerates exactly these mechanisms, and the candidate generalises
them into architectural families rather than selecting one — the
correct doctrine-level answer to "which mechanism is preferred."

## RQ-06 — Sleep-State Integrity (D-5) — DEEP REVIEW

```text
D-5: PASS (with MF-1 attached — correction required)
```

Checklist results:

```text
D5-E1  F10-OQ7 genuinely owned by DF-B                  SUPPORTED
D5-E2  F10-OQ7 genuinely resolved                       SUPPORTED
        (behaviour-grade state doctrine with explicit
        preserves/pauses/never-do sets)
D5-E3  Sleep distinguished from Dormant / Unreachable / SUPPORTED
        Retired (planned reduced activity vs planned
        quiescence vs unplanned loss vs terminal)
D5-E4  Counterfactual — could Dormant simply be         ANSWERED
        Sleeping?                                        (no: Sleeping
                                                         may hold lease
                                                         and Active
                                                         advertisement
                                                         at reduced
                                                         activity;
                                                         Dormant
                                                         withdraws both
                                                         and is
                                                         non-
                                                         participating;
                                                         see ARQ-06)
D5-E5  Pause-is-not-cancel justified                    SUPPORTED
        (ADR-0132 trigger set not extended; deferred
        work executes on wake under unchanged doctrine)
D5-E6  Counterfactual — what breaks if paused means     ANSWERED
        cancelled?                                       (re-evaluation
                                                         obligations
                                                         silently
                                                         lapse in edge
                                                         deployments;
                                                         contradicts
                                                         ADR-0132's
                                                         closed trigger
                                                         discipline and
                                                         ADR-0142 R-8)
D5-E7  Only retirement terminates membership            SUPPORTED
D5-E8  Sleep creates no semantic change                 SUPPORTED
D5-E9  Sleep creates no trust change                    SUPPORTED
D5-E10 Sleep creates no visibility change               SUPPORTED
D5-E11 Sleep creates no placement policy                SUPPORTED
        (reduction/resumption policies DF-C's and
        operational, D-11)
D5-E12 Mesh sleep composes correctly with ADR-0142      SUPPORTED
        (Topology Change Principle invariance set
        consumed unchanged)
```

**MF-1 attaches here**: the Dormant posture is stated as
"advertisement Inactive or Withdrawn" (candidate lines 854, and 481 in
D-2, and 1216 in D-9). "Inactive" is not a state of the ratified
advertisement record. The determination's architecture is sound; the
state reference is not. See the finding for the required correction.

## RQ-07 — Governance / Trust / Bridge Composition (D-6/D-7/D-8)

```text
PASS
```

D-6: membership grants no authority and no governance role; membership
records are fabric participation records, not governance acts
(consistent with ADR-0142's MN-2 posture and ADR-0141's records-never-
confer-authority doctrine); destructive membership operations remain
governance-bound per ADR-0138; F10-OQ8 preserved.

D-7: the intra-fabric scope distinction is the correct structural
guarantee — trust relations exist between fabrics per ADR-0134, so no
node-level trust relation exists for membership state to proxy. The
ADR-0134 Determination 12 contract is honoured verbatim (verified
against the ratified text at lines 1078–1082): membership changes are
candidate Reassessed-event evidence, one-way, never a posture change
of their own motion. Not Derived From Observation Alone is consumed
unchanged.

D-8: one membership model per fabric instance; no bridge-specific
membership semantics; the ADR-0135 Determination 12 contract is
honoured verbatim (verified at lines 1210–1215) including membership
never implies exchange rights (F:11.23); the four lifecycle stages
compose without extension.

No membership authority, trust or exchange-right acquisition exists in
any of the three determinations.

## RQ-08 — Contract Architecture Integrity (D-9) — DEEP REVIEW

```text
D-9: PASS (with MF-1 attached — correction required)
```

Checklist results:

```text
D9-E1  FF-C authorised                                  SUPPORTED
        (granted by this record under ADR-0140's
        Inventory Closed By Derivation rule — the same
        mechanism ADR-0142 used for FF-A/FF-B, accepted
        at its disposition)
D9-E2  FF-C genuinely derivable                         SUPPORTED
        (responsibility table at architecture grade with
        schema detail flowing to the Canonical Contract
        Register per ADR-0140's post-ratification
        obligation)
D9-E3  FF-C genuinely required                          SUPPORTED
D9-E4  Counterfactual — what ratified dependency fails  ANSWERED
        if FF-C does not exist?                          (three: the
                                                         ADR-0134/
                                                         0135 D-12
                                                         evidence
                                                         contracts
                                                         lose their
                                                         durable
                                                         citable
                                                         referent;
                                                         ADR-0129's
                                                         availability
                                                         conjunction
                                                         half has no
                                                         ratified
                                                         surface; the
                                                         MN-3 admission
                                                         actor condition
                                                         has no
                                                         checkable
                                                         standing.
                                                         See ARQ-08)
D9-E5  FF-C distinct from FF-B                          SUPPORTED
        (estate standing vs capability declaration;
        reference, not embedding)
D9-E6  Counterfactual — could FF-B have carried         ANSWERED
        membership instead?                              (no: FF-B's
                                                         ratified two-
                                                         state set
                                                         cannot carry
                                                         the membership
                                                         state set
                                                         without
                                                         redefinition
                                                         prohibited by
                                                         AB-01; Option
                                                         B / AR-1 /
                                                         AR-5)
D9-E7  Contract-grade justification supported           SUPPORTED
        (load-bearing-history criterion; ADR-0136's
        governance-default rule explicitly not operative
        — correctly, since membership records are fabric
        participation records per D-6)
D9-E8  Lease exclusion supported                        SUPPORTED
        (availability is present-state, not history;
        trust evidence consumes membership records, not
        lease logs; no ratified semantic depends on
        lease history as load-bearing)
D9-E9  Advertisement lifecycle correctly discharged     SUPPORTED
        (the exact mechanics ADR-0142 D-8's boundary
        note deferred; FF-B structure/granularity/state
        set consumed unchanged — except for MF-1 below)
D9-E10 Exactly one new record class                     SUPPORTED
D9-E11 No hidden classes created                        SUPPORTED
        (discovery, sleep-state, bridge, lease, identity-
        issuance classes each explicitly excluded with
        reasons)
D9-E12 ADR-0140 remains sole contract authority         SUPPORTED
        (validation layering consumed; conformance ≠
        authorised)
```

**MF-1 attaches here**: the lifecycle paragraph cites "Inactive or
Withdrawn during Dormant" (candidate line 1216) — an unratified
advertisement state, contradicting the same paragraph's correct claim
that "FF-B's structure, granularity rule and state set are consumed
unchanged."

## RQ-09 — Implementation Neutrality (D-10)

```text
PASS
```

No protocol, transport, platform, runtime, consensus, failure-detector
or identity-provider selection exists. The invariant/mechanics split
is consumed and correctly extended to membership mechanics; the
detection families are ratified as families with their realisation
left to implementation; bootstrap identity establishment composes with
the deferred issuance venue.

## RQ-10 — Successor Integrity (D-11)

```text
PASS
```

The routing ledger reconciles exactly:

```text
  Resolved by this record     2   (F10-OQ2, F10-OQ7 — both under
                                   the ownership ADR-0142 D-9
                                   routed; verified verbatim)
  Routed by this record       0   (no new routes; no venue created)
  Preserved deferred         28   (F10-OQ1, F10-OQ8, F7-FC1/4/5/6,
                                   F10-FC1…FC11, F9-FC10 terminating
                                   at DF-C per ADR-0129, F11-OQ2,
                                   F12-OQ1, F12-OQ4, DA-FC1,
                                   CAND-0144-NQ1, F6-OQ1, F4-OQ4,
                                   F4-FC4, F5-FC8, F7-OQ1 remainder —
                                   each at its owning record's
                                   disposition, no new owner created)
```

No silent closure exists. DF-C is bounded as successor consumer with
an explicit may-not-redefine list; no successor is commissioned or
implied. Register obligations are enumerated (F-1/F-2/D-11) and are
correctly left to the Register Reconciliation Act.

## RQ-11 — Promotion Readiness

```text
PASS (conditional on MF-1 closure)
```

Promotion as-drafted would create one contract ambiguity: an
implementer consuming D-2/D-5/D-9 would believe the advertisement
record possesses an Inactive state, producing exactly the state-model
drift the candidate's own R-3 identifies. With MF-1 remediated, no
membership, authority, trust, contract or distributed ambiguity
remains: the state sets are closed and cross-consistent, the
composition contracts are honoured verbatim, and the routing ledger
reconciles.

═══════════════════════════════════════════════════════════════════

# Adversarial Review Answers

## ARQ-01 — Strongest case that Membership and Participation remain insufficiently separated?

The strongest case: for the dominant state (Operating), membership and
full participation co-vary, so an implementation could collapse the
two and pass every stated test; the participating conjunction's first
clause is itself state-defined, making the distinction partially
circular.

The case fails. The distinction is proven by the states where they
diverge: a Dormant or Unreachable node retains standing while
non-participating; a member may withdraw every capability and remain a
member (D-3); lease expiry never ends standing (D-3). The conjunction
is explicitly partial and interruptible. Separation is structural, not
nominal.

## ARQ-02 — Strongest case that lease expiry should terminate standing?

The strongest case: operational hygiene — without expiry-termination,
the fabric accumulates ghost members indefinitely, and the evidence
contracts speak of "leaving members," suggesting departure should be
detectable automatically.

The case fails. Transient network failure is not standing loss (AR-4);
the reconciliation-before-resumption obligation requires standing to
persist through interruption; termination remains available through
recorded retirement under operational policy, with destructive
outcomes governance-bound per ADR-0138; and ADR-0129's partition
doctrine needs an availability input, not a membership-termination
input — presence-state and standing are different questions. Silent
termination would destroy the durable referent the Determination 12
contracts require.

## ARQ-03 — Strongest case against the four discovery modes?

The strongest case: the mode set is a generalisation of F:10's example
list, so its closure is induction from examples rather than deduction
from principles; a self-organising mechanism (gossip, DHT-style peer
location) is not obviously any of the three anchored families.

The case fails on inspection: any peer serving as first contact for a
joining node is an introducer in the architectural sense — the mode
semantics are defined by function (what locates the mesh), not
mechanism. The residual risk is recorded (R-7, mode fragmentation) and
closure-by-amendment is the correct discipline for a genuinely new
architecture. The reviewer notes the closure is a judgement call, but
a defensible one, and the alternative (an open set) is worse.

## ARQ-04 — Strongest case that Registry-Anchored Discovery creates authority?

The strongest case: a surface that "holds where the mesh may be
found" is operationally a gatekeeper — whoever operates it can
withhold, poison or de-rank locator records, and RegistryHub is an
ecosystem peer with its own governance; architectural denial of
authority does not bind an operator.

The case fails as a finding against this record. The candidate creates
no registry artefact class (D-9), defers the RegistryHub ownership
question unchanged (F10-OQ1/F10-FC8), defines the registry surface as
a locator function, and binds discovery confers nothing with fail-
closed semantics. Operational concentration risk is honestly recorded
(R-7). The authority an operator might acquire would be an operational
and venue concern owned by the deferred F10-OQ1/F10-FC8 territory —
not created here.

## ARQ-05 — Strongest case that Sleep remains under-specified?

The strongest case: the Sleeping posture is stated disjunctively — a
sleeping node "may hold its lease and advertisement while reducing
background activity, or may reduce its participation posture" —
leaving the sleeping node's own participation contribution ambiguous;
operational parameters (timers, thresholds) are deferred; the
replication-reduction policy is DF-C's.

The case mostly fails: behaviour grade was the commissioned grade; the
disjunctive posture is resolved by the participating conjunction (a
sleeping node participates only if reachable with advertisement Active
and lease held — D-3 supplies the missing determinism); parameters are
implementation per D-10. The reviewer records the disjunction as a
deliberate posture latitude, not a gap. The genuine residual
under-specification near sleep is the Dormant-wake / ADR-0132 trigger
composition — recorded as MN-1.

## ARQ-06 — Strongest case that Dormancy is redundant?

The strongest case: Dormant behaves like long-horizon Sleeping — both
retain membership and knowledge and both return to Operating without a
new join; one state with a duration parameter would carry the same
semantics.

The case fails. The states differ in participation-bearing outcomes:
a Sleeping node may hold its lease and Active advertisement and serve
at reduced posture (it can still participate); a Dormant node has
withdrawn both and cannot participate at all. Collapsing them would
either force dormancy to keep resources allocated (defeating its
purpose) or force sleep to lose its service posture. Two states is the
minimum faithful model.

## ARQ-07 — Strongest case that FF-C is invented rather than derived?

The strongest case: membership standing could be synthesised from
existing ratified surfaces — advertisement state plus lease presence
plus operational logs — with the evidence contracts citing operational
events; a dedicated record class is a design convenience, not a
derivation.

The case fails on three ratified dependencies. First, ADR-0134/0135
Determination 12 require membership changes to be citable evidence —
operational logs are not contract-grade referents and the candidate
correctly excludes lease logs from that role (AR-7). Second, ADR-0136
D-4's policy-state discipline requires state changes to be recorded as
new recorded acts — a state with no record cannot change as a recorded
act. Third, the MN-3 admission trigger's actor condition ("a
participating member node") requires standing to be checkable against
a durable surface. FF-C is the minimal derivable structure that makes
all three ratified dependencies operative. Derived, not invented.

## ARQ-08 — Would ADR-0129 operate without FF-C?

No — not at its ratified grade. ADR-0129's partitions follow
capability advertisement AND availability; advertisement is ratified
(FF-B), but the availability half has no ratified surface without the
membership model. Distributed partition formation would rest on an
unratified concept — exactly the half-ratified-input condition the
candidate's Context identifies. The single-node degenerate case would
still operate, but the distributed doctrine the record ratified would
not be exercisable in ratified terms. FF-C (or an equivalent ratified
availability surface) is load-bearing for ADR-0129.

## ARQ-09 — Did DF-B solve placement indirectly?

No. The strongest case for leakage — D-2's responsibilities-move
principle, sleep's replication reduction, retirement's responsibility
transfer — touches every placement-adjacent concept, but each
touchpoint is individually bounded in D-11: the belonging/movement
principle is F:10.24 ratified by citation and carried by the register
digest; the assignment, reassignment, hydration, caching, replication
and reduction policies are explicitly DF-C's and operational. F10-OQ3
through OQ6 remain routed to DF-C unchanged. The reviewer finds no
placement policy authored, including implicitly.

## ARQ-10 — What concern remains most under-specified?

Two candidates, both recorded as minor findings rather than gaps in
doctrine: (1) whether waking from Dormancy constitutes an ADR-0132
Node Reconnection trigger event — ADR-0132's O-3 monitoring item
explicitly watches this composition and D-5 does not state it (MN-1);
(2) how the Unreachable transition is journalled on the membership
record given D-2's "requires no recorded act to enter" against
ADR-0136 D-4's recorded-acts discipline (MN-2). The largest genuinely
deferred dependency remains identity issuance (F10-OQ1/F10-FC8), which
is owned, preserved and correctly composed-with rather than
under-specified.

═══════════════════════════════════════════════════════════════════

# Anti-Pattern Register

All fifteen commissioned patterns were checked against the full
candidate text:

```text
Membership As Authority            NOT PRESENT (D-1 negations; D-6)
Membership As Trust                NOT PRESENT (D-7 scope distinction)
Membership As Governance           NOT PRESENT (D-6 participation-
                                     record posture)
Membership As Visibility           NOT PRESENT (D-3 contribution-set
                                     boundary; absence is safe)
Membership As Placement            NOT PRESENT (D-11 individual bounds)
Participation As Ownership         NOT PRESENT (Authoritative Knowledge
                                     Model consumed unchanged; recovery
                                     restores capability)
Capability Advertisement           NOT PRESENT (D-3 distinct structures;
  Becoming Membership                Option B rejected)
Topology Becoming Membership       NOT PRESENT (estate relationship,
                                     not topology position; D-8)
Contract Authority Duplication     NOT PRESENT (one class; ADR-0140 sole
                                     authority; D9-E12)
Silent Concern Closure             NOT PRESENT (ledger reconciles:
                                     2 resolved under existing grants,
                                     0 routed, 28 preserved)
Membership As Capability           NOT PRESENT (D-3)
Registry Becoming Authority        NOT PRESENT (D-4 locator framing;
                                     F10-OQ1 deferred)
Sleep Becoming Semantics           NOT PRESENT (D-5 never-alters set)
Lease Becoming Authority           NOT PRESENT (indicator, never
                                     health, never authority)
Participation Becoming Ownership   NOT PRESENT (D-1, D-2)
```

Note: MF-1 is an evidence-attribution defect, not an anti-pattern
instance — no pattern above is present.

═══════════════════════════════════════════════════════════════════

# Scoring

```text
Q-01  Commission Execution             5  CQ-01…CQ-11 answered 1:1;
                                          AB-01…AB-06 honoured
Q-02  Decision Reproducibility         4  RE-1 — the Inactive state
                                          reference is not corpus-
                                          reconstructable (MF-1)
Q-03  Membership Identity Integrity    5  four-concept model with
                                          verified negations
Q-04  Lifecycle Integrity              5  closed seven-state set,
                                          disciplines, mesh-owned
                                          responsibilities
Q-05  Membership Semantics Integrity   5  D-3 deep review PASS, all 12
                                          checklist items supported
Q-06  Discovery Integrity              5  D-4 deep review PASS; F10-OQ2
                                          genuinely resolved
Q-07  Composition Integrity            5  both D-12 contracts honoured
                                          verbatim (verified against
                                          ratified text)
Q-08  Contract Architecture Integrity  4  FF-C derivation strong; MF-1
                                          sits in the D-9 lifecycle
                                          paragraph
Q-09  Boundary Preservation            5  all commissioned membership
                                          negations structurally
                                          preserved
Q-10  Implementation Neutrality        5  no selection of any kind;
                                          invariant/mechanics split
                                          extended correctly
Q-11  Successor Integrity              5  ledger reconciles 2/0/28;
                                          DF-C bounded, uncommissioned
Q-12  Evidence Quality                 4  citation discipline otherwise
                                          comprehensive; MF-1 is an
                                          unratified reference

TOTAL: 57 / 60
BAND:  Strong ADR (54–57)
```

═══════════════════════════════════════════════════════════════════

# Findings

## MF-1 — Unratified Advertisement State "Inactive" (MAJOR)

```text
Status:     MAJOR FINDING
Category:   Unsupported membership semantics
```

**Location.** Candidate line 481 (D-2, Dormant state:
"advertisement Inactive or Withdrawn"), line 854 (D-5, Dormancy:
"lease withdrawn and advertisement Inactive or Withdrawn"), line 1216
(D-9, advertisement lifecycle: "Inactive or Withdrawn during
Dormant").

**Reason.** The Capability Advertisement Record's ratified state set is
exactly Active or Withdrawn (ADR-0142 FF-B responsibility table,
verified at lines 943–947). "Inactive" is not a ratified advertisement
state; no corpus record defines one; F:10 is unratified and cannot
supply it. The references therefore assert an unratified state as
ratified membership semantics, and D-9 simultaneously (and correctly)
claims that "FF-B's structure, granularity rule and state set are
consumed unchanged" — an internal contradiction. If promoted, this
creates exactly the state-model drift the candidate's own R-3
identifies: implementers would believe FF-B carries a third state,
and membership/advertisement state families diverge.

**Why Major, not Critical.** No contract class is created, no ratified
record is amended, and no authority or boundary is affected — the
defect is a state reference inside the candidate, correctable without
architectural change. It is squarely "unsupported membership
semantics" in the commission's Major list.

**Improvement path.** Remove "Inactive" from all three occurrences and
state the Dormant posture using the ratified state set: during
Dormancy the advertisement is Withdrawn (a withdrawal event per FF-B's
never-empty rule), and wake re-activates it through a new recorded act
under the ratified lifecycle — which D-5's own wake semantics already
describe. Alternatively, where a reduced-availability-but-present
posture is intended (the Sleeping case), express it as an operational
posture of an Active advertisement rather than an advertisement state.
No architectural change is required; the semantics work with the
ratified two-state set.

## MN-1 — Dormant-Wake And The ADR-0132 Node Reconnection Trigger (MINOR)

**Location.** D-5 (Dormancy, wake semantics); ADR-0132's closed
trigger set includes Node Reconnection, with disposition monitoring
item O-3 recording that the Node Reconnection trigger consumes DF-B
membership and lease semantics.

**Reason.** D-5 ratifies wake as re-participation under the lifecycle
but does not state whether waking from Dormancy constitutes a Node
Reconnection re-evaluation trigger event. An implementer must guess;
ADR-0132's monitoring item anticipated exactly this composition.

**Improvement path.** Add one sentence to D-5: wake from Dormancy is
re-participation under this lifecycle; whether it fires the Node
Reconnection trigger is determined by ADR-0132's trigger doctrine
consumed unchanged, and this record extends the trigger set in neither
direction. No semantic change required.

## MN-2 — Unreachable Transition Journaling (MINOR)

**Location.** D-2 transition discipline ("Unplanned transitions …
require no recorded act to enter — unreachability is observed, not
declared") read against D-9 (membership state changes "recorded as new
recorded acts, never silent replacement," per ADR-0136 D-4).

**Reason.** The two statements are reconcilable but unresolved on
their face: if entering Unreachable requires no recorded act, an
implementer may read the membership record's state field as mutating
silently — the exact practice ADR-0136 D-4 prohibits.

**Improvement path.** Clarify in D-2 or D-9 that the observation of
loss of contact is itself recorded on the membership record as an
observed-state entry (the observation is the recorded act; no
declaration by the node is required) — preserving both the
observed-not-declared discipline and the never-silent-replacement
discipline.

## MN-3 — Bootstrap Registry-Access Dependency (MINOR)

**Location.** D-2 (bootstrap dependency list includes "registry
access," from the F:10.15 bootstrap material).

**Reason.** No registry venue is ratified (F10-OQ1/F10-FC8 deferred);
D-10 explains operational provisioning for identity establishment but
does not address the registry-access dependency generally. A reader
may infer a ratified registry requirement.

**Improvement path.** One sentence in D-2 or D-10: the bootstrap
registry-access dependency composes with the deferred F10-OQ1/F10-FC8
venue and is operationally provisioned until that venue exists, in the
same posture as identity establishment.

═══════════════════════════════════════════════════════════════════

# Assessments

## Strength Assessment

The candidate is architecturally strong. Its principal strengths:

- The four-concept model (D-1) with verified negations is the correct
  load-bearing foundation, and every later determination composes
  against it consistently.
- The routed resolutions are genuine: F10-OQ2 is answered at doctrine
  level (mode set + invariants + operational selection) rather than by
  technology selection; F10-OQ7 is answered at behaviour grade with
  the pause-not-cancel discipline that forecloses the highest-risk
  invention.
- Both Determination 12 successor contracts (ADR-0134, ADR-0135) are
  honoured verbatim — verified against the ratified text, not the
  candidate's summary of it.
- FF-C is derived, not invented: three ratified dependencies are named
  and the minimal class that satisfies them is granted under the
  correct ADR-0140 mechanism, with the lease explicitly and correctly
  excluded from contract grade.
- The admission trigger discharges ADR-0142 MN-3 at exactly the routed
  grade.
- The routing ledger reconciles exactly (2 resolved under existing
  grants, 0 new routes, 28 preserved) with no silent closure, no
  ownership reassignment and no venue creation.
- The anti-pattern evaluation is substantive, not ceremonial — each
  entry cites the determinations that structurally foreclose it.

## Evidence Assessment

Citation discipline is comprehensive: fifteen-plus ratified sources
with per-determination anchoring; the two Determination 12 contracts,
the FF-B state set, the MN-3 route, the ADR-0132 trigger posture and
all F10-OQ labels were independently verified against the corpus and
match. F:10 is consistently consumed as unratified material with
ratification-by-citation framing carried in the Status section and
per-finding grade lines. The single evidence defect is MF-1: one
unratified state reference in three locations, contradicting an
otherwise correct unchanged-consumption claim.

## Risk Assessment

The candidate's own risk register (R-1…R-7) is honest and complete;
the reviewer adds nothing beyond the findings. The residual risks
worth authority attention are: R-7's cross-estate discovery
interoperability posture (correctly recorded as agreed-fabric-contracts
territory, F-8) and the deferred identity-issuance dependency
(F10-OQ1/F10-FC8), whose eventual venue must reconcile operational
identity practices — already recorded in F-7. Neither blocks
promotion.

## Missing Alternatives Assessment

The four considered options are genuine and the nine rejected
alternatives are substantive (not strawmen). Two further postures were
checked for and deliberately absent without loss: (1) hybrid
lease-and-roster membership — a composition of rejected Options A and
C that inherits C's defects; (2) consensus-based membership (membership
by quorum agreement) — rejected implicitly by the lease doctrine's
citation ratification and by implementation neutrality (no consensus
technology may be selected, D-10). Neither omission weakens the
options analysis.

## Reproducibility Assessment

DR-01 PASS with registered exception RE-1 (MF-1). All determinations
except the Inactive state reference reconstruct from the candidate
plus corpus alone. The exception is mechanical to eliminate.

═══════════════════════════════════════════════════════════════════

# Improvement Recommendations Summary

```text
MF-1  (mandatory)  Remove the unratified "Inactive" advertisement
                   state from D-2/D-5/D-9; state the Dormant posture
                   in terms of the ratified Active/Withdrawn state
                   set. Lines 481, 854, 1216.

MN-1  (optional)   One-sentence Dormant-wake / ADR-0132 Node
                   Reconnection trigger composition note in D-5.

MN-2  (optional)   One-sentence Unreachable-observation journaling
                   clarification reconciling D-2 with ADR-0136 D-4.

MN-3  (optional)   One-sentence bootstrap registry-access dependency
                   note composing with the deferred F10-OQ1/F10-FC8
                   venue.
```

All three minor findings are one-sentence clarifications carrying no
architectural change and are suitable for incorporation during MF-1
remediation or at promotion, at the Authority's direction.

═══════════════════════════════════════════════════════════════════

# Review Record

```text
DF-B
Node And Mesh Membership Model

QUALITY REVIEW COMPLETE

57 / 60 — Strong ADR
DR-01 PASS (one registered exception)
CONDITIONAL PASS

0 Critical findings
1 Major finding   (MF-1 — unratified advertisement state reference)
3 Minor findings  (MN-1, MN-2, MN-3)

D-3 PASS — D-4 PASS — D-5 PASS (with MF-1) — D-9 PASS (with MF-1)

All fifteen anti-patterns absent.
Routing ledger reconciles: 2 resolved / 0 routed / 28 preserved.

Recommended authority action:
  Targeted remediation of MF-1 (mandatory) with optional
  incorporation of MN-1…MN-3, then Readiness Determination
  under a separate authority act.

The reviewer does not determine readiness, accept, reject, promote
or modify the candidate. Authority remains external.
```
