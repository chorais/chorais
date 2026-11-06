# ECOS-E:1 — AI Provider Classification Report

## 1. Identification

| Field | Value |
|---|---|
| Programme | ECOS (ECOS-ecosystem-expansion) |
| Tranche | ECOS-E — Provider Expansion: Cognition & Memory |
| Stream | A — AI Provider Discovery & Delivery |
| Work Unit | ECOS-E:1 — AI Provider Landscape Assessment |
| Deliverable | AI Provider Classification Report (REQUIRED) |
| Consumer | ECOS-E:2 (AI Provider Object Model Discovery) |
| Status | COMPLETE — PENDING RECONCILIATION |
| DECOR Anchor | DECOR-ECOS.6 |
| Assessment Date | 2026-11-05 |
| Authority | figurativelycthulhu (Programme Authority / Tech Lead) |
| Implementation Authority | NONE (per commission) |
| Architecture Authority | NONE (per commission) |

---

## 2. Evidence Basis & Provenance

All factual claims in this report are inherited from two evidence files. No
claim in this report rests on training-data memory; where a fact could not be
verified from a primary source it is recorded as UNKNOWN and carried into the
Open Questions Register (§9).

| Evidence File | Coverage | Status |
|---|---|---|
| `ECOS-E-1-EVIDENCE-A.md` | Ollama, llama.cpp, vLLM | Read into context; claims inherited claim-by-claim |
| `ECOS-E-1-EVIDENCE-B.md` | OpenAI-Compatible Endpoints (protocol family), Exo, Unsloth | Read into context; claims inherited claim-by-claim |

Both files were compiled 2026-11-05 from primary sources (official
documentation, official GitHub repositories, canonical API references).
Notable provenance caveats inherited from the evidence:

- vLLM documentation is a live "latest developer preview" site with per-page
  timestamps; citations in the evidence carry page dates.
- Unsloth performance figures ("2× faster", "70% less VRAM") are vendor
  marketing claims, recorded as **asserted-not-verified**.
- vLLM CLI flags `--max-model-len` / `--max-num-seqs` are labelled
  **UNVERIFIED-FROM-MEMORY** in the evidence and are not asserted anywhere in
  this report.
- Unsloth docs moved to `unsloth.ai/docs` (`docs.unsloth.ai` returned 404);
  individual docs pages referenced by the README were not fetched.

---

## 3. Method

The commission's ordering was observed:

```text
Observation → Classification → Validation → Standardisation
```

Per-target assessment against discovery questions DQ-1 (capability), DQ-2
(trait), DQ-3 (protocol), DQ-4 (resource), DQ-5 (embedding) produced per-target
evidence sections, which are synthesised here into classification matrices and
cross-target findings. Classification language in this report is deliberately
descriptive, not a proposed standard vocabulary (risk R4 — no premature
standardisation). Standardisation is an ECOS-E:2 concern.

---

## 4. Provider Classification Summaries

### 4.1 Ollama — Local inference runtime, native-protocol-first

A local model runner whose primary surface is a native HTTP/NDJSON API
(`/api/generate`, `/api/chat`, `/api/embed`, model management), with an
OpenAI-compatible `/v1` surface documented as a **subset with named gaps** (no
logprobs, no `tool_choice`/`n`; `num_ctx` unsettable via `/v1`) and an
Anthropic-compatible subset (detail UNKNOWN). Embeddings are first-class on the
native API (`/api/embed`, batch, L2-normalised) and available for any model.
Auth: none locally, Bearer for cloud. Multi-node and fine-tuning capability:
not documented. Audio: transcriptions/translations in, TTS out
(`/v1/audio/speech`). Reasoning: `think` field + `/api/show` introspection.

### 4.2 llama.cpp — Engine with the broadest single-binary protocol surface

An inference engine exposing the widest protocol breadth observed: native
HTTP API (`/completion`, `/embedding`, `/reranking`, `/tokenize`, `/tts`, slot
management, metrics), broad OpenAI-compatible surface
(`/v1/completions|chat/completions|embeddings|responses|models`), Anthropic
(`/v1/messages`, `count_tokens`), and a WebSocket realtime surface
(`/v1/realtime`) — the only target with one. Embeddings first-class with
explicit pooling control (`--pooling {none,mean,cls,last,rank}` + normalise).
Multi-node via `--rpc` (+ `--split-mode`); LoRA serving with hot-swap adapters;
no training surface (LoRA serving only). Auth opt-in (`--api-key`,
`--api-key-file`, SSL). Reasoning: `--reasoning-format`,
`reasoning_effort`, `reasoning-budget`. Reranking is a first-class capability
unique among the local runtimes.

