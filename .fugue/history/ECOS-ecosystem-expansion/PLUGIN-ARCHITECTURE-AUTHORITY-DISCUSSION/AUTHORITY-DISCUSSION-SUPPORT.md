# Authority Discussion Support — Plugin Architecture (Pre-ADR)

| Field | Value |
|---|---|
| Work unit | Plugin Architecture ADR — Authority Discussion Support Round |
| Deliverable | Discussion support analysis — Areas 1–6 |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | Authority Discussion Support Round (recorded at `00-COMMISSION-RECORD.md`, this directory) |
| Consumes | D1–D12 (`../PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION/`); AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01 |
| Boundaries | **No ADR drafted. No ADR wording proposed. No ratification positions attempted.** Recommended Directions are executor, evidence-based, non-binding. |
| Framing assumption | The future ADR will become the long-term Chorais extension protocol. |

---

# Area 1 — Plugin Identity

## Current Evidence

- A de facto plugin identifier already operates: the entry-point name, keyed into name-keyed buckets (ECOS-D:1 record L263–289; `chorais/execution/hub.py` L395–417) — but with fabricated attributes in fallback (FB-3: version `(1,0,0)`, provenance `workspace`, empty metadata), no namespace (PG-1), and no version surface on the entry-point mechanism.
- ADR-0100 ratifies ten identity categories, each carrying Purpose / Scope / Authority / Participation; categories are extensible-not-exhaustive (Amendment A1); the no-collapse rule is binding (§Decision 3) (ADR-0100 L35–111). **No Plugin category exists.**
- The only plugin-referencing constraint key today — `required_plugin_compatibility_classes` — references plugin *classes*, not plugin identity (`chorais/runtime/orchestration_surface.py` L14702–14712; D4 §2).
- No provider→plugin-of-origin binding is recorded anywhere (D1 §4, Missing).
- Decision pack: A1 recognises Substrate Plugin as a first-class architectural concept; A2 leans FAVOURABLE toward an identity category (none created); A3 rules shared vocabulary YES / shared runtime NO across the three plugin systems.

## Architectural Choices

| # | Choice | Statement |
|---|---|---|
| C-1 | **No Plugin identity category** | The plugin remains a de facto identifier (entry-point name + packaging metadata); identity authority stays with Registry Entry identity |
| C-2 | **Plugin as ratified ADR-0100 identity category** | Category extension via the Amendment A1 path; requires its own Purpose / Scope / Authority / Participation quadruple and an explicit non-collapse statement vs Registry Identity |
| C-3 | **Derived / manifest-carried plugin identity** | Identity exists and is carried (manifest field, metadata) but is not a ratified category |

Relationship choices (Plugin ↔ Provider ↔ Capability ↔ Registry Entry):

| # | Choice | Statement |
|---|---|---|
| R-1 | No formal binding | Status quo — loaded objects are anonymous once loaded |
| R-2 | Admission-time binding | Plugin identity recorded in admission records; objects remain unbound at runtime |
| R-3 | Carried binding | Entries and advertisements carry plugin-of-origin |

## Consequences

**C-1:** Zero migration cost. But PG-1/FB-3 persist as permanent informal-identity debt; plugin→plugin dependency (decision pack C2, UNDECIDED) is *unexpressible* — dependencies require referents; U-C1-2 ecosystem-population tracking has no measurement unit; for a long-term extension protocol, the primary extension subject stays informal. Future tranches consuming this: every ecosystem-onboarding tranche inherits the namespace problem.

**C-2:** Provenance, trust, and integrity chains become identity-keyed on the plugin (couples to Areas 4 and 6); plugin→plugin dependency becomes expressible; admission/audit records gain a stable referent. Costs: ADR-0100 AF-5 freeze obligations extend to a new domain — upgrade-vs-frozen-selection interaction becomes a design obligation (AF-6 replay equality means a plugin upgrade mid-lineage must have a defined identity/replay story); every future registry entry needs origin classification (core vs plugin-contributed); near-duplication with Registry Identity must be actively prevented by the no-collapse rule. Future tranches consuming this: provider-onboarding, plugin-dependency, publisher-trust tranches.

**C-3:** The cheapest path that partially fixes FB-3/PG-1; weakest guarantees — non-ratified identities drift, which is exactly today's recorded condition under a different name.

