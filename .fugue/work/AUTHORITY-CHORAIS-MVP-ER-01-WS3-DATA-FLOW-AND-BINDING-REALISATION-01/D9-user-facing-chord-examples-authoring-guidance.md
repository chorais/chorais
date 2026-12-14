# D9 — User-Facing Chord Examples and Authoring Guidance

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D9 (§13) — satisfies the §10 mandatory design gate (at least three complete Chord examples + authoring guidance)
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** Design input — proposed reference syntax NOT authorised
**Consumes:** D1 (audit + gap register), D2 (five-root value/scope model, R1–R8), D3 (options; Alternative posture), D4 (C-8a resolution contract, diagnostics, provenance)
**Design-only.** This document contains zero implementation. Nothing here is authorised: the five-root vocabulary (`inputs.` / `stages.` / `joins.` / `memory.` / `error.`) is an ST-10 Authority determination (D2 §4, D3 §4, D4 §6).

---

## 0. Labels used in this document

- **Verified** — form exists in the current grammar and is exercised by repo fixtures/probes; citation given as `file:line`.
- **Interpretation** — an honest reading of verified machinery; carries no authority.
- **Proposed** — the D2/D4-proposed binding vocabulary and resolution behaviour. **Not valid Chord today. Not authorised.**

> **Standing label on every example below:** *Proposed binding forms — pending Authority ratification of the five-root vocabulary (ST-10); structural syntax shown is verified against the current grammar.*

What is real today (D1 §1): the `${...}`/`{{...}}` markers lower to `InterpolationIR` but are **never resolved on the scena pathway** (C-8a, D4 §1); an unresolved token currently reaches the tool as literal `${...}` text. The examples below describe the behaviour **after** the D4 contract is realised — they are design targets, not today's behaviour.

## 1. Syntax verification record

Every structural element used in the examples was re-verified against the grammar (`chord/grammar/Chord.g4`) and repo fixtures before writing.

| Form | Status | Evidence |
|---|---|---|
| `stage X : tool { tool greet(value: "...", provider_id: "probe@0.1.0") ; goto Y }` | **Verified** | `Chord.g4:449-459` (`scenaStageDecl`, `scenaTypeAnchor` incl. `tool`), `:541-552` (`scenaInvocationStmt`/args), `:554-556` (`goto`); executed end-to-end in WS1: `.fugue/work/...WS1-EXECUTION-IMPLEMENTATION-01/probe_phase4_canonical.py:70-76` |
| `stage Fan > parallel { goto Alt }` | **Verified** | `tests/fixtures/concurrency/aggregate_strategy_all.chord:24`; `Chord.g4:473-475` |
| `stage Join > aggregate timeout 1s partial strategy quorum_2 { goto Report }` | **Verified — ORDER CORRECTED** | `tests/fixtures/concurrency/aggregate_strategy_timeout.chord:26` and its header comment `:1-6` (timeout precedes strategy; reverse order is a parse error, golden-tested at `tests/golden/errors/aggregate_strategy_before_timeout.chord`); `Chord.g4:510-512`, `:477-485` |
| `stage J > wait FanA timeout 500ms continue { tool ObserveJoin }` | **Verified** | `tests/fixtures/concurrency/wait_timeout.chord:24-26`; `Chord.g4:502-504`; multi-target form `wait FanA, FanD` `:26-29`, `wait_join.chord:21-23` |
| `stage End {}` | **Verified** | `aggregate_strategy_timeout.chord:27` (many fixtures) |
| `entry_stage: Fan` (unquoted identifier) | **Verified** | `aggregate_strategy_timeout.chord:28`; `Chord.g4:641-643` (`ENTRY_STAGE COLON IDENTIFIER`) |
| Full scaffolding: `profile` / `assembly` / `chorus` / `run { chorus: ... }` | **Verified** | `tests/fixtures/concurrency/wait_join.chord:1-25` |
| Tool row `tool delayed_echo(identifier: "A", delay: 0.6, provider_id: "probe@0.1.0")` | **Verified** | `tests/unit/test_ws4_probe_conformance.py:120-125` (`decho` helper); argument contract `distributions/chorais-probe/src/chorais_probe/operations.py:95-123` (`identifier` string, `delay` number bounded [0, 10]) |
| Three delayed_echo rows as join participants (Level-I) in `stage Fan : tool > parallel strategy <s>` | **Verified** | `tests/unit/test_aggregate_strategy.py:166-174` (`_probe_level1_scenario`), timing proof `:790-800`; D16 residual record `.fugue/work/...RC-FCP-1.../D16-AUTHORITY-COMPLETION-RECOMMENDATION.md:51-58` |
| `${...}` reference marker inside a tool argument value | **Verified** (marker syntax) | `tests/fixtures/chorus/full.chord:67` uses `${input.query}` — note the *legacy assembly-scope* vocabulary is singular `input.`; D2 *proposes* `inputs.` as the author-facing root (D2 §1 Input row) |
| Filter chain `${ref \| lower}` / `${"a,b" \| split(",") \| join("-")}` | **Verified** (documented canonical form) | `docs/design/chord/interpolation.md:10-16`; filter inventory `docs/design/chord/filters.md:8-20` |
| `stage Recall : memory { ... }` stage anchor + kind-`memory` rows | **Verified** (parse/build only) | `Chord.g4:453-459` (`MEMORY` anchor); kind admission `chord/ir/builder.py:1359-1373` (`kind in {tool, persona, cluster, memory, custom}`); **never dispatched** — D1 GAP-A9 (`stage_executor.py:193-215` has no branch) |
| Scena `memory { scope: "session" ... }` block | **Verified** (parse) — carriage is a recorded gap | `tests/fixtures/chorus/full.chord:33-37`; D1 MEM-L1 (block silently discarded at materialisation); D7 owns the memory-surface design |