### 4.3 vLLM — Distributed serving platform, richest scale-out topology

A serving platform whose distinguishing dimension is **distribution and
scale**: TP×PP, Ray/multiprocessing, DP/EP/CP for MoE, and disaggregated
serving — the only target with documented multi-node as a supported deployment
mode, and the only one documenting a training/RLHF surface. Protocols:
OpenAI-compatible server (documented parameter deviations on `suffix`, `user`,
`parallel_tool_calls`), Anthropic Messages (`/v1/messages`, parity UNKNOWN),
gRPC (detail UNKNOWN), offline Python API. Embeddings are first-class as a
**separate pooling model class** and deployment-exclusive per server instance.
Auth opt-in with a documented gap (`--api-key` covers `/v1`, `/v2`,
`/inference` only; `/invocations` unauthenticated); multi-node internal traffic
documented as unencrypted. Reasoning: parser table + `thinking_token_budget`
+ `--reasoning-effort-map`.

### 4.4 OpenAI-Compatible Endpoints — A versioned protocol family, not a product

The unit of study is the **protocol family**, canonically defined by OpenAI's
published OpenAPI specification (v2.3.0, MIT-licensed) — the family has a
machine-readable, versioned definition, unlike most de facto conventions. The
**convention core** evidenced across implementers is small:
`/v1/chat/completions`, `/v1/completions` (legacy, model-restricted),
`/v1/embeddings`, `/v1/models`, plus an emerging `/v1/responses` stateful
surface. Everything else in the canonical spec (audio, images, realtime,
files, fine-tuning, evals, batches, vector stores) is OpenAI-service-specific,
not convention-wide. The family carries **no topology or execution-location
semantics** — the same wire shape is served by hosted APIs and local runtimes.
Chat Completions and Responses are converging in both directions with explicit
doc steering toward Responses. Resource control is expressed as request
parameters, not infrastructure knobs.

### 4.5 Exo — P2P distributed engine, multi-protocol edge with a separate orchestration plane

A peer-to-peer distributed inference engine. Client edge is **multi-protocol
simultaneously**: OpenAI-compatible (`/v1/chat/completions`, `/v1/responses`),
Anthropic-compatible (`/v1/messages`), and Ollama-compatible
(`/ollama/api/*`) — plus image generation (`/v1/images/*`, gated behind
default-off `EXO_ENABLE_IMAGE_MODELS`). Embeddings: **absent** (no
`/v1/embeddings`; not a bolt-on, simply not on the surface). Critically, the
client edge is separate from an **exo-specific orchestration plane**
(`/instance`, `/place_instance`, `/instance/previews`, `/state`, `/events`)
that is not OpenAI-shaped — placement/topology is reachable only through
exo-specific endpoints. Peer coordination runs over zenoh (separate protocol
plane); tensor-parallel transport over RDMA/Thunderbolt-5 (macOS). Hardware
asymmetry is first-class: macOS GPU (MLX), Linux CPU-only, Mac↔Linux mixed
clusters unsupported. Context limits enforced by pre-check, sourced from model
card / `config.json` — not client-settable in-band.

### 4.6 Unsloth — Training-first product with a thin derived serving layer

A fine-tuning/training toolkit (LoRA, QLoRA, full fine-tuning, pretraining,
DPO, GRPO, FP8) that has grown a desktop application serving models through an
OpenAI-compatible API. The **serving surface is thinly documented**: only
`/v1/audio/*` (audio.cpp engine) is explicitly named; the exact served
endpoint list, tool calling, and streaming on served models are UNKNOWN.
GGUF is the central interchange format (export, serving, `UNSLOTH_NO_TORCH=1`
GGUF-only mode), with llama.cpp as the inference substrate. Embedding support
exists first-class on the **training** side (embedding-model fine-tuning);
embeddings *serving* is UNKNOWN. Ships in three forms (Desktop, Studio web UI,
pip core) with dual licensing (Apache 2.0 core / AGPL-3.0 Studio UI). Inference
capabilities are secondary to, and derived from, the training product.

---

## 5. Classification Matrices

