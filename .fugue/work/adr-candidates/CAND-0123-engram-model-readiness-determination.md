# CAND-0123 — Engram Model — ADR Readiness Determination

**Candidate:** CAND-0123-engram-model.md
**Quality Review:** CAND-0123-engram-model-quality-review.md
**Determination Date:** 2026-11-11
**Determination Method:** Established ECOS-F readiness framework — D-01…D-12 against the ratified baseline
**Ratified Baseline Consumed:** ADR-0115, ADR-0116, ADR-0117, ADR-0118, ADR-0119, ADR-0120, ADR-0121

---

# Output 1 — Determination Summary

```text
Determination Category:   Category C — Ready For Ratification
Overall Assessment:       The Engram Model is architecturally complete
                          at responsibility grade. Engram identity is
                          settled, all ratified boundaries are preserved
                          by construction, all five open questions are
                          explicitly dispositioned, and the successor
                          consumption map is unambiguous.
Disposition
Recommendation:           Recommend Ratification
Promotion Target:         ADR-0122 — Engram Model
```

**Supporting rationale.** CAND-0123 completes the Understanding layer's
identity artefact. It consumes every obligation ADR-0121 imposed on its
successor (exactly-one-perspective, version recording, historical
reproducibility, composition rules, no-removal discipline), preserves
every ratified boundary (assertion canonicality, Fact Status ownership,
relationship independence, registry meaning, storage authority), and
dispositions all five source open questions without silent resolution —
one resolved with rationale (F5-OQ2), four routed with named owners
(F5-OQ1, F5-OQ3, F5-OQ4, F5-OQ5). Quality review stands at 49/50 PASS
with DR-01 PASS and no outstanding remediation. No determination
question failed.

---

# Output 2 — Findings Review

```text
Critical:      None
Major:         None
Minor:         One — F-1 (Materialised terminology overlap),
               remediated during authoring, verified present in
               the candidate at review close
Observations:  Three (O-1, O-2, O-3), all successor-facing guidance
```

**Readiness impact assessment.**

```text
F-1 (Minor)    Not readiness-impacting.
               The load-bearing terminology note in Determination 6
               distinguishes the Materialised lifecycle state from the
               Materialisation persistence classification and reasserts
               ADR-0120 non-authoritativeness for the classification.
               Remediation verified during this determination (the note
               is present in the candidate). No remaining ambiguity.

O-1            F5-OQ1 routing to CAND-0124 is the single known open
               dependency carried into the successor wave. This is a
               correctly routed dependency, not a gap — the commission's
               non-goals place composite attribution semantics with the
               Understanding Model. Not readiness-impacting.

O-2            The preservation mode set and lifecycle state set are
               elevated from Provisional register grades with the
               elevation recorded (Determination 6, Risk R-5). The
               elevation is explicit and amendable-by-formal-process.
               Not readiness-impacting.

O-3            Engram-level relationship abstraction is consumed, not
               redefined; Synaptic ownership under ADR-0118 is
               preserved. Confirms boundary discipline. Not
               readiness-impacting.
```

No finding remains readiness-impacting. No ratification-blocking item
exists.

---

# Output 3 — Dependency Assessment

```text
CAND-0123 may now serve as the authoritative Engram Model record.
```

**Rationale.**

1. **Identity is settled.** Determination 1 establishes Engram as
   persistent understanding trace, first-class and independently
   addressable, realising the ADR-0121 identity
   (`Engram = What Is Understood`) that previously had no ratified
   model. CAND-0124's primary output artefact now exists.

2. **Boundaries are structural, not declarative.** The knowledge
   boundary (Determination 2), the trust-field correction (Determination
   5) and the challenge-separation rules (Determination 6) make boundary
   violations unrepresentable rather than merely prohibited: no engram
   pathway can assign, modify or remove Fact Status, mutate Assertions
   or Relationships, or create competing canonical stores.

3. **Reproducibility has a concrete carrier.** Version recording,
   provenance, attribution and lineage are Engram responsibilities with
   a reconstructability-conditional provenance rule (Determination 4),
   satisfying ADR-0121's mandatory inputs.