**Correction made vs the previously verified forms:** one. The previously recorded aggregate form `stage Join > aggregate strategy quorum_2 timeout 1s partial { goto Report }` has the clauses in the **wrong order** — the grammar fixes `timeoutClause` before `scenaStrategyQualifier` (`Chord.g4:510-512`), and `aggregate_strategy_timeout.chord:1-6` records the reverse order as a parse error. Correct form: `> aggregate timeout 1s partial strategy quorum_2`. All other previously verified forms re-verified unchanged.

---

**Reading the examples against the commission's probe scenarios (§8).** The three examples are deliberately shaped as the authoring counterparts of the WS-3 proving scenarios, so D10 can adopt them near-verbatim as Chord-authored acceptance compositions: Example A covers SP-A1 (input supplies `greet`'s argument) and SP-A2 (a `greet` result consumed by a later `greet`), with SP-A3 (invalid reference) and SP-A4 (literal preservation) expressed through Example A's walkthrough's missing-value and literal rules; Example B covers SP-B1..B5 — the A/B/C delay profile (0.6s/0.2s/0.4s, `test_aggregate_strategy.py:128-132`), the quorum_2/any strategy selection, late-result exclusion, and the result-to-tool hand-off via `Report`; Example C corresponds to the memory-retrieval family whose acceptance shape is owned by D7. The probe operation vocabulary is fixed to the four existing operations (`system_name`, `greet`, `read_fixture`, `delayed_echo` — `operations.py:40-46`); the examples use only `greet` and `delayed_echo`, so no System Probe extension is implied by any example (SP-X1..X4 remain unauthorised candidates, commission §9).

## 2. Example A — Input → tool → output

```chord
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > OperatorGreeting@1.0.0 {
  run {
    chorus: MainSuite@1.0
  }
  stage Greet : tool {
    tool greet(value: "${inputs.operator_name}", provider_id: "probe@0.1.0")
    goto Echo
  }
  stage Echo : tool {
    tool greet(value: "${stages.Greet.greet.value}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
  entry_stage: Greet
}
```

*Proposed binding forms — pending Authority ratification of the five-root vocabulary (ST-10); structural syntax shown is verified against the current grammar.*

### Walkthrough (ordinary language)