Matrices are descriptive evidence summaries, not proposed vocabulary. A cell
marked **UNKNOWN** is an evidence gap (§9), not a negative finding. The Part A
cross-provider table (EVIDENCE-A L296–310) is carried forward and extended
with Part B targets.

### 5.1 Capability Matrix (DQ-1)

| Capability | Ollama | llama.cpp | vLLM | OpenAI-Compat (family) | Exo | Unsloth |
|---|---|---|---|---|---|---|
| Chat / generation | Yes (native + `/v1`) | Yes | Yes | Convention core | Yes | Yes (serving layer; detail UNKNOWN) |
| Legacy completion | Via native API | Yes (`/v1/completions`) | Yes (with deviations) | Convention core (`legacy: true`, model-restricted) | No | UNKNOWN |
| Streaming | Yes (NDJSON native; `/v1` UNKNOWN) | Yes (SSE) | Yes (SSE) | SSE (convention); named-event SSE/WS on Responses | Yes (SSE) | UNKNOWN |
| Tool calling | Yes (native); `/v1` subset gaps | Yes | Yes (per-model matrix UNKNOWN) | Convention core (`tools`, `tool_choice`) | Yes | UNKNOWN |
| Embeddings | First-class, any model | First-class, pooling-mode-gated | First-class, model-class-gated, deployment-exclusive | Convention core | **Absent** | Serving UNKNOWN; training-side Yes |
| Reasoning output | Yes (`think` field) | Yes (3 parameters) | Yes (parser table + budgets) | Partial (`reasoning_effort` in spec) | UNKNOWN | UNKNOWN |
| Vision / image input | UNKNOWN | UNKNOWN (Part A) | UNKNOWN (multimodal docs unfetched) | Convention (`image_url` content part) | UNKNOWN (image *output* Yes) | Model list Yes; serving UNKNOWN |
| Audio in | Yes (transcriptions/translations) | Yes (`input_audio`, experimental) | Yes | Service-specific, not convention-wide | UNKNOWN | Yes (`/v1/audio/*`) |
| Audio out (TTS) | Yes (`/v1/audio/speech`) | Yes (`/tts`) | Not documented | Service-specific | No evidence | Yes (audio.cpp) |
| Image generation | No evidence | No evidence | Not documented | Service-specific | Yes (flag-gated) | No evidence |
| Reranking | Not documented | **Yes** (first-class) | Endpoint UNKNOWN | Not in convention | No evidence | No evidence |
| Structured output | UNKNOWN (Part A) | UNKNOWN (Part A) | Documented (structured outputs) | Convention (`response_format` json_schema) | UNKNOWN | UNKNOWN |
| Fine-tuning (as served capability) | Not documented | LoRA serving only | Training/RLHF section exists (detail UNKNOWN) | Service-specific (not convention) | No evidence | **Core identity** |

### 5.2 Trait Matrix (DQ-2)

| Trait | Ollama | llama.cpp | vLLM | OpenAI-Compat (family) | Exo | Unsloth |
|---|---|---|---|---|---|---|
| Local execution | Yes | Yes | Yes (serves locally) | Protocol-neutral (transport/shape only) | Yes | Yes |
| Remote / hosted | Cloud variant (Bearer auth) | No (self-hosted) | Self-hosted | Canonical service hosted; convention neutral | No hosted service evidenced | Hybrid (`--secure` Cloudflare; cloud connectors) |
| Single-node | Yes | Yes | Yes | Protocol-neutral | Yes | Yes |
| Multi-node distributed | Not documented (UNKNOWN) | Yes (`--rpc`) | **Yes — richest** (TP×PP, Ray/mp, DP/EP MoE, disaggregated) | Protocol-neutral (no distribution semantics in wire format) | Yes (P2P cluster, auto discovery) | Not evidenced (multi-GPU *training* only) |
| Mesh-capable | No evidence | No evidence | No evidence | Protocol-neutral | **Yes** (zenoh peers, named cluster, version/name/wire-version/build join gates) | No evidence |
| Training capable | Not documented (UNKNOWN) | No (LoRA serving only) | Yes (RLHF section; detail UNKNOWN) | Service-specific | No evidence | **Yes — core identity** |
| Fine-tuning methods | — | — | — | Service-specific (supervised/DPO/RL) | — | LoRA/QLoRA/full/pretraining/DPO/GRPO/FP8 |
| Hardware heterogeneity | Broad | Broad | Broad | Protocol-neutral | Constrained (macOS GPU/MLX; Linux CPU-only; no Mac↔Linux clusters) | Broad (NVIDIA/AMD/Intel/CPU/Vulkan/ROCm) |

