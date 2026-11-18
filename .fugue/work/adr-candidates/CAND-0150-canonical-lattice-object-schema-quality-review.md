# CAND-0150 Quality Review — Canonical Lattice Object Schema

**Candidate reviewed:** CAND-0150 — Canonical Lattice Object Schema
**Review date:** 2026-11-12
**Review stage:** Quality Review (Architecture Completion Phase, Stage 2)
**Target promotion identifier:** ADR-0140
**Reviewing authority act:** CAND-0150 Quality Review Commission (ECOS-F Architecture Authority, 2026-11-12)

---

## Inputs Consumed

Per the adr-quality dual-input requirement (AS-T1-D3 §3), and per established
ECOS-F practice whereby the authorising commission and register extraction
package fulfil the analysis-package role:

```text
CAND-0150 — Canonical Lattice Object Schema
    .fugue/work/adr-candidates/CAND-0150-canonical-lattice-object-schema.md

Analysis-package role:
    ECOS-F Stage 2 Commission — Canonical Lattice Object Schema
        (commission questions CQ-01…CQ-11, boundaries AB-01…AB-06,
        anti-pattern set)
    ECOS-F Architecture Authority Directive — Post-ADR-0138
        Architecture Completion Phase
    Register extraction package ECOS-F-01…ECOS-F-05
    ECOS-F Lattice Implementation Feasibility Report (post-ADR-0138)
```

