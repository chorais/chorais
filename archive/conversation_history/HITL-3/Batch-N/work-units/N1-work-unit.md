# Work Unit — N1 — Production Transport Materialisation

Status: COMPLETE (2026-10-07 per system clock, work session N.6; reconciliation pending — assigned by fugue-reconcile at tranche close-out)
Unit ID: N1 (charter work-unit ID)
Tranche: HITL-3 Batch N — Production Cognition Materialisation (ACTIVE)
DECOR anchor: DECOR-X.9.1 (HITL-3 Successor Tranche Activation)
Model: .agents/skills/fugue-governance/work-model.md v1.0 (frozen baseline; Directive 1)
Record location: conversation_history/HITL-3/Batch-N/work-units/N1-work-unit.md
Results location: tests/results/HITL-3/Batch-N/
Opened: 2026-10-07 (per system clock; work session N.6)

---

## 1. Identity Summary

| Field | Value |
|---|---|
| Unit | N1 — Production Transport Materialisation |
| Charter origin | Batch M deferred item CR-07 / O-1 (routed: conversation_history/HITL-3/Batch-N/DECOR.md L59) |
| Tranche | HITL-3 Batch N (ACTIVE; opened 2026-10-06) |
| DECOR anchor | DECOR-X.9.1 (HITL-3 Successor Tranche Activation) |
| Status | COMPLETE (2026-10-07 per system clock, session N.6; reconciliation pending) |
| Record location | conversation_history/HITL-3/Batch-N/work-units/N1-work-unit.md |
| Results location | tests/results/HITL-3/Batch-N/ |
| Session | N.6 (session-log.md §6) |

## 2. Authority

### Charter authority (KNOWN)

Charter work unit N1 (user charter 2026-10-06, adopted verbatim as the authoritative tranche-definition package per A2; recorded session-log.md §4 L93; DECOR.md L32):

> **N1 — Production Transport Materialisation** (origin: Batch M deferred item CR-07 / O-1). Deliver: production provider transport integration; bridge cognition execution into real provider paths; validate governance consistency across production transport.

### A3 precondition decision (verbatim, KNOWN)

```text
Production transport wiring
APPROVED
```
(recorded verbatim: session-log.md §5 L206–207; precondition disposition session-log.md §3 L69 — PENDING-DECISION → RESOLVED BY DECISION; precondition source docs/design/cognition/m5s4f-decor-reconciliation.md §9 L172)

### A2 opening authorisation (binding context, verbatim extract, KNOWN)

```text
Batch N shall execute under the approved charter,
the inherited governance constraints,
and the Batch M closure and certification rulings.
```
(recorded verbatim: session-log.md §5 L194–201)

### Execution direction (KNOWN — user statement with date)

Tech lead, session N.6 opening (2026-10-07 per system clock, verbatim operative lines):

```text
Open N.6.

Select N1 Work Unit - Production Transport Materialisation.

Execute under the frozen baseline:

- Governance Core v1.0
- DECOR Model v1.0
- Work Model v1.0
- Execution Model v1.0

No methodology modifications.

Produce:

N1-work-unit.md
N1_PROCESS_REPORT.md

Append methodology observations to
FUGUE_BASELINE.md as FM candidates only.
```

### Boundaries inherited from prior authority (KNOWN)

- N.2 ingress-posture ruling (session-log.md §6 N.2, verbatim L307–337): governance metadata authoring is restricted to governance-decorated seams; "Any expansion beyond governance-decorated seams, including authoring governance metadata onto previously ungoverned execution paths, requires a separate authority decision" (L327–330). This unit does NOT consume or extend that grant; see §8 Open Decision 1.
- Behavioural-effect boundary (work-model §9; DECOR.md L86): any change that alters runtime behaviour on certified surfaces requires an authority decision before implementation. The declared implementation posture (§4) is additive-only; no certified surface is modified.

### Authority provenance tier

TIER-2 charter (session-log.md §1 L25); authority grants A2 + A3 verbatim above; no Tier-1 charter exists.

## 3. Traceability — Five Links

