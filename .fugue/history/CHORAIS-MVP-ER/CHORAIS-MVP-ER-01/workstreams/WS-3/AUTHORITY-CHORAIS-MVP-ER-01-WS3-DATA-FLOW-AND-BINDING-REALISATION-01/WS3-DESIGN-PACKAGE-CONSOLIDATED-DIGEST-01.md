# WS-3 Design Package — Consolidated Digest

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-14
**Evidence baseline:** repository HEAD `91f7d8c3`, local-only, no push. No file outside `.fugue/` modified.
**Status:** Consolidated digest of the complete design package (D1–D14, §13) returned for Authority determination under commission §16. Design only — no implementation authority granted or exercised. This digest concatenates; the individual deliverables remain the authoritative records.

---

## Part I — Package inventory

| Artefact | File | Role |
|---|---|---|
| Commission record | `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01.md` | Verbatim authority instrument |
| Investigation A | `investigation-A-chord-side.md` | Chord/compiler half: interpolation, carriage, brace surfaces, grammar magnitudes (GAP-A1..A10) |
| Investigation B | `investigation-B-runtime-side.md` | Runtime half: RuntimeState, resolver, join machinery, provenance (G-1..G-7) |
| Investigation C | `investigation-C-memory-governance.md` | Memory families, ECOS-E record, namespaces, governance, XM8 exposure |
| D1 | `D1-binding-dataflow-architecture-audit.md` | Consolidated audit + unified gap register |
| D2 | `D2-user-facing-value-scope-model.md` | §3 mandatory design gate: value/scope model (five questions, eight categories, R1–R8) |
| D3 | `D3-binding-design-options-decision-matrix.md` | Options A/B/C comparison; hybrid phased recommendation |
| D4 | `D4-c8a-reference-resolution-contract.md` | WS3-A: C-8a resolution contract |
| D5 | `D5-c8b-participant-join-result-contract.md` | WS3-B: C-8b join-result contract |
| D6 | `D6-interpolator-consumption-design.md` | WS3-C: interpolator consumption design |
| D7 | `D7-memory-persistence-integration-design.md` | WS3-D: memory and persistence design |
| D8 | `D8-system-probe-sufficiency-extension-assessment.md` | §8/§9: probe sufficiency + extension assessment |
| D9 | `D9-user-facing-chord-examples-authoring-guidance.md` | §10 mandatory usability gate: three Chord examples + authoring guidance |
| D10 | `D10-end-to-end-acceptance-test-specification.md` | Consolidated acceptance populations + regression gates |
| D11 | `D11-risk-dependency-authority-register.md` | R-1..R-12 dispositioned + obligation register |
| D12 | `D12-interim-xm8-preservation-ledger.md` | Interim XM8 ledger verification + WS-3 cost table |
| D13 | `D13-implementation-sequence-and-commission-boundaries.md` | Four-stage implementation sequence + commission boundaries |
| D14 | `D14-executive-architecture-recommendation.md` | Executive recommendation + §16 statements + decision ledger |
| **This digest** | `WS3-DESIGN-PACKAGE-CONSOLIDATED-DIGEST-01.md` | Single concatenated report |

---

## Part II — The verdict in one page

**Architecture verdict (D1 §5):** *consumers-built, carriers-missing.* Chorais implements all consumer machinery — ten-source binding resolver (`stage_executor.py:1081-1114`), bindings-over-arguments precedence (`:435-437`), structured predicate evaluator, governed memory ops (`:1223-1349`), attributable merge-ordered join-result storage with `join_evidence` (`parallel_coordinator.py:1039-1094`). The binding channel is dead because its sole producer emits `input_bindings: {}` (`assembly_lowering.py:208`); unresolved `${...}` tokens serialise silently to literal text (`chorais/scena/ast.py:57-97`; second surface `chorais/runtime/hydration.py:97-120`). WS-3's problem is **naming and carriage, not capability**.

**Design through-line (D2–D7):** one binding model; five author-facing qualified roots (`inputs.`/`stages.`/`joins.`/`memory.`/`error.`) mapping 1:1 onto verified runtime sources; no implicit unqualified lookup (ambiguity dissolved by construction); loud-by-default resolution with attributable pre-execution failure; join results exposed only from `join_evidence`-derived eligibility; interpolators and memory consuming the same model; no competing resolution system anywhere.

**Language magnitude (D1 §5, D9):** the entire mandatory design is **class A — no grammar, parser, or AST change**. Reference markers already parse as arbitrary dotted paths (`builder.py:2970`). The one syntax correction surfaced during verification: the aggregate qualifier orders `timeout` before `strategy` (grammar `Chord.g4:510-512`; golden-confirmed).

