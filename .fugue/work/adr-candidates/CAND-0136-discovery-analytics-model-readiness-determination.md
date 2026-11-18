# CAND-0136 Readiness Determination — Discovery Analytics Model

**Candidate:** CAND-0136 — Discovery Analytics Model
(`.fugue/work/adr-candidates/CAND-0136-discovery-analytics-model.md`)
**Determination date:** 2026-11-12
**Determining role:** Readiness Authority Review (ECOS-F method)
**Path used:** Path A — quality only. **No DECOR Assessment Present.**
**Commissioning basis:** CAND-0136 Readiness Determination Commission
(authority act, 2026-11-12) under the serial commissioning process
established by Register Reconciliation Act 2026-01, exercised through
ADR-0129 and ADR-0130.

## Inputs Consumed

```text
Candidate             .fugue/work/adr-candidates/
                      CAND-0136-discovery-analytics-model.md
                      (read in full; Determinations 1–10, 11-section
                      canonical structure; F9-FC5 claimed, owned and
                      resolved; Analytics Observation Record and
                      Aggregate Observation Record classes; V-A…V-D
                      aggregate visibility rules; DA-FC1 recorded;
                      register divergence recorded)

Quality Review        .fugue/work/adr-candidates/
                      CAND-0136-discovery-analytics-model-quality-review.md
                      (48/50 PASS — Strong ADR; DR-01 PASS; no
                      anti-pattern instances AP-01…AP-10; no Critical
                      findings; no Major findings; two Minor findings
                      F-1 and F-2, both remediable at authoring and
                      both remediated author-side with the remediation
                      record appended to the sidecar; no outstanding
                      remediation; Observations O-1…O-3 recorded;
                      effective recommendation READY)

Remediation Record    appended to the quality sidecar (2026-11-11):
                      F-1 V-A…V-4 shorthand declared at first use in
                      the Determination 8 re-identification discussion
                      (denotes jointly the four aggregate disciplines
                      V-A…V-D herein and ADR-0128's four delivery-time
                      visibility rules V-1…V-4); F-2 capability-
                      granularity alternative recorded in the
                      Determination 1 capability-identity paragraph
                      (four separate capabilities rejected — one
                      identity, one source model, one visibility
                      posture, one governance posture). Both verified
                      as landed in the candidate text during this
                      review

Register Reconciliation
                      Register Reconciliation Act 2026-01 (ECOS-F
                      Architecture Authority) — CAND-0136 recorded in
                      the Discovery architecture track (READY,
                      projected ADR-0131); former Group DF entry
                      "Placement Policy Framework" displaced to DF-C
                      as an uncommissioned Recommissioned Concern;
                      attached F10-OQ items (F10-OQ4, F10-OQ5)
                      returned Unassigned (Determination 4); cluster
                      reassigned to Discovery (Determination 6);
                      dependency graph reconciled — the historical
                      Group DF chain superseded, the former CAND-0135
                      ↔ CAND-0136 placement interplay displaced to
                      DF-B/DF-C and tracked independently (ECOS-F-03
                      notes 4 and 8)

Ratified baseline     docs/adr/ADR-0115 … ADR-0130 (consumed by
                      reference; ADR-0129 Distributed Discovery Model
                      and ADR-0130 Federated Discovery Exchange Model
                      treated as ratified doctrine per the
                      commissioning direction; boundary paragraphs of
                      ADR-0126/0127/0128 spot-verified against the
                      candidate's consumption claims, per quality-
                      review Observations)

Source references     F:9 (discovery-model.md — F9-FC5 verbatim,
                      Deferred; F:9.5 traversal; F:9.10 provenance;
                      F:9.7 understanding) and F:12 (operational-
                      model.md — F:12.12 knowledge-health metrics;
                      F:12.13 operational governance and AI-assisted
                      lifecycle actions; F:12 remains unratified
                      corpus consumed by reference)
```

## Readiness Findings

### RD-01 Architectural Integrity

The candidate preserves every consumed doctrine without redefinition:
ADR-0115 through ADR-0130. Verified in particular against the
boundary-preservation record (Determination 10) and the determination
text:

