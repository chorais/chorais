# ECOS-CORE — Plugin Foundation Implementation

> Informational and non-authoritative (FM-M1). The authoritative records of
> this tranche remain the session log, DECOR, ADRs, and authority records.

## Purpose

ECOS-CORE converts the ratified plugin-architecture corpus (ADR-0101…ADR-0106) from architectural design into executable platform infrastructure. ECOS-D produced the architecture and demonstrated a delegated-provider substrate; the six ADRs were then drafted and ratified. ECOS-CORE now implements that corpus as a complete, operational, validated plugin substrate so that future tranches — ECOS-E first — can build on the platform rather than inside it.

## Success Criteria

- Architecture, implementation, tests, and acceptance criteria all exist and pass; the platform is operational — not merely compiling.
- Every ADR (0101…0106) reaches VALIDATED through recorded evidence: all four test categories (unit, integration, golden, dark) executed and passing; per-ADR acceptance criteria demonstrated; status progression evidence-gated (never by assertion).
- The ADR Compliance Register records full per-ADR status with evidence locators.
- Commission acceptance criteria AC-1…AC-7 demonstrated (architectural fidelity, runtime completeness, registry completeness, test completeness, tests pass, governance traceability, extensibility).

## In Scope

- CORE-D1 Plugin Foundation Implementation Plan (foundation design consolidation)
- CORE-D2 Plugin Runtime (discovery, registration, resolution, activation, loading)
- CORE-D3 Capability Registry (registration, discovery, resolution, metadata, introspection)
- CORE-D4 Plugin Contracts (Plugin / Capability / Extension / Registry / Lifecycle)
- CORE-D5 Governance Integration (hooks, audit, traceability, resolution logging, provenance — per ADR direction)
- CORE-D6 Validation Framework (unit / integration / dark / golden, automated)
- CORE-D7 Operational Validation (evidence, coverage, acceptance, platform readiness)

## Out of Scope

- ECOS-E capabilities (provider features: memory, knowledge, data/flow, identity/trust content)
- Business workflows
- Any redesign of ADR-0101…ADR-0106 (implemented as written; implementation-design details only)
- Alternative plugin models or alternative registry models
- Modification of `docs/adr/`, ADR-GOV, or any protected area; opening ECOS-E
- FM-M6 concepts (Project Scope formalisation remains a recorded future concern)

## Expected Deliverables

- Plugin Foundation Implementation Plan (CORE-D1)
- Operational plugin runtime and capability registry (CORE-D2, CORE-D3)
- Published executable contract layer (CORE-D4)
- Governance integration surfaces with traceable resolution paths (CORE-D5)
- Automated four-category validation framework and executed validation evidence (CORE-D6, CORE-D7)
- ADR Compliance Register + ADR Validation Matrix + per-ADR acceptance criteria records (Addenda A–C)

## Potential Follow-On Work

- ECOS-E (Provider Expansion: Cognition & Memory) — NOT OPENED; first major consumer of the platform (separate fugue-tranche-open event)
- ECOS-F/G/H (provider expansion) and ECOS-I (Plugin Formalisation & Architecture — 2nd Pass; re-pins the plugin surface) — NOT OPENED
- Platform gaps discovered through ECOS-E use → platform refinement where required
- P-4 `strip_injected_values` unification timing (authority decision; ECOS-I / successor ADR)
- ADR-0104 OQ-7 selection policy-layer precedence freeze (to be surfaced in CORE-D1; potential authority decision)

## Executive Summary

ECOS-CORE is the ECOS programme's implementation tranche for the plugin foundation. Following ECOS-D's architecture pass and the ratification of six plugin-architecture ADRs, this tranche builds the actual platform: plugin discovery, registration, resolution, activation and loading; an operational capability registry; executable plugin contracts; governance integration; and a four-category automated validation framework — then proves it all. The tranche is governed by an evidence-first rule: an ADR counts as implemented only when tests exist, pass, and demonstrate the ADR's acceptance criteria, and the programme closes only when all six ADRs are validated through recorded evidence. Standing pauses and truth-scale boundaries from the predecessor carry forward unchanged. When ECOS-CORE completes, ECOS-E can be built on top of the platform rather than inside it.