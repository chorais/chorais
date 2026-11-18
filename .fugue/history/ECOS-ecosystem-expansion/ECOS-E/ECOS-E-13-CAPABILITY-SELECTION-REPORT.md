# ECOS-E:13 — Capability Selection Report

**Work Unit:** ECOS-E:13
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E13-2 Capability Selection Realisation. Capability-aware provider selection
over an **explicit candidate snapshot** (an E:12 `GovernanceCatalogue` or an
explicit sequence of `ProviderDescriptor` objects), implementing the
ECOS-E:9 ratified selection model:

**Name-Primary / Kind-Refined / Capability-Verified.**

Capability-driven provider discovery remains rejected — capabilities
influence suitability, they never replace explicit provider identity.

## Implementation

Module: `chorais/memory/capability_runtime.py`

- `CapabilitySelector.select(candidates, requirements, *, preferred_provider,
  kind, loud=True)`:
  - **Name-Primary** — a `preferred_provider` hint is attempted first; an
    unknown preferred name is recorded as an ineligible explanation
    ("named but not present in the candidate snapshot"), never silently
    ignored.
  - **Kind-Refined** — when `kind` is supplied, candidates of another kind
    are ineligible; the mismatch is recorded with a kind-mismatch reason.
  - **Capability-Verified** — every candidate's requirements are negotiated
    through the `CapabilityNegotiator` (inheriting declared-fallbacks-only
    semantics); the first satisfying candidate is selected.
  - Deterministic ordering: preferred first, then candidates sorted by
    provider id. Running selection on differently ordered candidate lists
    yields the same selection.
  - Every candidate receives a `SelectionExplanation` (eligible, reason,
    full nested negotiation explanation) — SEL-4.
  - No satisfying candidate raises `CapabilitySelectionError`
    (`E13-SEL-001`) with the full explanation set attached as failure
    facts; `loud=False` returns `selected=None` with explanations intact.
  - The selector performs **no capability-driven discovery**: an empty
    candidate snapshot yields no candidate, even when some hypothetical
    provider could satisfy the requirements.
- `CapabilityAwareMemoryRuntime.select(...)` — runtime façade defaulting
  the candidate snapshot to the live read-only registry projection.

## Test evidence (E-T)

`tests/memory/test_capability_runtime.py` — `TestSelection`:

| ID | Requirement | Evidence |
|----|-------------|----------|
| SEL-1 | Selection implemented | Preferred-first selection (`test_sel_1_name_primary_preferred_first`); unknown preferred surfaced loudly (`test_sel_1_unknown_preferred_surfaced_loudly`). |
| SEL-2 | Capability-aware selection implemented | Kind refinement excludes mismatched kinds with recorded explanations (`test_sel_2_kind_refinement_excludes_other_kinds`). |
| SEL-3 | Fallback selection implemented | Unsuitable candidates excluded with recorded negotiation explanations (`test_sel_3_capability_verified_excludes_unsuitable`); declared fallbacks honoured within selection (`test_sel_3_declared_fallback_honoured_in_selection`). |
| SEL-4 | Selection explanations available | Every candidate receives an explanation in deterministic order (`test_sel_4_every_candidate_receives_an_explanation`); `selection_model` stamped `name-primary/kind-refined/capability-verified`. |
| SEL-5 | Selection tests pass | Loud failure with explanations attached (`E13-SEL-001`); no capability-driven discovery (`test_sel_5_no_capability_driven_discovery`); deterministic ordering (`test_sel_5_selection_is_deterministic`). |

## Determinations

1. Selection is snapshot-based, never discovery-based — consistent with the
   ECOS-E:9 rejection of capability-driven provider discovery.
2. Explanations are total: every candidate — selected, rejected on
   capability, or ineligible on kind — carries a durable reason.
3. Failure carries its evidence: `E13-SEL-001` embeds the full explanation
   set, so a rejected selection is auditable without re-running it.
