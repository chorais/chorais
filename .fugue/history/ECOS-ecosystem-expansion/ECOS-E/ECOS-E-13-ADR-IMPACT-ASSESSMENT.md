# ECOS-E:13 — ADR Impact Assessment

**Work Unit:** ECOS-E:13
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

Assessment of whether ECOS-E:13 requires ADR action for the normative
governance stack. The E:13 commission explicitly authorises **no** ADR
changes, extensions or supersessions without separate authority action.

## Assessment

| ADR | Title | Impact | Rationale |
|-----|-------|--------|-----------|
| ADR-0093 | Engine Boundary Architecture & Protocol | No Action | E:13 adds no new layer, no governance engine, no registry or admission authority shift. The runtime reads the registry only through the read-only E:12 projection; selection is snapshot-based, never admission-capable. Resolution, selection and consumption surfaces are E:13 runtime machinery, not authority surfaces. |
| ADR-0107 | Memory Layer Separation | No Action | No layer was created, merged or moved. Capability machinery lives in one new module (`chorais/memory/capability_runtime.py`) within the existing memory layer. |
| ADR-0108 | Execution Memory Contract | No Action | No execution-side contract changed. Execution identity continues to flow through the boundary. |
| ADR-0109 | Provider Memory Contract | No Action | Providers remain context-free. `capabilities()` remains the single source of truth; E:13 consumes only its E:12 projection. No provider-protocol expansion occurred. |
| ADR-0110 | Memory Boundary Layer | No Action | Boundary ownership strengthened: replay consumption as a provider capability is structurally prohibited (`E13-CON-004`); persist/recover/replay route through the boundary unchanged. |
| ADR-0111 | Identity Carriage Model | No Action | Identity carriage is preserved end to end through capability-aware flows (demonstrated by the special assessment: identity continuity survives persist → terminate → recreate → recover → replay). |
| ADR-0112 | Memory Space Topology | No Action | No topology concept touched. |
| ADR-0113 | Memory Lifecycle, Persistence & Recovery Model | No Action | Lifecycle semantics remain boundary-owned; persistence facts continue to flow from the boundary. The E:11 lifecycle state machine is untouched. |
| ADR-0114 | Memory Provider Capability Model | No Action | E:13 is the first *runtime realisation* of ADR-0114. Every determination was implemented as specified: Determination 2 (declaration model), Determination 3 (negotiation lifecycle, strengths, declared-fallbacks-only), Determination 4 (name-primary/kind-refined/capability-verified; no capability-driven discovery), Determination 5 (delete as Class B optional capability-gated operation; boundary-owned meaning), Determination 6 (replay-survivable derived, rejected at requirement construction), Determination 7 (no capability evolution machinery added; controlled vocabulary respected, undeclared keys warned not accepted). No determination required amendment, clarification or extension. |

## Evidence standard

Every row is supported by source-code evidence (E-S:
`chorais/memory/capability_runtime.py`) and test evidence (E-T:
`tests/memory/test_capability_runtime.py`, 61 tests passing). The
runtime-integration special assessment provides runtime evidence (E-R) that
no architectural guarantee regressed under capability-aware execution.

## Determination

**No ADR action** is required for any ADR in the normative stack. E:13
implemented the ratified model; it changed no ratified decision.
