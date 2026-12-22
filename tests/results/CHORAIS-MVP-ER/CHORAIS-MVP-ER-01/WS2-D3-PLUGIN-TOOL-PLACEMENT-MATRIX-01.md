# WS2-D3 — Plugin/Tool Execution Ownership and Placement Matrix

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS2-SCOPE-REBASE-AND-TOOL-PLACEMENT-ASSESSMENT-01
**Executor:** Zed (FM-M7 Fugue-Fast) · **Assessment HEAD:** `e3feade3` · **Date:** 2026-12-22
Deliberately limited placement analysis per commission §3 — not a second broad plugin assessment. No implementation authorised.

## 1. Verified record states (actual names, states, owners)

| Record | State | Owner / destination (verified verbatim) |
|---|---|---|
| `RC-I11-1` (FCQR row 146) | OPEN | Owner CHORAIS-MVP-ER-01 (carried from closed WS-1, finding DG-I11-1); destination "ECOS-J Plugin Formalisation, or a separately authorised corrective commission"; plugin identity collision (last-wins overwrite), explicit collision refusal reserved to successor commission |
| `RC-P4-1` (FCQR row 147) | OPEN | Owner CHORAIS-MVP-ER-01 (carried from closed WS-1 Phase 4); destination "ECOS-J Plugin Formalisation or a separately authorised bridge-diagnostic activity"; admission-refusal reason not carried into canonical Chord-visible error |
| `RC-WS5A-TOOL-BINDING-01` (FCQR row 148) | OPEN, DEFERRED | "no separately established successor owner found in Fugue (2026-12-15 verification); final owner designation remains with the destination-establishing Authority act"; persona+tool co-execution impossibility within frozen provider/tool contracts; NO tool-layer implementation authorised |
| `RC-WS3C-3` (FCQR row 143) | OPEN | Post-WS-3 maintenance triage; routing recorded in WS3-C acceptance §5: plugin identity/admission failures → RC-I11-1/RC-P4-1 (ECOS-J); **tool execution failures → WS-2**; HITL-3 historical tests → Authority-reserved. **Triage commission never issued** (no instrument exists) |
| **ECOS-J** | **RATIFIED BUT NOT OPENED** | AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01 realignment (2026-12-11, tranche-map `:17-realignment-ratification-01`): "ECOS-G/H/I/J successor structure RATIFIED (none opened)"; ECOS-J = Plugin Formalisation (Chorais + Canonical Documentation) |
| ECOS-D (Plugin Formalisation & Architecture — 1st pass) | CLOSED | Capability determination: Delegated Provider Substrate Implemented + Demonstrated, NOT Operational/Production-Proven |
| ECOS-CORE (Plugin Foundation Implementation) | CLOSED | ADR-0101..0106 VALIDATED → ACCEPTED FOR OPERATIONAL USE |
| ECOS-F:17 | ACTIVE | WS-G/WS-S active; plugin formalisation is out of F:17 scope |
| Provider-admission fail-closed version gate | INTACT (accepted design) | `chorais/execution/admission.py` ADR-0151 A-1 three-source version carrier; missing/inconsistent version → `RegistryIdentityVersionError` fail-closed. WS1 X8419 loader disposition added the bounded `local_development_plugins` policy pathway (LD-1..LD-8); strict pathway byte-unchanged otherwise. The historical "real third-party participation formally BLOCKED" framing is **clarified**: fail-closed versioning is the accepted posture (not a pending defect); third-party participation is possible where distribution metadata agrees; the bounded LD pathway exists for explicitly authorised local candidates |

## 2. Concern decomposition and ownership assignment