**R-1:** Provenance asymmetries worsen at plugin boundaries (D5 §4); no attribution is possible.
**R-2:** Minimal change; admission audit becomes possible; result-level provenance consistency (decision pack E3) still not guaranteed.
**R-3:** Full attribution — the biggest lever for E1/E3 provenance goals; cost: every loader and boundary site must maintain the binding — the recorded boundary-adapter marker drop (`chorais/execution/registry_entry_boundary_adapter.py` L105–119) demonstrates how bindings get lost today.

## Recommended Direction (executor, non-binding)

The evidence leans **C-2 with R-2 as minimum** (R-3 if the E1 provenance goals are adopted): a plugin identifier is already operating de facto — C-3 is effectively today's state under a different name — and ratifying it converts an informal, attribute-fabricating identifier into a governed one. Decision pack A1 already recognises the substrate plugin as first-class; the category is the natural completion. Non-collapse with Registry Identity must be explicit in any category definition.

## Questions Requiring Authority

1. Freeze semantics: does Plugin Identity freeze per version (AF-5), and what is the replay consequence (AF-6) when a plugin upgrades mid-lineage?
2. Binding depth: R-2 (admission-time) or R-3 (carried)?
3. Under A3 (shared vocabulary YES), does web `PluginManifest.name` (`chorais/web/plugins/schema.py` L105) map into the plugin namespace, or remain a DX-side alias?

---

# Area 2 — Capability-Based Dependencies

## Current Evidence

- `required_tool_capabilities` is enforced-but-unauthored: exactly 2 production consumers (`chorais/runtime/admissibility.py` L452–482 deterministic-selection seeding; L1668–1694 governance-block with default-deny L1671), zero producers (CA-1); permissive coercion `_to_string_set` (L1939–1956, CA-5).
- The `ProviderCapabilityEnvelope` channel has zero construction sites and its provider-path admissibility wiring site is unlocated (CA-2 pair, Unknown).
- Two disjoint catalogues: runtime string-sets vs ADR-0068 Proposed `capability.<verb>.<variant>` (docs-only) — no binding between them.
- The chord dependency grammar deliberately excludes trait clauses (DE-5); no range semantics (DE-4).
- Decision pack: B1 capabilities first-class; B2 capability-class requirements FAVOURABLE (no adoption); B3 declaration ≠ resolution — no generic resolver, ADR-0100 A5 binding.
- Binding boundaries: A5 (no generic Trait→Identity resolver); ADR-0095 (resolution is identity-keyed across domains); ADR-0096 (deterministic selection & identity freeze); no-collapse rule.

## Architectural Choices

| # | Choice | Statement |
|---|---|---|
| C-A | **Predicate-only channel** | Requirements are class-level constraints evaluated against advertisements (requirement ⊆ allowed style) — no satisfiability search; adoption = authoring surface + vocabulary binding |
| C-B | **Satisfiability-aware channel** | The platform may check existence-of-advertisement ("does some installed plugin claim `vector-storage`?") at selection or admission |
| C-C | **Resolution channel** | Requirements resolve to implementations — **pre-discarded** by B3 and ADR-0100 A5; listed only to bound the option space |

Authoring-surface sub-choices: chord grammar amendment (revisits the DE-5 recorded exclusion) vs manifest/metadata authoring outside chord.

## Consequences

**C-A:** Conservatively consistent with A5 — a class predicate never becomes an identity reference; matches today's enforcement semantics exactly; deterministic selection already consumes requirements pre-freeze (L452–482), so freeze bundles must capture requirement sets or AF-6 replay breaks. Risk: an unsatisfiable requirement has no defined answer — without a loud-failure rule, the fallback culture (FB register, `hub.py` L395–417) will synthesise one, violating the M-S9 loud-resolution direction recorded in ECOS-D:5.

**C-B:** More useful for ecosystem composition, but it is a *new mechanism*: existence-checking over advertisements is resolution-adjacent, and this is precisely where A5 pressure would concentrate. It would require a determinism rule (the advertisement set must be frozen/ordered) and a placement decision (selection input vs admission validation). Not forbidden by A5 on its face — but it is the decision that most needs explicit authority eyes.

**C-C:** Excluded.

**Vocabulary:** without unifying runtime string-sets with the ADR-0068 Proposed catalogue, `vector-storage` has no owner — a recurrence of PG-1 in a new dimension. `required_plugin_compatibility_classes` must be dispositioned relative to the same vocabulary (decision pack C1 says identity/capability/resource dependencies remain separately representable).