**Recommendation (D14 §2):** **DESIGN ACCEPTABLE WITH CONDITIONS** — complete and gate-satisfying, conditional on the Authority determination ledger (Part VI) and standing integrity obligations.

---

## Part III — Deliverable-by-deliverable digest

### D1 — Current Binding and Data-Flow Architecture Audit

**Verified.** Exactly one interpolation-resolution context exists and it is assembly-scoped only — it never runs on the scena pathway (`effective_builder.py:3167-3362`). The runtime's consumers are fully built and unreachable. **Correction recorded:** the commissioning-era claim "authored invocation arguments are never consumed" is stale — WS-1 EBC-1B made authored arguments the primary source (`stage_executor.py:394-437`); the surviving truth is narrower: the *binding layer* is a fully built, fully dead input channel.

**Unified gap register (D1 §3) — 19 entries.** C-8a/GAP-A1 (silent serialisation, two surfaces); GAP-A2 (binding channel dead — `{}` producer; ten sources unreachable); GAP-A3 (recorded as not-a-gap); GAP-A4 (three brace surfaces, author-ambiguous); GAP-A5 (no stage-output authoring construct); GAP-A6 (join-locus bodies receive no participant data); GAP-A7 (predicates cannot reference runtime state — class C); GAP-A8 (`with` parsed, loudly refused, persona-scoping intent, no code counterpart to "data access"); GAP-A9 (`: memory` anchors admitted but never executed); GAP-A10 (composition inputs unreachable; dropped `query` kwarg); B-G-1 (reserved-key leakage `_policy_state`/`__last_error__`); B-G-2 (`args_schema` dead carriage); B-G-3 (`stage_locals` non-promotion — deliberate); B-G-4 (`memory_deltas` unreachable); B-G-5 (no binding provenance — blocks C8A-06/C8B-12); B-G-6 (key-dialect bifurcation `stage_<id>` vs `stage:<id>`); B-G-7 (`{"value": ...}` type-wrapping points); C-8b (participant results stored but unnameable; non-merged outputs dropped); MEM-L1 (recorded; found **remediated at HEAD** — see D7); GOV-1 (no binding-level governance).

**Structural facts the design respects (D1 §4):** two memory families with distinct admission contracts; namespace verdict negative for execution memory (PF-MEM-002) with L-2 ratified-but-unrealised; governance pattern to inherit (context-carried policy → preflight → redaction → events); loud-failure precedents (C-7a refusal, `runtime.stage.invocations_unexecuted`, empty-scope wait validation); WS-1 ratified behaviours preserved; pinned-surface reality (nearly everything plausible is XM8-pinned except `parallel_coordinator.py`, memory `boundary.py`/`governance_surface.py`/`capability_runtime.py`/`backends/*`, `assembly_lowering.py`, `hydration.py`).

### D2 — User-Facing Value and Scope Model (§3 mandatory gate)

The five design questions (what / origin / where available / how referenced / unavailable →) answered for all eight commission categories, mapped onto **five runtime environments plus one prospective**, with no new canonical runtime objects. Highlights: Inputs → `initial_payload` (whole execution, read-only); Locals → per-stage scratch, destroyed at stage end, **deliberately not a binding surface**; Stage outputs → `accumulated_outputs[<bare id>]`; Tool outputs → addressed through their stage; Participant outputs → `stage:<id>` (Level-S) / `tool:<target>#<index>` (Level-I), from join flush onward; Join results → merged outputs + `join_evidence`; Memory → governed binding ops; Interpolated → filter chains over resolved references.

**Scope rules R1–R8:** R1 one resolution contract; R2 qualified roots only, no implicit lookup; R3 key-dialect bifurcation normalised at the contract (authors never write `stage:`); R4 locals not a surface; R5 origin inspectable via binding provenance; R6 unavailable is loud by default; R7 type pinned at the wrapping points; R8 governance travels with the value crossing. Ergonomics checklist (§3.2) answered per question. Honest cost recorded: author roots do not literally exist in runtime keys — the contract layer maps them (worth paying to avoid exposing the dialect).

### D3 — Binding Design Options and Decision Matrix

Three options evaluated against D2, the verified machinery, the commission's questions, and the Authority's preferred direction. **Option A** qualified references only (zero grammar change, precise, verbose); **Option B** declared bindings only (readable, but class B/C grammar + two mechanisms to learn); **Option C** hybrid phased — Option A first (closes C-8a/C-8b alone), Option B second as additive ergonomics.