| Link | Content | Locator |
|---|---|---|
| Charter | N1 definition and deliverables | session-log.md §4 L93; DECOR.md L32 |
| Charter — authority | A3 "Production transport wiring APPROVED"; A2 binding context; N-R2 scope | session-log.md §5 L206–207, L194–201; §2 L37; DECOR.md L13 |
| DECOR | Routed item "Production transport wiring (CR-07 / O-1) → N1 — Adopted" | DECOR.md L59; source row docs/design/cognition/m5s4f-decor-reconciliation.md §9 L172; CR-07 row L142 |
| DECOR — constraints | Inherited constraints (Activation Default OFF; coverage before activation; traceability-first; governance metadata preservation; R-C5; ADR-RX separation; pause-and-ask; no speculative implementation); R-D6-0/DP-D7-2 boundary | DECOR.md L73–77, L86 |
| Work Unit | This document | conversation_history/HITL-3/Batch-N/work-units/N1-work-unit.md |
| Evidence | Code sites, Batch M records, validation results | §7 (code sites and provenance); §11 (results paths) |
| Reconciliation | Pending — assigned by fugue-reconcile at tranche close-out | (empty; never pre-filled) |

## 4. Scope

The unit delivers the production provider transport integration defined by the charter deliverables (§2, KNOWN), materialised as three additive outputs:

1. **Production transport (O1).** A production transport module in the provider package (chorais/chorais/providers/) implementing the M.5.3-ratified real-Ollama pattern as a `Transport` callable compatible with the existing conformant backend `OllamaLLMProviderBackend` (chorais/chorais/providers/ollama_llm.py L26–80; its default transport refuses loudly, L19–23). Ratified pattern semantics (KNOWN, from the evidence scripts): direct HTTP POST to `/api/generate`; non-streaming (`stream:false`); `think:false` carriage (thinking disabled for the thinking-capable gemma4 models — the repo client does not expose the parameter); `num_predict` completion-budget carriage; loud failures. Evidence: conversation_history/HITL-3/Batch-M/session-log.md §21.7 L6751–6755; m5s4b corpus script class docstring tests/results/HITL-3/Batch-M/m5s4b-provider-corpus.py L150–157.

2. **Production backend factory and registration (O2).** A configuration-driven factory + registration helper that builds `OllamaLLMProviderBackend(transport=...)` with the production transport and registers it into a `ProviderRegistry` (chorais/chorais/providers/registry.py L74–119) under a configured name — the missing production instantiation path. Registration remains opt-in: default hub construction (chorais/chorais/cli/runtime_cli.py L145–170 — stub backends; chorais/chorais/cli/exec_scena.py L67–77 — integration stubs) is untouched; a deployment gains a real provider path only by explicit configuration. This preserves Activation Default OFF and coverage-before-activation (DECOR.md L75).

3. **Governance-consistency validation (O3/O4).** Validation that the governed delegated chain (N2 ingress writer → `_build_delegation_request` governance carriage, chorais/chorais/runtime/persona_executor.py L723–745 esp. L742 → cognition artefact `governance.governance_contract`, cognition/engine/runtime.py L449–452 → CR-08 carriage gate, persona_executor.py L876–891 → `invoke_provider` X.9 provider gate, chorais/chorais/runtime/provider_runtime.py L248–265) holds end-to-end across the real production transport, including a LIVE delegated crossing against the real remote provider under the AC-1 posture (remote endpoint, never localhost; Batch M session-log §21.7 L6736–6746).

### Scope determination (INFERRED — reasoning stated)

CR-07's body ("Real responses vs injection-only transport — real responses achieved via evidence-script bridges; production transport wiring not performed", docs/design/cognition/m5s4f-decor-reconciliation.md L142) frames the gap as the absent production instantiation of the real-provider path; O-1 (docs/design/cognition/m5s3-implementation-report.md §8, L319–327) records the specific sub-case that the CLI Mode B ingress passes no transport. The charter cites "CR-07 / O-1" jointly. INFERRED: the unit's core deliverable is the production transport instantiation (CR-07 body); the CLI Mode B wiring sub-case requires governance carriage on a previously ungoverned execution path and is therefore outside the current authority boundary (§8 Open Decision 1). The interpretation is recorded for reconciliation review; it is not silently assumed.

