# WS-B-1-D1 — Confidence Computation Model

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-1, AUTHORISED IMMEDIATELY)
**Gate:** DG-01 Confidence Behaviour Gate — **CLOSED** (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01)
**Status:** ACTIVE-CANDIDATE — Authority review pending
**Date:** 2026-12-03
**Evidence classification:** All findings carry citations (file + locator). Where the corpus is silent this is stated as SILENT — never inferred into existence. Analyst recommendations are labelled RECOMMENDED and remain subject to Authority determination. Binding doctrine is cited by clause (CONF-x, DP-x, MUT-x) and never restated as analyst opinion.

---

## 1. Scope and binding constraints

This deliverable defines **how confidence values are produced, assigned and validated** for every confidence-bearing class in the estate, strictly within the DG-01 closure. It does not define evolution (D2) or thresholds (D3) and does not audit representation (D4).

The binding perimeter:

| Constraint | Source | Effect on this model |
|---|---|---|
| CONF-7 canonical 0.0–1.0 decimal | D13 §2 | Every computed value is a decimal in [0, 1]; no other internal form exists |
| CONF-8 integer prohibition | D13 §2 | 1–5/1–10/1–100 scales may exist only as presentation/export conversions |
| CONF-9 continuity | D13 §2 | Computation is continuous, not categorical; small deltas (0.61→0.63) are meaningful |
| DP-6 = HYBRID | D13 §8 | Producer supplies; admission validates; policy constrains; understanding may recommend. No actor has unilateral confidence authority |
| DP-7 = B (bounded behaviour) | D13 §9 | Behaviour categories (Conservative, Balanced, Exploratory, Evidence Weighted, Governance Weighted) bound all behaviour; new categories require explicit justification |
| Confidence participates, never decides | D13 §10 | Computation may rank, prioritise, weight, recommend, escalate; it may never accept, approve, authorise, promote or govern |
| Mutation boundaries | D13 pack D13-D1 §D1.4 (IA-05 §12.1/§6.5, IA-06 §11.3, IA-09/IA-09.16, IA-07 §12.5, IA-07 §12.4, ADR-0121 D3) | Understanding execution, stimulus events and re-evaluation never directly mutate confidence; usage alone never raises it; evolution is evidence-backed and policy-approved; thresholds select, never modify |

## 2. Ground truth: there is no computation today

The estate contains **no confidence computation machinery**. Verified:

- `lattice/internal/operator/craft.go` L69–82: `confidenceOf` parses a request-supplied value, rejects values outside [0,1], and otherwise admits the caller's value. It computes nothing.
- `lattice/internal/operator/session.go` L130–155: the only confidence mutation path in the estate is supersession via `CraftSuccessor` — wholesale successor replacement, not adjustment.
- IA-07 contract (`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-07-knowledge-evolution-contract.md` L963–965): "Confidence adjustment algorithms remain implementation-defined" (IA-07-O2).

WS-B-1 therefore defines a **green-field computation model** whose obligation is to bound and govern the implementation-defined space that IA-07-O2 leaves open — not to canonise a single formula where the corpus deliberately declined to.

## 3. Per-class computation surfaces

The corpus ratifies confidence as a *family of per-class-owned epistemic states* (ADR-0117 D7 — "Only Canonical Confidence is Assertion semantics. Every other confidence class is a derived, structural or process evaluation and belongs to its own steward and ADR"). Computation is defined per class, never globally.