```text
Discovery Identity     analytics occupies no pipeline position; the
                       canonical pipeline is consumed canonical,
                       non-reorderable and monotonic; Discovery =
                       Candidate Knowledge Construction unchanged
Context Identity       immutable states, four-mode decay taxonomy,
                       weighting boundary and snapshot Visibility
                       Classes consumed unchanged; analytics never
                       mutates context or reconstructs lineage
Ranking Identity       Ranking = Ordering Discipline Over Candidate
                       Sets unchanged; the nine read-only surfaces and
                       no-tenth-surface rule consumed unchanged; the
                       feedback prohibition (Determination 5) bars
                       every analytics pathway into weighting,
                       admissibility and strategy definition
Visibility Identity    visibility authority remains ADR-0124 /
                       CAND-0139; analytics consumes visibility and
                       never defines or relaxes it; analytics records
                       fail closed exactly as their sources do
Governance Identity    Governance = Authority Fabric unchanged;
                       analytics exercises none of the four instruments
                       and holds none of the six authority classes
Knowledge Identity     analytics records are never Assertions and
                       never participate in knowledge (ADR-0116)
Collection Identity    aggregate observation records are never
                       collections and never populate collections
                       (ADR-0125)
```

Observational-only discipline verified throughout: analytics is
ratified as a **capability** — not an artefact class, policy, execution
construct or pipeline stage — and the read-only posture is enforced at
every layer (sources, telemetry, analysis, aggregation, governance
participation). No boundary breach and no architectural contradiction
was found.

**Result: PASS**

### RD-02 Concern Closure

F9-FC5 (Discovery Telemetry / Activation Analysis / Traversal Analytics
/ Knowledge Heatmaps) is explicitly claimed, owned and resolved —
Determination 10 records the claim with class, scope and the standing
rule that no successor may reopen the analytics identity, source,
visibility or governance boundaries without amending this record or the
owning ADRs. The unowned status recorded at ADR-0126 (deferred without
an owner), re-confirmed at ADR-0127 and ADR-0128, is removed by this
record. All four F9-FC5 disciplines are ratified as analytic
disciplines within the single Discovery Analytics capability
(Determinations 3, 4, 8). No unresolved portion of F9-FC5 remains; no
ownership gap is left behind.

**Result: PASS**

### RD-03 Analytics Identity Correctness

The record class is correctly established at architectural grade:

```text
Analytics Observation Record    derived record describing observed
                                discovery-layer behaviour
Aggregate Observation Record    derived observational record composed
                                from observation records, honouring the
                                visibility of its sources (V-A…V-D)
```

The negative space is complete and verified — an analytics record is
neither Knowledge nor an Assertion (ADR-0116), not a Discovery Result
(candidate sets are pipeline outputs; analytics records describe their
behaviour), not a Ranking Input (no tenth surface), not a Governance
Instrument (no instrument exercised), not Understanding (analytics
never interprets), and not an artefact-like object of any canonical
class (Registry definition, Engram, Collection — Determination 8
prohibited products). Identity, purpose, scope, ownership and
responsibilities are established at architectural grade and suitable
for downstream consumption.

**Result: PASS**

### RD-04 Source Discipline

Observation origin, source anchoring and record surface discipline are
preserved. Every analytics observation must resolve to a ratified
record surface — one of the five ADR-0126 provenance classes, ADR-0127
context lineage, or ADR-0128 notification lineage and lifecycle
records — and an observation with no ratified source surface is not
recorded (Determination 2). Analytics invents no new source surfaces,
reaches into no unrecorded state, and never requires discovery
behaviour to record anything it does not already record. The
exclusions are architecturally justified and boundary-preserving:
assertion content, interpretation internals, governance deliberation,
live weighting internals and private live ranking values are all
barred.

No-Tenth-Surface compliance verified: Determination 5's feedback
prohibition bars analytics-derived aggregates as ranking inputs,
admissibility inputs, strategy-definition inputs or automatic retuning
without an explicit ADR-0126 amendment (the F-4 path). No New Discovery
Input Rule compliance verified: analytics adds interpretation of
already-recorded surfaces, never collection of new ones; the pipeline
is never gated, sampled, shaped or deferred.

**Result: PASS**

### RD-05 Visibility and Aggregation

