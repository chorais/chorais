**Status: CANDIDATE — COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded. No typing is implemented; the typed contract at PIR-D5 is a recommendation awaiting Authority ratification, per RISK-01 Resolution Determination B and REGISTER-ACT-01-REVIEW-01.**

# LRV-REGISTER-ACT-01-REVIEW-01 — Perspective Interpretation Vocabulary Review

Commission: `AUTHORITY-ECOS-F-15-LRV-REGISTER-ACT-01-REVIEW-01` (filed verbatim at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`). Supersedes the executor pack `LRV-REGISTER-ACT-01-perspective-interpretation-vocabulary-review.md` (executed under the original REGISTER-ACT-01), which proposed the same eight-class core now commissioned for formal review with the Authority-provided PIR-D3 seed. The review begins from the Authority's candidate core; **no self-authorised expansion is performed** — no class is added, removed or merged by this pack.

Runtime state of record: `PerspectiveInterpretations []map[string]any` is a reserved, empty extension point in the realisation — never populated, never consumed, ungated. Nothing below changes that state; all runtime work is deferred until ratification.

---

## PIR-D1 — Interpretation Inventory

**Inventory sources:**

| Source | Finding |
|---|---|
| Runtime reserve (`PerspectiveInterpretations`) | Reserved empty extension point; zero classes ever populated in any executed estate (EX-K1, EX-SUN-R1, EX-P5 deterministic, EX-P5 live) |
| Authority candidate core (REGISTER-ACT-01-REVIEW-01 §3) | 8 classes: Literal · Allegorical · Instrumental · Narrative · Doctrinal · Empirical · Theoretical · Contested |
| Superseded executor pack proposal | Identical 8-class set (convergent with the Authority core) |
| Executed estates | No interpretation class has ever been declared, carried or consumed — the vocabulary is greenfield |

**Inventory conclusion:** exactly **8 classes**, of which **0 are evidenced by execution** (unlike the confidence families, where 8 are execution-evidenced). The vocabulary is proposed-unratified from inception.

**Recommendation on the core (PIR review authority):** **no additions, no removals, no merges.** Every class survives the boundary review at PIR-D3 with a unique discriminator and a counterexample. The distinctness analysis found no pair differing only by wording and no collapse candidate. Extension beyond the core remains **Authority-gated** (recommended ceiling ≤24, consistent with the superseded pack's proposal — a bounded headroom of 16 extension slots so that extension remains a deliberate governance act rather than vocabulary drift).

## PIR-D2 — Interpretation Definitions

One governing axis for the whole vocabulary: **the stance taken toward a statement** — independent of where the statement came from (Confidence Family), how strongly it is held (Confidence Value), what supports it (Evidence Basis), and how it is held (Knowledge Status).

| Class | Definition | Included meaning | Excluded meaning |
|---|---|---|---|
| **Literal** | The intended direct meaning of the statement is claimed as written | Propositional uptake at face value | Symbolic, narrative or utility readings |
| **Allegorical** | Meaning is carried through symbolic representation | Symbolic truth primacy over factual truth | Direct propositional claim |
| **Instrumental** | The statement is used because it is useful, regardless of truth | Utility over correctness | Truth-support as the ground of use |
| **Narrative** | The statement organises experience through story | Explanatory story structure | Bare propositional assertion |
| **Doctrinal** | The statement is derived from a formal doctrine or belief system | Authority derives from doctrine | Observation- or model-derived authority |
| **Empirical** | The statement is supported by observation or measurement | Derived from observed evidence | Model-prior or doctrine-prior derivation |
| **Theoretical** | The statement is derived from an explanatory model | Model precedes complete observation | Direct observation as the derivation source |
| **Contested** | Multiple active interpretations coexist for the statement | Contradiction remains unresolved | Any single settled interpretation |

**Class-coexistence note (Contested):** Contested is a **meta-posture** class — it records that multiple interpretations of a statement coexist. It is the only class that can co-occur with another class; where it occurs, the coexisting classes are recorded alongside it and Contested is recorded as the primary class. This preserves replay determinism (one primary class per interpretation record) without collapsing the coexistence.

## PIR-D3 — Interpretation Boundary Matrix

The Authority's seed matrix is filed verbatim with the act (`AUTHORITY-ECOS-F-15-LRV-REGISTER-ACT-01-REVIEW-01.md`, seed section) and is **adopted unchanged** — every definition, exclusion, neighbour pair, discriminator and example stands. This pack completes the matrix with the elements the seed's Acceptance Checks require but its columns do not yet carry: **counterexamples** (AC-PIR-6) and the **hardest-pair distinctness analysis** (AC-PIR-2).

### Completed matrix (seed columns + counterexample)

| Class | Primary Discriminator (seed, adopted) | Counterexample — statement that is **not** this class | What it actually is |
|---|---|---|---|
| Literal | Claims proposition as written | "The Sun's journey represents renewal." | Allegorical — symbolic primacy, not face value |
| Allegorical | Symbolic truth more important than factual truth | "The Sun rises each day." | Literal — no symbolic primacy |
| Instrumental | Utility over correctness | "The Sun emits measurable radiation." | Empirical — held for truth-support, not utility |
| Narrative | Explanatory story structure | "Fusion occurs in stellar cores." | Theoretical — model derivation, no story structure |
| Doctrinal | Authority derives from doctrine | "The outbreak spreads with the season." | Empirical — observation-derived, not doctrine-derived |
| Empirical | Derived from observed evidence | "Ra governs the Sun." | Doctrinal — doctrine-derived, not observation-derived |
| Theoretical | Model precedes complete observation | "The spectrum shows hydrogen absorption lines." | Empirical — measured, not model-derived |
| Contested | Contradiction remains unresolved | "The Sun is a star powered by hydrogen fusion." (Scientific-Consensus posture) | Settled single interpretation — not Contested |

### Hardest-pair distinctness analysis (AC-PIR-2)

| Pair | Shared surface | Why it is not a collapse |
|---|---|---|
| **Literal ↔ Narrative** | Both can state ordinary-sounding content | Literal claims the proposition *as written*; Narrative organises experience *through story structure*. A narrative may contain literal claims — the classes classify different stances, and both can be recorded |
| **Narrative ↔ Allegorical** | Both are non-literal story-adjacent modes | Narrative's test is *story structure*; Allegorical's test is *symbolic-truth primacy*. A chariot story told as explanatory story is Narrative; the same story read as meaning renewal is Allegorical |
| **Doctrinal ↔ Theoretical (class)** | Both are non-observational derivations | Doctrinal authority derives from *doctrine*; Theoretical from an *explanatory model*. Distinct derivation sources |
| **Empirical ↔ Literal** | Both can accompany a plainly-worded statement | Literal is about *uptake mode*; Empirical about *derivation source*. "The Sun rises each day" is Literal in uptake; whether it is also Empirical depends on its evidence basis — the classes are independent, not competing |
| **Instrumental ↔ Empirical** | Both concern how a claim is employed | Instrumental holds a claim for *usefulness regardless of truth*; Empirical holds it *because observed*. Mutually exclusive grounds of holding |
| **Contested ↔ every class** | Contested coexists with all | Contested is meta-postural: it records unresolved multiplicity, never replacing the base stance — recorded as primary with coexisting classes listed |

**No pair differs only by wording:** verified — each of the 28 unordered pairs has a stated discriminator or is covered by the independence rule above; no pair required only synonym-level separation.

### Acceptance checks (seed)

- ☑ Each class has one discriminator (seed adopted unchanged).
- ☑ No pair differs only by wording (analysis above).
- ☑ Counterexample present for each class (completed matrix).
- ☑ **Replay can preserve class** — a class is a short closed-vocabulary string; recorded verbatim in interpretation records, reconstructed byte-identically on replay (typed-contract posture at PIR-D5; same mechanism already proven for Confidence Families through EX-SUN-R1/EX-P5 replay evidence).
- ☑ **Audit can reconstruct class** — the interpretation record carries Class + Rationale + EvidenceBasis, so an independent reviewer can reconstruct *why* a class was assigned from journal evidence alone (IR-gate posture).

## Interpretation ≠ Confidence Family (AC-PIR-3) and ≠ Knowledge Status (AC-PIR-4)

**Dimension statement:** Confidence Family classifies the **evidential posture of the source**; Interpretation classifies the **stance taken toward the statement**; Knowledge Status classifies the **holding class** of the statement. Three independent axes over the same assertion.

**AC-PIR-3 demonstration — same family, different interpretations; same interpretation, different families:**

| Assertion (from estates of record) | Confidence Family | Interpretation | Reading |
|---|---|---|---|
| "The Sun is Ra, the solar deity and king of the gods." (asrt-lrv-b1 posture) | Historical-Belief | **Literal** | Belief source held at face value |
| "The Sun crosses the sky in a chariot." (same estate) | Historical-Belief | **Narrative** | Same belief family, story-stance uptake |
| "The Sun's journey represents renewal." | Historical-Belief | **Allegorical** | Same family, third stance |
| "The Sun circles the Earth." (asrt-lrv-m1 posture) | Historical-Interpretation | **Theoretical** | Model-derived stance under a historical family |
| "The Sun is a star powered by hydrogen fusion." (asrt-lrv-k1 posture) | Scientific-Consensus | **Empirical** | Observation-grounded stance under a scientific family |
| "Fusion occurs in stellar cores." | Scientific-Model | **Theoretical** | Model-derived stance under a scientific family |

One family (Historical-Belief) carries three interpretation classes; one interpretation class (Theoretical) spans three families. **Neither axis determines the other.**

**AC-PIR-4 demonstration — same interpretation, different knowledge statuses; same status, different interpretations:**

| Assertion | Interpretation | Knowledge Status | Reading |
|---|---|---|---|
| "Fusion occurs in stellar cores." | Theoretical | **Known** | Model-derived and settled |
| "The Sun circles the Earth." | Theoretical | **Interpreted** | Model-derived, held as interpretation |
| "The compound reduces mortality." (hypothesis posture) | Theoretical | **Hypothesised** | Model-derived, under test |
| "Ra governs the Sun." | Literal | **Believed** | Face-value uptake, belief holding |
| "The Sun rises each day." | Literal | **Observed** | Face-value uptake, observation holding |

One interpretation (Theoretical) spans three statuses; one status family (holding) spans multiple interpretations. **Neither axis determines the other.**

**Extended orthogonality rule (recommended for ratification):** Confidence Family ⊥ Confidence Value ⊥ Evidence Basis ⊥ Knowledge Status ⊥ **Interpretation** — five independent dimensions, never collapsed. This extends the realised four-dimension rule (ADDENDUM-02 §6; CFV-1..CFV-3) with the fifth dimension this commission establishes.

## PIR-D4 — Governance Ownership Matrix

| Concern | Owner | Instrument | Rule |
|---|---|---|---|
| Vocabulary definition and bounds | ECOS Authority | Authority act | The 8-class core and any bound are fixed only by Authority act |
| Addition, merge or removal of a class | ECOS Authority | New Authority act | **No self-authorised expansion** — the runtime never invents, defaults or coerces a class |
| Class selection at descriptor authoring | Descriptor Author | Descriptor content | Interpretations are declared per-descriptor (generation-input only where declared) |
| Membership enforcement | Runtime | Fail-closed validation at descriptor binding and result validation | Unknown class refused — classified **BINDING FAILURE** at descriptor admission (existing failure taxonomy; no new failure class created) |
| Carriage and audit | Journal | Verbatim carriage through understanding → proposal → candidate; J-surface visibility | Class survives replay unchanged; audit reconstructs assignment from Rationale + EvidenceBasis |
| Governance review | Governance intake | Receives interpretation-bearing assertions without acting on interpretation | Interpretation is never a governance decision surface; no class confers standing (parallel to the family governance boundary in CFR-D4 of the superseded pack) |

## PIR-D5 — Typed Contract Recommendation

Recommended for ratification; **not implemented** (Determination B: ratification precedes typing).

```go
// InterpretationClass is a closed, Authority-governed vocabulary of the
// stance taken toward a statement. Unknown values are refused, never
// invented, defaulted or coerced.
type InterpretationClass string

const (
    InterpretationLiteral      InterpretationClass = "literal"
    InterpretationAllegorical  InterpretationClass = "allegorical"
    InterpretationInstrumental InterpretationClass = "instrumental"
    InterpretationNarrative    InterpretationClass = "narrative"
    InterpretationDoctrinal    InterpretationClass = "doctrinal"
    InterpretationEmpirical    InterpretationClass = "empirical"
    InterpretationTheoretical  InterpretationClass = "theoretical"
    InterpretationContested    InterpretationClass = "contested"
)

// Interpretation is the typed interpretation record carried on
// perspective-bearing assertions and knowledge artefacts.
type Interpretation struct {
    Perspective   string              // perspective identity the stance belongs to
    Class         InterpretationClass // governed stance class (closed vocabulary)
    Rationale     string              // why this stance — audit surface
    EvidenceBasis string              // evidence reference(s) grounding the stance
}
```

**Contract properties:**

- **Closed enum, fail-closed admission:** unknown class refused at descriptor binding and at result validation (CONFIDENCE-family gate pattern, proven in EX-SUN-R1/EX-P5); refusal classified BINDING FAILURE.
- **Verbatim carriage:** class and record survive understanding → proposal → candidate → journal unchanged; replay reconstructs byte-identically (replay-safety demonstrated for the structurally identical Confidence Family carriage).
- **Generation-input only where declared:** interpretations enter understanding generation only when the descriptor declares them (PI-5 posture); absence leaves all surfaces byte-identical to recorded lineage (`omitempty` posture proven for families under Determination A).
- **Contested coexistence:** primary-class-per-record with coexisting classes listed — one canonical serialisation, replay-deterministic.
- **Bound:** 8 governed core classes; extension Authority-gated, recommended ceiling ≤24 (16 extension slots).
- **Governance ownership:** Authority owns vocabulary and bounds; runtime enforces membership; no class is a governance surface.

## Acceptance Criteria Assessment

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-PIR-1 — every class defined | **SATISFIED** | PIR-D2: 8/8 definitions with included/excluded meaning |
| AC-PIR-2 — every class distinguished from every other | **SATISFIED** | PIR-D3: 28 unordered pairs covered by discriminators + independence rules; hardest-pair analysis |
| AC-PIR-3 — Interpretation ≠ Confidence Family | **SATISFIED** | Two-way demonstration matrix (same family → 3 interpretations; same interpretation → 3 families) |
| AC-PIR-4 — Interpretation ≠ Knowledge Status | **SATISFIED** | Two-way demonstration matrix |
| AC-PIR-5 — contract suitable for replay and audit | **SATISFIED** | PIR-D5: closed enum + verbatim carriage + Rationale/EvidenceBasis audit surface; mechanism proven for families |
| AC-PIR-6 — no class lacks boundary examples | **SATISFIED** | PIR-D3: seed example + completed counterexample per class (8/8) |

**Decision threshold met:** every class answers *what it means* (PIR-D2), *what it is not* (counterexample column), and *what it might be confused with* (nearest-neighbour columns + hardest-pair analysis) through explicit evidence.

## Executor Notes

- The Authority's PIR-D3 seed is adopted **unchanged** — no definition, discriminator, neighbour or example was altered.
- No runtime implementation has been performed; `PerspectiveInterpretations` remains a reserved empty extension point. Implementation of the typed contract requires Authority ratification of this vocabulary first.
- Superseded pack `LRV-REGISTER-ACT-01-perspective-interpretation-vocabulary-review.md` remains preserved; its eight-class proposal is confirmed convergent with the Authority core and is now formally reviewed here.

**Awaiting Authority determination.** Upon ratification: typed `Interpretation` contract + fail-closed gates implemented as one mechanical additive change, with no digest impact on any executed estate.
