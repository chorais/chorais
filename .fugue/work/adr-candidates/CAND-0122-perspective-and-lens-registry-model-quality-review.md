# CAND-0122 Quality Review — Perspective and Lens Registry Model

**Review Artefact:** `.fugue/work/adr-candidates/CAND-0122-perspective-and-lens-registry-model-quality-review.md`
**Candidate Under Review:** CAND-0122 — Perspective and Lens Registry Model
**Review Date:** 2026-11-11
**Review Method:** ECOS-F ADR Quality Review (Q-01…Q-10, DR-01, AP-01…AP-10)

---

## Inputs Consumed

```text
Candidate ADR

CAND-0122-perspective-and-lens-registry-model.md
```

Architecture Analysis Package (by reference — the reviewed ECOS-F
extraction package fulfils the analysis-package role for this commission):

```text
ECOS-F-01   ADR Candidate Register (CAND-0122 entry)
ECOS-F-02   ADR Clustering
ECOS-F-03   ADR Dependency Graph
ECOS-F-04   ADR Authoring Backlog
ECOS-F-05   Architectural Understanding Review

perspective-model.md (F:4 — primary source, §§4.1–4.20)
synaptic-model.md · knowledge-foundations.md
ADR-0115 · ADR-0116 · ADR-0117 · ADR-0118 · ADR-0119 · ADR-0120 (ratified)
```

---

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement is precise and bounded: the Knowledge Fabric ratifies
what knowledge is, how it gains legitimacy and how it connects, but not how
it is interpreted. Six concrete consequences of the gap are enumerated, each
traceable to a ratified boundary or an unresolved source area. The problem
is demonstrably important — every named successor (CAND-0123, CAND-0124,
CAND-0126, CAND-0130, CAND-0137) depends on it.

### Q-02 Context Sufficiency — 4 / 5

Strong context: the tripartite distinction, why/how split, registry-artefact
status, preference separation, conflict classes, versioning discipline and
provisional-material provenance are all restated in the ADR with citations.
A future maintainer can follow the decision without oral knowledge.

Reduction reason: the ADR summarises F:4 source positions rather than
reproducing them, and several determinations lean on cited locators (F:4.4,
F:4.10, F:4.15, F:4.17) for full semantics — for example, the six resolution
modes are named and classified but their behavioural meaning lives in the
cited source and, prospectively, in CAND-0124. Location: Determinations 1, 6
and 7 source citations. Evidence: a maintainer holding only this ADR can
reconstruct the decision and its boundaries, but must consult `perspective-model.md`
for complete mode and lifecycle behaviour detail. This is acceptable
by-reference practice and consistent with ADR-0118/ADR-0120 precedent, but
it is a genuine dependency on a cited artefact, so the score is 4 not 5.

### Q-03 Alternatives Assessment — 5 / 5

Six genuine options (OC-1…OC-6) spanning the full design space: epistemic
status of lenses, artefact structure, reuse mechanism, mutability, and
preference location. OC-2 is selected with rationale; the others are
rejected for specific, sourced reasons — none is a strawman. OC-6
(inheritance) engages a genuinely open source area (F4-OQ6/F4-FC2) rather
than inventing a competitor.

### Q-04 Decision Justification — 5 / 5

Every determination carries a reasoning chain from ratified constraints and
source findings to position. The chain is auditable: preference separation
(ADR-0119 D7) → Determination 3; tripartite distinction (F:4.5) →
Determination 1; Knowledge Preservation Principle (F:4.10) → Determination 6;
immutable versions (F:4.15) → Determination 7. The F4-OQ6/F4-FC2 resolution
is justified against the register's own recorded reason (composition already
provides the reuse power), not asserted.

### Q-05 Consequence Awareness — 5 / 5

Benefits, Costs and Trade-offs are all present and specific — registry
stewardship scope growth, versioning ceremony, many-to-many fan-out, the
deliberate declarative-only conflict model and responsibility-grade (not
field-grade) data models. Risks R-1…R-4 each carry a mitigation. No
benefits-only analysis.

### Q-06 Architectural Soundness — 5 / 5

