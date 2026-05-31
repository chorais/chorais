# **Tools Pack v1 — Design Document**

`docs/design/capabilities/tools/tools-pack-v1.md`

---

## **1. Purpose**

Tools Pack v1 defines the **non‑deterministic, external‑capability layer** of the Chorais runtime.

Where pipes and chains provide deterministic, replay‑safe transformations, **tools provide real‑world actions**, including:

- system‑level operations

- application integrations

- AI model calls

- retrieval and RAG operations

- orchestration primitives

- provider‑backed external capabilities

Tools Pack v1 establishes:

- the **tool execution contract**

- the **tool metadata schema**

- the **provider binding contract**

- the **intrinsic vs provider‑backed tool taxonomy**

- scena → tool → provider invocation semantics

- replay metadata requirements

- governance boundaries

This pack is the foundation for all real‑world utility in Chorais.

---

## **1.1 Implementation Docs & Examples**

Authoritative implementation-aligned documentation for Tools Pack v1 now lives under:

- `docs/tools/overview.md`

Runnable examples now live under:

- `examples/tools/`

Recommended entry points:

- `docs/tools/overview.md`
- `docs/tools/tool-invoker.md`
- `docs/tools/provider-binding-v1.md`
- `docs/tools/replay-sealing.md`

---

## **2. Scope**

Tools Pack v1 includes:

### **2.1 Intrinsic Tools (no provider required)**

Tools that run locally and do not depend on external systems:

- file_search

- file_read

- file_write

- json_validate

- csv_parse

- pdf_extract

- docx_extract

- environment_query

- process_info

- sleep

- retry

- rate_limit

These tools are nondeterministic but self‑contained.

---

### **2.2 Provider‑Backed Tools (hot‑swappable)**

Tools that delegate execution to a provider:

- llm_generate

- llm_chat

- embed

- retrieve

- hybrid_search

- rerank

- vector_store_query

- vector_store_upsert

- image_generate

- audio_transcribe

- http_fetch

- calendar_create_event

- slack_post_message

- github_issue_create

These tools are configured via the **chord file** and support backend swapping without scena changes.

---

### **2.3 RAG Tools (subset of provider‑backed tools)**

RAG is not a separate pack; it is a **tool family**:

- retrieve

- embed

- chunk

- hybrid_search

- rerank

These tools rely on embedding providers, vector DB providers, or hybrid search providers.

---

## **3. Execution Model**

The canonical execution flow is:

```
scena → tool_invoker → tool → provider → external system
```

Tools define **what** to do.

Providers define **how** to do it.

The chord file defines **which provider** a tool uses.

Intrinsic tools skip the provider step.

---

## **4. Determinism and Replay**

Tools are nondeterministic by nature, but the following must be deterministic:

- tool identity

- provider identity

- tool metadata schema

- provider binding

- replay metadata structure

- scena invocation semantics

Replay sealing records:

- tool_name

- provider_name (if any)

- provider_version

- tool_input

- tool_output (opaque)

- tool_error (if any)

Tools do **not** participate in protected_core identity hashing.

---

## **5. Governance Boundaries**

Tools:

- are **not** protected_core

- may be nondeterministic

- may have side effects

- may call external systems

- must follow the tool execution contract

- must use the provider binding contract

- must not modify protected_core artefacts

- must not bypass scena governance

Providers:

- must declare capabilities

- must expose deterministic metadata

- must not impersonate protected_core

- must not override pipe/chain semantics

---

## **6. Required Design Documents**

Tools Pack v1 consists of the following design artefacts:

1. **intrinsic-tools.md**

2. **provider-backed-tools.md**

3. **tool-metadata-schema.md**

4. **tool-execution-contract.md**

5. **tool-governance-contract.md**

6. **provider-binding-contract.md**

Each document defines a specific part of the capability layer.

---

## **7. Out of Scope for v1**

The following are explicitly excluded from Tools Pack v1:

- tool sandboxing

- tool permissioning

- tool rate‑limiting policies

- provider federation

- provider failover

- provider auto‑selection

- tool‑level caching

- tool‑level batching

- tool‑level parallelism

These may appear in Tools Pack v2.

---

## **8. Integration Points**

Tools Pack v1 integrates with:

- scena_executor

- tool_invoker

- provider registry

- provider metadata

- replay sealing

- scena metadata

- chord configuration

Tools do **not** integrate with:

- pipes

- chains

- optimizer

- protected_core

This separation preserves determinism in the substrate.

---

## **9. Beta Value**

Tools Pack v1 unlocks:

- real‑world scenas

- LLM‑powered workflows

- RAG pipelines

- system automation

- application integrations

- hybrid AI + deterministic execution

This is the first tranche that makes Chorais *useful* outside the deterministic substrate.
