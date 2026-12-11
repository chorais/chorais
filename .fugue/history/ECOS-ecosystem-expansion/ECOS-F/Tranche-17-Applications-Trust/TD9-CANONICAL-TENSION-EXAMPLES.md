# TD9 — Canonical Tension Examples

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Deliverable TD9 (Canonical Tension Examples)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11
Note: examples are canonical *reference scenarios*, grounded in recorded programme evidence (I05 battery, provider disclosure obligation, MPV/replay doctrine). They are analysis artefacts of this act — no runtime fixture is created, regenerated or authorised by this definition act.

## 1. Assertion Tension — Divergent Evidence Chains

**Scenario (CE-1 posture).** Assertion `asrt-sun-001` ("The Sun emits heat.")
carries two evidence chains of record: Evidence Set A supports the claim;
Evidence Set B disputes it. No contradiction-form record exists between them
— they are evidences, not claims.

**Tension reading.** Elements = the two evidence chains (N-1). Axis =
Support. Scope = `asrt-sun-001`. Opposition = one supports, one disputes
(N-2, N-3). Neither chain is adjudicated inadmissible (N-4). Magnitude =
derivable function of the two chains' confidence delta (N-5).

**Contrast (why this is tension, not contradiction).** A contradiction would
require two *recorded claims* that cannot both be canonical (the I05
contradiction-entity form). Evidence divergence is sub-conflict pressure —
exactly the "below or beside the contradiction threshold" band SYN-TP1
identified.

## 2. Assertion Tension — Confidence Reversal

**Scenario (CE-3, executed in the I05 battery).** A relationship of record
holds confidence 0.92. New evidence arrives asserting confidence 0.12 —
a reversal delta of 0.80, far beyond `ReversalDelta`.

**Tension reading.** Elements = the accepted relationship and the new
evidence-claim (N-1). Axis = Confidence. Scope = the relationship's
participant set. The reversal delta is the opposition magnitude (N-5). The
I05 runtime correctly escalated to governance; the *tension* is the
quantified pressure beneath that escalation, present regardless of the
posture outcome.

**Resolution.** Governance review of the relationship resolves or confirms
the tension as a side effect of adjudicating the underlying elements — never
by acting on the tension signal itself (TD6 §4).

## 3. Relationship Tension — Accepted Claim vs Challenge

**Scenario (CE-2 posture, executed in the I05 battery).** Source Alpha:
"A causes B" (accepted, trusted, 0.87). Source Beta: "A does not cause B"
(trusted, 0.80).

**Tension reading.** Elements = the accepted relationship and the challenge
(N-1). Axis = Support (negation crossing via `NegationPairs`). Scope =
participants {A, B}. In the executed battery this crossed the contradiction
threshold and produced a Logical contradiction entity with escalation; the
tension axis measures the residual and surrounding pressure — including the
same-predicate repeats that did *not* cross the threshold (1198 duplicates in
the batch leg are pressure-free; the negation re-subs are not).

**Why this axis belongs to Synaptic.** Relationship confidence, strength,
lifecycle and vocabulary are Synaptic-owned (F:3 §7/§8); SYN-TP1 determined
the relationship-derivation surface accordingly. The *primitive* remains
foundational (TD2 §2).

## 4. Relationship Tension — Provenance Divergence (sub-threshold)

**Scenario (CE-7 posture, executed).** An identical relationship claim
arrives with two provenance chains (actor ALPHA vs actor BETA). The I05
runtime escalated on provenance conflict. Consider the *sub-threshold*
variant: two provenance chains of comparable trust for the same claim, below
escalation policy thresholds.

**Tension reading.** Elements = the two provenance-qualified claim instances
(N-1). Axis = Provenance. Scope = the single claim (N-3 — this is what makes
it tension rather than unrelated provenance). Magnitude = deterministic
function of chain divergence (N-5). Both chains retained, no collapse (CE-7
pass condition).

## 5. Understanding Tension — Perspective Truth-Model Disclosure

**Scenario (live, in production behaviour today).** During MPV-RL-1
multi-perspective evaluation, a provider reaches a finding that would follow
a *different* perspective's truth model. The conditioning block obliges:
"disclose the tension in EXPLANATION — never reconcile it away"
(`cmd/lrv/provider_llm.go:173`).

**Tension reading.** Elements = the two perspective truth-models in
opposition over the same reasoning goal (N-1..N-3). The disclosed tension is
the Understanding axis realised as witnessed disclosure (TD4 §5 R2) —
recorded, never reconciled away. The `cmd/lrv/main.go:673` rule holds:
comparative verdicts derive from recorded journal digests only — no
divergence is narrated into existence.

## 6. Understanding Tension — Replay Divergence of Record

**Scenario (TD-SYN-7 posture, realised in IMPLEMENTATION-04).** The same
understanding request replayed yields a different result digest
(e.g. the FX-B blue→red transition pair: `0a645d04…` vs `d3a46e3d…`).

**Tension reading.** Elements = the two witnessed understanding outcomes
(N-1). Axis = Interpretive. Scope = the request identity. Replay doctrine
already treats the mismatch as "a divergence of record — reported, never
repaired". The tension primitive gives that posture its formal name and
magnitude; it changes no replay behaviour.

## 7. Governance Tension — Repeated Unresolved Review

**Scenario (CE-2 + churn composite).** A claim enters review; review returns
insufficient confidence; re-submission with new evidence re-enters review;
a third submission escalates. Three passes, no decision.

**Tension reading.** Elements = the repeated review/escalation events over
one governance question (N-1). Axis = Governance. Scope = the claim's
governance identity. The churn count and outcome sequence are deterministic
from governance record state (N-5). The signal *informs* the reviewer
(TI-1/TI-4); it does not alter the classification space (PX-1).

## 8. Governance Tension — Competing Trusted Sources Held Open

**Scenario.** Two trusted sources persistently assert opposing claims; the
contradiction entity is surfaced; governance holds both without deciding
(neither adjudicated inadmissible).

**Tension reading.** Elements = both accepted/candidate claims (N-1). Axis =
Support. N-4 unresolved is precisely the held-open state. Magnitude grows
with the tenure of the unresolved state (deterministic from record
timestamps and decision history).

## 9. Negative Examples (canonical non-tension)

- **Single low-confidence element** (0.55 submission, I05 battery leg 02) —
  uncertainty; review-required, no tension.
- **Retired predicate submission** (leg 04) — vocabulary discipline;
  auto-reject; no opposition between meaning-bearing elements.
- **Phantom subject** (leg 05) — fail-closed refusal; derivation never
  occurs over phantom inputs (TD5 §3).
- **Disjoint temporal windows** (CE-4) — TemporalDistinct, a distinction not
  an opposition.
- **Adjudicated contradiction** — resolved tension; record persists, signal
  is resolved (TD1 §4).

AC-T9 (canonical examples exist across assertion, relationship,
understanding, governance): SATISFIED — §1–§8, with negative cases §9.