The decision directly solves the stated problem: interpretation acquires an
identity, an owner map, a preference home, a conflict model and a
versioning discipline, without touching any ratified boundary. The
reuse-without-inheritance ruling is architecturally disciplined — it closes
an open area with the minimum mechanism, and bars silent successor
assumptions. An experienced architect would endorse the layering:
declarative model here, execution in CAND-0124, policy in CAND-0126.

### Q-07 Evidence Quality — 5 / 5

Every load-bearing position cites a locator. Evidence classification is
honest and explicit: candidate-grade data models (F:4.12, F:4.17) are
elevated with the elevation recorded rather than silently asserted;
Provisionally Accepted flows (F4-OQ2) and Closed questions (F4-OQ5) are
adopted as settled with their review status named; deferred items (F4-OQ4,
F4-FC4) are marked deferred, not resolved. No speculation presented as fact.

### Q-08 Future Maintainability — 5 / 5

The closed-concerns list (Determination 10), the amendment bar on
inheritance, the explicit deferral of Paradigm and Chord, and the
successor-consumption table give future authors exact re-entry points. The
Non-Goals section names the owning ADR for every excluded concern. When the
decision should be revisited is derivable: formal amendment for the closed
concerns; commissioning for the deferred ones.

### Q-09 Traceability — 5 / 5

Fully traceable in both directions: the provenance block cites every source
with locators; the determinations cite the ratified ADR determinations
(ADR-0119 D7, ADR-0120 D2/D7) and Shared Understanding findings (F:4.5,
F:4.10, F:4.15, F:4.16, F:4.17–4.20, F3-D8, F4-OQ2…OQ6, F4-FC2…FC4); the
successor map traces every consumed contract to its consumer. The
commission's AC-01…AC-10 are each satisfiable from a distinct determination.

### Q-10 Governance Independence — 5 / 5

The argument stands without Fugue. Stewardship, governance and consumption
roles are expressed as architectural relationships between concerns
(registries, acceptance authority, ownership), not as process compliance.
No governance reference is used as justification; the provenance block is
metadata about origin, not content of the reasoning.

---

## Total Score

```text
Q-01  5      Q-06  5
Q-02  4      Q-07  5
Q-03  5      Q-08  5
Q-04  5      Q-09  5
Q-05  5      Q-10  5

Total: 49 / 50
Determination: PASS — Strong ADR
```

---

## Findings

### F-1 — Minor — Resolution-mode ownership in composition conflict

- **Location:** Determination 6, position 2.
- **Reason:** The six resolution modes were ratified as configurable
  lens/perspective properties, but the text did not state which artefact's
  mode governs when lenses within one composition carry conflicting modes.
  Left unaddressed, execution would inherit an ambiguity and CAND-0124
  would be forced to invent precedence semantics.
- **Evidence:** F:4.4 fixes composition order as part of the deterministic
  definition, implying composition-level authority, but the candidate did
  not draw the conclusion.
- **Improvement path:** Add a position that the composition's own
  configuration declares the applicable mode, consistent with composition
  order as the deterministic definition, and route mode precedence during
  execution to CAND-0124.

**Remediation:** Applied during authoring, before review close. The
candidate now records the composition-governs rule and the CAND-0124
precedence routing. Verified present in the reviewed text.

```text
Findings Status: No Critical Findings
                 No Major Findings
                 One Minor Finding — remediated during authoring
                 No Required Remediation Remaining
```

---

## Observations

Non-finding notes recorded for successor-facing continuity:

1. **O-1 — OC-6 / AR-3 deliberate overlap.** Options Considered OC-6 and
   Alternatives Rejected AR-3 both treat structural inheritance. This is
   the established ECOS-F house pattern (Alternatives Rejected mirrors and
   extends the strongest rejected option with consequence-level reasoning)
   and is retained intentionally; the sections serve different purposes
   (survey vs rejection rationale).
2. **O-2 — Successor-facing terminology.** "Perspective Contributors" is
   introduced only in the CAND-0123 consumption row. The candidate now
   glosses it inline (Determination 10); CAND-0123 owns its Engram-side
   definition.
3. **O-3 — Interpretation-layer storage deliberately not authored.**
   Determination 8 consumes the ADR-0120 contract and explicitly declines
   to author lens/perspective registry storage. This is correct layering;
   if a storage ADR for the interpretation layer is later commissioned, it
   should follow the ADR-0120 pattern and cite this ADR's Determination 8
   position 3 as its boundary source.
