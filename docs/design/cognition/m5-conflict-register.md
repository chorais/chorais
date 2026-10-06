# M.5 Conflict Register

| Field | Value |
| --- | --- |
| Status | DISCOVERY ARTEFACT — awaiting tech-lead review |
| Date | 2026-10-01 |
| Tranche | HITL-3 / Batch M — M.5 tranche opening (discovery mode) |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Mode | Discovery and analysis only — conflicts are **recorded only; no resolutions** are proposed or implied. Resolution requires explicit tech-lead ruling. |

> **Path convention.** All paths are repository-relative; line references re-verified against
> the working tree on 2026-10-01 unless marked *prior-verified*. Evidence base:
> `docs/design/cognition/m5-discovery-report.md`.

---

## Register

Every conflict discovered between the existing cognition architecture, persona
specifications, governance model, provider abstractions, execution contracts, bridge
semantics, and the provisional M.5 objective. Directive-named tensions are covered by
CR-02, CR-03, CR-08, CR-09, and CR-06/CR-10 respectively.

---

### CR-01 — Directive status block vs recorded ADR-0093 ratification

**Parties:** M.5 opening directive STATUS block vs session log §17.7.

**Tension:** The directive records "ADR-0093 (EBA-P) — PENDING RATIFICATION REVIEW" and
"Registry Amendment — COMPLETE, PENDING RATIFICATION REVIEW". The session log §17.7 records
the tech lead's 2026-10-01 ruling *"This constitutes full ADR-0093 ratification"*, with
ADR-0093 and its amendment-review/evidence documents flipped to **Ratified** and the ADR
indexed in `docs/adr/README.md`. Both statements cannot be simultaneously current.

**Status:** Open — escalated to the tech lead for confirmation. No ADR was modified under
discovery mode. Companion documents proceed on the §17.7 basis until explicitly superseded.

**Classification:** Evidence/documentation defect; not architectural. Changes no ownership
model, no boundary, and no M.5 analysis outcome.

---

### CR-02 — Persona ≠ Prompt

**Parties:** Persona-as-cognition-specification principle vs the current projection mechanics.

**Tension:** The M.4 closure rulings fixed the principle: *persona files are cognition
specifications; prompts are projections of cognition specifications*, and the USER section of
the builder output carries the query only (DR-S6-5). Meanwhile the live render path serialises
the persona, `behaviour_state`, and `context` blocks into the rendered prompt itself
(`cognition/provider/render.py` :11–17), and the builder dict interleaves persona, cognition,
and context blocks in one projection structure (`cognition/prompt_builder/persona.py`
:31–109). The formal boundary between "cognition specification" and "prompt content" inside
the projection is not yet drawn anywhere.

**Status:** Open. Materialises as risk R1/R2 in the DECOR analysis. No resolution proposed.

---

### CR-03 — Query lineage vs ingress lineage

**Parties:** S6 canonical lineage vs the recorded ingress divergence.

**Tension:** S6 established the canonical task-input lineage
`DelegationRequest.query → ExecutionContext.user_intent → PromptBuilder.query →
Renderer.query`. LC-M4-S6-INGRESS records that several cognition ingress paths construct
`ExecutionContext` with synthetic `user_intent` values (e.g. `user_intent="analysis"`
hardcoded at `cognition/cli/main.py` :65) while carrying the real task elsewhere. M.5's
stdlib-persona execution criterion must ride *some* ingress path; today those paths diverge
from the canonical lineage.

**Status:** Open. A future ruling is required before any ingress repair (standing constraint);
M.5 stage design must choose which lineage it exercises without repairing the others. Packaged
as DP-4.

---

### CR-04 — Fabricated execution vs real execution

**Parties:** Current delegated behaviour vs the provisional M.5 objective.