## 5. Non-Goals

- **CLI Mode B transport wiring** — not implemented under current authority (§8 Open Decision 1); the CLI ingress (chorais/chorais/cli/cognition_integration.py L162–166) remains prompt-producing/transport-less, byte-identically (M.5.3 report §8 L319–327; TestModeBStubPath).
- **Governance-ingress expansion** — no governance metadata authoring beyond the N.2-ruling boundary; no universal all-context authoring (session-log.md §6 N.2 L316–330).
- **Client-family consolidation (CR-06)** — excluded from Batch N (DECOR.md L66; session-log.md §4 L124); the unit reuses the existing protocol-family backend and adds no second provider protocol, no second retry/fallback authority (D-M5.3-6/7 semantics remain: provider execution authority stays `invoke_provider`, DP-1).
- **Existing-surface mutation** — no modification of certified surfaces: `persona_executor.py`, `provider_runtime.py`, `execution_runtime.py`, `provider/backend/interface.py`, `cognition/engine/runtime.py`, CLI hub builders, or the legacy cognition client family (`cognition/provider/*`, dark-tested surface, O-2 ruling). Implementation is additive modules only.
- **Streaming, retry/fallback, routing changes** — none; transport is non-streaming per the ratified pattern; retry/fallback remain host authority (m5s3 report §4 D-M5.3-7, L187–193).
- **Reactive architecture (ADR-RX)**, memory integration, renderer retirement, stub consolidation, cluster work — Batch N non-goals (DECOR.md L50–53, L64–67).
- **No commits** without explicit user direction (N-S4).

## 6. Constraints

| # | Constraint | Source |
|---|---|---|
| C1 | Full-suite discipline; validation outputs → tests/results/HITL-3/Batch-N/ | N-S1 (session-log.md §2 L48) |
| C2 | Real-wired tests preferred; stub mixin precedent tests/mvp/scena/_snapshot_hub_stub.py | N-S5 (session-log.md §2 L52) |
| C3 | No unsolicited commits | N-S4 (session-log.md §2 L51) |
| C4 | Contradictions surfaced, never silently resolved | N-S6 (session-log.md §2 L53) |
| C5 | Pause-and-ask on uncertainty, incl. suspected specification staleness | N-S7 (session-log.md §2 L54) |
| C6 | No speculative implementation | N-S8 (session-log.md §2 L55) |
| C7 | Activation Default OFF; coverage before activation | DECOR.md L75 (inherited governance constraint; N-R5) |
| C8 | Traceability-first operation; governance metadata preservation; R-C5 | DECOR.md L75 |
| C9 | ADR-RX separation mandatory | DECOR.md L76 |
| C10 | Behavioural-effect boundary — certified-surface behaviour change requires prior authority | work-model §9; DECOR.md L86 |
| C11 | Documentation placement: results under tests/results/HITL-3/Batch-N/; no chord fixtures anticipated for this unit (no chord deliverable); docs/design/ changes are approval-gated | N-R7 (session-log.md §2 L42) |
| C12 | Minimum authorised blast radius: retrofit > rewrite; reuse > duplication; localised > wide-surface | execution-model §1 |

## 7. Evidence Recovered

### Identity and routing (KNOWN)

- Charter N1 deliverables verbatim: session-log.md §4 L93; DECOR.md L32. Routed item "Production transport wiring (CR-07 / O-1) → N1 | Adopted": DECOR.md L59, source row docs/design/cognition/m5s4f-decor-reconciliation.md §9 L172.
- CR-07 row (verified): "Real responses vs injection-only transport — Deferred — Real responses achieved via evidence-script bridges; production transport wiring not performed (M.5.3 O-1) → Batch N entry precondition" (docs/design/cognition/m5s4f-decor-reconciliation.md L142).
- Close-out precondition 2 (verified): "Production transport wiring decision (bridge → real provider in production path, M.5.3 O-1 / CR-07) — F-5 §9" (docs/design/cognition/m5s4f-close-out-report.md §5 L127); resolved by A3 (session-log.md §3 L69).

### Batch M O-1 provenance (KNOWN — namespace-colliding identifier)

