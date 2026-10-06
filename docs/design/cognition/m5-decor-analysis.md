# M.5 DECOR Analysis

| Field | Value |
| --- | --- |
| Status | DISCOVERY ARTEFACT — awaiting tech-lead review |
| Date | 2026-10-01 |
| Tranche | HITL-3 / Batch M — M.5 tranche opening (discovery mode) |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Mode | Discovery and analysis only — no implementation, no code/test/ADR mutation, no retirement, no tranche execution |

> **Path convention.** All paths are repository-relative. Line references re-verified against
> the working tree on 2026-10-01 unless marked *prior-verified*. Companion documents:
> `docs/design/cognition/m5-discovery-report.md` (evidence base),
> `m5-conflict-register.md`, `m5-ebap-conformance-assessment.md`, `m5-candidate-structure.md`.

---

## D — Design Themes

Each theme required for the provisional M.5 objective, classified as **exists**,
**absent**, or **scaffolded** in the current tree.

### D1. Persona materialisation — SCAFFOLDED

Delegated resolution exists but resolves `PersonaModel` only (`cognition/engine/runtime.py`
:214–225; CLUSTER/ARBITER raise `ValueError` :222–225). Full persona hydration capability
exists in the hydration layer (`chorais/runtime/hydration.py` :645–663, K.4 optional
`persona_effective_ir`), but its sole production caller omits the kwarg
(`chorais/cli/runtime_cli.py` :320) — the full-resolution path is dead in production
(CG-AT-2 / MP-6). Materialisation is therefore *structurally present, behaviourally
incomplete*: the scaffold exists, the wiring does not.

### D2. Cognition context — EXISTS (partial)

The delegated path builds the engine-native `ExecutionContext` from the delegation contract:
`_delegation_execution_context` (`cognition/engine/runtime.py` :253–296) —
`user_intent=request.query` (:285), routing metadata {provider, model} (:266–272),
`GovernanceContext` from the governance contract (:288–292), D-4-adjacent memory references in
`input_payload` (:281–284). Gaps: no governance annotation on the Chorais-side context that
X.9 consumes (CR-08); memory values carried as references/values but never consumed by engine
execution (no execution exists to consume them).

### D3. Prompt projection — EXISTS (preliminary form)

`PersonaPromptBuilder.build` (`cognition/prompt_builder/persona.py` :31–109) produces the
builder dict with the canonical S6 query lineage intact (:61–65). This is the *current*
projection mechanism, not the future Persona → CognitionContext → PromptProjection
architecture — which the M.4 closure rulings explicitly reserved as future cognition design
work. M.5 exercises this mechanism; M.5 does not redesign it.

### D4. Provider rendering — EXISTS

The live render path is `cognition/provider/render.py::render_text_prompt` :7–32, invoked
inside the provider clients, serialising persona/behaviour_state/context into the prompt
(:11–17). The `cognition/renderer/text_renderer.py` / `json_renderer.py` pair is orphaned
post-S8 with a persona-key mismatch against the builder shape — recorded as CR-12, disposition
reserved to the tech lead.

### D5. Provider execution — ABSENT

Zero provider invocations in the engine/bridge chain. Two real client families exist
(`cognition/provider/` — seven stdlib-HTTP LLM clients, Mode A/simulation consumers only;
`chorais/providers/` — real wire-format backends, injection-only transport) and neither is
reachable from the delegated seam (discovery report §5). This is the core M.5 gap.

### D6. Response interpretation — ABSENT

The delegated response is a prompt echo with fabricated scoring:
`cognition/engine/orchestrator.py` :200–204, :221–237; response assembly
`cognition/engine/runtime.py` :238–250 with `adjudication_outcomes={}` :247 and
`memory_outputs=()` :248; Chorais-side wrap `chorais/runtime/persona_executor.py` :780–792.
No surface interprets model output. The contract family already reserves the fields the
interpretation layer would populate.

### D7. Cognitive governance — SCAFFOLDED

Real surfaces with inert or unconnected inputs:

- X.7.3-family enforcement is real — `cognition/governance/arbiter.py` :82–96
  (forbidden fields), :98–128 (redaction, required/granted rights); wired for
  *final-output* evaluation only (`cognition/engine/runtime.py` :92, :154).
- Persona-level arbitration (`evaluate_persona_output` :28–51) is real but **never invoked**.
- X.9 enforcement is real (`chorais/execution/x9_enforcement_contract.py`) but sees no
  governance metadata in production contexts (metadata `={}` at
  `chorais/runtime/context.py` :639; ungoverned → `allowed=True` at
  `x9_enforcement_contract.py` :49–54) — CR-08.