| Concern | Implementation defect vs policy/architecture gap | Canonical owner (evidence-based) | Interface with WS-2 |
|---|---|---|---|
| Plugin identity collision (last-wins) | Implementation gap in registration precedence; behaviour decision reserved | RC-I11-1 → ECOS-J (not opened) or separate corrective commission | None — registry admission domain |
| Admission-refusal carriage to Chord-visible error | Implementation gap in error surfacing | RC-P4-1 → ECOS-J or bridge-diagnostic activity | None — admission diagnostics |
| Fail-closed version gate | Accepted design (ADR-0151); LD pathway authorised | WS1 X8419 disposition; frozen admission surface | None |
| Persona+tool co-execution (RC-WS5A-TOOL-BINDING-01) | Architecture/frozen-contract gap: three fixed provider identities, `mapKey` grammar limitation, 15 fixed `_TOOL_CAPABILITY_IDS`, `bind_target` fallback, unwired `IntrinsicToolExecutor` in `run_chord.py` | **No established owner**; destination-establishing Authority act required | None direct — tool layer, not cognition |
| Post-WS-3 triage of 39+1 legacy failures (RC-WS3C-3) | Test-estate obligation | **Uncommissioned**; routing matrix exists in WS3-C acceptance | The triage matrix routes *tool execution failures → WS-2* — the only recorded WS-2 touchpoint |
| Tool invocation bridge / tool execution lifecycle | Implemented and accepted in WS-4/WS-5 surfaces (provider/tool stage dispatch, retries, fallbacks, provenance) with WS-7 canonical errors | CHORAIS-MVP-ER-01 accepted contracts | None outstanding beyond the co-execution composition above |
| Cognitive orchestration (cognition loss, arbitration, fan-out, timeout) | Implementation defects on managed path; semantic gaps on canonical path | **WS-2 rebased** (this commission's subject) | — |

## 3. Alternatives compared

| | A: place tool execution in WS-2 | B: retain post-WS-3 triage + ECOS-J/RC ownership | C: split only a demonstrably inseparable seam |
|---|---|---|---|
| Remit coherence | WS-2's only authoritative original scope is cognitive orchestration (assessment §0/§D3/§D4). "Plugin and Tool Execution Realisation" appears only in WS3-C residual/triage instruments, as a triage **routing label**, not a scope definition | Keeps WS-2 remit = original authoritative scope; tool concerns keep their recorded destinations | Preserves both remits; splits only if a seam proves inseparable |
| Duplicate-ownership risk | **High**: would double-own RC-I11-1/RC-P4-1 (identity/admission) and collide with RC-WS5A-TOOL-BINDING-01's frozen-contract governance | Low: existing FCQR ownership preserved | Low if seam is genuinely atomic |
| Evidence of accepted authority | None — no instrument assigns tool execution to WS-2 | WS3-C acceptance disposition §5 + FCQR rows 143/146/147/148 | n/a |
| Destination availability | n/a | ECOS-J is ratified-but-NOT-OPENED — routing is valid as destination, activation requires an Authority opening act | n/a |
| Prerequisites | Would require re-freezing XM8-pinned frozen provider/tool surfaces under WS-2 authority | Requires: post-WS-3 triage commission (missing), ECOS-J opening act (separate Authority decision) | Requires evidence of an inseparable cognitive-to-tool seam |

**Seam test for Option C:** the commission required identifying any "genuinely inseparable cognitive-to-tool seam". Evidence: the cognitive stack (persona/cluster routing, arbitration, fan-out) and the tool stack (provider/tool stage dispatch, provider binding, admission) share **no code-level seam requiring joint acceptance** — the managed and canonical paths dispatch persona and tool stages through separate boundaries (`scena_executor.py:775-810` vs `stage_executor.py:1070-1073`; tool stages dispatch through the provider engine). The only recorded interaction is the RC-WS5A-TOOL-BINDING-01 composition finding (a scena containing both a persona stage and a successful downstream tool stage), which is a **provider-binding/grammar** concern, not an orchestration concern: its three blocking causes (fixed provider identities, `mapKey` grammar, fixed capability IDs) live entirely in the frozen tool/provider surfaces. No inseparable seam exists.

## 4. Recommendation

**Option B** — with one honest caveat and one boundary correction:

1. **Caveat (flagged, not resolved):** the accepted routing destinations are not all immediately available. ECOS-J is ratified-but-not-opened; the post-WS-3 triage commission has never been issued; RC-WS5A-TOOL-BINDING-01 has no designated owner. Option B therefore means "the recorded destinations are correct", **not** "the destinations are active". Each requires its own Authority act: (a) issue the post-WS-3 triage commission (which would also finally execute the WS3-C-directed residual reconciliation); (b) separately decide the destination-establishing act for RC-WS5A-TOOL-BINDING-01; (c) ECOS-J opens under ECOS programme authority in its own sequence.
2. **Boundary correction:** the WS3-C triage routing line "tool execution failures → WS-2" must not be read as assigning tool-execution *ownership* to WS-2. Under the rebased WS-2 (cognitive orchestration), that routing line is **retired as a WS-2 pointer**: any tool-execution failures found by the eventual triage route to the FCQR rows above, not to WS-2. This prevents the WS3-C-era remit conflict (the conflict the commission ordered resolved explicitly) from being silently inherited into an implementation commission.
3. The WS-2 remit conflict is resolved **explicitly** as required: WS-2 is Cognitive Orchestration Realisation (original assessment §0/§D3/§D4, the only authoritative original scope); "Plugin and Tool Execution Realisation" is not adopted as a WS-2 remit.

— WS2-D3 END —