| Class | Owner | Initial assignment (DP-6 mapping) | Computation posture |
|---|---|---|---|
| Canonical Confidence (FA-ASSERTION) | Lattice | Producer supplies at craft; admission validates | No runtime computation. Changes only via evidence-backed, policy-approved evolution (D2) |
| Perspective Confidence Profiles (FA-ASSERTION sub-structure) | Perspective steward (CAND-0122 reserved) | SILENT — semantics reserved to CAND-0122; sub-structure deferred in the register generator (`lattice/internal/registergen/generate.go` L2057–2060) | Out of WS-B-1 scope until CAND-0122 reconciliation; DP-1=B requires the class to exist simultaneously with canonical |
| Relationship Confidence | Synaptic | Synaptic-owned; "Synaptic evolves confidence. Lattice stores resulting knowledge" (synaptic-model §8; ADR-0118 D9) | Computation lives with Synaptic; Lattice never computes it |
| Engram Confidence (FA-ENGRAM) | Engram trust metadata (ADR-0122 D5) | Producer supplies at engram construction (today via `craft.go` ClassEngram L273–277); admission validates | Recorded understanding state; never Fact Status; never derived from source-assertion trust (engram-model L773) |
| Understanding Confidence | Understanding steward (D13 DP-5=B) | Understanding **may recommend** (DP-6); carrying structure SILENT in corpus — ECOS-UNDERSTANDING and FA-UNDERSTANDING-EVENT carry no confidence field (verified) | First-class class; carrying-structure definition routes to DG-03/WS-B-4 and WS-D per D13 §7 |
| Trust Confidence (FB-TRUST-POSTURE-RECORD) | Federation trust posture (ADR-0148 FT-2; ADR-0134 D3) | Derived from recorded evidence, never from silent decay (ADR-0134 D2) | Distinct ordinal fabric-plane discipline — see D4 finding F-6 on the CONF-9 tension |
| Maturity/Dissonance assessment Confidence (FF-MATURITY-ASSESSMENT, FF-DISSONANCE-ASSESSMENT) | Assessment records | Producer supplies | Assessment metadata; DP-4=B — confidence is one maturity factor, never maturity (IA-08-AC18; PSU-008.17) |

## 4. The admission boundary (the one place validation is mandated)

DP-6 assigns admission the validation role. RECOMMENDED admission rules, per CONF-7/8/9:

1. **Range rule:** value must parse as a decimal in [0.0, 1.0] inclusive. Values outside are **refused**, not clamped. Clamping would silently alter a producer's epistemic claim and violates the no-silent-conversion rule (CONF-10).
2. **Form rule:** value must be a decimal form. Integer forms (`"4"`) and non-numeric forms (`"high"`) are refused. Today the generated validator admits any non-empty scalar (D4 finding F-2) — closing this is a register-level amendment (Authority act), never a code edit to `latticecontracts_gen.go`.
3. **Canonical rendering rule:** RECOMMENDED — a valid decimal is persisted in canonical decimal form; alternative spellings of the same value (`"0.860"`, `"8.6e-1"`) are rendered canonically **at admission** so equal values are not stored as distinct strings. Because the current implementation persists the request string verbatim (`craft.go` L69–82, returns the request string), this is a behaviour change requiring explicit Authority disposition under CONF-10's no-silent-conversion rule. Options are tabled in D4/D5.
4. **Producer identity:** the supplying principal is recorded in attribution (DG-08 obligation) — a confidence value with no attributable supplier cannot satisfy DP-6's no-unilateral-authority rule.

## 5. The bounded behaviour model (DP-7 = B)

RECOMMENDED structure: each DP-7 category is a **named, reviewable parameter set**, not code:

- **Conservative** — low candidate-creation thresholds, high evidence weighting, suppresses weak recommendations.
- **Balanced** — neutral thresholds, evidence weighting dominant.
- **Exploratory** — low thresholds, permits weak-evidence candidates, flags them as such.
- **Evidence Weighted** — threshold positions scale with evidence volume/quality.
- **Governance Weighted** — governance-postured inputs dominate ordering; knowledge semantics unchanged.

Binding properties (all from D13):

- Categories influence **ranking, selection, ordering, prioritisation, escalation and recommendation** only (D13 §10).
- No category may become a discovery admission stage (DP-2=A).
- No category may directly trigger re-evaluation execution (DP-3=B) — threshold crossings create **candidates**.
- No category may determine maturity (DP-4=B) or acceptance (ADR-0118 D8).
- Category selection is policy-owned; switching category is a policy act, not a data mutation.

Additional categories require explicit justification (D13 §9) — the five above are the closed starting set.

## 6. What this model deliberately does not do

- It does not compute acceptance, governance posture, trust, maturity or visibility from confidence (D13 pack D13-D1 §D1.3 separation guarantees 1–9).
- It does not introduce confidence computation for Understanding Results at runtime — understanding **may recommend** Understanding Confidence (DP-6); the recommendation is carried as a candidate value and becomes durable only through DP-E's construction-time copy (D1 DP-E) once DG-03 resolves the carrying structure.
- It does not define evolution, decay or threshold mechanics — D2 and D3 respectively.

## 7. Open items routed from this deliverable