**Recommendation (labelled):** Option C with phased activation. Four Authority-reserved decisions: the five-root vocabulary (ST-10); phase-2 declaration syntax; `with` **not** repurposed (grammar-intended semantics are persona scoping; the "data access" claim has no code counterpart); predicate carriage separate (class C). The option choice affects only *how authors name values*, not *how values resolve*.

### D4 — C-8a Reference Resolution Contract (WS3-A)

**Verified mechanism:** regex extraction into `InterpolatedStringIR` (`builder.py:2970`), never resolved on the scena pathway, silently serialised to authored `${...}` text (`chorais/scena/ast.py:57-97` — WS-1-ratified EBC-1A) with a second silent surface at `hydration.py:97-120`; runtime silence at unknown-source-verbatim (`:1114`), missing-path-empty (`_lookup_path`), prompt-field-empty (`:1671-1674`).

**Contract:** marker-bearing strings are references and must resolve or fail loudly; `${...}`/`{{...}}` are the same IR construct (one reference syntax, documented canonical plain form; `${ref:format}` deprecated per DEP-INTERP-001); resolution at runtime, at invocation-argument assembly, through the existing resolver; five-root environment. **Loudness table:** unknown root → explicit failure naming root/path/stage/tool; known root/missing path → same, never empty; ambiguity → impossible by construction; intentional literal → preserved (structural classification); typed → preserved to the invocation; optional absence → only under a declared contract (default loud); prohibited → governance refusal attributed; replay → provenance per resolution. **Precedence:** the existing implemented rule adopted verbatim (resolved bindings override authored arguments, `:435-437`) — documented, not invented. **The hard boundary stated honestly:** the compiler cannot distinguish authored-literal from failed-reference today; the escape form (e.g. `$${...}`) is new syntax requiring Authority approval; until then literal marker text is unauthorable with a diagnostic interim. **WS-1 EBC-1A re-disposition:** once `inputs.query` is a bindable root, the HITL query pathway's references *resolve* and the silent serialisation fallback must become loud — **both serialisation surfaces identically**, or the second becomes a silent bypass. Prompt `{field}` dispositioned under the same rule.

**Diagnostics:** `binding.reference.unknown_root`, `binding.reference.unresolved_path`, `binding.literal.marker_escape_required` (future) — following `runtime.join.*`/`runtime.stage.*` conventions; all failures pre-execution (C-7a posture). **Provenance surface (closes B-G-5):** `{binding_key, source_root, path, origin{kind, producer_id}, resolved_type, consuming_stage, invocation_index}` — rides existing event-metadata house style; requires frozen trace-vocabulary extension (XM8 cost ledgered in D12).

**Gate WS3-A satisfiable with no grammar change.** Decisions: AD-1..AD-4.

### D5 — C-8b Participant and Join-Result Contract (WS3-B)

**Verified mechanism:** Level-S results under `accumulated_outputs["stage:<id>"]`; Level-I participant keys `tool:<target>#<index>` merged in stage outputs; `join_evidence` carries statuses/completion/merge order/attribution riding `stage_end` metadata; **non-merged outputs are dropped, not stored**; join-locus bodies receive no participant data; aggregate bodies refuse tool rows (`runtime.stage.invocations_unexecuted`).

**Eligibility model (the load-bearing rule):** the `joins.` root exposes **only the join-selected eligible population derived from `join_evidence`** — never raw store scanning. Failed/refused/abandoned/late participants appear as attribution, never as values. The value boundary and the evidence boundary are the same boundary (C8B-06, C8B-12).

**Reference forms:** `joins.<id>.winner.*` / `.selected` / `.participants.<key>.*`. **Participant key carriage (design determination):** author-facing keys are bare identities (`A`, `echo#0` — `#index` retained for repeated targets); the verbatim runtime keys (`stage:A`, `tool:echo#0`) preserved in evidence/provenance/diagnostics — consistent with R3. A wait/aggregate locus is also addressable as `stages.<join_id>.*` under the normal stage contract.

**Aggregate-body boundary — Alternative 2 adopted (recommendation, ratification reserved):** aggregate → result object → subsequent `: tool` stage. Evidence: Level-I has no post-join body at all; aggregate bodies cannot carry invocations; direct consumption would create Level-I/Level-S asymmetric semantics; matches the WS3-TRANSITION §7.2 preference. Aggregate bodies remain goto-only in this design.

**Failure/collision semantics:** failed join exposes no result values (attribution only, loudly); missing participant result → explicit loud absence naming participant + join decision; collision impossible under participant-qualified access; unqualified ambiguity inexpressible (C8B-11); `winner` selection recorded in `join_evidence` (replay-stable).

