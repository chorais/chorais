# AUTHORITY COMMISSION — WS-2 SCOPE REBASE AND PLUGIN/TOOL EXECUTION PLACEMENT ASSESSMENT

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-SCOPE-REBASE-AND-TOOL-PLACEMENT-ASSESSMENT-01`
**Programme:** `CHORAIS-MVP-ER-01`
**Authority:** `figurativelycthulhu`
**Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** DRAFT FOR AUTHORITY ISSUANCE; EVIDENCE/DESIGN ONLY; NO WS-2 IMPLEMENTATION RELEASE

## 1. Mandate and baseline

Conduct a bounded, current-tree reassessment of never-commissioned WS-2. The original accepted assessment package §D3 describes **cognitive orchestration**; accepted WS3-C residual/triage instruments also refer to WS-2 as **Plugin and Tool Execution Realisation**. The remit conflict must be resolved explicitly rather than inherited into an implementation commission. Start from `WS2-READINESS-ASSESSMENT-01.md` (Commission-02 R-06), original MVP assessment §0/§D3/§D4, WS3-C-D11 and its Authority acceptance/triage matrix, and the accepted WS-3..WS-7, WS-LE, CLE and relevant ECOS-J/RC successor records. Recheck actual HEAD, not stale assessment line numbers. No assumption that a named successor tranche is active or has accepted ownership without evidence.

**Proposed working hypothesis for assessment, not pre-decided outcome:** retain WS-2 as cognitive-orchestration realisation; route plugin/tool execution implementation to the accepted post-WS-3 triage and appropriate ECOS-J/RC successors. Test this hypothesis against authoritative ownership, dependency and integration evidence, and identify any genuinely inseparable seam requiring joint acceptance.

## 2. Bounded cognitive-orchestration reassessment

Inventory the current Chord-reachable execution path and the programmatic cognitive/cluster path. Trace input-to-output identity, persona cognition/configuration, strategy selection, arbitration/consensus metadata, cluster and Assembly composition, concurrency/fan-out, cancellation/timeout, failure/error propagation and provenance/replay. Classify each original §D3 finding as `REMEDIATED`, `PARTIAL`, `STILL LIVE`, `SUPERSEDED`, or `UNVERIFIED`, with code references and a reproducible narrow test or explicit evidence gap.

**Mandatory focal checks:**
- `chorais/runtime/cluster_executor.py:159`: Registry-route `PersonaIR(... cognition={})` loss.
- `chorais/runtime/assembly_executor.py:463`: node-route cognition loss.
- `chorais/runtime/assembly_executor.py:486`: cluster reconstruction cognition loss.
- Distinguish `cluster_executor.py:172` reference extraction from actual preservation of declared cognition.
- Reassess original first_non_empty arbitration, confidence=0.5 fan-out, record-only cluster semantics, in-cluster communication, sequential fan-out and absent stage timeout/cancellation without asserting they remain true merely from the historical assessment.
- Re-root or explicitly retire the historical **33-red-test** residual against the current test population; do not silently import its old count or original 85/100 confidence.
- Respect WS6-C/D cluster identity, output, decision/quorum/arbitration distinctions and WS-7 accepted-output, typed-error, attribution and zero-call replay contracts.

Propose the **smallest coherent WS-2 implementation slice**, with candidate separation between (a) cognition-preservation correctness, (b) strategy/weight evidence, (c) bounded fan-out and deterministic post-join merge, and (d) optional cluster communication. Do not silently introduce CLE `callback`/`event`/`signal`/`hook` grammar or execution semantics; CLE is `OPEN / DESIGNED / RATIFIED / NOT STARTED` and governs future communication design.

## 3. Small plugin/tool execution placement analysis

Perform a deliberately limited ownership/placement analysis, **not** a second broad plugin implementation assessment:
1. Enumerate unresolved plugin/tool execution failures and seams actually carried by WS3-C, WS-4/WS-5, RC-WS5A tool-binding, RC-I11-1/RC-P4-1 and ECOS-J (verify actual record names, states and owners).
2. Distinguish provider identity/binding, Registry discovery/selection, plugin invocation bridge, tool execution lifecycle, error/provenance/journal/replay, foreign execution adapters and developer diagnostics. Identify which are implementation defects versus policy/architecture gaps.
3. Produce a **placement decision matrix**: concern; canonical owner; evidence of existing acceptance/commission; interface with WS-2; prerequisites; proposed next commission; duplicate-ownership risk; required GOV/DX/ECOS/RC involvement.
4. Test three alternatives: **A** place tool execution in WS-2; **B** retain post-WS-3 triage/ECOS-J/RC ownership; **C** split only a demonstrably inseparable cognitive-to-tool seam with an explicit joint interface. Recommend one with reasons and cite the accepted WS3-C routing. Do not assume the later phrase "Plugin and Tool Execution Realisation" silently superseded original WS-2 §D3.
5. If no accepted successor ownership is actually available, identify the specific missing Authority decision rather than assigning it by inference.

## 4. Required outputs

**WS2-D1:** Current-state inventory and original-vs-current §D3 findings matrix.
**WS2-D2:** Reproducible focal evidence for cognition loss, strategy/arbitration, fan-out, failure and the 33-red-test residual.
**WS2-D3:** Plugin/tool execution ownership and placement matrix with A/B/C alternatives and recommended Authority routing.
**WS2-D4:** Rebasing determination: WS-2 purpose, explicit inclusions/exclusions, inherited contracts, dependency graph and risks.
**WS2-D5:** Proposed bounded WS-2 implementation milestones, acceptance criteria, golden/dark/integration tests, rollback, protected-surface impacts and estimated blast radius.
**WS2-D6:** Authority decision register and a **draft only** WS-2 implementation commission, marked NOT RELEASED.
**WS2-D7:** Evidence report with baseline, file/line references, local recording footprint, scratch and preservation state, and GREEN/AMBER/RED recommendation.

## 5. Acceptance gates

**AC-01** Original/competing WS-2 remits and accepted authority sources distinguished.
**AC-02** Current cognitive path traced and findings classified with honest evidence.
**AC-03** Cognition={} losses independently checked; no unsupported assumption of repair.
**AC-04** Historical 33-red-test residual re-rooted or expressly retired.
**AC-05** Plugin/tool ownership options compared and double ownership avoided.
**AC-06** Successor owner is evidenced or unresolved Authority decision flagged.
**AC-07** Smallest coherent WS-2 slice and explicit exclusions documented.
**AC-08** WS-7, WS6-C/D, CLE and GOV boundaries preserved.
**AC-09** No implementation or protected-surface changes, no remote push, scratch preserved.
**AC-10** Draft implementation commission is clearly unreleased; STOP for Authority.

## 6. Restrictions and sequencing

Evidence/design only. Read-only source inspection and tightly scoped tests if necessary to establish facts; no code remediation, parser regeneration, grammar changes, certified-surface or pin edits, NATOS migration, fixture rewrites, WS-2 activation or tool execution implementation. Preserve Pause #12 and all thirteen pauses; XM8 405/LOCKED digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; M7/parser pins and reserved-word 118; FCQR statuses; existing error/replay/governance contracts. Use Fugue agent skills, exact per-path staging, local commits only and no remote push.

The assessment may proceed while WS-LE preservation is prepared, but **WS-2 implementation release** remains a separate Authority act after scope rebase and applicable programme readiness decisions. Return D1-D7 and STOP.

**Signed for proposed commission:** `figurativelycthulhu`
