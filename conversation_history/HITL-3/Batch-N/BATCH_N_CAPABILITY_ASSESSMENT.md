# Capability Assessment — HITL-3 Batch N — Production Cognition Materialisation

**Tranche:** HITL-3 Batch N — Production Cognition Materialisation (ratified 2026-10-08; closure not exercised)
**Session type:** dedicated capability-assessment session — analysis only
**Date:** 2026-10-08
**Question:** “What can Chorais now do that it could not do before Batch N?”
**Status of this artefact:** created following the tech lead’s ratification (ratification-record.md, 2026-10-08). Post-ratification programme records are protected (DECOR.md L94); the creation of this record was explicitly directed by the tranche authority (user directive, 2026-10-08), recorded here as the approval that rule requires. This assessment is distinct from reconciliation (was the tranche executed correctly?), ratification (is the evidence accepted?), and the methodology review (did the governance models work?). It asks only: what is now actually possible.

**Discipline observed in this session:** no work unit opened; no tranche state modified; no governance model modified; no FM item created or modified; no closure, reconciliation, or ratification performed; no implementation performed; no other artefact created or modified. The session log was NOT appended — post-ratification protection (DECOR.md L94) reserves further session-log amendments for explicit approval; this record is the session’s sole output.

**Sources reviewed in full:** DECOR.md; reconciliation-report.md; ratification-record.md; BATCH_N_METHODOLOGY_REVIEW.md; FUGUE_BASELINE.md; work-units N1–N7; process reports N1–N7; cluster-materialisation-foundations.md; the runtime implementation tree (module dossiers read at source); tests/results/HITL-3/Batch-N/ (28 files, inventoried).

**Classification vocabularies used:**

- Evidence strength: **Exists** (the surface is present) → **Demonstrated** (behaviour executed and evidenced) → **Production Proven** (demonstrated on the real production path, including live provider execution).
- Lifecycle: **Planned** → **Implemented** → **Operational**.
- Area status: **NOT PRESENT / PARTIAL / OPERATIONAL / PRODUCTION PROVEN**.

**Path convention:** record citations use the display form `chorais/chorais/…`; on disk the core runtime is single-prefixed `chorais/…` (n7-foundations-derivation.py L14–17). Code paths below are disk paths; record paths are as stored.

---

# 1 Executive Summary

**Did Batch N materially advance the strategic objective? YES — the certified single-persona cognition runtime can now execute against a real remote provider through the productised code path, carrying governance metadata authored at the delegated seam, with outputs that are normalised, conformant, robustness-characterised, and handed off under a validated contract at coverage 1.0.**

- **Strongest advancement:** production transport + provider execution. Before Batch N, real-provider execution existed only as script-level demonstration with a script-local backend (AC-1 mirror, Batch M); Mode B was “not wired to a transport” (m5s3-implementation-report.md §8 L319–327 via N1-work-unit.md §7 L151). After Batch N, two live crossings executed through the REAL `ProviderRegistry` and `ProviderExecutionRuntime` resolution seam into a productised transport module (`chorais/providers/ollama_runtime_transport.py`) — N1: 51.27s against a remote Ollama host with governance carriage captured at the backend request (n1-live-provider-validation.txt); N6: a second executed live crossing with real-payload fidelity assertions (N6-work-unit.md §7 L214).
- **Most important remaining gap:** distributed cognition execution. No unfenced cluster-execution path exists through the MVP runtime — “what does not exist is any unfenced cluster-execution path through the MVP runtime” (cluster-materialisation-foundations.md §2.2 L69). Every stage of a Persona A + Persona B cluster chain fails loudly today: the executor is fenced (`runtime.surface.unsupported`), the actor resolver refuses non-persona actors, the CLI offers no `--cluster`. Batch N deliberately delivered preparation, not capability (N-R3, DECOR.md L14).
- **Overall judgement:** Batch N did exactly what its charter scoped — it materialised the certified runtime into a governed production capability within recorded authority boundaries, and it characterised the distributed-cognition gap precisely enough that the next tranche inherits an evidenced integration plan rather than a green-field problem (foundations record §2.2 L69: “an authority-gated integration event, not a green-field build”). The production capability is real but bounded: opt-in wiring (Activation Default OFF), one materialised provider family (Ollama HTTP), remote-LAN-only live validation, and a consumer-side observational analytics layer whose runtime-integration postures are deferred authority decisions.

---

# 2 Before / After Assessment

Per capability area: state before Batch N, state after, evidence, and the delta. Evidence only; figures quoted exactly from the records.

## 2.1 Production provider transport

- **Before:** Batch M certified the single-persona runtime; real-provider validation was achieved with a script-local backend (“AC-1 mirror achieved WITHOUT a script-local backend — the first real-provider crossing through production code” is Batch N’s N1 result, N1-work-unit.md §7 L188). The M.5.3 exit precondition O-1 recorded Mode B as unwired (N1 §7 L151).
- **After:** `OllamaHTTPTransport` (direct HTTP POST `/api/generate`, `stream:false`, `think:false`, `num_predict` budget carriage, loud `TypedProviderError` failures, injectable poster), `build_ollama_provider_backend`, and opt-in `register_ollama_production_provider` through the conformance-checked registry (`chorais/providers/ollama_runtime_transport.py`, N1 §7 L180). Two live crossings through the production resolution seam: N1 “1 passed in 51.27s” (n1-live-provider-validation.txt) and N6’s executed live crossing with real-payload fidelity (N6 §7 L214). Regression 55/55 (N1 §7 L189); 316/316 declared regression incl. all Batch N suites (N6 §7 L215).
- **Capability delta:** real-provider execution moved from script demonstration to **Production Proven** productised capability. Blast radius discipline held: one module + one suite; zero certified-surface edits (N1 §7 L182–183).

