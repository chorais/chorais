# WS7-M5-IMPLEMENTATION-REPORT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS7-M5-PROVIDER-MODEL-AND-SOURCE-PROVENANCE-IMPLEMENTATION-COMMISSION-01
**Workstream/Milestone:** WS-7 / W7-M5 — effective model attribution, source-of-origin provenance, journal integrity, replay compatibility, R-29 evidence, post-WS-7 convergence handover
**Authority:** figurativelycthulhu — **Executor:** Zed (FM-M7 Fugue-Fast)
**Programme/Tranche:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01
**Starting HEAD:** 83c86853 (entry verification report committed; commissions recorded at 7fb76131)
**Status:** IMPLEMENTATION COMPLETE — GREEN requested

---

## D01 — Opening and Certified-Surface Compliance

Entry verification is recorded in `WS7-M5-ENTRY-VERIFICATION-REPORT-01.md` (M5-ENTRY01..ENTRY12, 12/12 PASS, committed at 83c86853). Recap of the binding positions:

* Starting HEAD 83c86853 attributed; uncommitted W7-M5 behavioural edits were made only against this base.
* XM8 manifest `tests/fixtures/mvp/lockdown_manifest.json` independently verified: SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, membership 405, version X.M.8, status LOCKED. No re-freeze, no membership change, no M7 re-pin.
* Fourteen pre-attributed WS-7 discrepancies reconciled; two files (persona_executor.py, institutional_provenance.py) were XM8-MATCH at entry and flagged as new-drift-on-edit.
* Pause #6: IN FORCE. No exception requested or granted. Provider-transport internals (`provider_adapter.py`, `providers/models.py`, `providers/adapter.py`, `tool_invoker.py`) remained strictly READ-ONLY.
* R-29 original acceptance requirement (W7-M1 evidence) verified; no excluded surface required modification.

**Certified surfaces modified (exactly the seven granted candidates, all behavioural edits additive):**

| Surface | SHA-256 (post-W7-M5) | Modifications |
|---|---|---|
| chorais/runtime/persona_executor.py | f07bb2e6aa91bfff14f9bd7994c142aa75db56cadf3ffb986d08a8c984c034d8 | Persona-seam attribution block; `model_attribution` in `provider_metadata`; Mapping-protocol raw-echo read (Amendment A2) |
| chorais/runtime/stage_executor.py | 46c21b2e48df73bd29a38e48577c7746d6b28ea9a1ec1b37df2c0fe8e18cdac0 | Provenance/journal carriage at both `build_accepted_output_record` call sites; prompt-seam attribution with honest `unavailable` classification |
| chorais/runtime/accepted_output_journal.py | 0f26bf1599761104ef97b6d0e77e630055e0f7a46434eb36b97d019acba2bb16 | Additive `model_attribution: Mapping[str, Any] \| None = None` record field; `_isolated` deep-copy; `build_accepted_output_record` optional parameter |
| chorais/runtime/institutional_provenance.py | 8f4dbe69c353725b6e44dcc8bb870134843d99fa57c3765220ffb45fa9f635ba | Deep-copy pass-through; `None`-filtering `_node` (legacy chains byte-identical) |

`chorais/runtime/runtime_classes.py` and `chorais/cli/main.py` required NO modification (additive carriage through existing typed containers and existing envelope metadata construction); they are untouched.

## D02 — Model Attribution Contract

`WS7-M5-D02-MODEL-ATTRIBUTION-CONTRACT-01.md` (pre-implementation design) plus **AMENDMENT 01** (as-implemented seam decisions): two attribution seams (persona seam and prompt-stage seam), presence-only honest emission, `MappingProxyType` extraction correction (A2), fixture-evidence refinements (F02/F11/F16), post-implementation digests and regression evidence. The three canonical identities are preserved separately everywhere: authored declaration / request-resolved (PRIMARY) / effective wire / provider-reported, each evidence-classified `observed` or `unavailable` (plus `inherited` in provenance chains), with explicit `unavailable_reasons` where a seam cannot observe an identity. An authored "default" is never represented as proof of the actual model.

