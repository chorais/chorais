# D5 — ADR Recommendation Matrix
## ECOS-E Preparatory Evidence Review — Plugin Architecture Authority Discussion Review

Status: executor evidence review — non-binding. **No ADR is drafted, worded, or commissioned by this review.** This deliverable recommends boundaries and ordering only.

---

## 1. Recommended ADR Set

| ADR | Working title | Scope (belongs here) | Explicitly out (belongs elsewhere) | Key guardrails it must carry | Primary consumed evidence |
|---|---|---|---|---|---|
| **ADR-A** | Plugin Distribution, Manifest & Identity | Distribution → Manifest → Registrations → Registry Objects model; manifest as authoritative admission artefact; plugin identity = Distribution Identity; `name@version`; version-frozen-across-IR/Trace/Replay; atomic deployment; metadata hydration; namespace-family positioning; alias posture | Capability semantics (ADR-B); resource semantics (ADR-C); Chord grammar (ADR-F); web/DX plugin systems (remain separate, shared vocabulary only — AD pack A3) | Version is identity, not metadata (SU T1 rejection set); INV-25-additive design (canonical_registry_contract.py L774–780); FB-3 fabrication disposition; boundary-adapter marker preservation; atomicity = transaction boundary, not best-effort | D2 T1; discovery.py L155–472; hub.py FB-3 L395–417; INV-1/INV-4/INV-25 |
| **ADR-B** | Capability & Trait Architecture | Capability/trait as registry categories (PD-1); capability vocabulary and schema; matching semantics (matching ≠ selection ≠ resolution); capability-class dependency shape (`requires: vector-storage`); traits strong/weak; capability hydration from plugin level; empty-match → "Prerequisites Unsatisfied" failure class | Capability resolution (ADR-0100 A5 forbids a generic resolver — binding); resource declarations (ADR-C); query operator grammar (ADR-F); docs-layer catalogue ownership (disposition ADR-0068) | ADR-0100 A5 no-resolver + no-collapse; determinism begins at selection (matching output is non-frozen); CA-1/CA-2 wiring closure (authoring must feed the existing unfed seams, not add parallel ones); ADR-0068 consume-or-supersede | D2 T2; personaCapabilitiesBody Chord.g4 L282–287; admissibility envelope L2204–2224; ADR-0068; AD pack B1–B3 |
| **ADR-C** | Resource Architecture | Resource as registry category; resources belong to Nodes; measurement surfaces + availability surfaces; observation-not-assumption; federate observations (not assumptions); freshness (most-recently-known); resource filtering (not selection); JIT local vs advertised federated evaluation | Exposure surfaces — web/CLI/REST/Sutarti are **not** resources (SU T3; AD pack D3); capability/trait semantics (ADR-B); collector implementation standards beyond the declaration model | Resources are observed, not assumed; observation federation must not inherit `verify_signatures=False` posture (distributed_registry_sync_engine L184–224); resources never collapse into identity/capability/dependency (AD pack D3) | D2 T3; scenaResourcesBlock Chord.g4 L553–567; runtime_cache federated scoping L46–50/L219–232; AD pack D1–D3 |
| **ADR-D** | Resolution–Selection–Admission Pipeline & Candidate Set Runtime Model | Pipeline stage formalisation (Discovery→Matching→Candidate Set→Selection→Resolution→Admission→Scheduling); candidate-set first-class type + lifecycle (Unrealised/Realised-empty/Realised); Realise/Refresh/Count/Select/Iterate/Aggregate APIs; All()/AllInOrder() runtime semantics; selection policy layers + precedence resolution; registry-candidate progression; admission inexpensive-first ordering; resolution-may-fail (FB-3 disposition); empty-match failure placement | Chord query surfaces (ADR-F); trust evaluation internals (ADR-E consumes hooks); scheduler policy internals (existing machinery consumed) | Extends ratified ADR-0095 (semantic resolution domains) + ADR-0096 (deterministic selection) — consumed, not re-litigated; determinism begins at selection; candidate ordering frozen for AF-6 replay equality; refresh never occurs mid-deterministic-stage; resolution may fail despite valid object (FB-3) | D2 T5 + Part II; orchestration_surface.py L8760–8973; ADR-0095/0096; AD pack H1–H2 |
| **ADR-E** | Provenance, Trust & Integrity Surfaces | Plugin-origin provenance; provenance chain extension (…→ Plugin Distribution → Plugin Version → Namespace); INFO/DEBUG/TRACE levels; integrity-event records; change tolerances (dev/production); replay-under-current-trust; trust-layer hook surfaces (Discovery→Federation→Execution); publisher identity | Trust machinery redesign (governance machinery consumed, not redesigned — AD pack F3); P-4 unification timing (separately dispositioned; DEFER recorded in AD-ECOS-D-R1); integrity-model selection (multiple forms remain, none singular — SU T4) | Never collapse provenance/integrity/trust/governance; Integrity State → Governance Decision → Operational Consequence (never automatic execution failure); trust revocation never rewrites history; provenance immutable | D2 T4; provenance.py; RegistrySignature L100–108; envelope hashes L80–201; drift_detection L528–532; AD pack E1–E3, G1–G2 |
| **ADR-F** | Chord Query Surfaces & Collection Semantics | Query operators; resource predicate grammar; find/map/filter/query constructs; candidate-set literals (if any); collection iteration/comprehension semantics; Chord-visible naming for candidate traversal | Any runtime model (must consume stabilised ADR-B/C/D models); capability resolution grammar (A5 forbids) | Preference order satisfied first (runtime-only → extension → new syntax — D4 shows core needs zero new grammar); developer-value bar for Chord visibility (SU T6); must not expose internals | D4 matrix; SU T6; Chord.g4 negative-token verification |

