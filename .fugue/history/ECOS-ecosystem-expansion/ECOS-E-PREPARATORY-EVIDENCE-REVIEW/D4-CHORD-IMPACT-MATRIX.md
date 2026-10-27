# D4 — Chord Impact Matrix
## ECOS-E Preparatory Evidence Review — Plugin Architecture Authority Discussion Review

Status: executor evidence review — non-binding.
Classification per commission: **A** Runtime Only (no grammar change) · **B** Existing Chord Extension (extendable existing constructs) · **C** New Grammar Required (not reasonably implementable without grammar changes).
Grammar evidence: `chorais/chord/grammar/Chord.g4` (line locators verified 2026-10-23). Authority preference order binding on proposals: runtime-only → existing Chord extension → new syntax.

---

## 1. Matrix

| # | Proposal | Class | Existing Chord surface (evidence) | New requirement if adopted |
|---|---|---|---|---|
| 1 | Plugin manifest declaration (capabilities, dependencies, resources, metadata) | **A** | Manifest is a distribution artefact, not grammar. No grammar surface needed. | Manifest schema + admission path (runtime/registry only). |
| 2 | Persona capability requirements, capability-class refs (`requires: vector-storage`) | **B** | `personaCapabilitiesBody : LBRACE (REQUIRES STRING_LITERAL)* RBRACE` (L282–287); `postureRequiresField : REQUIRES (COLON)? mapValue` (L784–789); REQUIRES token (L1138–1142). Construct Exists; literals are free strings. | Value semantics (capability namespace) + matching; grammar unchanged or minimally extended value form. |
| 3 | Capability filtering via `uses` / `with` | **B** | `usesBlock` (L400–404, L638–641, L809–816); `scenaWithBlock : WITH (IDENTIFIER \| ALL)` (L526–528). | Runtime filter evaluation behind existing reference constructs. |
| 4 | Resource declaration (what a Scena/plugin requires) | **A** | `scenaResourcesBlock : RESOURCES LBRACE (scenaResourceCategory)* RBRACE`, dotted categories, `mapKey COLON primitiveValue` entries (L553–567). Declaration Exists. | Runtime consumption of the declarative block (currently unwired). |
| 5 | Resource predicate queries (`gpu_vram >= 8GB`, `hasCmd(ImageMagick)`) | **C** | None — resource entries accept `primitiveValue` only (L553–567); no operator or call-form grammar. | Operator/call expression grammar inside resource entries (or a B-path via strategy indirection — see §3). |
| 6 | Query operators in filters (comparison/predicate expressions) | **C** | None — no expression-operator grammar in filter positions. | New expression grammar; candidate for the last ADR (ADR-F). |
| 7 | Candidate-set-backed unordered traversal (`All()`) | **A** | `WITH (IDENTIFIER \| ALL)` (L526–528; WITH/ALL tokens L1147–1152) + `scenaParallelQualifier : GT PARALLEL (timeoutClause)? (scenaStrategyQualifier)?` (L473–475). Grammar Exists. | Runtime traversal API backing the existing construct; no grammar change. |
| 8 | Deterministic ordered traversal (`AllInOrder()`) | **B** | `> DETERMINISTIC` (L495–497) + `scenaStrategyQualifier : STRATEGY IDENTIFIER` (L487–489). A named strategy extends the existing qualifier. | Strategy semantics (ordering by namespace/plugin/registry identity) as runtime behaviour behind a named strategy. |
| 9 | Aggregation over candidate results | **A** | `scenaAggregateQualifier : GT AGGREGATE` (L503–505); `AGGREGATE` in `scenaStageQualifier` (L464–471). | Runtime aggregation over the new candidate-set type. |
| 10 | Timeout/failure shaping during traversal | **A** | timeoutClause + `timeoutMode: CONTINUE \| PARTIAL \| FREEZE` (L481–485). | Runtime mapping of traversal failure modes to existing timeout modes. |
| 11 | `find` / `map` / `filter` / `query` constructs | **C** | None — verified negative: no FIND/MAP/FILTER/QUERY/CANDIDATE tokens in Chord.g4. | New grammar; explicitly deferred by SU ("not adopted"); candidate for ADR-F last. |
| 12 | Candidate-set literals / first-class Chord values | **C** | None. | Deferred; per SU "Candidate Set" stays the runtime term, Chord naming may differ and must deliver developer value. |
| 13 | Exposure consents (web/CLI/Sutarti/API exposure declarations) | **A** | Manifest-side declaration; no grammar surface required. | Consent enforcement machinery at exposure seams. |
| 14 | Collection semantics (iteration/comprehension over `valueList`/`mapValue`) | **B/C boundary** | `mapKey`/`mapValue`/`valueList` value forms Exist (L617–620); no comprehension or iteration semantics. | B if expressed via existing constructs + runtime; C if comprehension syntax is wanted. Defer to ADR-F. |

---

## 2. Commission Special-Focus Items — Direct Answers

| Special-focus item | Classification | Basis |
|---|---|---|
| Capability filtering | **B** | Row 2/3 — persona `requires` + `uses`/`with` constructs exist; semantics new. |
| Resource filtering | **C** (declarative portion **A**) | Rows 4/5 — declaration Exists; predicate queries need operators. |
| Query operators | **C** | Row 6 — no operator grammar exists anywhere in filter positions. |
| Candidate sets | **A** (core) / **C** (literals) | Rows 7–10/12 — traversal, aggregation, determinism, timeout all covered by existing grammar; only literals would be new. |
| Query surfaces | **C** | Rows 11/14 — find/map/filter/query and comprehension are the genuinely new-grammar remainder. |
| find/map style functionality | **C** | Row 11 — no tokens exist; SU defers. |
| Collection semantics | **B/C boundary** | Row 14 — value forms exist; iteration semantics do not. |

---

## 3. Distribution Summary

- **A: 7 rows** — the entire plugin substrate declaration model (manifests, resource declarations, exposure consents) and the entire candidate-set traversal model (fan-out, aggregation, timeout shaping).
- **B: 3 rows + 1 boundary** — capability-class requirement semantics, uses/with filtering, AllInOrder strategy naming, collection iteration via existing constructs.
- **C: 4 rows** — strictly confined to **query surfaces**: predicate operators, resource predicates, find/map/filter/query constructs, candidate-set literals.

**Validation of the authority preference order (Inferred):** the core Plugin Architecture — identity, declaration, matching, candidate sets, traversal — is achievable with **zero new grammar**. C-class grammar is not required by any SU proposal's core; it arises only for the deferred query surfaces. This materially supports scheduling the query-surface ADR (ADR-F) last, after runtime models stabilise, and it means ECOS-E implementation need not block on grammar work at all.

**B-path note for resource predicates (row 5):** before adopting C-class operator grammar, a B-path exists — express resource constraints as named strategies (`> parallel strategy "gpu-min-8gb"`) evaluated by the runtime against declarative resource blocks. This keeps grammar stable at the cost of discoverability. Executor leaning: prefer the A/B path first; reserve C for when query surfaces are commissioned (ADR-F).

**Grammar-stability observation (Observed):** every B-class row extends value semantics or named strategies behind **existing tokens** (REQUIRES, WITH/ALL, STRATEGY, DETERMINISTIC, AGGREGATE) — no new keywords are introduced anywhere in B. The first new keyword the programme would need is confined to ADR-F scope.