| Item | Routed to | Why |
|---|---|---|
| Canonical-rendering disposition | Authority (D4/D5 options) | CONF-10 forbids silent conversion; current code persists verbatim strings |
| Range/form validator amendment | Authority register act (GR-7) | Generated contract layer is DO-NOT-EDIT |
| Perspective Confidence Profiles | CAND-0122 reconciliation | DP-1=B simultaneity vs register deferral (generate.go L2057–2060) |
| Understanding Confidence carrying structure | DG-03 / WS-B-4 (+ WS-D per D13 §7) | ECOS-UNDERSTANDING and FA-UNDERSTANDING-EVENT carry no confidence field |
| Trust "ordinal" tension | D4 finding F-6 / Authority ruling | fb-governance-trust-bridge.yaml L235–237 vs CONF-9 |

*End of WS-B-1-D1.*
# WS-B-1-D2 — Confidence Evolution Model

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-1, AUTHORISED IMMEDIATELY)
**Gate:** DG-01 Confidence Behaviour Gate — **CLOSED** (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01)
**Status:** ACTIVE-CANDIDATE — Authority review pending
**Date:** 2026-12-03
**Evidence classification:** Citations file + locator; SILENT stated as SILENT; analyst proposals labelled RECOMMENDED.

---

## 1. Ground truth: the single existing mutation path

Every confidence change in the realised estate occurs through **wholesale successor replacement**:

- `lattice/internal/operator/session.go` L130–155: `Update` supersedes a record via `CraftSuccessor`; the new record carries the new confidence value. There is no in-place confidence mutation anywhere in the estate.

This is consistent with the ratified mutability law (D1 DP-C=B: engrams evolve only through Understanding Events; DP-H: no-removal invariant; MUT-8: nothing evolves by deletion) and with UPS-2 succession semantics (illustrated 0.60→0.72→0.84, LS-5).

**Consequence:** confidence evolution in F:15 is *not* an adjustment engine bolted onto records — it is a family of governed **candidate-producing and succession-producing channels**. This deliverable enumerates those channels and their gates.

## 2. Ratified evolution doctrine (cited, binding)

| Doctrine | Source | Effect |
|---|---|---|
| Evolution must be evidence-backed and policy-approved | IA-07 §12.4 ("Canonical and Perspective Confidence may evolve. Such evolution must be evidence-backed and policy-approved") | No channel may change confidence without both |
| Policies own Decision; handlers own Recommendation | IA-07 §10.3 | Every evolution flow is recommend→decide, never compute→commit |
| Usage alone shall not imply confidence increase | IA-07 §12.5 | Usage telemetry may never be a confidence-raising channel |
| Understanding execution never directly mutates confidence | IA-05 §12.1, §6.5; IA-05-AC9; ADR-0123 D5 | Understanding emits **Confidence Adjustment Candidates** (ADR-0123 D-2 candidate kinds, fa-knowledge.yaml L1187–1197) |
| Stimulus never directly mutates confidence | IA-06 §11.3; IA-06-AC14 | Stimuli are observation/trigger inputs, never mutation channels |
| Re-Evaluation never directly mutates authoritative artefacts | IA-09; IA-09.16 | Re-evaluation produces candidates through governance and lifecycle processes |
| Confidence change → Re-Evaluation **Candidates** only | D13 DP-3=B | Governed thresholds exceeded → candidate creation; execution remains governance-gated |
| Confidence is one maturity factor, never maturity | D13 DP-4=B; IA-08-AC18; PSU-008.17 | Maturity evolution never writes confidence directly |
| Thresholds select; they never modify | ADR-0121 D3 | Threshold crossings select candidate routes; they never write values |

## 3. The ratified evolution channels (RECOMMENDED enumeration)

Five channels, each grounded in an existing corpus mechanism. No sixth channel may be assumed.

**C-1. Successor craft (existing, realised).** Confidence changes ride record succession (`session.go` L130–155). The supplying principal is attributed; admission validates under the D1 rules. This remains the **only direct write path** in F:15.

**C-2. Re-Evaluation Confidence Review (defined, unrealised).** Confidence Review is one of four ratified re-evaluation passes (ADR-0132 D4; IA-09 §6.1/§6.2, Addendum B), producing "Confidence Candidate" outcomes. Under DP-G (candidates-only mutation) and DP-3=B, a Confidence Candidate becomes a confidence change only through governance decision, executed as C-1 succession. **F:15 obligation:** materialise the candidate pathway; never the direct path.

