# ALPHA-DEMO:4 FOCUSED REVIEW
## Chord Assembly Graph Runtime Execution Enablement
### Commission ALPHA-DEMO-4-REVIEW-01

**Programme:** ALPHA-DEMO — Chorais Alpha Demonstration Programme (closed)
**Tranche:** ALPHA-DEMO:4 (post-closure commissioned)
**Commission:** ALPHA-DEMO-4-REVIEW-01 (Open Item OI-1 disposition review)
**Prepared by:** Executor (ZED) — evidence assembly and assessment only
**Review basis:** `tests/results/ALPHA-DEMO/ALPHA-04/ALPHA-04-EVIDENCE.md`; committed
implementation and evidence estates (commits `975f6c7e`, `66e3d0cf`); commissioned
scope recorded in code (`chord/bootstrap/assembly_lowering.py` WP1–WP3,
`chorais/runtime/ollama_workspace_bridge.py` WP4, `chorais/runtime/stage_executor.py`
WP3, `tests/fixtures/breakthrough/sky_blue.chord` WP5); `AD-DEMO-AL2-COMPOSITE-01`
Q7 ruling (`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-2/session-log.md` §7.1); the
ALPHA-DEMO Programme Review (`ALPHA-DEMO-PROGRAMME-REVIEW.md`, OI-1). No
determination is made here; the ALPHA-DEMO:4 disposition remains an Authority act.

---

# 1. Original Intent (AD4-1)

## 1.1 Provenance caveat (recorded, not resolved here)

A dedicated ALPHA-DEMO:4 commissioning act is **not locatable anywhere in
`.fugue/`**. This absence is the substance of OI-1. The original intent below is
therefore cited from the four surviving *contemporaneous* authority-adjacent
sources, in descending order of authority:

| # | Source | Location | What it records |
|---|--------|----------|-----------------|
| S-1 | `AD-DEMO-AL2-COMPOSITE-01` Q7 ruling — *"CLAIMS MUST MATCH STATE"* | DEMO-AL:2 session-log §7.1; executed as commit `975f6c7e` | The Authority ruling that made the ALPHA-04 evidence estate a committed, versioned artefact (demo-kit README claimed "committed, versioned artefacts"; the ruling made the claim true). Scope limited to the narrative estate; "no code or governance records included" |
| S-2 | `ALPHA-04-EVIDENCE.md` header | `tests/results/ALPHA-DEMO/ALPHA-04/` | Commission name ("Chord Assembly Graph Runtime Execution Enablement"), method (FM-M7, AP-1 Truthful Demonstration, AP-6 baseline discipline), and the executor's return-for-determination posture |
| S-3 | Commissioned scope in code | `assembly_lowering.py:1–25`; `ollama_workspace_bridge.py:1–5`; `stage_executor.py:664–668`; `sky_blue.chord:1–5` | The WP1–WP5 work-package structure, the "wiring gap, not capability expansion" characterisation, and the DP-7-A ratified configuration |
| S-4 | Git history | `975f6c7e` (2026-11-24 16:48, evidence estate); `66e3d0cf` (implementation code, DEMO-AL:2 completion commit) | The committed reality of both evidence and implementation |

## 1.2 Why the tranche was opened

A hand-authored Chord **assembly graph** (`tests/fixtures/breakthrough/sky_blue.chord`)
did not execute at runtime. A scena whose `run` directive resolved to an assembly
graph synthesised a pass-through Start→End envelope instead of lowering the
authored graph into executable governed stages. The capability gap was a
**wiring gap** — the grammar, IR, governance layer and runtime all existed; the
authored assembly → canonical stage pathway did not.

## 1.3 What was commissioned (recorded scope, S-2 + S-3)

```text
WP1  Assembly node → prompt stage lowering (provider/model/prompt carriage,
     provenance preservation, AC-2 node↔stage mapping evidence)
WP2  Transition synthesis  stage_Start → stage_<node>… → stage_End
WP3  Assembly output-contract binding (output { key: "{{node.output.response}}" }
     → terminal-stage output binding + declared memory-slot write;
     nested binding-spec resolution in the stage executor)
WP4  Explicit, fail-closed Ollama activation (endpoint-gated workspace bridge
     to the ratified production transport)
WP5  Breakthrough fixture live verification under DP-7-A ratified configuration
     (gemma4:12b), with FAT-1 captured as a separate fail-closed fixture
```