### 5.3 Protocol Matrix (DQ-3)

Protocol and capability are recorded as **separate concepts** throughout (R1).
"Shape" denotes the wire convention implemented.

| Protocol surface | Ollama | llama.cpp | vLLM | Exo | Unsloth |
|---|---|---|---|---|---|
| Native HTTP API | Yes (`/api/*`, NDJSON streaming) | Yes (broad; TTS, rerank, slot mgmt, metrics) | No (Python offline API instead) | Partial (orchestration plane `/instance*`, `/state`, `/events`) | Partial (CLI/Studio; Python API primary for training) |
| OpenAI-compatible shape | Yes — documented **subset with named gaps** | Yes — broad | Yes — with documented parameter deviations | Yes (`/v1/chat/completions`, `/v1/responses`) | Asserted ("OpenAI compatible API"); endpoint list UNKNOWN |
| Anthropic-compatible shape | Yes (subset; detail UNKNOWN) | Yes (`/v1/messages`, `count_tokens`) | Yes (`/v1/messages`; parity UNKNOWN) | Yes (`/v1/messages`) | No evidence |
| Ollama-compatible shape | — (is the reference) | Not documented | Not documented | **Yes** (`/ollama/api/*`) | No evidence |
| SSE streaming | No (native NDJSON); `/v1` UNKNOWN | Yes | Yes | Yes | UNKNOWN |
| NDJSON streaming | Yes (native) | Not documented | Not documented | Not documented | UNKNOWN |
| WebSocket / realtime | Not documented | **Yes** (`/v1/realtime`) | Not documented | No evidence | No evidence |
| gRPC | Not documented | Not documented | Documented (detail UNKNOWN) | No evidence | No evidence |
| Peer-coordination protocol | — | — | — | **zenoh** (separate plane) | — |
| Tensor-transport | — | RPC | Multi-node internal (documented unencrypted) | **RDMA over TB5** (macOS) | — |
| Auth posture | None locally; Bearer cloud | Opt-in (`--api-key`/file, SSL) | Opt-in with gap (`/invocations` unauthenticated) | Not documented (UNKNOWN) | Unknown (`--secure` password management) |

### 5.4 Resource Matrix (DQ-4)

Observed environmental and execution-shaping factors. The evidence shows
resource influence reaching execution through **out-of-band channels**
(model cards, config files, CLI flags, environment variables, benchmark
endpoints) rather than in-band wire negotiation — see §7 (EBA-P review).

| Resource | Ollama | llama.cpp | vLLM | OpenAI-Compat (family) | Exo | Unsloth |
|---|---|---|---|---|---|---|
| Context window | Settable natively (`num_ctx`); unsettable via `/v1` | Server-side parameters | Server CLI (flags UNVERIFIED-FROM-MEMORY — not asserted here) | Not negotiated in-band; model-owned | Enforced by pre-check; sourced from model card/`config.json` | UNKNOWN (serving) |
| Concurrency | UNKNOWN | Slot management | Server-level (detail UNKNOWN) | Not exposed in wire protocol (Batches API is service bulk surface) | Not documented — UNKNOWN | UNKNOWN |
| Throughput / latency measurement | Not documented | Metrics endpoint | Documented (bench surfaces) | Not in wire protocol | **Yes** (`exo-bench`: prompt_tps, generation_tps, peak_memory_usage) | UNKNOWN |
| Hardware requirements | Broad | Broad | Broad | Protocol-neutral | Strict (macOS GPU vs Linux CPU; TB5 RDMA needs macOS 26.2+ all-to-all cabling) | Broad (multi-vendor GPU/CPU/Vulkan) |
| Device assignment / topology | UNKNOWN | `--split-mode` | Rich (TP×PP, placement) | Absent from protocol | **Client-controllable** (`/instance/previews`, `/place_instance`) | Not evidenced |
| Memory / VRAM | UNKNOWN | Server-side | Documented (kv-cache/quantization; detail per Part A) | Not in protocol | `peak_memory_usage` (bench); model-dir env controls | Training VRAM vendor-asserted (not verified) |
| Quantization / format | UNKNOWN | GGUF-native | Documented (Part A) | Not in protocol | Not documented | GGUF/NVFP4/FP8 export; GGUF-only mode |

---