Ratified corpus verified against during review (targeted re-verification of
every derivation citation, not relied on from the candidate's own claims):

```text
docs/adr/ADR-0115 … docs/adr/ADR-0139 (all 25 ratified records)
```

Spot-verification performed this review (greps against promoted text):

```text
ADR-0117  — Fact Status ladder ratified (values fixed at ADR-0115 F1-D5;
            semantics Determination 2)                    confirmed
ADR-0118  — Determination 8 = Lifecycle, Acceptance and
            Relationship Acceptance State incl. the normative
            responsibility-table structure ratification    confirmed
ADR-0121  — Determination 7 = Lens Versioning and Lifecycle,
            six-state lifecycle, immutable versions        confirmed
ADR-0125  — Determination 6 = Collection Structure         confirmed
ADR-0126  — five provenance classes; discovery records     confirmed
ADR-0130  — exchange boundary records (XB-1…XB-6, exchange
            requests, denial records, filter trails);
            Non-Goals EXCLUDE knowledge exchange modes and
            agreement artefacts (F:11 / CAND-0139 lineage)  confirmed —
                                                            defect found
ADR-0133  — Non-Goals exclude exchange agreements and
            agreement artefact classes; routed-venue label
            mapping recorded; F11-OQ2 jointly open          confirmed —
                                                            defect found
ADR-0134  — five-level directed trust taxonomy ratified
            (None, Limited, Moderate, Strong, Equivalent,
            Determination 2); Alignment Levels 0–3; closed
            five-event Trust Event taxonomy                 confirmed
ADR-0136  — six lifecycle states, five tiers, three record
            grades, Determination 4 review outcomes         confirmed
ADR-0137  — Snapshot Manifest, six snapshot layers, recovery
            outcomes, drift observations, retention
            enforcement, verification gates                 confirmed
ADR-0138  — four operation classes; health records as
            derived material                                confirmed
ADR-0139  — Determination 3 six-responsibility aggregate
            structure; Determination 10 successor contract
            naming CAND-0150                                confirmed
```

---

## DR-01 Decision Reproducibility Test

**Question:** could a competent architect, using only the candidate and its
cited evidence, reconstruct the same decisions?

**Result: PASS** — with one registered exception.

The eleven determinations are reconstructable from the candidate plus cited
evidence: every contract source is a named ratified responsibility table or
determination; the derivation rule (Determination 2 D2-1) makes every
inventory admission citable; the enumeration split (Determination 6) cites
an owning ADR for every closed set; the YAML posture, migration rules and
Chord boundary are reasoned from the commission, the authority directive and
the consumed shared understanding.

**The exception** is the Determination 6 entry "Exchange Modes — the five
ratified exchange modes (ADR-0130)": the cited record does not support the
claim (see Major Finding F-1). That single entry is not reconstructable from
its cited evidence. It does not spread to any other determination, and its
remediation is mechanical; DR-01 therefore remains PASS with the exception
prominently registered rather than FAIL.

---

## Criterion Scores (Q-01…Q-10)

### Q-01 Problem Clarity — 5 / 5

The Problem Statement is precise and bounded: the corpus ratifies what
Lattice objects mean but never what they are contractually; the eight
question blocks map exactly to the commission scope. Importance is
demonstrated, not asserted — the feasibility assessment is cited as the
source of the named schema gap, with the concrete failure list (fixtures,
validation, import/export, migration, schema generation, Chord targets).
No solution-looking-for-problem pattern.

### Q-02 Context Sufficiency — 5 / 5

A maintainer five years out can reconstruct the decision: the Context
section states the semantic corpus, the contract gap, the feasibility
finding and the authority directive's model chain; the provenance block
cites every consumed ADR with the specific determinations used; the
commission label note and numbering lineage preserve institutional memory
that would otherwise be oral.

### Q-03 Alternatives Assessment — 5 / 5

Five genuine strategic alternatives (OC-1 schema-as-semantic-authority,
OC-2 deference to implementation, OC-3 platform fusion, OC-4 permanent
format commitment, OC-5 selected) plus six mechanism-level rejections
(AR-1…AR-6). Each rejection carries an architectural reason, not a
preference. OC-2 and AR-2 are distinct (strategic deferment vs
serialisation deferment) and neither is a strawman — each names the real
cost that drove the decision.

### Q-04 Decision Justification — 4 / 5

The reasoning chains are evidence-backed and followable: derivation from
ratified responsibility tables, the authority separation of validation, the
Registry Owns Meaning precedence, the replaceability mechanics. Deduction:
the Determination 6 Exchange Modes entry asserts ratified closure citing
ADR-0130, whose Non-Goals explicitly exclude that scope — the justification
chain is broken at that point (Major Finding F-1). No other chain shows a
gap.

### Q-05 Consequence Awareness — 5 / 5

Benefits (6), Costs (5), Trade-offs (3) and Risks (6, each with a
mitigation) are all present and substantive. The costs are honest —
maintenance coupling, the Contract Register obligation, YAML authoring
discipline, the amendment path per new class, type-vocabulary imprecision —
and the trade-offs state what is surrendered for what is gained (T-1
extensibility for integrity; T-2 neutrality of practice vs determinism of
interchange; T-3 validation convenience vs authority separation).

### Q-06 Architectural Soundness — 4 / 5

The core architecture is strong: a closed-by-derivation inventory, a
nine-element contract model allocated across three layers, a typed
reference discipline composing ADR-0118/0120/0139 doctrines verbatim, a
four-layer validation separation, and structural replaceability. An
experienced architect would accept the model. Deduction: one enumeration
entry (F-1) claims authority the corpus does not grant — a soundness defect
in Determination 6, confined to one line and mechanically remediable.

### Q-07 Evidence Quality — 4 / 5

Evidence is comprehensive and correctly classified: 25 ratified ADRs cited
at determination grade, register sources, the feasibility report, and three
shared-understanding Chord sources explicitly marked unratified and
consumed by reference. Deduction: one evidence misattribution — the
Exchange Modes entry cites ADR-0130 for a closure ADR-0130 excludes
(AP-08 instance, registered). All other spot-checked citations verified
accurate against promoted text.

### Q-08 Future Maintainability — 5 / 5

The derivation rule (D2-1) is an inspectable drift detector; S-4 routes
every required contract change to amendment rather than local forking;
R-1…R-6 name the drift risks and their mitigations; the Anti-Pattern
Verification block and the standing-items record (S-5, F-7) make the
boundary state explicit for future reviewers.

### Q-09 Traceability — 4 / 5

Every inventory class traces to an owning ADR and determination; every
closed enumeration traces to its closing record; every open enumeration
traces to the registry doctrine. Deduction: the Exchange Modes entry breaks
its trace (cited source does not contain the claim). The commission label
drift and working-label lineage are traced explicitly — good practice.

### Q-10 Governance Independence — 5 / 5

The decision stands on architecture alone: the derivation rule, authority
separation and replaceability mechanics would remain correct if every
process artefact disappeared. Fugue references are confined to provenance
and disposition-authority lines and never appear as justification.

**Total Score: 46 / 50**

```text
Q-01  5      Q-06  4
Q-02  5      Q-07  4
Q-03  5      Q-08  5
Q-04  4      Q-09  4
Q-05  5      Q-10  5
              Total 46 / 50
```

---

## Determination Band

```text
50            Exceptional
48–49         Strong ADR
45–47         Pass
40–44         Conditional Pass
<40           Fail
```

**Selected: Pass (46 / 50)**

One Major finding is registered (F-1). Per the commission scoring rules,
two or more Major findings would cap the band at Conditional Pass; a single
Major does not cap the band but must be remediated before disposition.

---

## Commission Review Objectives (RQ-01…RQ-11)

### RQ-01 Commission Execution — PASS

CQ-01…CQ-11 are answered by Determinations 1–11 in order, each with an
explicit determination and a named corpus source. No commissioned concern
is omitted. AB-01 (no semantic redefinition) honoured — every contract
cites its owning ADR at structure grade. AB-02 (no technology selection)
honoured — the technology scan is clean; the only language/format mentions
are the AB-06 prohibition restatements. AB-03/AB-04 (Meaning ≠
Representation, Schema ≠ Serialisation) preserved structurally (D-1
negations, Y-2, M-2). AB-05 (no platform/API/storage architecture) honoured
— Non-Goals enumerate these with owners. AB-06 (no mandated dependency on
Chord/Python/Go/JSON/YAML) honoured — YAML is a replaceable posture (Y-1,
M-5), Chord is not required (C-2).

### RQ-02 Schema Authority Integrity — PASS

Determination 1 fixes the schema as contract architecture subordinate to
every semantic ADR, composes with ADR-0115 definitional ownership, and
carries the five explicit negations (not semantic, governance, storage, API
or runtime authority). The divergence rule resolves every
schema-vs-owning-record conflict to the owning record. Semantic ADRs remain
authoritative throughout.

### RQ-03 Artefact Inventory Integrity — PASS

The closed-by-derivation rule (D2-1: a class is contracted iff its owning
ADR grants artefact or record status with a normative structure) is coherent
and correctly applied: every F-A…F-E class verified against its owning ADR
this review. The exclusion block is correct and important — Reasoning Goal
and Understanding Strategy are correctly excluded (field-level schemas
routed and unratified per ADR-0123 Status), and Chord artefacts, Personas/
Scenas, DF concepts and platform artefacts are correctly excluded with
owners. The commission's special-attention exclusions are all present.

### RQ-04 Contract Element Model Integrity — PASS

The nine elements are allocated across Architecture/Schema/Implementation
with no implementation ownership silently absorbed: physical encoding,
storage mapping, runtime enforcement and wire representation are
implementation-layer; the Architecture layer retains identity semantics,
reference discipline, invariants, validation layering and enumeration
authority. The abstract type vocabulary is minimal and semantic-neutral,
with the honest residual recorded (C-5: per-field precision defers to the
Contract Register).

### RQ-05 Identity And Reference Discipline — PASS

IR-1…IR-8 compose the ratified doctrines correctly: fabric-scoped
relationship identity (ADR-0118 D-1), references never embeddings
(ADR-0118 D-2, ADR-0120 D-8, ADR-0139 D-3), canonical records always win
(ADR-0139 D-6, ADR-0136 recovery-state doctrine), reference integrity as a
structural check that never repairs meaning. Serialisation never mints
identity (IR-7) closes the loop with Determination 7.

### RQ-06 Validation Authority Integrity — PASS

The four-layer separation is explicit, with the boundary consequence
stated: a conformant object is not thereby governed, accepted, trusted,
visible, ranked or authoritative; a defective object is a record defect,
never a semantic finding; schema validation failure triggers no repair,
re-derivation or re-classification. Schema ≠ Governance is structural.
The composition with the ADR-0126 fail-closed pipeline adds no new stage.

### RQ-07 Enumeration Authority Integrity — PASS WITH ONE MAJOR FINDING

Seventeen of the eighteen closed sets verified correct against promoted
text this review (Fact Status ladder incl. the corrected ratification
lineage; lifecycle states; storage tiers; record grades; provenance
classes; relationship lifecycle per ADR-0118 D-8; lens composition modes,
governance fields and six-state lifecycle; reconstructability classes;
provenance states; determinism profiles; trust levels; alignment levels
0–3; trust event taxonomy; bridge ownership postures; operation classes;
visibility classes; review outcomes). Open enumerations correctly resolve
to Registry Owns Meaning.

**The Exchange Modes entry is the defect** — see Major Finding F-1.

### RQ-08 YAML And Serialisation Boundaries — PASS

YAML is ratified strictly as the current posture (Y-1) across exactly the
four commission roles; Schema ≠ Serialisation is structural (Y-2); the
mapping profile prohibits semantic-load constructs (Y-3); replaceability
is mechanical, not aspirational (M-1…M-5), with format adoption routed to
amendment of the posture only. Migration compatibility for JSON, binary,
protocol and future wire formats is guaranteed as consumption, none
ratified, none required.

### RQ-09 Chord Boundary Integrity — PASS

The declaration boundary is fixed as the reference model with C-1…C-5:
Chord not required (C-2), a Chord-less estate architecturally complete
(C-3), one-way contract-level direction (C-3), F4-FC4 and F5-FC8 left
exactly where their sources leave them (C-4), and the optional CAND-0116
positioned as a future consumer without overlap (C-5). No Chord
representation is resolved, re-owned or closed.

### RQ-10 Contract Register And Successor Discipline — PASS

CAND-0149 and DF-A/B/C are fixed as consumers (S-1, S-2) with the
redefinition prohibition (S-4) routing changes to amendment. The Canonical
Contract Register is correctly bounded as a derived artefact with no
authority beyond the record and divergence resolving to the record. The
second feasibility assessment is a consumer (S-3).

### RQ-11 Architecture Completion Phase Impact — PASS

The feasibility assessment's named canonical-object-contract gap is closed
at the architecture level: fixtures (T-1…T-6), validation (Determination
5), import/export (Y-7), migration (Determination 9), schema generation
(Determination 3) and Chord targets (Determination 8) now each have an
explicit architectural basis. The field-level Contract Register is honestly
deferred as the named post-ratification obligation (F-4) rather than
overclaimed as complete.

---

## Anti-Pattern Review

### Commissioned anti-pattern set (Stage 2 Commission) — independently verified

```text
Schema As Semantic Authority        NOT FOUND — D-1 negations; derivation
                                    rule admits no unratified content
Schema As Governance Authority      NOT FOUND — Determination 5 separation
YAML As Permanent Commitment        NOT FOUND — Y-1, M-5; adoption of any
                                    successor format is a posture amendment
Schema As Storage Model             NOT FOUND — storage mapping is
                                    implementation-layer
Schema As API Model                 NOT FOUND — no endpoints or transports
Schema As Runtime Model             NOT FOUND — runtime is implementation-layer
Chord Dependency Creation           NOT FOUND — C-2, C-3
Implementation Technology Selection NOT FOUND — technology scan clean;
                                    only AB-06 prohibition restatements
Object Contract Re-definition       NOT FOUND — all contract sources
                                    consumed verbatim at structure grade
Representation Becoming Meaning     NOT FOUND — Y-3, M-4; Registry Owns
                                    Meaning precedence absolute
```

### AS-T1-D3 anti-pattern catalogue (AP-01…AP-10)

```text
AP-01 Solution Looking For Problem      NOT FOUND
AP-02 Single Option ADR                 NOT FOUND — 5 OCs, 6 ARs, genuine
AP-03 No Trade-Off Analysis             NOT FOUND
AP-04 Benefits Only                     NOT FOUND
AP-05 Appeal To Authority               NOT FOUND — ratified-corpus citation
                                        is the commissioned evidence
                                        discipline, and reasoning chains
                                        show why, not only who
AP-06 Architectural Vagueness           NOT FOUND — IR/Y/M/T rules are
                                        actionable and testable
AP-07 No Consequence Analysis           NOT FOUND
AP-08 Missing Evidence                  FOUND — one instance: Determination 6,
                                        Exchange Modes entry (see F-1)
AP-09 No Revisit Guidance               NOT FOUND — R-1…R-6, S-4, D2-5
AP-10 Governance As Justification       NOT FOUND
```

---

## Findings

### Critical Findings

```text
None.
```

### Major Findings

#### F-1 (Major) — Exchange Modes claimed as a closed enumeration without ratified closure

```text
Location:   Determination 6, closed-enumeration block,
            entry "Exchange Modes — the five ratified
            exchange modes (ADR-0130)"

Reason:     The five knowledge exchange modes are F:11
            shared-understanding material (F:11.19–F:11.20),
            consumed by reference and never ratified. ADR-0130's
            Non-Goals explicitly exclude "Knowledge exchange
            modes, import semantics or agreement artefacts
            (F:11 / CAND-0139 lineage)"; ADR-0133's Non-Goals
            exclude exchange agreements and agreement artefact
            classes; ADR-0134 authors only the trust-evaluation
            side and cites the modes as F:11 consumed by
            reference. F11-OQ2 (agreement-artefact boundary
            rules) remains Open and jointly owned by
            ADR-0133/ADR-0134. No ratified ADR closes the mode
            value set. The entry therefore violates the
            candidate's own derivation discipline (D2-1, D6
            closed-set rule), misattributes evidence to
            ADR-0130, and — if left standing — would create a
            second source of truth asserting ratified values
            the corpus never ratified, precisely the failure
            mode the candidate's Registry Owns Meaning
            precedence rule exists to prevent.

Severity:   Major. It is one line, mechanically remediable, and
            contaminates no other determination — but a closed
            enumeration without a ratified closing record is an
            authority defect, not an editorial one.

Improvement
path:       Remove the Exchange Modes entry from the closed
            enumeration block. Replace with an explicit
            open/unratified posture: exchange-mode values are
            carried, if at all, as open references pending the
            ratified closure of the exchange-modes and
            agreement-artefact concern (F11-OQ2 family), with
            the owning-venue routing left exactly where
            ADR-0130/ADR-0133/ADR-0134 record it. Add the entry
            to the Determination 6 open-enumeration block or to
            the exclusion list with the corpus citation
            (ADR-0130 Non-Goals; ADR-0133 Non-Goals; F:11
            consumed by reference). No other change is required;
            the exchange RECORD classes in family F-D are
            correctly sourced to ADR-0130 and unaffected.
```

### Minor Findings

#### F-2 (Minor) — Descriptive record-class names in families F-C and F-D

```text
Location:   Determination 2, F-C and F-D inventory entries
            (e.g. "Lifecycle State Records", "Verification Gate
            Records", "Rehydration Records", "Distributed
            Discovery Records")

Reason:     Several entries use descriptive names rather than
            the owning ADRs' verbatim record-surface names.
            This is acceptable at derivation grade (the owning
            ADR remains the source), but the Contract Register
            production could inherit the descriptive names as
            if they were ratified class names.

Improvement
path:       When producing the Canonical Contract Register
            (Follow-On F-4), map each entry to the owning ADR's
            verbatim record-surface terminology and cite the
            determination; no candidate-text change required.
```

#### F-3 (Minor) — Understanding Event contract derivation spans two records

```text
Location:   Determination 2, F-A "Understanding Event — ADR-0123"

Reason:     The Understanding Event's record structure derives
            from ADR-0123's ratified event model (inputs,
            determinism profiles, outputs) together with
            ADR-0122's version-recording obligations (the event
            record on the Engram). The dual-source derivation is
            sound but is the thinnest in the inventory; the
            single-source citation understates it.

Improvement
path:       The Contract Register should cite both ADR-0123 and
            ADR-0122 (version-recording obligations) for the
            Understanding Event contract; optionally add the
            co-citation to the inventory line at promotion.
```

#### F-4 (Minor) — Inconsistent enumeration carriage depth

```text
Location:   Determination 6 — e.g. "Relationship Lifecycle
            Stages And Transitions" and "Lens Lifecycle States"
            carry no values, while most other closed sets list
            their values

Reason:     The inconsistent depth is defensible (citing values
            invites transcription drift; the owning records
            carry the sets), but the mixed presentation could
            read as two different authority treatments.

Improvement
path:         Either normalise (all closed sets cited with
            values, or all cited by reference with the owning
            determination named) at the Contract Register
            production, or record the depth rule explicitly.
            Editorial; no architectural impact.
```

---

## Strength Assessment

```text
S-1  The closed-by-derivation inventory rule is a strong,
     inspectable integrity mechanism: every admission cites a
     ratified source, making corpus drift detectable by
     inspection rather than by review effort.

S-2  The authority separation is complete and structural:
     contract vs meaning (D-1), structural vs semantic vs
     governance vs runtime validation (D-5), schema posture vs
     schema (Y-2), and the Registry Owns Meaning precedence
     give the record a coherent authority map with no gaps.

S-3  Replaceability is engineered, not asserted: M-1…M-5 make
     format migration a posture amendment with 1:1 lossless
     mapping and an explicit re-serialisation ≠
     re-semantification rule.

S-4  The exclusion block (Determination 2) is unusually honest:
     it names the classes the candidate refuses to contract —
     including the two whose field-level schemas the corpus has
     deliberately not yet ratified — rather than quietly
     filling gaps.

S-5  Successor discipline (S-1…S-4) converts the downstream
     candidates from potential rival authorities into
     contract consumers, closing the reconciliation-debt
     risk the feasibility assessment projected.
```

## Evidence Assessment

```text
E-1  Classification coverage is complete: ratified corpus (25
     ADRs at determination grade), register sources, commission
     and directive authority acts, feasibility report, and
     shared-understanding material explicitly marked unratified
     and consumed by reference.

E-2  One misattribution found (F-1: Exchange Modes → ADR-0130).
     All other spot-checked citations verified accurate against
     promoted text, including the corrections the draft itself
     recorded (the Fact Status ladder lineage; the commission
     label drift for ADR-0134/ADR-0130).

E-3  The draft's self-recorded label note (Status) is verified
     correct: the trust model is ADR-0134, the exchange model
     is ADR-0130, ADR-0135 is the Bridge Lattice Pattern.
```

## Risk Assessment

```text
R-1  The principal residual risk is schema–corpus drift over
     time; the derivation rule and S-4 amendment discipline are
     the correct mitigations, and the Contract Register's
     derived-artefact status prevents it becoming a rival
     authority.

R-2  F-1, unremediated, would be the single highest risk: a
     false closed enumeration is exactly the second-source-of-
     truth defect the record warns against. Remediation is
     mechanical and must precede disposition.

R-3  The Contract Register production (F-4) is where field-level
     precision lands; until it exists, implementations must
     work from responsibility tables plus the type vocabulary.
     This is honestly recorded (C-2, C-5) and correctly
     deferred rather than overclaimed.
```

## Missing Alternatives Assessment

```text
M-1  No credible missing alternative identified. The one
     candidate worth noting — contracting only the knowledge
     objects (F-A) and deferring record families to CAND-0149/
     DF — was implicitly rejected by the commission scope
     (CQ-02 names the record classes) and would have left the
     feasibility gap half-closed; its rejection is visible in
     the inventory's breadth.
```

## Score Summary

```text
Q-01 Problem Clarity              5 / 5
Q-02 Context Sufficiency          5 / 5
Q-03 Alternatives Assessment      5 / 5
Q-04 Decision Justification       4 / 5
Q-05 Consequence Awareness        5 / 5
Q-06 Architectural Soundness      4 / 5
Q-07 Evidence Quality             4 / 5
Q-08 Future Maintainability       5 / 5
Q-09 Traceability                 4 / 5
Q-10 Governance Independence      5 / 5
-----------------------------------------
Total                            46 / 50
```

---

## Review Determination

```text
Total Score:            46 / 50
Determination Band:     Pass
DR-01:                  PASS (one registered exception, see F-1)
Critical Findings:      0
Major Findings:         1   (F-1 Exchange Modes enumeration)
Minor Findings:         3   (F-2, F-3, F-4 — all editorial/
                            register-production grade)
Commissioned
  Anti-Pattern Set:     10 / 10 NOT FOUND
AS-T1-D3
  Anti-Pattern Catalogue: 1 instance (AP-08, same defect as F-1)
```

## Review Recommendation

```text
PROCEED TO READINESS DETERMINATION —

conditional on remediation of Major Finding F-1 (reclassify
Exchange Modes from closed enumeration to explicit
open/unratified posture per the recorded improvement path)
before or at readiness review, per the established remediation
practice. Minor findings F-2…F-4 are non-blocking and route to
the Contract Register production and promotion-time editorial
application.
```

---

## Review Boundary Record

This review evaluated, scored and recommended. It did not modify the
candidate, determine readiness, accept or reject the candidate, or promote
anything — authority remains external. The reviewed candidate is unchanged.

```text
CAND-0150 — Canonical Lattice Object Schema

QUALITY REVIEW
46 / 50 — Pass
DR-01 PASS
Recommendation: Proceed To Readiness Determination
(subject to F-1 remediation)
```