Characterisation recorded in the commissioned scope itself:

```text
"wiring gap, not capability expansion"
```

with a conservative trigger (lowering fires only when canonicalisation produced
no stages AND the run directive resolves to an assembly graph with nodes) and
fail-closed fidelity (unsupported graph features raise loud `ChordIRError`;
no implicit execution semantics).

---

# 2. Implementation Review (AD4-2)

| Deliverable | Classification | Committed artefact | Evidence |
|-------------|----------------|--------------------|----------|
| WP1 assembly-node → prompt-stage lowering | **Implemented** | `chord/bootstrap/assembly_lowering.py` (new, unpinned; `66e3d0cf`) | `AC1_AC2_lowering_evidence.json` — `stage_Start → stage_ask_ollama → stage_End` with provenance origins |
| WP1/AC-2 node↔stage provenance mapping | **Implemented** | same | `assembly_lowering.node_stage_map`: `ask_ollama → {assembly: SkyAnswer@1.0, provider: ollama, model: gemma4:12b, stage_id: stage_ask_ollama}` |
| WP2 transition synthesis | **Implemented** | `chord/bootstrap/chord_to_scena.py` (pinned, drifted) | `AC3_execution_trace.json` — stage sequence `Start → ask_ollama → End`, `runtime.success` |
| WP3 output-contract binding | **Implemented** | `chorais/runtime/stage_executor.py` (pinned, drifted; `_memory_write` binding-spec resolution) | `AC5_memory_outputs.json` — `sky_answer` populated from real provider text |
| WP4 fail-closed Ollama activation | **Implemented** | `chorais/runtime/ollama_workspace_bridge.py` (new); `run_chord.py` endpoint gate | `AC4_tool_invocation.json` — one `tool_invocation` + one `tool_result`, provider `ollama`; `FAT2_missing_endpoint.json` — loud provider-unavailable refusal |
| WP5 breakthrough verification + DP-7-A config | **Implemented** | `sky_blue.chord` (model updated to `gemma4:12b`, all three declaration sites); `sky_blue_unknown_model.chord` (FAT-1 fixture) | Live run exit 0, `envelope_type: runtime.success`; `FAT1_unknown_model_refusal.json` |
| Truthfulness correction — observability counter | **Implemented** | `chord/bootstrap/observability.py` (new, unpinned observer wrapper; ratified counter untouched) | `total_tool_invocations` now trace-event-derived (1, not counter-derived 2), correction recorded in diagnostics |
| Truthfulness correction — run-mode failure posture | **Implemented** | `run_chord.py` (already-drifted pinned), `chorais/cli/main.py` (pinned, drifted), `chord/test_runner/cli.py` (unpinned), `chorais/runtime/hydration.py` (backend alias) | Error stages terminate `unhandled_error` instead of silently progressing; `chorais run` returns exit 1 with `runtime.error` envelope on failure; `backend`/`provider` alias hydration |
| Evidence estate commitment | **Implemented** | `975f6c7e` — 19 evidence files + golden (`sky_blue.chord.golden.json`, 656 lines) under `tests/results/ALPHA-DEMO/ALPHA-04/` | In-repo, discoverable, versioned |
| Implementation-code commitment | **Implemented** | `66e3d0cf` (rode the DEMO-AL:2 completion commit) | Provenance observation recorded in §6.4 |
| ECOS replay-path Ollama hydration (F-2) | **Not Implemented** | — | Explicitly out of scope ("no ECOS reactivation"); AC-8 satisfied via the ratified golden-replay instrument |
| Tool-level governance events merged into stage trace (F-1) | **Not Implemented** | — | XM8-pinned surfaces (`stage_executor.py`, `tool_invoker.py`); recorded honestly as an AP-1 presentation finding in `AC6_governance_events.json` |
| XM8 re-freeze (F-5) | **Not Implemented** | — | Authority-owned event; no re-freeze performed by executor; drift delta recorded |

---

# 3. Evidence Review (AD4-3)

## 3.1 Observed behaviour (captured, committed)

