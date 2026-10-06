# M.5 Candidate Structure

| Field | Value |
| --- | --- |
| Status | DISCOVERY ARTEFACT — RECOMMENDATION ONLY, NOT AUTHORISED |
| Date | 2026-10-01 |
| Tranche | HITL-3 / Batch M — M.5 tranche opening (discovery mode) |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Mode | Discovery and analysis only — this document **recommends** a candidate structure; it authorises no stage, no decision, and no implementation. Nothing herein takes effect without explicit tech-lead ruling. |

> **Path convention.** All paths are repository-relative; line references re-verified against
> the working tree on 2026-10-01 unless marked *prior-verified*. Evidence base:
> `m5-discovery-report.md`; tensions: `m5-conflict-register.md`; ownership lens:
> `m5-ebap-conformance-assessment.md`.

---

## 1. Working Objective (Provisional, Restated)

> Transform Persona specifications into provider-executable cognition requests and return
> real model-mediated responses through the EBA-P bridge.

Evidence assessment (discovery §2): the chain mechanics exist end-to-end except one missing
core — provider execution. The objective is feasible. Three objective-refinement questions
ride on the decision packages below (§5).

---

## 2. Stdlib Persona Execution — Completion-Criterion Assessment

The directive asks whether the following is a reasonable M.5 completion criterion:

> Any valid standard-library persona → can be materialised → can be projected → can be
> rendered → can be executed against a real provider → can return a real model-mediated
> response through the EBA-P bridge.

### 2.1 Chain mechanics — stage-by-stage