4. **All routing is explicit.** Every concern outside the Engram model
   — understanding execution, composite attribution, reconstitution
   policy, evolution governance actors, materialisation policy, replay
   authorisation — has a named owning successor (Determination 9,
   Follow-On F-1…F-5). No concern is orphaned.

---

# Output 4 — Disposition Recommendation

```text
Recommendation:   Recommend Ratification
```

**Justification.**

- Architecture sound: ten determinations, each settled, provisionally
  elevated with recorded elevation, or explicitly routed. DR-01 PASS
  confirms every decision is re-derivable from the candidate plus the
  ratified baseline alone.
- Dependencies satisfied: ADR-0115 through ADR-0121 all ratified; the
  candidate consumes them without reopening any ratified semantics.
- Boundaries clean: AP-09 clean at review; this determination
  independently confirms no leakage into understanding execution
  (CAND-0124), governance workflow (CAND-0126), discovery (CAND-0130),
  storage technology (ADR-0120 successor track), or the ADR-0121
  deferrals (F4-OQ4, F4-FC4).
- Quality passed: 49/50, no critical or major findings, the single minor
  remediated and verified.
- Open questions disposed: F5-OQ2 resolved; F5-OQ1/OQ3/OQ4/OQ5 routed to
  CAND-0124 and CAND-0126 respectively. None silently resolved.

---

# Output 5 — Promotion Readiness

```text
Promotion Target:   ADR-0122 — Engram Model
Suitability:        Suitable
```

**Numbering policy.** Under the established ratification-order numbering
policy (reaffirmed at the ADR-0120 promotion):

```text
CAND-0123 → ADR-0122
```

is accepted and intentional. ADR-0121 is taken by Perspective and Lens
Registry Model; ADR-0122 is the next free corpus number. CAND-0116
(optional track, undrafted) retains no reserved identifier.

**Promotion-time editorial applications required.**

```text
E-1   Replace the candidate header with the ratified corpus header
      following the ADR-0116…ADR-0121 promotion pattern:
      ratification title block, Disposition Authority line
      (ECOS-F Architecture Authority), Evidence Basis section
      (quality review 49/50 PASS, DR-01 PASS; readiness Category C —
      by reference), Numbering Note, and Ratified Status section.

E-2   Retitle the document: ADR-0122 — Engram Model.

E-3   Update the candidate's Status metadata and Status section to
      Dispositioned, pointing to
      docs/adr/ADR-0122-engram-model.md as the authoritative record.

E-4   Update docs/adr/README.md: add the ADR-0122 index entry and
      extend the numbering note to record CAND-0123 as ADR-0122.

E-5   No content amendments. No determinations change. The two
      source corrections (Fact Status → Engram Acceptance State;
      Materialised terminology note) are part of the ratified
      content and carry into the corpus unchanged.
```

Promotion remains an external authority act; nothing in this
determination disposes the candidate.

---

# Output 6 — Successor Guidance

## CAND-0124 — Understanding Model

```text
Understanding Event Consumption

The Understanding Event is the producer of every Engram.
CAND-0124 owns event execution against the ratified Engram
model: an event consumes Assertions, Relationships and
existing Engrams by reference and produces exactly one
resulting Engram (F:5.7). Composition is an act of
understanding, never a structural merge — Evolved From,
never Merged From.

Reconstructability Classes

Rebuildable / Partially Rebuildable / Non-Rebuildable are
ratified classes (Determination 5). An Engram claiming
reconstructability must record Full lens provenance;
Partial is permitted only where full reconstruction is not
claimed; Unavailable must be explicit, never silent
(Determination 4). CAND-0124 must not weaken this rule.

Version Recording Obligations

Lens chain and versions, owning Perspective version (or
"none"), and the Understanding Event record (strategy, flow
type, reasoning goal, determinism profile, provider and
model versions) are mandatory inputs from ADR-0121 and are
ratified as Engram responsibilities. CAND-0124 defines how
execution populates them; it may not relocate the obligation
away from the Engram.

Engram Evolution Rules

Evolution occurs through Understanding Events (Determination 6).
CAND-0124 owns the execution of those events; it does not
own the governance of who may authorise them (F5-OQ4 →
CAND-0126).

F5-OQ1 — Composite Perspective Attribution

Routed here. The Engram model settles the record (owning
Perspective Identity or "none", plus Perspective Contributors
as provenance); CAND-0124 owns the creation-time semantics of
composite attribution. Structural perspective inheritance
remains closed (ADR-0121); no successor assumption of an
inheritance-like resolution is permitted.

Replay Boundaries

Replay execution is owned here (Understanding concern,
Determination 8). Replay outcomes (same/new/replacement/
branched/updated Engram) are constrained by preservation
mode and governance policy; replay authorisation is
CAND-0126's. Determinism is an Understanding Event property
recorded on the Engram — replay guarantees are CAND-0124's
responsibility and were not ratified in CAND-0123.
```