- Consensus aggregation is real (`cognition/consensus/engine.py` :88–103, veto > 0.66 :91)
  but receives constant inputs.

### D8. Behaviour activation — ABSENT

Persona behaviour fields are collected but inert: `cognition/registry/chord_adapter.py`
hardcodes weights `{"base": 1.0}` (:49), triggers `{"default": {"user_intent": "analysis"}}`
(:50–53), hook name-collections (:54–60), and a fixed memory_spec (:56–62); the stdlib-IR
variant carries no behaviour_config at all (:120–128). No execution consumes behaviour state.

**Theme summary:** the materialisation/context/projection/rendering spine exists in
preliminary or scaffolded form; execution, interpretation, governance activation, and
behaviour activation are the absent cores M.5 exists to supply.

---

## E — Extensions

Evaluation of whether M.5 requires architectural extension, capability activation, new
contracts, contract evolution, or no boundary changes.

### E1. ADR-0092 (Cognition Boundary) — no boundary changes

R2/R3 keep provider authority with `chorais/runtime/provider_runtime.py::invoke_provider`
:239–340. WS-G #20 is already answered: the bridge must consume the existing runtime
execution environment rather than create a parallel one. M.5 is therefore **capability
activation within the existing boundary**, not boundary mutation.

### E2. ADR-0093 / EBA-P (Ratified per §17.7 — see CR-01) — conformance by construction

Host owns authority (identity, governance carriage, registry, persistence, replay, transport
initiation, policy); Boundary owns translation (NATOS envelopes, validation,
materialisation/dematerialisation); Engine owns capability (reasoning, resolution, prompt
construction, behaviour). The M.5 work distributes naturally onto this model — assessed in
detail in `m5-ebap-conformance-assessment.md`. The ownership-unclear zones are exactly the
decision packages (DP-1, DP-2, DP-3, DP-5).

### E3. Existing cognition contracts — contract evolution likely, new contracts unlikely

The contract family already anticipates real execution: `DelegationResponse` reserves
`adjudication_outcomes` and `memory_outputs` (`cognition/engine/runtime.py` :247–248); the
execution and response contracts exist and are validated loudly today. Evidence indicates
**evolution** (populating reserved fields with real semantics; response contract carrying
model-mediated output rather than prompt echo) rather than **new contract families**. Any new
contract would itself be a finding requiring ruling.

### E4. Existing persona specifications — new grammar only if personas author routing

The grammar enumerates 27 cognition fields with no singular provider/model/temperature
keywords (`spec/chord.ebnf` :149–175, *prior-verified*). Routing currently travels at the
contract level (delegation request execution parameters and routing metadata). If M.5 keeps
routing contract-owned — the evidence-supported default — **no grammar change is required**.
If personas are to author provider selection, that is new grammar plus new IR classes
(`ProviderIR`/`ProvenanceIR` do not exist) — recorded as CR-09, requiring an explicit ruling.

### E5. Existing execution-context model — annotation extension only

The `ExecutionContext` model is sufficient for M.5's flow needs; the missing piece is
governance annotation of the Chorais-side context that X.9 reads (WS-G #15, D-5
post-boundary). That is an **extension of carriage**, not a change of ownership: D-5 keeps
governance read-only post-boundary.

**E verdict:** M.5 = capability activation + targeted contract evolution + governance-carriage
extension. No architectural extension indicated. No boundary changes indicated.

---

## C — Constraints

What M.5 must NOT do (binding until evidence proves otherwise):

| Constraint | Source |
| --- | --- |
| No registry ownership changes — capability registry, capability discovery, capability admission, entity lookup, and entity precedence remain Host-owned registry concerns | ADR-0093 Registry Amendment (Ratified, per §17.7 — CR-01) |
| No memory ownership changes — values-in-context (D-4); cognition never touches the memory store; `memory_outputs` are declarations, not writes; persistence remains Host-owned | D-4; ADR-0093 |
| No tool ownership changes — tool-use is post-boundary | WS-G #16 |
| No replay ownership changes — replay never re-delegates; replay metadata echoed, never re-derived | D-7, D-8 |
| No identity ownership changes — Chorais-side identity ownership; identity echoed by cognition; never re-derived | D-8, S1 crossing freeze |
| No cluster activation — no cluster-specific implementation, identity, counters, delegation semantics, or ActorType.CLUSTER work | §16.25.2 (in force through M.5) |
| No distributed execution | Deferred by tranche scope |
| No prompt-projection architecture redesign — no persona templates, persona filter files, provider-specific prompt templates, reasoning-modality projections, cognition-context projection engines, or semantic prompt synthesis | M.4 closure rulings (DR-S6 series, S6 acceptance, S7 acceptance) |
| No second delegation representation, no second policy mechanism — DelegationProfile remains the sole delegation-policy owner | R4; M.4.2 primary architectural risk |
| No parallel provider authority — provider authority stays with `invoke_provider`; no engine-adjacent bypass | R2/R3; WS-G #20 |
| No silent validation — authority-boundary contracts fail loudly (`TypeError` for type violations, `ValueError` for semantically-invalid values) | S1 secondary defaults; M-S9 |
| NATOS V1 only — envelope vocabulary stays V1-pinned | R1 |
| Mutation over extension over creation — new surfaces require ruling | M-S10, R12 |
| Determinism re-affirmation — when provider wiring lands, response-content determinism assumptions must be re-affirmed against the D-8 identity layer | Final Acceptance R-2 |
| Retirement decisions reserved to the tech lead, with caller/connection counts and for/against evidence | Standing retirement principle |

