# D5 — C-8b Participant and Join-Result Contract

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D5 (§13) — resolves WS3-B (C-8b participant result accessibility)
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** Design input. Gates WS3-B (commission §5.4) and WS3-G4. No implementation authorised.

## 1. The verified C-8b mechanism (why results are unreachable today)

Join-selected participant results are stored and attributed but cannot be named by any Chord construct:

- **Level-S deferred participants** land under `accumulated_outputs["stage:<deferred_stage_id>"]` (`chorais/runtime/runtime_loop.py:1069, 1124-1125`) [B].
- **Level-I participants** land under merged-output participant keys `tool:<target>#<index>` (`stage_executor.py:656-668, 765-780`) [B].
- The join decision carries **`JoinResult.join_evidence`** — statuses, completion/merge order, attribution — riding `stage_end` metadata (`parallel_coordinator.py:1039-1094`) [B].
- **Non-merged outputs (failed/refused/late participants) are dropped, not stored** — verified in the merge path [B]. There is nothing to leak; the contract's job is to make that fact author-visible rather than implicit.
- **Join-locus bodies receive no participant data as inputs** (`runtime_loop.py:364-480`; GAP-A6): wait bodies validate empty scope, aggregate bodies refuse empty scope loudly (C-7a model), and tool rows inside an aggregate body are refused (`runtime.stage.invocations_unexecuted`).
- **Two key dialects bifurcate one store** (B-G-6): bare `stage_<id>` (stage outputs) vs `stage:<id>` (join-qualified), plus `tool:<target>#<index>` participant keys.

So the estate is: attributable, merge-ordered, evidence-backed result storage — with zero authoring surface (C-8b, D1 §3). The contract below names those values through the five-root vocabulary (D2) without exposing the bifurcated dialect (R3).

## 2. Eligibility model (commission §5.2 distinctions)

The `joins.` root exposes **only the join-selected eligible population**, derived from `join_evidence` — never from raw `accumulated_outputs` scanning. This is the load-bearing rule of the contract:

| Population | Author-visible? | How |
|---|---|---|
| All authored participants | Yes | Composition text itself (stages/participants are named in source) |
| Participants actually executed | Yes | `join_evidence` statuses |
| Participants **selected by the join** | Yes — **the only ones exposed as values** | `joins.<id>.participants.*` / `.winner.*` / `.selected` |
| Successful participants | Yes | Subset of selected per strategy |
| Failed / refused participants | **Never as values** | Attribution only, via `join_evidence` (statuses, refusal classification) |
| Abandoned participants (timeout) | **Never as values** | Attribution only |
| Late completions | **Never as values** | Dropped at merge (structural); attribution via `join_evidence` |

A late or excluded participant can never silently contribute: its output is dropped at merge (verified), the binding layer reads only merged/join-qualified keys, and the provenance surface (D4 §4) records the selected population per consumption. **The value boundary and the evidence boundary are the same boundary.** (C8B-06, C8B-12.)

## 3. Proposed reference forms (pending ST-10 root ratification)

```
${joins.<join_stage_id>.winner.*}          # the single selected result (ANY/FIRST semantics)
${joins.<join_stage_id>.selected}          # the selected population (QUORUM/ALL)
${joins.<join_stage_id>.participants.<key>.*}   # one participant's eligible output
```

**Participant key carriage (design determination).** Runtime participant keys are dialect-qualified (`stage:<id>`, `tool:<target>#<index>`). Consistent with R3 (authors never write runtime key dialects), the author-facing participant key is the **bare identity**: the deferred stage id for Level-S (`participants.A`), and `<target>#<index>` for Level-I (`participants.echo#0`) — the `#` suffix retained because repeated invocations of the same target are distinct participants. The verbatim runtime key (`stage:A`, `tool:echo#0`) is preserved unchanged in `join_evidence`, in the binding-provenance record (D4 §4), and in diagnostics; the contract layer performs the mapping exactly as it does for the `stages.` root. Alternative considered and rejected: verbatim keys as address segments — would re-expose the dialect R3 exists to hide and make compositions brittle against a runtime implementation detail.

**Stage-output side.** An aggregate/wait locus is itself a stage; its merged result is addressable as `stages.<join_stage_id>.*` under the normal stage-output contract (D2 row 3). The `joins.` root adds what `stages.` cannot express: participant identity and join-selection semantics.

## 4. Aggregate-body boundary — Alternative 2 adopted (commission §5.3)

