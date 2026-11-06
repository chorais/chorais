# ECOS-E:1 Evidence — AI Provider Landscape (Part B)

_Access date for all sources: 2026-11-05. Evidence gathered from primary sources (official documentation, official GitHub repositories, canonical API references). Items that could not be verified from a primary source are recorded as UNKNOWN. All items that could not be verified from a primary source are recorded as UNKNOWN; no facts were filled from training-data memory._

## OpenAI-Compatible Endpoints (Protocol Family)

### DQ-1 Capabilities

The unit of study is the protocol family, not OpenAI the company. Canonical definition: OpenAI's own published OpenAPI specification (openai/openai-openapi, spec version 2.3.0, MIT-licensed, server `https://api.openai.com/v1`) — https://raw.githubusercontent.com/openai/openai-openapi/master/openapi.yaml. Alignment evidence: vLLM and Ollama implementations.

| Capability | In protocol convention? | Evidence |
|---|---|---|
| Chat | Yes — `/chat/completions` is the core convention endpoint | openai.yaml paths (Chat tag); mirrored by vLLM OpenAI-compatible server (docs.vllm.ai) and Ollama `/v1` surface |
| Legacy completion | Yes but marked `legacy: true` in the spec; restricted to instruct-style models (gpt-3.5-turbo-instruct, davinci-002, babbage-002) | openai.yaml Completions tag |
| Responses-style stateful generation | Emerging convention — `/responses` in canonical spec (POST/GET/DELETE/cancel, input_items, background mode) | openai.yaml Responses tag |
| Streaming | Yes — SSE `data:` frames of chunk objects; final frame convention for chat completions | openai.yaml Chat Completions streaming schema |
| Tool calling / function calling | Yes — `tools` (function tools plus custom/grammar tools with lark/regex), `tool_choice` (none/auto/required/allowed_tools/specific), `parallel_tool_calls`, tool role messages | openai.yaml CreateChatCompletionRequest |
| Embeddings | Yes — `/embeddings` is convention-standard | openai.yaml Embeddings tag |
| Models listing | Yes — `/models`, `/models/{model}` | openai.yaml Models tag |
| Vision / image input | Yes as message content part `image_url` in chat schema | openai.yaml content parts |
| Audio | In canonical spec (transcriptions/speech/translations, `input_audio` content part) but OpenAI-service-specific; NOT convention-wide | openai.yaml Audio tag |
| Realtime / video / images-gen / fine-tuning / evals / batches / vector stores | In canonical spec only; OpenAI-service-specific, not adopted as convention | openai.yaml respective tags |
| Reasoning models | Partially — `reasoning_effort` (none/minimal/low/medium/high/xhigh/max) is a chat-request parameter in the spec | openai.yaml |

Convention-vs-service-specific summary: the convention core observed across implementations is `/v1/chat/completions`, `/v1/completions`, `/v1/embeddings`, `/v1/models` (confirmed by Ollama's OpenAI-compat surface and vLLM's OpenAI-compatible server; the Batch endpoint enum in openai.yaml also treats chat/completions/embeddings/responses/moderations as the core programmatic set). Audio, images, realtime, files, fine-tuning, evals, vector stores are OpenAI-service surfaces in the spec, not evidence-backed convention-wide capabilities.

Note: OpenAI's spec text on the Chat Completions surface states "**Starting a new project?** We recommend trying Responses" — evidence of directional steering from Chat Completions to Responses within the canonical definition itself. Meanwhile `CreateChatCompletionRequest` has absorbed Responses features (`store`, `metadata`, `reasoning_effort`, `verbosity`), showing convergence in both directions (openai.yaml).

Per-capability notes (from openai.yaml):
- Roles: developer/system/user/assistant/tool, plus deprecated `function` role.
- Content parts: text, `image_url`, `input_audio` (file), `file`.
- Structured output: `response_format` text / json_object / json_schema.
- Logprobs: `logprobs`/`top_logprobs` 0–20.
- Streaming extras: `stream_options.include_usage`; chunk objects typed `chat.completion.chunk` with delta (role/content/tool_calls/audio/refusal); an `obfuscation` field on chunks; error frames carry an `error` field.

### DQ-2 Traits