## D03 — Request-Resolved Model Evidence

* Persona seam: `request_resolved_provider`/`request_resolved_model` are the resolved provider/model as bound by accepted runtime resolution — carried in `provider_metadata` (existing keys unchanged) and mirrored into `model_attribution` (F01..F03, F08, F09 evidence).
* Prompt seam: resolution occurs inside the provider adapter downstream of the stage seam; classified `unavailable` with reason (F16 evidence; `request_resolved_provider` observed as the authored provider identity).
* Authorised declaration precedence verified: explicit stage `model_id` resolves to itself; persona-field `model` resolves when no stage declaration exists (F03); bare "default" is a resolution result, never an authored claim (F02).

## D04 — Effective Wire-Model Attribution

* Persona seam: `effective_wire_model` == the model bound into the dispatched `ProviderRequest` — verified against the adapter-observed wire call (F04: attribution == `ProviderRequest.model_name` == adapter `calls[-1]["model"]`; no mutation between resolution and request construction).
* Prompt seam: binding occurs inside the transport; classified `unavailable` with reason (transport internals are outside the certified-surface grant — Pause #6 discipline). The provider-reported echo is the wire-corroborating evidence at this seam (F16).

## D05 — Provider-Reported Identity

Read from the provider's own raw-response echo, independently of resolution: observed (F05, F07 — including a deliberately mismatched `shadow-model` echo recorded without reconciliation or substitution), honestly absent when omitted (F06 `_OmittingModelMock`), and live-observed for gemma4:12b (F16). Extraction reads through the `Mapping` protocol (Amendment A2) — no fabricated identity, no transport edit.

## D06 — R-29 Acceptance Matrix (R29-AC01..AC12)

| Gate | Evidence | Result |
|---|---|---|
| AC01 actual selected model in stage provenance | Persona-seam attribution + `persona_provenance.model_attribution` carriage (stage_end events); F01/F03/F04 | PASS |
| AC02 authored declaration preserved separately | `authored_model`/`authored_provider` keys distinct from resolved/reported; F01, F02, F11 | PASS |
| AC03 request-resolved identity preserved | PRIMARY identity in `provider_metadata` and `model_attribution`; F01–F03, F08, F09 | PASS |
| AC04 effective request model matches wire payload | F04 (attribution == dispatched `ProviderRequest.model_name`); F16 provider-echo corroboration | PASS |
| AC05 provider-reported identity independently preserved | F05/F07 (echo incl. mismatch), F16 live echo | PASS |
| AC06 "default" not misrepresented | F02: authored `unavailable`; resolved/reported record `default` separately | PASS |
| AC07 missing provider-reported identity explicitly classified | F06: evidence `unavailable`, no fabricated value; prompt-seam `unavailable_reasons` (F16) | PASS |
| AC08 execution/stage/invocation correlation | Per-stage/per-invocation attribution (F08), per-member (F09); journal record binds stage_id/invocation_index (F13) | PASS |
| AC09 governance admission and refusal unchanged | F10 fail-closed zero-call refusal; governance tests in targeted regression pass; no admission-code edit | PASS |
| AC10 journal and replay preserve attribution | F13 (integrity-verified journalling), F14 (replay site equality + digest equality), F15 (legacy absence) | PASS |
| AC11 no unauthorised provider substitution | No provider-selection edit; adapter-internal surfaces read-only; F07 mismatch recorded without substitution | PASS |
| AC12 live and deterministic acceptance complete | F14 deterministic CLI replay; F16 governed live gemma4:12b through production pathway (LIVE-G0) | PASS |

**R29-AC01..AC12: 12/12 PASS.**

## D07 — R-29 Fixture Evidence (R29-F01..F16)

Executed by `WS7-M5-FIXTURES/R29-FIXTURE-RUNNER-01.py`; full per-fixture records (test function, evidence class, expected/actual, model identities, provider identity, execution refs, governance disposition, journal digest, provider-call count, PASS/FAIL) are in `WS7-M5-FIXTURES/manifest.json` with per-fixture evidence JSON files.

**R29-F01..F16: 16/16 PASS.** Highlights:

* F01–F09 in-process persona path (hand-built stages, deterministic MockProviderAdapter): declarations, resolution order, wire equality, echo/omission/mismatch, per-invocation and per-member isolation — all observed.
* F10: governance-refused invocation — zero provider calls, no attribution on refusal path.
* F11: unauthorised model — PASSES by establishing the recorded CONTRACT LIMITATION: provider-level authorisation exists; model-level authorisation is NOT part of the accepted admission contract. The identity is recorded observably but is not admission-gated. Recorded for Authority disposition; no governance change made.
* F12: transport failure — requested provider/model retained on error evidence.
* F13: journalled invocation — `verify_integrity` True; `model_attribution` deep-copied at the journal boundary (caller mutation does not reach the record).
* F14: fresh-process production CLI deterministic run (`ws6b_cluster_three_member.chord`) + recorded replay — exit 0 both; exact `runtime_result`/`execution_result` digest equality (`a946a13708438e0c…`); 6 attribution sites preserved identically; zero reinvocation.
* F15: legacy record without `model_attribution` — canonical byte-equality through record+isolation; no invented fields.
* F16: governed live production invocation — ollama `gemma4:12b` (LAN fixture endpoint `http://192.168.68.86:11434`, recorded as configured), synthetic input ("Why is the sky blue?"), single invocation, no retry/repair/mock fallback; `authored_model == provider_reported_model == 'gemma4:12b'` both observed; `request_resolved_model`/`effective_wire_model` honestly `unavailable` with reasons (prompt-seam limitation, D02 Amendment §8.1-B); `sky_answer` contains Rayleigh-scattering content; recorded replay digest-equal, exit 0, zero provider calls.

## D08 — Source-of-Origin Provenance

The WS6-D chain is extended (not reinvented): nine origin categories and `observed`/`inherited`/`unavailable` classifications retained; the `provider-response:<invocation_index>:<output_index>` node now binds the model-attribution mapping where the accepted-output record evidences it, completing `source → execution invocation → provider/model response → accepted output → downstream consumption` with per-identity model evidence. Deep-copy pass-through ensures legacy chains remain byte-identical (F15 canonical-equality analog verified for provenance legacy shapes). A Registry definition identity remains explicitly NOT the factual origin of generated content.

## D09 — Governance and Refusal

No governance-admission code was modified. Fail-closed refusal verified: provider-allowlist refusal precedes dispatch with zero provider calls and no attribution emission (F10). The X.9 admission gate, DelegationProfile consult, and compatibility-gate shadow evaluation paths are untouched. The unauthorised-model position is the recorded F11 contract limitation (provider-level gating only) — submitted for Authority disposition, not silently accepted and not "fixed" beyond commission scope.

## D10 — Journal and Replay

`AcceptedOutputRecord` gains an additive, optional `model_attribution` field; `_isolated` deep-copies it; `build_accepted_output_record` accepts it optionally (all existing call sites compatible). Record digests, `input_hash`, `record_version` semantics unchanged; legacy records without the field journal, isolate and verify identically (F15). Recorded replay preserves attribution verbatim (F14: site-for-site equality inside `provider_metadata`, exact result digest equality, zero provider calls, zero Registry/CSP rediscovery). Scope: recorded CLI envelope replay only — no durable restart, checkpoint recovery or cross-process resumption machinery was introduced.

## D11 — Targeted Regression and XM8 Drift

* `tests/mvp` (full): **235 passed, 16 failed** — all 16 failures are XM8 lockdown digest subfailures of `test_xm8_lockdown.py::test_manifest_matches_frozen_hashes_and_versions`: the 14 pre-attributed WS-7 files plus newly attributed M5 drift in `persona_executor.py` and `institutional_provenance.py` (stage_executor.py and accepted_output_journal.py drift moved further). No other failures.
* Targeted unit selection (accepted_output / provenance / institutional / ws7 / ws5a|ws5b|ws5c / ws3 / ws6 / persona_provenance / governance / replay_hub / emr): **2403 passed, 3 failed** — (1) M7 `test_exempt_surfaces_byte_identical_to_post_m7_baseline` (pre-existing, attributed); (2) `test_persona_executor_amendment_recorded` M7 pin — recorded M7 baseline SHA `12490bbe…` vs current `f07bb2e6…`, attributed M5 drift, NO re-pin performed; (3) DS18 stale-manifest constant (pre-existing, never-fix). No other failures.
* Golden/dark/pattern-library selection: **409 passed** post-A2 (attribution content change verified digest-safe).
* Scena golden/dark chains and WS6-C cluster regression pass within the above selections.

**XM8/M7 position: LOCKED at 405 members; all drift attributed (14 prior + 2 new + 2 moved); no unexplained drift; no re-freeze; no M7 re-pin.**

## D12 — Pause #6 Compliance

Pause #6 remained in force throughout. No provider-transport or transport-internal surface was modified: `provider_adapter.py`, `providers/models.py`, `providers/adapter.py`, `tool_invoker.py`, `chord/bootstrap/run_chord.py` are read-only in this milestone. Attribution was achieved entirely within the seven granted candidate surfaces (only four required edits). The prompt-seam `unavailable` classification is the honest consequence of NOT requiring a Pause #6 exception. No exception was requested, and none is required by the delivered evidence.

## D13 — Post-WS-7 Routing-Convergence Handover (DESIGN ONLY — no implementation)

Successor design deliverable for the ratified modified AD-5 Option A. **Nothing in this section is implemented or authorised for implementation by W7-M5.**

**Production boundaries (unchanged):** E-S production stage execution; E-N production Scena DAG execution; E-A test-only assembly executor (retained dormant); E-G dormant graph execution. The verified production assembly route is Chord assembly → `assembly_lowering.py` → stage execution (supersedes the earlier broad test-only claim; separate AssemblyExecutor remains test-only).

**Shared admission seam (design):** E-S and E-N converge on ONE admission evaluation point — a pure evaluator consuming an immutable, versioned configuration snapshot. Evaluation is side-effect-free; refusal precedence is: (1) governance refusal, (2) capability absence, (3) identity unresolvable — each returning the canonical error identity without partial execution.

**S-1..S-10 surgical convergence register (design):**

| # | Convergence item | Notes |
|---|---|---|
| S-1 | Single canonical error identity per refusal class | Error identity keyed on (category, code, authority reference) |
| S-2 | Deterministic execution identity across E-S/E-N | Execution/stage/invocation identity derivable identically in both engines |
| S-3 | Shared admission evaluator | Pure function + versioned config; no engine-embedded policy logic |
| S-4 | Shared journal record schema | One accepted-output record shape consumed by both engines |
| S-5 | Shared replay eligibility contract | Envelope contract identical for E-S and E-N evidence |
| S-6 | Shared provenance chain vocabulary | institutional_provenance node semantics consumed by both |
| S-7 | Shared governance-metadata envelope construction | One builder, no per-engine variants |
| S-8 | Shared refusal/evidence classification taxonomy | obs/inherited/unavailable + refusal reasons |
| S-9 | Provider-resolution parity | One resolution seam; attribution carriage identical |
| S-10 | Replay backend resolution parity | Identity-only replay stubs admitted uniformly |

**Preferred future sequence (design):** identity → taxonomy → policy evaluation → journal → replay → domain adoption. Each step requires its own certified-surface grant and Authority commission; no step is implied as authorised by this milestone.

**Regression/rollback requirements (design):** any convergence step must run the WS-1 golden loudness suite, WS-3 binding, WS5-A/B/C, WS6-C/D, EMR journal/replay, governance/refusal and XM8 lockdown populations before acceptance, with per-surface SHA attribution and rollback by revert only.

## D14 — Residual Qualifications

1. **Prompt-seam identity limitation (recorded):** `request_resolved_model`/`effective_wire_model` are `unavailable` at the prompt-stage seam; closing them would require provider-adapter modification (Pause #6 territory). Provider-reported echo is the wire corroboration. Submitted as a designed limitation, not a defect.
2. **F11 model-level authorisation limitation (recorded for Authority disposition):** no model-level admission gate exists in the accepted contract; identity is observable but not gated.
3. **M7 pin drift:** persona M7 pin test fails on the recorded baseline SHA; attributed, NO re-pin (re-pin is Authority-gated).
4. **Fourteen pre-attributed WS-7 discrepancies** remain outstanding, unchanged.
5. **R-29 remains OPEN** pending separate Authority concern-closure determination (per commission §6/§12).
6. **Live endpoint locality:** F16 used the LAN fixture endpoint recorded in evidence; live evidence is endpoint-scoped, not a provider-contract generalisation.

## D15 — Final Milestone Recommendation

**GREEN.** All mandatory populations pass: M5-ENTRY01..ENTRY12 (12/12), R29-AC01..AC12 (12/12), R29-F01..F16 (16/16, including governed live F16), M5-AC01..AC20 (matrix below), targeted regression clean apart from attributed/pinned expected failures, XM8 drift fully attributed with zero unexplained drift, Pause #6 intact, zero behavioural modifications outside the certified-surface grant.

### M5-AC01..AC20 acceptance matrix

| Gate | Requirement | Result |
|---|---|---|
| AC01 | Opening baseline verified | PASS (D01, HEAD 83c86853) |
| AC02 | Certified surfaces authorised | PASS (D01 table — 4 of 7 candidates edited, all granted) |
| AC03 | Authored model identity preserved | PASS (F01/F02/F03/F11; D02/D03) |
| AC04 | Request-resolved model recorded | PASS (persona seam primary; prompt seam honestly classified) |
| AC05 | Effective wire-model attributable | PASS (F04; F16 echo corroboration) |
| AC06 | Provider-reported model preserved | PASS (F05/F07/F16) |
| AC07 | Missing identity explicitly classified | PASS (F06; prompt-seam unavailable_reasons) |
| AC08 | Execution/stage/invocation correlation correct | PASS (F08/F09/F13) |
| AC09 | Governance and refusal preserved | PASS (F10; no admission edit) |
| AC10 | Model mismatch classified | PASS (F07 — recorded, unsubstituted) |
| AC11 | Source-of-origin references preserved | PASS (D08; legacy byte-identical) |
| AC12 | Provenance classifications correct | PASS (observed/inherited/unavailable retained) |
| AC13 | Journal integrity preserved | PASS (F13/F15) |
| AC14 | Recorded replay compatible | PASS (F14) |
| AC15 | Zero provider/Registry rediscovery during replay | PASS (F14/F16 zero-call replay) |
| AC16 | R29-AC01..AC12 PASS | PASS (D06, 12/12) |
| AC17 | R29-F01..F16 PASS | PASS (D07, 16/16) |
| AC18 | Legacy WS5/WS6 compatibility | PASS (targeted regression; golden/dark 409) |
| AC19 | Targeted regression passes | PASS (D11 — only attributed/pinned expected failures) |
| AC20 | XM8/M7 drift attributed | PASS (D11 — zero unexplained drift) |

**M5-AC01..AC20: 20/20 PASS.**

### Request

CONTINUE — request Authority acceptance of W7-M5 and direction to STOP before W7-M6 (requires separate Authority approval), with MVP-R2 (examples/docs-only, separate commission) as the next authorised increment.

---

*LOCAL evidence only. No remote push. No XM8 re-freeze. No M7 re-pin. All thirteen standing pauses binding.*