**Tension:** The delegated chain returns a prompt echo with fabricated confidence/dissent/
score (`cognition/engine/orchestrator.py` :200–204, :221–237; `cognition/engine/runtime.py`
:238–250) and the Chorais-side wrap explicitly records the absence
(`chorais/runtime/persona_executor.py` :784–792). The M.5 objective is to replace exactly
this with real model-mediated responses. The code comment at `cognition/engine/runtime.py`
:241–243 correctly assigns the deficiency to the engine, not the bridge — but the *ordering*
of the replacement is gate-constrained: fabrication repair (WS-G #7) depends on provider
execution (WS-G #8) landing first.

**Status:** Open. Sequencing is captured in the candidate structure; the *how* is DP-1.

---

### CR-05 — ARBITER resolution vs §16.25.2 cluster deferral

**Parties:** D-9 escalation mapping vs the bridge's resolution behaviour vs the cluster
deferral.

**Tension:** D-9's escalation design maps arbitration onto runtime ESCALATE with the arbiter
delegated as `actor_type=arbiter` — but the bridge's resolution raises `ValueError` for
non-persona actor types (`cognition/engine/runtime.py` :222–225: only `PersonaModel`
resolves; CLUSTER and ARBITER are rejected). Meanwhile §16.25.2 defers all cluster-scoped
work, and the arbiter/cluster overlap in `ActorType` semantics is unresolved. M.5's
arbitration activation (WS-G #10) therefore collides with both the resolution rejection and
the deferral boundary.

**Status:** Open — packaged as DP-2. No resolution proposed.

---

### CR-06 — One provider authority vs two client families

**Parties:** R2/R3 + WS-G #20 vs the two existing provider-client families.

**Tension:** The ruling set fixes a single provider authority
(`chorais/runtime/provider_runtime.py::invoke_provider` :239–340) and requires the bridge to
consume the existing runtime execution environment. The tree nevertheless carries two real
families: the cognition family (`cognition/provider/` — seven stdlib-HTTP LLM clients,
consumed by Mode A CLI and simulation only) and the Chorais family (`chorais/providers/` —
real wire-format backends behind the authoritative runtime). How delegated cognition consumes
the authoritative environment — and what long-term disposition the un-wired cognition family
receives — is undecided.

**Status:** Open — packaged within DP-1 (execution shape) and DP-5 (transport). Any
engine-adjacent execution path that bypasses `invoke_provider` would constitute the duplicate
authority anti-pattern; recorded, not resolved.

---

### CR-07 — Real responses vs injection-only transport

**Parties:** The M.5 objective's "real provider" wording vs package transport reality.

**Tension:** Chorais package code contains real wire-format provider backends
(`chorais/providers/` — openai/ollama/vllm/lmstudio LLM, two embeddings) but transport is
injection-only: default backend construction raises `TypedProviderError` and `transport=`
appears only in tests (*prior-verified*). "Real model-mediated responses" in M.5 therefore
requires either (a) transport wiring becoming M.5 scope — noting that transport initiation is
a Host-owned authority under EBA-P — or (b) M.5 completing against mock/injected backends
only, which satisfies the bridge mechanics but not the objective's plain reading.

**Status:** Open — packaged as DP-5. No recommendation is made here.

---

### CR-08 — Governance carriage vs governance execution

**Parties:** D-5 (governance read-only post-boundary) vs the ungoverned-default reality.

**Tension:** No production writer of `context.metadata["governanceMetadata"]` exists
(`ExecutionContextBuilder.from_ir` sets `metadata={}`, `chorais/runtime/context.py` :639;
registry-level governanceMetadata lands in `entry.metadata_extensions`, *prior-verified*).
The X.9 metadata builders read exactly that key (`chorais/runtime/persona_executor.py`
:865–886; `chorais/runtime/provider_runtime.py` :33–62), and absent metadata makes the gate
treat the call site as UNGOVERNED → `allowed=True`
(`chorais/execution/x9_enforcement_contract.py` :49–54). Today this is latent because the
delegated path invokes no provider; the moment M.5 wires execution, X.9 becomes load-bearing
and the ungoverned default silently permits everything. The repair (WS-G #15) is D-5
post-boundary work — governance annotation written Chorais-side, read-only across the bridge.

**Status:** Open. Sequencing tension: annotation work must land before or with execution
wiring, or the first real executions run ungoverned. Recorded as DECOR risk R5 (already
exists).

---

### CR-09 — Provider neutrality vs provider optimisation

**Parties:** Provider-neutral persona grammar vs provider-parameter carriage.

**Tension:** The persona grammar carries no singular `provider` / `model` / `temperature`
keywords — only the plural `providers` (`spec/chord.ebnf` :149–175, *prior-verified*;
`minor_validator` tolerates a singular `provider` as `StringIR` for MINOR personas :164,
:175–182; full-profile treatment UNVERIFIED; `ProviderIR`/`ProvenanceIR` do not exist). Yet
`chord_adapter` passes such keys verbatim into `PersonaModel.cognition` (:41–62 region), and
routing actually travels at the contract level: delegation execution parameters
(`chorais/runtime/persona_executor.py` :563–661) and engine routing metadata
(`cognition/engine/runtime.py` :266–272). Three positions are live: personas never author
routing (grammar unchanged, strict), personas may carry provider hints (grammar evolution),
or routing stays contract-owned with persona keys rejected loudly (M-S9 alignment). Downstream
consumers of persona-carried provider keys are UNCERTAIN (none found).

**Status:** Open. Requires a grammar-policy ruling before any grammar work. Recorded as DECOR
risk R3 (partially present).

---

### CR-10 — Engine capability vs host authority (memory)

**Parties:** D-4 values-in-context vs the absent memory write-path.

**Tension:** D-4 fixes the split — cognition consumes memory *values in context* and emits
`memory_outputs` as *declarations*; persistence remains Host-owned. The contract reserves the
field (`cognition/engine/runtime.py` :248, literal `()`), but no host-side writer consumes
declarations: `cognition/memory/manager.py::EphemeralMemoryManager` allocates in-process
scopes only (:92+), and the MESC gate family (`cognition/memory/memory_runtime_integration.py`
:51–234) is test-consumed. If M.5 activates `memory_outputs`, a D-4-compatible host write-path
design must exist first (WS-G #14).

**Status:** Open — packaged as DP-3. Alternative: defer `memory_outputs` activation out of
M.5 entirely.

---

### CR-11 — Consensus/arbitration activation order vs contract ownership

**Parties:** Inert consensus/arbitration vs real-output dependency ordering.

**Tension:** Consensus aggregation is real but fed constants
(`cognition/consensus/engine.py` :88–103, wired `cognition/engine/orchestrator.py` :287–306);
persona-level arbitration is real but never invoked
(`cognition/governance/arbiter.py` :28–51). Both become meaningful only when real model
outputs exist (WS-G #9 ← #7; WS-G #10 ← #7/#8), and arbitration additionally requires the D-9
escalation design that collides with CR-05. The contract family already reserves
`adjudication_outcomes` for exactly this future (`cognition/engine/runtime.py` :247) — the
fields exist, the semantics do not.

**Status:** Open. Ordering captured in the candidate structure; activation semantics require
ruling.

---

### CR-12 — Orphaned renderers: retire vs repair

**Parties:** Standing retirement principle vs the orphaned renderer pair.

**Tension:** `cognition/renderer/text_renderer.py` and `json_renderer.py` have zero
production consumers after S8 and mismatch the builder's persona keys (they expect
`id/revision/style/constraints/weights`; the builder emits
`persona_id/version/cognition/config`). Under the standing principle, orphaned status alone
is insufficient for a retirement judgement: the decision belongs to the tech lead on
non-biased for/against evidence (caller/connection counts, purpose, retention arguments).
M.5 is not authorised to retire them; nor is repair authorised.

**Status:** Open — reserved for a future tech-lead ruling with full retirement evidence.
Not packaged as an M.5 decision package; recorded here and in the discovery report §6.

---

### CR-13 — Stub consolidation vs one-runtime rule

**Parties:** The engine stub package vs the one-cognition-runtime principle.

**Tension:** `cognition/engine/__init__.py` (~516 lines, *prior-verified*) mixes the
authoritative contract dataclasses (:23–197) with `NotImplementedError` stubs
(`canonicalize_trace` :235–240, `verify_trace_determinism` :244–248, `ContractLoader`
:256–264, `IOConstraintValidator` :267–288, `IntentRiskBinder` :291–293,
`DeterministicTraceEngine` :440–447) and a duplicate `CognitionEngineRuntime` facade
(:455–513). This coexistence strains the one-runtime/one-implementation principle and is an
existing instance of DECOR risk R8 (engine inflation). WS-G #17 requires individual rulings
per stub; the standing retirement evidence standard applies to each.

**Status:** Open. Carried as a candidate late stage; each disposition individually ruled.

---

### CR-14 — Determinism re-affirmation vs real outputs

**Parties:** D-8 deterministic infrastructure vs probabilistic model output.

**Tension:** D-8 identities are wall-clock-excluded and stable, and replay artefacts are
deterministic — but real model output is probabilistic by nature. The Final Acceptance R-2
risk states that M.5 provider wiring changes response-content determinism assumptions and the
identity layer must be re-affirmed when wiring lands. The response-contract evolution needed
for real outputs (populating `adjudication_outcomes`, carrying model-mediated content) must
preserve the deterministic-infrastructure / probabilistic-output split explicitly, or replay
semantics blur.

**Status:** Open. Becomes a binding validation requirement of any execution-wiring stage.

---

### CR-15 — Explicit CLI delegation vs policy consultation

**Parties:** DR-S7-1 vs R4 policy ownership.

**Tension:** DR-S7-1 accepted that the Mode B CLI ingress performs no DelegationProfile
consultation (the required governance metadata is unreachable through the current CLI
resolution chain; the command itself is the explicit request). R4 makes DelegationProfile the
sole delegation-policy owner for the workflow seam. If M.5's stdlib-persona execution rides
the CLI or Mode B ingress paths, execution can occur there without policy consultation — a
consistent-ingress question, not an S7 defect (per the S7 acceptance ruling).

**Status:** Open. Classified as future governance-ingress design; explicitly outside M.5
scope per the S7 acceptance. Recorded to prevent silent normalisation of the gap.

---

### CR-16 — Hydration fidelity vs execution correctness

**Parties:** K.4 persona hydration capability vs its absent production use.

**Tension:** The hydration layer supports fully resolved persona hydration
(`chorais/runtime/hydration.py` :645–663, `_hydrate_persona` :900–943), but its sole
production caller omits the `persona_effective_ir` kwarg
(`chorais/cli/runtime_cli.py` :320), yielding payload-only persona context (CG-AT-2 / MP-6;
WS-G #12). If M.5 materialises personas through this path, behaviour state may be silently
incomplete at execution time — materialisation ambiguity (DECOR risk R6, already exists).

**Status:** Open. Repair must precede or accompany any materialisation stage, subject to
ruling.

---

### CR-17 — `memory_outputs` declared vs no consumption path

**Parties:** Contract reservation vs host-side absence.

**Tension:** Distinct from CR-10's ownership question: even the *mechanical* consumption of
`memory_outputs` declarations has no host-side surface today — the field is emitted as a
literal empty tuple (`cognition/engine/runtime.py` :248) and nothing downstream reads it. The
ROE-P interaction review classifies memory execution patterns as future ECOS concerns; the
M.5 disposition therefore depends on DP-3's outcome (activate with a D-4-compatible design,
or defer the field's activation out of M.5).

**Status:** Open. Subsumed by DP-3.

---

## Summary Table

| ID | Title | Classification | M.5-relevant |
| --- | --- | --- | --- |
| CR-01 | Directive status vs recorded ratification | Documentation defect | Confirmation requested |
| CR-02 | Persona ≠ Prompt | Architectural tension | Yes — R1/R2 |
| CR-03 | Query lineage vs ingress lineage | Architectural tension | Yes — DP-4 |
| CR-04 | Fabricated execution vs real execution | Defect vs objective | Yes — core |
| CR-05 | ARBITER resolution vs §16.25.2 | Ruling collision | Yes — DP-2 |
| CR-06 | One authority vs two client families | Ownership tension | Yes — DP-1/DP-5 |
| CR-07 | Real responses vs injection-only transport | Scope tension | Yes — DP-5 |
| CR-08 | Governance carriage vs execution | Already present | Yes — sequencing binding |
| CR-09 | Provider neutrality vs optimisation | Grammar policy | Yes — ruling required |
| CR-10 | Engine capability vs host authority (memory) | Ownership tension | Yes — DP-3 |
| CR-11 | Consensus/arbitration ordering | Gate ordering | Yes |
| CR-12 | Orphaned renderers | Retirement decision | Recorded; future ruling |
| CR-13 | Stub consolidation | Existing engine inflation | Yes — late stage |
| CR-14 | Determinism vs real outputs | Validation constraint | Yes — binding on wiring |
| CR-15 | CLI delegation vs policy consultation | Future ingress design | Recorded; out of scope |
| CR-16 | Hydration fidelity | Already present | Yes — precedes materialisation |
| CR-17 | `memory_outputs` without consumption | Mechanism gap | Subsumed by DP-3 |

**No conflict carries a resolution.** All seventeen remain open records awaiting tech-lead
ruling.