## 2.2 Governance carriage

- **Before:** X.9 provider-gate enforcement existed (Batch M); no production ingress writer — the governance-ingress writer was a Batch M deferred item (R5 / CR-08, DECOR.md L60); within one crossing the persona gate was ungoverned and only the provider gate governed (N2 §7 L207 suite coverage).
- **After:** canonical envelope family (`chorais/governance_metadata_family.py` — `CANONICAL_GOVERNANCE_SCHEMA_VERSION = "chorais-governance:1.0.0"`, loud refusal on legacy fields) plus the opt-in writer at the delegated seam (`PersonaExecutor._execute_via_delegation` L520–541 authors `context.metadata["governanceMetadata"]` only when absent; N2 §7 L202–203). Validation: “**Combined 125 passed**” (n2-governance-ingress-pytest.txt) covering authoring, carriage round-trip, persona-gate-ungoverned → provider-gate-governed within one crossing, preservation, fidelity, allowlist enforcement (X9.E002), and persistence across a second crossing (N2 §7 L207). Carriage captured at the backend request during both live crossings (N1 §7 L188; N6 §7 L214). Consumer-side conformance: “**672/672** corpus rows conform (ok ∧ canonical schema ∧ legacy-free)” (N4 §7 L184).
- **Capability delta:** governance metadata went from gate-enforced-only to **authored-at-source, carried end-to-end, and conformance-checked** — Demonstrated, with Production Proven carriage capture on the live path.

## 2.3 Structured consumption

- **Before:** the F-2 empirical base existed as recorded analysis (336 + 336 rows) in Batch M methodology records; no extraction code existed.
- **After:** `chorais/runtime/structured_consumption.py` — `classify_output`, `classify_field`, `extract_structured`, `StructuredProjection`, `repair_probe` (observational-only, ruling C-2 posture, N3 §4 L94, §7 L156). “**32 passed in 0.21s**”; F-2 corpus replay matches the recorded analysis exactly over both ledgers — “model-a 336 rows, strict JSON 147 (0.4375), containers {json 147, json-malformed 7, markdown-labelled 146, markdown-light 10, prose 26}; model-b 336 rows, strict JSON 165 (0.4911), containers {json 165, json-malformed 2, markdown-labelled 131, markdown-light 1, prose 37}” (N3 §7 L133, L157); consumer-facing contract delivered (structured-consumption-contract.md).
- **Capability delta:** the empirical base became an executable consumer capability — **Demonstrated** at exact-replay fidelity over 672 rows.

## 2.4 Output conformance

- **Before:** no conformance module; malformed-response behaviour existed only as the Batch M dark-precedent test (`TestDarkMalformedResponseHandling` L463–483, FUGUE_BASELINE.md §5 L151).
- **After:** `chorais/runtime/output_conformance.py` — `conform_output`, `normalise_output` (pinned AS-OBSERVED to `PersonaExecutor._normalize_response`, persona_executor.py L1226–1239), `check_provider_response_contract`, `check_governance_envelope`, `classify_declared_fields`, `summarise_field_conformance` (N4 §7 L181). “**61 passed in 1.02s**”; F-2 oracle replay parity derived independently — “model-a present=958 partial=100 absent=55; model-b 828/196/89; observations 1113 each — derived, not copied” (N4 §7 L183); 672/672 corpus conformance (§7 L184); contract delivered.
- **Capability delta:** new capability — outputs can now be mechanically checked against the provider-response contract, the governance envelope, and the declared-field baseline. **Demonstrated.**

## 2.5 Parsing robustness

- **Before:** the repair probe existed as Batch M methodology (ported verbatim, provenance quoted at structured_consumption context); no consumer-side robustness module; no failure taxonomy; no robustness reporting.
- **After:** `chorais/runtime/parsing_robustness.py` — `recover_json` (syntactic viability only; `semantic_guarantee` always `False`, L114), `classify_parse_failure`, `robustness_report`, `failure_mode_summary` (N5 §10 L225). “**51 passed in 0.56s**”; three-oracle replay exact — F corpus (a: 147/0/7/146/10/26; b: 165/0/2/131/1/37; repair-probe ok on exactly 1 of 9 malformed rows), D-6 recorded oracle (json 111 / malformed 4 / truncated 39 / md-labelled 143 / md-light 9 / prose 30; repair 29 of 39 truncated), full 1012-report failure-mode summary (N5 §4 L99, §7 L159–L164); first-time failure-class derivation “aggregate 52 = {unterminated-string 31, unbalanced-delimiters 16, invalid-syntax 5}” (N5 §7 L186); “1008/1008 materialised-cell byte-identity and normalisation identity” (N5 §10 L228); contract delivered.
- **Capability delta:** new capability — consumers can classify, recover (syntactically), and summarise failure modes over production-shaped output. **Demonstrated.**

## 2.6 Handoff contract