| Stage | State | Mechanics | Missing pieces |
| --- | --- | --- | --- |
| Materialise | Scaffolded | Delegated resolution exists (`cognition/engine/runtime.py` :214–225); `PersonaDefinition.load_from_dict` and the hydration layer exist (`chorais/runtime/hydration.py` :645–663) | Hydration fidelity (CR-16 — sole production caller omits `persona_effective_ir`, `chorais/cli/runtime_cli.py` :320); behaviour_config absent from stdlib-IR materialisation (`cognition/registry/chord_adapter.py` :120–128); adapter hardcoding (R11 #5) |
| Project | Exists | `PersonaPromptBuilder.build` (`cognition/prompt_builder/persona.py` :31–109); S6 query lineage intact (:61–65) | None blocking; projection is exercised, not redesigned |
| Render | Exists | `cognition/provider/render.py::render_text_prompt` :7–32, invoked inside provider clients | None blocking; renderer-pair disposition separate (CR-12) |
| Execute | **Absent** | Two real client families exist; the delegated seam reaches neither (discovery §5) | The entire execution core — gated on DP-1 (mechanism) and DP-5 (transport); governance annotation must land with it (CR-08) |
| Respond (real) | Absent (echo only) | Contract family reserves the needed fields (`cognition/engine/runtime.py` :247–248) | Interpretation surface; determinism re-affirmation (CR-14) |

### 2.2 Feasibility verdict

**Feasible — with the pivotal decision ruled first.** Every stage except execution has
existing, verified mechanics; the execution core is a wiring decision constrained by an
already-answered authority ruling (WS-G #20: consume the existing runtime execution
environment), not a green-field build. The criterion is a reasonable M.5 completion
definition, subject to:

- DP-1 (execution mechanism) — the pivotal ruling;
- DP-5 (transport scope) — decides whether "real provider" means wire-format or mock/injected
  for M.5 closure;
- CR-16/CR-08 repairs landing before or with the stages that need them;
- CR-09 remaining unresolved-as-grammar (routing stays contract-owned) unless ruled
  otherwise.

### 2.3 Validation strategy for the criterion

Per standing M.4 conventions, at minimum: **unit tests** (per-surface contracts),
**integration tests** (seam-to-seam), **golden tests** (happy paths), and **dark tests**
(failure modes, bad inputs, errors — actively testing rejections: unknown keys, identity
mismatch, ungoverned-vs-governed call sites, provider absence). Invocation convention:
`FASTLANE_SLA_SEC=8` prefix for timeout control; `--max-workers 8 --only-failures` for
multiplexed, failure-focused output — noting the recorded S2-era observation that 8-worker
runs showed saturation behaviour (scoped validations preferred under load; observation only,
no runner-tuning activity). The R-2 determinism re-affirmation is a mandatory validation
gate of the execution-wiring stage: identical inputs must still produce identical bridge
identities and replay artefacts, with model output explicitly classified as the probabilistic
residue.

---

## 3. Candidate Stage Sequence (Derived from the WS-G Gates)

**Recommendation only.** The ordering below is *forced* by the recorded dependency gates, not
preference: fabrication repair cannot precede provider execution (WS-G #7 ← #8); consensus
cannot precede real outputs (#9 ← #7); arbitration needs both plus D-9 (#10); stub
consolidation requires individual rulings and is retirement-shaped (#17).

### M.5.1 — Persona Materialisation

- Scope: make a valid stdlib persona fully materialisable for cognition execution — repair
  hydration fidelity (CR-16; WS-G #12), retire adapter hardcoding (R11 #5; WS-G #11,
  M-S9 family), establish behaviour_config carriage for stdlib-IR personas
  (`cognition/registry/chord_adapter.py` :120–128).
- Gates satisfied: #11, #12.
- Dark-test focus: malformed persona references, hydration key mismatch, unknown behaviour
  fields.

### M.5.2 — Prompt Projection and Provider Request Assembly

- Scope: engine composes the provider request from the materialised persona and execution
  context through the existing boundary contracts; response-contract evolution begins
  (reserved fields gain real semantics — CR-14 classification split enforced).
- Gates: begins #7-dependent work; respects DR-S6 lineage and the no-prompt-redesign
  constraint (projection exercised, not re-architected).
- Dark-test focus: contract-shape violations, query-lineage absence, V1 vocabulary
  violations.

### M.5.3 — Provider Execution Wiring

- Scope: per DP-1's ruling, connect the delegated seam to provider execution through the
  existing host authority (`chorais/runtime/provider_runtime.py::invoke_provider` :239–340);
  per DP-5's ruling, the transport reality for M.5 closure; governance annotation lands with
  or before this stage (CR-08; WS-G #15; D-5 post-boundary).
- Gates: satisfies #8 (the pivotal stage); unblocks #7.
- Dark-test focus: provider absence (`ProviderSelectionRuntimeError`), ungoverned call-site
  behaviour, identity echo under real execution, replay drift detection (:738–778 ordering),
  retry/fallback paths (`ProviderExecutionRuntime.invoke_request` :84+).

### M.5.4 — Consensus, Arbitration, and Governance Activation

- Scope: real outputs feed real consensus aggregation (WS-G #9); persona-level arbitration
  invoked (WS-G #10; `cognition/governance/arbiter.py` :28–51 gains its caller); D-9
  escalation mapping ruled via DP-2 (ARBITER resolution vs §16.25.2 — CR-05).
- Gates: #9, #10, #15 completed here if not consumed earlier.
- Dark-test focus: veto threshold behaviour on real dissent, escalation paths, authority
  violations (`AuthorityViolation`), redaction/rights enforcement.

### M.5.5 — Stub Consolidation and Retirement Hygiene

- Scope: disposition of `cognition/engine/__init__.py` stubs per WS-G #17 — **individual
  rulings per stub**, each accompanied by the standing retirement evidence standard
  (caller/connection counts, purpose, for/against evidence; the tech lead decides);
  TAB indentation fold-in (WS-G #18); orphaned-renderer disposition if ruled (CR-12).
- Gates: #17, #18.
- Dark-test focus: N/A — retirement-evidence review is the artefact.

**Sequencing rationale:** M.5.1 is prerequisite fidelity work that touches no execution;
M.5.2 prepares the request shape; M.5.3 is the pivotal execution stage and the highest-scrutiny
point (the S3 precedent); M.5.4 activates the cognitive machinery on real outputs; M.5.5 is
closure hygiene that must not gate the objective. Alternative orderings that violate the
gates (e.g. repairing fabrication before execution exists) would manufacture placeholder
semantics — the exact anti-pattern M.4 retired.

---

## 4. Validation Requirements (Tranche-Level)

At minimum, per stage: unit, integration, golden (happy paths), and dark (failure modes,
bad inputs, errors) tests; plus per the M.4-established tranche package: mutation inventory,
validation report, rollback verification, session-log updates, and pause-for-review after
each stage (no self-authorisation of the next stage). The determinism re-affirmation (CR-14)
is a distinct, explicit validation gate on M.5.3.

---

## 5. Decision Packages for the Tech Lead

No decision is taken here. Each package states the question, the live options, and the
evidence bearing on each — for/against, without bias, per the standing principles.

### DP-1 — Execution mechanism under the one-authority rule *(pivotal)*

- **Question:** How does delegated cognition obtain provider execution while provider
  authority stays with `invoke_provider` (R2/R3, WS-G #20 answered)?
- **Option A — host-execution-environment consumption:** the engine (or bridge) calls into
  the existing runtime execution environment (`ProviderExecutionRuntime.invoke_request`
  :84+) so the delegated path reuses the in-process path's pipeline — X.9, retry/fallback,
  deterministic selection — without duplication.
  - For: strongest conformance with WS-G #20 and EBA-P anti-pattern avoidance; reuses
    verified machinery; rollback simple.
  - Against: deepens the coupling between the cognition package and the Chorais runtime;
    requires the boundary crossing to carry execution parameters (already present:
    `chorais/runtime/persona_executor.py` :563–661 build; `cognition/engine/runtime.py`
    :266–272 carriage) back out to the host.
- **Option B — engine-returns-request, host-executes:** the engine composes a
    provider-ready request and returns it; the host executes and hands back the response —
    possibly spanning two boundary crossings.
  - For: keeps the engine purely capability-shaped; no Chorais-runtime imports in cognition
    (preserves the S1 crossing baseline trivially).
  - Against: two-crossing latency and identity/replay complexity; the response envelope
    family would need a second exchange semantics — arguably a new contract family (which
    the DECOR E-analysis did not anticipate); risks fabricating a "provider request"
    representation that duplicates `_to_provider_request` (:811–862).
- **Evidence note:** the current delegated request already carries execution parameters and
  routing (Option A's carriage exists); the in-process path is the working reference
  (discovery §9).

### DP-2 — ARBITER resolution vs §16.25.2

- **Question:** May the bridge resolve `actor_type=arbiter` for D-9 escalation, given
  §16.25.2 defers cluster work and ARBITER/CLUSTER overlap in `ActorType`?
- Options: (i) admit ARBITER resolution now as a non-cluster actor; (ii) map escalation
  without bridge delegation (host-side escalation only); (iii) defer arbitration activation
  out of M.5.4 until cluster semantics are ruled.
- Evidence: bridge rejects ARBITER today (`cognition/engine/runtime.py` :222–225); D-9 maps
  escalation onto delegated arbitration; §16.25.2 defers cluster-scoped *everything*.

### DP-3 — Memory declaration disposition

- **Question:** Does M.5 activate `memory_outputs` declarations (requiring a D-4-compatible
  host write-path design first, WS-G #14) or defer the field's activation out of M.5?
- Evidence: field reserved and literal-empty today (:248); no host consumer
  (CR-10/CR-17); ROE-P classifies memory execution patterns as ECOS concerns; the in-process
  path already does D-4 values-in-context carriage (:563–661, :811–862).

### DP-4 — LC-M4-S6-INGRESS convergence ruling

- **Question:** Which ingress lineage does M.5's stdlib execution ride, and is a convergence
  ruling issued now or is M.5 restricted to the delegation seam?
- Evidence: S6 canonical lineage vs synthetic `user_intent` constructions
  (`cognition/cli/main.py` :65); standing constraint — no ingress repair without a future
  ruling. Restricting M.5 to the delegation seam is the conservative reading; convergence is
  separable.

### DP-5 — Transport wiring scope

- **Question:** Does M.5 closure require production transport for the Chorais real backends
  (Host-owned transport initiation per EBA-P), or does M.5 close against mock/injected
  backends with transport as a follow-on?
- Evidence: real wire-format backends exist; transport injection-only (CR-07); the objective
  says "real provider" — its plain reading favours wiring, but scope-deferral is defensible
  if the bridge mechanics are proven and the wiring is ruled as its own small stage.

### DP-6 — Stub consolidation sequencing

- **Question:** Does M.5.5 proceed per-stub with individual rulings (WS-G #17) as
  recommended, or is consolidation deferred to a dedicated retirement tranche with full
  evidence packages per the standing retirement principle?

### DP-7 (minor) — CR-09 grammar policy confirmation

- **Question:** Confirm routing remains contract-owned (no persona-authored provider
  selection; grammar unchanged; persona-carried provider keys either rejected loudly or
  ruled out of scope) — or direct grammar evolution.
- Evidence: no singular keywords in the grammar (`spec/chord.ebnf` :149–175); contract-level
  routing fully functional; downstream consumers of persona-carried keys UNCERTAIN (none
  found).

---

## 6. ROE-P Interaction Recommendation

**Recommendation: ROE-P is independent of M.5.** M.5 requires no RegistryObjectEngine,
ToolEngine, ProviderEngine, or CapabilityEngine, and no memory execution pattern from the
note. RegistryObjectEngine/ToolEngine/ProviderEngine/CapabilityEngine and memory execution
patterns are **future ECOS concerns**. M.5 exercises the existing R2/R3 provider authority and
the existing ProviderBackend protocol; ROE-P's Principle 4 (execution authority ≠ execution
implementation) is already embodied in that arrangement and will be exercised, not introduced,
by M.5. The note remains a recorded pre-ADR design input for the future ECOS mega tranche
(`docs/deliverables/ECOS/Registry-Object-Engines.md`).

---

## 7. Deferred Candidates (Recorded; Not M.5 Unless Ruled)

| Item | Deferral basis |
| --- | --- |
| Cluster work — all forms | §16.25.2; recorded, never implemented in M.4/M.5 |
| Prompt-projection architecture (Persona → CognitionContext → PromptProjection) | M.4 closure rulings; future cognition design |
| Ingress convergence (LC-M4-S6-INGRESS) | Requires future ruling; DP-4 scopes M.5 around it |
| Tool-use activation | WS-G #16 post-boundary |
| Memory write-path activation | DP-3; D-4-shaped design first |
| Orphaned renderer disposition | CR-12; standing retirement principle; tech-lead decision |
| Engine stub dispositions beyond M.5.5 | WS-G #17 individual rulings; may extend past M.5 |
| Governance-ingress policy consultation (Mode B) | DR-S7-1; future governance-ingress design |
| Production transport (if deferred by DP-5) | Follow-on stage |
| ECOS / ROE-P architecture | Future ECOS mega tranche |
| Provider-grammar evolution (ProviderIR/ProvenanceIR) | CR-09/DP-7 unless ruled |

---

## 8. Explicit Non-Authorisation

This document recommends and does not authorise. No stage in §3 is approved; no decision
package in §5 is resolved; no mutation of any kind is authorised by this artefact. The M.5
tranche remains sealed under M-S7 pending tech-lead review of the five discovery deliverables,
the CR-01 ratification-status confirmation, and rulings on the decision packages.