## 6. Embedding Findings (DQ-5)

Embeddings were a commission focus due to their bridging role between AI
Providers (Stream A) and Memory Providers (Stream B). Cross-target findings:

1. **Embeddings are convention-first-class in the OpenAI family**
   (`/v1/embeddings` in the canonical spec, present in the Batch endpoint
   enum), but first-class status in the convention does not imply
   implementation: Exo exposes no embedding surface at all.
2. **Where present, gating models differ fundamentally:**
   - Ollama: available for **any model**, native `/api/embed`, batch,
     L2-normalised.
   - llama.cpp: gated by **pooling mode configuration**
     (`--pooling {none,mean,cls,last,rank}` + normalise control).
   - vLLM: embeddings are a **separate pooling model class**, and
     deployment-**exclusive** per server instance (an instance serves
     generation *or* pooling, not both).
3. **Dimension control is model-dependent, not provider-dependent**
   (the OpenAI spec's `dimensions` parameter is explicitly restricted to
   text-embedding-3-and-later models). Provider metadata alone will not
   answer "what dimensionality will this embedding have?" — the answer is
   model-owned.
4. **Embedding capability can exist on the training side without a serving
   surface** (Unsloth: embedding-model fine-tuning documented; embeddings
   serving UNKNOWN). "Supports embeddings" is therefore not a single
   predicate — it decomposes into at least: serve-embeddings, train-embedding
   -models, and embedding-pooling-control.
5. **Embeddings sit outside the OpenAI convention's topology neutrality**:
   in vLLM they force a deployment topology decision (dedicated pooling
   instance), making embedding support a resource-affecting property, not
   merely a capability flag.

**Relevance to the R2 escalation (AI/Memory/Knowledge boundary):** the
evidence shows embedding participation in selection cannot be modelled as a
boolean capability. The gating structure (any-model / pooling-config /
model-class / absent / training-only) is a genuine cross-family modelling
question. Recorded as an escalation candidate (§10, AE-2); **not resolved
here.**

---

## 7. EBA-P & Accepted-Baseline Review

Scope: assess whether observed providers can be represented through the
accepted baseline's declaration concepts. Grounded in the accepted ADR
concepts: **Capability** = "What can it do?" (ADR-0102 §5.1); **Trait** = "How
does it do it?" (ADR-0102 §5.2); **Resource** = "What environment exists?",
observations not promises (ADR-0103 §5.1, §5.4 externally-reachable breadth).
Deficiencies are **recorded, not resolved** (commission; E-R1).

### 7.1 Sufficiency Assessment

| Question | Assessment | Evidence basis |
|---|---|---|
| Can providers be represented through existing EBA-P concepts? | **Yes at classification level** — every observed provider decomposes into capability, trait, and resource observations without forcing a new top-level concept | All matrices §5 |
| Are capability declarations sufficient? | **Largely, with recorded deficiencies D-2, D-6** — capability axes (generation, embeddings, tools, reasoning, audio, rerank) map cleanly to "What can it do?" | §5.1 |
| Are trait declarations sufficient? | **Yes for observed traits** — local/remote/distributed/mesh/training map directly to "How does it do it?" (ADR-0102 §5.2 examples include `local`, `remote`, `federated`) | §5.2 |
| Are resource declarations sufficient? | **Yes structurally, with recorded deficiencies D-4, D-6** — out-of-band resource reality aligns with ADR-0103's observation posture (NR-2 observation requirement; §7.3 unknown state; §5.4 externally-reachable things cover endpoints/services for remote providers) | §5.4 |

The accepted baseline's **separation of protocol from capability (R1) is
validated by the landscape**, and the baseline's resource posture
("Resources are observations, not promises") matches the observed reality
that context limits, hardware, and concurrency are discovered out-of-band.

### 7.2 Recorded Deficiencies (not resolved)