**Gate WS3-B satisfiable with no grammar change.** Decisions: AD-1 (shared), AD-5, AD-6.

### D6 — Interpolator Consumption Design (WS3-C)

**Verified basis:** documented filter-chain model `${ref | filter(args)}`, deterministic left-to-right, chain in IR, compile-time helpers, assembly-scoped resolution only; three brace surfaces currently author-ambiguous (GAP-A4); wrapping points fixed (R7).

**Design:** filters consume the same binding model (R1). **Evaluation order:** reference resolves first (loud per D4), filters then apply left-to-right to the resolved typed value; chains over literals behave as documented on the assembly surface; a failed reference never falls through to a literal-input filter. **Timing determination (design input):** on the scena pathway, filters evaluate at runtime resolution (invocation-argument assembly), immediately after the reference resolves — the assembly compile-time path unchanged; a two-surface timing statement made auditable by GAP-A4's per-surface contracts. **Contracts:** input (resolved typed value; never an unresolved reference without an explicit literal-permitting contract), output (chain value replaces at that point), type conversion (loud on failure, never silent coercion), order (deterministic), failure (three distinct loud outcomes, pre-execution), provenance (chain identity in the D4 §4 record), composition (existing `|`), reuse (new filters = separate Authority approval).

**Gate WS3-G5 satisfiable by construction** — filters sit strictly downstream of reference resolution in one contract. Decisions: AD-7, AD-8.

### D7 — Memory and Persistence Integration Design (WS3-D)

**Five notions distinguished:** execution-local values, composition-scoped values (Family A governed binding ops — fixed purpose scopes `short_term/long_term/persona/session`), durable memory (Family B, `MemoryBoundary` as the **sole** execution→durable crossing), retrieved memory (admitted at the governed operation, execution-local thereafter), knowledge admission (Lattice — outside mandatory WS-3 acceptance, desirable and compatible).

**Dispositions:** GAP-A9 — invocation-form `: memory` stays loudly refused (recommendation); binding-form `memory_read/search/write/delete` ops preferred via the D4 lowering mechanism (class A). **B-G-4** — `memory_deltas` journal is internal evidence (proves MEM-05/08), deliberately not a binding source; an author-visible journal is a future Authority decision. Durable persistence only via `MemoryBoundary.promote` under pipeline admission; execution writes never reach durable memory directly.

**Namespace verdict (mandatory):** namespaces do **not** apply to execution memory in any execution notion — PF-MEM-002 verbatim ("Execution Memory contains scopes, not spaces… Private, Execution-Bound, Non-Hierarchical"); the chorus is a governance scope, not a space owner; the Compose-Never-Conflate L-2 layer is ratified design but **unrealised** (providers silently ignore the namespace filter). The settled memory-namespace verdict is distinguished from the open ST-10 binding-namespace question.

**Material discrepancies recorded (D7 §13):** (1) **MEM-L1 is stale at HEAD** — the `memory {}` block is *not* silently discarded; it wires into `memory_scopes` metadata (`chorais/scena/ast.py:620-628`, EBC-1A D6 Area 1b; assembly-shaped scenas via `assembly_lowering.py:338-344, 486-490`); disposition = remediated, nothing to wire. (2) **FC-003B channel scope** — `memory/runtime.py:310-340` carries backend declaration config (L-1 substrate), not scope declarations; the proposed wiring conflated two Compose-Never-Conflate layers.

**Acceptance (MEM-01..08):** MEM-01/02/04–08 provable through existing governed machinery; **MEM-03 (cross-execution) requires SP-X3 and is Authority-reserved** — Family A co-tenancy proves nothing cross-execution by contract. Gate WS3-G6 satisfiable as stated. Decisions: AD-9, AD-11 (shared).

### D8 — System Probe Sufficiency and Extension Assessment (§8/§9)

**Verified inventory:** four operations (`system_name`, `greet`, `read_fixture`, `delayed_echo`), real subprocesses, declared-capability typed schemas, fail-closed. Carriage facts: `system_name` output `.strip()`ed in-process; `delayed_echo` spans **two** subprocesses (sleep + printf); `greet` emits formatted `Hello <value>` (round-trip via prefix-strip); `latency_ms` is wall-clock — the sole non-deterministic field, excluded from replay-comparable evidence; `raw_output` carries no content; numeric carriage provable only as argv acceptance; `delayed_echo` is sequentially-invocable-only — SP-B fan-out is WS-4 coordination, not plugin behaviour (dependency now recorded).

