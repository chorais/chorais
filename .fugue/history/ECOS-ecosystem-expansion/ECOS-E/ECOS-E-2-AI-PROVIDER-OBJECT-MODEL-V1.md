# ECOS-E:2 — AI Provider Object Model v1

## 1. Identification

| Field | Value |
|---|---|
| Programme | ECOS (ECOS-ecosystem-expansion) |
| Tranche | ECOS-E — Provider Expansion: Cognition & Memory |
| Stream | A — AI Provider Discovery & Delivery |
| Work Unit | ECOS-E:2 — AI Provider Object Model Discovery |
| Deliverable | AI Provider Object Model v1 (REQUIRED) |
| Consumer | ECOS-E:3 (AI Provider Engine Assessment) |
| Status | COMPLETE — PENDING RECONCILIATION |
| DECOR Anchor | DECOR-ECOS.6 |
| Date | 2026-11-05 |
| Authority | figurativelycthulhu (Programme Authority / Tech Lead) |
| Implementation Authority | NONE (per commission) |
| Architecture Authority | NONE (per commission) |
| Authority Context | RECORDED — `ECOS-E-2-AUTHORITY-CONTEXT-NOTE.md` (informational, non-authoritative): "ECOS-E:3 is authorised to treat Object Model v1 as the current provider declaration baseline." |

**Status of this model:** a discovery output. It defines declaration content
and representation strategy. The schema in §10 is **illustrative until
separately adopted**. Nothing here amends an ADR, ratifies architecture, or
defines a final contract (E-R1; commission non-goals).

---

## 2. Consumed Inputs

### 2.1 ECOS-E:1 Outputs (all consumed)

- `ECOS-E-1-AI-PROVIDER-CLASSIFICATION-REPORT.md` — six-provider
  classification, matrices, D-1…D-6, OQ-1…OQ-12, AE-1…AE-5, CED entries
- `ECOS-E-1-EVIDENCE-A.md`, `ECOS-E-1-EVIDENCE-B.md` — primary-source
  evidence base
- `ECOS-E-1-AUTHORITY-CLOSURE-STATEMENT.md` — closure determinations
- `contract-evolution-delta-ledger.md` — CED-1…CED-9 with dispositions

### 2.2 ECOS-I Concern Records (all five reviewed)

| Record | Review Purpose | Outcome (§11) |
|---|---|---|
| ECOS-I-CR-001 | Avoid duplicating investigation (transport/encoding) | Modelling position recorded — declaration home found |
| ECOS-I-CR-002 | Avoid resolving reserved concerns (embedding boundary) | AI-side representation recorded; cross-family question remains routed |
| ECOS-I-CR-003 | Provider identity granularity | Modelling position recorded — within ADR-0101 |
| ECOS-I-CR-004 | **AE-4 confirmation task (DQ-6)** | Confirmation COMPLETED — see §9 |
| ECOS-I-CR-005 | Avoid entering ECOS-H territory (auth/trust) | Declaration home recorded; trust untouched |

### 2.3 Accepted Baseline (read-only consumption)

- **ADR-0101** — Plugin → Distribution → Manifest → Registrations → Registry
  Objects; version-is-identity; **§5.3: declaration content reserved for
  future ADRs / discovery** — this is the authorising hook for the object
  model: declaration *schema* is discovery content, not ADR amendment