- M.5.3's O-1 (authoritative for N1): "Mode B is NOT wired to a transport: `execute_delegation(provider_transport=None)` default keeps the prompt-producing stub path byte-identical; no CLI caller passes a transport; `TestModeBStubPath` pins this. Mode B provider routing remains the O-1 question from the M.5.2 report (future governance-ingress design)" (docs/design/cognition/m5s3-implementation-report.md §8, L319–327; disposition "Future ruling; not an M.5.3 defect").
- Colliding identifier (disambiguation): M.5.1's O-1 is a different item — "Cluster builders carry the same fabricated-constant defect class — deferred §16.25.2" (conversation_history/HITL-3/Batch-M/session-log.md §19.7 L6481–6482). Bare "O-1" is never cited alone (work-model §9).

### The ratified real-provider pattern (KNOWN)

- AC-1 demonstration: delegated chain executed twice across "the real bridge to the real remote provider (`http://192.168.68.86:11434`, never localhost; the script hard-fails on a localhost endpoint)"; exactly one real backend call per execution; full delegation carriage + CR-08 governance captured at the backend; X.9 persona and provider gates fired (conversation_history/HITL-3/Batch-M/session-log.md §21.7 L6736–6746).
- Thinking-model posture: the repo `OllamaClient` accumulates only the visible `response` field; the demonstration backend posts directly to `/api/generate` with `stream:false, think:false` (conversation_history/HITL-3/Batch-M/session-log.md §21.7 L6751–6755).
- Evidence-script embodiment: `OllamaRuntimeBackend` (conversation_history/HITL-3/Batch-M/m5s3-ac1-ollama-demo.py — script-local class, docstring L60–70) and `OllamaCorpusBackend` (tests/results/HITL-3/Batch-M/m5s4b-provider-corpus.py L150–157; m5s4d6-provider-corpus.py L215–224) — "New-protocol ProviderBackend bridging the canonical contract to Ollama… direct HTTP… non-streaming, loud failures… Mirrors the M.5.3-ratified OllamaRuntimeBackend". KNOWN: these classes exist only inside evidence scripts; no production module instantiates the pattern.

### Code sites (KNOWN — all verified against source this session)

- Delegated seam, transport always carried (D-M5.3-1 "one behaviour"): `PersonaExecutor._execute_via_delegation` builds and passes the host transport on the authorised delegated path (chorais/chorais/runtime/persona_executor.py L552–560).
- Transport construction and provider execution under host authority: `_build_delegation_provider_transport` (persona_executor.py L827–858); `_delegated_provider_execution` — CR-08 carriage gate L876–891, routing-drift gate L893–900, replay-echo-drift gate L902–917, provider request construction with delegation carriage L930–951, single-authority `invoke_provider` call L952.
- Governance carriage derivation: `_build_delegation_request` sets `governance_metadata=self._build_x9_persona_provider_metadata(context)` (persona_executor.py L742; "D-5: read-only governance envelope, same derivation the X.9 gate consumes"); cognition artefact carries `governance.governance_contract` from the request (cognition/engine/runtime.py L449–452, artefact metadata block L454–479).
- Provider execution authority: `invoke_provider` — X.9 provider gate L248–265, registry resolution L267, `ProviderExecutionRuntime().invoke_request` L283 (chorais/chorais/runtime/provider_runtime.py); backend resolution `registry.providers.get(name)` with loud failure (chorais/chorais/execution/provider/execution_runtime.py L140–156).
- Canonical backend contract: `ProviderBackend` protocol (invoke + capabilities, chorais/chorais/provider/backend/interface.py L27–59); `invoke_provider_backend` L71–123.
- Existing conformant Ollama backend with injectable transport: `OllamaLLMProviderBackend` (chorais/chorais/providers/ollama_llm.py L26–80) — `Transport` callable type L10; default transport `_missing_transport` raises `TypedProviderError` loudly L19–23; payload builds `stream` from request metadata L44, `options.temperature`/`options.num_predict` L45–48; response requires raw mapping with `response` string L72–77. KNOWN gap: its payload does not carry `think:false` (the parameter the ratified pattern requires for thinking-capable models) — carriage belongs to the production transport (pattern evidence §7 above).
- Production hub reality — stubs only: `build_runtime_hub` registers `_CliProviderBackend` (echo stub) for "openai-gpt4"/"google" (chorais/chorais/cli/runtime_cli.py L106–118, L145–170); `build_integration_hub` registers `_IntegrationProviderBackend` (chorais/chorais/cli/exec_scena.py L37–47, L67–77). The cognition CLI hub uses `RuntimeRegistryHubBuilder` workspace-overlay discovery (chorais/chorais/cli/cognition_integration.py L64–74) — no real provider adapter is shipped for it.
- CLI Mode B ingress is transport-less: `run_cognition_delegation` calls `CognitionEngineRuntime().execute_delegation(envelope.to_dict(), repo_root=…, runtime_hub=…)` with no `provider_transport` (chorais/chorais/cli/cognition_integration.py L162–166); it carries `governance_metadata={}` (L154–156) and bypasses `_execute_via_delegation` (where the N2 ingress writer lives, persona_executor.py L519–544).
- Governance enforcement semantics: X.9 contract — ungoverned metadata allowed (chorais/chorais/execution/x9_enforcement_contract.py L47–54), governed enforcement requires schema ≥ canonical L56–80, provider allowlist enforcement L82–92.
- Delegated provider-backed branch in cognition: `execute_delegation` provider branch L222–252; transport-less branch unchanged = Mode B (cognition/engine/runtime.py L190–254).