The composite visibility discipline is coherent and corpus-consistent:

```text
V-A   aggregates composed only from observations the aggregating
      context is visibility-permitted to hold
V-B   divergent visibility fails closed — contributions not permitted
      to a consumer are excluded from that consumer's view, never
      summarised into it
V-C   re-identification through aggregation prohibited — an aggregate
      must not expose what none of its permitted sources exposes
V-D   aggregate visibility never wider than the intersection of source
      visibilities, evaluated at consumption time
```

The F-1 remediation declares the shorthand at first use: V-A…V-D
(herein) jointly with ADR-0128's V-1…V-4 delivery-time rules form the
composite fail-closed visibility discipline, treating composition
itself as a visibility event. Aggregate visibility is fail-closed,
re-identification is prevented at the composition layer, and evaluation
is consumption-time (V-D) — consistent with ADR-0128's
never-cached delivery-time evaluation doctrine and with ADR-0124's
Visibility authority. No rule widens what visibility permits.

**Result: PASS**

### RD-06 Governance and Authority Safety

Analytics produces no decisions, no authority, no permissions and no
governance outcomes: it exercises none of the four governing
instruments, holds none of the six authority classes, and never
determines acceptance, trust or authority (Determination 9).
Recommendation-like behaviour is bounded: AI-assisted analytics may
recommend and may act only where explicitly authorised (F:12.13
posture consumed by reference), recommendations are observational
outputs triggering nothing by themselves, and the operational
authorisation gates are CAND-0145's — the only recommendation-shaped
concern is explicitly routed, not absorbed.

DA-FC1 (analytics-informed configuration feedback) is recorded Deferred
with explicit owner (the ECOS-F Architecture Authority at register
reconciliation), an explicit claiming requirement for any consuming
ADR, and the F-4 amendment path for any ranking-surface consequence;
the feedback prohibition stands without exception until claimed. No
leakage into current doctrine. Carried observation: the venue is
assigned at the next register reconciliation (quality-review O-1) —
non-blocking, but the venue should be assigned promptly so the concern
does not linger without a destination.

**Result: PASS**

### RD-07 Operational Boundary Verification

F:12.12 and F:12.13 are consumed by reference only — F:12 remains
unratified corpus and is never ratified or redefined herein. The
boundary is explicit at three points: Determination 9's operational
boundary paragraph, Determination 8's prohibited aggregation products
(no vitality score, decay candidate or archival recommendation), and
Determination 10's CAND-0145 boundary contract. Knowledge Health,
vitality scores, lifecycle management and AI-assisted governance are
outside this ADR's ownership and remain CAND-0145 territory; where
both disciplines read the same ratified surfaces, the records remain
distinct and neither redefines the other.

**Result: PASS**

### RD-08 Quality Gate

Quality review outcome: **48/50 PASS** (Strong ADR); **DR-01 PASS**; no
anti-pattern instances AP-01…AP-10; no Critical findings; no Major
findings; two Minor findings:

```text
F-1  Notation remediation          declared V-A…V-4 shorthand at first
                                   use — verified landed at the
                                   Determination 8 close
F-2  Capability-granularity        recorded alternative and rejection
     remediation                   in the Determination 1 capability-
                                   identity paragraph — verified landed
```

No unresolved matter remains; no outstanding remediation; Observations
O-1…O-3 recorded as non-blocking.

**Result: PASS**

### RD-09 Successor Sufficiency

Contract-grade obligations are established for:

```text
CAND-0144    consumes subscription and notification volume analytics
             as observational records (the O-3 authority flag
             acknowledged consumed-by-reference; CAND-0144 owns rates,
             quotas and load controls); the fail-closed visibility
             discipline bounds every operational posture
CAND-0145    boundary record — knowledge-health metrics, vitality
             scoring, archival recommendation and AI authorisation
             gates are operational governance authored by CAND-0145
             under F:12.12–12.13; neither discipline redefines the other
Future Analytics Consumers
             consume observation records through the ratified
             visibility model, fail-closed; no consumer may convert an
             observation record into a governance input, ranking input,
             knowledge artefact or collection; consumers claiming new
             analytics disciplines inherit Determinations 1, 2, 8 and 9
             unchanged
```