- **Before:** validated design only — “VALIDATED (F-3, 2026-10-06)… Still design-only: no runtime adoption authorised” (docs/design/cognition/m5s4e-response-handoff-contract.md L9, via N6 §2 L64–69).
- **After:** `chorais/providers/completion_handoff.py` (`COMPLETION_METADATA_FIELDS`, `derive_completion_metadata`; absence semantics — “no fabrication”, completion_handoff.py L31–39), bridge carriage in `ollama_llm.py` (`budget_sent` extracted once so wire `num_predict` and metadata `completion_budget` share one source), wrapper merge in `persona_executor.py` (Chorais-assigned identity wins on collision) (N6 §7 L206–208). “**25 passed, 0 failed**” incl. an executed live crossing with real-payload fidelity (`done_reason` verbatim vs `raw_output`, derived fields agree, budget 128, container parity consumer-side — N6 §7 L214); verification against the Batch M design outputs: “**672/672 rows all-fields-match; 4704/4704 field checks; 0 mismatches; coverage 1.0** on both models” — replayed **through the runtime implementation itself** (n6-handoff-derivation-evidence.json); declared regression 316/316 (N6 §7 L215, L217); response-handoff-contract.md delivered.
- **Capability delta:** design → **Production Proven** implementation with corpus-level verification through the shipping code.

## 2.7 Cluster cognition

- **Before:** the cluster stream was deferred (CR-05, CR-11, O7); `ChorusExecutor` fenced; cluster-actor identity explicitly deferred (“no cluster-specific identity work, no cluster-specific test scenarios”, Batch M session-log §16.25.3, via foundations record §5.2 L148).
- **After:** a planning-only foundations record (D1–D6) with a 52/52 mechanical grounding matrix and documented activation criteria A–H (cluster-materialisation-foundations.md §2–§7). **Zero runtime code** — “This unit mutates no runtime, cognition, or parser code” (N7-work-unit.md §2 L102); the fence and refusals are unchanged and binding.
- **Capability delta:** from uncharacterised deferral to precisely evidenced readiness. Execution capability unchanged — **NOT PRESENT, by recorded design** (N-R3, DECOR.md L14).

---

# 3 Production Cognition Capability

**Can production cognition now operate? Yes — within recorded boundaries.** Sub-area classification:

| Sub-area | Status | Justification (evidence) |
|---|---|---|
| Transport (real provider HTTP execution) | **PRODUCTION PROVEN** | Two live crossings through the productised chain against a real remote provider (192.168.68.86:11434; localhost connection-refused — the remote host is the only live target, N1 §7 L175–176): N1 51.27s with wire-body fidelity (`stream:false`, `think:false`, `num_predict:128`) and real model-mediated output with `done_reason` present (N1 §7 L188); N6 executed live crossing with real-payload fidelity (N6 §7 L214). Regression 55/55 + 316/316. |
| Provider execution (resolution seam → backend protocol) | **PRODUCTION PROVEN** | The live crossings traversed the “REAL ProviderRegistry and ProviderExecutionRuntime (the production resolution seam)” (N1 test docstring, test_hitl_3_batch_n_n1_production_transport.py L18–19); delegated-chain golden; X.9 provider gate “governed and accepted” on the live crossing (N1 §7 L188). |
| Governance carriage on the production path | **OPERATIONAL** | Authoring at the delegated seam suite-proven (125 combined; persistence across second crossing, N2 §7 L207); carriage **captured at the backend request** during both live crossings (N1 §7 L188; N6 §7 L214). Depth caveat: the N2 suite itself never ran live, and live carriage was captured as property assertions, not persisted artefacts (N1 §7 L191). |
| Contracts (consumption / conformance / robustness / handoff surfaces) | **OPERATIONAL** (handoff element PRODUCTION PROVEN) | All four surfaces implemented and replay-validated; the handoff family additionally proven live (N6 §7 L214) and through-implementation at coverage 1.0 (672/672, 4704/4704, N6 §7 L217). The consumer trio is observational-only by recorded posture (ruling C-2) — a deliberate boundary, not an absence. |
| Output production (real model-mediated outputs) | **PRODUCTION PROVEN** (bounded) | Real outputs produced and asserted on live crossings; caveat: response text was asserted-property evidence only, not persisted as an artefact (N1 §7 L191 — recorded improvement candidate). |

**Bounded by (all recorded, none hidden):** opt-in wiring — Activation Default OFF preserved; the unwired default “refuses loudly” (N1 §7 L187); one materialised provider family (Ollama HTTP; mock/openai/vllm/lmstudio backends exist in the registry family but only the Ollama transport is production-materialised); single live model (`gemma4:12b`, budget 128; the environment also listed `gemma4:26b` — untested, N1 §7 L175–176); consumer-side analytics not runtime-integrated (posture forks deferred, §8 of N3/N4/N5).

**Overall: OPERATIONAL, with the transport / provider-execution / handoff elements PRODUCTION PROVEN.** The charter question “Can the certified cognition runtime operate as a governed production capability?” is answered by demonstrated behaviour, not aspiration.

---

# 4 Governance Capability

Assessed on demonstrated behaviour only — can governance metadata be authored, transported, received, consumed, and audited under real execution?