**C-3. Understanding Confidence Adjustment Candidates (defined, unrealised).** Understanding execution emits Confidence Adjustment Candidates (ADR-0123 D-2 kinds; fa-knowledge.yaml L1187–1197). Owning systems decide (candidate discipline, INV-3). Under DP-6, understanding **may recommend**; the recommendation never self-executes.

**C-4. Reinforcement / Enriched outcomes (defined, unrealised).** Re-Evaluation "Enriched" outcomes: artefact "gains evidence, confidence, relationships or provenance" (ADR-0132 D5); imported knowledge "may influence confidence … without bypassing existing fabric controls" (knowledge-exchange F:11.10). Outcome classes exist; no reinforcement formula is defined anywhere (SILENT on mechanics) — any formula is implementation-defined under IA-07-O2 and bounded by the D3 threshold model.

**C-5. Synaptic evidence accumulation (externalised).** Relationship Confidence accumulates with evidence (synaptic §6; ADR-0118 D9); Synaptic evolves it, Lattice stores the resulting knowledge. Lattice implements **no** relationship-confidence computation; it implements storage and carriage only.

## 4. Decay: read-only signals, no formula

- "Confidence Decline" is a decay *indicator* consumed read-only by lifecycle (operational-model L131–153; ADR-0136 D1).
- Relationship decay "may reduce" confidence and is reversible (ADR-0118 D7) — Synaptic-side.
- Trust posture confidence is "derived from recorded evidence, never from silent decay" (ADR-0134 D2).

**Corpus position:** SILENT on any decay formula. RECOMMENDED posture: F:15 implements decay as *signal production and read-only consumption* only; any numeric decay rule remains an IA-07-O2 implementation-defined policy parameter bounded by D3 thresholds. No decay formula is canonised by WS-B-1.

## 5. Promotion and demotion

- No promotion/demotion formula exists anywhere in the corpus (SILENT on mechanics — D13 pack D13-D2 §D2.2).
- Demotion is an outcome class ("Decrease Confidence" — operational-model §3 L173–185; ADR-0136 D4), executed via the same candidate→governance→succession pipeline.
- There is **no confidence promotion ladder** in Lattice semantics: "confidence does not pre-assign status" (ADR-0118 D9) and promoted knowledge admits at Supposed "regardless of the confidence that produced the promotion" (ADR-0118 D9). Confidence evolution never moves a record across governance states.

## 6. Engram and Understanding Confidence evolution (special cases)

- **Engram Confidence** evolves with the engram's own lifecycle: low-confidence exploratory engrams are highly mutable (engram-model L727); engram trust is never auto-derived from source-assertion trust (engram-model L773). Engram confidence changes occur via C-1/C-2 only.
- **Understanding Confidence** (D13 DP-5=B) is assigned at construction time (DP-E copy) and thereafter behaves as part of the persisted immutable Event/Engram Candidate. It does not independently evolve post-construction; a changed understanding of the same question is a **new Understanding Event** (D1 DP-D=A, DP-F no structural merge).

## 7. What evolution may never do

- Never accept, approve, authorise, promote or govern (D13 §10).
- Never mutate knowledge-state directly from understanding, stimulus or re-evaluation execution (§2 table).
- Never raise confidence from usage alone (IA-07 §12.5).
- Never delete or rewrite a prior value in place (MUT-8; DP-H; no-removal invariant).

*End of WS-B-1-D2.*
# WS-B-1-D3 — Confidence Threshold Model

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-1, AUTHORISED IMMEDIATELY)
**Gate:** DG-01 Confidence Behaviour Gate — **CLOSED** (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01)
**Status:** ACTIVE-CANDIDATE — Authority review pending
**Date:** 2026-12-03
**Evidence classification:** Citations file + locator; SILENT stated as SILENT; analyst proposals labelled RECOMMENDED.

---

## 1. The governing rule

> "Thresholds select; they never modify" — ADR-0121 D3.

Every threshold in F:15 is a **selection mechanism over candidates, ordering and routes**. A threshold crossing never writes a confidence value, never changes a record's governance state, and never executes an action by itself. Where an outcome follows a threshold crossing, the outcome is produced by the owning governance or lifecycle process acting on the selected candidate (D2 §2 channels; DP-G candidates-only).

