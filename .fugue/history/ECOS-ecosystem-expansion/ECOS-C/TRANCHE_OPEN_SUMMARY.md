# ECOS-C — Registry Unification & Semantic Resolution

## Purpose

ECOS-C exists to investigate the registry estate classification-first: to determine what authoritative resolution surfaces exist — registry families, registries, resolution paths, and canonical entry surfaces — and to classify each by ownership, authority, execution, and resolution separately, before any consolidation or unification question is even considered. It anchors programme outcomes O3 (one deterministic registry hub with semantic, capability-aware resolution; RegistryHub determined — not assumed — as the definitive local registry entrypoint; canonical registry layer serving blueprints, providers, capabilities, and extensions) and O8 (one unified ecosystem discovery model). The tranche also owns the disposition of the adopted C-2 provenance remainder. Its posture is evidence-first: apparent duplication is tested, not presumed.

## Success Criteria

- Registry family's authority/ownership/competition classification recorded on evidence before any consolidation commissioning.
- One deterministic resolution model demonstrated across the unified registry surfaces — no competing authoritative resolution paths (Single Resolution).
- RegistryHub evidenced (or not) as the definitive local registry entrypoint.
- Semantic (capability-aware) resolution behaviour evidenced by recorded validation artefacts in `tests/results/ECOS/ECOS-C/`.
- The C-2 remainder explicitly dispositioned (adopted / deferred / re-scoped / rejected) with recorded justification.
- Suite baseline stable with every failure raised, surfaced, and attributed.
- No hidden compatibility architecture (zero prohibited patterns on fresh sweep).
- O3 evidence posture present at closure such that successor tranches (ECOS-D, ECOS-E…I) can consume the unified registry hub without reconstructing its intent from history; O8 discovery model anchored.

## In Scope

- Registry-family census and classification (evidence-first) across canonical, runtime, federation, provider, and capability registries — resolution paths, executed/dormant status, ownership, authority competition.
- Single-resolution-model consolidation where evidence shows it is required (no consolidation assumption).
- Definition of semantic (capability-aware) resolution for the unified hub.
- RegistryHub definitive-entrypoint determination on evidence.
- Canonical registry layer scoping (blueprints, providers, capabilities, extensions).
- O8 discovery-model anchoring across local, registry, provider, capability, blueprint, and extension discovery.
- C-2 provenance-remainder disposition (eligible follow-on item; not commissioned).

## Out of Scope

- P-5 upgrade chain and P-8 minor-chord expander (DX Programme — authoring/ergonomics concerns).
- P-6 versioning stubs (ECOS-E — memory/persistence/storage/lifecycle concerns; boundary observed, never absorbed).
- Retirement of `chord/lowering/inheritance_sanity.py` (standing successor input; no retirement/archive/code-modification authority exists; RET-1 preservation doctrine applies if ever elected).
- XM8 reconciliation and programme-close work (programme-close owned; no tranche-level refreeze).
- Distributed substrate, mesh, Sutarti, and provider-path formalisation work.
- `_diag_golden.py` (programme-level discretion).
- ECOS-D routed items (CLI Mode B transport wiring; S7 stale pin) and plugin architecture formalisation (ECOS-D territory).
- HITL-4 multi-node/networked validation.
- Lifting any standing pause (ADR-RX-01 remains in force; cluster authority remains ungranted; nothing lifted as a side-effect of any work).
- Hidden compatibility architecture (consolidation proceeds by assimilation, not adaptation).

## Expected Deliverables

- Registry-family census and classification record (authorities, resolution paths, executed/dormant status, ownership, competition — ownership/authority/execution/resolution kept separate).
- A registry BQ-style answer: what authoritative resolution surfaces exist, and whether they compete or compose.
- Evidence-based determination of RegistryHub's definitive-entrypoint status.
- Semantic (capability-aware) resolution definition with recorded validation artefacts.
- O8 discovery-model anchor.
- C-2 disposition with recorded justification.
- Disposition map routing any residual work to recorded destinations.

## Potential Follow-On Work

- C-2 provenance remainder (K.5-Q3 envelope-exit provenance) — adopted as successor input, not commissioned; ECOS-C owns its adoption/deferral/re-scope/rejection decision.
- ECOS-D Plugin Formalisation & Architecture — 1st Pass (consumes the registry classification; plugin contracts, registration surfaces, registration authority).
- ECOS-E/F/G/H Provider Expansion tranches (consume the resolution model and discovery anchor; ECOS-E additionally owns the routed P-6 versioning stubs).
- `chord/lowering/inheritance_sanity.py` retirement — standing successor input for a future tranche (RET-1 doctrine: Copy → Verify → Archive → Then Retire).
- P-5/P-8 remain routed to the DX Programme (not ECOS-C work).

## Executive Summary

ECOS-C investigates whether the chorais registry estate already resolves through one coherent, authoritative resolution model — and only consolidates where evidence requires it. Opening under the ECOS-B lessons (apparent duplication ≠ authority conflict; multiple paths ≠ multiple pipelines; multiple compositions ≠ multiple resolutions), the tranche censuses and classifies the registry family by ownership, authority, execution, and resolution before touching any unification question, determines on evidence whether RegistryHub is the definitive local registry entrypoint, defines what semantic (capability-aware) resolution means, anchors the O8 discovery model, and dispositions the adopted C-2 provenance remainder. Its guiding context, per authority: optimise for Single Resolution, not Single Registry — multiple registries and trust layers are acceptable provided resolution is deterministic and authoritative; what must never exist is competing authoritative resolution. The tranche is read-only at opening, operates under trial-status methodology amendments FM-M1/FM-M2/FM-M3, lifts no standing pauses, and authorises no protected-area writes.

> Informational and non-authoritative (FM-M1). The authoritative records of this tranche remain the session log, DECOR, ADRs, and authority records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-C/session-log.md`, `DECOR.md`.