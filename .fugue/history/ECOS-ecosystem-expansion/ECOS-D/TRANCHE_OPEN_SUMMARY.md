# ECOS-D — Plugin Formalisation & Architecture (1st Pass)

## Purpose

ECOS-D exists to close the capability gap between **classified** plugin-ecosystem knowledge and **formalised** plugin architecture: to formalise and validate the plugin architecture for the ECOS ecosystem against the ratified ECOS-C baseline (ADR-0095–0100 + DESIGN-01–05), and to determine — on evidence — whether foundational plugin-substrate implementation is required to validate the resulting architecture. It anchors programme outcomes O4 (one ratified plugin architecture, first pass: manifest, lifecycle, discovery, capability advertisement, permissioning, versioning, provider interface taxonomy) and O7 (entry debt consumed — the §A1 CLI Mode B wiring item adopted at opening, D-R3). The tranche is architecture-led (D-R2): architecture remains primary, implementation remains subordinate, and provider delivery remains outside the primary mission. ECOS-I holds the 2nd Pass.

## Success Criteria

- A recorded formalisation posture for the plugin ecosystem, aligned against the ratified ECOS-C baseline, such that downstream tranches (ECOS-E…I) and plugin authors consume recorded artefacts rather than reconstructing plugin intent from code and history.
- Each commissioned unit (ECOS-D:1…:7) closes with a recorded, accepted artefact (classification record, ADR, or validated formalisation/substrate as commissioned).
- The §A1 debt item explicitly dispositioned (achieved at opening via D-R3) and its execution outcome (ECOS-D:5) recorded at closure.
- No capability claim promoted between Planned/Implemented/Demonstrated/Operational/Production-Proven; `tests/results/ECOS/ECOS-D/` posture truthful for the chartered mode.
- Governance posture maintained end-to-end (AC3): pauses in force or lifted only by separate recorded authority acts; certified-surface work carries its own authority event; xm8 pin breaks stay loud.
- Honest boundaries on the truth scale (AC7); reconciliation with 0 UNKNOWN destinations; every declared unit terminal and reconciled at tranche end.

## In Scope

- **ECOS-D:1** — Plugin contract & registration-surface formalisation: what a plugin is, what it may inject, what boundaries it crosses; how plugins register (registry families, `extra_registries` intake, category entry points `{prefix}.registry_providers`).
- **ECOS-D:2** — Dependency-expression semantics (1st Pass), consuming TR-9's identity/trait/hybrid classification; aligned to DESIGN-02/DESIGN-05; no query language or resolver creation.
- **ECOS-D:3** — Capability advertisement & consumer census (`required_tool_capabilities` producer/consumer set) as contract input.
- **ECOS-D:4** — Plugin-injected registry intake & fallback census (`extra_registries` + `get_entry` fallback population; H1 intake path).
- **ECOS-D:5** — §A1 execution: CLI Mode B transport wiring + operator-facing installed-CLI provider invocation (D-R3); certified-surface authority event before provider-path/transport implementation; deterministic-path byte-identity; real-wired tests.
- **ECOS-D:6** — XM8 S7 stale-pin handling (handling only; freeze discipline unchanged; no tranche-level refreeze).
- **ECOS-D:7** — C-2 substrate integration & provenance-boundary architecture (D-R4 re-scope): architecture, formalisation, ownership determination, dependency modelling, plugin substrate integration, provenance-boundary definition; foundational implementation where required to validate the architecture.

## Out of Scope

