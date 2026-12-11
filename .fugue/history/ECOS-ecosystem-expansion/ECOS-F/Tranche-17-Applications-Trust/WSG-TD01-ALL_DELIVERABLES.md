# WSG-TD01 - Tension Definition Investigation - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Byte-faithful concatenation of TD1-TD10 and ADR-TENSION-001 (candidate, ratified via DISPOSITION-01 as ADR-0160). Verification hash recorded in session-log, not here.

---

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

# TD2 — Architectural Placement Report

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Packages: TD-WP3 (Primitive Classification), TD-WP4 (Placement), TD-WS-01 primary question
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Primary Outcome — The Core Question Answered

> **Is Tension a Relationship concept, or a Semantic Primitive?**

**Determination: Tension is a Semantic Primitive (TD-2B) — a foundational
cross-domain analytical construct of the ECOS runtime. Synaptic is one
derivation surface among several, not the owner.**

This is the primary outcome of record for this commission and shall govern any
future Tension implementation authority.

Justification is grounded in evidence, not preference:

1. **Tension arises outside the relationship plane.** Assertion evidence-chain
   divergence, confidence reversal (I05 CE-3), MPV posture disagreement,
   digest divergence-of-record (TD-SYN-7) and governance escalation churn are
   all tension-bearing and none is a relationship. A relationship-domain
   classification cannot own signals raised by assertion, understanding and
   governance state.
2. **The runtime dependency picture forbids Synaptic placement.** Sibling
   services never import each other (synaptic, synthesis, reeval, perspective
   share only the contract/gen + store substrate). Placing tension in
   `internal/synaptic` would force the assertion, understanding and governance
   domains to import a relationship stewardship service — an ownership
   inversion and a dependency-direction violation of the house structure.
