# ECOS-E:8E — Payload Shape Alignment Report

Tranche: ECOS-E:8E — Area E8E-3 (Payload Shape Repair) — REP-2
Status: Advisory — awaiting authority closure
Normative authority: ADR-0107/0109/0110/0111; ADR-0113 Principles 8/10

## 1. The divergence (evidence)

Two record shapes coexist today and never meet:

- **Family A buffer shape (dict):** `{"persona": "<name>@<version>",
  "timestamp": "<iso8601>", "value": "<text>", "mode": "<mode>"}`
  produced at `chorais/memory/runtime.py` L133–137 and stored in
  `ExecutionContext.memory_state["entries"]` (context.py L475, L717).
- **Provider canonical shape:** `MemoryEntry` — `id`, `text`, `source`,
  `timestamp`, `embedding?`, `metadata` (`chorais/memory/models.py`
  L158–176), equality/hash keyed solely on `id` (L196–202).
- A third, vestigial shape exists: `MemoryWriteEntry` (`text` + `metadata`
  only, models.py L291–309) is defined but consumed by no pipeline.

Additional shape noise: `MemoryRuntime._to_entry_for_write` synthesises
`id=f"{namespace}:{key}"` with metadata `{namespace, key}`
(`memory_runtime.py` L426–443); the (wiring-unused) FAISS backend
reconstructs entries with `id=f"{namespace}:{key}"`, `source="faiss_vector"`
(`backends/faiss_vector_memory.py` L28–56).

## 2. Determinations

**Canonical record shape (REP-2):** `MemoryEntry` is the single canonical
provider-side record shape. It is already the protocol type
(`backend.py` L96–158), the pipeline type, and the storage type of four of
five backends. `MemoryWriteEntry` is dispositioned **vestigial — retire or
explicitly reserve** (recommendation: retire; it adds a shape without a
consumer).

**Where translation occurs:** exclusively in the Memory Boundary
(`translate_in` / `translate_out`). The boundary is the only code permitted
to convert between the Family A buffer dict and `MemoryEntry` (C-3; ADR-0110
Translation duty). Providers never see dicts; Family A never sees
`MemoryEntry` internals.

**Translation map (translate_in — payload dict → MemoryEntry):**

| Payload field | MemoryEntry field |
|---|---|
| `value` | `text` |
| `persona` (`name@version`) | `source` (verbatim, preserving attribution) |
| `timestamp` (iso8601) | `timestamp` (parsed to aware datetime) |
| `mode` | `metadata["mode"]` |
| — | `metadata["persona"]` (duplicate of source for filter parity with today's retrieve filters) |
| — | `id` — namespace-scoped: `{space}:{key or derived}` (see Namespace Enforcement Report; aligns with the existing `f"{namespace}:{key}"` conventions in `memory_runtime.py` L426–443) |
| — | identity keys stamped by the boundary (ADR-0111 reserved keys) |

**Translation map (translate_out — MemoryEntry → buffer dict):** inverse of
the above; `text` → `value`, `source` → `persona`, `metadata["mode"]` →
`mode`; identity metadata is preserved as additional dict keys (read-side
consumers may surface it but must not require it).

**How legacy payloads are handled:**
1. `translate_in` accepts both the legacy dict shape and `MemoryEntry`
   (pass-through) — promotion is tolerant at the boundary, strict at the
   provider.
2. Existing persisted records (pre-carriage) lack identity metadata and
   namespace-scoped ids; they remain valid (ADR-0111 backward-compatibility
   rule: absent reserved keys tolerated). No data migration is required;
   restore paths must not assume identity presence.
3. Buffer entries written by the old code remain readable: `translate_out`
   is only needed for boundary-sourced entries; Family A buffer merging
   (the `entries[-max_entries:]` trim, runtime.py L113/L154–155) continues
   to operate on dicts.

## 3. Compliance

- Translation belongs to the boundary (constraint honoured).
- No provider modification: every backend already stores `MemoryEntry`
  faithfully; the dual-store behaviour (entries + kv twins, e.g. SQLite
  `backends/sqlite_memory.py` L66–97) is unchanged by translation.
- Controlled duplication (AP-8) satisfied: the same logical memory exists
  in Family A (dict) and Family B (`MemoryEntry`) shapes, translated — not
  divergent — with attribution carried in both directions.