**Sufficiency verdict: all nine SP-A/SP-B scenarios are executable with the four existing operations once the D4/D5 contracts exist — zero structurally-insufficient scenarios, zero probe changes required.** SP-A1 (input→greet argv), SP-A2 (`system_name`→`greet` chain), SP-A3 (invalid reference fails pre-execution — absence of any probe invocation is itself the proof), SP-A4 (literal preserved), SP-B1..B5 (three delayed_echo participants at 0.6/0.2/0.4s: ALL/ANY/QUORUM(2) consumption, late-result non-leakage with A(0.6s) excluded, selected-identifier→greet hand-off).

**Extensions (commission §9, eight-point case each; all Authority-reserved):** **SP-X2 Value Inspector — PROPOSE** (smallest honest typed proof for C8A-05: subprocess-computed observed_type/structure/digest from its received argv; honest limit stated — proves serialised carriage matches declared type, not Python-object identity). **SP-X3 Writer/Reader — PROPOSE** (MEM-03 cross-execution; fixed store root, never caller-path-controlled; positioned as probe conformance fixture, not a memory family — R-8 preserved). **SP-X1 — CONTINGENT, deferred** (SP-X2 covers its evidential value with a smaller change). **SP-X4 — NOT PROPOSED** (per-subprocess collector cannot see other participants; would duplicate join machinery — R-1-class risk).

**Preservation:** the probe distribution is verified **not XM8-pinned** (zero matches in the 397-entry manifest); obligations are the three-source identity carrier, SP-15-class parity tests, and the declared-capability vocabulary. Gate WS3-G7 satisfiable. Decisions: AD-10, AD-11.

### D9 — User-Facing Chord Examples and Authoring Guidance (§10 mandatory gate)

Three complete compositions, every structural form re-verified against `Chord.g4`, fixtures, and golden tests (one correction: `timeout` precedes `strategy` in aggregate/parallel qualifiers; confirmed by `aggregate_strategy_before_timeout.chord` golden): **(A)** input→tool→output via `${inputs.operator_name}` and `${stages.Greet.greet.value}`; **(B)** three delay-differentiated `delayed_echo` participants under `> parallel timeout 1s partial strategy quorum_2` with the Alternative-2 posture (post-join `: tool` consumption, no tool rows in join-locus bodies); **(C)** memory retrieval → filter chain → tool. Every example carries the mandatory pending-ST-10-ratification label — proposed reference forms are **not** yet valid Chord and not authorised.

Each example has the ordinary-language walkthrough (what values exist; where available; how referenced; resolved at invocation-argument assembly; loud missing-value behaviour naming the diagnostics; collision rules per R2/C8B-11). All eight usability questions answered, including the honest weakness — references are brittle under stage renaming until phase-2 declared bindings (D3). Authoring cheat-sheet added (five-root table, scope/loudness/type one-breathers, never-write list, value life-line; R2/R3/R4 respected — authors never see runtime key dialects or locals).

### D10 — End-to-End Acceptance Test Specification

**Specification principles (binding on implementation commissions):** canonical pathway only (no direct coordinator calls as evidence); real process boundaries (argv/output evidence); **no component-only R4/R5 realisation claims** (the RC-FCP-1A lesson); loud-by-default negatives asserted pre-execution with attributable diagnostics; replay discipline (non-deterministic fields excluded); additive fixtures, `chord-sanity-all` green, no fixture re-authoring without separate authority.

**Populations:** C8A-01..10 (§1, each mapped to contract element + proving instrument incl. SP evidence forms); C8B-01..12 (§2, incl. collision, late-result, replay-selected-population); INT-01..08 (§3); MEM-01..08 (§4, MEM-03 conditional on SP-X3). **Regression gates per stage (§6):** stage population + sanity (baseline 106/106 at HEAD `91f7d8c3`) + full unit suite (baseline 10,262/12 skip) + XM8 lockdown reconciled **exactly by path and digest** against the interim ledger (count-of-failures never the criterion) + WS-1/WS-4/aggregate-strategy conformance green + ledger updated before stage completion. Populations may only be tightened, never weakened.

### D11 — Risk, Dependency and Authority Register

**R-1..R-12 dispositioned** (commission §11 table) with residual exposures: R-1 competing models (phase-2 bindings must map to exactly one qualified source); R-2 silent literal carriage (the second serialisation surface is the bypass risk); R-3/R-4 (dissolved by D5 design); R-5 (GOV-1 open); R-6 (class A posture; one grammar-order correction recorded); R-7 (provenance + latency exclusion); R-8 (five notions + SP-X3 fixture positioning); R-9 (Alternative 2); R-10 (stage gates); R-11 (D10 principles); R-12 (D12 ledger discipline).

