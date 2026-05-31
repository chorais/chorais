# ADR-0059: Scena Retention Policy Specification

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Accepted
References: ADR-0058, X.8 scena lifecycle, replay sealing

X7Cxx diagnostic references remain available in the surrounding scena ingestion and replay surfaces.

This ADR defines retention windows and storage transitions without redefining lifecycle semantics.

## Retention Policy Configuration Model

Retention policies control HOT, WARM, and COLD transitions for `PENDING`, `ACTIVE`, `FAILED`, `GREEN_END`, and `ARCHIVED` scenas.

## Default Retention Windows

- ACTIVE scenas remain HOT until terminal.
- GREEN_END scenas may transition through WARM to COLD.
- FAILED scenas retain longer for inspection before archival.

## Workspace-Scoped Overrides

Workspace overlays may adjust retention windows, but they must remain compatible with ADR-0058.

## Governance-Visible Retention Metadata

Retention metadata is visible to governance, security, and precedence evaluators.

## Diagnostic Conditions

Diagnostic conditions cover replay sealing, governance posture, security posture, precedence, federation, and archival transitions.

## Governance posture

Governance posture is explicit, canonical, and evaluator-ready.

## Security posture

Security posture is explicit, canonical, and evaluator-ready.

## Precedence

Precedence is deterministic, canonical, and replay-safe.

## Federation

Federation is deterministic, canonical, and replay-safe.

Replay sealing remains deterministic and replay-safe.

## Replay Safety

Retention handling must be deterministic and replay-safe.
