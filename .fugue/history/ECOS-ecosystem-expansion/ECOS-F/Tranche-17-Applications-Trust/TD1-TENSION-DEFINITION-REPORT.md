# TD1 — Tension Definition Report

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-WP1 (Concept Discovery)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This report defines Tension as an operational construct of the ECOS runtime,
without reference to implementation, and establishes the necessary conditions,
sufficient conditions, observable characteristics and non-characteristics of
the primitive.

It also answers Work Package TD-WP1's question set directly.

## 2. Natural Language Definition

> Tension is a derived, recreatable analytical signal indicating that two or
> more meaning-bearing elements of record exert materially opposing influence
> over the same scope of relevance, where neither element has been
> governance-adjudicated as inadmissible, and where the opposition is
> measurable from recorded state alone.

Tension is not a record of what is true. It is a measurement of unresolved
opposition between things the estate already knows.

## 3. Formal Definition

A **Tension** is a tuple:

```
Tension := {
  id:           identifier (derivation-surface-assigned, evidence-grade)
  scope:        the shared relevance scope (participants, subject, reasoning
                goal, or governance question) within which opposition exists
  elements:     ≥ 2 record references in opposition across that scope
  axis:         the kind of opposition (Confidence, Support, Provenance,
                Temporal, Interpretive, Governance)
  magnitude:    a deterministic function of recorded state expressing the
                degree of opposition (derived; never authoritative)
  provenance:   the derivation inputs, in full (record references + digests)
  derivation:   the function identity + revision that produced the magnitude
  status:       resolved | unresolved (unresolved is the default)
}
```

Necessary conditions (all required):

- N-1 — At least two meaning-bearing elements of record exist.
- N-2 — The elements exert opposing directional influence across a shared
  scope (supports vs contradicts; divergent outcomes; divergent provenance
  for one claim; confidence reversal; repeated unresolved review).
- N-3 — The scope is shared and identifiable (same participants, same claim,
  same reasoning goal, or same governance question).
- N-4 — Neither element has been governance-adjudicated as inadmissible for
  that scope (adjudicated opposition is resolved, not tense).
- N-5 — The opposition is derivable from recorded state by a deterministic
  function (if it cannot be recomputed, it is not Tension).

Sufficient condition: N-1..N-5 together, with the derivation function applied.

## 4. Boundary Definition — What Tension Is Not

| Construct | Distinction from Tension | Equivalence? |
|---|---|---|
| Contradiction | A declared, named conflict between two recorded claims — a binary, surfaced artefact class (FA-RELATIONSHIP of Type Contradicts, I05). Tension is the quantified pressure beneath and beside the contradiction form. Contradiction is an object; Tension is a signal. | Not equivalent. Tension generalises what contradiction specialises. |
| Conflict | A governance-level clash between rules, classifications or decisions. A conflict may exist without opposing meaning-content (e.g. vocabulary conflict). | Not equivalent. |
| Uncertainty | A single-element confidence deficit. No opposition exists; one element merely lacks strength. | Not equivalent. Low confidence alone never creates Tension. |
| Ambiguity | Multiple valid interpretations without opposition between records of record. Ambiguity is interpretive; Tension requires opposing recorded influence. | Not equivalent. |
| Incompleteness | Missing elements. Tension requires ≥ 2 present, opposing elements. | Not equivalent. |
| Dissonance | The F:7:1 assessment surface (internal/assessment) — a perspective-conditioned affective/evaluative posture, not a derivation from record state. Adjacent concept; distinct surface. | Not equivalent. |
| Governance Review | A process, not a signal. Repeated review of the same claim is a valid Tension *input* (Governance axis), but review itself is not Tension. | Not equivalent. |

Contradiction-without-tension is possible: an adjudicated, closed
contradiction record persists (by record immutability) while the tension it
once carried is resolved — the record remains, the opposition is no longer
unresolved.

Tension-without-contradiction is the common case: divergent evidence chains
on one assertion, confidence reversal below escalation threshold, provenance
divergence, MPV posture disagreement — none of these take the contradiction
form.

## 5. Work Package TD-WP1 Question Set

**What is tension?** A derived, recreatable analytical signal of unresolved
opposing influence between records of record (§2–§3).

**What conditions create tension?** N-1..N-5 (§3).

**What conditions remove tension?** Exactly three: (a) governance
adjudication of one element as inadmissible for the scope; (b) governance
acceptance that resolves the opposition into an accepted record relationship
(e.g. a contradiction classified and closed); (c) withdrawal/retirement of an
element such that fewer than two opposing elements remain. Resolution is
always recorded-state-driven, never derived-state-driven — tension magnitude
may fall to zero only because authoritative state changed.

**Can tension exist without contradiction?** Yes — this is the dominant case
(§4).

**Can contradiction exist without tension?** Yes — adjudicated contradiction
records persist as history while their tension is resolved (§4).

**Is tension a state? A signal? A relationship? A property? A process? An
observation?**

- It is a **signal** (primary determination) — a derived observation emitted
  from recorded state.
- It is an **observation** in the same posture as the understanding-event
  signal envelopes (lossless projection, never a record).
- It is **not a relationship** — it does not join two records with declared
  semantics; it measures across them.
- It is **not a state** of any artefact — no artefact *is* tense; state is
  tension-free by construction.
- It is **not a process** — derivation is an atomic, deterministic function.

## 6. Sense Discipline (mandatory usage rule)

Because the programme already uses "tension" in multiple senses (TD8 report),
this definition applies to exactly one sense:

> In runtime and WS-G records, unqualified **Tension** means the operational
> primitive defined here. The F:12 senses (programme tension, architectural
> tension T-6) and the protected dormant concept `concept:tension` remain
> untouched and retain their existing usage rules (ECOS-F-12-0-d4 §2.2).

The relationship between this primitive and `concept:tension` is recorded in
TD8 §6: this primitive *realises the future-capability observation preserved
in TR-8* under a separately commissioned definition act; the TR-8 Level-3
gate remains closed and is not reopened by this act.

## 7. Determination

Tension is formally defined as a derived analytical signal primitive over
record state (§2–§3). It is distinguishable from contradiction, uncertainty,
ambiguity, conflict, incompleteness, dissonance and governance review. No
equivalence is claimed with any of them.

AC-T1 (Tension formally defined): SATISFIED.
AC-T2 (Tension distinguished from contradiction): SATISFIED — §4.