### Environment (KNOWN, verified 2026-10-07 per system clock)

- `http://192.168.68.86:11434/api/tags` — LIVE; model inventory includes `gemma4:12b` and `gemma4:26b` (the Batch M certification models). Live-provider validation is executable this session.
- `http://localhost:11434/api/tags` — connection refused (curl exit 7). Localhost is not a validation target; AC-1 posture (remote, never localhost) applies.

### Implementation (work session N.6, KNOWN)

- `chorais/chorais/providers/ollama_runtime_transport.py` — NEW additive module (O1/O2): `OllamaHTTPTransport` (ratified pattern at transport level — direct HTTP POST `<endpoint>/api/generate`; `stream:false`; `think:false` carriage; `num_predict` budget carriage with `DEFAULT_COMPLETION_BUDGET` fallback; loud `TypedProviderError` failures; injectable poster for deterministic tests); `build_ollama_provider_backend` (factory binding the existing conformant `OllamaLLMProviderBackend` — retrofit > rewrite, single provider protocol preserved); `register_ollama_production_provider` (opt-in configuration seam through the conformance-checked `ProviderRegistry.register_backend`).
- `tests/test_hitl_3_batch_n_n1_production_transport.py` — NEW validation suite (O3/O4): 18 tests — transport contract, factory/registration through the REAL `ProviderRegistry` and `ProviderExecutionRuntime._resolve_backend`, delegated-chain golden with recording-wrapper capture (Batch M corpus-evidence precedent), dark paths, and the reachability-gated LIVE crossing.
- No existing surface modified: certified delegated-provider surfaces, governance-ingress seam, artefact assembly seam, CLI hub builders, CLI Mode B ingress, and the legacy cognition client family are untouched (verified by the declared regression scope).
- Mutation discipline (execution-model §7): no duplication introduced (existing backend, registry, and transport-type surfaces reused); blast radius minimised (one module + one suite); N-S3 retrofit-over-rewrite honoured.

### Validation (work session N.6, KNOWN)

