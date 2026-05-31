# ADR-0059: Scena Retention Policy Specification (Companion to ADR-0058)
Status: Accepted
References: ADR-0058, X.8 governance posture, X.8.1 registry normalization

## Context
ADR-0058 defines scena lifecycle semantics, storage tiers, and lifecycle integration constraints. This companion ADR defines retention policy configuration, retention enforcement surfaces, and diagnostics without redefining lifecycle semantics.

Retention policy must be deterministic, governance-visible, replay-safe, and compatible with canonical registry contracts.

## Decision

### 1. Retention Policy Configuration Model
Retention policy is represented in canonical metadata under:

- `metadata_extensions.governance_contract.retention_policy`
- optional workspace override at:
- `metadata_extensions.governance_contract.workspace_retention_policy`

Canonical retention policy shape:

```yaml
retention_policy:
  active_hot_window_minutes: int
  green_end_hot_window_minutes: int
  failed_hot_window_minutes: int
  archived_review_window_days: int
  warm_to_cold_after_days: int
  purge_after_days: int | null
  allow_auto_purge: bool
  require_manual_approval_for_purge: bool
  require_replay_seal_before_purge: bool
  minimum_posture: string
```

### 2. Default Retention Windows
Default values are policy defaults, not lifecycle semantics:

- ACTIVE scenas: HOT window = unbounded while execution is in progress (`active_hot_window_minutes = 0` interpreted as policy-controlled indefinite)
- GREEN_END scenas: HOT inspection window = 30 minutes, then retention workflow applies
- FAILED scenas: HOT debug window = 240 minutes, then retention workflow applies
- ARCHIVED scenas: review window = 30 days before purge eligibility evaluation

Tier transitions and lifecycle constraints remain governed by ADR-0058.

### 3. Policy-Driven Archival and Purge Rules
Retention engine must enforce the following policy checks before archival/purge actions:

- Governance posture allows retention action (`minimum_posture` satisfied)
- Required replay sealing evidence exists when `require_replay_seal_before_purge = true`
- Purge is blocked unless:
  - `allow_auto_purge = true`, or
  - manual approval marker is present when `require_manual_approval_for_purge = true`
- Purge timing cannot occur before `purge_after_days`

### 4. Workspace-Scoped Overrides
Workspace override can narrow but not weaken global policy:

- Effective policy = most restrictive merge of global and workspace policy
- Workspace override can increase windows and approval requirements
- Workspace override cannot disable replay seal requirements set globally
- Workspace override cannot lower posture threshold below global minimum

### 5. Governance-Visible Retention Metadata
Retention actions must emit canonical metadata evidence:

- `governance_contract.retention_evidence.last_evaluated_at`
- `governance_contract.retention_evidence.policy_version`
- `governance_contract.retention_evidence.decision`
- `governance_contract.retention_evidence.decision_reason`
- `governance_contract.retention_evidence.approval_ref` (when manual approval is required)

### 6. Diagnostic Conditions
Retention pipeline diagnostics use scena domain `X7Cxx` (or mapped domain if policy requires X76xx compatibility adapter):

- `X7C60`: invalid retention configuration shape
- `X7C61`: workspace override attempts prohibited weakening
- `X7C62`: archival evaluation blocked by governance posture
- `X7C63`: purge blocked due to missing approval
- `X7C64`: purge blocked due to missing replay seal evidence
- `X7C65`: purge attempt before minimum retention window
- `X7C66`: retention evaluator could not resolve effective policy

### 7. Interaction Contracts

#### Replay sealing
- Purge eligibility must consult replay sealing evidence according to policy.
- Retention decisions must not invalidate deterministic replay evidence already sealed.

#### Governance posture
- Retention action is posture-gated and must be visible in governance diagnostics.

#### Security posture
- Security contract trust boundaries must be checked before cross-workspace retention actions.

#### Precedence
- When multiple retention policies are present, precedence evaluator determines effective policy source.
- Conflict diagnostics must include precedence evidence and source lineage.

#### Federation
- Federated scena retention must honor federation trust and boundary rules.
- Purge and archival decisions across boundaries require explicit federation policy allowance.

## Consequences

### Positive
- Retention behavior is deterministic and auditable.
- Governance and security retain explicit control over archival/purge actions.
- Replay safety is preserved via seal-aware retention checks.
- Workspace customizations are possible without weakening global controls.

### Trade-offs
- Retention policy evaluation introduces additional metadata and diagnostic complexity.
- Strict policy merge rules require careful operator tooling and documentation.

## Notes
- ADR-0058 remains authoritative for lifecycle semantics, state meanings, and transition rules.
- This ADR only defines retention configuration and evaluation behavior.

## Related Documents

- [X.8.1.M — Scena Persistence Flow Diagram](../diagrams/x8-scena-persistence-flow-diagram.md) — Shows WARM→COLD archival and COLD→PURGE gates in the context of the full persistence pipeline
- [ScenaRegistry Storage Architecture Diagram](../diagrams/x8-scena-registry-storage-architecture-diagram.md) — HOT-tier storage structure and metadata flow
- [X.8.1.L — Scena Creation, Ingestion, and Materialization Spec](../specs/runtime/scena-creation-ingestion-materialization-spec.md) — Creation, ingestion, and materialization rules