## CAND-0126 — Governance Stewardship Model

```text
No-Auto-Invalidation Requirements

Challenge discipline is ratified (Determination 6): a
challenge to Knowledge does not directly challenge the
Engram; a challenge to an Engram never challenges its source
Assertions; staleness marks understanding for review or
rebuild and never mutates Assertions or Relationships.
CAND-0126 must design governance operations around this rule,
not around it.

Engram Acceptance State

The governed standing of an Engram is Engram Acceptance State
(Determination 5) — distinct from Fact Status (knowledge
standing), Relationship Acceptance State (relationship
standing) and Confidence. Engram Confidence may inform
governance review; it never directly alters any other
artefact's standing. CAND-0126 owns the acceptance surface
that operates on this field.

Governance Routing Obligations

Three open questions are routed here and must be resolved
within CAND-0126's authoring commission:

  F5-OQ3  reconstitution policy — when and by whose
          authority an Engram is reconstructed
          (states Reconstructed / Rebuild Eligible are
          already ratified; the policy is not)

  F5-OQ4  evolution governance actors — who may
          authorise engram evolution, supersession and
          archival (attribution obligations are ratified;
          the actor model is not)

  F5-OQ5  materialisation policy — which Engrams are
          materialised, cached or transient (the
          classification and its non-authoritative
          character are ratified; the selection policy
          is not)

Replay Authorisation

Owned here (Determination 8). CAND-0126 governs when replay
may occur and what its outcomes may be; CAND-0124 executes it.

Governance Independence

Accepted Assertions alongside an Experimental Engram is a
valid combination (Determination 7). CAND-0126 must preserve
this independence: engram governance never feeds back into
source-knowledge standing, and knowledge governance never
automatically invalidates understanding.
```

## Standing boundary for both successors

```text
CAND-0123's determinations are immutable architectural
inputs. Neither successor may:

  redefine Engram identity or the knowledge boundary
  weaken version-recording or provenance rules
  relocate routed open questions to a different owner
  introduce Fact Status, Canonical Confidence or
    competing canonical stores on the Engram side
  assume the ADR-0121 deferrals (F4-OQ4 Paradigm,
    F4-FC4 Chord) or the CAND-0123 deferrals
    (F5-FC1…FC8) are settled
```

---

# Determination Record

```text
D-01   Engram Identity Sufficiency          SATISFIED
D-02   ADR Alignment                        SATISFIED
D-03   Knowledge Boundary Readiness         SATISFIED
D-04   Perspective Participation Readiness  SATISFIED
D-05   Version Recording and Reconstruction SATISFIED
D-06   Structure Readiness                  SATISFIED
D-07   Lifecycle and Evolution Readiness    SATISFIED
D-08   Governance and Stewardship           SATISFIED
D-09   Historical Reproducibility           SATISFIED
D-10   Dependency Readiness                 SATISFIED
D-11   Open-Question Disposition            SATISFIED
D-12   Boundary Integrity and Completeness  SATISFIED

Category C — Ready For Ratification
Recommend Ratification
Promotion Target: ADR-0122 — Engram Model
```

This determination is advisory; disposition authority remains external
to this record.