| Capability | Demonstrated? | Evidence |
|---|---|---|
| **Authored** | **Yes — opt-in at the production-decorated seam** | Writer at `PersonaExecutor._execute_via_delegation` L520–541; envelope built only when an authoritative `governance_schema_version` exists — otherwise None, so the CR-08 refusal stays loud (N2 §7 L202). Bounds: the N.2 posture ruling authorises “opt-in at the production-decorated seam” only; “any expansion beyond governance-decorated seams… requires a separate authority decision” (session-log §6 N.2; N2 §2 L90–119). Universal all-context authoring is NOT authorised and NOT implemented. |
| **Transported** | **Yes** | `context.metadata["governanceMetadata"]` travels the delegated request; carriage round-trip proven in-suite; captured at the backend request on both live crossings (N1 §7 L188; N6 §7 L214). |
| **Received** | **Yes** | At the provider-execution layer: the X.9 gate runs on every `invoke_provider` crossing (provider_runtime.py L248–265) and was “governed and accepted” live (N1 §7 L188); allowlist enforcement demonstrated (block + X9.E002, N2 §7 L207). |
| **Consumed** | **Yes** | `check_governance_envelope` (output_conformance.py L188–220) validates the envelope family; corpus conformance “672/672 (ok ∧ canonical schema ∧ legacy-free)” (N4 §7 L184); legacy-field refusal semantics loud (`ensure_canonical_governance_metadata` ValueError, governance_metadata_family.py L33+). |
| **Audited** | **Partially** | Positive: trace event `persona.governance_ingress.authored` emitted (persona_executor.py L529–541); persistence proven — “second crossing persona gate governed” (N2 §7 L207); X.9 session-log gate on every crossing. Limits: response-side governance outcomes recorded as `{}` on the provider-backed path (N4 §9 R6, documented); no multi-crossing live audit artefact exists; the repo-wide legacy-field census is unknown — “Whether any production surface still emits legacy governance fields — not established” (N2 §7 L215). |

**Verdict:** the governance chain author → transport → receive → consume is Demonstrated end-to-end, with live-path capture recorded twice. Audit depth is the weakest link and is disclosed as such, not absorbed.

---

# 5 Structured Consumption Capability

Can outputs now be extracted, consumed, validated, replayed, and compared with demonstrated fidelity? **Yes — at corpus-exact fidelity, consumer-side.**

- **Extracted:** six-class container taxonomy (`json`, `json-malformed`, `markdown-labelled`, `markdown-light`, `prose`, plus truncation classes in the robustness layer) via `classify_output` / `extract_structured` (structured_consumption.py L139–181, L338–381); declared-field classification via `classify_field` (L204–277).
- **Consumed:** `StructuredProjection` (L280–319) gives consumers a deterministic projection; the consumer-facing contract (structured-consumption-contract.md §1–§8) records the surface.
- **Validated:** F-2 replay exact on both accepted Batch M ledgers — container distributions and strict counts match the recorded analysis exactly, “672 rows”, verdict “ADOPTION FIDELITY CONFIRMED” (n3-structured-consumption-evidence.json `f2_corpus_replay`; N3 §7 L157).
- **Replayed:** the declared-field baseline reproduced by derivation, not copying — “a: 958/100/55 of 1113; b: 828/196/89 of 1113”, verdict “ORACLE FIDELITY CONFIRMED” (N4 §7 L183); robustness oracles reproduced exactly across three bases (F, D-6, 1012-report) with “probe/recovered parity 0 mismatches” and “1008/1008 materialised-cell byte-identity” (N5 §10 L228).
- **Compared:** same-construction parity (two call sites of one construction, 0 mismatches — n5-recovery-derivation-output.txt); machine-oracle through the runtime implementation itself (4704/4704 field checks, N6 §7 L217); live container parity consumer-side at the N6 crossing (N6 §7 L214).

**Fidelity verdict:** exact where oracles exist. **Limits (disclosed):** the layer is consumer-side and observational-only — it never gates execution (ruling C-2; structured_consumption.py L16–21); runtime-carriage posture is an OPEN authority fork (N3 §8 L172–184); `done_reason` fidelity caveats documented (N3 R3; N5 R5); recovery is syntactic viability only — “semantic_guarantee always False” (parsing_robustness.py L114), so no semantic-recovery claim is available or made.

---

# 6 Contract Capability

Can the implemented contract surface support future orchestration?

- **Completeness:** the validated seven-field family is implemented — provider-verbatim (`done_reason`, `completion_tokens`, `prompt_eval_count`), host-known (`completion_budget`), host-derived (`truncated`, `completion_status`, `container_type`) — with absence semantics: fields are emitted only when their sources exist; `failed` never emitted (completion_handoff.py L31–39). Coverage against the Batch M validated design: 1.0 on both models (672/672 rows, 4704/4704 field checks, 0 mismatches, N6 §7 L217).
- **Interoperability:** demonstrated cross-module reuse — `container_type` via the shared F-2 classifier (N3 ↔ N6, D1 resolved by charter authority, N6 §8 L222–231); N5 composes N3+N4 (N5 §10 L225); `check_governance_envelope` validates the N2 envelope family; the handoff family attaches at `PersonaResult.provider_metadata` through the executor wrapper merge.
- **Known limitations (recorded):** `budget_source` deferral stands (validated design §5 L81; N6 §8 D3); D-M5.3-4 raw-output carriage preserved deferred (N6 §2 L83); the exact-shape residual — “Whether any surface outside the audited suites pins exact metadata shapes in a way the regression run would not catch” — is UNKNOWN-but-tested, with the S4-integration assertion (L284–292) identified as the only exact-shape assertion repo-wide (N6 §7 L200–202; the compaction handoff claim to the contrary was falsified and disclosed, N6 §7 L189); response-side governance outcomes `{}` on the provider-backed path (N4 R6).
- **Demonstrated use:** the live crossing exercised the family end-to-end with real payload fidelity and consumer-side container parity (N6 §7 L214); regression 316/316 including the S4-integration exact-shape assertion held (N6 §7 L215).

**Orchestration readiness verdict:** the surface provides exactly the decision inputs an orchestrator needs — retry/continuation signals (`truncated`, `completion_status`, `done_reason`), budget accounting (`completion_budget`, `prompt_eval_count`, `completion_tokens`), and routing/classification (`container_type`) — under deterministic, absence-safe semantics. What is **not** demonstrated is any orchestration consumer: every use to date is validation. The surface is ready; the consumer does not exist yet. Claiming “orchestration-enabled” would be **Implemented**, not **Operational**.

