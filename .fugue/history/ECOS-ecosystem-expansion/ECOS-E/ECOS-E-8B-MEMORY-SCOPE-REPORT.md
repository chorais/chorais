# ECOS-E-8B — Memory Scope Report

**Work Unit:** ECOS-E:8B — Memory Scope & Segmentation
**Assessment Areas:** B-1 Execution Scope, B-2 Scena Scope, B-4 Global Memory
**Hypotheses Evaluated:** H-1, H-4
**Tranche:** ECOS-E
**Classification:** Assessment — evidence only
**Authority:** figurativelycthulhu (closure reserved)

Consumed inputs: Memory Object Model v1; E:8A validation report, reference
provider matrix, object-model coverage report, three provider blueprints;
FC-001/003A/003B/004/004B; AE-7; INV-8B-1 (companion report).

---

## Observed Baseline (Current Reality)

Memory resolution binds to a **declaration**, not to an execution:

- Persona/scena memory runtime: `memory_declarations` → provider + config
  (FC-003B consumption pathway). Every execution resolving the same
  declaration receives the same substrate view.
- `MemoryEntry` carries `id, text, source, timestamp, metadata` — **no
  execution, scena, or namespace identity field**.
- Execution identity exists in the runtime (`ExecutionContext.request_id`,
  unique per execution) but never reaches a memory write (INV-8B-1).

Net: memory is currently **deployment-scoped and execution-unscoped**.

## B-1 — Execution Scope

**Can execution A see execution B?**
Probe-evidenced: **YES** — on all three validated substrates. Two backend
instances over the same SQLite db file / Redis prefix / Qdrant collection
fully share writes (`TestPB1CrossExecutionVisibility`, 12/12 probe suite).

**Should execution A see execution B?**
The commission requires evaluation, not assumption. Evidence:

- *Against default visibility:* the overwrite risk below; the AE-6 baseline
  (Space = Provider Declaration) does not imply execution-level sharing;
  deterministic replay semantics favour isolation-by-default.
- *For a shared default:* sharing-by-declaration is already the platform's
  natural composition unit (see Shared Memory Assessment); introducing
  execution isolation would not require architecture change (entry
  `metadata` is the natural carrier), but it would change current behaviour.

**What happens when the same scena runs twice?**
Probe-evidenced: with deterministic entry ids (the natural authoring style,
e.g. `scena-summary-latest`), the second execution **overwrites** the first
execution's entry on the shared substrate (`TestPB2CrossExecutionOverwrite`).
The first execution's memory view mutates retroactively.

**Can execution memory overwrite unrelated execution memory?**
**YES** — demonstrated on SQLite and Redis. This is the commission's
central isolation concern, confirmed real. No mechanism currently
distinguishes an intended overwrite (same logical run continued) from an
unintended cross-execution mutation.

### H-1 Verdict — "Execution memory should be isolated"

**EVIDENCE-SUPPORTED.** The probe suite demonstrates that execution memory
is *not* isolated today and that the resulting cross-execution overwrite is
reproducible. Isolation-by-default is a defensible target model; the
assessment does not prescribe it (no governance authority under E:8B), but
records that:

- the identity to scope by already exists (`request_id`);
- the carrier already exists (entry `metadata`);
- the mechanism would not require backend signature changes;
- whether isolation should be default or opt-in is a governance decision
  reserved to authority / successor stages.

## B-2 — Scena Scope

**Is memory naturally associated with executions or scenas?**
Observed: with **neither**. Memory associates with the *declaration*.
Multiple executions of the same scena share the declaration's substrate
view; the scena itself is not a namespace boundary.

**Should multiple executions of a scena share memory?**
Evidence-based considerations:

- Sharing supports accumulation semantics across runs (memory as
  persona/scena experience — consistent with the writeback model's
  rolling/persistent modes).
- Isolation supports determinism and replay: P-B2 shows same-scena reruns
  mutate prior runs' entries.
- Notably, `PersonaRuntimeContext.correlation_id` is **deterministic**
  (uuid5 of persona + governance profile + payload + memory handles), so it
  cannot serve as a per-run namespace on its own — identical runs collide
  by design. `trace_id` adds a build counter; `ExecutionContext.request_id`
  (uuid4) is the only strictly execution-unique identity in the persona
  surface.

**What ownership model best preserves determinism?**
Determinism is preserved when memory identity is explicit and stable:
either execution-scoped writes (request_id-keyed) with explicit promotion
into shared scopes, or scena-scoped namespaces with declared, versioned
ids. The implicit "same declaration = same memory" model preserves neither,
as P-B2 demonstrates.

## B-4 — Global Memory

**Should globally-visible memory exist?**
No global memory surface exists in either memory family today:

- Persona/scena family: visibility = declaration scope (whatever the
  substrate namespace is configured to).
- Stage-executor family: fixed scope vocabulary `short_term, long_term,
  persona, session` — the `persona` scope is the nearest analogue to
  "global within a persona", and `long_term` to "global within a
  deployment", but these are *retention/lifetime* semantics, not globality.

**What belongs there / does not belong there?**
De-facto, the most-shared surfaces today are: a Redis instance's shared
prefix (P-B5: any execution resolving the declaration sees everything) and
a persona/long_term stage scope. Nothing marks these as "intended global"
versus "accidentally shared" — the distinction the global-memory concept
would formalise.

### H-4 Verdict — "Global memory spaces are a valid memory model concept"

**EVIDENCE-SUPPORTED AS A VALID CONCEPT; NOT YET A DISTINGUISHED SURFACE.**
The mechanics for global visibility already exist (shared declarations,
P-B5) and the stage-executor surface already demonstrates declared,
lifetime-bounded shared scopes. What does not exist is any *declared
distinction* between globally-intended memory and coincidentally-shared
memory. A global surface, if adopted, should be a declared scope with
explicit visibility semantics — consistent with the namespace report's
candidate hierarchy.

## Acceptance Matrix Coverage (Scope)

| ID | Requirement | Status |
|---|---|---|
| SCP-1 | Execution scope assessed | ✅ P-B1/P-B2 probes; not isolated; overwrite risk real |
| SCP-2 | Scena scope assessed | ✅ Not a boundary; determinism considerations recorded |
| SCP-3 | Shared scope assessed | ✅ See Shared Memory Assessment (companion) |
| SCP-4 | Global scope assessed | ✅ No distinguished global surface; mechanics exist |
| SCP-5 | Ownership boundaries documented | ✅ See Topology Recommendations (companion) |

## Evidence

- Probe suite: `tests/unit/test_ecose8b_memory_scope_probes.py` — 12/12 pass
  (`tests/results/ECOS/ECOS-E/ECOS-E-8B-memory-scope-probes.log` + junit xml)
- INV-8B-1 static trace (companion report)
- E:8A provider blueprints (substrate namespace semantics)

**Contract state unchanged:** no implementation authority exercised; no
runtime, ADR, Chord, manifest, or scenario modifications; closure and
disposition remain authority acts awaiting the Authority.