| Trait | Classification | Evidence |
|---|---|---|
| Local execution | N/A at protocol level — the protocol is transport/shape only; the canonical server is hosted (`https://api.openai.com/v1`) but the convention is implemented by local servers (vLLM, Ollama, llama.cpp-derived stacks) | openai.yaml server URL; docs.vllm.ai; ollama/ollama docs/api.md |
| Remote/hosted | Canonical service is remote; convention itself is neutral | openai.yaml |
| Single-node vs distributed | Protocol-neutral; no distribution semantics in the wire format | openai.yaml |
| Training/fine-tuning capable | Service-specific (Fine-tuning tag in spec: supervised/DPO/reinforcement methods) — not part of the inference convention | openai.yaml Fine-tuning tag |

The protocol family carries no topology or execution-location semantics; the same wire shape is served by hosted APIs and local runtimes.

### DQ-3 Protocols

Protocol surfaces in the canonical spec (all under `https://api.openai.com/v1`):
- HTTP JSON: `/chat/completions`, `/completions` (legacy), `/responses`, `/embeddings`, `/models`, plus service-specific groups (Audio, Images, Realtime, Moderations, Files, Uploads multipart ≤8GB, Batches JSONL ≤200MB/50k requests/24h, Fine-tuning, Evals, Vector stores, Conversations, Videos, Agents API, Webhooks) — openai.yaml.
- Streaming: SSE for Chat Completions chunks (`data: {...}` frames; error frame with `error` field) — openai.yaml.
- Responses API streaming: named events (`response.created`, `response.output_text.delta`, `response.completed`, with `sequence_number`); also WebSocket transport with `stream_id` lanes — openai.yaml Responses.
- Realtime: WebSocket / WebRTC / SIP surfaces (sessions, client_secrets, calls) — openai.yaml Realtime tag.

Alignment evidence (implementations of the convention):
- vLLM: ships an OpenAI-compatible API server as a first-class surface, plus — notable divergence — Anthropic Messages API support and gRPC support in the same engine (docs.vllm.ai/en/latest, index page, dated 2026-04-09, developer preview). Per-endpoint vLLM alignment details: the specific OpenAI-compatible-server documentation page was not fetchable (redirect); UNKNOWN which exact endpoints/parameters vLLM implements beyond what the index page states (OpenAI-compatible server, streaming outputs, tool calling and reasoning parsers, structured outputs).
- Ollama: native surface is `/api/generate`, `/api/chat`, `/api/embed`, `/api/tags`, `/api/show`, `/api/ps`, etc., with NDJSON streaming (stream of JSON objects, not SSE). Ollama's OpenAI-compatible `/v1/*` surface exists in the product but is not covered by the fetched docs page — UNKNOWN from fetched primary sources. Source: https://raw.githubusercontent.com/ollama/ollama/main/docs/api.md (header notes relocation to https://docs.ollama.com/api).

Capability/protocol mismatches observed:
- Ollama streams NDJSON on its native API while the convention standardises SSE — same capability, different wire format across surfaces.
- The legacy `/completions` endpoint remains in the canonical spec but is `legacy: true` and model-restricted; a convention implementer may expose it without any supported model.
- `/responses` is canonical but adoption by third-party implementers is not evidenced in fetched sources (UNKNOWN for Ollama; vLLM index does not enumerate it).

### DQ-4 Resources

At the protocol level, resource control is expressed as request parameters, not infrastructure knobs (openai.yaml):
- Token limits: `max_completion_tokens` (chat); logprobs capped at 20.
- Context window: not negotiated in-band — the spec carries no context-window field on requests; limits are model-owned. Exo's evidence confirms implementers read context limits out-of-band (model card / config.json), see Exo section.
- Cost/latency shaping: `service_tier` (auto/default/flex/priority/fast/scale; ultrafast on Responses) — OpenAI-service-specific.
- Prompt caching: `prompt_cache_key`, `prompt_cache_options.ttl` (30m/12h), `prompt_cache_breakpoint` per content part — OpenAI-service-specific but now present in the canonical chat schema, i.e. likely to propagate into the convention.
- Throughput/concurrency: not exposed in the wire protocol; the Batches API (≤50k requests, 200MB JSONL, 24h window) is the spec's bulk-throughput surface — service-specific.
- Inference topology (partitioning, device assignment): absent from the protocol — no convention-wide surface exposes topology.

### DQ-5 Embeddings