**Obligation register:** GOV-1 binding-level admission (AD-12); **B-G-1 reserved-key leakage — must be fixed regardless, precondition of the `stages.` root going live**; B-G-2 `args_schema` disposition (AD-13, non-blocking); GAP-A7 predicate carriage (AD-14, class C, outside the binding model); GAP-A8 `with` no-repurposing (AD-15; persona scoping belongs to WS-5); GAP-A10 hosted-input carriage for the dropped `query` pathway (AD-16); SP-X2/SP-X3 (AD-10/11); WS-5 dependency recorded — personas must consume the one binding model, no independent mechanism (WS3-TRANSITION §6).

**Dependencies consumed, not modified:** WS-1 ratified behaviours (only re-disposition: D4 §2.5.3 loudness, supersedes AB-09 silent carriage); WS-4 join machinery (`parallel_coordinator.py` untouched); memory families; XM8 interim controls per D12; consolidated re-freeze post-WS-3.

### D12 — Interim XM8 Preservation Ledger

**Verified clean, by reference and by recomputation:** the authoritative ledger `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` (9 authorised rows) — manifest digest `c29c6aeb…` unchanged, membership still 397; **all 9 row digests recomputed via `shasum -a 256` and matching**; every row's origin traced to an extant instrument (RC-FCP-1A, C-7a closure, blocker-evidence, fixture-limitations, WS3-TRANSITION §3); corroborated by a targeted read-only lockdown run — **9 failed / 394 passed subtests reconciling one-to-one by exact path with rows 1–9. No unexplained drift.**