| ID | Deficiency | Evidence |
|---|---|---|
| **D-1** | **Streaming transport/encoding variance has no declared home.** SSE, NDJSON, and named-event SSE/WS carry the same capability over different wire encodings. Capability, trait, and resource concepts do not naturally host "wire encoding"; whether this belongs to protocol modelling or a transport declaration is an open question. | Ollama NDJSON vs convention SSE vs Responses named events (EVIDENCE-B §OpenAI-Compatible, §DQ-3) |
| **D-2** | **Capability gating structure is not expressible as a flat predicate.** Embedding support varies as any-model / pooling-config / model-class / absent / training-only (§6); image generation is env-flag-gated (Exo). A capability declaration alone does not capture *under what configuration* a capability is reachable. | §5.1, §6 |
| **D-3** | **One provider object may expose multiple protocol shapes simultaneously** (Exo: OpenAI + Anthropic + Ollama shapes; llama.cpp: OpenAI + Anthropic + native + WS). If protocol is declared per-provider, the declaration granularity may be wrong; per-surface modelling may be required. Affects ADR-0101 manifest/identity granularity. | §5.3 |
| **D-4** | **Model-level vs provider-level resource ownership is undefined in the landscape.** Context limits are model-owned (OpenAI spec: not negotiated in-band; Exo: model card/`config.json`), while concurrency/topology are instance-owned. Provider metadata alone cannot answer model-owned questions; the ownership split needs an object-model decision (ECOS-E:2). | §5.4; EVIDENCE-B §DQ-4 |
| **D-5** | **Auth posture varies in ways with governance consequences** (none-local/Bearer-cloud; opt-in; opt-in with unauthenticated-path gap; UNKNOWN). Trust-relevant metadata is observed but has no accepted declaration concept here; BC-3 trust boundary (ADR-0102 §17A) reserves trust — findings only. | §5.3 (auth row) |
| **D-6** | **Declared capability vs reachable capability can diverge at deployment level** (vLLM embedding model-class gating; Exo `EXO_ENABLE_IMAGE_MODELS` default-off). ADR-0103 §9 availability states may already cover this — recorded as a question for ECOS-E:2 to confirm before any escalation. | §5.1, §6 |

---

## 8. Risk Area Findings (R1–R4)

### R1 — Protocol vs Capability

**Confirmed separable, and the separation is load-bearing.** Evidence: (a)
Ollama streams NDJSON natively while its OpenAI shape uses SSE convention —
same capability, different wire format across surfaces of one product; (b)
Exo reaches the same chat capability through three different protocol shapes;
(c) Ollama's OpenAI-compatible shape is a documented *subset* — protocol
adoption does not imply capability parity; (d) the legacy `/v1/completions`
endpoint remains in the canonical spec while implementers may ship it with no
supported model — protocol surface does not imply capability. The commission's
question — must Capability, Protocol, and Transport remain separate concepts —
is answered **YES by evidence**, with the additional observation (D-1) that
transport/encoding itself may need a declaration home distinct from protocol
shape. Whether the accepted baseline already provides that home is an
ECOS-E:2 question.

### R2 — Provider vs Engine

**The evidence enforces the commission's warning: provider modelling must
precede engine design.** The landscape shows products that cannot be equated
with engines: Exo is a *client edge plus a separate orchestration/coordination
plane* (zenoh, RDMA) — modelling it as "an engine with an API" would miss the
placement/topology surface entirely; Unsloth is a *training product whose
serving layer is derived* (llama.cpp substrate, GGUF interchange); vLLM and
llama.cpp each expose multiple protocol servers from one engine. The unit that
Chorais admits, selects, and invokes is the **provider surface**, not the
engine. Engine specialisation (Stream C) must be driven by what providers
expose, not by engine internals — consistent with the Authority Context
principle "provider object models drive engine specialisation."

### R3 — No Single-Provider Bias

**No target can serve as the family definition.** The six targets differ on
every axis: embedding gating (four distinct models), streaming encodings
(three), auth postures (four observed variants), distribution capability
(from absent to richest-in-class), and even product category (runtime,
engine, serving platform, protocol family, P2P cluster, training toolkit).
Ollama's model is explicitly *not* representative: its OpenAI shape is a
subset, its native protocol is NDJSON, and its distribution story is
undocumented. The classification matrices (§5) are the neutral record; no
target was promoted to a reference position. Reference-provider selection is
ECOS-E:6's concern and remains open.

### R4 — Premature Standardisation

**Held.** This report records observations and classification axes only; the
matrices use descriptive English terms, not proposed vocabulary tokens.
Capability/trait names appearing in the matrices (e.g. "reranking",
"mesh-capable") are evidence labels, not vocabulary proposals. Vocabulary
construction belongs to ECOS-E:2 with this report as evidence input.

---

## 9. Open Questions Register

All items are inherited evidence gaps (UNKNOWN), recorded here with proposed
consumers. None has been filled from model memory.

