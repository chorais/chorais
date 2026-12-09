**Status: CANDIDATE — COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded.**

# LRV-REGISTER-ACT-01 — Perspective Interpretation Vocabulary Review

Commission: `AUTHORITY-ECOS-F-15-LRV-REGISTER-ACT-01` (filed verbatim at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`).
Parent: RISK-01 Resolution Record **Determination B** — `PerspectiveInterpretations` is a governance-bearing vocabulary and cannot be strengthened through implementation alone; a separate register act shall be commissioned. **This pack is that register act's deliverable estate.** No typing, vocabulary gate or structural enforcement is implemented in this pack — implementation follows Authority ratification of the vocabulary proposed here.

---

## PIR-D1 — Perspective Interpretation Inventory

**Current contract state (facts of record):**

- `Assertion.PerspectiveInterpretations []map[string]any` (`"Perspective Interpretations"`, contract type `Sequence` of `StructuredRecord`, optional) — `internal/contract/gen/latticecontracts_gen.go`.
- Runtime carriage: the field is **always empty-initialised** (`operator/craft.go` craftObject; `assertion/path.go` and `store/fs/fs.go` coerceCanonicalForm) and is **never populated** by any realised path and **never consumed** by any realised path. No validation, no vocabulary, no membership gate rides it today — it is an untyped, empty extension point (SE-class additive field posture).
- No descriptor of record (EX-K1, EX-SUN, EX-P5) declares a perspective-interpretations surface; no executed estate carries one.

**Interpretation-bearing vocabularies that already exist elsewhere in the system** (the inventory from which any new vocabulary must stay distinct):

| Surface | Vocabulary | Owner posture |
|---|---|---|
| Confidence profile (`confidence.Profile`) | **Knowledge Status** — free-text dimension; demonstrated postures Believed · Observed · Interpreted · Known (SC-SUN-7 classes) | declared, closed surface (four keys), content free |
| Assertion ladder | **Fact Status** — Supposed · Accepted · Evidenced · Authorised · Incontrovertible | closed enum, contract-enforced |
| Provenance | **Declared · Inferred · Correlated · Experiential · External** | closed enum, contract-enforced |
| Confidence Family | 25-family taxonomy of record (REGISTER-ACT-02 Part A) | bounded, fail-closed gate |
| Perspective execution | Declared Perspective identity · type · lineage (PC-02 bindings) | descriptor-declared, fail-closed binding battery |

**Inventory conclusion:** the interpretation classes that "exist" today are exactly **none populated** — the surface is reserved, untyped and unused. The review therefore proposes the vocabulary from the programme's demonstrated epistemic postures rather than from existing runtime content.

## PIR-D2 — Interpretation Vocabulary Catalogue (proposed)

**Distinctness rule (what an interpretation class is *not*):** a Confidence Family classifies the *evidential source posture*; a Knowledge Status classifies the *epistemic holding class*; a **Perspective Interpretation classifies the interpretive stance the perspective takes toward the assertion's statement** — how the perspective reads what it holds. The three are independent dimensions and none coerces another.

**Proposed governed core — eight classes, closed:**

1. **Literal** — the statement is held as literally true within the perspective ("the Sun is Ra" under Ancient Egyptian; "disease is caused by microorganisms" under Germ Theory)
2. **Allegorical** — the statement is held as a symbolic or allegorical reading, not a literal claim
3. **Instrumental** — the statement is held as a predictive or computational device without ontological commitment (the Ptolemaic posture: the model predicts, and prediction does not assert ontology)
4. **Narrative** — the statement is held as sacred or foundational narrative carried by story
5. **Doctrinal** — the statement is held as authoritative teaching of the perspective, binding within it
6. **Empirical** — the statement is held as grounded in observation or measurement
7. **Theoretical** — the statement is held as a model-grounded explanation
8. **Contested** — the statement is held under acknowledged unresolved conflict within or across perspectives

**Extensibility posture (per the commission's "bounded or explicitly extensible"):** the core eight are closed and governed; the vocabulary is **explicitly extensible only by Authority register act** — the runtime never invents, defaults or coerces a class, and a proposed working ceiling of **≤24 total classes** is recommended so the vocabulary cannot grow unbounded without Authority attention.

## PIR-D3 — Interpretation Classification Matrix

| Class | Governed (closed enum)? | Replay support required? | Lineage support required? | Generation input? |
|---|---|---|---|---|
| Literal · Allegorical · Instrumental · Narrative · Doctrinal · Empirical · Theoretical · Contested | Yes — all eight, closed enum, membership-gated | **Yes — all**: any interpretation recorded on an artefact must survive replay byte-identically (journals are the trust surface) | **Yes — all**: every interpretation entry carries its Perspective identity and Perspective Lineage (PI-1 carriage posture) | **Where declared**: when a descriptor declares per-perspective interpretations, they enter the PI conditioning surface as declared inputs (consumed exactly as declared, never derived); absent means absent — never defaulted |

## PIR-D4 — Governance Ownership Matrix

| Concern | Owner | Enforcement posture |
|---|---|---|
| The vocabulary itself (the eight classes, the ≤24 ceiling, additions) | **ECOS Authority** — by register act only | runtime never mutates; additions are Authority acts |
| Class membership at admission | Runtime — fail-closed gate mirroring the family gate | unknown class refused, never coerced (an INTERPRETATION FAILURE of record; RAT-PCX-F3 posture) |
| Declaration | Descriptor of record — per-perspective declared interpretations | declared-consumed-exactly-as-declared; binding battery refuses undeclared perspectives/classes before runtime |
| Promotion/adoption consequences | **Governance only** | an interpretation is classification carriage; it never promotes, adopts or authorises anything (RS-11..RS-15 boundary posture) |
| Generation influence | Runtime — declared interpretations ride the PI conditioning surface (PI-1..PI-5 posture) | influence without example-specific branching (AC-A1-R-7 preserved) |

## PIR-D5 — Recommended Typed Contract

Recommended for implementation **after** the Authority ratifies the vocabulary (Determination B: implementation alone cannot strengthen a governance-bearing vocabulary):

```go
// Interpretation is one perspective's interpretive stance toward an
// assertion — a closed-surface record: exactly Perspective, Class,
// Rationale and Evidence Basis; unknown keys refused, never coerced.
type Interpretation struct {
    Perspective   string // declared perspective identity (PI-1 carriage)
    Class         string // governed stance class — vocabulary member, fail-closed gate
    Rationale     string // declared, never derived
    EvidenceBasis string // declared evidential posture of the stance
}
```

- `Assertion.PerspectiveInterpretations` becomes `[]Interpretation` (typed, closed surface), replacing `[]map[string]any` — the mechanical typing pattern already applied to `PerspectiveConfidenceProfiles` (RISK-01 R-2).
- Admission gate at the assertion persist path and the provider output validation path (both renderings refuse identically — the PC-02 closed-surface gate posture).
- Class membership gate against the ratified vocabulary; unknown class → INTERPRETATION FAILURE refusal.
- Replay: interpretations ride the assertion estate and the journal input/estate surfaces unchanged; within-run determinism and replay determinism apply (ADDENDUM-02 §5).
- Descriptor surface (optional, additive): per-perspective `interpretations:` bindings consumed exactly as declared, feeding the conditioning surface — implemented only with the same binding-battery discipline as PI-1..PI-5.

**Required questions — answered:**

- *Which interpretation classes exist?* None populated today; the surface is a reserved empty extension point (PIR-D1).
- *Which should be governed?* All eight proposed core classes — closed enum, Authority-owned (PIR-D2/D4).
- *Which should remain extensible?* The vocabulary tail beyond eight — explicitly extensible only by Authority act, recommended ceiling ≤24 (PIR-D2).
- *Which require replay support?* All — any recorded interpretation must replay (PIR-D3).
- *Which require lineage support?* All — every interpretation carries Perspective identity and Perspective Lineage (PIR-D3).

**Awaiting Authority ratification.** Upon ratification the typed contract, the membership gate and the optional descriptor binding surface can be realised in one mechanical, additive change (the R-2/R-3 typing pattern), with no digest impact on any executed estate and no example-specific branching.