- **Which values exist.** Three: the composition input `operator_name` (supplied by the host when the composition begins — the hosted input channel; today the host `query` kwarg is dropped, GAP-A10, `run_chord.py:618-625`); the result of the first `greet` invocation; the result of the second.
- **Where they are available.** The input is available for the whole execution, read-only (D2 Input row). A stage's tool output becomes available from stage completion onward, for the rest of the execution (D2 Stage-output row).
- **How they are referenced.** Always with the root named: `${inputs.operator_name}` for the input; `${stages.Greet.greet.value}` for the first stage's `greet` tool result — stage, then tool id, then the value path (D2: tool outputs are addressed through their stage). Tool outputs are keyed by tool id inside the stage's outputs (`stage_executor.py:456-458`); a scalar tool result is value-wrapped (`{"value": ...}`, D2 R7 / B-G-7), hence the `.value` path segment.
- **When they are resolved.** At runtime, at **invocation-argument assembly** — before the dependent tool row dispatches (D4 §2.2). Nothing is resolved at parse time; the reference lowers to a binding spec consumed by the existing resolver. So the second stage's argument is assembled only after `Greet` completes — sequencing and resolution are the same mechanism.
- **What happens when they are missing.** Loud, before the dependent tool runs (D4 §2.3): if the host supplied no `operator_name`, the `Greet` stage fails with `binding.reference.unresolved_path` (root known, path missing) naming root, path, stage, and tool. If an author typo'd the root (`${inputz.operator_name}`), the failure is `binding.reference.unknown_root`. The token is **never** carried to the subprocess as literal text (superseding today's C-8a silent serialisation, D4 §2.5).
- **What happens when multiple values share a name.** Both stages invoke a tool with the same id (`greet`). No collision: the stage name is part of the path — `stages.Greet.greet` vs `stages.Echo.greet` are different references. There is no unqualified lookup that could silently pick one (D2 R2); writing an unqualified bare name is simply not part of the model (C8B-11 posture: ambiguity is an explicit error by construction, D4 §2.3 "cannot arise").

## 3. Example B — Parallel participants → join → downstream tool

```chord
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > DelayedEchoRace@1.0.0 {
  run {
    chorus: MainSuite@1.0
  }
  stage Race : tool > parallel timeout 1s partial strategy quorum_2 {
    tool delayed_echo(identifier: "A", delay: 0.6, provider_id: "probe@0.1.0")
    tool delayed_echo(identifier: "B", delay: 0.2, provider_id: "probe@0.1.0")
    tool delayed_echo(identifier: "C", delay: 0.4, provider_id: "probe@0.1.0")
    goto Report
  }
  stage Report : tool {
    tool greet(value: "${joins.Race.winner.value}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
  entry_stage: Race
}
```

*Proposed binding forms — pending Authority ratification of the five-root vocabulary (ST-10); structural syntax shown is verified against the current grammar.*

**Design posture (recorded):** Alternative 2 — the join produces a **result** that downstream stages consume. No tool rows are authored inside a join-locus body (R-9: the runtime refuses invocations on non-tool stages, `runtime.stage.invocations_unexecuted`; the aggregate-locus probe proves a post-join `: tool` stage executes rows only after a valid join decision, `test_aggregate_strategy.py:135-163`).

**Two verified participant surfaces (Interpretation, D16 residual `:51-58`):**

- **Level-I (shown above):** the three `delayed_echo` rows **are** the join participants (merge-ordered keys `tool:delayed_echo#0`, `tool:delayed_echo#1`, `tool:delayed_echo#2`); real subprocess durations (0.6s / 0.2s / 0.4s) differentiate completion order, so `quorum_2` selects the first two completions — here B (0.2s) and C (0.4s); the winner for `first`-style decisions is B. Timing-proven: `test_aggregate_strategy.py:790-800, 812-840`.
- **Level-S (marker participants + aggregate locus):** three `> parallel {}` marker stages chained by `goto` defer into the ambient buffer and drain at a separate `stage JoinResults > aggregate timeout 1s partial strategy quorum_2 { goto Report }` locus (verified shape: `aggregate_strategy_timeout.chord:24-26`, `test_aggregate_strategy.py:108-116`). Marker participants carry no tool work by construction — tool rows in a `> parallel` body become a Level-B block, not participants (`_extract_parallel_qualifier`).

### Walkthrough (ordinary language)