## 2. Threshold carriers that already exist in the corpus

| Carrier | Form | Function | Source |
|---|---|---|---|
| **Lens Confidence Thresholds** | Lens constraint field, examples 0.50 / 0.75 / 0.95 | "Controls uncertainty tolerance"; part of Constraint Accumulation; conflict between lenses resolved by Least Privilege (most restrictive wins) | perspective-model F:4.2 L128; F:4.12 L1632, L1795–1807; F:4.10 L1073–1083, L1186–1195, L1227 |
| **Lens Confidence Interpretation** | Lens output | How a lens interprets confidence during interpretation | perspective-model F:4.2 L128 |
| **IA-08-O3 maturity-transition thresholds** | Named as one possible threshold type | Confidence thresholds as maturity-transition gates | IA-08-O3 — **OPEN, Authority question**, and bounded by DP-4=B (confidence one factor, never maturity) |
| **DP-3=B re-evaluation candidate thresholds** | Governed thresholds (policy-owned) | Confidence change beyond threshold creates a Re-Evaluation **Candidate** | D13 §5 (DP-3=B) |

## 3. RECOMMENDED threshold taxonomy for F:15

Five threshold classes. Each is a policy-owned parameter; none is a code constant; each inherits the D1 DP-7 behaviour-category parameter sets.

**T-1. Selection thresholds (lens-executed).** Lens Confidence Thresholds filtering/selecting within the Interpretive Eligibility Set. Executed during WS-C lens execution; most-restrictive-wins on conflict (F:4.12). They shape which inputs reach understanding — they do not touch stored values.

**T-2. Ordering thresholds (retrieval/distribution).** Confidence-aware retrieval ordering (WS-E). Under DP-2=A, confidence is ranking/selection/ordering/prioritisation **and never a mandatory discovery admission stage**; canonical discovery remains Governance Filter → Collection Filter → Discovery (D13 §4). T-2 thresholds may re-order and may gate presentation of items below a floor, but must never become a fourth discovery filter stage.

**T-3. Candidate-creation thresholds (re-evaluation coupling).** The DP-3=B thresholds: a confidence change beyond a governed threshold creates a Re-Evaluation Candidate. Creation is automatic at the candidate level only; execution remains governance-required (DP-G).

**T-4. Escalation thresholds.** Confidence below a governed floor escalates a candidate for review (D13 §10 permits "escalate"). Escalation routes a candidate to review; it never changes state by itself.

**T-5. Behaviour-category parameter thresholds.** The internal threshold sets of the DP-7=B categories (Conservative/Balanced/Exploratory/Evidence Weighted/Governance Weighted). These are configuration of T-1..T-4 positions, not a sixth behaviour.

## 4. Prohibitions (binding, restated from D13)

- No threshold acts as a discovery admission stage (DP-2=A).
- No threshold modifies a confidence value, a Fact Status, a maturity state, a trust posture or a visibility classification (D13 §10; ADR-0121 D3; D13 pack D13-D1 §D1.3).
- No threshold directly triggers re-evaluation execution (DP-3=B; DP-G).
- No threshold decides candidate promotion — promotion decisions belong to owning-system governance (candidate discipline; IA-05/ADR-0123 D-2).

## 5. IA-08-O3 disposition input

IA-08-O3 (confidence thresholds as maturity-transition gates) remains an open Authority question. RECOMMENDED posture for the D13-consistent reading: confidence thresholds may **nominate** maturity-transition candidates; maturity evidence remains mandatory and decisive (DP-4=B: confidence may participate as one maturity factor; it may not become, replace or directly determine maturity). If the Authority adopts this, IA-08-O3 closes as "thresholds nominate, evidence decides."

## 6. SILENT areas (recorded, not invented)

- No corpus text defines numeric positions for T-2/T-3/T-4 thresholds (SILENT). The only numeric examples anywhere are the lens examples 0.50/0.75/0.95 (perspective-model F:4.2 L128), which are illustrative, not ratified defaults.
- No corpus text defines per-class threshold ownership beyond lenses (SILENT). RECOMMENDED: thresholds are policy artefacts owned by the behaviour category, registered and reviewable like policies, never embedded in code.