- Deterministic + dark: **17 passed, 0 failed** (tests/results/HITL-3/Batch-N/n1-production-transport-pytest.txt): ratified-pattern carriage (stream/think/num_predict default + override; endpoint preservation); loud refusals at the backend (error payload, non-mapping payload, poster failure — the ratified loud-failure semantics) and at the transport default poster (hermetic `urlopen` network failure); registration resolvable through the production resolution seam; unwired default backend still refuses loudly (Activation Default OFF); delegated golden — governance carriage captured at the backend request (canonical schema, governanceId, `actor_type` "persona" per D-M5.3-8, `delegation_counter` 1), ratified pattern at the wire, X.9 provider gate governed/accepted, provider_info recorded; persona-field budget (F-1, persona_executor.py L1316–1322) reaches the wire as `num_predict` verbatim; dark — CR-08 ungoverned refusal and X.9 allowlist block with ZERO transport calls, missing registration loud, transport failure loud never fabricated.
- LIVE provider (O4): **1 passed in 51.27s** (tests/results/HITL-3/Batch-N/n1-live-provider-validation.txt) — one real delegated crossing through the productised chain against `http://192.168.68.86:11434` (remote, never localhost), model `gemma4:12b`, persona-field budget 128: wire body carried `stream:false`/`think:false`/`num_predict:128`/prompt-with-query; governance carriage captured at the backend request; real model-mediated non-stub output with `done_reason` present; X.9 provider gate governed and accepted; host authority recorded. AC-1 mirror achieved WITHOUT a script-local backend — the first real-provider crossing through production code.
- Regression (O5, declared scope): **55 passed, 0 failed in 10.55s** (tests/results/HITL-3/Batch-N/n1-regression-pytest.txt) — M.5.3 provider-execution (23) + N2 governance-ingress (6) + M.5.2 request-assembly (26). Certified-surface non-interference verified.
- Structured evidence: tests/results/HITL-3/Batch-N/n1-production-transport-evidence.json (posture, authority chain, gates, live assertions, risk dispositions, verdict).
- Evidence limitation disclosed honestly: the live response TEXT is asserted-property evidence only (not persisted as an artefact) — improvement candidate recorded as FM (live-evidence artefact persistence).

### Inference (INFERRED — reasoning stated)

- The production seam gap is the absent production instantiation of the ratified pattern: `invoke_provider` → `ProviderExecutionRuntime._resolve_backend` resolves exclusively through `registry.providers`; production hubs register only stub backends; the only real-transport realisations live inside evidence scripts. Reasoning: every element of the chain was read at source this session (§7 Code sites); no production module constructs a network transport for any protocol-family backend; CR-07's body records the same conclusion at tranche level (L142).
- Wiring the CLI Mode B ingress requires governance carriage on a previously ungoverned path: the CLI carries `governance_metadata={}` (L154–156) and never passes through the N2 writer; with a transport injected, the CR-08 gate would refuse ungoverned execution loudly (persona_executor.py L876–891), so CLI wiring without a governance-ingress authority decision either fails loudly (behavioural regression on the ratified Mode B surface) or requires weakening CR-08 (prohibited). Reasoning: N.2 ruling boundary verbatim (§6 N.2 L327–330) + CR-08 gate semantics read at source.

### Unknowns (UNKNOWN)

- Whether the tech lead will authorise CLI Mode B transport wiring (and under what governance-ingress posture) — §8 Open Decision 1.
- ~~Whether `ProviderRegistry.register_backend` accepts registrations without explicit metadata extensions in all production hub paths~~ RESOLVED (work session N.6): the real `ProviderRegistry` accepted the production backend registration without metadata extensions (mirroring the runtime_cli stub registrations) and resolved it through `ProviderExecutionRuntime._resolve_backend` — empirically confirmed by tests/test_hitl_3_batch_n_n1_production_transport.py::TestFactoryAndRegistration.
- ~~N2-authored envelope `provider_allowlist` population on real personas~~ RESOLVED (work session N.6): the authored envelope carries `provider_allowlist` (N2 suite assertion; N1 golden/live crossings ran with `provider_allowlist: ["ollama"]`), and the X.9 provider gate enforced against it positively (governed/accepted) on both the deterministic golden and the live crossing.

## 8. Open Decisions

### Decision 1 — CLI Mode B transport wiring (O-1 sub-case) — OPEN (non-gating)

- Question: may the CLI cognition ingress (`run_cognition_delegation`) be wired to the production transport, and under what governance-ingress posture?
- Options:
  1. Wire the CLI transport together with a governance-ingress authorisation on the CLI path (separate authority decision required — N.2 ruling boundary, session-log.md §6 N.2 L327–330).
  2. Keep the CLI ingress prompt-producing/transport-less; record O-1's disposition at reconciliation as deferred with destination evidenced by the M.5.3 report ("future governance-ingress design", m5s3-implementation-report.md §8 L319–327) and the N.2 ruling boundary.
  3. Wire the transport with no governance carriage — the CR-08 gate then refuses every CLI delegated execution loudly (behavioural regression on the ratified Mode B surface; inconsistent with S7 acceptance "Mode A preserved, Mode B functional").