| # | Open Question | Source | Proposed Consumer |
|---|---|---|---|
| OQ-1 | Ollama: multi-node/distributed inference support; fine-tuning capability; Anthropic-compat endpoint gaps; supported embedding model families; native-API audio-in endpoints | EVIDENCE-A rollup | ECOS-E:2 (object model); ECOS-E:6 (reference selection) |
| OQ-2 | llama.cpp: RPC multi-node semantics beyond flag documentation; `/v1/systemone` decision API contract; default auth posture; embedding model families; `/v1/responses` OpenAI parity | EVIDENCE-A rollup | ECOS-E:2; ECOS-E:3 |
| OQ-3 | vLLM: pooling-model controls (pooling/truncate/dimensions); tool-calling per-model matrix; multimodal-inputs detail; training-section contents; gRPC endpoint detail; Anthropic `/v1/messages` parity; audio output | EVIDENCE-A rollup | ECOS-E:2; Stream C (EBA-P alignment) |
| OQ-4 | vLLM: `--max-model-len` / `--max-num-seqs` CLI flags — **UNVERIFIED-FROM-MEMORY**, requires primary-source confirmation before any use | EVIDENCE-A rollup | Any future runtime work (Stream A/C) |
| OQ-5 | vLLM: per-endpoint OpenAI-compatible alignment (which endpoints/parameters its compatible server implements) — docs page redirect, unfetched | EVIDENCE-B §DQ-3 | ECOS-E:2; ECOS-E:3 |
| OQ-6 | Ollama: `/v1` OpenAI-compatible surface (endpoints; SSE vs other streaming) — not covered by fetched api.md | EVIDENCE-B §DQ-3 | ECOS-E:2 |
| OQ-7 | Exo: vision/audio *input*; reasoning-model parameters; concurrency controls | EVIDENCE-B rollup | ECOS-E:2 |
| OQ-8 | Unsloth: exact served OpenAI-compatible endpoint list; tool calling/streaming on served models; embeddings-serving; serving-side context/concurrency knobs | EVIDENCE-B rollup | ECOS-E:2; ECOS-E:6 |
| OQ-9 | OpenAI family: `/responses` adoption by third-party implementers (canonical but adoption unevidenced for Ollama; vLLM index does not enumerate it) | EVIDENCE-B §DQ-3 | ECOS-E:2 (protocol modelling) |
| OQ-10 | Exo: whether embedding models could be served by the underlying engine without an API surface | EVIDENCE-B §DQ-5 | ECOS-E:2; Stream B (R2) |
| OQ-11 | Unsloth referenced docs pages (`unsloth.ai/docs/basics/api`, `embedding-finetuning`) — contents UNKNOWN beyond README characterisation | EVIDENCE-B §Sources | ECOS-E:2 (if Unsloth advances) |
| OQ-12 | Whether ADR-0103 §9 availability states already resolve the declared-vs-reachable capability divergence (D-6) — a confirmation task, not an escalation | This report §7.2 | ECOS-E:2 |

---

## 10. Architecture Escalation Register (ECOS-I Candidates)

Per E-R8 and Authority Context §7 (capture, validate, route — do not resolve).
Candidates are routed to ECOS-I via the tranche's escalation path; none is
authorised for action in ECOS-E.

| ID | Escalation Candidate | Trigger Evidence | Route |
|---|---|---|---|
| **AE-1** | **Transport/encoding as a modelling dimension.** Capability, protocol, and transport are confirmed separate (R1); wire encoding (SSE/NDJSON/named-events) has no obvious home in capability/trait/resource declarations (D-1). Whether the accepted baseline needs a transport declaration concept is an architectural question. | §5.3, §7.2 D-1 | ECOS-I (via ECOS-E:2 findings) |
| **AE-2** | **Embedding boundary across AI/Memory/Knowledge families.** Embedding participation cannot be a boolean capability; gating structure is heterogeneous (§6). Directly relevant to Stream B and ECOS-F (Knowledge). | §6 | ECOS-I (joint Stream A/B finding) |
| **AE-3** | **Provider identity granularity under multi-protocol surfaces.** One provider exposing OpenAI + Anthropic + native shapes simultaneously (D-3) stresses whether a manifest/identity (ADR-0101) is per-provider or per-protocol-surface. | §5.3, §7.2 D-3 | ECOS-I (via ECOS-E:2) |
| **AE-4** | **Deployment-gated capability semantics.** Flag-gated and model-class-gated capabilities (D-6) blur declared capability vs runtime availability. Likely resolvable within ADR-0103 §9 — escalate only if ECOS-E:2 confirms the existing states are insufficient. | §7.2 D-6 | ECOS-E:2 first; ECOS-I only if insufficient |
| **AE-5** | **Auth posture as trust metadata.** Observed auth variance (D-5) is a governance/trust finding. Per BC-3 and the ECOS-H (Identity & Trust) progression, trust architecture is reserved; findings recorded only. | §5.3, §7.2 D-5 | ECOS-H inputs (via governance findings) |