*End of WS-B-1-D3.*
# WS-B-1-D4 — Confidence Representation Audit

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-1, AUTHORISED IMMEDIATELY)
**Gate:** DG-01 Confidence Behaviour Gate — **CLOSED** (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01)
**Status:** ACTIVE-CANDIDATE — Authority review pending
**Date:** 2026-12-03
**Evidence classification:** Every finding re-verified this session at the cited file + locator. Generated contract files are DO-NOT-EDIT; all remediation is register/family-level under an Authority act (GR-7). No silent conversion is performed or proposed (CONF-10).

---

## 1. Audit scope

All confidence-bearing structures and implementations across the Lattice estate, audited against CONF-7 (decimal 0.0–1.0 canonical), CONF-8 (integer scales prohibited), CONF-9 (continuity) and CONF-10 (audit of integer/bucketed/derived/presentation-only structures; no silent conversion).

## 2. Findings

**F-1 — ConfidenceValue is structure-only; no range or format rule exists.**
`lattice/contracts/register.yaml` L167–184: `ConfidenceValue` is a member of `type_vocabulary` (L181); it is abstract and "carries structure only, defines no meaning". No range rule, format rule or canonical-rendering rule exists anywhere in the register.

*Effect:* CONF-7 has no contract-level enforcement surface.

**F-2 — The generated validator admits any non-empty scalar as confidence.**
`lattice/internal/contract/gen/latticecontracts_gen.go` `validateValue` L2185+: `ConfidenceValue` is treated identically to Text/Identifier — any non-empty scalar passes. `"high"` and `"4"` would be admitted today.
*Remediation path:* register/family YAML amendment + regeneration via Authority act. The generated file is DO-NOT-EDIT.

**F-3 — Generated Go representation is string.**
`lattice/internal/registergen/model.go` L443–446: `ConfidenceValue` maps to Go `string`. There is no numeric type, no range type, no canonical-form type.

**F-4 — Operator validation returns the request string verbatim (no canonical rendering).**
`lattice/internal/operator/craft.go` L69–82: `confidenceOf` parses the value as a float, rejects values outside [0,1], but returns the **request string verbatim**. `"0.860"`, `"0.86"` and `"8.6e-1"` persist as three distinct stored values for the same number.

*Effect:* CONF-7's canonical decimal representation is not achieved at storage level; CONF-9 continuity is unharmed (values are still decimals) but equality and comparisons are string-brittle.
*Disposition required:* adopt canonical rendering at admission (normalise-and-persist) **or** strict-refuse non-canonical forms — either is a behaviour change requiring explicit Authority disposition; quiet normalisation would violate CONF-10.

**F-5 — CLI `--confidence` is silently discarded by two of three craft classes.**
`lattice/cmd/lattice/lifecycle.go` L108: the `--confidence` flag ("confidence value in [0,1] (default 0.86)") is parsed for all craft classes. `craft.go` ClassPerspective L240–255 and ClassLens L256–272 never consume it; only ClassEngram L273–277 calls `confidenceOf`.
*Effect:* an operator passing `--confidence` to perspective or lens craft receives success with no confidence recorded — a silent-discard defect and an anonymous-data-loss hazard.
*Disposition required (no silent fix, per CONF-10):* options — (a) validate-and-refuse: reject `--confidence` on classes that cannot carry it; (b) extend contracts so Perspective/Lens carry confidence (requires Authority register act; note Perspective/Lens confidence semantics are reserved to CAND-0122 and lens thresholds are already separate fields); (c) accept-and-record-as-metadata (RECOMMENDED AGAINST — it would invent semantics for classes whose confidence classes are reserved).

**F-6 — "Ordinal" tension between the trust-bridge contract and CONF-9.**
`lattice/contracts/families/fb-governance-trust-bridge.yaml` L235–237: Trust Confidence value_rule requires a "non-empty **ordinal** confidence value under the ADR-0117 confidence doctrine". CONF-9 adopts "Confidence is continuous, not categorical". The word "ordinal" is in tension with continuity unless read as modifying the *ADR-0117 doctrine reference* (per-class ownership) rather than the value scale.