---

# 7 Cluster Cognition Capability

**Special section — demonstrated capability only.**

**Question: can Chorais today create Persona A + Persona B → cluster execution → coordinated outputs → forwarded results → governed traceability?**

**No. The chain breaks at its first execution step, and every subsequent step has no surface to execute on.** The certified MVP runtime surface is single-persona (foundations record §2.1 L40); “what does not exist is any unfenced cluster-execution path through the MVP runtime” (§2.2 L69). Declaring a cluster is possible; executing one is impossible today.

Stage-by-stage:

| Stage | Status today | Blocking evidence |
|---|---|---|
| Declare Persona A + Persona B (cluster definition) | Exists | `ClusterDefinition` loader implements full schema validation (`load_from_dict` L27–70, `to_dict` L72–92 — cognition/cluster/model.py); `ClusterModel.persona_ids`/`weights` declared (engine/contracts.py L38–48); stdlib clusters at 1.0.0 incl. arbiter, divergent_explorer, mediator, outcome_reviewer, synthesiser (foundations §5.1 L140). |
| Route the cluster actor into execution | **Fails loudly** | Actor resolver: “Non-persona actors fail loudly (S7: cluster/arbiter actors are deferred or separately ruled)” (engine/runtime.py L350–355, foundations §2.1 L60); CLI: “`--cluster` is not offered… the bridge’s PersonaModel check rejects non-persona actors loudly” (cognition_integration.py L26–30, foundations §2.1 L61). |
| Execute cluster fan-out | **No surface** | “No fan-out execution exists” (foundations §5.2 L148); `ChorusExecutor` is a fenced placeholder raising `UnsupportedRuntimeSurfaceError` (code `runtime.surface.unsupported`; supported surfaces are only ScenaRuntime / ExecutionEngine / DefaultTraceAuditor — chorus_executor.py L1–18, surface_fence.py L6–25, foundations §2.1 L42–43). |
| Coordinate outputs (agreement) | **No surface** | “Absent: any consensus surface over cognition outputs (multi-actor response agreement)” — consensus machinery exists only “scoped to registry and federation state (not cognition outputs)” (foundations §4.2 L114, §4.3 L123). |
| Arbitrate / forward results | **No surface** | The arbiter skeleton has implemented policy machinery but “Absent: any wiring that routes cluster or arbiter actors through execution” — “Future activation work would implement the arbiter evaluation path” (foundations §3.3 L102); today “nothing is dispatched, no arbiter is invoked” (§3.2 L98). |
| Governed traceability on the cluster path | **No path to carry it** | Activation criterion C requires governance carriage operational on the cluster execution path (foundations §7 L173) — the N2 pattern exists for the single-persona delegated path; no cluster path exists to extend it. |

**Complete blocker inventory, each classified:**

| # | Blocker | Classification |
|---|---|---|
| 1 | Cluster activation authority absent — “Cluster activation is NOT APPROVED (A3)… Any activation work requires separate authority” (DECOR.md L14, N-R3); still in force after ratification (ratification-record.md lifts no pauses) | **Authority** |
| 2 | `ChorusExecutor` body is a placeholder; unfencing is “a certified-surface behaviour change requiring its own authority event, separate from any activation grant” (foundations §7 L177) | **Authority** (the unfencing act) + **Missing Implementation** (the executor body itself) |
| 3 | Actor resolver refuses non-persona actors (engine/runtime.py L350–355) — deferred by §16.25.2 semantics | **Missing Wiring** |
| 4 | CLI offers no `--cluster`; bridge PersonaModel check rejects non-persona actors (cognition_integration.py L26–30) | **Missing Wiring** |
| 5 | No wiring routes cluster or arbiter actors through execution (foundations §3.3 L102) | **Missing Wiring** |
| 6 | Cluster-actor delegation identity / determinism semantics deferred — “cluster-actor identity was explicitly deferred. This is a precondition for any replay guarantee on cluster execution” (foundations §6 step 5 L160; §16.25.3) | **Missing Implementation** |
| 7 | Fan-out execution absent (foundations §5.2 L148) | **Missing Implementation** |
| 8 | No consensus surface over cognition outputs; registry/federation consensus is related machinery, different scope (foundations §4.2–§4.3) | **Missing Implementation** |
| 9 | CR-11 gate-ordering question — consensus-vs-arbitration order and interaction semantics undefined; “required input, not a formality” before activation (foundations §7 L174) | **Authority** (a recorded decision is required; the undefined semantics are the object of that decision) |
| 10 | Arbiter evaluation path not implemented (policy machinery exists; execution path absent — foundations §3.3 L102) | **Missing Implementation** |
| 11 | Governance carriage + ceilings configuration for the intended fan-out (criterion C; `RuntimeCeilings.max_cluster_fanout = 50`, `max_chorus_concurrency = 50` exist — foundations §2.1 L53; configuration for intended fan-out pending, §7 L173) | **Configuration** |
| 12 | Coverage-before-activation — every declared persona materialised and validated under the certified path before activation is even considered (criterion B; foundations §6 step 2 L157) | **Missing Testing** |
| 13 | No cluster materialisation corpus per the §6 strategy (criterion F; foundations §7 L176) | **Missing Testing** |
| 14 | Skeleton-docstring drift on the exact files cluster work would touch — arbiter.py L22–25 and cluster/model.py L18–21 declare “No logic is implemented. All method bodies must raise NotImplementedError().” while the bodies implement validation/policy logic; “should be dispositioned before that work so implementers are not misled” (foundations §8 L186; §3.3 L102) | **Documentation** |
| 15 | Sutarti distributed-runtime internals unassessed — “Existence-level grounding only in this record; internals assessment is future-activation territory” (foundations §1 L30; §2.1 L63) | **Unknown** |
| 16 | Live green status of cluster-adjacent regression surfaces at a future activation time (N7 §7 unknown 3, N7-work-unit.md §7 L245) | **Unknown** |