---

## 11. Contract Evolution Delta Entries

Observed pressures proposed for the tranche-level Contract Evolution Delta
Ledger (E-R4; ledger seeded with these entries at
`ECOS-E/contract-evolution-delta-ledger.md`). These record *pressure*, not
decisions — no declaration-format decision is authorised at work-unit level
(A3-6 posture).

| ID | Observed Pressure | Type | Evidence |
|---|---|---|---|
| **CED-1** | Streaming transport/encoding (SSE vs NDJSON vs named-event) is selection-relevant metadata with no declared home | Missing metadata | §5.3, D-1 |
| **CED-2** | Auth requirement posture (none/Bearer/opt-in/gap) is contract-relevant metadata | Missing metadata | §5.3, D-5 |
| **CED-3** | Embedding gating structure (any-model/pooling/model-class/absent) exceeds a boolean capability declaration | Missing capability structure | §6, D-2 |
| **CED-4** | Model-owned vs provider-owned resource split (context window, dimensionality) needs an ownership concept in provider metadata | Missing metadata | §5.4, D-4 |
| **CED-5** | Reranking, image-generation, audio-in/audio-out, and fine-tuning appear as capabilities in the landscape but are not part of any observed AI-provider capability vocabulary | Missing capabilities | §5.1 |
| **CED-6** | Mesh-capability (zenoh join gates, cluster identity) and training-method granularity (LoRA/QLoRA/DPO/GRPO) suggest trait-space pressure | Missing traits | §5.2 |

---

## 12. Closure Determination

### Against the Commission's Success Criteria

| Criterion | Determination |
|---|---|
| All initial provider candidates assessed | **MET** — six of six (Ollama, llama.cpp, vLLM, OpenAI-Compatible, Exo, Unsloth), each with DQ-1…DQ-5 coverage and recorded UNKNOWNs |
| Capability differences understood | **MET** — §5.1; divergence documented on 13 capability axes |
| Trait differences understood | **MET** — §5.2; eight trait axes including distribution, mesh, training |
| Protocol differences understood | **MET** — §5.3; protocol/capability separation validated (R1) |
| Resource considerations understood | **MET** — §5.4; out-of-band resource reality characterised |
| Enough evidence exists to begin ECOS-E:2 without speculation | **MET** — the four axes are populated with real, divergent, primary-source observations; ECOS-E:2 can begin object-model discovery against the matrices, with 12 recorded open questions as its own discovery agenda rather than as blockers |

Additional expected artefacts: Open Questions Register (§9),
Architecture Escalation Register (§10), Contract Evolution Delta entries (§11),
EBA-P review (§7) — all produced. EBA-P deficiencies are recorded (D-1…D-6)
and none was resolved, per commission.

### Closure Question

> Can ECOS-E describe what an AI Provider is using evidence drawn from
> multiple real providers?

**Determination: YES.** The landscape yields a coherent, evidence-grounded
description: an AI Provider is a surface exposing **capabilities** (what it can
do), characterised by **traits** (how it does it — local/remote/distributed/
mesh/training), reachable through one or more **protocol shapes** (which are
independent of capability), operating within an **observed resource
environment** (discovered out-of-band, not promised in-band), where embedding
participation, gating structure, and model-vs-provider ownership are real
modelling questions the accepted baseline must now absorb through ECOS-E:2.

**Recommended disposition:** ECOS-E:1 is complete and ready for
reconciliation and closure by the recorded authority process. Implementation
and architecture authority remain NONE; no protected areas were written; no
provider was implemented; no engine, contract, or runtime artefact was
created. All evidence gaps are honestly recorded and routed (§9–§11).

---

*End of ECOS-E:1 AI Provider Classification Report. Consumers: ECOS-E:2
(object model discovery), ECOS-E:3 (engine assessment), ECOS-E:6 (reference
providers).*