- **Which values exist.** Three participant results (each `delayed_echo` echoes its identifier back — `operations.py:199-204`), the join decision (which participants were selected, in what order, who won), and the join-selected result consumed downstream.
- **Where they are available.** Participant outputs become available from join flush onward (D2 Participant-output row). The join-selected population is available from the join decision onward (D2 Join-result row). Values from participants excluded by the strategy (here, the late A) are **never exposed** — a late result cannot alter the completed binding (commission R-4; non-merged outputs are dropped, C-8b in D1 §3).
- **How they are referenced (Proposed).** `${joins.Race.winner.value}` — the selected participant's result, consumed by the `Report` stage. All-participant access uses `${joins.Race.participants.<key>.*}`, where `<key>` is the runtime's own merge-ordered participant identity carried verbatim (`stage:<stage_id>` for Level-S markers, `tool:<target>#<index>` for Level-I rows — D2 §3 row 3, D5). **Interpretation/carry-over caveat:** those keys contain `:` and `#`; how such characters carriage inside a dotted reference path is an open D5 design point, flagged here rather than silently assumed.
- **When they are resolved.** Same rule as Example A — at invocation-argument assembly of the consuming stage (`Report`), which cannot begin until the join decision completes (D4 §2.2). The join boundary is therefore also the resolution boundary.
- **What happens when they are missing.** If the join itself fails (timeout with `freeze`, refused strategy, empty participant set — the C-7a refusal precedents, D1 §4.4), the join exposes results only as attribution and downstream consumption fails loudly before `greet` runs: `binding.reference.unresolved_path` with producing-origin evidence (D4 §3: `producing-origin-known yes/no`). A quorum that cannot be met within `1s` under `partial` yields a partial population — references to *excluded* participants fail loudly rather than returning empties (D5 eligibility; D4 §2.3).
- **What happens when multiple values share a name.** All three participants produce the *same* field (the echoed identifier, value-wrapped as `value`). Coexistence is by construction: the participant key is part of the path (`participants.tool:delayed_echo#0` vs `#1` vs `#2`), so identical field names never collide (D2 §3 row 3; C8B-11). Selecting one without naming its participant is not an available operation (D2 R2).

## 4. Example C — Memory retrieval → interpolator → tool

```chord
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > TopicGreeting@1.0.0 {
  run {
    chorus: MainSuite@1.0
  }
  memory {
    scope: "session"
  }
  stage Recall : memory {
    memory_read(scope: "session", key: "operator_topic")
    goto Use
  }
  stage Use : tool {
    tool greet(value: "${memory.session.operator_topic | trim | upper}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
  entry_stage: Recall
}
```

*Proposed binding forms — pending Authority ratification of the five-root vocabulary (ST-10); structural syntax shown is verified against the current grammar.*

**Honest boundaries for this example (Interpretation):**

- The structural skeleton is verified: `stage Recall : memory` (`Chord.g4:453-459`) and a kind-`memory` invocation row parse and build today (`builder.py:1359-1373`) but are **never dispatched** (D1 GAP-A9 — no runtime branch exists). The *op vocabulary* (`memory_read` with scope/key arguments) is **Proposed**; D7 owns the memory binding-op authoring contract and the two-family admission rules (D1 §4.1: Family A execution memory vs Family B durable memory).
- The scena `memory { scope: ... }` block parses but its carriage to the runtime is itself a recorded gap (D1 MEM-L1); it is shown because an author would reasonably declare the scope, and D7 owns making that declaration meaningful.
- The filter chain `| trim | upper` uses the documented canonical interpolation form (`interpolation.md:14-16`; built-ins `filters.md:8-20`). Filters ride **on top of** reference resolution — they transform the resolved value; they are not a second value system (D2 Interpolated-value row). D6 owns the interpolator consumption design.

### Walkthrough (ordinary language)