**Sequencing constraints from evidence:** CA-2 must be resolved before capability requirements are wired into provider selection (the provider-path admissibility wiring site is unlocated — wiring authoring before locating enforcement would be premature); CA-5 permissive coercion should be closed before requirements become authorable (silently-typed requirements defeat class semantics).

**Future-tranche consumption:** the provider-delivery tranches (named future consumers of the ECOS-D substrate) consume the authoring surface; chord tooling tranches consume any grammar amendment; vocabulary-governance work consumes the catalogue unification.

## Recommended Direction (executor, non-binding)

**C-A (predicate-only)** is where the recorded machinery, B3, and A5 all point. Treat C-B (satisfiability) as a separate, explicitly-authorised mechanism if wanted at all — do not let it arrive by accretion. Sequence: vocabulary unification → CA-2 resolution → authoring surface. Do not route authoring through chord without an explicit DE-5 amendment decision.

## Questions Requiring Authority

1. Authoring surface: chord (amending DE-5's recorded exclusion) or manifest/metadata?
2. Is satisfiability checking wanted at all; if yes — selection input or admission validation, and under what determinism rule?
3. Which catalogue becomes authoritative post-unification (ADR-0068 Proposed vs runtime string-sets)?
4. Unsatisfiable-requirement semantics: loud failure, and at which stage?

---

# Area 3 — Resource Declaration

## Current Evidence

- D9: **no resource declaration mechanism exists anywhere**; the only resource-adjacent machinery is posture ceilings (`chorais/runtime/orchestration_surface.py` L14702–14712: maximum_memory_MB, forbidden_providers/operations, …) and untyped mutable state (`provider_info`, `chorais/runtime/context.py` L393).
- Decision pack: D1 leaning — support required/optional/forbidden declaration; D2 example list includes network, filesystem, databases, message buses, vector stores, external APIs, web exposure, Sutarti exposure; no schema adopted; D3 — resources distinct from identity/capability/dependency, no collapse.
- Federated routing policies (local/remote/hybrid) exist in X.8.4.5 and consume exactly this class of environmental input.
- The commission's framing: this is "probably where future cloud integrations will live"; provider *delivery* remains outside tranche missions (AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 §Provider Boundary).

## Architectural Choices

| # | Choice | Statement |
|---|---|---|
| C-R1 | **First-class plugin-declared resources** | required/optional/forbidden declarations with a controlled resource-class vocabulary; declaration-only first pass (validated at admission, enforced nowhere yet) |
| C-R2 | **Posture-only** | Resources remain operator/governance-declared (current direction); plugins cannot self-describe |
| C-R3 | **Resource classes merged into the capability vocabulary** | **Pre-discarded** — violates decision pack D3 and the no-collapse family; listed to bound the space |

Scope boundary (what belongs in Resources):
- **Belongs:** environmental existence/availability classes — filesystem, network, message bus, database, vector store, external API endpoints. These are things whose existence can be verified or gated; the evidence-consistent inclusion set.
- **Does not belong:** behavioural contracts (capabilities), identity references (dependencies), provenance (Area 4), governance profiles (decision pack F2 evaluates separately), provider *implementation* (declaration ≠ delivery), and — flagged rather than pre-decided — **web/Sutarti exposure** (see the boundary question below).

## Consequences

**C-R1:** Enables the cloud-integration future the commission hypothesised without any provider delivery; gives EBA-P §8 admission something material to validate; trust interaction is real — declaring "AWS Account" is a materially larger trust event than "filesystem read", so resource classes feed trust classification inputs (the X.8.4.5 classification-inputs precedent). Risk: a *third* vocabulary domain must be owned from day one, or PG-1 recurs here too. Future tranches consuming this: any cloud/service-integration tranche; federated routing work; admission-validation work.

**C-R2:** No new surface; the D9 gap persists; ecosystem discovery cannot answer "what does this plugin need to run".

**C-R3:** Violates no-collapse.

**Coupling:** resource declarations become trust/integrity artefacts once they exist in manifests (Area 6 coupling).

## Recommended Direction (executor, non-binding)

**C-R1, declaration-only first pass**, environmental-only scope, controlled vocabulary from day one, explicit non-collapse statements to capability/dependency/exposure. Deferring enforcement avoids inventing mechanisms the evidence does not yet justify.

## Questions Requiring Authority

1. Do the "Web Exposure" / "Sutarti Exposure" items in the D2 example list belong in Resources, or in the Exposure Model (Area 5)? They straddle the boundary.
2. Is admission-time resource validation in scope for the first ADR pass, or declaration-only?
3. Do posture ceilings cross-check declared resources (e.g., `maximum_memory_MB`)?

---

# Area 4 — Plugin Provenance

## Current Evidence

- D5 recorded asymmetries: persona exits strip injected values while assembly/cluster/scena envelope exits are attach-only (the C-2 gap, grep-verified; two exit policies where the domain implies one, P-1); federated paths BLOCK on missing provenance while the local fallback *fabricates* it (`workspace`, `hub.py` L395–417); the boundary adapter drops the provenance marker (`registry_entry_boundary_adapter.py` L105–119); the web system carries no provenance fields.
- Provenance machinery exists: IR tags (`chord/ir/types.py` L215–244), `DiscoverySecurityMetadata` propagation claim (L93–103), provider provenance event chain (`chorais/providers/provenance.py` L48–58, L125–135).
- P-4 unification is specified-not-performed; timing deferred (AD-ECOS-D-CLOSURE-REVIEW-01 §P-4).
- Decision pack: E1 first-class + explicit ADR section; E2 — "what provenance must survive plugin boundaries" is ADR-owned; E3 — the principal concern is *consistency*, not creation.

## Architectural Choices

| # | Choice | Statement |
|---|---|---|
| C-P1 | **Single survival policy** | One rule for what survives plugin boundaries, with explicitly enumerated transform points — resolves P-4 as an ADR consequence |
| C-P2 | **Per-boundary policies** | Different survival rules per exit/boundary type — today's recorded state (the C-2 gap) |
| C-P3 | **Strip-by-default** | Generalise the persona-exit behaviour — removal-first |

Plus an orthogonal choice: **plugin-origin attribution** — a field on plugin-produced results naming the producing plugin (contingent on Area 1 plugin identity).

## Consequences

**C-P1:** Provenance consistency (E3) becomes enforceable; federated strictness and local behaviour align. Replay impact must be assessed — provenance tags participate in effective-IR identity computations (that is why the strip machinery exists), so the P-4 regression bar (K.5 golden corpus + characterisation flip, ECOS-D:7) becomes the adoption cost. P-4 timing and the ADR's provenance section are therefore *coupled*: the ADR either mandates unification or must describe both policies.

**C-P2:** The E3 consistency concern is unresolvable by definition; the ADR would document a known asymmetry as architecture.

**C-P3:** Cleanest determinism story (the strip machinery exists precisely for this); loses attribution; conflicts with federated BLOCK-on-missing and with E1.

**Attribution:** with plugin identity (Area 1 C-2), results can carry origin = Plugin Identity — the single biggest provenance-consistency lever. Without it, provenance carries ad-hoc unnamespaced strings — the PG-1 pattern again.

**Future-tranche consumption:** the P-4 execution work (timing already open); federated trust work; any plugin-attribution feature work.

## Recommended Direction (executor, non-binding)

**C-P1** with plugin-origin attribution contingent on Area 1 C-2. Surface the P-4 sequencing decision to authority now — before the ADR's provenance section can describe one policy, authority must decide whether P-4 executes first or is an adoption consequence.

## Questions Requiring Authority

1. Is plugin-origin provenance mandatory on plugin-produced results?
2. P-4: executed before ADR drafting (so the ADR describes one policy), or as an ADR-adoption consequence?
3. Does any provenance *removal* remain authorised at plugin boundaries beyond the existing injected-value strip purpose?

---

# Area 5 — Exposure Model

## Current Evidence

- D10 chain: registry access (`chorais/execution/runtime_registry.py` L9–49; `hub.py` L375–417); X.9-gated `invoke_provider` (ECOS-D:5); CLI Mode B with loud resolution (M-S9) and byte-identity deterministic path (`chorais/cli/provider_transport.py` L1–25, L154–205); Sutarti import-level in-process coupling (8 registries + hub + `ExecutionEngine`); web `/api/runtime/plugins` (web plugin system, roles viewer/operator/admin — `chorais/web/plugins/schema.py` L108); plugin→plugin invocation Missing; general API exposure Unknown.
- EBA-P defines a boundary + protocol model (§3 L156–185, §5 L230–260) — the Sutarti coupling does not currently use it.
- CR-08 establishes the per-route authorisation pattern: every exposure route names its authorisation instrument (host pins `require_governance_carriage=True`; CLI operator invocation is the authorisation; X.9 gate remains enforcement — ECOS-D:5 §12 design decision).
- ADR-0097 (RegistryHub architectural role) + ADR-0100 A3 (hub = access host/carrier, never authority) already make registry access first-class and identity-keyed.
- Decision pack: H1 lists the mechanisms; H2 — OPEN.

## Architectural Choices

| Surface | Choice A | Choice B |
|---|---|---|
| Registry access | First-class (already, per ADR-0097/ADR-0100) — keep | — |
| CLI Mode B | Promote to a named first-class exposure surface (the CR-08 semantics are already recorded as architectural, ECOS-D:5 §12) | Leave as CLI implementation detail |
| Web | Keep web-system-scoped (decision pack A3: DX/GOV concern, shared runtime NO) | Generalise to substrate plugins (new trust/exposure surface) |
| API | Define a protocol-level exposure contract — the crux of the "long-term extension protocol" framing | Registry-only + explicitly reserved seam |
| Sutarti | Keep import-level coupling | Migrate to the EBA-P protocol boundary |
| Plugin→plugin | Design registry-mediated indirect invocation (resolve a capability through the hub) | Explicitly out-of-scope / reserved |

## Consequences

- Every first-class exposure surface needs three recorded things: a **named authorisation instrument** (CR-08 pattern generalises), an **application point for trust** (X.8.4.2 binding trust applies at invocation boundaries), and **governance-carriage semantics**.
- **API-as-protocol** is where the extension-protocol ambition becomes real or not: versioning, authn/authz, error mapping (`unified_error_mapping` already exists and is even imported cross-package by Sutarti). Deferring with a reserved seam preserves optionality — but every additional import-level consumer (Sutarti today) raises the eventual migration cost.
- **Plugin→plugin** is the highest-risk surface: recursion, governance stacking, and provenance chaining across plugin boundaries (directly stresses Area 4). Deferral is cheap *if recorded as an explicit reservation*; accidental ad-hoc invocation through registry indirection would arrive ungoverned.
- **Implementation-detail candidates:** websocket internals, presence-frontend loader specifics, Sutarti internal wiring — these are consumers, not contract surfaces.
- **Future-tranche consumption:** an API/protocol tranche; Sutarti decoupling work; web-generalisation work; any plugin-composition work consumes the plugin→plugin decision.

## Recommended Direction (executor, non-binding)

First-class: **registry access (already), CLI Mode B (already architecturally recorded), and plugin-side exposure declarations** — a consent surface stating which routes may invoke the plugin, generalising the CR-08 per-route authorisation pattern. Keep web specificity and Sutarti internals as consumers, not contract. Reserve API-as-protocol and plugin→plugin *explicitly* (in-scope vs reserved is the authority question below).

## Questions Requiring Authority

1. API exposure: in-scope contract for the first ADR, or reserved seam?
2. Sutarti: migrate to the EBA-P protocol boundary — whether, and when?
3. Plugin→plugin invocation: in scope, reserved, or rejected?
4. Does substrate-plugin web exposure exist as a concept (distinct from the web plugin system's own surfaces)?
5. Do plugins declare exposure consents (which surfaces may invoke them)?

---

# Area 6 — Trust & Integrity

## Current Evidence

- Trust is already layered: discovery gate (source-type → trust level, ACCEPT/WARN/BLOCK/FAIL_CLOSED — `chorais/discovery_security_gate.py` L11–22, L41–47, L661–670) → X.8.4.5 federation → X.8.4.2 execution binding trust (mismatch = BLOCK).
- D6 §4 future-metadata mapping: Signature/Hash/Source/Trust Class **Present**; Publisher/Maintainer **Missing**; Execution Class partial (`loader_layer`).
- D7: five+ integrity models operating — XM8 byte-identity (`tests/fixtures/mvp/lockdown_manifest.json`), replay equality (ADR-0100 AF-6), determinism hashes (`chorais/runtime/envelope.py` L80–201), authority-set admission (gate L214–216), cache validation (web); signature contract layer Present (`chorais/execution/canonical_registry_contract.py` L102–107; 8-stage pipeline L272–282) but the **wired verifier is permissive** (MISSING accepted — `registry_entry_boundary_adapter.py` L391–393); hardcoded HMAC secrets recorded.
- Decision pack: G1 integrate with trust, do not replace; G2 evaluate integrity participation, no model selected.

## Architectural Choices

| # | Choice | Statement |
|---|---|---|
| C-T1 | **Consume-only** | Plugin trust = whatever the existing machinery computes; no new concepts |
| C-T2 | **New plugin-specific trust classifiers** | A plugin trust class / new classifier alongside `LoaderTrustClass` |
| C-T3 | **Consume + extend inputs** | Declared publisher/maintainer/signature manifest becomes new *inputs* to the existing classifier — no new classifier |

Integrity participation (per artefact class — the G2 "evaluate" framing made concrete):

| Artefact | Candidate models (from evidence) |
|---|---|
| Plugin manifest | Hash + signature (precedent: web ETag derived from manifest hash) |
| Advertisements (capabilities / resources) | Vocabulary integrity — catalogue binding (integrity of *meaning*, not crypto) |
| Results | Provenance chain (Area 4) + replay equality (AF-6) + determinism hashes |
| Programme estate | XM8 byte-identity — a plugin-level analogue would need a governance owner (XM8 is programme-close-owned) |

## Consequences

**C-T1:** Zero machinery change; consistent with G1. But for third-party ecosystem plugins the trust signal is weak — every plugin lands AUTHORIZED-by-source-class, with no publisher accountability; for a long-term extension protocol this is thin.

**C-T2:** Duplicates `LoaderTrustClass`; any machinery redesign contradicts G1.

**C-T3:** Minimal change, maximal reuse — the gate already consumes declared and derived inputs (`DiscoverySecurityMetadata` fields, L93–103). The crux is the **trust-scale question**: does publisher trust raise a plugin's effective source-class? That single decision carries most of the weight.

**Permissive-verifier coexistence:** the wired verifier accepts MISSING while the discovery gate is fail-closed — both patterns coexist in the recorded estate. If plugin manifests become signed artefacts, MISSING-accepted cannot stand for them; this is a decision to surface, not a default to inherit.

**XM8 analogue:** a plugin-level freeze discipline would need an owner with equivalent governance weight; XM8's owner is Programme-Close.

**Future-tranche consumption:** trust-hardening/certification work; programme-close (XM8); any manifest-signing work; publisher ecosystem work.

## Recommended Direction (executor, non-binding)

**C-T3** — extend the existing classifier's inputs rather than adding classifiers. Map integrity participation per artefact class as tabled above; select no single model (G2). Surface the permissive-verifier coexistence as an explicit decision.

## Questions Requiring Authority

1. Does publisher trust become a declared input to the existing classifier — and does it move the trust level?
2. Fail-closed vs MISSING-accepted for plugin manifests specifically?
3. Which integrity model applies to which artefact class (table above as the starting map)?
4. Does a plugin-level freeze discipline (XM8 analogue) exist — and who owns it?

---

# Cross-Cutting Observations

## Couplings between areas

| Coupling | Statement |
|---|---|
| Area 1 ↔ Area 4 | Plugin-origin attribution (E1 goals) requires plugin identity (C-2). Identity and provenance are one decision cascade, not two. |
| Area 2 ↔ Area 6 | Capability vocabulary integrity is an integrity concern; requirement authoring is blocked on CA-2 and CA-5 closure. |
| Area 3 ↔ Area 5 | "Web/Sutarti exposure" as resource classes vs exposure declarations is one boundary question spanning both areas. |
| Area 4 ↔ P-4 | The ADR's provenance section and the deferred P-4 timing decision are coupled; sequencing must be chosen consciously. |

## Sequencing constraints (from recorded evidence)

1. CA-2 resolution → before capability-requirement authoring is wired to provider selection.
2. Vocabulary unification → before any authoring-surface design (otherwise an ownerless namespace is born).
3. Plugin identity category (if adopted) → before plugin-origin provenance fields.
4. P-4 sequencing decision → before the ADR's provenance section is drafted.

## Where the "extension protocol" lives

If the future ADR is the long-term Chorais extension protocol, the areas that make it one are **API exposure (Area 5)**, **capability vocabulary (Area 2)**, and **plugin identity (Area 1)** — these merit the deepest authority discussion. **Resources (Area 3)** carries the largest greenfield cost and the highest premature-design risk. Trust/integrity (Area 6) and provenance (Area 4) are primarily *integration* decisions over machinery that already exists.

---

# What this round deliberately does not do

- No ADR drafted; no ADR wording proposed; no ratification positions attempted (per commission).
- No choice is adopted anywhere in this document; every Recommended Direction is an executor, evidence-based, non-binding input.
- No new evidence invented; every claim traces to D1–D12 locators or directly verified code sites.
- No new gap-register entries; the registers stand as recorded (PG/DE/CA/FB/PB + intake + U-C×4), destined for the ADR per AD-ECOS-D-CLOSE-REVIEW-01.