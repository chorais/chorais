# ** Execution Envelope Contract (EE‑1.0) **  
### *Replay‑safe. Provenance‑complete. Audit‑ready.*

**File:** `docs/design/cognition/execution-envelope-contract.md`  
**Version:** `1.0`  
**Status:** Final (Locked)

---

# 1. Purpose

EE‑1.0 defines the **Execution Envelope**, a governance‑level wrapper that captures:

- replay lineage  
- execution provenance  
- node identity  
- pipeline stage metadata  
- audit‑safe execution context  
- stable identifiers for cross‑system correlation  

The Execution Envelope is **not** part of the cognitive output.  
It is a **runtime provenance wrapper** that sits *outside* the CRC‑1.0 envelope.

EE‑1.0 is used for:

- deterministic replay  
- audit trails  
- cross‑provider equivalence testing  
- pipeline debugging  
- governance compliance  
- distributed execution tracing  

---

# 2. Relationship to Other Contracts

| Layer | Contract | Purpose |
|-------|----------|---------|
| **CEIT‑1.8** | CRC‑logical | Deterministic cognitive core |
| **CEIT‑1.9** | CRC‑1.0 | Full cognitive response with runtime metadata |
| **CEIT‑1.10** | EE‑1.0 | Provenance + replay envelope |

EE‑1.0 **wraps** the CRC‑1.0 envelope:

```
ExecutionEnvelope {
    replay_metadata: {...}
    execution_context: {...}
    crc: <full CRC‑1.0 object>
}
```

---

# 3. EE‑1.0 Schema

```json
{
  "version": "1.0",

  "replay_metadata": {
    "replay_id": "string",
    "parent_replay_id": "string or null",
    "session_id": "string",
    "sequence_number": 0,
    "crc_trace_hash": "string",
    "crc_timestamp": "string",
    "replay_timestamp": "string"
  },

  "execution_context": {
    "node_id": "string",
    "pipeline_stage": "string",
    "runtime_environment": "string",
    "executor_version": "string",
    "invocation_id": "string",
    "latency_ms_total": 0,
    "latency_breakdown": {
      "provider": 0,
      "tools": 0,
      "postprocessing": 0
    }
  },

  "crc": {}
}
```

---

# 4. Field Definitions

## 4.1 Top‑Level

### `version`  
The version of the Execution Envelope Contract.  
Always `"1.0"`.

---

## 4.2 replay_metadata

### `replay_id`  
A globally unique identifier for this replay instance.

### `parent_replay_id`  
If this replay is derived from another replay, this field contains the parent ID.  
Otherwise `null`.

### `session_id`  
A stable identifier for the user session or conversation.

### `sequence_number`  
Monotonically increasing integer representing the nth message in the session.

### `crc_trace_hash`  
The `metadata.trace_hash` from the CRC‑1.0 envelope.

### `crc_timestamp`  
The `metadata.timestamp` from the CRC‑1.0 envelope.

### `replay_timestamp`  
A real timestamp (UTC, ISO‑8601, second precision) marking when the replay envelope was created.

---

## 4.3 execution_context

### `node_id`  
Identifier of the node/machine/agent that executed the wrapper.

### `pipeline_stage`  
The pipeline stage that produced this envelope (e.g., `"ceit-1.10"`).

### `runtime_environment`  
A string describing the execution environment (e.g., `"local"`, `"cloud"`, `"cluster"`).

### `executor_version`  
Version of the executor or runtime responsible for producing the envelope.

### `invocation_id`  
A unique identifier for the invocation that produced the CRC‑1.0 envelope.

### `latency_ms_total`  
Total end‑to‑end latency for the entire pipeline.

### `latency_breakdown`  
A structured breakdown of latency:

- `provider` — provider/model execution time  
- `tools` — tool invocation time  
- `postprocessing` — time spent in CEIT‑1.8/1.9/1.10  

---

## 4.4 crc

The **full CRC‑1.0 envelope** produced by CEIT‑1.9.

This field MUST contain the entire CRC‑1.0 object without modification.

---

# 5. Determinism Rules

EE‑1.0 is **not deterministic**.

Replay envelopes are expected to vary across runs because:

- `replay_timestamp` changes  
- `replay_id` changes  
- `invocation_id` changes  
- latency values change  
- node identity may change  

However:

### ✔ The `crc` field MUST remain byte‑for‑byte identical  
if the CRC‑1.0 envelope is unchanged.

### ✔ The `crc_trace_hash` MUST match the CRC‑1.0 metadata hash.

---

# 6. Omission Rules

EE‑1.0 has **no optional fields**.  
All fields MUST be present.

If a field is unknown, it MUST be set to:

- empty string (`""`)  
- zero (`0`)  
- or `null` (for parent_replay_id only)

---

# 7. Canonical Ordering

The envelope MUST appear in this exact order:

1. version  
2. replay_metadata  
3. execution_context  
4. crc  

---

# 8. Usage

EE‑1.0 is used for:

- replay validation  
- audit trails  
- distributed tracing  
- pipeline debugging  
- governance compliance  
- cross‑provider equivalence testing  

It is **not** returned to end‑users.  
It is stored internally in the Fugue/Chorais execution ledger.

---

# 9. Example (Illustrative Only)

```json
{
  "version": "1.0",
  "replay_metadata": {
    "replay_id": "replay-123",
    "parent_replay_id": null,
    "session_id": "session-abc",
    "sequence_number": 4,
    "crc_trace_hash": "sha256:deadbeef...",
    "crc_timestamp": "2026-06-09T14:52:00Z",
    "replay_timestamp": "2026-06-09T14:52:01Z"
  },
  "execution_context": {
    "node_id": "node-7",
    "pipeline_stage": "ceit-1.10",
    "runtime_environment": "local",
    "executor_version": "1.0.0",
    "invocation_id": "inv-999",
    "latency_ms_total": 312,
    "latency_breakdown": {
      "provider": 200,
      "tools": 50,
      "postprocessing": 62
    }
  },
  "crc": { ... full CRC‑1.0 envelope ... }
}
```