```text
chorais run tests/fixtures/breakthrough/sky_blue.chord
  → exit 0, envelope_type: runtime.success
  → stage_sequence: stage_Start → stage_ask_ollama → stage_End
  → total_tool_invocations: 1 (trace-event derived)
  → sky_answer populated from a real gemma4:12b response
  → trace_id 919f91fc…, execution_id 3c90124b…, 32 trace events,
    logical_time_end 38
  → replay digest 94cfc51d… identical across two independent runs
    and matching the committed golden
```

Fail-closed posture observed under all three FATs: unknown model (no
substitution, no fallback, terminals did not execute, no null write), missing
endpoint (loud explicit refusal), missing tool ids (`runtime.stage.tool_ids_missing`,
zero synthetic executions).

## 3.2 Claimed behaviour vs evidence

| Claim | Supporting evidence | Verdict |
|-------|--------------------|---------|
| AC-1 lowering produces canonical stages | `AC1_AC2_lowering_evidence.json` | SATISFIED |
| AC-2 provenance preserved | node_stage_map in same file | SATISFIED |
| AC-3 executes through governed runtime | `AC3_execution_trace.json` (quoted above) | SATISFIED |
| AC-4 real provider invocation, exactly 1 | `AC4_tool_invocation.json` | SATISFIED |
| AC-5 memory output populated | `AC5_memory_outputs.json` | SATISFIED |
| AC-6 governance continuity, no bypass | `AC6_governance_events.json` — memory preflight/postflight present, zero policy violations (one presentation finding recorded) | SATISFIED |
| AC-7 trace id + hash + receipt | `AC7_trace_receipt.json` (quoted above) | SATISFIED |
| AC-8 independent replay reconstruction | `AC8_replay_evidence.json` — identical digests across runs, golden match | SATISFIED |
| FAT-1..FAT-3 fail-closed | `FAT1..FAT3_*.json` | SATISFIED |

## 3.3 Evidence quality, verification quality, demonstration value

```text
Evidence Quality        HIGH — machine-readable per-AC artefacts; live
                        payload capture; golden committed; honest findings
                        recorded in-place (F-1 inside AC6; F-2 inside AC8)

Verification Quality    HIGH — regression: 376 passed (golden + metric units
                        + CLI run suite); 188 passed (bootstrap/governance/
                        determinism/runtime_validation); 183 passed (mvp
                        examples/docs/cli goldens + fastlane); XM8 lockdown
                        failure (89 subfailures) verified PRE-EXISTING at
                        clean HEAD via temporary worktree before acceptance

Demonstration Value     MATERIAL — first end-to-end proof that a
                        hand-authored Chord assembly graph executes through
                        the governed runtime with real provider cognition,
                        persistent evidence, and deterministic replay
```

No fabricated producer, no invented evidence, no silent success path was
found. The one counter-over-report was corrected transparently rather than
hidden (§2, truthfulness correction row).

---

# 4. Successor Relevance Review (AD4-4)

The capability was assessed against everything that happened after it:
ALPHA-DEMO closure, DEMO-ALIGNMENT (AL:1–AL:5), AL5 validation, and AL5
corrective work.

| Test | Finding |
|------|---------|
| Did later work build on it? | **Yes, directly.** DEMO-AL:2 E-3A (`session-log.md` §10) diagnosed the `chord visualise` empty-render defect through the same lowering path (`lower_assembly_stages`) this tranche wired; the execution-plan visualiser and its pinned golden (`sky_blue.visualise-plan.golden.mmd`) render the graph this tranche made executable. The committed golden (`sky_blue.chord.golden.json`) is enforced by the `chord test` pipeline to this day. |
| Was it displaced by later work? | No. AL:3 truthfulness corrections (WP-2 presence/registry/convergence), AL:3 capability completion (WP-3), and AL:5 validation/correction (WP-1/WP-2) addressed different surfaces (web operator estate, shutdown journey, evidence parity for `chorais run` traces). None removed or replaced the assembly-lowering capability. |
| Does current estate depend on it? | Yes — the breakthrough fixture, its golden, the FAT fixtures, and the visualise-plan goldens all exercise the lowering path in the current regression suite. |
| Deferred ALPHA-DEMO debt overlap | XM8 re-freeze (F-5) and ECOS reactivation (F-2) retain their recorded external destinations; this tranche added a 4-file pinned-drift delta that the authority-owned re-freeze event must absorb. |

Determination:

```text
Strategically Relevant   YES — core Chord capability: authored assembly
                         graphs execute under governance with evidence
Operationally Relevant   YES — `chorais run` developer/operator CLI path
Redundant                NO
Superseded               NO
```

---

# 5. Demonstration Value Review (AD4-5)

| Dimension | Value | Rationale |
|-----------|-------|-----------|
| Developer Experience | **HIGH** | Hand-authored assembly graphs now run end-to-end with honest, fail-closed errors; exit codes and envelope labels are truthful; deterministic replay via `chord test` |
| Operator Experience | **LOW** | The capability lands on the CLI execution path, not the operator web surfaces certified at ALPHA-DEMO:2 (presence/telemetry/governance). No operator-facing surface changed |
| Demonstration Narrative | **MEDIUM** | Strengthens the execution half of the defining message ("Governed determinism you can watch") — a beat that previously could not be executed live can now be shown, with evidence |
| Lattice Story | **NONE** | No Lattice/fabric involvement |
| Chord Story | **HIGH** | Directly realises the Chord promise: authored assembly → lowered canonical plan → governed execution → real cognition → persistent evidence → stable replay digest |
| Governance Story | **MEDIUM** | Governance continuity proven on the new path (AC-6 preflight/postflight, zero violations); fail-closed refusals proven (FAT-1..3); residual gap: tool-level governance events not visible in stage trace (F-1) |

---

# 6. Open-Issue Review (AD4-6)

Every residual item from the tranche, with destination. Nothing is silently
carried.

| ID | Item | Status | Destination |
|----|------|--------|-------------|
| F-1 | Tool-level governance preflight/postflight events not merged into stage trace (`DefaultStageExecutor._invoke_tool` drops `ToolInvocationResult.events`) | **OPEN** — recorded AP-1 presentation finding; surfaces are XM8-pinned | Successor evidence-presentation candidate; requires XM8 re-freeze window or authority-approved pin exception. Not a readiness blocker (memory-level governance evidence IS visible) |
| F-2 | `chorais run --mode replay` cannot re-execute ollama (ECOS replay hydration lacks the provider) | **DEFERRED** | ECOS Reactivation candidate domain (existing FUTURE CONCERN routing from the programme review); AC-8 satisfied by the ratified golden-replay instrument |
| F-5 | 4 pinned files gained drift from demo plumbing (`stage_executor.py`, `chord_to_scena.py`, `run_chord.py`, `chorais/cli/main.py`) atop 87 pre-existing drifted pinned files | **OPEN** — authority-owned | XM8 re-freeze event (deferred debt A4 destination, unchanged); the drift delta is recorded and must be absorbed by that event |
| F-3 / F-4 / F-6 | Truthfulness corrections (counter observer; failure posture + backend alias; DP-7-A fixture config) | **COMPLETE** — executed within the tranche | None; verified by regression suites |
| — | Governance-record gap: no ALPHA-DEMO:4 commission, DECOR, or closure act exists in `.fugue/`; implementation code entered history via `66e3d0cf` whose commit message does not mention ALPHA-DEMO:4 | **OPEN** — the meta-finding this review was commissioned to resolve | The Authority determination arising from this review (recorded in `.fugue/history/ALPHA-DEMO/`) closes it |

## 6.4 Provenance observation (recorded for completeness)

The implementation code (assembly lowering, observability wrapper, workspace
bridge) was committed under `66e3d0cf` "DEMO-AL:2 Completion - Presence
cleanup, some distributed stuff moved to archive for reinstating later" — a
commit message that does not reference ALPHA-DEMO:4. The evidence estate was
committed separately and explicitly under `975f6c7e` (E2-W1, Q7 ruling). The
work is fully in history and discoverable; only the *labelling* of the code
commit is imprecise. No correction is recommended — the determination record
itself (this review + the ensuing act) supplies the authoritative provenance
chain.

---

# 7. Disposition Analysis

All commissioned dispositions evaluated:

## D-1 ACCEPT

The tranche achieved its commissioned purpose: all eight acceptance criteria
SATISFIED, all three failure-acceptance tests SATISFIED, 747 regression tests
passing, capability in active use by successor work and current goldens.
**Candidate.**

## D-2 ACCEPT AND ARCHIVE