---

## 2. Ordering and Why

```text
ADR-A  Plugin Distribution, Manifest & Identity
  ↓ (identity is the referent every other ADR attaches to)
ADR-B  Capability & Trait Architecture   ←→  ADR-C  Resource Architecture   [parallel-safe]
  ↓ (matching + resources feed the pipeline)
ADR-D  Resolution–Selection–Admission Pipeline & Candidate Set Runtime Model
  ↓ (pipeline defines the hooks trust/provenance integrate with)
ADR-E  Provenance, Trust & Integrity Surfaces
  ↓ (runtime models stable; grammar last by preference order)
ADR-F  Chord Query Surfaces & Collection Semantics
```

1. **ADR-A first** — identity is the referent: capabilities belong to registry objects hydrated from distributions, resources attach to nodes but are declared by distributions, provenance chains terminate at Plugin Distribution/Version, candidate sets order by namespace/plugin identity. Nothing downstream can be stabilised while version is hardcoded `"1.0.0"` (discovery.py L451) and fabricated at FB-3 (hub.py L395–417).
2. **ADR-B ∥ ADR-C parallel** — deliberately separate because AD decision pack C1/D3 bind capabilities, dependencies and resources to remain **separately representable** (no-collapse). Merging them into one ADR would invite the collapse the decision pack forbids. They share only the "matching, not selection" idiom.
3. **ADR-D after B/C** — the pipeline consumes matching output and resource declarations; its candidate-set model (D2 Part II) is the programme's first first-class collection type, so it must be specified against stabilised inputs. It extends ADR-0095/0096, which is why it must not precede them being consumed wholesale.
4. **ADR-E after D** — provenance/trust integrate at pipeline hooks (resolution trust hooks, admission ordering); specifying hooks before the pipeline exists would produce guessed seams. P-4 timing (DEFER, AD-ECOS-D-R1) remains authority-controlled and gates only the unification portion of ADR-E, not its surfaces.
5. **ADR-F last** — D4 demonstrates the core requires zero new grammar; grammar work is deferred until runtime models stabilise, per the authority preference order and SU T6's developer-value bar.

## 3. Boundary Rules (why these divisions exist)

- **Identity vs everything:** T1's rejection set (plugin ≠ provider, ≠ registry object; version ≠ metadata-only) is only defensible if one ADR owns the definition and others consume it.
- **Capability vs Resource vs Dependency:** three grammars already exist separately in Chord (persona `requires` L282–287; resources L553–567; `uses` L400–404) — the estate's existing separation is evidence for the ADR boundary, and AD pack C1/D3 make it binding.
- **Pipeline vs Trust/Provenance:** ADR-D owns "what happens"; ADR-E owns "what we can believe about what happened". SU T4's never-collapse rule is exactly a boundary rule between these ADRs.
- **Runtime vs Grammar:** A-class/B-class coverage (D4) means grammar can be its own ADR without splitting any runtime model across two documents.
- **ECOS-D boundary:** all six ADRs consume ADR-0095–0100 and FM-M1–M3 as ratified baseline; none re-litigates them; ADR-B explicitly carries the A5 no-resolver guard; reserved concerns (Blueprint, NATOS, Identity Correlation, Identity Retirement, generic Trait→Identity resolution) appear in no scope.

## 4. OQ-1 Disposition Input (from T1)

SU T1 left open whether Plugin becomes an ADR-0100 identity category or a dedicated successor ADR. Executor leaning (Inferred, non-binding): **dedicated ADR (ADR-A)**, because the blast radius (D3 P1/P2: High on four surfaces) exceeds a category-amendment shape, and ADR-0100's ten-category estate stays stable (its L35–111 category model, AF-5/AF-6 untouched). ADR-A would record the relationship to ADR-0100 (A1 extensible) without amending it. Final call is authority's at commissioning.