**NotImplemented note (precise):** no `NotImplementedError` barrier actually exists on the cluster path — the loud failure is `UnsupportedRuntimeSurfaceError` at the surface fence, and the two skeleton files that *declare* NotImplementedError semantics in fact implement logic (the recorded drift, blocker 14). The drift means the documentation-level “NotImplemented” claim is false at those locators; the implementation-level gap is accurately described by blockers 2, 6, 7, 8, 10.

**What Batch N added here:** precise characterisation, grounded claims (52/52 matrix), a six-step materialisation strategy, and eight documented activation inputs A–H (foundations §7 L171–178) — all **Planned**, none **Implemented** beyond what already existed.

---

# 8 Runtime Path Assessment

A real end-to-end path, traced at source (module dossiers read this session):

```text
Input (persona / delegated request)
  │
  ▼
PersonaExecutor._execute_via_delegation ......... chorais/runtime/persona_executor.py
  │   delegation authorised → N2 ingress writer authors context.metadata[“governanceMetadata”] (L520–541)
  ▼
cognition engine: request assembly (M.5.2) ...... cognition/engine/runtime.py
  │
  ▼
invoke_provider ................................. chorais/runtime/provider_runtime.py (L239)
  │   X.9 gate: run_x9_gate_with_session_log (L248–265)
  ▼
ProviderExecutionRuntime ........................ chorais/execution/provider/execution_runtime.py (X.4.6.2)
  │
  ▼
invoke_provider_backend ......................... chorais/provider/backend/interface.py (X.4.6.1)
  │
  ▼
OllamaLLMProviderBackend.invoke ................. chorais/providers/ollama_llm.py
  │   budget_sent single source (wire num_predict ↔ metadata completion_budget); N6 handoff family derived
  ▼
OllamaHTTPTransport → HTTP POST /api/generate ... chorais/providers/ollama_runtime_transport.py
  │   stream:false, think:false, num_predict carriage; loud TypedProviderError failures
  ▼
response normalisation (_normalize_response) .... provider_runtime.py L324 (mirrored AS-OBSERVED by N4)
  │
  ▼
PersonaResult + provider_metadata (handoff family attached via wrapper merge)
  │
  ▼
Consumer-side observational layer (ruling C-2):
      structured_consumption.py → output_conformance.py → parsing_robustness.py
```

- **Proven on this path:** delegation-authorised ingress authoring (N2 suite, 125 combined); provider request assembly and X.9 gating (M.5.2 + execution suites within the 55/55 and 316/316 regressions); real transport execution — **twice live**, with wire fidelity, governance carriage captured at the backend request, real model-mediated output, and (N6) handoff derivation with real-payload fidelity and consumer-side container parity; normalisation pinned and mirrored (N4); consumer-side extraction/conformance/robustness validated to corpus-exact fidelity against the recorded Batch M corpora (672 rows; 958/100/55 & 828/196/89; three robustness oracles; 1008/1008 cell identity).
- **Assumed (inferred, disclosed):** that the full consumer trio (extraction → conformance → robustness) would behave identically on a *fresh* live output as on the recorded corpora. Support: the corpora were produced by the same certified machinery, container classification was checked live at N6, and the modules replay recorded outputs exactly. What has not happened is the trio executed in full against a fresh live crossing in one session.
- **Not executed:** a single continuous end-to-end session exercising transport → governance → consumption → conformance → robustness → contract in one run (units validated stages largely independently, tied by crosschecks — N2 suite re-run 6/6 in the N3, N4, N5, N7, and N6 sessions); the CLI Mode B path (deferred decision, N1 §8 L206–214); the reachability-gated live-skip branch — “declared but not exercised” (N1 §9 L224; endpoint LIVE at both validation times); any runtime-integrated posture for carriage (N3 §8), normalisation (N4 §8, incl. the `default=str` asymmetry at persona_executor.py L1234 vs L1021–1023), or in-recovery behaviour (N5 §8) — all three are deferred authority forks, so today the analytics layer is consumer-side only; the cluster path (fenced, §7 above).

---

# 9 Validation Strength Assessment

Do the tests prove the capabilities? Strength per capability, on the demonstrated evidence:

| Capability | Strength | Basis |
|---|---|---|
| Provider execution + transport | **Strongly Demonstrated** | Two executed live crossings (51.27s; N6 executed) through the real resolution seam; delegated-chain golden; dark paths; regression 55/55 then 316/316 incl. all Batch N suites; wire-body and real-payload fidelity assertions (N1 §7; N6 §7). |
| Handoff derivation | **Strongly Demonstrated** | Live crossing + 672/672 rows, 4704/4704 field checks, coverage 1.0 replayed **through the implementation itself** (N6 §7 L214, L217); 25-test suite. |
| Governance ingress (authoring / persistence / enforcement) | **Strongly Demonstrated** at suite level; **Demonstrated** on the live path | 125 combined (6 suite + 119 Batch M regression); persistence across second crossing; allowlist + X9.E002; carriage captured live twice — as property assertions, not persisted artefacts (N2 §7; N1 §7 L188, L191). |
| Structured extraction | **Strongly Demonstrated** on corpus; **Demonstrated** live | Exact F-2 replay on both ledgers (672 rows); live container parity at N6 (N3 §7; N6 §7 L214). |
| Output conformance | **Strongly Demonstrated** on corpus | Independently derived oracle parity (958/100/55; 828/196/89; 1113 each); 672/672 envelope/schema conformance; dark-precedent replay. Live depth limited: envelope checks were not re-executed against a fresh live crossing (N4 §7 L186 — declared scope). |
| Parsing robustness | **Strongly Demonstrated** on recorded corpora | Three-oracle exact replay; repair-probe parity 0 mismatches; 1008/1008 byte identity; first-time failure-class taxonomy {31, 16, 5}. No fresh-live replay of the full robustness pipeline (N5 §11 L237 — no live calls required by scope). |
| Governance audit artefacts | **Weakly Demonstrated** | Trace events + X.9 session-log gate exist; but live carriage is property-assertion only and the response-text artefact gap is a recorded improvement candidate (N1 §7 L191; N4 R6). |
| Failure / skip paths | **Weakly Demonstrated** | The live-skip branch was declared twice and never executed — endpoint LIVE at both validation times (FUGUE_BASELINE.md §6 Execution row; methodology review §12 L434). Dark malformed handling is proven (Batch M precedent replayed, N4). |
| Cluster execution | **Unproven** | No behavioural surface exists; validation was claim-level grounding (52/52) plus the N2 non-interference crosscheck (N7 §7 L241). |
| Consensus over outputs / arbitration path | **Unproven** | No surface; CR-11 ordering undefined (foundations §4.3, §7 L174). |

Corpus quality note: the test basis is real LLM output — the Batch M materialised corpus (1008 ok rows; `response.txt` byte-identical to ledger `output` per the user-validated direction, N5 §2 L56–58) — so the replays certify behaviour against genuine model-output variety, not synthetic fixtures.

---

# 10 Remaining Capability Gaps

Every capability that remains missing, evidence-only, grouped by what would close it:

**Authority-gated (decisions recorded as required, none taken):**
1. Cluster cognition activation (N-R3, DECOR.md L14; still in force post-ratification).
2. CLI Mode B transport wiring (N1 §8 Decision 1; routed to successor-tranche precondition, reconciliation-report.md §Routing Table row 1).
3. Runtime-carriage posture for structured consumption (N3 §8; routing row 3).
4. Runtime-normalisation posture, incl. the `default=str` asymmetry (N4 §8; routing row 4).
5. In-recovery posture (N5 §8; routing row 5).
6. CR-11 gate-ordering decision — consensus vs arbitration activation order/interaction (foundations §7 L174).
7. Skeleton-docstring drift correction on arbiter.py / cluster/model.py (routed; grant DEFERRED, reconciliation-report.md §Routing Table row 7).
8. Foundations-record promotion into docs/design/ — accepted at ratification as a post-ratification activity, not yet performed (ratification-record.md; reconciliation-report.md §Routing Table row 6).

**Missing implementation:**
9. Cluster executor body + unfencing (foundations §2.1 L42; §7 L177).
10. Cluster fan-out execution (foundations §5.2 L148).
11. Cluster-actor identity/determinism semantics (foundations §6 step 5 L160).
12. Consensus surface over cognition outputs (foundations §4.3 L123).
13. Arbiter evaluation path execution wiring (foundations §3.3 L102).

**Missing wiring:**
14. Non-persona actor resolution (engine/runtime.py L350–355); CLI `--cluster` (cognition_integration.py L26–30); bridge PersonaModel check.
15. Governance carriage on a cluster execution path (criterion C, foundations §7 L173).

**Missing testing:**
16. Coverage-before-activation persona materialisation corpus (criterion B/F; foundations §6 step 2 L157, §7 L176).
17. Fresh-live full-pipeline replay of the consumer trio (§8 of this assessment).
18. Live-skip branch validation (N1 §9 L224).

**Deferred / routed-out of scope (recorded, not gaps in Batch N’s mandate):**
19. `budget_source` (validated-design deferral; N6 §8 D3); D-M5.3-4 raw-output carriage (N6 §2 L83).
20. Memory-output integration; ADR-RX stream; renderer/stub/client consolidation (DECOR.md L64–L66; pauses in force).

**Unknown:**
21. Repo-wide legacy governance-field census (N2 §7 L215).
22. Exact-shape metadata consumers outside audited suites — UNKNOWN-but-tested (N6 §7 L200–202).
23. Sutarti internals (foundations §1 L30); future green status of cluster-adjacent regression surfaces (N7 §7 L245).

---

# 11 Strategic Objective Assessment

**Objective 1: “Can the certified cognition runtime operate as a governed production capability?”**

**Answer: YES — as determined by the ratified success criteria and demonstrated behaviour, within recorded boundaries.**

Reasoning: the certified runtime executed against a real remote provider through the productised resolution seam (twice), with governance metadata authored at the delegated seam and captured at the backend request, loud failure semantics preserved (Activation Default OFF refusal; TypedProviderError; X.9 gates governed and accepted), outputs normalised and corpus-conformant (672/672), robustness-characterised against real LLM output (three exact oracle replays), and handed off under the validated contract at coverage 1.0 — with the declared regressions green (55/55; 316/316) and every posture boundary an explicit, recorded authority decision rather than a silent omission. Each charter success criterion has demonstrated support: production materialisation (live crossings), governance materialisation (authoring → carriage → persistence → conformance), consumption materialisation (extraction/conformance/robustness at exact fidelity), contract materialisation (coverage 1.0 through the implementation), cluster readiness (foundations defined; activation criteria documented; activation NOT APPROVED and honoured).