Distinguished from D-1 only by requiring an archiving action. No archive action
is appropriate or needed: the evidence estate is already committed at its
discovery location (`tests/results/ALPHA-DEMO/ALPHA-04/`), fully discoverable
and inspectable (AL3-P13 satisfied by in-place preservation). Moving it would
add churn without governance value. **Rejected** — no archive action required.

## D-3 SUPERSEDED

Requires the value to have been incorporated elsewhere. It was not: the
lowering pathway is the primary value and remains live; later work built *on*
it rather than replacing it. **Rejected.**

## D-4 MERGE TO FUTURE CONCERNS

Requires the work to be incomplete. It is complete against its commissioned
scope; residual items (F-1, F-2, F-5) are bounded, recorded, destinationed
carried risks — not undelivered commissioned outcomes. **Rejected.**

## D-5 REMAIN OPEN

Requires additional authority action beyond a determination. The only missing
element is the determination itself — which is precisely what this review
enables. **Rejected.**

## Recommendation (single, unambiguous)

```text
RECOMMENDED DISPOSITION: ACCEPT

ALPHA-DEMO:4 achieved its commissioned purpose.

Residual items F-1, F-2 and F-5 are carried risks with recorded
destinations, not open acceptance conditions.
```

Upon acceptance, OI-1 is dispositioned and the ALPHA-DEMO programme carries
no open acceptance condition under its banner.

---

# 8. Closure Impact Review

If ALPHA-DEMO:4 receives the recommended ACCEPT disposition:

```text
CLOSURE IMPACT: NO BLOCKER
```

- The ALPHA-DEMO Programme Review's sole qualification (OI-1) is removed.
- Tranches 1–3 closures remain sound (verified in the programme review).
- The post-closure framing holds: ALPHA-DEMO was COMPLETE·SUCCESS at
  2026-11-23 closure; ALPHA-DEMO:4 stands as a post-closure commissioned
  activity that strengthened (not reopened) the closed estate.
- Programme closure review can proceed with complete authority coverage.

---

# 9. Review Verdict Summary

| Assessment Area | Verdict |
|-----------------|---------|
| AD4-1 Original intent | Wiring gap, not capability expansion — evidenced by S-1..S-4; formal act absent from `.fugue/` (the OI-1 meta-finding, honestly recorded) |
| AD4-2 Implementation | All commissioned WPs Implemented; two out-of-scope items correctly Not Implemented; two authority-owned events correctly untouched |
| AD4-3 Evidence | HIGH quality; 8/8 AC + 3/3 FAT SATISFIED with committed artefacts; 747 regression passes; no fabrication |
| AD4-4 Successor relevance | Strategically and operationally relevant; neither redundant nor superseded |
| AD4-5 Demonstration value | Chord Story HIGH, DevEx HIGH, Narrative MEDIUM, Governance MEDIUM, Operator LOW, Lattice NONE |
| AD4-6 Open issues | F-1 OPEN, F-2 DEFERRED, F-5 OPEN (authority-owned); all destinationed |
| Disposition | **ACCEPT** (single recommendation) |
| Closure impact | **NO BLOCKER** |

---

# Provenance

```text
Evidence estate      tests/results/ALPHA-DEMO/ALPHA-04/ (19 files, commit 975f6c7e)
Implementation       chord/bootstrap/assembly_lowering.py,
                     chord/bootstrap/observability.py,
                     chorais/runtime/ollama_workspace_bridge.py,
                     chord/bootstrap/chord_to_scena.py,
                     chord/bootstrap/run_chord.py,
                     chorais/runtime/stage_executor.py,
                     chorais/cli/main.py, chord/test_runner/cli.py,
                     chorais/runtime/hydration.py          (commit 66e3d0cf)
Fixtures/golden      tests/fixtures/breakthrough/sky_blue.chord,
                     sky_blue_unknown_model.chord,
                     sky_blue.chord.golden.json
Authority rulings    AD-DEMO-AL2-COMPOSITE-01 Q7 (DEMO-AL:2 session-log §7.1)
Prior finding        ALPHA-DEMO-PROGRAMME-REVIEW.md OI-1
This review          .fugue/history/ALPHA-DEMO/ALPHA-DEMO-4-REVIEW.md
```

**NEXT AUTHORITY EVENT:**
AD-ALPHA-DEMO-4-REVIEW-01 (OI-1 disposition determination)

---
END OF REVIEW