- Decision authority: Tech Lead.
- Non-gating rationale (execution-model §7): this decision does not block the unit's expected outputs (the delegated production path is the materialised capability), does not violate authority boundaries (it stays inside declared non-goals, §5), and does not invalidate validation evidence; its status is explicitly recorded here and in the session log. Flagged for reconciliation review alongside §4 Scope determination.

No other open decisions at unit creation.

## 9. Risks

| # | Risk | Status | Evidence |
|---|---|---|---|
| R1 | Scope interpretation — CR-07/O-1 read as "production transport instantiation (core) + CLI wiring (authority-gated slice)" | OPEN (declared interpretation, surfaced for reconciliation) | §4 Scope determination (INFERRED with reasoning); CR-07 row docs/design/cognition/m5s4f-decor-reconciliation.md L142; O-1 m5s3-implementation-report.md §8 L319–327 |
| R2 | Behavioural effect on certified surfaces | RESOLVED (none observed) | Additive posture held; declared regression scope 55/55 green (tests/results/HITL-3/Batch-N/n1-regression-pytest.txt); default hub builders and CLI Mode B ingress untouched |
| R3 | Live-provider availability | RESOLVED (executed) | Live crossing executed 2026-10-07, 51.27s (tests/results/HITL-3/Batch-N/n1-live-provider-validation.txt); the reachability-gated skip path was declared but not exercised (endpoint was LIVE at validation time) |
| R4 | Identifier collision — "O-1" exists in two Batch M namespaces (M.5.1 cluster fabricated-constants vs M.5.3 Mode B transport) | RESOLVED (disambiguated by citation discipline) | M.5.1: Batch-M session-log.md §19.7 L6481–6482; M.5.3: m5s3-implementation-report.md §8 L319–327; work-model §9 |
| R5 | `think:false` carriage necessity — thinking-capable gemma4 models can return empty `response` when the thinking channel consumes the budget | RESOLVED (validated at the wire) | Live crossing: thinking-capable `gemma4:12b` returned non-empty model-mediated output with `done_reason` present (tests/results/HITL-3/Batch-N/n1-live-provider-validation.txt); ratified pattern carriage confirmed |

## 10. Expected Outputs

| # | Output | Verification |
|---|---|---|
| O1 | Production transport module implementing the ratified pattern (direct HTTP `/api/generate`; `stream:false`; `think:false`; `num_predict` carriage; loud failures) as a `Transport` callable | Implementation reviewed against the ratified pattern evidence (§7); payload/behaviour asserted in tests |
| O2 | Configuration-driven backend factory + registration helper producing `OllamaLLMProviderBackend(transport=…)` registered into a `ProviderRegistry`; default hubs untouched | Registration/resolution tests; default hub builders unchanged (regression evidence) |
| O3 | Validation suite — deterministic (transport contract, payload carriage, registration, delegated-chain golden with injected transport) + dark (CR-08 ungoverned refusal with zero transport calls; X.9 allowlist block; provider absence loud; malformed response loud) | Suite green; results recorded |
| O4 | LIVE provider validation — full delegated crossing through the productised chain against the real remote provider (AC-1 mirror: governance carriage captured at the backend call; X.9 gates fired; one backend call per execution; D-8 replay echo; response envelope) | Live transcript + structured evidence; recorded only if the provider is reachable, else disclosed as a gap |
| O5 | Regression evidence — declared certified-surface scope re-run green | Scope: M.5.3 provider-execution suite + N2 governance-ingress suite (+ M.5.2 assembly suite); results recorded |
| O6 | Structured evidence artefact + session narrative | tests/results/HITL-3/Batch-N/n1-production-transport-evidence.json; session-log.md §6 N.6 |