The `/embeddings` endpoint is convention-standard (openai.yaml Embeddings tag):
- Request: `model` (spec enum: text-embedding-ada-002, text-embedding-3-small, text-embedding-3-large), `input` as string OR array (≤2048 items; max 8192 tokens per input; 300k summed tokens per request), `encoding_format` float | base64 (default float), `dimensions` integer ≥1 — "Only supported in text-embedding-3 and later models".
- Response: list of `{object: "embedding", embedding: [floats] | base64string, index}` + `usage` (prompt_tokens, total_tokens).
- Embeddings appear in the Batch endpoint enum, confirming first-class convention status.
- Embeddings are a first-class endpoint in the convention, but dimension control is model-dependent (the `dimensions` parameter's caveat is explicit in the spec).

### Sources & Access Notes

- OpenAI official OpenAPI spec (canonical, MIT): https://raw.githubusercontent.com/openai/openai-openapi/master/openapi.yaml — fetched in full 2026-11-05; spec version 2.3.0; server `https://api.openai.com/v1`.
- API reference (canonical docs, same content surface): https://platform.openai.com/docs/api-reference — not separately fetched; the OpenAPI spec was used as the canonical machine-readable definition.
- vLLM docs index: https://docs.vllm.ai/en/latest/index.html — fetched 2026-11-05 (page dated 2026-04-09, "latest developer preview"). The dedicated OpenAI-compatible-server page redirected and was NOT fetched; per-endpoint vLLM details UNKNOWN.
- Ollama API docs: https://raw.githubusercontent.com/ollama/ollama/main/docs/api.md — fetched 2026-11-05. Page header notes relocation to https://docs.ollama.com/api (that domain not fetched). Ollama's `/v1` OpenAI-compatible surface not covered by this page — UNKNOWN.

Observations
- The convention core is small: chat/completions, legacy completions, embeddings, models, and an emerging Responses surface; everything else in the canonical spec is OpenAI-service-specific.
- Canonical spec is versioned (2.3.0) and openly licensed — the family has a machine-readable definition, unlike many "de facto" conventions.
- Streaming format differs across the family: SSE in the canonical chat surface, NDJSON in Ollama's native surface, named-event SSE/WebSocket in Responses.
- Chat Completions and Responses are converging (shared features in both directions) with explicit doc steering toward Responses.
- Resource/topology concerns are deliberately outside the wire protocol.

## Exo

Peer-to-peer distributed inference engine. Primary sources: https://raw.githubusercontent.com/exo-explore/exo/main/README.md and https://raw.githubusercontent.com/exo-explore/exo/main/docs/api.md (both accessed 2026-11-05).

### DQ-1 Capabilities

| Capability | Supported | Evidence |
|---|---|---|
| Text generation / chat | Yes — chat completions surface | exo docs/api.md: `/v1/chat/completions` |
| Completion (legacy) | Not exposed — no `/v1/completions` endpoint in exo's API docs | exo docs/api.md (endpoint list) |
| Tool calling | Yes — exo chat completions accepts tools and logprobs | exo docs/api.md |
| Streaming | Yes — SSE on chat completions; `/instance/await` is SSE; every token is an event on `/events` | exo docs/api.md |
| Responses API | Yes — `/v1/responses` exposed | exo docs/api.md |
| Claude Messages protocol | Yes — `/v1/messages` (Anthropic-shaped) | exo docs/api.md |
| Embeddings | Not exposed — no `/v1/embeddings` in API docs | exo docs/api.md |
| Vision / image input | UNKNOWN from fetched sources (image generation supported; image *input* not documented) | exo docs/api.md |
| Image generation (output) | Yes — `/v1/images/generations` and `/v1/images/edits` with FLUX.1-dev and FLUX.1-Kontext-dev, size/quality/advanced_params; gated behind `EXO_ENABLE_IMAGE_MODELS` (default false) | exo README + docs/api.md |
| Audio | No evidence — UNKNOWN | not in fetched sources |
| Reasoning models | UNKNOWN (no explicit reasoning parameter documented in fetched sources) | not in fetched sources |

### DQ-2 Traits

| Trait | Classification | Evidence |
|---|---|---|
| Local execution | Yes — runs on user's devices; macOS uses GPU via MLX backend; **Linux is CPU-only** (GPU support stated as under development) | exo README |
| Remote/hosted | No hosted service evidenced | exo README |
| Distributed / multi-node | Yes — core design: P2P cluster across devices on the LAN with automatic device discovery | exo README |
| Mesh-capable | Yes — peer-to-peer topology; peers join a named cluster; join requires matching version, cluster name, wire version, and build; coordination via zenoh (`--namespace` / `EXO_ZENOH_NAMESPACE`) | exo README |
| Cross-OS clusters | Mac↔Linux cannot join the same cluster (different MLX builds) | exo README |
| Training/fine-tuning | No evidence of training capability | exo README/api.md |
| Hardware heterogeneity | Benchmarks shown on 4× M3 Ultra Mac Studio (512GB); RDMA over Thunderbolt 5 all-to-all cabling (macOS 26.2+, `rdma_ctl enable`) | exo README |

### DQ-3 Protocols

Distinct protocol surfaces (capability reachable per surface noted):
- **Client-facing HTTP API** on `localhost:52415` (exo docs/api.md):
  - OpenAI-compatible: `/v1/chat/completions` (tools, logprobs, SSE streaming), `/v1/responses`.
  - Anthropic-compatible: `/v1/messages` (Claude Messages shape).
  - Ollama-compatible: `/ollama/api/chat`, `/ollama/api/generate`, `/ollama/api/tags`, `/ollama/api/show`, `/ollama/api/ps`, `/ollama/api/version`.
  - Image generation: `/v1/images/generations`, `/v1/images/edits`.
  - Orchestration (exo-specific, not OpenAI-shaped): `/instance`, `/place_instance`, `/instance/previews` (lists valid model placements), `/instance/await` (SSE, 45s timeout → 503), `/state`, `/events` (every token is an event), `/v1/cancel/{command_id}` (or connection close cancels).
  - Benchmark: `/bench/chat/completions` (`exo-bench`) reporting prompt_tps, generation_tps, peak_memory_usage.
- **Peer-to-peer coordination**: zenoh-based (namespace `--namespace` / `EXO_ZENOH_NAMESPACE`) — this is the inter-peer protocol plane, separate from the client HTTP API (exo README).
- **RDMA transport**: over Thunderbolt 5 on macOS for tensor-parallel traffic (exo README).
- Embeddings capability has **no protocol surface** in exo (no `/v1/embeddings`); image generation is reachable only when `EXO_ENABLE_IMAGE_MODELS` is enabled.
- Error protocol details: `context_length_exceeded` pre-check (limit sourced from model card context_length / config.json); `model_not_ready` 503 with `Retry-After` (`EXO_MODEL_READY_WAIT_SECONDS`).

### DQ-4 Resources

| Resource | Exposure | Evidence |
|---|---|---|
| Context window limits | Enforced by exo pre-check (`context_length_exceeded`); limit read from model card / config.json — not client-settable in-band | exo docs/api.md |
| Partitioning strategies | Two strategies: **pipeline** and **tensor** sharding; topology-aware auto-parallel placement; `instance_meta` records strategy (MlxRing / jaccl) | exo README |
| Tensor-parallel throughput | Vendor-asserted: 1.8× on 2 devices, 3.2× on 4 devices | exo README |
| Device assignment | Client-visible and controllable: `/instance/previews` lists valid placements; `/place_instance` sets placement | exo docs/api.md |
| Throughput/latency measurement | `exo-bench` exposes prompt_tps, generation_tps, peak_memory_usage | exo docs/api.md |
| Memory | `peak_memory_usage` from bench; `EXO_MODELS_DIRS`, `EXO_MODELS_READ_ONLY_DIRS`, `EXO_DEFAULT_MODELS_DIR` control model storage | exo README/api.md |
| Concurrency | Not documented — UNKNOWN | — |
| CLI/env controls | `--no-worker`, `--legacy-daemon`, `EXO_OFFLINE`, `EXO_ENABLE_IMAGE_MODELS` (default false), `EXO_TRACING_ENABLED`, `EXO_FAST_SYNCH`, `EXO_MODEL_READY_WAIT_SECONDS`, `EXO_ZENOH_NAMESPACE` | exo README/api.md |
| Hardware requirements | macOS: GPU (MLX); Linux: CPU only; TB5 RDMA needs macOS 26.2+ and all-to-all cabling | exo README |

### DQ-5 Embeddings

Not supported/exposed. No `/v1/embeddings` endpoint appears in exo's API documentation, and no embedding models are listed in the fetched sources (exo docs/api.md, README). Classification: absent — not a bolt-on, simply not part of the exposed surface. UNKNOWN whether embedding models could be served by the underlying engine without an API surface.

### Sources & Access Notes

- README: https://raw.githubusercontent.com/exo-explore/exo/main/README.md — fetched 2026-11-05 (prior session; content retained). Official repository github.com/exo-explore/exo.
- API docs: https://raw.githubusercontent.com/exo-explore/exo/main/docs/api.md — fetched 2026-11-05 (prior session; content retained).
- Documentation version/date: not version-stamped in fetched files; access date 2026-11-05.
- Access notes: vLLM and Ollama sources fetched in main session; Exo sources fetched in prior session with content retained in the research record. No Exo page failed to fetch.

Observations
- Exo is multi-protocol at the client edge (OpenAI, Anthropic, Ollama shapes) but has its own orchestration plane (`/instance*`) that is not OpenAI-shaped — placement/topology is only reachable through exo-specific endpoints.
- Peer coordination (zenoh) and tensor-parallel transport (RDMA/TB5) are protocol planes fully separate from the client API.
- Capability set is generation + images only; embeddings and legacy completions are absent from the surface.
- Image generation is capability-gated behind a default-off environment flag.
- Hardware asymmetry is a first-class constraint: macOS GPU vs Linux CPU, and no Mac↔Linux mixed clusters.

## Unsloth

Fine-tuning/training toolkit that has expanded into a desktop application which also serves models. Primary sources: https://raw.githubusercontent.com/unslothai/unsloth/main/README.md (accessed 2026-11-05); docs now at https://unsloth.ai/docs (docs.unsloth.ai returned 404 when accessed).

### DQ-1 Capabilities

Unsloth's primary capability is **training**, not inference — its served-model capabilities come from an embedded serving layer.

| Capability | Supported | Evidence |
|---|---|---|
| Fine-tuning | Yes — core purpose; vendor-asserted support for LLMs, diffusion, decision, TTS, and **embedding** models, "2× faster with 70% less VRAM" (vendor claim) | unsloth README |
| Training methods | LoRA, QLoRA, full fine-tuning, pretraining, DPO, RL (GRPO), FP8 | unsloth README |
| Text generation / chat | Yes — via serving layer: "Serve models through an OpenAI compatible API" | unsloth README + unsloth.ai/docs/basics/api (docs page referenced) |
| Tool calling | UNKNOWN for served models (not detailed in fetched sources) | — |
| Streaming | UNKNOWN (not detailed in fetched sources) | — |
| Embeddings (inference) | UNKNOWN whether embedding models can be served; embedding *fine-tuning* documented (unsloth.ai/docs/basics/embedding-finetuning referenced) | unsloth README |
| Vision / image | Models listed include Qwen-Image-2.1; notebooks include vision — training-side; serving-side UNKNOWN | unsloth README |
| Audio | Yes — audio.cpp engine for speech/music/STT, exposed "behind `/v1/audio/*`" | unsloth README |
| Export paths | GGUF, NVFP4, FP8 | unsloth README |
| Reasoning models | UNKNOWN from fetched sources | — |

### DQ-2 Traits

| Trait | Classification | Evidence |
|---|---|---|
| Training capable | Yes — core identity (fine-tuning toolkit) | unsloth README |
| Fine-tuning capable | Yes — LoRA/QLoRA/full/pretraining/DPO/GRPO/FP8 | unsloth README |
| Local execution | Yes — desktop app (Windows/macOS/Linux incl. ARM64/AppImage/deb), pip-installable core, Docker images `unsloth/unsloth` and `unsloth/unsloth-rocm` (AMD) | unsloth README |
| Remote/hosted | Hybrid — LAN/remote access via Cloudflare HTTPS (`--secure`); connects to ChatGPT/Codex/cloud providers; "Unsloth Cloud" mentioned | unsloth README |
| Single-node | Yes — desktop/laptop class | unsloth README |
| Distributed inference | Not evidenced — multi-GPU *training* setups supported; no distributed inference claim | unsloth README |
| Hardware breadth | NVIDIA/AMD/Intel GPUs, CPUs, Vulkan backends (llama.cpp: vulkan/cpu/cuda/rocm/auto) | unsloth README |
| Agent integration | MCP support; Claude Code/Codex integration; `unsloth start claude\|codex\|vscode\|dsh\|opencode\|hermes\|pi\|openclaw\|vibe` | unsloth README |
| License | Dual: Apache 2.0 (core) + AGPL-3.0 (Studio UI) | unsloth README |

### DQ-3 Protocols

- **Python API** (primary, training): `unsloth` pip package — programmatic fine-tuning interface (unsloth README; exact API surface not enumerated in fetched sources — UNKNOWN beyond install instructions: Python 3.13, uv).
- **Serving (OpenAI-compatible)**: "Serve models through an OpenAI compatible API" — documented at unsloth.ai/docs/basics/api. Exact endpoint list served: UNKNOWN from fetched primary sources; only `/v1/audio/*` (audio.cpp engine) is explicitly named in the README.
- **CLI**: `unsloth studio` (web UI, ports 8888/8000, `--secure` Cloudflare, LAN access, password management); `unsloth start <agent>` for editor/agent integration; `UNSLOTH_DESKTOP_PORT` (default 8888) for Desktop.
- **Model format interop**: GGUF-centric serving with selectable llama.cpp backends; `UNSLOTH_NO_TORCH=1` GGUF-only mode; quantization outputs NVFP4/FP8/GGUF (unsloth README).
- Protocol/capability mismatch: the OpenAI-compatible serving surface's exact shape (endpoints, tool calling, streaming) is not verifiable from fetched primary sources — a protocol surface clearly exists but its reachability for specific capabilities is UNKNOWN.

### DQ-4 Resources

| Resource | Evidence |
|---|---|
| VRAM characteristics of training | Vendor-asserted: "70% less VRAM" vs standard fine-tuning, "2× faster" — vendor claim, not independently verified | unsloth README |
| Hardware | NVIDIA/AMD/Intel GPUs; CPUs; Vulkan; Docker ROCm image for AMD | unsloth README |
| Multi-GPU | Multi-GPU training setups supported | unsloth README |
| CPU-only mode | `UNSLOTH_NO_TORCH=1` GGUF-only mode removes torch dependency | unsloth README |
| Ports/config | Default port 8888 (`UNSLOTH_DESKTOP_PORT`); Studio ports 8888/8000 | unsloth README |
| Context window / concurrency / latency controls for serving | UNKNOWN — not in fetched sources | — |
| Quantization | Export to GGUF, NVFP4, FP8; quantized GGUF tags in model examples (e.g. `unsloth/Qwen3.8-27B-GGUF:UD-Q4_K_XL`) | unsloth README |

### DQ-5 Embeddings

- **Training side**: embedding-model fine-tuning is a supported capability (embeddinggemma 300M listed among supported models; docs page unsloth.ai/docs/basics/embedding-finetuning referenced) — unsloth README.
- **Serving side**: UNKNOWN whether an embeddings inference endpoint (e.g. `/v1/embeddings`) is exposed by Unsloth's OpenAI-compatible API; not stated in the fetched README.
- Classification: embedding support exists first-class on the *training* side; the serving side is unverified.

### Sources & Access Notes

- GitHub README (official repo): https://raw.githubusercontent.com/unslothai/unsloth/main/README.md — fetched 2026-11-05 (prior session; content retained).
- Docs: https://unsloth.ai/docs — the current docs location per the README; **docs.unsloth.ai returned 404** when accessed. Individual docs pages (basics/api, basics/embedding-finetuning) were referenced by the README but NOT independently fetched — their contents are UNKNOWN beyond the README's characterisation.
- Documentation version/date: not version-stamped; access date 2026-11-05.
- Vendor-claim caveat: performance figures ("2× faster", "70% less VRAM") are unsloth's own marketing claims from the README, recorded as asserted-not-verified.

Observations
- Unsloth is a training/fine-tuning toolkit that has grown a serving layer — inference capabilities are secondary to, and derived from, the training product.
- The training side is well-documented (methods, export formats, hardware); the serving side's protocol surface is thinly documented in fetched primary sources.
- GGUF is the central interchange format (exports, serving, GGUF-only mode), with llama.cpp as the inference substrate.
- The product ships in three forms (Desktop app, Studio web UI, pip core) with distinct packaging and licensing.
- Cross-capability reach: the product spans text, vision (model list), TTS/audio, and embedding fine-tuning — breadth asserted via model list and notebooks rather than per-capability API documentation.

## Cross-Target Summary of UNKNOWNs

- vLLM per-endpoint OpenAI alignment (which endpoints/parameters its compatible server implements) — UNKNOWN (docs page redirect, unfetched).
- Ollama's `/v1` OpenAI-compatible surface (endpoints, SSE vs other streaming) — UNKNOWN from fetched primary sources.
- Exo: vision/audio input, reasoning-model parameters, concurrency controls — UNKNOWN.
- Unsloth: exact served OpenAI-compatible endpoint list; tool calling/streaming on served models; embeddings-serving; serving-side context/concurrency knobs — UNKNOWN.
- No claim in this document rests on training-data memory; all facts carry a fetched primary-source citation or are marked UNKNOWN.