**Boundary disclosure (what YES does not mean):** it does not mean multi-provider production transport (one family materialised); it does not mean runtime-integrated analytics (consumer-side observational by deferred posture forks); it does not mean universal governance authoring (opt-in seam only); it does not mean deployment-grade operational depth (single host, single model, single-crossing-per-unit live evidence). A stricter reading of “operates across production transport paths” as requiring multiple materialised provider families or operational deployment would grade PARTIAL — the ratified criteria and the demonstrated behaviour grade YES, and this assessment records both readings rather than choosing silently.

**Objective 2: “Has Batch N moved Chorais materially closer to distributed cognition?”**

**Answer: PARTIALLY.**

Reasoning: by recorded design, Batch N added **zero** distributed-execution capability — N7 implemented no cluster code, and activation remains NOT APPROVED (N-R3). What materially advanced is *readiness and characterisation*: the gap is now precisely bounded — “an authority-gated integration event, not a green-field build” (foundations §2.2 L69) — with 52/52 mechanically grounded architectural claims, six deliverables (D1–D6), a six-step materialisation strategy extending the certified per-cell precedent, and eight documented activation inputs (A–H) that convert a future authority decision from an open-ended question into a checklist. Batch N also built the reusable substrate a cluster path would need: the governance ingress pattern (opt-in at decorated seams), the handoff metadata family, the consumption/conformance/robustness corpus tooling, and verified declaration surfaces (`ClusterModel.persona_ids`/`weights`, `ClusterDefinition` loader, stdlib cluster chords). But the execution chain itself — fan-out, cluster-actor identity, consensus over outputs, arbitration forwarding, governance carriage on cluster paths — is untouched, and the coverage-before-activation corpus does not exist. Material movement: in preparedness, yes; in capability, none — exactly as the charter scoped it (“Purpose: prepare cluster cognition — not automatically activate cluster cognition”, DECOR.md L38).

---

# 12 Closure Input

If closure occurred today, what capability claims would the record support? Intended to guide the future closure decision — this section decides nothing.

**Reasonable claims (supported by cited evidence):**
- The certified cognition runtime executes across the materialised production transport path (ratified real-Ollama pattern) — demonstrated by two live crossings through the productised resolution seam (N1 §7 L188; N6 §7 L214; n1/n6 live artefacts).
- Governance ingress is operational at the authorised production-decorated seam, with carriage captured on live crossings, persistence across crossings demonstrated, and legacy-free corpus conformance 672/672 (N2 §7 L207; N4 §7 L184).
- Structured consumption, output conformance, and parsing robustness are operational consumer-side capabilities with exact recorded-corpus fidelity (N3 §7 L157; N4 §7 L183–184; N5 §10 L228).
- The validated handoff contract is implemented and verified — coverage 1.0, 4704/4704 field checks through the runtime derivation, live real-payload fidelity (N6 §7 L214, L217).
- Cluster foundations are defined, grounded 52/52, with documented activation criteria; activation remains explicitly NOT APPROVED and was honoured throughout (foundations record; DECOR.md L14).
- Constraints were preserved: Activation Default OFF, coverage-before-activation, traceability-first, ADR-RX separation, behavioural-effect boundary — no violation recorded anywhere in the tranche (reconciliation-report.md §Charter Assessment; DECOR Intent Assessment).

**Premature claims (evidence exists but depth or posture does not support them):**
- “Production-ready at scale / multi-provider” — one provider family, one host, one model, single-crossing-per-unit live evidence (§3, §10).
- “Governance metadata universally authored” — opt-in at the decorated seam only; expansion is a separate authority decision (N.2 ruling).
- “Runtime-integrated consumption/conformance/robustness” — consumer-side observational; the three runtime postures are deferred authority forks (N3/N4/N5 §8).
- “End-to-end pipeline proven in one run” — stages validated independently and by crosscheck; no single-session continuous chain was executed (§8).
- “Failure paths proven” — the live-skip branch was declared twice and never executed; sub-30 hard-stop and compatibility-mode paths remain unexercised (methodology review §12).
- “Foundations promoted to authoritative design” — the foundations record remains a Batch N programme record; promotion into docs/design/ is a post-ratification activity not yet performed (ratification-record.md).

**False claims (the record contradicts them):**
- Any claim that Chorais can today execute multi-persona cluster cognition, coordinate outputs, or forward arbitrated results — every stage fails loudly or has no surface (§7; foundations §2.2 L69).
- Any claim of universal or all-context governance authoring (N.2 ruling boundary).
- Any claim of semantic recovery in parsing — “semantic_guarantee always False”; recovery is syntactic viability only (parsing_robustness.py L114).
- Any claim that live response outputs were persisted as evidence artefacts — asserted-property evidence only (N1 §7 L191).
- Any claim that the skeleton files are unimplemented stubs — the recorded drift shows implemented logic under “No logic is implemented” docstrings (foundations §8 L186); equally false is the inverse claim that the docstrings were accurate.
- Any claim that reconciliation’s RECORDED dispositions constituted per-unit tech-lead certification — certification is the closure act; the ratification accepted reconciliation findings, and closure remains unexercised (ratification-record.md; DECOR.md L93).

---

**Assessment complete.** No tranche state was modified, no governance model touched, no FM item changed, no closure/reconciliation/ratification performed, and no implementation carried out. This record is the session’s sole artefact; the session log was not appended (post-ratification protection — DECOR.md L94), and that append remains available under explicit approval.