3. **The house has an established pattern for exactly this kind of artefact.**
   The Repository Index (IDX — "a derived, non-authoritative, rebuildable
   artefact... the index never becomes a record") and the Understanding Event
   Signal Envelopes ("lossless, read-only projection... nothing more") are the
   precedent posture: leaf packages over `contract/gen` + `store` that
   consumers import. Tension belongs in that posture.

**Refinement recorded:** Tension is semantic in *nature* (it measures
opposition between meaning-bearing content) and analytical in *realisation*
posture (derived, non-authoritative signal). The classification question
(TD-2) and the persistence question (TD4) are separate; conflating them is
the error TD2 avoids. The primitive is classified TD-2B; its realisation
posture is P-2 (derived) per TD4.

## 2. SYN-TP1 Reconciliation

SYN-TP1 determined "PLACEMENT CONFIRMED — Synaptic relationship plane — for
tension *derivation* as a derived, recreatable analytical signal over
relationship state." That determination remains valid **but its scope is now
recognised as partial**: SYN-TP1 examined the relationship-tension slice
specifically, per its inline commission. This act answers the broader
question the Authority subsequently opened (TD-WS-01: assertions, engrams,
understanding candidates and governance evaluations "may all exhibit
tension").

Reconciliation of record:

- **SYN-TP1 determination preserved** as the derivation-surface assignment
  for *relationship tension*: Synaptic derives relationship tension, because
  relationship confidence/strength/lifecycle are Synaptic-owned (F:3 §7/§8).
- **Placement of the primitive itself moves to the foundational layer**
  (`internal/tension`), which Synaptic — along with synthesis and governance
  consumers — imports.
- No SYN-TP1 conclusion is invalidated; none is silently overridden. The
  scope distinction is explicit.

## 3. Primitive Classification (TD-WP3)

| Candidate | Assessment | Result |
|---|---|---|
| TD-2A Relationship Primitive | Fails TD-WP3 assessment questions: tension can exist *before* relationships (assertion evidence divergence), *without* relationships (MPV posture disagreement, governance churn), *between understandings* (candidate divergence), *within governance* (escalation churn). | Rejected |
| TD-2B Semantic Primitive | Satisfies all questions. Tension is opposition between meaning-bearing elements wherever they live. | **Selected** |
| TD-2C Analytical Primitive | Correctly describes the *realisation posture* (derived signal) but not the *nature* — what tension measures is semantic. Classification and posture must not be conflated. | Partially correct; folded into TD-2B realisation posture |
| TD-2D Governance Primitive | Governance *consumes* tension; ownership by governance would break the ADR-0124 D-3 propose/decide split (the deciding side must not manufacture its evidence). | Rejected |

**Primitive Determination: TD-2B Semantic Primitive**, realised as a derived
analytical signal.

## 4. Architectural Placement (TD-WP4)

Assessment dimensions per candidate: coupling, reuse, ownership, testability,
extensibility, dependency direction, future services, replay model.

### AP-2 `internal/tension` — RECOMMENDED

A new leaf package importing `internal/contract/gen`, `internal/store`
(+ `internal/registryseam` only if it ever emits evidence snapshots through
the admission pipeline, which is not authorised in this act).

- **Coupling:** minimal — contracts and store seam only, identical to the
  synaptic realisation posture.
- **Reuse:** any domain can derive tension over its own record state;
  derivation functions are per-axis (Assertion, Relationship, Understanding,
  Governance) and domain-agnostic in shape.
- **Ownership:** the primitive is owned by no stewardship service; it is
  infrastructure. Stewardship of tension *signals* is distributed to the
  deriving service (TD3 report).
- **Testability:** pure functions over store snapshots; deterministic;
  directly testable without service harnesses.
- **Extensibility:** new axes (future record classes) are new derivation
  functions, not new packages.
- **Dependency direction:** strictly downward (tension → gen/store);
  consumers (synaptic, synthesis via generation, reeval) import it. Matches
  the sibling non-import pattern exactly.
- **Replay model:** deterministic recompute (R1 posture); disclosed provider
  tension realises the R2 witnessed-disclosure posture (TD4 report).

### AP-1 `internal/synaptic` — REJECTED (as primitive home)

- Forces assertion/understanding/governance domains to import a relationship
  service — dependency-direction violation.
- Contradicts the sibling non-import structure.
- Scope error: would make *all* tension a relationship concern, which the
  evidence refutes.
- SYN-TP1 is preserved as scoped to the relationship-tension derivation
  surface (§2), not as primitive placement.

### AP-3 `internal/knowledge` — REJECTED

- No `internal/knowledge` package exists in the runtime; knowledge concepts
  live as contract classes in `internal/contract/gen` resolved via
  `gen.RecordReference`. There is nothing to extend.
- Knowledge-estate packages (assertion, understanding, understandingevent)
  own meaning *records*, not cross-cutting analytical signals. Placing
  tension in any one of them would privilege one derivation surface — the
  same scope error as AP-1 in another guise.

### AP-4 `internal/governance` / `internal/reeval` — REJECTED

- Governance consumes tension as advisory input. Under ADR-0124 D-3
  (propose/decide split), the deciding side must not manufacture the evidence
  it decides upon. Derivation inside governance would break that discipline.
- `internal/reeval` owns the governance *routing* pattern of record — it is a
  consumer of tension signals, not their source.

### AP-5 other candidates assessed

- `internal/assessment` (which already names a **dissonance** surface):
  dissonance is a distinct F:7:1 construct with its own posture; co-locating
  tension there would couple unrelated assessment machinery and blur the
  tension/dissonance boundary drawn in TD1 §4. Rejected.
- `internal/confidence`: confidence is an *input axis* to tension, not its
  home; placing tension in the confidence package would invert the input
  relationship. Rejected.

## 5. Placement Recommendation

**Create `internal/tension`** as a foundational leaf package, if and only if
implementation is authorised by a future act (TD10). The package would:

- define the Tension type per TD1 §3;
- provide deterministic per-axis derivation functions over `store.Store`
  snapshots and `contract/gen` record references;
- never persist (unless a future act separately authorises evidence-snapshot
  emission through the admission pipeline);
- be imported by `internal/synaptic`, `internal/synthesis` (via
  `internal/generation` carriage types), `internal/reeval`, and the CLI
  surfaces (`cmd/lattice`, `cmd/lrv`) as adoption proceeds.

The existing `cmd/lrv/provider_llm.go:173` disclosure obligation
("disclose the tension in EXPLANATION — never reconcile it away") is the
contract a future implementation would mechanically realise for the
Understanding axis.

AC-T3 (correct architectural layer identified): SATISFIED — AP-2.
AC-T8 (codebase placement justified against real structure): SATISFIED — §4.

# TD3 — Ownership and Stewardship Analysis

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Packages: TD-WP5 (Tension Taxonomy), TD-4 (Ownership Analysis)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

Determine whether Tension may arise from assertions, relationships, engrams,
understandings and governance activity; produce the tension taxonomy; and
assign ownership boundaries for each.

## 2. Tension Taxonomy (TD-WP5)

```
Tension (operational primitive — derived analytical signal)
 ├─ Assertion Tension
 │    opposing evidence chains for one assertion;
 │    confidence reversal across sources (I05 CE-3 posture)
 ├─ Relationship Tension
 │    supports vs contradicts across the same participants;
 │    provenance divergence for one relationship claim;
 │    sub-conflict pressure (below or beside the contradiction form)
 ├─ Understanding Tension
 │    divergent understanding outcomes for the same reasoning goal;
 │    MPV posture disagreement (disclosure obligation,
 │    cmd/lrv/provider_llm.go:173);
 │    digest divergence-of-record (TD-SYN-7 posture)
 ├─ Governance Tension
 │    repeated unresolved review of the same claim;
 │    repeated escalation without decision;
 │    competing trusted sources held open (I05 CE-2 posture)
 └─ Definition Tension (historical only — F:12 senses; not an
      operational axis; see TD8 for reconciliation)
```

Definition Tension is deliberately *not* an operational axis: it is the
F:12 sense family (programme tension, architectural tension T-6,
`concept:tension`), which remains untouched historical doctrine (TD8).

## 3. Per-Domain Ownership Analysis

### 3.1 Assertions

**May tension arise?** Yes. Two evidence chains for one assertion (I05 CE-1
conflicting evidence posture), and confidence reversal (0.92 → 0.12, CE-3)
create unresolved opposition across the assertion's scope.

**Derivation surface:** the assertion/knowledge estate packages read
assertion records and evidence references. Derivation is read-only over
record state.

**Ownership:** no stewardship service owns assertion tension as a domain
concern. The primitive (per TD2) is foundational; the assertion domain
*derives* it. Governance consumes it. No ownership change is made to the
assertion record classes.

### 3.2 Relationships

**May tension arise?** Yes — the most-developed case. SYN-TP1 established
that relationship confidence, strength, lifecycle and contradiction state are
Synaptic-owned (F:3 §7/§8), and that relationship tension is quantified
pressure below or beside the contradiction form.

**Derivation surface:** **Synaptic** (per the preserved SYN-TP1
determination). `classifyAgainstGraph` already computes the needed
primitives (participant-set equality, confidence deltas, negation-family
crossings); `ListContradictions` and impact assessment already expose the
conflict footprint ("claims in tension", trace.go:242).

**Ownership:** Synaptic owns *relationship tension derivation*; the primitive
itself is foundational (TD2). Synaptic proposes tension signals data-only
(`executed: false, grants: false`, ADR-0124 D-3).

### 3.3 Engrams / Engram Candidates

**May tension arise?** Yes, but only via their inputs. An engram candidate is
formed from understanding over knowledge under declared conditioning; tension
arises when the *understanding* that seeded the candidate diverges across
perspectives or providers, or when the candidate's evidence base carries
assertion or relationship tension.

**Boundary discipline (ratified, unchanged):** Engram Candidates are never
directly consumed (DESIGN-04 D-6); accepted engrams participate only when
explicitly declared. Tension derivation over engram state must not become a
path for candidate consumption. Derivation over an *accepted* engram's
recorded evidence is admissible; derivation over a *candidate* engram is
admissible only by the stewardship service that owns the candidate
(Synthesis), data-only.

**Ownership:** Synthesis derives understanding/engram-adjacent tension; the
candidate ownership model is not reopened.

### 3.4 Understandings

**May tension arise?** Yes. MPV posture disagreement is already a live
disclosure obligation at the provider boundary (provider_llm.go:173 —
"disclose the tension in EXPLANATION — never reconcile it away"), and replay
digest divergence is already treated as "a divergence of record — reported,
never repaired" (TD-SYN-7). Both are unresolved-opposition postures over
understanding state.

**Derivation surface:** Synthesis (via the generation carriage types —
`Conditioning`, `PerspectiveCarriage`, digest comparison in replay).

**Ownership:** Synthesis derives understanding tension. The LRV disclosure
obligation becomes, on any future implementation, a mechanical realisation of
the primitive's Understanding axis rather than prose-only contract.

### 3.5 Governance

**May tension arise?** Yes. Repeated review of the same claim, repeated
escalation without decision, and competing trusted sources held open (CE-2)
are governance-activity tensions.

**Derivation surface:** governance record state (decision records,
governance routing events). Derivation is read-only.

**Ownership:** governance **consumes** tension; it never derives its own
deciding evidence (ADR-0124 D-3). The reeval governance-routing pattern is
the consumer-side integration point of record.

## 4. Ownership Boundary Summary

| Domain | May tension arise | Derivation surface | Steward of the signal | Governance role |
|---|---|---|---|---|
| Assertion | Yes | knowledge-estate packages (read-only) | Deriving surface; primitive is foundational | Consumer (advisory) |
| Relationship | Yes | **Synaptic** (SYN-TP1 preserved) | Synaptic, data-only proposals | Consumer (advisory) |
| Engram (candidate) | Only via inputs | Synthesis only, data-only | Synthesis | Consumer (advisory) |
| Engram (accepted) | Yes, over declared evidence | Synthesis / declared consumers | Deriving surface | Consumer (advisory) |
| Understanding | Yes | **Synthesis** | Synthesis | Consumer (advisory) |
| Governance activity | Yes | governance record state (read-only) | Primitive (foundational) | Consumer (advisory) |
| Primitive itself | — | `internal/tension` (future act) | No stewardship service; infrastructure | Consumer (advisory) |

## 5. Stewardship Determination

Tension has **no stewardship service of record**. It is a foundational
primitive whose signals are *derived by* the domain services and *consumed
by* governance as advisory input. This is the same ownership posture as the
Repository Index (owned by the persistence layer, authoritative for nothing)
and the Understanding Event signal envelopes (owned by the event construct,
stewarded by nothing).

No existing ownership boundary is reopened, altered or weakened by this
determination: Synthesis ownership (C-2, binding), Governance decision
authority (C-3), and the Synaptic relationship plane (I05) all remain intact.

AC-T4 (stewardship ownership explained): SATISFIED.

# TD4 — Persistence and Replay Analysis

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-WP7 (Persistence Investigation)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

Determine whether Tension should be Persisted (P-1), Derived (P-2), Cached
(P-3) or Recreated On Demand (P-4), and establish the replay and recovery
doctrine that follows.

## 2. Determination

**Persistence Doctrine: P-2 Derived — recreated on demand from authoritative
record state. Tension is never a persisted authoritative record. Stored
snapshots of derived tension, where operationally useful, are evidence
artefacts only — never authority.**

This follows the two precedents of record:

- **Repository Index (IDX):** "a derived, non-authoritative, rebuildable
  artefact... The index never becomes a record."
- **Contradiction Entity disclosure:** the estate already labels derived
  first-class analytical artefacts as such ("contradiction entity: derived,
  first-class, both claims retained").

It also honours SYN-TP1's binding conditions: derived and recreatable only;
governance-side registration remains authoritative; data-only proposals
(ADR-0124 D-3).

## 3. Evaluation Against Criteria

| Criterion | Assessment under P-2 |
|---|---|
| **Replay** | Strongest possible. Derivation is a pure function of persisted inputs; replay recomputes the tension byte-stably from the same store state. No replay object depends on a tension record existing. |
| **Recovery** | Strongest possible. Recovery = restore record state; tension self-reconstitutes on next derivation. A lost/corrupted derived snapshot costs nothing authoritative. |
| **Auditability** | Strong. The tension's provenance field carries the full derivation inputs (record references + digests) and the derivation function identity + revision, so *how* a magnitude was produced is always reconstructible. |
| **Determinism** | Required. Derivation functions must be deterministic over declared inputs — the same inputs produce the same magnitude, always. Non-deterministic inputs are invalid derivation inputs (TD5). |
| **Governance burden** | Minimal. Governance reviews records, not derived signals. A tension signal can never be "accepted" — only the underlying opposition can be adjudicated, which resolves the tension as a side effect. |
| **Storage cost** | Zero authoritative cost. Optional materialised snapshots (P-3 caching) are permitted as operational convenience/evidence, carrying no authority and never required for correctness. |

## 4. Why Not the Alternatives

**P-1 Persisted (authoritative record class):** would create a new record
class — not authorised by this act and not warranted by the evidence. It
would also invert resolution: under P-1, tension could persist after the
underlying opposition is adjudicated (the record outliving its cause), or
disappear while the opposition persists. P-2 makes resolution definitionally
state-driven (TD1 §5). A persisted authoritative tension would also need its
own admission, governance and preservation treatment — cost without benefit,
since it is fully recomputable.

**P-3 Cached as primary:** caching is permitted only as a *secondary*
optimisation of P-2 (evidence-grade snapshots). A cache that cannot be
rebuilt is not doctrine.

**P-4 Recreated On Demand (as distinct posture):** subsumed — P-2 *is*
recreation on demand, stated with the derivation-function discipline that
P-4 alone does not require.

## 5. Replay Doctrine

Two replay postures apply, mirroring the ratified two-tier model (DESIGN-04
D-7):

**R1 — Deterministic recompute (the default).** All four operational axes
(Assertion, Relationship, Understanding-state, Governance-state) derive
tension deterministically from record state. Replay = recompute; the result
must be byte-stable for the same inputs and the same derivation revision.
The derivation revision lives in the tension's provenance field, so a
historical magnitude is always explainable against the function version that
produced it.

**R2 — Witnessed disclosure (live provider surfaces only).** The
Understanding axis includes provider-facing tension disclosure
(`provider_llm.go:173`). A live provider's *disclosed* tension is witnessed
evidence (part of the materialised request/response evidence set per
IMPLEMENTATION-04 doctrine), not recomputed content. No provider is required
to be deterministic to participate in R2. Replay object: the witnessed
disclosure as recorded.

## 6. Interaction With Existing Doctrine

- **Replay doctrine (IMPLEMENTATION-04):** unchanged. Tension adds no replay
  obligations to existing fixtures; derived recomputation is additive.
- **Recovery doctrine:** unchanged. Recovery never depends on derived state.
- **Iceberg preservation:** unchanged. Nothing tension-shaped is preserved,
  because nothing authoritative is created. Evidence snapshots, if emitted,
  enter through the certified admission pipeline as records of evidence —
  and would require separate authorisation (not granted here).
- **Governance doctrine:** unchanged (TD6).
- **ADR-0124 D-3 (propose/decide):** preserved. Deriving services may propose
  tension signals data-only.

AC-T5 (persistence doctrine determined): SATISFIED — P-2.
Replay requirements determined: SATISFIED — §5 (feeds ADR-T7 of the ADR).

# TD5 — Derivation Model Assessment

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-WP6 (Derivation Model)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

Assess every candidate derivation input for the Tension primitive and
determine which are legitimate, which are not, and which are conditional —
with reasons grounded in the definition (TD1 §3) and in recorded programme
evidence.

## 2. Governing Rule

A derivation input is legitimate only if it contributes to satisfying
N-1..N-5 (TD1 §3): ≥ 2 meaning-bearing elements, opposing directional
influence, shared scope, unresolved adjudication, deterministic derivability.
Any input that can "create" tension without opposition is invalid — it
describes uncertainty, incompleteness or mere state, not tension.

## 3. Derivation Matrix

| Input | Verdict | Reason |
|---|---|---|
| **Relationship contradiction** (declared supports vs contradicts) | **Valid** | The canonical opposition form. Contradiction is the specialised, declared case of tension (TD1 §4); the contradiction pair is an opposing element set with shared participants. Evidence: I05 battery CE legs; `NegationOf` / `NegationPairs` classification. |
| **Support/opposition ratio** | **Valid** | Quantifies directional influence across a scope (N-2). The sub-conflict form SYN-TP1 identified: pressure below or beside the contradiction threshold. |
| **Understanding divergence** (digest divergence-of-record, MPV posture disagreement, candidate divergence) | **Valid** | Two understanding outcomes exert opposing influence over the same reasoning goal (N-1..N-3). Already live as disclosure obligation (provider_llm.go:173) and replay posture (TD-SYN-7 "divergence of record — reported, never repaired"). |
| **Governance churn** (repeated review / repeated escalation of the same claim) | **Valid** | Repeated unresolved review is opposing-influence-over-time on one governance question (N-4 unresolved). Forms the Governance axis (TD3 §3.5). |
| **Confidence reversal** | **Valid (conditional)** | Valid when the reversal is *across sources or revisions over the same scope* (0.92 → 0.12, I05 CE-3 — the delta is the opposition). Invalid as "low confidence": a single low-confidence element is uncertainty, not tension. The `ReversalDelta` posture is the natural threshold form. |
| **Provenance divergence** | **Valid (conditional)** | Valid when competing provenance chains attach to the *same claim* (CE-7 posture — chains retained, no collapse). Invalid when provenance merely differs across unrelated artefacts (no shared scope, N-3 fails). |
| **Strength** | **Conditional** | Never sufficient alone; legitimate only as one side of an opposing pair (strength asymmetry between supports and contradicts elements). Contributes to magnitude, not to existence. |
| **Temporal instability** | **Conditional** | Valid only for *overlapping* declared windows on the same participants. Disjoint windows are TemporalDistinct by ratified I05 classification (CE-4) — a distinction, not an opposition. Temporal instability contributes to relationship/assertion tension magnitude only where the temporal forms conflict. |
| **Revision chains** | **Conditional** | Valid when revision history shows directional reversal on the same claim (the record contradicts its own past). Invalid as "revisions exist": revision is normal lifecycle, not opposition. |
| **Absence / missing data** | **Invalid** | Incompleteness (TD1 §4). Missing elements cannot oppose; N-1 requires ≥ 2 present elements. |
| **Low confidence alone** | **Invalid** | Uncertainty (TD1 §4). No opposition exists. |
| **Multiple valid interpretations without recorded opposition** | **Invalid** | Ambiguity (TD1 §4). Interpretive plurality without opposing records of record fails N-2. |
| **Adjudicated opposition** | **Invalid** | N-4: governance-adjudicated opposition is *resolved* tension. Derivation functions must classify resolved opposition as resolved (magnitude 0 / status resolved), never as active tension. |
| **Undeclared/phantom references** | **Invalid** | Fail-closed doctrine (I05 / IMPLEMENTATION-04): phantom inputs are refused, never derived over. |

## 4. Derivation Function Discipline

Regardless of axis, every derivation function shall:

1. be a **pure function** of declared record state — same inputs, same
   magnitude, byte-stable;
2. carry the **derivation function identity + revision** in the tension
   provenance, so historical magnitudes remain explainable (TD4 §5 R1);
3. classify **resolved opposition as resolved** — never emit active tension
   from adjudicated state;
4. **fail closed** on phantom, stale, drifted or visibility-restricted
   inputs (the IMPLEMENTATION-04 negative-validation posture applies to
   derivation inputs);
5. derive **within declared scope only** — no corpus widening (the I05/IN04
   boundary applies to tension derivation exactly as it applies to
   understanding formation).

## 5. Determination

The valid input set is: relationship contradiction, support/opposition ratio,
understanding divergence, governance churn, plus the conditional set
(confidence reversal across sources, provenance divergence over one claim,
strength-as-pair-member, overlapping temporal conflict, directional revision
reversal). Everything else is invalid or resolved-state.

AC-T6 prerequisite inputs established: SATISFIED.

# TD6 — Governance Interaction Assessment

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-WP8 (Governance Interaction)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Question

Determine whether tension **informs** governance, **influences** governance,
**drives** governance, or **blocks** governance.

## 2. Determination

**Tension informs governance. It is an advisory signal. It never influences,
drives or blocks a governance decision.**

The Authority stated it "expects strong justification for any position
beyond: advisory signal." No such justification exists — and the evidence
runs strongly the other way:

1. **ADR-0124 D-3 (propose/decide split), binding.** The deriving side may
   propose; only governance decides. If tension *influenced* decisions, the
   deriving service would be manufacturing decision-shaping evidence —
   exactly the discipline the propose/decide split exists to prevent.
   SYN-TP1 condition 2 already pins this: Synaptic may propose tension
   signals data-only (`executed: false, grants: false`).
2. **The primitive is derived, non-authoritative (TD4).** An advisory status
   is the only status consistent with a signal that carries no authority and
   is recomputable at will. Granting an authoritative, recomputable artefact
   influence over decisions would let a cache shape doctrine.
3. **Stewardship boundaries are closed (I05, DESIGN-04 dispositions).**
   Governance owns admissibility (C-3, binding). Tension does not evaluate
   admissibility — it measures unresolved opposition *below* the point where
   admissibility evaluation begins.
4. **Contradiction doctrine already draws this line.** Contradiction
   surfacing (I05) *proposes* escalation postures; governance classifies.
   Tension sits strictly beneath that line: sub-conflict pressure, offered
   for visibility, never for determination.

## 3. Interaction Model (what "informs" means, precisely)

Permitted governance interactions of tension:

- **TI-1 Visibility.** Tension may be surfaced to governance as part of the
  evidence landscape of a claim (alongside contradictions, confidence and
  provenance).
- **TI-2 Routing hint.** Tension magnitude may *support* a routing posture
  (e.g. review-required vs escalation) as one recorded input among the
  declared policy inputs — the routing decision itself remains governed by
  the policy of record (synaptic Stage-4 policy; reeval governance routing).
  The tension contributes signal; the policy decides.
- **TI-3 Impact assessment input.** Downstream impact assessment (CE-6
  posture — "downstream impact visible, impact assessment recorded") may
  include tension as a derived observation in the impact map.
- **TI-4 Escalation prompt.** Tension may prompt a human reviewer's
  attention (an explanation field, a review flag) without altering the
  classification space.

Prohibited interactions:

- **PX-1** Tension may not add, remove or alter governance outcomes
  (auto-accept / review / escalation / rejection classes are policy-owned).
- **PX-2** Tension may not gate, veto, defer or block any governance
  decision, admission, promotion or handoff.
- **PX-3** Tension may not appear as a *deciding* element in any governance
  record's acceptance basis. Where tension was considered, it is recorded as
  considered-context, not as basis.
- **PX-4** Tension may not be manufactured by the deciding side
  (governance-derived tension used as deciding evidence violates ADR-0124
  D-3).

## 4. Resolution Discipline

Because governance is the only resolver (TD1 §5): when governance adjudicates
the underlying opposition, tension resolves as a side effect of recorded
state — never by a governance act *upon* the tension signal itself. There is
no "accept tension" or "reject tension" operation; there is only adjudication
of the underlying elements.

## 5. Determination

Governance interaction determined: **informs governance (advisory signal)**
under interactions TI-1..TI-4, with prohibitions PX-1..PX-4.

AC-T6 (governance interaction determined): SATISFIED.

# TD7 — Service Interaction Matrix

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-7 (Service Integration Analysis, including the commission's
expanded candidate matrix)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Service Roles

Legend (per commission): **D** = Derives · **S** = Steward · **P** =
Participant · **C** = Consumer · **H** = Host · **N** = Not Participating.

| Service | Producer | Consumer | Steward | Notes |
|---|---|---|---|---|
| RegistryHub | No | Possible | No | May expose definitional records; registry family definitions may carry definitional tension as context only. |
| Pathfinder | Possible | Yes | No | Discovery pressure may surface tension candidates (corpus-scoped); discovery influence remains CF-PFR-2, NOT ESTABLISHED — Pathfinder shall not silently promote that finding. |
| Synaptic | Yes | Yes | No (derives relationship tension; proposes data-only) | Relationship-tension derivation surface of record (SYN-TP1 preserved). `classifyAgainstGraph`, `ListContradictions`, impact map already compute the primitives. |
| Synthesis | Yes | Yes | No (derives understanding tension) | Understanding-axis derivation surface: MPV posture disagreement (provider_llm.go:173 disclosure), replay divergence-of-record (TD-SYN-7), generation carriage types. Engram candidates never directly consumed (DESIGN-04 D-6 unchanged). |
| Governance | No | Yes | No | Advisory consumer only (TD6 TI-1..TI-4; PX-1..PX-4). Governance activity itself is a valid tension *source* (Governance axis, TD3 §3.5) but governance never derives its own deciding evidence (ADR-0124 D-3). |
| Lattice (persistence) | No | Possible | No | Hosts authoritative record state from which tension is derived; hosts no tension record class (P-2 doctrine, TD4). |
| Iceberg | No | Possible | No | Preservation/replay support only; nothing tension-shaped is authoritative, so nothing tension-shaped is preserved (TD4 §6). |
| `internal/tension` (future) | Yes (primitive) | — | No | Foundational leaf package (TD2 AP-2); infrastructure, not a stewardship service. |

## 2. Expanded Candidate Matrix (per commission)

| Tension Type | Registry | Pathfinder | Synaptic | Synthesis | Governance | Lattice | Iceberg |
|---|---|---|---|---|---|---|---|
| Assertion | N | P | P | P | C | H | H |
| Relationship | N | P | D/S¹ | P | C | H | H |
| Understanding | N | P | P | D/S¹ | C | H | H |
| Governance | N | N | P | P | D/S¹² | H | H |
| Definition (historical) | N | N | N | N | C | H | H |

¹ **S is used in the restricted commission sense only** — the deriving
service "stewards" the *derivation surface* for its axis. No service stewards
tension itself: the primitive is foundational and has no stewardship service
of record (TD3 §5). This is the single deliberate correction to the
commission's candidate matrix, made for consistency with TD3.

² Governance derives nothing for its own decisions; Governance-axis tension
is derived *over* governance record state by the primitive/readers, and
governance only consumes. The D marker denotes the derivation surface's
domain location, not a governance act.

## 3. Integration Notes Per Service

- **Synaptic:** on any future implementation, relationship-tension derivation
  wraps existing machinery (`NegationOf`, conflict classification, `ReversalDelta`,
  `AcceptanceFloor`) rather than duplicating it. SYN-TP1 conditions 1–5 all
  hold.
- **Synthesis:** the provider disclosure obligation
  (`cmd/lrv/provider_llm.go:173` — "disclose the tension in EXPLANATION —
  never reconcile it away") becomes the mechanical contract of the
  Understanding axis. The `cmd/lrv/main.go:673` rule ("comparative verdicts
  are derived from recorded journal digests only — no divergence is narrated
  into existence") is preserved verbatim in spirit: understanding tension is
  derived from recorded divergence, never narrated.
- **Governance:** reeval's `governanceRouting` / `routingDestination` is the
  consumer-side integration point of record. No policy change is made or
  implied by this act.
- **Lattice / Iceberg:** read-only host posture; no new record classes; no
  persistence changes (P-2).
- **RegistryHub / Pathfinder:** non-participants today; "Possible" consumer
  status is future-scoped and requires its own authorisation.

## 4. Determination

Service responsibilities are defined per §1–§3. No service's existing
ownership, boundary or doctrine is altered by this matrix.

AC-T7 (service responsibilities defined): SATISFIED.

# TD8 — Historical Doctrine Reconciliation Report

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-WP2 (Historical Doctrine Review)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11
Evidence basis: full corpus sweep of chorais (ECOS-F estate, platform-decisions, docs/adr) — see investigation record; every substantive occurrence classified per the commission's required scheme.

## 1. Existing Senses of Tension (Finding)

The programme uses "tension" in **four coexisting senses**, of which one is
formally reconciled and three are informal:

| Sense | Where ratified | Domain |
|---|---|---|
| **S-1 Protected concept `concept:tension`** | ECOS-F-12-0-d4 §2.2 (terminology reconciliation, carried as Annex D TD-2) | Knowledge-semantics; Level-2 derived-semantic-construct working position; Level 3 deferred; interview closed unresolved (TR-8: criteria A–D candidate-necessary, criterion E unresolved, joint sufficiency unestablished, all four provenance-backed counterexamples Missing) |
| **S-2 Architectural tension** | F:12 commission classification class T-6 (D-1 §1); used throughout ADR-0146/0150 | Commission analysis classification |
| **S-3 Programme tension** | F:12 D-5 tension register preamble ("open design pressures, evidence gaps, unproven hypotheses and governance exposures that do not take the contradiction form") | Programme-review artefacts |
| **S-4 Runtime disclosure sense** | `cmd/lrv/provider_llm.go:173` ("disclose the tension in EXPLANATION — never reconcile it away") + synaptic trace language ("claims in tension", trace.go:242) | Informal — connected to no ratified record |

The usage rule "bare word = programme sense in tranche records;
`concept:tension` for the protected concept" (D-4 §2.2) exists but is
recorded as *proposed, not self-effectuating* (TMR-4, Analysis/Recommendation
grade).

**TR-8 posture (must be honoured):** DORMANT-BY-RECORD; no request opened or
approved; execution gate closed; reopening only on materially new evidence;
the future-capability observation (runtime identification/derivation of
tension) is *preserved*, and TEN-03's review route has "no recorded
recipient", TEN-02 records no Tension-specific semantic authority identified.

## 2. Occurrence Classification (required output)

Every substantive occurrence classified per the commission's scheme
(design / semantic / relationship / governance / other). Headline counts:

| Classification | Representative occurrences |
|---|---|
| **Design Pressure** | knowledge-foundations C-R8 (IA-06 vs IA-07/08 evidence-chain tension, "accepted design risk"); PSU-006 L1028 & PSU-007 L864 (degradation postures vs fail-closed doctrine); registry-families T-3/T-4 + L806 (flattened-mirror mesh posture vs ratified doctrine); ADR-0150 (evidence-chain design tension d5 CX-1 → F:13 obligation FE-2(k); primary tension T-4; secondary tension T-6); ADR-0146 (T-6 design-space tension, ANSWERED; residual TR-10); ADR-0149 (TR-10 architectural component determined, tension REMAINS OPEN routed to GOV; TR-2 content boundary RESOLVED); ADR-0153 (AF-09 tension resolved by layering) |
| **Semantic Pressure** | registry-identity-addressability L200/L208/L412 (query alias & shorthand locator vs Registry Owns Meaning honesty); external-concepts ED-31 vs PSU-008 maturity wording; ADR-0132 (five-outcome taxonomy vs re-eval pipeline documentary tension) |
| **Governance Pressure** | registry-families T-1 (identity issuance unratified, F10-OQ1/F10-FC8); ADR-0146 L968 (TR-10 owned by :12:5/:12:7, positive attribution owned by GOV); ADR-0136 L1404 (two-record tension — governance records exempt from knowledge lifecycle but subject to governance-act disposal) |
| **Relationship Pressure** | S-4 runtime disclosure sense (provider EXPLANATION tension between perspective truth models; synaptic "claims in tension") — the closest ancestor of the operational primitive |
| **Other** | negative assertion registry-families T-2 ("a point of alignment, not tension"); file-name citations of `ECOS-F-12-*-d5-contradiction-and-tension-disposition.md`; systemic "ex**tension**" substring pollution (overcounts any automated sweep — noted as an audit hazard, not reconciled per-occurrence) |

## 3. Do Multiple Meanings Exist? (Yes — and they do not conflict in substance)

- The F:12 senses (S-1..S-3) are already reconciled *among themselves* by
  D-4 §2.2's three-senses table. The register's own preamble confirms the
  boundary: contradictions are pairs of recorded positions that cannot both
  be canonical; tensions are the non-contradiction-form pressures.
- **S-4 is unreconciled** — it lives in prose only.
- **The operational primitive defined by this act is a fifth, new sense**
  (S-5) — deliberate, separately commissioned, and defined in TD1.

One boundary instability is recorded: ADR-0150 shows the
contradiction/tension boundary is *authority-movable* (contradiction entry
C-12 was CLOSED-BY-RECLASSIFICATION as "a lifecycle-adjacent tension rather
than a flat contradiction"). The boundary is real but re-drawable by
Authority act. The primitive's definition (TD1 §4) is stated so that such
re-classifications remain governance acts on *records*, never changes to the
derivation posture.

## 4. Normalisation Recommendations (required output)

**NR-1 — S-5 (the operational primitive) is defined and named.** Unqualified
**Tension** in runtime and WS-G records means the TD1 definition. This usage
rule is proposed for ratification with the ADR-TENSION-001 acceptance.

**NR-2 — S-1..S-3 remain untouched.** F:12 records are historical; the
D-4 §2.2 usage rule continues to govern tranche-history documents. No F:12
record is reinterpreted, reopened or rewritten. TR-8 remains DORMANT-BY-RECORD.

**NR-3 — TR-8 linkage, explicitly recorded (not silent).** The operational
primitive *realises the future-capability observation preserved in TR-8*
(runtime identification/derivation of tension) under this separately
commissioned definition act. This act does **not** reopen the TR-8 Level-3
gate, does not resolve criterion E, and does not constitute the
"materially new evidence" trigger for TR-8 reopening — it is an
independently commissioned capability track. TEN-03's unrecorded review
route: this act is recorded as the recipient of record for the
definition-side review concern.

**NR-4 — S-4 is subsumed on implementation.** The provider disclosure
obligation and the "claims in tension" trace language become realisations of
the primitive's Understanding and Relationship axes. Until implementation,
S-4 prose remains valid as-is (no retroactive re-reading of accepted
evidence).

**NR-5 — Disambiguation markers of record.** For documents produced after
this act: `Tension` (capitalised, unqualified) = S-5 operational primitive;
`concept:tension` = S-1 protected dormant concept; "architectural tension /
design tension (T-6)" = S-2; "programme tension" = S-3. Bare lowercase
"tension" in prose remains ordinary English where context makes the sense
unambiguous.

**NR-6 — Substring-pollution hazard recorded** for any future automated
sweeps (word-boundary matching required; "extension" false positives).

## 5. Determination

Multiple meanings of tension exist (four historical senses + the new
operational primitive). They are reconciled without conflict by the usage
rules NR-1..NR-5. No historical record is invalidated. The F:12 tension
register remains the authoritative home of S-3; this act becomes the
authoritative home of S-5 (pending Authority ratification of ADR-TENSION-001).

AC-T1/A underpinnings satisfied; normalisation recommendations produced as
required by TD-WP2.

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

# TD10 — Implementation Recommendation

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-WP9
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Determination

**IMPLEMENTATION RECOMMENDED.**

Not "required" and not "no implementation": nothing in the current runtime is
broken or dishonest without it, but the programme has now ratified the
definition, the placement, the persistence posture and the governance
interaction, and the remaining value is operational unification of behaviour
that currently exists as four disconnected informal mechanisms.

## 2. Justification

**Why not NO IMPLEMENTATION REQUIRED.** The primitive is now formally defined
(TD1), placed (TD2), persistence-doctrined (TD4) and governance-bounded
(TD6). Leaving it unimplemented would leave four live informal mechanisms
without a common contract:

1. the provider disclosure obligation (`cmd/lrv/provider_llm.go:173`) —
   prose contract, no mechanical realisation;
2. the replay divergence-of-record posture (TD-SYN-7) — behaviour without
   the signal name;
3. the synaptic "claims in tension" trace/impact language (trace.go:242,
   cmd/lattice/synaptic.go:303) — prose within one service only;
4. the TR-8 preserved future-capability observation — a recorded, dormant
   expectation with no runtime counterpart.

Each is honest today. Together they are the primitive, fragmented. The
definition act exists precisely so that a future implementation can unify
them under one deterministic contract instead of letting them diverge.

**Why not IMPLEMENTATION REQUIRED.** No acceptance gate, fixture, doctrine
or disposition depends on the primitive existing. All I05/I04 behaviour is
complete and accepted without it. The commission explicitly requires that
placement be resolved *before* implementation authority is granted — it has
now been resolved — but nothing makes the capability load-bearing.

## 3. What a Future Implementation Would Deliver

Scoped to the ratified model (per TD1–TD9, no scope creep):

1. **`internal/tension`** — leaf package (contracts + store only), Tension
   type per TD1 §3, deterministic per-axis derivation functions per TD5,
   fail-closed on invalid inputs, resolved-state classification per TD5 §4.
2. **Axis integration, one surface at a time, each under its own authorising
   act or explicit extension:**
   - *Relationship axis* — wrap existing synaptic machinery
     (`NegationOf`, conflict classification, `ReversalDelta`); SYN-TP1
     conditions 1–5 hold verbatim.
   - *Understanding axis* — mechanically realise the provider disclosure
     obligation; preserve `cmd/lrv/main.go:673` ("no divergence is narrated
     into existence") as the derivation discipline.
   - *Governance axis* — derived over governance record state; consumed
     advisory-only per TD6.
   - *Assertion axis* — evidence-chain divergence over assertion records.
3. **Replay** — R1 deterministic recompute (byte-stable), R2 witnessed
   disclosure for live providers (TD4 §5).
4. **No new record classes. No persistence. No governance policy change. No
   CLI surface unless separately authorised (SYN-X10 discipline applies).**
5. **Fixture discipline.** No existing fixture (FX-A..FX-F, EX-SUN, I05
   battery estates/evidence) is regenerated. New tension-specific evidence
   would be genuinely new behaviour and may create new evidence under the
   journal-evidence-reuse doctrine.

## 4. Risks if Implemented Without Further Commission

- **Scope creep into governance influence** — prohibited by TD6 PX-1..PX-4;
  any breach is a rollback gate.
- **Corpus widening during derivation** — prohibited by TD5 §4(5); the
  IMPLEMENTATION-04 no-widening threshold applies.
- **Silent persistence** — prohibited by TD4 P-2; snapshots require separate
  authorisation.
- **TR-8 conflation** — the primitive must not be presented as resolving
  `concept:tension` criterion E or reopening the Level-3 gate (TD8 NR-3).

## 5. Suggested Programme Sequence

```
TENSION-DEFINITION-01 (this act)
        ↓
ADR-TENSION-001 (candidate ADR — Authority review)
        ↓
AUTHORITY ratification / disposition
        ↓
TENSION-IMPLEMENTATION-01 (axis-scoped; relationship axis first,
preserving SYN-TP1 conditions)
```

IMPLEMENTATION-05-DISPOSITION-01 remains paused and is unaffected: upon
issuance it accepts the Synaptic realisation as executed; the primitive, if
later implemented, *wraps* the accepted relationship machinery and changes no
accepted behaviour.

## 6. Determination

Implementation recommendation produced: **IMPLEMENTATION RECOMMENDED**, with
the rationale, scope and risks recorded above.

AC-T10 (clear implementation recommendation produced): SATISFIED.

# ADR-TENSION-001 — Formalisation of Tension Into Architectural Doctrine

**Status: RATIFIED — AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01 (2026-12-11). Promoted into the canonical architectural doctrine corpus as `docs/adr/ADR-0160-tension-primitive.md` (canonical numbering assigned at ratification). This file is preserved unchanged as the Historical Submission Record; the canonical ADR is the doctrine of record. Definition only. No implementation authority. No runtime modifications. No persistence authority. No package creation authorised.**

**Date:** 2026-12-11
**Source commission:** AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01 (+ TD-WS-01 workspace)
**Evidence base:** TD1–TD10 deliverables of this act; SYN-TP1; ECOS-F-12-0-d4 §2.2; ECOS-F-12-0-d5 tension register (TR-8); I05 battery evidence; runtime code audit.

---

## 1. Problem Statement

Tension appears across the programme — perspective conditioning, MPV, lens
analysis, relationship stewardship, contradiction handling, understanding
formation, governance escalation and provider explanation obligations — yet
no formal doctrine defines it. Four informal senses coexist (TD8): the
protected dormant concept `concept:tension` (Level-2, TR-8
DORMANT-BY-RECORD), architectural tension (T-6), programme tension (the F:12
register), and an unreconciled runtime disclosure sense
(`cmd/lrv/provider_llm.go:173`). Without a formal definition, any future
capability would silently conflate analysis-grade and operational meanings —
the hazard SYN-TP1 explicitly flagged ("any placement determination must
first disambiguate these senses or the extension would silently import F:12's
analysis-grade meaning into operational doctrine").

The primary question of record (TD-WS-01): *Is Tension a foundational
semantic primitive of the ECOS runtime, with Synaptic acting merely as one
derivation surface, or is Tension fundamentally a relationship-domain
concern owned by Synaptic itself?*

**Answer of record: Tension is a foundational semantic primitive. Synaptic
is one derivation surface among several.**

## 2. Definitions

**Tension** is a derived, recreatable analytical signal indicating that two
or more meaning-bearing elements of record exert materially opposing
influence over the same scope of relevance, where neither element has been
governance-adjudicated as inadmissible, and where the opposition is
measurable from recorded state alone by a deterministic derivation function.

Formally (TD1 §3): `{id, scope, elements (≥2), axis, magnitude,
provenance (inputs + derivation identity/revision), status:
resolved|unresolved}`.

Necessary conditions N-1..N-5; axes: Assertion, Relationship, Understanding,
Governance. Sufficient condition: N-1..N-5 satisfied and the derivation
function applied.

**Usage rule of record (NR-1/NR-5):** unqualified **Tension** in runtime and
WS-G records means this primitive; `concept:tension`, "architectural/design
tension (T-6)" and "programme tension" retain their F:12 meanings and
usage rules unchanged.

## 3. Non-Definitions

Tension is **not**:

- **Contradiction** — a declared, binary, surfaced conflict artefact between
  recorded claims (the I05 contradiction-entity form). Tension is the
  quantified, sub-conflict pressure beneath and beside that form. Tension
  generalises what contradiction specialises. Both artefact classes remain
  distinct.
- **Conflict** — a governance-level clash of rules, classifications or
  decisions.
- **Ambiguity** — multiple valid interpretations without opposing records of
  record.
- **Incompleteness** — missing elements; tension requires ≥ 2 present,
  opposing elements.
- **Uncertainty** — single-element confidence deficit; low confidence alone
  never creates tension.
- **Dissonance** — the distinct F:7:1 assessment surface (internal/assessment);
  adjacent concept, separate construct.
- **Governance review** — a process; repeated review is a tension *input*
  (Governance axis), not tension itself.
- **A relationship** — tension does not join records with declared
  semantics; it measures across them.
- **A state of any artefact** — no artefact *is* tense; state is
  tension-free by construction.
- **A governance determinant** — tension never influences, drives or blocks
  a governance decision (§9).

## 4. Taxonomy

```
Tension (operational primitive — derived analytical signal)
 ├─ Assertion Tension      — opposing evidence chains; confidence reversal
 ├─ Relationship Tension   — supports vs contradicts; provenance divergence;
 │                           sub-conflict pressure
 ├─ Understanding Tension  — divergent outcomes for one reasoning goal;
 │                           MPV posture disagreement; digest
 │                           divergence-of-record
 ├─ Governance Tension     — repeated unresolved review/escalation; held-open
 │                           competing sources
 └─ Definition Tension     — HISTORICAL ONLY (F:12 senses; not an
                             operational axis; TD8 reconciliation governs)
```

Derivation-surface ownership: Relationship → Synaptic (SYN-TP1 preserved);
Understanding → Synthesis; Assertion → knowledge-estate readers; Governance
→ derived over governance record state; the primitive itself → foundational
(`internal/tension` if implemented). No stewardship service owns tension.

## 5. Ownership

**May create/derive tension:** the domain services over their own record
state, through the primitive — Synaptic (relationship), Synthesis
(understanding; engram-adjacent only per DESIGN-04 D-6: candidates never
directly consumed, accepted engrams only when explicitly declared),
knowledge-estate readers (assertion), primitive/readers over governance
record state (governance axis). All derivation is data-only.

**May consume tension:** Governance (advisory, TD6 TI-1..TI-4); Pathfinder
and RegistryHub are possible future consumers (requires separate
authorisation); services deriving over their own state may consume their own
signals.

**Stewards tension:** **no service.** Tension is a foundational primitive
with no stewardship service of record — the same posture as the Repository
Index (derived, non-authoritative, rebuildable). Deriving services steward
*their derivation surface* only.

**Governance role:** consumer of advisory signals; sole resolver of the
underlying opposition (resolution is always a side effect of adjudicating
elements, never an act upon the signal).

**Boundaries preserved without deviation:** Synthesis ownership of
understanding/engram candidate creation (C-2, binding); Governance decision
authority (C-3, binding); Synaptic relationship plane (I05); ADR-0124 D-3
propose/decide; CF-PFR-2 remains NOT ESTABLISHED and shall not be silently
promoted by any tension work.

## 6. Architectural Placement

**Recommended runtime layer: `internal/tension`** (AP-2) — a new foundational
leaf package importing `internal/contract/gen` + `internal/store`
(+ `internal/registryseam` only if evidence-snapshot emission is separately
authorised). Consumers import it: `internal/synaptic`,
`internal/synthesis` (via `internal/generation` carriage types),
`internal/reeval`, and CLI surfaces as adoption proceeds.

Explicit assessment (per commission):

- **`internal/tension` — recommended.** Dependency direction strictly
  downward; matches the established derived-signal precedents (Repository
  Index IDX; Understanding Event Signal Envelopes); preserves the
  sibling-services-never-import-each-other structure; per-axis derivation
  functions are extensible without new packages; purely testable.
- **`internal/synaptic` — rejected as primitive home.** Would force
  assertion/understanding/governance domains to import a relationship
  service (dependency inversion); contradicts the evidence that tension
  arises outside the relationship plane. SYN-TP1's Synaptic determination is
  preserved as scoped to the relationship-tension *derivation surface*, not
  primitive placement.
- **`internal/knowledge` — rejected.** No such package exists; knowledge
  concepts are contract classes in `internal/contract/gen`. Any
  knowledge-estate package would privilege one derivation surface.
- **Governance-side (`internal/governance`/`internal/reeval`) — rejected.**
  The deciding side must not manufacture deciding evidence (ADR-0124 D-3).
- **`internal/assessment` — rejected** (dissonance is a distinct construct;
  co-location blurs the TD1 §4 boundary).

**No implementation is authorised by this ADR.** Creation of
`internal/tension` requires a future implementation act.

## 7. Persistence Doctrine

**Determination: P-2 — Derived; recreated on demand from authoritative
record state. Tension is never a persisted authoritative record, and no new
record class is created.**

Stored snapshots of derived tension, where operationally useful, are
evidence artefacts only (never authority) and, if emitted as records, enter
through the certified admission pipeline under separate authorisation.
Caching (P-3) is permitted only as a secondary optimisation of P-2.

Rationale: tension is fully recomputable (zero authoritative storage cost);
resolution becomes definitionally state-driven (a persisted tension could
outlive its cause or vanish while the opposition persists); recovery never
depends on derived state; no governance burden is created because governance
reviews records, not signals.

## 8. Replay Requirements

Two postures, mirroring the ratified two-tier replay model:

- **R1 — Deterministic recompute (default).** Derivation is a pure function
  of declared record state: same inputs + same derivation revision ⇒
  byte-stable magnitude. The derivation function identity + revision are
  carried in the tension provenance, keeping historical magnitudes
  explainable. Derivation functions must classify adjudicated opposition as
  resolved, and must fail closed on phantom, stale, drifted or
  visibility-restricted inputs (IMPLEMENTATION-04 negative-validation
  posture applies to derivation inputs). Derivation stays within declared
  scope — no corpus widening.
- **R2 — Witnessed disclosure (live provider surfaces).** A live provider's
  disclosed tension (the `provider_llm.go:173` obligation) is witnessed
  evidence within the materialised-request/response evidence set; no
  provider is required to be deterministic to participate in R2. The replay
  object is the witnessed disclosure as recorded.

Existing replay doctrine, fixtures and evidence are untouched; tension adds
no replay obligations to FX-A..FX-F or EX-SUN.

## 9. Governance Interaction

**Tension informs governance. It is an advisory signal. It never influences,
drives or blocks a governance decision.**

Permitted: TI-1 visibility; TI-2 routing hint (tension contributes signal;
the policy of record decides); TI-3 impact-assessment input (CE-6 posture);
TI-4 escalation prompt to human review.

Prohibited: PX-1 altering governance outcomes or classification space;
PX-2 gating/vetoing/deferring any decision, admission, promotion or handoff;
PX-3 appearing as a deciding element in any acceptance basis (considered-
context only); PX-4 tension manufactured by the deciding side.

Resolution discipline: governance is the only resolver; tension resolves as
a side effect of adjudicating underlying elements. There is no
"accept/reject tension" operation.

Justification for the advisory-only posture: ADR-0124 D-3 (binding); the
derived, non-authoritative nature of the signal (a recomputable cache must
not shape doctrine); closed stewardship boundaries (C-3); and the existing
contradiction doctrine, which already places classification with governance
and surfacing with the deriving service — tension sits strictly beneath that
line.

## 10. Future Extension Hooks

Implementation considerations (no approvals granted):

1. **TENSION-IMPLEMENTATION-01** — axis-scoped realisation of
   `internal/tension`; relationship axis first (wrapping existing synaptic
   machinery; SYN-TP1 conditions 1–5 verbatim), then understanding axis
   (mechanically realising the provider disclosure obligation), then
   governance and assertion axes.
2. **New axes** (future record classes) are new derivation functions, not
   new packages; each requires its own authorisation.
3. **Evidence-snapshot emission** (if ever wanted as persisted evidence
   records) requires its own act and admission-pipeline integration.
4. **TR-8 linkage (recorded, not silent):** this ADR realises the
   future-capability observation preserved in TR-8 under a separately
   commissioned definition act. TR-8 remains DORMANT-BY-RECORD; the Level-3
   gate is not reopened; criterion E is not resolved by this ADR. This ADR
   is recorded as the recipient of the TEN-03 definition-side review concern.
5. **Engram boundary:** any engram-adjacent tension derivation must preserve
   DESIGN-04 D-6 (candidates never directly consumed) and the C-2 ownership
   model.
6. **CF-PFR-2 discipline:** discovery-influence remains NOT ESTABLISHED; no
   tension work may silently promote it.
7. **No modification** to `cmd/lrv`, lens behaviour, MPV or conditioning
   behaviour beyond what a separately authorised implementation act states;
   disclosure-prose becomes a mechanical contract only when that act says so.

---

**Acceptance criteria cross-reference (per commission):** ADR-T1 (§2) ·
ADR-T2 (§3) · ADR-T3 (§5, TD7) · ADR-T4 (§6, TD2) · ADR-T5 (§7, TD4) ·
ADR-T6 (§8, TD4 §5) · ADR-T7 (§9, TD6) · ADR-T8 (TD10:
IMPLEMENTATION RECOMMENDED) — all satisfied within this candidate ADR and
its supporting deliverables.