- **ADR-0102** — Capability ("What can it do?"), Trait ("How does it do
  it?"), traits non-identity and extensible (§9), capability registration
  (§8), matching output (§11), BC-1..BC-4 boundary constraints
- **ADR-0103** — Resources belong to execution environments (§6);
  capabilities/traits/identity may *reference* resources but do not own
  them; Observed ≠ Unknown ≠ Unavailable (§7.3); declared requirements are
  not observed Resources (§8.4); availability states §9.2; Registry Object
  runtime states deferred (§9.3)
- **ADR-0093 (EBA-P)** — host/boundary/engine separation; the boundary
  *protocol* is the engine-seam transport (NATOS), distinct from
  provider-facing protocol surfaces; EBA-P adds no new authorities
- **Shared Understanding (binding per E-R10)** — `ai-provider-model` (AI
  provider definition, metadata areas, protocol principle, embedding
  principle, selection principle, illustrative capability/trait candidates);
  `provider-family-model` (families are registry-object classes, not
  engines/implantations/transports)

---

## 3. Method

The commission's burden: **represent reality faithfully, do not invent an
idealised provider system.** Method:

1. Take the ECOS-E:1 matrices (§5.1–§5.4 of the Classification Report) as
   the reality to be represented.
2. For each discovery question (DQ-1…DQ-7), determine the *minimum*
   representation that covers all six providers — admitting a slot only
   where evidence demands it (risk R1).
3. Classify every observed axis into exactly one home: capability, trait,
   resource, protocol surface, or governance metadata (risk R3).
4. Verify every provider is representable end-to-end (risk R2) — §8.
5. Confirm no ADR-level concept was redefined (risk R4) — §12.

---

## 4. The Object Model

### 4.0 Overview

The smallest truthful model has **six declaration slots** around one
identity, consuming ADR-0103 observations for the environment:

```text
AI PROVIDER (Registry Object; ADR-0101 identity)
├── 1. Identity & Origin .................. governance metadata
├── 2. Protocol Surfaces [0..n] ........... protocol declarations
│      (shape, endpoint, encodings, auth posture, constraints)
├── 3. Capabilities [0..n] ................ capability declarations
│      + reachability CONDITIONS [0..n]
├── 4. Traits [0..n] ...................... descriptive declarations
├── 5. Model Profiles [0..n] .............. model-scope declarations
│      (context, dimensionality, modality, conditions)
└── 6. Constraints [0..n] ................. operational constraint notes

ENVIRONMENT RESOURCES ..................... ADR-0103 observations
                                           (owned by environments;
                                            referenced, never owned
                                            by the provider)
```

Everything else observed in ECOS-E:1 is either derived from these slots or
is an environment observation.

---

### 4.1 Provider Identity (DQ-1; AE-3 / CR-003)

**What identifies each thing:**

| Thing | Identifier | Basis |
|---|---|---|
| **Provider** | Registry Object identity = Plugin Identity + Registration Identity (ADR-0101 §7), e.g. `stdlib.ai.ollama@1.0.0`. Version is part of identity (§6.3). | ADR-0101 |
| **Provider Surface** | *Not separately identified.* A surface is a **declaration owned by the provider** (manifest content per ADR-0101 §5.3). Addressed as provider-relative: "surface `openai-chat` of provider X@v". | Evidence: Exo exposes 3 shapes, llama.cpp 4 — all governed as one provider |
| **Provider Instance** | Identified by **observation**, not declaration: (provider identity + surface + observation source + observation time) per ADR-0103 §7.2. Instances are not registry objects in v1. | ADR-0103 §5.4 (externally reachable things are observation subjects) |
| **Capability Source** | The model profile (§4.7) or provider configuration state that delivers a capability. Referenced by capability conditions; **not independently identified** in v1. | Evidence: capability delivery varies by model class (vLLM) and configuration (llama.cpp pooling) |

**Modelling position on AE-3 (D-3):** identity is **per provider**; protocol
surfaces are **per-surface declarations without independent identity**. The
evidence demands per-surface *representation* (Exo's three shapes carry
different encodings and capability reachability) but does not demand
per-surface *identity*: selection targets capabilities, governance targets
the provider, invocation targets (provider, surface) pairs. This position
sits **within ADR-0101** (declarations are manifest content) — no manifest
granularity change is required by the evidence so far. CR-003 pressure is
addressed at object-model level; final retirement awaits ECOS-E:6 validation
(§11).

---

### 4.2 Protocol Surfaces (DQ-5; D-3, D-1 / CR-001)

**Position: protocol surfaces are independent declarations** — neither
traits, nor resources, nor capabilities. Each provider declares zero or more
surfaces; each surface carries:

| Surface attribute | Content | Evidence demand |
|---|---|---|
| `shape` | The wire convention implemented: `ollama-native`, `openai-chat`, `openai-responses`, `openai-completions-legacy`, `anthropic-messages`, `grpc`, `websocket-realtime`, `provider-orchestration`, `in-process-api`, … | Exo: three shapes at one edge; llama.cpp: four; the OpenAI family is itself a shape |
| `endpoint` | Address or locality of the surface (URL, socket, in-process) | All native/OpenAI surfaces |
| `encodings` | Streaming/wire encodings supported: `sse`, `ndjson`, `named-events`, `websocket`, `none` | **D-1's home**: same capability, different encodings (Ollama NDJSON vs convention SSE; Responses named events) |
| `auth-posture` | Descriptive: `none` / `bearer` / `api-key` / `unknown` + notes | D-5 / CR-005; §4.8 |
| `constraints` | Surface-level operational notes (e.g. "parameter subset — no logprobs/tool_choice"; "`/invocations` unauthenticated") | Ollama `/v1` documented subset; vLLM auth gap |
| `capability-reachability` | Which declared capabilities are reachable *through this surface* | Ollama: tool-calling native yes, `/v1` subset gaps; `num_ctx` unsettable via `/v1` |

**Explicit placement decisions (capability-inflation guard, R3):**

- **Streaming is not a capability.** The shared-understanding candidate list
  is illustrative, not final; the evidence (one capability, three encodings;
  encoding varying *across surfaces of one product*) places encoding on the
  surface. A derived "can stream" predicate for selection is computable from
  surface encodings without a first-class capability slot.
- **"openai-compatible" is not a trait.** A per-provider boolean trait would
  duplicate and falsify per-surface reality (llama.cpp and Exo are
  openai-compatible *on one surface and other shapes on others*). The
  protocol principle of the shared understanding (protocol independent from
  capability) is extended: protocol is also independent from traits.

EBA-P relationship: EBA-P's protocol is the engine-seam boundary protocol
(NATOS); provider-facing surface declarations are registry declaration
content. The two do not collide; no EBA-P modification is implied.

---

### 4.3 Capabilities & Conditions (DQ-2; D-2, CED-3, CED-5)

**Position: a capability is a functional outcome (ADR-0102 §5.1) plus an
ordered set of reachability conditions.** Capabilities are **not binary** in
the landscape; they are *conditional*:

```text
Capability declaration := {
  capability     : capability token (provisional vocabulary)
  conditions     : [ Condition ]      # empty = unconditionally available
  surface-bindings : [ surface ref ]  # through which surfaces reachable
}

Condition := {
  scope      : model | configuration | deployment
  expression : descriptive predicate
  state      : verified | asserted | unknown    # ADR-0103 §7.3 honesty
}
```

**The three condition scopes, each demanded by evidence:**

| Scope | Meaning | Observed instances |
|---|---|---|
| `model` | Reachable only for specific models or model classes | vLLM embeddings (pooling model class); reasoning output (reasoning models); Ollama reasoning (`think` on reasoning models) |
| `configuration` | Reachable only under specific instance configuration | llama.cpp embeddings (`--pooling` mode); Exo image generation (`EXO_ENABLE_IMAGE_MODELS=true`) |
| `deployment` | Reachable only under a specific deployment posture | vLLM embeddings (deployment-exclusive per instance — pooling *or* generation, not both) |

**Provisional capability vocabulary (from evidence, not speculation).**
Tokens marked *provisional*; standardisation is a later stage of the
commission's ordering and belongs to validation/ECOS-E:6:

```text
generate · chat · complete (legacy) · embed · reason · tool-calling ·
structured-output · rerank · vision-input · audio-input · audio-output ·
image-generation · fine-tune · serve-lora
```

CED-5 assessment: the landscape capabilities absent from any earlier
vocabulary (rerank, image-generation, audio-in/out, fine-tune) are admitted
as first-class capability tokens. No axis was inflated into a capability
where a condition, trait, or surface attribute suffices (R3): see §7.

**Embedding representation (CR-002, AI side).** The `embed` capability
carries conditions and the dimensionality answer lives on model profiles
(§4.7) — model-owned, not provider-owned. The *cross-family* AI/Memory/
Knowledge boundary question (CR-002) is **not resolved here**; this model
records only the AI-side representation.

---

### 4.4 Traits (DQ-3; CED-6)

**Position: traits remain descriptive, non-identity, extensible
(ADR-0102 §5.2, §9).** The model defines *which* traits matter by effect,
not a closed enumeration:

| Effect | Traits observed to matter | Declaration expectation |
|---|---|---|
| **Selection** | `local` / `remote` / `hybrid`; `single-node` / `distributed` / `mesh-capable` | Required where they differentiate candidates (shared-understanding selection principle: capability-driven selection) |
| **Admission** | None observed that admission requires beyond origin/governance (§4.8) | No admission-specific trait slot in v1 |
| **Execution** | `training-capable` (+ method detail), `mesh-capable` (+ join-gate detail), hardware-breadth descriptors | Optional; descriptive |
| **Governance** | None observed — governance consumes origin/constraints, not traits | BC-3 trust boundary respected |

CED-6 assessment: `mesh-capable` (with zenoh join-gate attributes: cluster
name, version/build matching) and training-method granularity (LoRA/QLoRA/
DPO/GRPO/FP8 as `fine-tune` capability attributes) fit the extensible trait
model without new trait machinery. Traits may carry attribute detail.

---

### 4.5 Resources & Ownership Scopes (DQ-4; **D-4 — central output**)

**Resolved modelling position on D-4:** resource-and-limit facts carry one
of **three ownership scopes**, and the scope is part of the fact's identity:

| Scope | Owner | Representation | Evidence |
|---|---|---|---|
| `environment` | The execution environment (ADR-0103 §6: nodes, runtimes, infrastructure) | **Observed Resources** only — gpu_vram, cpu, memory, reachability. Never declared by the provider; referenced. | ADR-0103 §5.1, §6; Exo hardware asymmetry; vLLM/Unsloth hardware breadth |
| `provider` | The provider (surface/instance) | **Provider-scope declarations** — concurrency posture, rate limits, protocol-level limits. Declared manifest content; may *reference* environment resources (ADR-0103 §6 permits reference). | Exo-bench surfaces; slot management (llama.cpp); OpenAI Batches/concurrency absence from wire |
| `model` | The served model (via Model Profiles, §4.7) | **Model-scope declarations** — context window, embedding dimensionality, modality support. | OpenAI spec (context not negotiated in-band; `dimensions` model-dependent); Exo context pre-check sourced from model card/config.json |

**Why this resolves D-4:** ECOS-E:1 found context limits and dimensionality
are *model-owned* while concurrency and topology are *instance/provider-owned*
and hardware is *environment-owned*. A single undifferentiated resource list
would be untruthful for five of six providers. The three-scope split requires
**no ADR change**: `environment` facts are exactly ADR-0103 Resources
(observed, environment-owned, referencable); `provider`/`model` facts are
*declaration content* (characteristics and declared requirements — which
ADR-0103 §8.4 explicitly distinguishes from observed Resources), carried on
the manifest. The declared-vs-observed distinction (§8.4) is preserved: a
provider declaring `context_window: 128k` on a model profile is a declared
characteristic; observing the instance enforcing 8k is an ADR-0103
observation. Where they diverge, observation wins for availability; the
divergence itself is recorded.

**Availability freshness:** provider/model declarations are static claims;
their runtime truth is established by observation (ADR-0103 §7.2 source/time)
at admission/selection/invocation surfaces. Unknown is a first-class
observation state (§7.3) and is used liberally in §8's coverage assessment.

---

### 4.6 Availability Semantics (DQ-6; **AE-4 confirmation**)

See §9 for the full determination. Summary: **ADR-0103 §9.2 availability
states are necessary but not sufficient alone** — they represent the
*outcome* of availability evaluation (Available / Unavailable / Unknown /
Degraded) but not the *conditions* that produce outcomes. The object model
represents gating conditions at the declaration level (§4.3) and lets
§9.2 states describe evaluated results at runtime. No architecture change is
required: conditions are declaration content; states are existing
architecture. CR-004's pressure is answered — see §11.

---

### 4.7 Model Profiles (capability sources; D-4 `model` scope)

**Position: a Model Profile is a provider-owned declaration describing a
served model or model class.** It is not an independent registry object in
v1 (no evidence demands cross-provider model identity), but it is the
carrier of all model-scope facts:

```text
Model Profile := {
  model-ref      : name / family / class (provisional)
  scope          : specific-model | model-class
  declarations   : context-window, embedding-dimensionality,
                   modality support, …            # model-owned facts
  conditions     : conditions this profile satisfies
  state          : verified | asserted | unknown
}
```

Evidence demand: vLLM's pooling model class; OpenAI's
text-embedding-3-* dimension caveat; Exo's model-card context length;
Ollama's `num_ctx`. Model Profiles make "what will this capability actually
deliver?" answerable at selection time without collapsing model facts into
provider facts (the D-4 error the landscape forbids).

---

### 4.8 Governance Metadata (DQ-7; CED-2, CR-005)

**Position: providers carry descriptive governance metadata; no trust
semantics.** Three elements, all demanded by evidence:

| Element | Content | Boundary |
|---|---|---|
| `origin` | INTERNAL / STANDARD_LIBRARY / WORKSPACE / PLUGIN — existing governance concept (provider-origin shared understanding; family-model §standard-library topology) | Existing posture; unchanged |
| `auth-posture` | Per-surface, descriptive (§4.2): none / bearer / api-key / unknown + notes (e.g. vLLM partial coverage) | **Descriptive only.** Trust evaluation, identity correlation, and trust architecture remain reserved (BC-3; non-goals). CR-005's concern is given a declaration home; its *adoption as contract metadata* remains routed (§11) |
| `constraints` | Operational constraint notes: multi-node traffic unencrypted (vLLM), unauthenticated surface paths, Mac↔Linux cluster limits (Exo) | Findings, not policy |

Provenance is **not** a new slot: Registry Objects preserve Plugin origin
per ADR-0101 §9 — inherited, not declared.

---

## 5. Rationale (why this is the *smallest* truthful model)

| Rejected complexity | Why rejected |
|---|---|
| Per-surface identity (second identity namespace) | No evidence demand: nothing in discovery/admission/selection/governance/execution needs to address a surface *as an entity*; (provider, surface-ref) pairs suffice (R1) |
| Instance as first-class registry object | Instances are observation subjects (ADR-0103 §5.4/§7.2); making them registry objects adds identity machinery no discovery question requires (R1) |
| Streaming/encoding as capability or trait | Evidence falsifies per-provider truth (varies across surfaces of one product); surface attribute is the only truthful home (R3) |
| "openai-compatible" as trait | Duplicates surface shape; false as a provider-level boolean for multi-shape providers (R3) |
| Fixed trait/capability enumeration | ADR-0102 §9 extensibility + observation-first ordering; vocabulary tokens stay provisional until validation (R4) |
| Model as independent registry object | No cross-provider model identity demand observed in v1 scope; profiles are provider-owned declarations (R1) |
| Undifferentiated resource list | Would misrepresent model-owned vs provider-owned vs environment-owned facts — the exact error D-4 forbids (R2) |
| Trust/identity metadata slots | Reserved domains (BC-3); evidence records auth posture descriptively only (R4) |

---

## 6. What the Model Does NOT Contain (deliberate omissions)

- No execution semantics, contracts, or invocation protocol (ECOS-E:3 / E:
  6 concern)
- No capability-matching algorithm (ADR-0102 §11 owns matching output
  architecture; the model only supplies matchable declarations)
- No trust, identity-correlation, or governance policy (reserved)
- No memory/knowledge embeddings decision (CR-002 stays routed)
- No final vocabulary standardisation (provisional tokens only)
- No ADR modifications of any kind

---

## 7. Classification Mapping (where observed data belongs)

Every axis from the ECOS-E:1 matrices, assigned to exactly one home:

| Observed axis (E:1 source) | Home in model | Slot/attribute |
|---|---|---|
| Chat / generation / completion (§5.1) | Capability | `chat`, `generate`, `complete` + surface bindings |
| Tool calling | Capability | `tool-calling` (surface-scoped where subsets exist) |
| Structured output | Capability | `structured-output` |
| Reasoning output | Capability + condition | `reason` + `model` scope |
| Embeddings | Capability + conditions + model fact | `embed` + condition scopes; dimensionality on Model Profile |
| Reranking | Capability | `rerank` |
| Image generation | Capability + condition | `image-generation` + `configuration` scope |
| Audio in / out | Capabilities | `audio-input`, `audio-output` |
| Vision input | Capability (state: unknown where unverified) | `vision-input` |
| Fine-tuning / LoRA serving | Capability (+ attributes) | `fine-tune`, `serve-lora` |
| Legacy completion restriction | Surface constraint | `constraints` on surface |
| Streaming (SSE/NDJSON/named-events/WS) | **Protocol surface** | `encodings` |
| Protocol shapes (OpenAI/Anthropic/Ollama/gRPC/…) | **Protocol surface** | `shape` |
| Auth posture | **Protocol surface** + governance | `auth-posture` |
| Operational gaps (unauth paths, unencrypted links) | Governance metadata | `constraints` |
| Local / remote / hybrid | Trait | location traits |
| Single-node / distributed / mesh | Trait | topology traits (+ join-gate attributes) |
| Training-capable, methods | Trait + capability attributes | `training-capable`; method detail on `fine-tune` |
| Hardware breadth / asymmetry | **Environment resource** (observed) | ADR-0103 observation |
| Context window | **Model-scope declaration** | Model Profile |
| Embedding dimensionality | **Model-scope declaration** | Model Profile |
| Concurrency / throughput | **Provider-scope declaration** | provider declarations (may reference observations, e.g. exo-bench) |
| Quantization / format interop | Provider or model declaration | per evidence (GGUF-centric: provider; per-model quant tags: profile) |
| Origin / distribution | Governance metadata | `origin` |
| Vendor performance claims | Declaration with `state: asserted` | conditions/declarations honesty flag |

---

## 8. Coverage Assessment (R2 — every observed provider representable)

Each of the six providers, end-to-end through the model. `unknown` is the
ADR-0103 §7.3 honesty state, not a gap in the model.

| Provider | Identity | Surfaces (shape · encodings · auth) | Capabilities (+ conditions) | Key traits | Model profiles | Governance |
|---|---|---|---|---|---|---|
| **Ollama** | `stdlib.ai.ollama@v` | `ollama-native` (`/api/*`) · ndjson · none; `openai-chat` (`/v1`) · sse(presumed; OQ-6 unknown) · none; `anthropic-messages` (subset; unknown detail) | chat, generate (uncond.); embed (uncond., any model); reason (model cond.); tool-calling (surface-scoped: native yes, `/v1` gaps); audio-input, audio-output; vision-input (unknown) | local, single-node | context: `num_ctx` (native-settable; not via `/v1`) | origin: candidate STANDARD_LIBRARY |
| **llama.cpp** | registry object | `native-http` (rerank/tts/slots/metrics) · none · opt-in api-key; `openai-*` (broad) · sse · opt-in; `anthropic-messages` · sse · opt-in; `websocket-realtime` · websocket · opt-in | chat, complete (uncond.); embed (**configuration**: pooling mode); rerank (uncond.); reason (model cond.); audio-input (experimental), audio-output; serve-lora (**configuration**: adapter loaded) | local, distributed (`--rpc`) | context: server params; pooling modes | origin candidate; constraints: rpc semantics partly unknown (OQ-2) |
| **vLLM** | registry object | `openai-*` (param deviations) · sse · opt-in api-key; `anthropic-messages` (parity unknown) · sse · opt-in; `grpc` (detail unknown); `in-process-api` (offline Python) | chat (uncond.); complete (uncond.; deviations noted); embed (**model-class** + **deployment** exclusive); reason (model cond. + budgets); structured-output; tool-calling (model matrix unknown; OQ-3) | local, distributed (richest) | context: server CLI (**UNVERIFIED-FROM-MEMORY → unknown**); dimensionality: pooling controls unknown (OQ-3) | constraints: `/invocations` unauthenticated; multi-node traffic unencrypted |
| **OpenAI-Compatible (family)** | hosted-endpoint provider | `openai-chat`+`openai-completions-legacy`+`openai-responses` · sse/named-events · bearer (canonical) | convention core as capabilities; audio/images/etc. recorded service-specific (not convention) | **topology-neutral** (no execution-location semantics) | context: model-owned, not in-band; dimensionality: model-dependent (`dimensions` caveat) | origin: convention definition v2.3.0 cited |
| **Exo** | registry object | `openai-chat`+`openai-responses` · sse · unknown; `anthropic-messages` · sse · unknown; `ollama-native` (compat) · · unknown; `provider-orchestration` (`/instance*`, `/state`, `/events`) · sse/events · unknown | chat (uncond.); image-generation (**configuration**: env flag, default off); embed: **absent** (no declaration); complete: absent | local, distributed, **mesh-capable** (zenoh join gates) | context: model card / `config.json` (pre-check enforced) | constraints: macOS GPU / Linux CPU; no Mac↔Linux clusters; TB5 RDMA requirements |
| **Unsloth** | registry object | `openai-*` (serving; endpoint list unknown — OQ-8) · unknown · unknown; `audio` (`/v1/audio/*`) · · unknown; `in-process-api` (training Python); CLI/studio (management) | chat (uncond. at engine level; serving detail unknown); **fine-tune** (uncond. core; method attributes); audio-input, audio-output; embed: training-side only — serving (**unknown**) | local, hybrid (`--secure`), training-capable, single-node | context/concurrency: unknown (OQ-8) | origin candidate; dual license noted; vendor claims `state: asserted` |

**Result: all six providers representable, including the two hardest
cases** — Exo (multi-shape edge + separate orchestration plane + absent
embedding + flag-gated capability + mesh traits) and Unsloth (capability
present where documentation is not). The OpenAI-Compatible family validates
that a *protocol-first* provider (no product, only a shape) is representable.
**Coverage: PASS.**

---

## 9. DQ-6 Determination — AE-4 / CR-004 Confirmation (completed)

**Question:** are ADR-0103 §9 availability states sufficient to represent the
observed gating (deployment-gated, model-class-gated, env-flag-gated
capabilities)?

**Determination: necessary but not sufficient alone — and no architecture
change is required.**

1. ADR-0103 §9.2 availability states describe *whether an observed Resource
   may currently be used* — they are outcome vocabulary (Available /
   Unavailable / Unknown / Degraded), applied to Resources.
2. The observed gating phenomena are *conditions*, not outcomes: "requires a
   pooling model class", "requires `EXO_ENABLE_IMAGE_MODELS=true`",
   "deployment-exclusive per instance" are the *reasons* an outcome occurs.
   §9.2 can say *that* embeddings are Unavailable on an instance; it cannot
   say *under what condition* they become Available.
3. §9.3 explicitly defers Registry Object runtime states (Topic 5) — the
   state machinery for objects is deliberately not yet adopted; nothing in
   this work unit may adopt it.
4. The object model therefore represents gating as **capability conditions**
   (§4.3 — declaration content, authorised by ADR-0101 §5.3's reservation of
   declaration schemas to discovery), and availability *evaluation* continues
   to consume ADR-0103 states and §7.3 unknown semantics at runtime surfaces.

**Conclusion:** the accepted baseline, combined with declaration-level
condition metadata, fully represents the observed gating. **No ADR change is
required.** CR-004's condition resolves as *baseline sufficient with
declaration-level conditions* — concern pressure closes at the modelling
level; formal retirement recommended subject to ECOS-E:6 validation (§11).

---

## 10. Illustrative Reference Schema Draft (illustrative until adopted)

```yaml
# ILLUSTRATIVE — not an adopted contract. Declaration content is
# discovery output pending separate adoption (ADR-0101 §5.3).
provider:
  identity: stdlib.ai.ollama@1.0.0        # ADR-0101 composed identity
  origin: standard_library                 # governance metadata
  surfaces:
    - ref: native
      shape: ollama-native
      endpoint: http://localhost:11434/api
      encodings: [ndjson]
      auth-posture: { mode: none, notes: "local; bearer for cloud variant" }
      capability-reachability: [chat, generate, embed, reason, tool-calling,
                                audio-input, audio-output]
      constraints:
        - "cloud variant requires bearer auth"
    - ref: openai
      shape: openai-chat
      endpoint: http://localhost:11434/v1
      encodings: [sse]                     # OQ-6: unknown from primary sources
      auth-posture: { mode: none }
      capability-reachability: [chat, embed]   # documented subset; no logprobs/tool_choice
      constraints:
        - "documented subset: no logprobs, tool_choice, n"
        - "num_ctx not settable via this surface"
  capabilities:
    - capability: chat
      conditions: []
      surface-bindings: [native, openai]
    - capability: embed
      conditions: []                       # any model (observed)
      surface-bindings: [native]
      attributes: { batch: true, normalisation: l2 }
    - capability: reason
      conditions:
        - { scope: model, expression: "reasoning-capable model",
            state: verified }
  traits:
    - { trait: local }
    - { trait: single-node }
    # distributed / training: unknown (OQ-1) — recorded as unknown, not absent
  model-profiles:
    - model-ref: gemma4:12b
      scope: specific-model
      declarations:
        context-window: { declared: via num_ctx, state: verified }
  constraints:
    - "multi-node and fine-tuning capability undocumented (OQ-1)"
```

---

## 11. Concern Record Reviews & Disposition Updates

| Record | ECOS-E:2 Outcome |
|---|---|
| **CR-001** (transport/encoding) | Modelling position recorded: encodings are **surface attributes** (§4.2) — declaration content, no new metadata *concept* required. Pressure addressed at object-model level. **Recommended: retirement candidate, subject to ECOS-E:6 validation.** Record annotated. |
| **CR-002** (embedding boundary) | AI-side representation recorded (conditions + model-scope dimensionality, §4.3/§4.7). **Cross-family AI/Memory/Knowledge question remains OPEN and routed** — Stream B (ECOS-E Memory work) and ECOS-F are the proper consumers; this unit deliberately did not touch it. Record annotated. |
| **CR-003** (identity granularity) | Modelling position recorded: per-provider identity, per-surface declarations without independent identity (§4.1) — **within ADR-0101**. **Recommended: retirement candidate, subject to ECOS-E:6 validation.** Record annotated. |
| **CR-004** (deployment-gated capability semantics) | **AE-4 confirmation COMPLETED (§9)**: baseline sufficient with declaration-level conditions; no ADR change required. **Recommended: retirement subject to ECOS-E:6 validation.** Record annotated. |
| **CR-005** (authentication posture metadata) | Declaration home recorded: per-surface `auth-posture`, descriptive only (§4.2/§4.8). Trust remains reserved; **concern remains ROUTED** for contract-adoption disposition (ECOS-I / ECOS-H findings input). Record annotated. |

---

## 12. Open Questions Update

| OQ | Status after ECOS-E:2 |
|---|---|
| OQ-1 (Ollama gaps) | Open — landscape gap; representable as `unknown` states; ECOS-E:6 relevant |
| OQ-2 (llama.cpp rpc/systemone/auth) | Open — as above |
| OQ-3 (vLLM pooling/tool matrix/training/gRPC) | Open — model-profile and condition detail; does not block ECOS-E:3 |
| OQ-4 (vLLM CLI flags) | Open — **UNVERIFIED-FROM-MEMORY** label retained |
| OQ-5 (vLLM per-endpoint alignment) | Open |
| OQ-6 (Ollama `/v1` surface) | Open — carried as surface `encodings` unknown in §8 |
| OQ-7 (Exo vision/audio/reasoning/concurrency) | Open — representable as unknown states |
| OQ-8 (Unsloth serving detail) | Open — §8 models all serving facts as unknown |
| OQ-9 (`/responses` adoption breadth) | Open — affects protocol-shape vocabulary breadth only |
| OQ-10 (Exo engine embedding without surface) | Open — feeds CR-002 (routed) |
| OQ-11 (Unsloth docs pages) | Open |
| **OQ-12** (ADR-0103 §9 sufficiency for D-6) | **RESOLVED by ECOS-E:2** — see §9; D-6/DQ-6 determination recorded |

No OQ was filled from model memory; unknowns remain recorded unknowns.

---

## 13. Contract Evolution Ledger Updates

| Entry | Disposition after ECOS-E:2 |
|---|---|
| **CED-1** (transport/encoding metadata) | **RESOLVED-WITHIN-BASELINE (modelling position)** — home found as surface `encodings` attribute; no new metadata concept required. Retirement candidate pending validation. |
| **CED-2** (auth posture metadata) | **POSITION RECORDED; still ROUTED (CR-005)** — declaration home exists; contract adoption remains an ECOS-I/ECOS-H disposition. |
| **CED-3** (embedding gating structure) | **RESOLVED-WITHIN-BASELINE (modelling position)** — condition scopes (model/configuration/deployment) represent all four observed gating models. AI-side; cross-family aspect stays routed via CR-002. |
| **CED-4** (model vs provider resource ownership) | **RESOLVED — MODELLING POSITION ADOPTED (D-4 central output, §4.5)**: three ownership scopes (environment / provider / model); environment facts are ADR-0103 observations; provider/model facts are declaration content. |
| **CED-5** (missing capabilities) | **ASSESSED** — provisional capability vocabulary extended (rerank, image-generation, audio-in/out, fine-tune, structured-output); standardisation deferred to validation. |
| **CED-6** (missing traits) | **ASSESSED** — mesh/training detail fits extensible trait model with attributes; no trait machinery change. |
| CED-7 (identity granularity) | **POSITION RECORDED; retirement candidate (CR-003)** — per-provider identity, per-surface declarations. |
| CED-8 (deployment-gated semantics) | **RESOLVED-WITHIN-BASELINE (CR-004 confirmation)** — §9 determination. |
| CED-9 (DE-2/DE-3 inherited) | **OPEN — untouched by ECOS-E:2** (dependency declaration format remains unauthorised). |

---

## 14. Risk Compliance (R1–R4)

| Risk | Compliance evidence |
|---|---|
| R1 Over-modelling | §5 rejects seven complexity candidates; six declaration slots total; two identity-free concepts (surfaces, instances) |
| R2 Under-modelling | §8 coverage PASS for all six providers including hardest cases; unknowns represented as unknown, never dropped |
| R3 Capability inflation | §4.2/§7: streaming, protocol shape, auth, hardware each placed in their evidence-supported home — not capabilities |
| R4 Architecture drift | Zero ADR modifications; declaration content authorised by ADR-0101 §5.3 reservation; §9 confirmation explicitly declines to adopt deferred runtime states; trust/identity untouched |

---

## 15. Closure Determination

### Against Commission Closure Criteria

| Criterion | Determination |
|---|---|
| Every ECOS-E:1 provider representable | **MET** (§8, PASS) |
| Identity / Capabilities / Traits / Resources / Protocols / Governance each with a defined representation strategy | **MET** (§4.1–§4.8) |
| D-4 resolved modelling position | **MET** — three ownership scopes (§4.5) |
| AE-4 confirmation completed | **MET** — §9 determination recorded |
| OPEN ledger entries assessed | **MET** — CED-4/5/6 assessed; CED-1/3/7/8 positions recorded (§13) |
| No architecture changes required | **MET** — zero ADR modifications; risk R4 compliance (§14) |

### Closure Question

> What is the smallest provider object model capable of faithfully
> representing the AI Provider landscape observed during ECOS-E:1?

**Answer: six declaration slots around one identity** — Identity & Origin;
Protocol Surfaces (shape · endpoint · encodings · auth · constraints ·
reachability); Capabilities with reachability conditions (model /
configuration / deployment scopes); descriptive Traits (extensible, with
attributes); Model Profiles (model-scope declarations); and Constraint
notes — consuming ADR-0103 environment observations for everything the
environment owns, and representing everything else as declared content whose
runtime truth is established by observation. Every slot exists because a
specific, cited landscape fact demanded it; nothing was added for elegance.

**Recommended disposition:** ECOS-E:2 is complete and ready for
reconciliation and closure by the recorded authority process. Implementation
and architecture authority remain NONE; no ADR, governance, identity, trust,
or EBA-P modification occurred; no provider, engine, or runtime artefact was
created.

---

*End of AI Provider Object Model v1. Consumers: ECOS-E:3 (engine
assessment), ECOS-E:6 (reference providers — validation of retirement
candidates CR-001/CR-003/CR-004).*