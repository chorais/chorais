# ECOS-E:1 Evidence — AI Provider Landscape (Part A)

Scope: discovery evidence for three self-hostable / local AI provider technologies — Ollama, llama.cpp, vLLM — against the five discovery questions DQ-1 (capabilities), DQ-2 (traits), DQ-3 (protocols), DQ-4 (resources), DQ-5 (embeddings). Capability and protocol are treated as **separate concepts** throughout; where a protocol surface exists but a capability may not be reachable through it, this is recorded as a mismatch.

Evidence discipline: every factual claim carries a citation to a primary source (official documentation, official GitHub repository). Facts that could not be verified from a primary source during this session are marked **UNKNOWN**; facts taken from training-data memory rather than a live primary source are marked **UNVERIFIED-FROM-MEMORY**. Access date for all fetches: **2026-11-05**.

---

## Ollama

### DQ-1 Capabilities

| Capability | Supported? | Evidence |
|---|---|---|
| Text generation | Yes | Native `/api/generate` and `/api/chat` endpoints documented; FAQ shows preloading via both endpoints (https://docs.ollama.com/faq.md, "How can I preload a model…"). |
| Chat | Yes | `/api/chat` is a documented API page (https://docs.ollama.com/llms.txt, API index); cloud example uses `/api/chat` with `messages` (https://docs.ollama.com/cloud.md, "API Key"). |
| Completion (raw prompt) | Yes | `/api/generate` takes a `prompt` field (https://docs.ollama.com/faq.md, context-window example showing `"prompt"` in the request body). |
| Streaming | Yes | Streaming is a dedicated capability page in the docs index (https://docs.ollama.com/llms.txt, `capabilities/streaming`); `stream: true/false` shown in tool-calling examples (https://docs.ollama.com/capabilities/tool-calling.md, "Tool calling with streaming"). |
| Tool calling / function calling | Yes | Dedicated capability page documents single-shot, parallel, multi-turn agent-loop and streaming tool calling via `tools` / `tool_calls` / `role: "tool"` in `/api/chat` (https://docs.ollama.com/capabilities/tool-calling.md, "Calling a single tool", "Parallel tool calling", "Multi-turn tool calling (Agent loop)", "Tool calling with streaming"). |
| Reasoning / thinking modes | Yes | `think` request field (true / false / null / string level); `/api/show` exposes `thinking.values` and `thinking.default`; output separated into `message.thinking` + `message.content` (https://docs.ollama.com/capabilities/thinking.md; page located via https://docs.ollama.com/llms.txt). |
| Structured outputs | Yes | `capabilities/structured-outputs` page listed in docs index (https://docs.ollama.com/llms.txt). |
| Vision / image input | Yes | Vision is a listed capability page (https://docs.ollama.com/llms.txt); via the OpenAI-compatible route, vision is supported with **base64-encoded images only — `image_url` remote URLs are NOT supported** (https://docs.ollama.com/api/openai-compatibility.md, `/v1/chat/completions` feature matrix). |
| Audio in | Yes | `/v1/audio/transcriptions` (streaming via SSE) and `/v1/audio/translations` supported through the OpenAI-compatible surface (https://docs.ollama.com/api/openai-compatibility.md; translations noted as v0.40.12). Native `/api` audio-in endpoints: UNKNOWN — not observed in the API index (https://docs.ollama.com/llms.txt). |
| Audio out (TTS) | Yes | `/v1/audio/speech` supported, wav/pcm output only, noted as v0.40.8 (https://docs.ollama.com/api/openai-compatibility.md); a `capabilities/speech` (TTS) page is listed in the docs index (https://docs.ollama.com/llms.txt). |
| Multimodal input (general) | Partial | Vision + audio demonstrated per above; no single unified "multimodal" capability statement found in the primary docs → classification is inference from individual capability pages. |
| Embeddings | Yes | See DQ-5. |
| Web search | Yes (adjacent) | `capabilities/web-search` page listed in the docs index (https://docs.ollama.com/llms.txt); server-side tool, not an inference modality. |

### DQ-2 Traits

| Trait | Classification | Evidence |
|---|---|---|
| Local execution | Yes — default. "Ollama runs locally. We don't see your prompts or data when you run locally." (https://docs.ollama.com/faq.md, "Does Ollama send my prompts…"); default bind `127.0.0.1:11434` (https://docs.ollama.com/faq.md, "How can I expose Ollama on my network?"). |
| Remote / hosted execution | Yes — ollama.com cloud. Requests go to `https://ollama.com/api` with `Authorization: Bearer <API key>`; "No Ollama installation is required" (https://docs.ollama.com/cloud.md, "API Key"). Cloud features can be fully disabled (`disable_ollama_cloud` in `~/.ollama/server.json`, or `OLLAMA_NO_CLOUD=1`) (https://docs.ollama.com/faq.md, "How do I disable Ollama's cloud features?"). |
| Hybrid | Yes — the same native API shape serves both `localhost:11434` and `https://ollama.com/api`; cloud model usage is transparent from the app/CLI via `model:cloud` names (https://docs.ollama.com/api; https://docs.ollama.com/cloud.md, "Models"). |
| Single-node | Yes — model loads across local CPU/GPU; FAQ describes loading a model onto one GPU or spreading across all available GPUs on the machine (https://docs.ollama.com/faq.md, "How does Ollama load models on multiple GPUs?"). |
| Distributed / multi-node inference | Not documented in primary sources — no multi-node inference mechanism found in the official docs this session → **UNKNOWN** (absence of documentation only). |
| Mesh-capable | Not documented in primary sources → **UNKNOWN**. |
| Training capable | No evidence of training capability in official docs → **UNKNOWN / not documented**. |
| Fine-tuning capable | Not documented in the pages reviewed this session → **UNKNOWN**. Model *import* via Modelfile exists in the docs index (`capabilities/…create` pages under API: create/copy/pull/push, https://docs.ollama.com/llms.txt) but no fine-tuning workflow was found. |

### DQ-3 Protocols

| Protocol surface | Detail | Evidence |
|---|---|---|
| Native Ollama API (`/api/*`) | Endpoints documented in the API index: `generate`, `chat`, `embed`, `systemone`, `tags`, `ps`, `show`, `create`, `copy`, `pull`, `push`, `delete`, `cloud-usage`, `balance` (https://docs.ollama.com/llms.txt, API section). Auth: **none required locally**; cloud requires Bearer API key (https://docs.ollama.com/api; https://docs.ollama.com/cloud.md, "API Key"). |
| Versioning | The API "is not strictly versioned" — compatibility is by current documentation, not a version contract (https://docs.ollama.com/api). |
| OpenAI-compatible API (`/v1/*`) | `/v1/chat/completions`, `/v1/completions`, `/v1/embeddings`, `/v1/models`, `/v1/models/{model}`, `/v1/audio/speech`, `/v1/audio/transcriptions`, `/v1/audio/translations`, `/v1/responses` — each with an explicit per-feature support matrix (https://docs.ollama.com/api/openai-compatibility.md). |
| Anthropic-compatible API | Anthropic Messages compatibility surface exists (`api/anthropic-compatibility` page in docs index; cloud docs state OpenAI and Anthropic clients each "support a subset of the original API") (https://docs.ollama.com/llms.txt; https://docs.ollama.com/cloud.md, "API Key"). Exact endpoint-level gaps: not verified this session → UNKNOWN. |
| OpenAPI specification | Machine-readable spec published at `https://docs.ollama.com/openapi.yaml` (https://docs.ollama.com/llms.txt, "OpenAPI" entry). |
| gRPC / WebSocket / other | None found in primary sources this session → UNKNOWN / not documented. |

**Protocol–capability mismatches (from the OpenAI-compat matrix, https://docs.ollama.com/api/openai-compatibility.md):**
- `/v1/chat/completions`: streaming ✓, JSON mode ✓, vision (base64 only) ✓, tools ✓, reasoning/thinking ✓ — but **no `logprobs`, no `tool_choice`, no `logit_bias`, no `user`, no `n`**.
- `/v1/completions`: **no `logprobs`, `echo`, `best_of`, `logit_bias`; prompt accepted as string only**.
- `/v1/embeddings`: supports `dimensions`; **does not accept token arrays** (native `/api/embed` is the richer surface).
- `/v1/responses`: **stateless only** — `previous_response_id` / conversation persistence not supported; supports an Ollama-specific `think` extension.
- Context size (`num_ctx`) is **not settable through the OpenAI-compatible API**; the documented workaround is a Modelfile `PARAMETER num_ctx` (https://docs.ollama.com/api/openai-compatibility.md).

### DQ-4 Resources

| Resource | Controllability | Evidence |
|---|---|---|
| Context window | Default **4096 tokens**; set per-server via `OLLAMA_CONTEXT_LENGTH`, per-session via `/set parameter num_ctx`, or per-request via `options.num_ctx` (https://docs.ollama.com/faq.md, "How can I specify the context window size?"). VRAM-tiered defaults: <24 GiB → 4k, 24–48 GiB → 32k, ≥48 GiB → 256k (https://docs.ollama.com/context-length.md). |
| Concurrency (parallel requests) | `OLLAMA_NUM_PARALLEL` (max parallel requests per model, **default 1**; required RAM scales by `OLLAMA_NUM_PARALLEL × OLLAMA_CONTEXT_LENGTH`); `OLLAMA_MAX_LOADED_MODELS` (default 3 × GPUs, or 3 on CPU); `OLLAMA_MAX_QUEUE` (default 512, overflow → 503). Parallel processing multiplies context allocation (2k ctx × 4 parallel = 8k) (https://docs.ollama.com/faq.md, "How does Ollama handle concurrent requests?"). |
| Continuous batching | Not documented as a controllable mechanism in the pages reviewed → UNKNOWN (Ollama's parallel-request model implies internal batching; mechanism not documented). |
| Throughput / latency characteristics | Not characterised in primary docs → UNKNOWN. Proxied knobs: `keep_alive` model residency (duration/seconds/−1/0), `OLLAMA_KEEP_ALIVE`, empty-request preloading for warm latency (https://docs.ollama.com/faq.md, "How do I keep a model loaded…", "How can I preload a model…"). |
| RAM / VRAM | Auto layer-offload between GPU and system memory; `ollama ps` reports `100% GPU` / `100% CPU` / split (https://docs.ollama.com/faq.md, "How can I tell if my model was loaded onto the GPU?"); `ollama ps` also shows allocated `CONTEXT` (https://docs.ollama.com/context-length.md, "Check allocated context length…"). Multi-GPU: model placed on single GPU when it fits, else spread across GPUs (https://docs.ollama.com/faq.md, "How does Ollama load models on multiple GPUs?"). |
| Hardware requirements | GPU compatibility maintained at https://docs.ollama.com/gpu (referenced from https://docs.ollama.com/faq.md, "Is my GPU compatible with Ollama?"); Docker GPU acceleration via nvidia-container-toolkit on Linux/WSL2, not available on macOS Docker Desktop (https://docs.ollama.com/faq.md, "How do I use Ollama with GPU acceleration in Docker?"). Detailed per-vendor support matrix: not verified this session → see gpu docs pointer. |
| Flash attention | Automatic when supported; force via `OLLAMA_FLASH_ATTENTION=1/0` (https://docs.ollama.com/faq.md, "How can I enable Flash Attention?"). |
| KV cache quantisation | `OLLAMA_KV_CACHE_TYPE` = `f16` (default) / `q8_0` / `q4_0`; requires Flash Attention; global (all models) option (https://docs.ollama.com/faq.md, "How can I set the quantization type for the K/V cache?"). |
| Weight quantisation options | Model weights are distributed as quantised GGUF via the registry (registry/library pages, https://ollama.com — homepage references model library); per-model quantisation *selection* at serve time: **UNKNOWN** this session (Modelfile `quantize` workflow not verified). |
| Inference topology | No user-facing tensor/pipeline parallel configuration found in official docs (only automatic multi-GPU spreading, above) → **no manual TP/PP documented**. |

### DQ-5 Embeddings

| Aspect | Finding | Evidence |
|---|---|---|
| Supported | Yes — embedding generation is a first-class capability with its own dedicated native API page (`api/embed`) and a capability page (`capabilities/embeddings`) (https://docs.ollama.com/llms.txt). |
| Native endpoint | `/api/embed` — accepts **batch input** (multiple inputs per request); returns **L2-normalised** vectors (https://docs.ollama.com/capabilities/embeddings.md). |
| OpenAI endpoint | `/v1/embeddings` supported; supports the `dimensions` parameter; **does not accept token-array inputs** (https://docs.ollama.com/api/openai-compatibility.md). |
| Model families | Embedding model families are selected by name like any other model; specific supported embedding-model list: UNKNOWN this session (not verified against the registry during evidence gathering). |
| Pooling / dimension specifics | Output dimensionality "typically 384–1024 dimensions", model-dependent (https://docs.ollama.com/capabilities/embeddings.md). Pooling strategy selection: not exposed/documented → UNKNOWN. |

### Sources & Access Notes

- https://docs.ollama.com/llms.txt — full documentation index (fetched 2026-11-05).
- https://docs.ollama.com/api — API overview, base URLs, auth, versioning note (fetched 2026-11-05).
- https://docs.ollama.com/api/openai-compatibility.md — OpenAI-compat feature matrix (fetched 2026-11-05).
- https://docs.ollama.com/capabilities/thinking.md, https://docs.ollama.com/capabilities/embeddings.md, https://docs.ollama.com/capabilities/tool-calling.md (fetched 2026-11-05; thinking/embeddings captured pre-compaction, tool-calling fetched directly).
- https://docs.ollama.com/faq.md, https://docs.ollama.com/context-length.md, https://docs.ollama.com/cloud.md (fetched 2026-11-05).
- OpenAPI spec referenced at https://docs.ollama.com/openapi.yaml (referenced via llms.txt; not fetched this session).
- github.com/ollama/ollama `docs/api.md`: **not fetched this session**; docs.ollama.com is treated as the authoritative first-party documentation surface. Any repo-doc divergences: UNKNOWN.
- Access notes: Ollama docs pages render cleanly as markdown when requested with `.md` appended. Anthropic-compatibility page (`api/anthropic-compatibility.md`) identified in index but not fetched — endpoint-level detail UNKNOWN.

### Observations

- Three concurrent protocol surfaces (native `/api`, OpenAI `/v1`, Anthropic Messages) coexist, with the OpenAI surface explicitly documented as a **subset** with named parameter gaps.
- The only documented concurrency model is local, memory-driven (`OLLAMA_NUM_PARALLEL`, `OLLAMA_MAX_LOADED_MODELS`); no distributed inference is documented at all.
- The API is explicitly not version-stable ("not strictly versioned"), which is a property of the protocol surface itself.
- Hybrid local/cloud operation is a first-class, toggleable feature of the same API shape, not a separate product surface.
- Embeddings are a native, batch-capable, normalised-vector API — but dimension/pooling control is narrower than the native surface suggests via the OpenAI route.

---

## llama.cpp

### DQ-1 Capabilities

| Capability | Supported? | Evidence |
|---|---|---|
| Text generation | Yes | `/completion`, `/v1/completions`, `/v1/chat/completions` endpoints documented (https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md, "Endpoints" section; fetched 2026-11-05). |
| Chat | Yes | `/v1/chat/completions` documented in the server README's OpenAI-compatible endpoints table (same source). |
| Completion (raw) | Yes | `/completion` (native) and `/v1/completions` (same source). |
| Infill / fill-in-middle | Yes | `/infill` endpoint (same source, endpoints list). |
| Tool calling / function calling | Yes | Enabled via `--jinja`; documented in the server README (options section, "tool calling / function calling" via `--jinja`). |
| Streaming | Yes | SSE streaming documented for the OpenAI-compatible and native completion endpoints (server README, endpoint descriptions). |
| Reasoning / thinking modes | Yes | `--reasoning-format`, `--reasoning {on,off,auto}`, `reasoning_effort`, `reasoning-budget` request parameters; `reasoning_content` separated in responses (server README, reasoning options and chat-completions parameter documentation). |
| Vision / image input | Yes (experimental) | Multimodal support: `image_url` content parts; marked experimental (server README, multimodal section / `--mmproj` related options). |
| Audio in | Yes (experimental) | `input_audio` content parts documented alongside vision as experimental multimodal support (server README). |
| Video input | Yes (experimental) | `input_video` content parts documented in the multimodal section (server README). |
| Audio out | Yes | `/tts` endpoint for text-to-speech output (server README, endpoints list). |
| Realtime (WebSocket conversation) | Yes | `/v1/realtime` WebSocket endpoint, OpenAI-compatible realtime transcription/conversation (server README, endpoints list). |
| Embeddings | Yes | See DQ-5. |
| Reranking | Yes | `/reranking` endpoint with `/v1/rerank` aliases; `--reranking` dedicated server mode (server README). |
| Structured outputs / JSON schema | Yes | Grammar/JSON-schema constrained generation documented for completion endpoints (server README, `json_schema` / `grammar` parameters). |
| Speculative decoding | Yes | Speculative decoding options in the server README (`--model-draft`, draft-model options). |

### DQ-2 Traits

| Trait | Classification | Evidence |
|---|---|---|
| Local execution | Yes — self-hosted binary; README positions it across "a wide range of hardware, locally or in the cloud" (https://github.com/ggml-org/llama.cpp README, fetched 2026-11-05). Execution is local/self-hosted; no vendor-hosted service is offered by the project itself. |
| Remote / hosted execution | Self-hosted remote serving only (the server is the hosted surface); no first-party cloud → hybrid/vendor-hosted: **not applicable / not documented**. |
| Single-node | Yes — single server process, single or multi-GPU. |
| Multi-GPU within a node | Yes — `--split-mode {none,layer,row,tensor}` and `--tensor-split` (server README, options). |
| Distributed / multi-node | Yes, via **RPC**: `--rpc SERVERS` connects the server to one or more llama.cpp RPC backends, enabling model execution across multiple machines (server README options; the standalone RPC documentation `docs/rpc.md` exists in the repository but was not fetchable this session — 404 on the raw path — so exact multi-node semantics are cited from the server README flag documentation). |
| Mesh-capable | Not documented in primary sources → UNKNOWN. |
| Training capable | No training capability documented → not supported per primary sources. |
| Fine-tuning capable | Partial — LoRA **serving** only: `--lora` loading, hot-swap via `/lora-adapters` endpoint (server README, endpoints + options). Actual fine-tuning/training of adapters: not a llama.cpp server capability per primary sources → UNKNOWN whether any fine-tuning tooling exists in the repo (not verified this session). |

### DQ-3 Protocols

| Protocol surface | Detail | Evidence |
|---|---|---|
| Native HTTP API | `/completion`, `/embedding`, `/reranking` (+ `/v1/rerank` aliases), `/tokenize`, `/detokenize`, `/apply-template`, `/infill`, `/props`, `/slots`, `/metrics`, `/lora-adapters`, `/health`, `/tts`, slot save/restore endpoints (server README, "Endpoints" section, https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md). |
| OpenAI-compatible API | `/v1/completions`, `/v1/chat/completions`, `/v1/embeddings`, `/v1/responses`, `/v1/models` (server README, OpenAI-compatible endpoints table). |
| Anthropic-compatible API | `/v1/messages` and `/v1/messages/count_tokens` (server README, endpoints list). |
| WebSocket | `/v1/realtime` — OpenAI-compatible realtime transcription/conversation over WebSocket (server README, endpoints list). |
| Auth | `--api-key` / `--api-key-file`; SSL options (`--ssl-cert-file`, `--ssl-key-file`) (server README, options). No auth by default: UNKNOWN default posture (not explicitly captured this session). |
| Router / multi-model mode | Router mode (`--models-dir`) serves multiple models from one server process (server README, router section). |
| gRPC | None documented → not documented. |
| TypeSafe decision API | A `/v1/systemone` decision API surface is referenced in the server README as captured this session (TypeSafe `/v1/systemone`); exact contract: UNKNOWN (page/section not re-verified post-compaction). |

**Protocol–capability mismatches (server README):**
- `/v1/embeddings` **requires pooling ≠ none**; raw (unpooled) embeddings are reachable only through the non-OpenAI `/embedding` endpoint with `--pooling none` — a capability present in the native protocol but deliberately unreachable via the OpenAI-compatible route.
- Multimodal inputs (vision/audio/video) are flagged **experimental** — the OpenAI-compatible chat route carries them, but with an explicit stability caveat.
- `/v1/responses` exists, but its full parameter parity with OpenAI's Responses API is not asserted anywhere in the README → parity UNKNOWN.

### DQ-4 Resources

| Resource | Controllability | Evidence (all server README unless noted) |
|---|---|---|
| Context window | `--ctx-size` (server context); `--fit` auto-sizes context to available memory at startup. |
| Concurrency | `--parallel N` (number of slots / concurrent sequences); continuous batching toggle (`--cont-batching` / `--no-cont-batching`); `--threads`, `--threads-batch`. |
| Batching granularity | `--batch`, `--ubatch` (logical/physical batch sizes). |
| KV cache | `--kv-cache-type` (KV cache quantisation, e.g. f16/f16, q8_0, q4_0 variants), `--flash-attn` toggle, `--cache-reuse`. |
| RAM / VRAM | `--n-gpu-layers` (layer offload count), `--n-cpu-moe`, memory diagnostics via `/props` and startup logs. |
| Hardware / backends | Backend matrix in main README: CUDA, HIP (ROCm), Metal, Vulkan, SYCL, CPU, plus others (https://github.com/ggml-org/llama.cpp README, backends section). |
| Inference topology | `--split-mode {none,layer,row,tensor}` (tensor-parallel-style split across GPUs), `--tensor-split` (per-GPU weight ratios), `--rpc SERVERS` (remote backends), NUMA options (`--numa`). |
| Weight quantisation | Model files are GGUF with quantisation levels documented in the README/model docs range of 1.5–8 bit formats (main README, quantisation formats). |
| Throughput / latency | Speculative decoding (`--model-draft` etc.); `/metrics` Prometheus endpoint for operational measurement; slot-level visibility via `/slots`. Characteristic throughput/latency numbers: not published in primary docs → UNKNOWN. |

### DQ-5 Embeddings

| Aspect | Finding | Evidence |
|---|---|---|
| Supported | Yes — a dedicated server mode (`--embeddings`) and dedicated endpoints. |
| Endpoints | Native `/embedding` (raw, pooling-agnostic) and OpenAI-compatible `/v1/embeddings` (server README, endpoints). |
| Pooling | `--pooling {none,mean,cls,last,rank}` — selectable pooling strategies; `rank` pairs with the reranking capability (server README options). |
| Normalisation | `--embd-normalize` controls output vector normalisation (server README options). `/v1/embeddings` outputs **Euclidean-normalised** embeddings; requires pooling ≠ none (server README, embeddings endpoint notes). |
| First-class vs bolt-on | Treated as a distinct server capability with its own mode and flags — i.e. first-class within the server, but requiring the server to be started in a mode that enables it (`--embeddings` / `--reranking`). |
| Multimodal embeddings | Documented as supported (experimental multimodal section, server README). |
| Model families | Any GGUF embedding-capable model; specific model-family list not published in the server README → UNKNOWN. |

### Sources & Access Notes

- https://github.com/ggml-org/llama.cpp (main README) — fetched 2026-11-05 (pre-compaction).
- https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md — fetched 2026-11-05 (pre-compaction); this is the primary source for nearly all server DQ-1–DQ-5 claims above.
- https://github.com/ggml-org/llama.cpp/raw/master/docs/rpc.md — **404 via fetch this session**; RPC multi-node semantics therefore cited only from the `--rpc` flag documentation in the server README. Exact RPC protocol/topology detail: UNKNOWN.
- Access notes: GitHub raw/blob fetches succeeded for the README set earlier in the session; `docs/multimodal.md` and `docs/function-calling.md` were not fetched — their contents are therefore UNKNOWN beyond what the server README states.

### Observations

- llama.cpp exposes the **broadest protocol surface** of the three providers: native + OpenAI-compatible + Anthropic-compatible + WebSocket realtime + TTS + reranking under one server binary.
- Capabilities are heavily gated by **server startup flags** (`--jinja`, `--embeddings`, `--pooling`, `--mmproj`), meaning protocol availability and capability activation are coupled at process start, not per-request.
- The OpenAI-compatible `/v1/embeddings` route is deliberately narrower than the native `/embedding` route (pooling constraint) — a clean example of protocol–capability separation.
- Distributed inference exists (`--rpc`, `--split-mode`) but is documented at the flag level; operational guidance for multi-node deployments is thin in the primary sources.
- Reranking is a documented capability that neither Ollama nor (in the reviewed surfaces) vLLM exposes equivalently, making llama.cpp the only one of the three with a first-class rerank protocol surface.

---

## vLLM

### DQ-1 Capabilities

| Capability | Supported? | Evidence |
|---|---|---|
| Text generation | Yes | `/v1/completions`, `/v1/chat/completions`, `/v1/responses` endpoints (https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/, page dated 2026-11-04, fetched 2026-11-05). |
| Chat | Yes | `/v1/chat/completions` plus a batch variant `/v1/chat/completions/batch` (same source). |
| Completion (raw) | Yes | `/v1/completions` — with the documented restriction that **suffix is NOT supported** (same source). |
| Tool calling / function calling | Yes | Documented per-model; `tool_choice="auto"` usage shown; `parallel_tool_calls` has vLLM-specific semantics (https://docs.vllm.ai/en/latest/features/reasoning_outputs/, "Tool Calling" section, dated 2026-11-04; https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/ for `parallel_tool_calls` note). Full tool-calling feature page not fetched this session → per-model matrix detail UNKNOWN. |
| Streaming | Yes | Streaming shown throughout (reasoning delta chunks, https://docs.vllm.ai/en/latest/features/reasoning_outputs/, "Streaming chat completions"). |
| Reasoning / thinking modes | Yes — extensive | `--reasoning-parser` per-model parser table (DeepSeek R1, Qwen3, GLM-4.5, Granite, Gemma 4, MiniMax-M2, …); `reasoning` response field (renamed from `reasoning_content`); `thinking_token_budget` sampling parameter with `--reasoning-config` boundary strings; `--reasoning-effort-map`; `--default-chat-template-kwargs`; `include_reasoning=false` suppression; automatic `enable_thinking` injection via `reasoning_effort` (https://docs.vllm.ai/en/latest/features/reasoning_outputs/, all sections, dated 2026-11-04). |
| Structured outputs | Yes | `structured_outputs` extra parameter on the OpenAI-compatible server (https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/, extra-parameters section); per-parser structured-output support matrix in the reasoning table (reasoning_outputs page). |
| Vision / image input | Yes | Multimodal models listed among supported architectures ("multimodal models" on the docs homepage, https://docs.vllm.ai/en/latest/, fetched 2026-11-05); dedicated multimodal-inputs feature page exists in the docs nav but was not fetched → per-modality detail UNKNOWN. |
| Audio in | Yes (ASR serving) | `/v1/audio/transcriptions` and `/v1/audio/translations` endpoints (openai_compatible_server page) — i.e. speech-to-text serving. |
| Audio out | No evidence found in reviewed pages → UNKNOWN / not documented. |
| Multimodal input (general) | Yes (model-dependent) | Homepage lists multimodal model support (https://docs.vllm.ai/en/latest/). |
| Embeddings | Yes | See DQ-5. |
| Training / RLHF | Yes — documented capability | Docs nav contains a training section (RLHF, TRL, async RL workflows) (https://docs.vllm.ai/en/latest/, homepage nav, fetched 2026-11-05). Section contents not fetched → detail UNKNOWN. |

### DQ-2 Traits

| Trait | Classification | Evidence |
|---|---|---|
| Local / self-hosted execution | Yes — `vllm serve` / `LLM` class; no vendor-hosted inference service is offered (https://docs.vllm.ai/en/latest/serving/parallelism_scaling/, deployment instructions, dated 2026-10-15). |
| Hybrid / vendor-hosted | Not applicable — self-hosted; deployment on cloud *hardware* is described (containers/K8s) but hosting is operator-managed (parallelism_scaling page). |
| Single-node | Yes — single-node multi-GPU with tensor parallelism (`--tensor-parallel-size 4` on one node) (parallelism_scaling page, "Single-node deployment"). |
| Distributed / multi-node | **Yes — the most complete of the three.** Tensor + pipeline parallelism across nodes (`tensor_parallel_size` × `pipeline_parallel_size`); Ray or native `multiprocessing` distributed executor backends (`--distributed-executor-backend`, `--nnodes`, `--node-rank`, `--master-addr`); data-parallel + expert-parallel strategies for MoE models; disaggregated prefill/decode/encode serving (homepage + parallelism_scaling page, "Multi-node deployment", "Distributed serving of Mixture of Experts models"). Additional parallelism dimensions (DP/EP/CP) named on the homepage (https://docs.vllm.ai/en/latest/). |
| Mesh-capable | Not documented in primary sources → UNKNOWN. |
| Training capable | Yes — training/RLHF docs section exists (homepage nav; contents unverified → detail UNKNOWN). |
| Fine-tuning capable | Training section implies post-training workflows (RLHF/TRL); direct fine-tuning support detail: UNKNOWN (section not fetched this session). |

### DQ-3 Protocols

| Protocol surface | Detail | Evidence |
|---|---|---|
| OpenAI-compatible server (primary) | Endpoints: `/v1/completions` (suffix not supported), `/v1/chat/completions` (+ `/batch`), `/v1/responses` (+ `/v1/responses/{id}`, `/cancel`), `/v1/embeddings` (embedding models only), `/v1/audio/transcriptions`, `/v1/audio/translations`; render endpoints `/v1/chat/completions/render`, `/v1/responses/render` (https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/, dated 2026-11-04). `/v1/models` reachable via the OpenAI client (`client.models.list()`) against the `/v1` base (https://docs.vllm.ai/en/latest/features/reasoning_outputs/, Quickstart). |
| Anthropic Messages API | Documented on the homepage: "OpenAI-compatible API server, plus Anthropic Messages API and gRPC support" (https://docs.vllm.ai/en/latest/); `/v1/messages` referenced as a reasoning-capable endpoint (reasoning_outputs page, "Limitations": reasoning available on `/v1/chat/completions`, `/v1/messages` and `/v1/responses`). |
| gRPC | Supported per homepage statement (https://docs.vllm.ai/en/latest/). Endpoint detail: UNKNOWN (gRPC docs page not fetched). |
| Offline/in-process API | Python `LLM` class (`llm.generate`, `llm.chat`) as a first-party alternative to the HTTP server (parallelism_scaling page example; reasoning_outputs page, "Offline Inference"). |
| Extra (non-OpenAI) parameters | `structured_outputs`, `priority`, `cache_salt`, `kv_transfer_params`, `thinking_token_budget`, `prompt_embeds`, `include_reasoning`, `chat_template_kwargs` via `extra_body` (openai_compatible_server extra-parameters section; reasoning_outputs page). |
| Auth | `--api-key` / `VLLM_API_KEY` env var — **but only the `/v1`, `/v2` and `/inference` prefixes are protected; the `/invocations` prefix is unauthenticated** (explicit security note in the server docs, openai_compatible_server page). |

**Protocol–capability mismatches:**
- `/v1/completions` present but **`suffix` unsupported** (openai_compatible_server page).
- `/v1/chat/completions`: `user` field is **ignored**; `parallel_tool_calls` has non-OpenAI semantics (same source).
- `/v1/embeddings` **restricted to embedding (pooling) models only** — generative models cannot serve embeddings through it (same source).
- `/v1/responses` is fuller than Ollama's (supports `previous_response_id`-style statefulness via the `{id}`/`cancel` routes — statefulness inferred from the presence of per-response retrieval and cancel endpoints; explicit `previous_response_id` support: UNKNOWN).
- Auth gap: `--api-key` does not cover `/invocations` (same source, security note).

### DQ-4 Resources

| Resource | Controllability | Evidence |
|---|---|---|
| Context window | Bounded by the model config's `max_model_len` (`ModelConfig.max_model_len`); startup logs report `GPU KV cache size` and derived `Maximum concurrency for N tokens per request` (https://docs.vllm.ai/en/latest/serving/parallelism_scaling/, "After you provision sufficient resources…"). Per-request override flag (`--max-model-len`): **UNVERIFIED-FROM-MEMORY** — not captured in a fetched page this session. |
| Concurrency | KV-cache-derived concurrency estimate at startup; engine-level `--max-num-seqs`: **UNVERIFIED-FROM-MEMORY** (not in fetched pages). Continuous batching, chunked prefill, prefix caching documented as engine features (https://docs.vllm.ai/en/latest/, homepage, fetched 2026-11-05). |
| Throughput characteristics | Engine features aimed at throughput: PagedAttention, continuous batching, chunked prefill, prefix caching, speculative decoding, disaggregated prefill/decode (homepage). Published benchmark numbers: not in fetched primary pages → UNKNOWN. |
| Latency characteristics | Disaggregated prefill/decode/encode is documented as a latency-oriented deployment pattern (homepage); no latency figures in fetched pages → UNKNOWN. |
| RAM / VRAM | KV cache sizing is automatic and logged; adding GPUs/nodes until the model fits is the documented scaling path (parallelism_scaling page). |
| Hardware requirements | Broad matrix: NVIDIA, AMD, x86/ARM/PPC CPUs, plus accelerator plugins (TPU, Gaudi, Spyre, Ascend, etc.) (homepage, "hardware" section). |
| Inference topology | `--tensor-parallel-size`, `--pipeline-parallel-size`, `--distributed-executor-backend {mp,ray}`, `--nnodes`, `--node-rank`, `--master-addr`, `--headless`; uneven-GPU-split guidance (use PP when TP doesn't divide); NVLink-dependent guidance (prefer PP on non-NVLink GPUs like L40S); GPUDirect RDMA / InfiniBand tuning; DP+EP for MoE (parallelism_scaling page). |
| Quantisation | FP8, MXFP4, GGUF, GPTQ, AWQ and others listed on the homepage (https://docs.vllm.ai/en/latest/, quantisation section). |
| Network security (distributed) | Multi-node traffic over `VLLM_HOST_IP` network is **unencrypted** and exploitable if exposed — explicit warning (parallelism_scaling page, "Network security"). |

### DQ-5 Embeddings

| Aspect | Finding | Evidence |
|---|---|---|
| Supported | Yes — but as a **distinct model class**: "pooling models". vLLM classifies models into generative vs pooling architectures; embedding/retrieval models (E5-Mistral, GTE, ColBERT) are listed on the homepage (https://docs.vllm.ai/en/latest/, "200+ model architectures" including embedding/retrieval models). |
| Endpoint | `/v1/embeddings` — restricted to embedding models only (openai_compatible_server page). |
| First-class vs bolt-on | First-class platform capability (dedicated model class + dedicated endpoint), but **per-deployment exclusive**: a server started with a generative model does not serve `/v1/embeddings`, and vice versa. This is a stronger separation than Ollama (any Ollama model can be an embedding model by name) — classification inference from the endpoint restriction + model-class split. |
| Pooling / dimension / truncate specifics | Pooling strategy options (last/mean/cls etc.) are documented under the pooling-models model docs in the docs nav; **not fetched this session → specific pooling controls and truncation parameters UNKNOWN**. ColBERT support implies multi-vector/late-interaction retrieval models are in scope (homepage model list). |

### Sources & Access Notes

- https://docs.vllm.ai/en/latest/ — homepage (fetched 2026-11-05): parallelism dimensions, engine features, quantisation, hardware matrix, model architectures, training nav, protocol statement ("OpenAI-compatible API server, plus Anthropic Messages API and gRPC support").
- https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/ — endpoint reference (page dated 2026-11-04; fetched 2026-11-05).
- https://docs.vllm.ai/en/latest/serving/parallelism_scaling/ — TP/PP/multi-node (page dated 2026-10-15; fetched 2026-11-05).
- https://docs.vllm.ai/en/latest/features/reasoning_outputs/ — reasoning (page dated 2026-11-04; fetched 2026-11-05).
- Access notes: `docs.vllm.ai` is a live "latest developer preview" documentation site with per-page timestamps — citations above carry the page dates. Known-bad URLs avoided this session: `/en/latest/serving/llm_api_server.html` (404) and the old `serving/openai_compatible_server` path (redirects). Pages identified but NOT fetched (contents UNKNOWN): `features/tool_calling/`, `features/multimodal_inputs/`, pooling-models docs (embedding pooling controls), training section pages, gRPC docs, `--max-model-len` / `--max-num-seqs` CLI reference.

### Observations

- vLLM is the only one of the three with **documented multi-node distributed inference as a supported deployment mode** (TP×PP, Ray/multiprocessing, MoE DP/EP, disaggregated serving) — and the only one documenting a training/RLHF surface.
- Protocol breadth is high (OpenAI-compatible + Anthropic Messages + gRPC + offline Python API), but the OpenAI-compatible surface carries documented parameter deviations (`suffix`, `user`, `parallel_tool_calls`).
- The embeddings posture is model-class-gated: embedding capability is platform-first-class but deployment-exclusive per server instance.
- The Anthropic Messages surface is confirmed to exist and to carry reasoning output, but its full endpoint parity is not documented in the reviewed pages → UNKNOWN.
- Auth is opt-in and partially scoped (`--api-key` covers `/v1`, `/v2`, `/inference` only), and multi-node internal traffic is documented as unencrypted — both are documented security-relevant properties of the protocol surface.

---

## Cross-provider summary table (neutral, evidence-based)

| Dimension | Ollama | llama.cpp | vLLM |
|---|---|---|---|
| Native API | `/api/*` (generate, chat, embed, model mgmt) | `/completion`, `/embedding`, `/reranking`, `/tokenize`, `/tts`, slot mgmt, metrics | (Python `LLM` offline API; HTTP server is OpenAI-shaped) |
| OpenAI-compatible | Yes, documented **subset** with named gaps | Yes, broad (`/v1/completions|chat/completions|embeddings|responses|models`) | Yes, with documented parameter deviations |
| Anthropic-compatible | Yes (subset; detail UNKNOWN) | Yes (`/v1/messages`, `count_tokens`) | Yes (`/v1/messages`; parity UNKNOWN) |
| WebSocket / realtime | Not documented | `/v1/realtime` (WebSocket) | Not documented |
| gRPC | Not documented | Not documented | Documented (detail UNKNOWN) |
| Reasoning output | `think` field + `/api/show` | `--reasoning-format`, `reasoning_effort`, `reasoning-budget` | Parser table + `thinking_token_budget` + `--reasoning-effort-map` |
| Audio in/out | In: transcriptions/translations; Out: TTS (`/v1/audio/speech`) | In: `input_audio` (experimental); Out: `/tts` | In: transcriptions/translations; Out: not documented |
| Embeddings | Native `/api/embed` first-class, batch, L2-normalised | First-class with `--pooling {none,mean,cls,last,rank}` + normalise control | First-class as separate pooling model class; `/v1/embeddings` model-gated |
| Reranking | Not documented | Yes (`/reranking`, `--reranking`) | Not documented (retrieval model architectures named, endpoint UNKNOWN) |
| Multi-node distributed | Not documented (UNKNOWN) | Yes via `--rpc` (+ `--split-mode`) | Yes, richest (TP×PP, Ray/mp, DP/EP/CP MoE, disaggregated) |
| Training / fine-tuning | Not documented (UNKNOWN) | LoRA serving only (hot-swap `/lora-adapters`) | Training/RLHF docs section exists (detail UNKNOWN) |
| Auth | None locally; Bearer for cloud | `--api-key`/`--api-key-file`, SSL | `--api-key`, partial prefix coverage (`/invocations` unauthenticated) |

## Remaining UNKNOWNs (rollup)

- Ollama: multi-node/distributed inference (not documented), fine-tuning capability, Anthropic-compat endpoint gaps, supported embedding model families, native-API audio-in endpoints.
- llama.cpp: RPC multi-node semantics beyond the flag documentation (`docs/rpc.md` unfetchable), `/v1/systemone` decision API contract, default auth posture, embedding model families, `/v1/responses` OpenAI parity.
- vLLM: pooling-model controls (pooling/truncate/dimensions), tool-calling per-model matrix, multimodal-inputs detail, training-section contents, gRPC endpoint detail, `--max-model-len`/`--max-num-seqs` flags (UNVERIFIED-FROM-MEMORY), Anthropic `/v1/messages` parity, audio output.

*End of Part A. Part B (hosted/commercial providers, if any) is out of scope for this file.*