**Recommendation (labelled; ratification reserved to the Authority):** the aggregate produces a result object consumed by a **subsequent `: tool` stage**, not direct aggregate-body consumption.

Evidence for the posture:

1. Level-I (`stage X : tool > parallel strategy <s>`) has **no post-join body at all** — the downstream-tool pattern is already the only Level-I shape.
2. Aggregate bodies cannot carry invocations (`runtime.stage.invocations_unexecuted`); the fixture corpus already keeps aggregate bodies goto-only with post-join work in separate `: tool` stages (AB-11 precedent).
3. Direct body consumption would create **asymmetric semantics** between the two join levels for no compensating capability, and would collide with R-9 (execution-model complexity) that the WS3-TRANSITION §7.2 preference explicitly warns against.

Consequence for this contract: aggregate bodies remain goto-only in the WS-3 design; the aggregate's merged result becomes the `stages.<aggregate_id>` / `joins.<aggregate_id>` surface consumed downstream. The WS3-C8B-08 test ("join result passed to tool") is proven through the downstream `: tool` stage, per commission §5.3's own test design.

## 5. Failure and collision semantics

- **Failed join:** a failed join exposes **no result values** — only attribution. A reference into a failed join fails loudly with the join's refusal/attribution evidence attached (`binding.reference.unresolved_path` family, D4 §3, metadata extended with join status).
- **Missing participant result** (authored but not in the selected population): explicit, contract-defined absence — addressing a non-selected participant key fails loudly, naming the participant and the join decision (C8B-07). It is never silently empty.
- **Collision (C8B-11):** two participants producing the same field name cannot collide — participant-qualified access names its participant, and the root is always named (R2). Unqualified ambiguous field access **cannot be expressed** in the proposed vocabulary; if a phase-2 declared-binding layer (D3) is ever added, it must map to exactly one qualified source, preserving this property.
- **Winner selection under ANY/FIRST:** the join decision itself determines which single result `winner` addresses; the choice is recorded in `join_evidence` and therefore replay-stable (C8B-03, C8B-12).

## 6. Provenance and replay (C8B-12)

Every join-result consumption records, via the D4 §4 provenance surface: source root `joins`, join stage id, participant key (bare author form + verbatim runtime key), producing origin (participant stage/tool), the consuming stage and invocation index, and — for `winner`/`selected` — the join decision identity. Because the selected population is derived from `join_evidence` (which is already merge-ordered and attributed), replay reconstructs the identical population deterministically. The `latency_ms` non-deterministic field identified in D8 §-evidence is a delayed_echo result payload concern, not a binding concern; replay comparability rules for payload content follow the existing golden-evidence conventions.

## 7. Acceptance mapping (C8B-01..12)

| Test | Contract element |
|---|---|
| C8B-01 one participant output addressable | §3 participants form; D2 join-result row |
| C8B-02 two distinct participants, identity preserved | §3 bare-identity keys + `#index`; verbatim keys in provenance |
| C8B-03 ANY join, selected result accessible | §3 winner form; §5 winner selection |
| C8B-04 QUORUM join, eligible set accessible | §3 selected form |
| C8B-05 failed participant not silently success | §2 never-as-values; §5 loud |
| C8B-06 late participant cannot alter bindings | §2 drop-at-merge + evidence boundary |
| C8B-07 missing participant result | §5 explicit absence, loud |
| C8B-08 join result passed to tool | §4 Alternative 2 downstream `: tool` stage; C8A-09 carriage (D4) |
| C8B-09 Chord-source end-to-end | SP-B scenarios (D8) through canonical pathway |
| C8B-10 governance | §2 eligibility + R8 boundary governance (D11 GOV-1) |
| C8B-11 same field name, two participants | §5 collision rule |
| C8B-12 replay | §6 provenance + join_evidence derivation |

## 8. Gate and Authority decisions

**Gate WS3-B:** a downstream Chord stage can consume the actual eligible results of a completed join — satisfiable through this contract with **no grammar change** (class A): the `joins.` root lowers to join-qualified binding sources over existing `accumulated_outputs`/`join_evidence` machinery.

**Authority decisions required from this deliverable:**

1. Ratify the `joins.` root vocabulary (ST-10, shared with D4/D2).
2. Ratify the participant bare-identity key carriage (§3) as the author-facing form.
3. Ratify Alternative 2 (§4) as the aggregate-body boundary for WS-3.
4. Note: failed-join evidence exposure granularity (§5) is proposed as attribution-carrying diagnostics; no new event family beyond D4 §4.