*Disposition required:* contract amendment (Authority act) or an interpretive ruling that the ADR-0117 reference governs and the value scale follows CONF-7/9. Note this class is the federation trust plane, which ADR-0134 D3 deliberately keeps as "an ordinal confidence discipline in the ADR-0117 style, never a hidden numeric score" — the fabric plane may be intentionally exempt from knowledge-plane continuity. The Authority should rule on whether the fabric plane inherits CONF-7/9 or retains its distinct ordinal discipline (D13 pack D13-D1 §D1.2 last row).

**F-7 — Understanding Confidence has no carrying structure.**
FA-UNDERSTANDING-EVENT (`lattice/contracts/families/fa-knowledge.yaml` L1067–1274) and ECOS-UNDERSTANDING carry **no confidence field** (verified). D13 DP-5=B ratifies Understanding Confidence as a first-class class; D1 DP-E requires Understanding Confidence values to be copied into the Engram Candidate and/or Understanding Event at construction time.
*Routed:* DG-03/WS-B-4 must resolve the attachment point (register amendment required).

**F-8 — Perspective Confidence Profiles sub-structure deferred in the generator.**
`lattice/internal/registergen/generate.go` L2057–2060: PCP sub-structure "deferred to CAND-0122". DP-1=B adopts canonical + PCP **simultaneously**. WS-B-1 cannot implement PCP semantics (reserved to CAND-0122) but the simultaneity requirement means the deferral must be surfaced to the Authority for reconciliation before WS-C perspective execution.

**F-9 — "0.86" default triplication.**
The string "0.86" appears as the confidence default in three places: `craft.go` L69–82 (`confidenceDefault`), `registergen/generate.go` L718–728 (fixture default), and `lifecycle.go` L108 (CLI help text). No single source of truth; a future canonical-form change must touch all three coherently.

**F-10 — CONF-8 satisfied vacuously.**
The audit found **no integer or bucketed confidence scales** (1–5, 1–10, 1–100) anywhere in the estate. CONF-8's prohibition has no current violation; it becomes a live obligation only if presentation/export formats are added (D1 §4 form rule already covers admission).

**F-11 — No out-of-range or representation tests.**
No test in the estate exercises out-of-range confidence (`confidenceOf`'s rejection path), non-numeric forms, or canonical rendering. Validator fixtures carry only valid placeholders. Test coverage must accompany any register amendment.

## 3. Field inventory (verified)

| Carrier class | Confidence field | Form | Citation |
|---|---|---|---|
| FA-ASSERTION | Canonical Confidence (exactly-one) + Perspective Confidence Profiles | ConfidenceValue | `fa-knowledge.yaml` (FA-ASSERTION entry) |
| FA-ENGRAM | Engram Confidence (exactly-one) | ConfidenceValue | `fa-knowledge.yaml` (FA-ENGRAM entry); craft.go L273–277 |
| FB-TRUST-POSTURE-RECORD | Trust Confidence | ConfidenceValue under "ordinal" rule (F-6) | fb-governance-trust-bridge.yaml L235–237 |
| FF-MATURITY-ASSESSMENT / FF-DISSONANCE-ASSESSMENT | Confidence | ConfidenceValue | ff-* family entries |
| ECOS-UNDERSTANDING | **none** | — | verified absence |
| FA-UNDERSTANDING-EVENT | **none** | — | fa-knowledge.yaml L1067–1274 (F-7) |

## 4. Register amendment list (each requiring an Authority act, GR-7)

1. **RA-C1:** add range + decimal-form + canonical-rendering value_rule to `ConfidenceValue` in `register.yaml`; regenerate the contract layer (closes F-1, F-2, F-3, F-4).
2. **RA-C2:** disposition F-5 per option (a)/(b); implement accordingly.
3. **RA-C3:** resolve F-6 by contract amendment or interpretive ruling recorded against fb-governance-trust-bridge.yaml.
4. **RA-C4:** add the Understanding Confidence carrying structure resolved by DG-03/WS-B-4 (closes F-7).
5. **RA-C5:** reconcile PCP deferral with DP-1=B simultaneity (closes F-8, jointly with CAND-0122).

*End of WS-B-1-D4.*
# WS-B-1-D5 — Confidence Formalisation Report

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-1, AUTHORISED IMMEDIATELY)
**Gate:** DG-01 Confidence Behaviour Gate — **CLOSED** (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01)
**Status:** ACTIVE-CANDIDATE — Authority review pending
**Date:** 2026-12-03
**Evidence classification:** Synthesis of D1–D4; citations therein. SILENT stated as SILENT; proposals labelled RECOMMENDED.