- **Which values exist.** The memory value `operator_topic` in the `session` scope (produced by the governed `memory_read` operation, or previously persisted); the transformed value produced by the filter chain; the tool result.
- **Where they are available.** The memory value is available where the governing operation admits it — memory operations are governed per-op (`memory_governance.py:61-127`), and durable crossings go through the MemoryBoundary only (D2 Memory row; C §1). The transformed value has exactly the availability of its underlying reference.
- **How they are referenced.** `${memory.session.operator_topic}` — root, scope, key (D2 Memory row). The filter chain `${... | trim | upper}` is applied left-to-right and deterministically (`interpolation.md:8`) over the **resolved** value: trim whitespace, then upper-case, then the result becomes the tool argument.
- **When they are resolved.** At invocation-argument assembly of `Use` (D4 §2.2) — the same timing as every other reference, satisfying R1: memory consumes the one binding model, not a side channel. The chain evaluates after the underlying reference resolves, before the tool dispatches.
- **What happens when they are missing.** If the scope or key does not exist, the failure is loud before `greet` runs: `binding.reference.unresolved_path` naming root `memory`, the scope/key path, and the consuming stage (D4 §3). Unauthorised storage or retrieval is a governed refusal, attributed per the existing memory-governance evidence pattern (D2 Memory row; MEM-06). The chain never receives an empty value to silently transform — an unresolved reference is never demoted to a literal (D4 §2.3, §2.5(1)).
- **What happens when multiple values share a name.** Memory keys live only under the `memory.` root with an explicit scope segment, so a memory key named identically to an input or stage output cannot be confused with it — the root is always written (D2 R2). Within memory, the scope segment disambiguates; cross-family confusion (execution memory vs durable memory) is prevented by separate admission contracts, not by naming tricks (D1 §4.1, R-8).

---

## 5. The eight mandatory usability questions (commission §10)

| # | Question | Answer | Basis |
|---|---|---|---|
| 1 | Can an author understand a reference without inspecting Python runtime code? | **Yes (Proposed model).** A reference is `root.path` where the root *is* the scope statement: `inputs.` = whole-run, `stages.` = from stage completion, `joins.` = from join decision, `memory.` = governed op. The cheat-sheet (§6) is the whole vocabulary — there is no hidden environment (D2 R2, R4). | D2 §3 rows 1–2; R2/R4 |
| 2 | Can a developer identify available values at a given stage? | **Yes (Proposed).** The kinds of values are enumerable from the root vocabulary alone; the *instances* (stage ids, participant keys, memory keys) are all named in the composition text itself. What an author cannot yet enumerate is the field shape of a tool's output — that is producer-documented shape (`canonical_payload`), an authoring-tool concern out of WS-3 scope (D2 §3 row 4). | D2 §3; R7 |
| 3 | Can a value's origin be inspected? | **Yes — by the D4 §4 provenance surface**, not by reading code: every resolved binding records `{source_root, path, origin: {kind, producer_id}, resolved_type, consuming_stage}`. Event-vocabulary extension required (frozen today, B-G-5; XM8 cost recorded in D12). | D4 §4; R5 |
| 4 | Are references stable under stage renaming? | **Honestly weak for inline qualified references** (D3 §3: Option A rates "weak") — renaming `Greet` to `Greeting` changes every `stages.Greet...` path text. The recorded remedy is D3's phase-2 declared-bindings layer (Option B/C), which maps one local name to exactly one qualified source at a single declaration point. Phase 1 deliberately ships without it (D3 §4). | D3 §3–§4 |
| 5 | Can two participant outputs with the same field name coexist? | **Yes.** Participant identity is part of the reference path (`participants.<key>`), carried verbatim from the runtime's merge-ordered keys (D2 §3 row 3). Identical field names across participants never collide; no unqualified lookup exists that could conflate them (C8B-11 posture). | D2 §3; R2 |
| 6 | Can the author distinguish a selected join result from all participant results? | **Yes (Proposed).** Two distinct sub-paths under the join root: `winner.*` / `selected` for the join-selected population vs `participants.<key>.*` for individual participant outputs. Excluded/late participants appear in neither (attribution only, D5 eligibility). | D2 Join-result row |
| 7 | Are missing-value diagnostics actionable? | **Yes (Proposed).** Two named, attributable codes emitted *before* the dependent execution: `binding.reference.unknown_root` (metadata: root, path, stage_id, tool/target) and `binding.reference.unresolved_path` (adds producing-origin-known yes/no). Each names exactly what to fix. | D4 §3 |
| 8 | Can the same binding model be used by tools, interpolators and memory? | **Yes — this is R1, not an aspiration:** all three consume the one resolution contract (D4 §2.2 lowers every reference to a binding spec for the existing resolver); the three examples above deliberately reuse the identical reference form and the identical missing-value behaviour. | D2 R1; D4 §2.2 |