- Provider delivery and feature delivery — no AWS, RabbitMQ, Qdrant, RAG, PDF, memory, or cloud-provider functionality (D-R2/D-R4; Activation Grant BOUNDARIES). Provider-feature work belongs to ECOS-E…H.
- Registry unification or semantic-resolution rework — the ratified ADR-0095–0100 baseline is consumed, never re-litigated.
- ECOS-E…H estates (memory/persistence, knowledge/content, data/flow, identity/trust) and their routed items (P-6 → ECOS-E; P-5/P-8 → DX).
- `chord/lowering/inheritance_sanity.py` retirement; XM8 reconciliation and programme-close work (S7 handling is the only ECOS-D touchpoint).
- "No ADR-RX-01 implementation" — standing pause IN FORCE (A1); nothing lifted as a side-effect of any work.
- Blueprint domain — Authority Reserved (U-C5-1); no plugin artefact assumes a blueprint referent.
- ECOS-D shall not define or implicitly resolve: ECOS-C findings reopened; Blueprint; NATOS; Identity Correlation; Identity Retirement; a generic Trait→Identity resolver (Activation Grant BOUNDARIES; AD-ECOS-D-CHARTER-01 §7).
- Cognition-engine redesign/refactoring/migration; distributed substrate/mesh/Sutarti; provider-path formalisation beyond the §A1 scope; HITL-4 multi-node validation; hidden compatibility architecture.
- Query-language or resolver creation (explicitly excluded from ECOS-D:2).
- The ECOS-I 2nd Pass (freeze/Executive Summary posture) — ECOS-D is the 1st Pass only.

## Expected Deliverables

- A ratified-or-assessed plugin contract & registration-surface model (ECOS-D:1).
- 1st-Pass plugin dependency-expression semantics record (ECOS-D:2).
- Capability advertisement/consumer census record (ECOS-D:3).
- Plugin-injected registry intake & fallback census record (ECOS-D:4).
- §A1 execution outcome: CLI Mode B transport wiring + operator-facing installed-CLI provider invocation, executed under the certified-surface authority event, deterministic-path byte-identity, and real-wired test discipline (ECOS-D:5).
- XM8 S7 stale-pin handling record (ECOS-D:6).
- C-2 substrate integration & provenance-boundary architecture record (ECOS-D:7).
- ADRs / design artefacts / architecture artefacts where evidence supports them (approval-gated — the opening grants analysis, formalisation, and architecture formation, not approvals).

## Potential Follow-On Work

- **ECOS-E/F/G/H Provider Expansion tranches** — consume the plugin surface ECOS-D formalises (contracts, registration, dependency, capability, categorisation, trust, loading mechanisms); ECOS-E additionally owns the routed P-6 versioning stubs.
- **ECOS-I Plugin Formalisation & Architecture — 2nd Pass** — consumes the 1st-Pass formalisation; holds the freeze/Executive Summary posture.
- Provider-feature delivery (cognition, memory, knowledge, content, data, flow, identity, trust estates) — routed to ECOS-E…H, outside ECOS-D's mission.
- P-5/P-8 remain routed to the DX Programme (not ECOS-D work).
- `inheritance_sanity.py` retirement — standing successor input for a future tranche (RET-1 doctrine: Copy → Verify → Archive → Then Retire).

## Executive Summary

ECOS-D formalises and validates the ECOS plugin architecture on the foundation ECOS-C ratified. Where ECOS-C classified and unified the registry/semantic-resolution estate (ADR-0095–0100), ECOS-D turns that baseline into the recorded plugin substrate: what a plugin is and may inject, how plugins register and advertise capabilities, how dependencies are expressed, how plugin-injected registries integrate — and, where architectural validation requires executable proof, a minimum viable foundational plugin-substrate implementation (discovery, registration, manifests, dependency declarations, capability declarations, categorisation, loading, lifecycle infrastructure). Architecture remains primary and implementation subordinate: the tranche delivers no provider features (no AWS, RabbitMQ, Qdrant, RAG, PDF, memory, or cloud-provider functionality) — those belong to ECOS-E…H, which will consume the surface ECOS-D formalises. The tranche also executes the adopted §A1 debt item (CLI Mode B transport wiring + operator-facing installed-CLI provider invocation, under the certified-surface authority gate), handles the XM8 S7 stale pin (handling only), and realises the re-scoped C-2 provenance remainder as substrate architecture. It lifts no standing pauses, works under the re-adopted P-S4–P-S8 disciplines and the ratified FM-M1/FM-M2/FM-M3 methodology baseline, and respects the 1st-Pass boundary (ECOS-I holds the 2nd Pass).

> Informational and non-authoritative (FM-M1). The authoritative records of this tranche remain the session log, DECOR, ADRs, and authority records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/session-log.md`, `DECOR.md`.