---

## 1. What WS-B-1 has established

D1–D4 together deliver the confidence formalisation the WS-B commission requires: a computation model (D1), an evolution model (D2), a threshold model (D3), and a representation audit with a register-amendment list (D4). Their combined posture:

1. **Confidence is a family of per-class-owned epistemic states**, never one global quantity (ADR-0117 D7). All F:15 behaviour is defined per class; nothing assumes cross-class conversion.
2. **Computation, evolution and thresholds are bounded, not invented.** IA-07-O2 ("Confidence adjustment algorithms remain implementation-defined") is discharged by placing the implementation-defined space inside a ratified bounded model — the D1 admission boundary, the D2 five-channel candidate pipeline, the D3 five-class threshold taxonomy and the D1 DP-7=B behaviour categories. The openness IA-07-O2 preserved is now *governed*; no single formula is canonised where the corpus deliberately declined to.
3. **The binding rule is preserved end to end:** confidence participates, influences, proposes — never decides (D13 §10). Every channel in D2 ends in a candidate or a policy decision; every threshold in D3 selects, never modifies.
4. **The realised estate is string-typed and validation-thin.** D4 records eleven findings; the material ones are F-2 (validator admits any non-empty scalar), F-4 (verbatim persistence, no canonical form) and F-5 (silent `--confidence` discard). All remediation is register-level under Authority acts; the generated contract layer is never edited directly.

## 2. IA-07-O2 discharge posture

WS-B-1 discharges IA-07-O2 as follows:

- The obligation ("algorithms remain implementation-defined") is satisfied by *defining the framework in which such algorithms may exist*: admission validation rules (D1 §4), evolution channels with evidence/policy gates (D2 §3), threshold semantics (D3), behaviour categories (D1 §5).
- The obligation does **not** require WS-B-1 to select specific numeric algorithms; those remain policy parameters, reviewable like policies, chosen per behaviour category.
- WS-B implementation deliverables (D1's admission rules; D2's candidate pipeline; D3's threshold registry) give the Authority a reviewable surface instead of opaque code constants.

## 3. Exit-criteria check (commission §WS-B-1)

| Required output | Delivered |
|---|---|
| Confidence Computation Rules | D1 §4 (admission), §5 (categories) |
| Confidence Evolution Rules | D2 §2–§6 |
| Confidence Threshold Definitions | D3 §2–§3 |
| Confidence Decay Rules | D2 §4 — corpus SILENT on formula; signal-driven read-only posture recommended; no formula canonised |
| Confidence Formalisation Contract | This report + D1 §4 admission contract pending RA-C1 |
| Confidence Representation Audit | D4 (findings F-1..F-11; CONF-8 vacuously satisfied) |
| 0.0–1.0 canonical review across estate | D4 §2–§3 |
| Understanding Confidence Definition | D1 §3 (class table row 5); carrying structure routed to DG-03/WS-B-4 per D13 §7 |
| Perspective Confidence Profile Model | D1 §3 (row 2); timing routed to CAND-0122 reconciliation (F-8) |
| No unresolved confidence ambiguity | Five Authority items remain (§4) — none blocks WS-B implementation start; two block contract-level closure (RA-C1, RA-C4) |

## 4. Open items for Authority determination

1. **F-4/F-5 conversion disposition** — canonical-rendering vs strict-refuse at admission; and the `--confidence` silent-discard option. Both are CONF-10 disposition points, not implementation choices.
2. **F-6 fabric-plane scale ruling** — does the trust plane inherit CONF-7/9 continuity, or retain its distinct ordinal discipline (ADR-0134 D3 suggests it may be intentional)?
3. **RA-C1 register amendment** — ConfidenceValue range/form/canonical value_rule + regeneration.
4. **RA-C4 carrying structure** — Understanding Confidence attachment point (jointly with DG-03).
5. **IA-08-O3 posture** — D3 §5 recommendation ("thresholds nominate, evidence decides") awaits Authority adoption.

## 5. What WS-B-1 does not claim

- No confidence behaviour is implemented or realised (COND-CLOSE-3 discipline).
- No PCP semantics are defined (reserved to CAND-0122).
- No decay formula, promotion ladder or threshold defaults are canonised.
- No generated contract file has been modified.

*End of WS-B-1-D5.*