The §10 hardness rule is respected: the model's comprehension cost is one root table plus one loudness rule; anything an author cannot predict from the composition text (output field shapes) is explicitly declared out of scope rather than silently surprising.

## 6. Authoring guidance — how data flows (author cheat-sheet)

**The five roots (Proposed, ST-10 pending).** Every reference starts with one of exactly five roots. The root tells you *what the value is*, *when it exists*, and *what happens if it is missing* — nothing else in the language carries hidden values.

| Root | What lives there | Available | Missing → |
|---|---|---|---|
| `inputs.` | Values supplied when the composition begins | Whole execution, read-only | Loud: `binding.reference.unresolved_path` |
| `stages.` | Results of earlier stages and their tools (`stages.<stage>.<tool>.value` for a scalar tool result) | From stage completion onward | Loud, same diagnostic |
| `joins.` | Join decisions: `winner.*` / `selected` (the chosen population), `participants.<key>.*` (per participant) | From join decision onward | Loud; excluded participants are never exposed |
| `memory.` | Governed memory values (`memory.<scope>.<key>`) | Per governed operation | Loud, or attributed governed refusal |
| `error.` | Failure-path values on the error root (reserved; per-value contract lands with D5/D7 disposition) | Failure contexts | Loud |

**Scope, in one breath.** A value exists from the moment its producer finishes (stage completes / join decides / memory op returns / composition begins) and stays readable for the rest of the execution. Nothing is visible before its producer finishes; nothing disappears mid-execution; locals are stage-internal execution detail and are *not* author-addressable (D2 R4 — cross-stage flow goes through stage outputs or memory, never through locals).

**Loudness, in one breath.** If a reference cannot resolve, the dependent step does not run: you get `binding.reference.unknown_root` (you misspelled a root) or `binding.reference.unresolved_path` (the root is right, the value isn't there — check the path and whether the producing stage/join actually completed). A reference never silently becomes an empty string or literal text (D4 §2.3). Optional absence is not a default; where it is ever offered it will be an explicit, separately authorised contract (D4 §6.4).

**Types, in one breath.** The resolved value keeps its type end-to-end (C8A-05). Scalar tool/memory results arrive value-wrapped — a plain string `hello` is addressed as `...value` (D2 R7). Filters (`| lower`, `| split(",")`, ...) transform the resolved value left-to-right and never rescue a missing one.

**What you never write (author-facing guarantees, R2/R3/R4).**
- You never write a `stage:` prefix — the runtime's internal key dialects are mapped by the contract layer, not exposed.
- You never write unqualified bare names hoping the runtime "finds" a value — the root is always named, which is precisely why name collisions cannot happen.
- You never write locals (`decision`, `incoming_error`, invoked-argument scratch) — they are not a surface.
- You never put tool rows inside an aggregate/join-locus body — joins produce results; downstream `: tool` stages consume them (Alternative 2 posture; R-9).

**The life of a value (one line).** authored `${root.path | filters}` → lowered to a binding spec → resolved at invocation-argument assembly → typed value consumed → provenance recorded (root, path, origin, consumer) for inspection and replay.

## 7. Boundary and authority asks surfaced by this deliverable

*(labelled interpretation)* Writing these examples surfaced exactly one structural correction (aggregate clause order, §1) and three design carry-overs that the downstream contracts must own rather than this document assuming:

1. **D5** must fix (a) how the runtime's participant keys (`stage:<id>`, `tool:<target>#<index>` — containing `:`/`#`) carriage inside dotted reference paths, and (b) the exact join-result payload shape behind `winner.*` / `participants.*`.
2. **D7** must fix the memory binding-op authoring surface (Example C's `memory_read` form is a placeholder for that decision) and the carriage of the scena `memory {}` block (MEM-L1).
3. **D6** must fix filter-chain evaluation timing relative to D4 §2.2 resolution (the examples assume: resolve, then filter, then carriage).

No grammar change is exercised by any example (all class A per D1 §5). No implementation is authorised or proposed. The five-root vocabulary and every `${inputs.|stages.|joins.|memory.}` form in this document await the ST-10 Authority determination.