Verification outcomes (work session N.6): O1 delivered (`ollama_runtime_transport.py` — ratified pattern at transport level, reviewed against §7 pattern evidence; carriage asserted in tests); O2 delivered (factory + registration helper through the REAL `ProviderRegistry`/`ProviderExecutionRuntime`; default hubs untouched — regression verified); O3 delivered (17 deterministic+dark tests green); O4 delivered (LIVE crossing 51.27s, AC-1 mirror through productised code, governance carriage captured at the backend request; response-text persistence disclosed as a limitation); O5 delivered (55/55 regression over the declared scope); O6 delivered (evidence JSON + session-log §6 N.6).

## 11. Evidence Requirements

- All validation outputs → tests/results/HITL-3/Batch-N/ (C1/N-S1; N-R7). Anticipated artefacts: `n1-production-transport-pytest.txt`, `n1-production-transport-evidence.json`, `n1-live-provider-validation.txt`.
- Real-wired tests preferred (C2/N-S5); injected-transport determinism tests are the stub-mixin-class precedent, the live crossing is the real-wired crown evidence.
- Every claim cites `<artefact path> <locator>`, verified at point of use (work-model §9).
- Validation gates (execution-model §4), declared for this unit: deterministic/unit, golden (delegated chain), dark (governance + failure paths), provider (live), regression (declared scope O5). Unused domains require no evidence.
- No chord fixtures required (no chord deliverable in N1; C11).
- No commits without explicit user direction (C3/N-S4).
- Session narrative → session-log.md §6 (execution-model §6); governance state → this unit.

## 12. Session Linkage and Mutation Record

- Work session N.6 (2026-10-07 per system clock): evidence recovery completed against source (§7 — all locators verified this session; M.5.1/M.5.3 O-1 collision disambiguated; remote provider reachability verified); this unit authored and transitioned Draft → Authorised → Active. Why — tech-lead direction to open N.6 and execute N1 under the frozen baseline (§2 Execution direction). Authority — charter N1 (session-log.md §4 L93) + A3 "Production transport wiring APPROVED" verbatim (§5 L206–207) + A2 binding context (§5 L194–201) + N.6 direction (session-log.md §6 N.6). State transitions: Draft (unit defined, this file) → Authorised (authority captured verbatim, §2) → Active (governs execution; all evidence produced belongs to it). Runtime code not yet mutated at authoring time.
- RECONCILED not attempted: the reconciliation link is assigned by fugue-reconcile at tranche close-out (§3); work-model §11 closure requires every open decision resolved/deferred/recorded and reconciliation is not an execution action (execution-model §8).
- Unit status: ACTIVE (implementation authorised and governing execution; not COMPLETE; not RECONCILED).
- Work session N.6 (2026-10-07 per system clock): N1 implemented and validated under the A3 grant. What — §7 implementation and validation evidence added; §7 Unknowns 2–3 resolved; §9 R2/R3/R5 dispositioned RESOLVED (R1 remains OPEN — declared interpretation for reconciliation); §10 O1–O6 dispositioned delivered; status ACTIVE → COMPLETE. Why — authorised implementation executed and evidenced. Authority — charter N1 (session-log.md §4 L93) + A3 "Production transport wiring APPROVED" (§5 L206–207) + N.6 direction (session-log.md §6 N.6). Evidence — tests/results/HITL-3/Batch-N/n1-production-transport-pytest.txt (17 passed); n1-live-provider-validation.txt (1 passed, 51.27s); n1-regression-pytest.txt (55 passed); n1-production-transport-evidence.json; session-log.md §6 N.6.
- Open decision retained: §8 Decision 1 (CLI Mode B wiring) remains OPEN — non-gating (execution-model §7: does not block expected outputs, does not violate authority boundaries, does not invalidate validation evidence; status explicitly recorded). Surfaced for reconciliation review alongside §4.
- RECONCILED not attempted (2026-10-07, honest disposition): the reconciliation link is assigned by fugue-reconcile at tranche close-out (§3) and R1 remains OPEN pending reconciliation review — forcing the transition would violate the work-model closure rule (§11) and the separation principle (execution-model §8).
- Unit status: COMPLETE (all expected outputs exist and are evidenced; awaiting reconciliation).