4. **O-4 — Deferred items are load-bearing bars.** F4-OQ4 (Paradigm) and
   F4-FC4 (Chord) are marked deferred with an explicit prohibition on
   successor assumptions. Successor commissions should repeat this bar
   until formally resolved.

---

## Strength Assessment

- The tripartite distinction (knowledge / understanding / interpretation)
  is held cleanly: lenses gain persistence, versioning and governance
  without gaining epistemic status.
- The preference separation is made enforceable rather than merely
  stated: preference has a ratified home (lens configuration) and ratified
  non-homes (records, registry, knowledge state), each backed by a
  specific prior determination.
- Threshold semantics preserve ADR-0117 exactly: Fact and Confidence
  Thresholds select attention; they never modify status or confidence.
- The conflict model protects knowledge by construction (no-removal
  invariant, constraint accumulation) while honestly routing execution and
  policy to their owning ADRs.
- Open areas are resolved with minimum mechanism: routing (F4-OQ3/F4-FC3)
  and the composition-only reuse rule (F4-OQ6/F4-FC2).

## Evidence Assessment

Classification coverage is complete. All positions trace to ratified ADR
determinations, Shared Understanding findings with locators, or register
status (Closed/Open/Deferred) honestly labelled. Candidate-grade sources
are elevated with recorded provenance. No unsupported claims were found.

## Risk Assessment

The ADR's risks are correctly self-identified (R-1…R-4). The residual risk
the review adds to the narrative: the declarative conflict model means the
fabric cannot resolve conflicts until CAND-0124 executes modes and
CAND-0126 sets escalation policy — a deliberate sequencing dependency, not
a defect, but successors must treat it as blocking for execution-grade
work.

## Missing Alternatives Assessment

None material. The option set spans epistemic status, artefact structure,
mutability, reuse mechanism and preference location. One candidate option
considered and not pursued: treating resolution modes as purely
perspective-level (rather than lens/composition) configuration — subsumed
by OC-2's configuration model and the Determination 6 remediation, which
places composition configuration above member lenses.

## Reproducibility Assessment (DR-01)

**PASS.** A competent architect holding this ADR and its cited evidence
would reconstruct the same decision: the tripartite distinction forces
configuration-not-knowledge (OC-2 over OC-1); the register's open-status
recording of inheritance plus F:4.6's composition ruling forces the
reuse-without-inheritance position; ADR-0119 D7 and ADR-0120 jointly force
lens-side preference storage; F:4.15 forces immutable versioning; F:4.10
forces the no-removal conflict model. No step depends on oral knowledge or
unrecorded constraints.

## Anti-Pattern Register

```text
AP-01  Solution Looking For Problem    Not found — problem bounded
                                       before any decision (Q-01)
AP-02  Single Option ADR               Not found — six genuine
                                       options (OC-1…OC-6)
AP-03  No Trade-Off Analysis           Not found — Costs/Trade-offs/
                                       Risks present and specific
AP-04  Benefits Only                   Not found
AP-05  Appeal To Authority             Not found — decisions cite
                                       ratified constraints and source
                                       findings, not authorship
AP-06  Architectural Vagueness         Not found — every determination
                                       is actionable at model grade
AP-07  No Consequence Analysis         Not found
AP-08  Missing Evidence                Not found — all claims carry
                                       locators or are labelled
                                       assumptions/deferred
AP-09  No Revisit Guidance             Not found — amendment bars,
                                       deferral records and successor
                                       map define revisit conditions
AP-10  Governance As Justification     Not found — governance appears
                                       as architectural relationship,
                                       not as reason
```

All ten anti-patterns were checked against the candidate text and the
comparison with the extraction package; none was found.

---

## Quality Determination

```text
Total Score:        49 / 50
Band:               PASS — Strong ADR
DR-01:              PASS
Anti-Patterns:      None found
Critical Findings:  None
Major Findings:     None
Minor Findings:     One — remediated during authoring
Required Actions:   None
```

## Readiness Recommendation

The candidate is of ratification-grade quality and is **eligible for
readiness determination**. Per the authoring commission, no readiness
determination is performed as part of this commission; the recommendation
is recorded here for the next commissioning step only.

The candidate is read-only as of review close.
