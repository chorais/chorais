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