**Pinned/unpinned exposure table (manifest-verified, two handoff corrections):** pinned — `chorais/runtime/stage_executor.py`, `context_builder.py`, `runtime_classes.py`, `executable_plan.py`, `predicate_evaluator.py`, `chorais/scena/ast.py` + `canonical.py` (handoff's `chord/scena/ast.py` does not exist), `chord/ir/effective_builder.py` + `builder.py`, the 9 `chorais/memory/` top-level modules, `tool_governance.py`, `tool_invoker.py`, `memory_adapter.py`, `memory_governance.py`, `runtime_loop.py`; unpinned — `parallel_coordinator.py`, `memory/boundary.py`, `memory/governance_surface.py`, `memory/capability_runtime.py`, `memory/backends/*`, `chord/bootstrap/assembly_lowering.py`, **`chorais/runtime/hydration.py`** (verified unpinned). **Forward cost table:** all prospective entries labelled PENDING AUTHORITY; `runtime_loop.py`/`builder.py` changes extend existing rows 1–2.

**Boundaries restated:** deferral is not a waiver; lockdown tests stay active; expected-failing-count is never a substitute for exact path-and-digest reconciliation; unexplained drift = stop-and-return; the original manifest is never modified during WS-3. Gate WS3-G10 satisfiable by construction.

### D13 — Implementation Sequence and Commission Boundaries

**Principles:** design first; prefer unpinned surfaces; one gate per stage; XM8 discipline throughout (no manifest modification at any stage; every pinned-surface edit ledgered before the gate records); inherited stop conditions (grammar beyond the ratified design, coordinator semantic change, unauthorised SP modification, unexplained drift → halt and return).

**Four stages:** **Stage 1 WS3-A** — binding producers (`assembly_lowering.py`, unpinned), loud serialisation surfaces (`chorais/scena/ast.py` pinned — extends a ledger row; `hydration.py` unpinned), resolver loudness + reserved-key fix (`stage_executor.py` pinned), `inputs.` root + hosted-input channel, binding-provenance events incl. trace-vocabulary extension (`runtime_classes.py` pinned). Gate: C8A-01..10 + SP-A1..A4. **Stage 2 WS3-B** — `joins.` root from `join_evidence` (merge machinery untouched), participant key carriage, failed-join semantics, downstream `: tool` consumption. Gate: C8B-01..12 + SP-B1..B5. **Stage 3 WS3-C** — filter timing at the resolution point, loud conversion/failure diagnostics, chain identity in provenance; smallest stage. Gate: INT-01..08. **Stage 4 WS3-D** — `memory.` root onto existing governed ops; GAP-A9 disposition per AD-9; MEM-01/02/04–08 mandatory, MEM-03 conditional on AD-11. Gate: MEM-01..08.

**Post-Stage-4:** consolidated XM8 package (all authorised populations, original attribution preserved) → §9.1 checks → **separate Authority re-freeze act**. **Phase-2 (separate commission, never folded in):** declared bindings (class B), unauthorised SP extensions if deferred, predicate carriage, escape/optional-absence syntax if deferred. Each stage commission binds acceptance to D10 (tighten-only), names its permitted surfaces, inherits stop conditions, and returns its own recommendation without self-certification.

### D14 — Executive Architecture Recommendation

**DESIGN ACCEPTABLE WITH CONDITIONS.** §16 statements: WS3-A ready (two blocking decisions); WS3-B ready (key carriage + Alternative 2 to ratify); WS3-C ready as design (one timing determination); WS3-D ready, deliberately narrower (MEM-L1 remediated at HEAD; MEM-03 conditional); probe: zero structurally-insufficient scenarios, two minimal Authority-reserved extensions recommended; language: class A end-to-end, phase-2 is the only additive syntax, predicates separate; risks dispositioned with R-2 and R-10 dominant. **Consolidated decision ledger AD-1..AD-17** (Part VI below); conditions C-1..C-8 (§5 of D14): AD-1+AD-2 block implementation commissioning; B-G-1 fix is a precondition of the `stages.` root; identical disposition of both serialisation surfaces; MEM-03 status follows AD-11; join machinery consumed not modified; XM8 ledger discipline per stage; failed-join evidence granularity confirmed at commissioning; D10 populations bind with tighten-only.

---

## Part IV — The design in one diagram

```mermaid
flowchart TD
    A[Chord source<br/>stage bodies, tool args] --> B[Lowering<br/>class A producers<br/>assembly_lowering.py]
    B --> C[Binding specs<br/>five qualified roots<br/>inputs / stages / joins / memory / error]
    C --> D{Resolution<br/>one contract, existing resolver<br/>loud by default}
    D -->|resolve| E[Typed value +<br/>binding provenance]
    D -->|unknown root / missing path| F[Loud failure<br/>binding.reference.*<br/>before dependent execution]
    E --> G[Consumers]
    G --> G1[Tool invocations<br/>System Probe argv evidence]
    G --> G2[Filter chains<br/>left-to-right after resolution]
    G --> G3[Memory ops<br/>governed per-op]
    J[join_evidence<br/>selection + attribution] --> C
    J -.failed / refused / late.-> K[Attribution only<br/>never values]
```

## Part V — Gap-closure map

| Gap / concern (D1 §3) | Closed by | Class | Grammar? |
|---|---|---|---|
| C-8a / GAP-A1 silent serialisation (both surfaces) | D4 contract | A | No |
| GAP-A2 dead binding channel | D4 §2.2 (producer sites emit binding specs) | A | No |
| GAP-A4 brace-surface ambiguity | D4 §2.5(4) per-surface contracts + D6 | A | No |
| GAP-A5 stage outputs unnameable | D2 `stages.` root | A | No |
| GAP-A6 join-locus data isolation | D5 contract (consumption stays downstream — Alternative 2) | A | No |
| GAP-A9 `: memory` never executed | D7 §4 (binding-form ops; invocation-form stays refused) | A | No |
| GAP-A10 composition inputs unreachable | D4 `inputs.` root + hosted-input channel (AD-16) | A | No |
| B-G-1 reserved-key leakage | Standing fix — precondition of `stages.` live | A | No |
| B-G-5 no binding provenance | D4 §4 surface (trace-vocabulary extension) | A | No |
| B-G-6 key-dialect bifurcation | D2 R3 contract-layer mapping | A | No |
| C-8b participant/join results | D5 contract | A | No |
| GOV-1 binding-level governance | D11 — open decision (AD-12) | A | No |
| GAP-A7 predicates | D11 — Authority decision (AD-14) | C | Yes (separate) |
| GAP-A8 `with` | D3 §4.3 — no repurposing (AD-15) | A | No |
| B-G-2 `args_schema` | D11 — disposition open (AD-13) | A | No |
| B-G-3 locals non-promotion | D2 R4 — recorded as deliberate | — | No |
| B-G-4 `memory_deltas` | D7 §6 — internal evidence surface | — | No |
| B-G-7 type-flattening | D2 R7 — pinned and documented | — | No |
| MEM-L1 `memory {}` discard | **Remediated at HEAD** (D7 §5) — recorded | — | No |

## Part VI — Consolidated Authority decision ledger (AD-1..AD-17)

| ID | Decision | Source deliverable | Blocking |
|---|---|---|---|
| AD-1 | Ratify five-root vocabulary (ST-10 binding-namespace determination) | D2, D3, D4 §6.1, D5 §8.1 | **Yes** |
| AD-2 | Confirm marker-bearing-strings-are-references + EBC-1A serialisation re-disposition (both surfaces identical; supersedes AB-09 silent carriage) | D4 §2.5, §6.2 | **Yes** |
| AD-3 | Literal-escape form (may defer with diagnostic interim) | D4 §6.3 | No |
| AD-4 | Optional-absence syntax (may defer; default loud) | D4 §6.4 | No |
| AD-5 | Participant bare-identity key carriage in `joins.` | D5 §3, §8.2 | With AD-1 |
| AD-6 | Alternative 2 aggregate-body boundary | D5 §4, §8.3 | With AD-1 |
| AD-7 | Scena filter evaluate-at-resolution timing | D6 §2, §6.1 | Before Stage 3 |
| AD-8 | No new filters/chain syntax in WS-3 implementation | D6 §6.2 | No |
| AD-9 | GAP-A9 disposition: binding-form ops preferred; invocation-form stays refused | D7 §4 | Before Stage 4 |
| AD-10 | SP-X2 Value Inspector: authorise / defer / reject | D8 §3 | Conditions C8A-05 |
| AD-11 | SP-X3 Writer/Reader: authorise / defer / reject (determines MEM-03 status) | D8 §3, D7 §11, D13 §4 | Conditions MEM-03 |
| AD-12 | GOV-1: binding-level admission vs boundary-only governance | D11 §2 | Before Stage 1 scope |
| AD-13 | B-G-2 `args_schema` disposition | D11 §2 | No |
| AD-14 | GAP-A7 predicate carriage: commission or defer (separate) | D3 §4.4, D11 §2 | No |
| AD-15 | GAP-A8 `with`: confirm no-repurposing | D3 §4.3, D11 §2 | No |
| AD-16 | Hosted-input carriage form for the dropped `query` pathway | D4 §2.2, D11 §2 | Before Stage 1 scope |
| AD-17 | Phase-2 declared bindings: separate class-B commission | D3 §4.2, D13 §6 | No |

## Part VII — Acceptance populations (D10)

| Population | Count | Gate |
|---|---|---|
| C8A reference resolution | 10 | WS3-A |
| C8B participant/join results | 12 | WS3-B |
| INT interpolators | 8 | WS3-G5 |
| MEM memory | 8 (MEM-03 conditional on AD-11) | WS3-G6 |
| SP-A proving scenarios | 4 | ride WS3-A |
| SP-B proving scenarios | 5 | ride WS3-B |

Inherited WS3-C8A-01..06 and WS3-C8B-01..10 populations are subsumed (extended, never weakened). Every scenario: canonical `.chord` fixture, canonical pathway, real System Probe subprocess evidence; no component-only R4/R5 claims.

## Part VIII — Preservation posture (D12)

- Consolidated XM8 re-freeze: **deferred until WS-3 completion** (WS3-TRANSITION §5); interim ledger authoritative; **9/9 rows verified drift-free this session** (digests recomputed; lockdown reconciled one-to-one by path; manifest digest `c29c6aeb…` and 397-entry membership unchanged).
- Pinned surfaces the design will touch: `chorais/scena/ast.py`, `stage_executor.py`, `runtime_classes.py`, `runtime_loop.py` (rows 1–2 extend), `chord/ir/builder.py`. Unpinned carriers preferred: `assembly_lowering.py`, `hydration.py`, memory `boundary.py`/`capability_runtime.py`.
- Consolidated post-WS-3 package populations (original attribution preserved): aggregate-strategy four entries, C-7a correction, D-REQ-1 fixtures, companion JSONs, fingerprints, WS-3 Stage 1–4 pinned edits.

## Part IX — Validation evidence for this package

- **Chord sanity:** 106/106, zero errors — re-confirmed during package authoring (post-D9 and post-package).
- **Unit regression:** not re-run this session (read-only design phase; a started run was cancelled); standing baseline C-7a D9: 10,262 pass / 12 skip / 0 fail at code-identical HEAD. No code was modified by this package.
- **XM8 lockdown (targeted, read-only):** 9 failed / 394 passed subtests, one-to-one path reconciliation with the ledger.
- **Evidence baseline:** HEAD `91f7d8c3`; local-only; no push; no file outside `.fugue/` modified; no commit contains package content other than the evidence commit recorded with this package.

## Part X — Boundary of this package

This package grants no implementation authority; opens no workstream (WS-3 implementation requires a separate commission after AD-1/AD-2); closes no concern (C-8a/C-8b remain owned and mandatory for WS-3; C-7b, RC-FCP-1B, tree-sitter alignment, Level-S participant work, aggregate-body invocation, RC-I11-1, RC-P4-1 remain preserved at their recorded destinations); modifies no grammar, parser, runtime, probe, manifest, or fixture; does not open WS-5; and does not self-certify. Completion determination and all seventeen decisions remain reserved to the Authority.

**End of Consolidated Digest.**