O-3, DA-FC1, the knowledge-health boundaries and the operational
consumption boundaries are all explicit and unambiguous. Successors may
author without reopening analytics identity, source, visibility or
governance semantics.

**Result: PASS**

### RD-10 Register Integrity and Promotion Suitability

Register Reconciliation Act 2026-01 verified complete for this
candidate across all five drift classes:

```text
ECOS-F-01    CAND-0136 recorded in the Discovery family — Authored,
             reviewed, remediated, READY, projected corpus number
             ADR-0131; former Group DF entry displaced to DF-C
             (Placement Policy Framework) as an uncommissioned
             Recommissioned Concern; F10-OQ4 and F10-OQ5 returned
             Unassigned (Determination 4)
ECOS-F-02    Discovery family assignment recorded (Determination 6)
ECOS-F-03    dependency graph reconciled — CAND-0136 consumes
             ADR-0126/0127/0128 and blocks future analytics consumers;
             the historical Group DF chain superseded; the former
             CAND-0135 ↔ CAND-0136 placement interplay displaced to
             DF-B/DF-C and tracked independently (Determination 5,
             notes 4 and 8); the quality-review O-2 dependency
             re-pointing obligation is thereby discharged
ECOS-F-04    serial commissioning recorded; wave authoring retired
```

The quality-review O-2 observation (dependencies on the old placement
entry) is verified resolved by the Act's dependency-graph
reconciliation. One register-label note is recorded for the
disposition: the candidate's Determination 10 routed-venue labels
("CAND-0135 (Node and Mesh Membership)", "CAND-0134 (Distributed
Fabric Foundations)") predate the Act and the subsequent ratifications
— under the Act and the ratified corpus, the cross-lattice analytics
remainder routes to the Federated Discovery Exchange concern
(CAND-0135 as re-titled, ratified as **ADR-0130**) and the
durability/persistence successors, and distributed analytics execution
routes to the Distributed Discovery concern (CAND-0134 as re-titled,
ratified as **ADR-0129**). This is register-level label drift
discharged by the Act — non-blocking, with no architectural content
change implied; the mapping shall be recorded at disposition.

Promotion suitability: **ADR-0131 is the next free corpus identifier**
(ADR-0130 is the highest ratified; no ADR-0131 exists in `docs/adr/`);
no numbering conflict exists. Category C criteria are met:
architecture sound, quality passed, readiness passed, dependencies
satisfied, no blocking findings.

**Result: SUITABLE**

## Readiness Summary

```text
Architectural Integrity          PASS
Concern Closure (F9-FC5)         PASS
Analytics Identity Correctness   PASS
Source Discipline                PASS
Visibility And Aggregation       PASS
Governance And Authority Safety  PASS
Operational Boundary             PASS
Quality Gate                     PASS
Successor Sufficiency            PASS
Register Integrity               PASS
Promotion Suitability            SUITABLE
```

The candidate demonstrates architectural completeness, quality
sufficiency, corpus consistency and disposition readiness. No Critical
findings remain. No Major findings remain. No outstanding remediation
remains. No register reconciliation dependency remains.

## Determination

**READINESS STATUS: READY.**

The candidate is hereby advanced to the next lifecycle stage —
**Authority Disposition** — and may now be considered for ratification
and promotion as **ADR-0131 — Discovery Analytics Model**, subject to
external authority and the established corpus-numbering policy. On
ratification, F9-FC5 is removed from the deferred-concern register and
established as ratified corpus doctrine.

Carried observations for the disposition and successor commissions
(non-blocking): O-1 — DA-FC1's venue shall be assigned promptly at the
next register reconciliation so the deferred concern does not linger
without a destination; O-3 — any future revision of Determination 4
should cite both F:9.13 and ADR-0127 for the governance-gated physical
pruning qualifier; the Determination 10 routed-venue label mapping
(ADR-0129 / ADR-0130 identities) shall be recorded at disposition; and
ADR-0130's NQ4 (cross-lattice exchange-record telemetry, deferred
unowned) is now claimable against this ADR's ratified analytics model
by a future exchange-analytics successor.

Readiness determination is complete. Authority disposition remains the
next stage's responsibility.
