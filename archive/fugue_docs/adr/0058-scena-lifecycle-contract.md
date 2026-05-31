# **ADR‑0058: Scena Lifecycle Contract**  
**Status:** Accepted

---

## **Context**

A *scena* represents a **fully replayable, immutable instruction set** describing a single execution of an assembly. Unlike providers, personas, or pipes—which are long‑lived configuration assets—scenas are **high‑cardinality runtime artifacts**. They must:

- be uniquely identifiable,  
- be immutable once created,  
- support replay and audit,  
- support lifecycle transitions,  
- support tiered storage (memory, disk, archive),  
- avoid overwriting previous runs,  
- integrate with governance, security, and precedence evaluators.

The existing registry model assumes relatively small, stable sets of entries. Scenas break that assumption. Therefore, we need a **formal lifecycle contract** that defines identity, storage, transitions, and retention.

---

## **Decision**

### **1. Identity Model**

A scena is keyed by a **globally unique run identifier**:

```
run_id: UUIDv4 (or equivalent)
```

Scenas **must not** be keyed by assembly name alone. Running the same assembly twice **must produce two distinct scenas in the registry**, even if the only difference is the run_id. No scena may overwrite another.

Each scena must include:

- `run_id`  
- `assembly_id`  
- `parameters_hash`  
- `created_at`  
- `owner`  
- `version` (schema version)

These fields are immutable.

---

### **2. Lifecycle States**

A scena moves through the following states:

- **PENDING** — created but not started  
- **ACTIVE** — running or resumable  
- **FAILED** — ended with error  
- **GREEN_END** — ended cleanly (success, no change, no work needed)  
- **ARCHIVED** — removed from hot registry, retained in cold storage  
- **PURGED** — irreversibly deleted (policy‑gated)

State is stored in:

```
metadata_extensions["scena_lifecycle_contract"]
```

---

### **3. Storage Tiers**

Scenas are stored across three tiers:

- **HOT** — in‑memory, fast lookup  
- **WARM** — disk/object store with optional memory cache  
- **COLD** — long‑term archive (compliance, audit, replay)

Each scena carries:

```
storage_tier: HOT | WARM | COLD
```

ScenaRegistry only holds **HOT** scenas as live `RegistryEntry` objects.

---

### **4. Allowed Transitions**

All transitions are **one‑way**, except explicit replay promotion.

```
NEW → PENDING
PENDING → ACTIVE
ACTIVE → GREEN_END
ACTIVE → FAILED
GREEN_END → ARCHIVED
FAILED → ARCHIVED
ARCHIVED → PURGED (policy‑gated)
ARCHIVED → ACTIVE (promotion for replay)
```

Promotion does **not** mutate the original scena; replay creates a **new scena** with a new run_id.

---

### **5. Retention Policies**

Retention is configurable. Defaults:

- **ACTIVE** scenas remain HOT until terminal.  
- **GREEN_END** scenas:
  - remain HOT briefly (inspection window),  
  - then move to WARM, then COLD.  
- **FAILED** scenas:
  - remain HOT longer (debug window),  
  - then move to WARM, then COLD.  
- **ARCHIVED** scenas:
  - never automatically promoted,  
  - may be purged only under explicit retention policy.

Retention policies are part of workspace or global governance configuration.

---

### **6. Governance & Security Integration**

Lifecycle state and storage tier are **governance‑visible**. Policies may enforce:

- minimum retention periods,  
- restrictions on purging,  
- posture‑based replay rules,  
- workspace‑scoped scena visibility,  
- trust boundaries for replay.

Security evaluator must enforce:

- scena immutability,  
- disallowing replay in disallowed postures,  
- preventing cross‑workspace scena access unless permitted.

---

### **7. Registry Integration**

ScenaRegistry must:

- store HOT scenas as `RegistryEntry` objects,  
- expose:
  - `get_scena(run_id)`  
  - `archive_scena(run_id)`  
  - `purge_scena(run_id)`  
  - `promote_scena(run_id)`  
- integrate with:
  - precedence evaluator,  
  - governance evaluator,  
  - security evaluator,  
  - replay sealing,  
  - diagnostics.

WARM/COLD scenas are stored in backing storage and materialized on demand.

---

## **Consequences**

### **Positive**

- Scenas become fully replayable, immutable, auditable assets.  
- No accidental overwrites of previous runs.  
- Tiered storage prevents memory blow‑up.  
- Governance and security can reason about scena lifecycle.  
- Replay sealing becomes deterministic and stable.  
- Precedence and federation can treat scenas as first‑class citizens.

### **Negative / Trade‑offs**

- ScenaRegistry becomes more complex than other registries.  
- Requires background processes or explicit calls for archival/purging.  
- Requires backing storage for WARM/COLD tiers.  
- Replay promotion must be carefully governed.

---

## **Notes**

This ADR is referenced by:

- **X.8.1.K — ScenaRegistry Canonicalization**  
- **X.8.2–X.8.7 evaluators**  
- **Replay sealing and golden regeneration**  
- **Distributed Engine scena routing (future)**
