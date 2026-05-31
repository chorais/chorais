# Archival Remainder

Durable extraction restored to docs/design/tranches/decors--tranche-X.9--day-0-decor.md.

## Day-0 DECOR
**Persona:** Architect
**Date:** 2026-05-29
**DECOR Specification:** v2.4
**Status:** Immutable Day-0 Baseline
**Tranche:** X.9

---

## Metadata

```yaml
metadata:
  tranche: "X.9"
  title: "Enforcement Layer"
  decor-version: "2.4"
  status: "Immutable Day-0 Baseline"
  date: "2026-05-29"
  persona: "Architect"
  lifecycle-phase: "intake"
  decor-stage: "Day-0"
  immutability: "locked"

  identity:
    initiator: "Copilot"
    owner: "Architect"
    lineage:
      - "2026-05-29: Day-0 DECOR established from governance-hardened substrate and tranche intake requirements"

  source-files:
    - "chorais/execution/hub.py"
    - "chorais/scena/execution_envelope.py"
    - "chorais/execution/discovery.py"
    - "chorais/execution/compat/provider_registry_shim.py"
    - "chord/stdlib/loader.py"
    - "chorais/runtime/persona_executor.py"
    - "chorais/runtime/provider_adapter.py"
```

---

## Design

X.9 defines the enforcement layer that sits on top of the governance-hardened substrate and makes the existing authoritative gates explicit, traceable, and replay-aligned.

### Intent
- Establish explicit governance enforcement gates without changing canonical scena, assembly, or effective IR shapes.
- Bind enforcement to the canonical governance metadata family and `governance_schema_version`.
- Preserve persona boundaries by keeping enforcement decisions local to the persona/runtime surface that owns the decision.
- Preserve evaluator/runtime sequencing by ensuring enforcement remains downstream of governance and safety gates, not a bypass around them.
- Preserve loader and pipe discovery constraints by enforcing fail-closed discovery behavior only through canonical discovery surfaces.

### Scope
- Governance enforcement gate design.
- Enforcement diagnostics design.
- Replay and trace alignment for enforcement decisions.
- Conformance reporting for enforcement outcomes.
- Integration points across scena, assembly, effective IR, loader discovery, and persona/provider adapters.

### Structural Rules
- Enforcement must be explicit and deterministic.
- Enforcement must be canonical and fail closed.
- Enforcement must not introduce permissive fallback behavior.
- Enforcement must not reintroduce legacy schema or envelope shapes.
- Enforcement must record decisions and diagnostics in tranche-local development logs.

---

## Extensions

The following are compatible expansions of X.9 once the intake substrate is established:

- enforcement replay artifacts for historical trace verification
- conformance summary aggregation across surfaces
- per-surface enforcement policy projections
- richer canonical diagnostic projections for human review
- optional enforcement-report export for audit workflows

These are intentionally not implemented in the intake artifact.

---

## Considerations

### Governance Semantics
- `governanceMetadata` remains the canonical governance carrier.
- `governance_schema_version` must remain explicit for governed flows.
- Explicit posture precedence remains `explicit > default > global`.
- Enforcement must not downgrade authoritative governance or safety checks.

### Pipeline Boundaries
- Enforce after governance and safety, not before them.
- Preserve evaluator gating as a downstream control point.
- Keep canonical runtime traces replay-safe and deterministic.
- Do not modify scena, assembly, or effective IR payload shapes.

### Persona and Adapter Boundaries
- Persona-local decisions must remain persona-local.
- Provider-facing enforcement must not bypass provider/runtime adapters.
- Loader and discovery enforcement must remain attached to canonical discovery paths.

---

## Opportunities

- unify enforcement diagnostics across runtime, discovery, and replay surfaces
- attach conformance reporting to existing canonical traces
- align enforcement decisions with the existing governance and security metadata bridges
- improve operational auditability without changing runtime semantics
- provide a stable enforcement substrate for future X.9.x tickets

---

## Risks

- enforcement logic could accidentally weaken governance if introduced as a permissive fallback
- replay alignment could drift if diagnostics are not canonicalized deterministically
- loader/discovery enforcement could fracture if added outside the canonical discovery path
- persona/provider adapters could leak enforcement context across boundaries
- effective IR compatibility could be broken if enforcement mutates canonical IR shapes

### Mitigations
- keep the tranche immutable until an explicit code ticket changes it
- attach enforcement only through canonical gates and bridges
- prefer fail-closed diagnostics over hidden fallback behavior
- record all intake assumptions in the tranche session log

---

## Summary

X.9 is the enforcement tranche for Chorais.
Its intake artifact defines the authoritative design constraints for enforcement, replay alignment, diagnostics, and conformance reporting while preserving the governance-hardened substrate.
This DECOR is immutable once created.