---

## O — Opportunities (capability-level only; no implementation proposed)

1. **Standard-library persona execution** — any valid stdlib persona: materialised →
   projected → rendered → executed → real response through the bridge. The M.5 completion
   criterion candidate (assessed in `m5-candidate-structure.md` §2).
2. **Provider-backed execution** — the first real model-mediated cognition responses in the
   delegated path; retires defect classes R11 #1/#2 at the root.
3. **Prompt projection exercise** — the builder/render chain becomes load-bearing under real
   execution, with the S6 query lineage already canonical.
4. **Provider abstraction** — the delegated path becomes provider-agnostic via the existing
   authority path, preserving R2/R3.
5. **Provider comparison** — once execution is real, behavioural comparison across provider
   families (cognition family vs Chorais family; mock vs wire-format) becomes possible with
   identical contracts.
6. **Persona validation** — behaviour fields (weights, triggers, hooks) become testable
   against real execution rather than stub plumbing; hardcoding repairs (R11 #5) become
   verifiable.
7. **Governance-aware reasoning** — X.9/X.7.3 gates and consensus/arbitration gain real
   meaning on real outputs; the ungoverned-default gap (CR-08) gets a concrete driver for
   D-5-compliant annotation.

---

## R — Risks

| # | Risk | Already exists? | Basis |
| --- | --- | --- | --- |
| R1 | Prompt architecture drift — M.5 work pre-empting the future Persona → CognitionContext → PromptProjection architecture | Not yet; risk activates with any prompt-semantics work | M.4 closure reserved projection architecture as future work |
| R2 | Persona/prompt coupling — personas treated as prompt templates rather than cognition specifications | Not yet | DR-S6-5; "query is the canonical task input, query is not the prompt" |
| R3 | Provider-specific leakage — provider selection/parameters leaking into engine-owned capability | Partially present: routing metadata flows into the engine context (`cognition/engine/runtime.py` :266–272); grammar tolerates a singular `provider` key for MINOR personas | CR-09 |
| R4 | Contract incompatibility — response-contract evolution breaking NATOS V1 pinning or replay metadata | Not yet; activates with interpretation work | R1, D-7, D-8 |
| R5 | Governance ambiguity — ungoverned-default persisting while execution becomes real | **Exists today** — no production writer of `context.metadata["governanceMetadata"]`; X.9 passes ungoverned call sites | CR-08; `x9_enforcement_contract.py` :49–54 |
| R6 | Materialisation ambiguity — hydration loss propagating incomplete persona state into execution | **Exists today** — sole production hydration caller omits `persona_effective_ir` | CR-16; `chorais/cli/runtime_cli.py` :320 |
| R7 | Duplicate authority creation — engine-adjacent provider execution bypassing `invoke_provider`; a second policy mechanism | Not yet; the single largest structural risk of M.5 | R2/R3, R4, WS-G #20 |
| R8 | Engine inflation — cognition accreting orchestration/persistence/identity responsibilities beyond Engine-owned capability | **Partially exists** — `cognition/engine/__init__.py` stub package already duplicates a runtime facade (:455–513) | EBA-P anti-patterns; WS-G #17 |
| R9 | Boundary violations during execution wiring — identity echo, replay, V1, or determinism regressions | Not yet; determinism assumptions are explicitly expected to shift | R-2; D-8; R1 |

**Risk summary:** two risks are already present in the tree (R5 governance ambiguity,
R6 materialisation ambiguity), one is partially present (R3), and the rest activate with M.5
work itself — which is precisely why the directive's discovery-before-implementation posture
is the correct one.
