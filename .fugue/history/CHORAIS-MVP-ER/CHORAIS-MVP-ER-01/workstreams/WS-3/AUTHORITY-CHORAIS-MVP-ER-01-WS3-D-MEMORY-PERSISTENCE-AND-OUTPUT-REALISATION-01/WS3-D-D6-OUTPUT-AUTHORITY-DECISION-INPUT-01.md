# WS3-D D6 — Composition Output Architecture Decision Input

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
**Per:** §3.3 opening gate, §9.4 output authority gate, §22 deliverable D6
**Authority:** figurativelycthulhu
**Executor:** Zed
**Date:** 2026-12-14
**Status:** DECISION INPUT — NO IMPLEMENTATION UNDER ASSUMED AUTHORITY

---

## 1. The decision required

The Authority must determine **how a Chord composition publishes a deliberately selected canonical output value** (OUT-01..OUT-18, Gate WS3-D5, CLI Gate WS3-D6). All three candidate architectures identified in commission §9.3 require either new Chord syntax or a change to a frozen contract. None may be implemented under assumed authority.

## 2. What already exists (constraints on the choice)

| Existing mechanism | Location | Status |
|---|---|---|
| Terminal-stage `output_bindings` resolution (`literal`, `initial_payload`, `accumulated_outputs`, `memory_*` sources) | `stage_executor.py:1344–1364, 1417–1470` | **LIVE** — the runtime resolution half of declarative output already exists |
| Assembly-scoped Chord `output`/`outputs` syntax, lowered to the above | `Chord.g4:814, 987–989`; `assembly_lowering.py:265–316` | LIVE, but assembly-scoped only; v1 restricted to `<node>.output.response` |
| Composition result object | `RuntimeResult` (`runtime_loop.py:129–143`, built `1482–1512`) | **FROZEN** (`api_freeze_manifest.json:56`); canonical form golden-pinned; evidence digests pin its shape |
| Intrinsic tool executor | `api_freeze_manifest.json:26` | **FROZEN** |
| CLI `run` presentation | `chorais/cli/main.py:1040–1075` | Prints the full canonical RuntimeResult as NatosEnvelope JSON; `text`/`yaml` degrade to the same JSON; curated-output filter point at `1054–1062` |

## 3. Options assessed

### Option A — Standard output tool (intrinsic tool capability publishes the result)

- Touches the **frozen `IntrinsicToolExecutor`** → freeze-governance path.
- The published value would land inside `accumulated_outputs` indistinguishable from execution state → **weakest conformance with principle D-7** (canonical output independent of state).
- Requires no language change; CLI could filter it without shape change.

### Option B — Declarative composition-level output (generalise the existing assembly output lowering)

- Reuses the **existing** `output`/`outputs` grammar tokens and the **existing** terminal `output_bindings` runtime path; the change is scoping (permit output declarations at composition/scena level, not only assemblies).
- Requires **new Chord grammar/AST/IR carriage** for the composition-level construct → trips §20 reservation ("New Chord output syntax"). Note the grammar tokens themselves already exist; the reserved surface is the new scena-level AST/IR node and lowering, not new token syntax.
- No result-shape change (frozen `RuntimeResult` untouched — the resolved value lands in the existing output-bindings channel; CLI curated presentation is a presentation-layer filter).
- **Smallest runtime delta; strongest D-7 conformance; fully consistent with the five-root binding model (D-1) and WS3-A/B/C contracts.**

### Option C — Extend frozen `RuntimeResult` with a canonical output field

- Directly modifies a **frozen contract** plus golden-pinned canonical forms plus evidence-digest corpus → heaviest governance impact.
- Conformance is good (true first-class output), but the cost exceeds B for no authoring benefit: authors still need a way to *declare* what to publish, which lands them back at Option A or B for the declaration mechanism.

## 4. Executor recommendation

**Option B**, on the Authority's own stated preference for "the smallest architecture-conformant approach" (§9.3):

1. It generalises an accepted, live mechanism rather than introducing a competing output architecture (D-8).
2. It keeps the value out of state-dump ambiguity (D-7).
3. It composes with everything WS3-D1–D4 deliver: output sources can be `literal`, `inputs.*`, `stages.*`, `joins.*`, `memory.*` and WS3-C-transformed values with zero additional runtime machinery (the `_resolve_bindings` path already supports these).
4. CLI presentation (human-readable + structured modes, OUT-11/16/17) then becomes a bounded presentation-layer integration at the already-identified filter point (`main.py:1054–1062`) — no envelope or result-shape change.

**Suggested decision scope for the Authority, if Option B is selected:**

- Composition-level `output`/`outputs` declaration permitted at scena level (grammar tokens reused; new scena-level AST/IR node + lowering — the exact reserved surface being authorised).
- Allowed output sources per OUT-01..OUT-06; WS3-C chains apply to output values as to any binding.
- D-2/D-3 preserved: output ≠ memory write; memory write ≠ output.
- CLI: bounded curated presentation of the declared output in addition to (not replacing) the full canonical envelope; structured mode preserves type/structure.
- XM8 ledger rows required for `stage_executor.py` (likely), `chord/parser/ast.py`, `chord/ir/builder.py`, `assembly_lowering.py`-adjacent surfaces, plus generated-parser regen if grammar AST fields change; sanity corpus expected to grow from 124.

## 5. If the Authority prefers no language change

A fallback within existing authority is: **no composition-level declaration**; instead document and evidence the assembly-scoped output mechanism as the MVP output contract (R4 for assemblies), and record composition-level declarative output as a residual concern deferred to declared-binding design phase (alongside RC-WS3A-1). This satisfies D-7/D-8 but leaves OUT-01..OUT-06 unachievable at composition level for the MVP and weakens SP-D1/SP-D2 output publication scenarios; it would likely yield **PASS WITH RESIDUAL CONCERNS** rather than full WS3-D acceptance.

## 6. Decision requested

| Determination | Executor request |
|---|---|
| Selected option | A / B / C (Executor recommends **B**) |
| Language surface | If B: authorise the composition-level output declaration (scena-level AST/IR + lowering, existing tokens reused) |
| CLI scope | Bounded curated presentation + structured mode per §4.4 above |
| Fallback | If no language change authorised: assembly-scoped output as MVP contract + residual concern per §5 |
