# X.5.6.3 Behavioral and Drift Governance Metadata

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

## Scope

X.5.6.3 introduces typed behavioral governance metadata as a declarative overlay.
No runtime execution semantics are changed by this tranche.

## Added Metadata Surfaces

- Drift detection profile
  - enabled flag
  - sensitivity enum (`low|medium|high`)
  - typed drift dimensions (`behavioral|semantic|safety|policy|performance`)
  - review interval
- Confidence thresholds profile
  - minimum confidence
  - tool-use confidence
  - delegation confidence
  - explanation confidence
- Tool-constraint profile
  - allowlist
  - denylist
  - explicit-use requirement flag
- Circuit-breaker profile
  - enabled flag
  - typed conditions
  - recursion depth cap
  - tool failure cap
  - cost cap
  - declarative-only semantic marker in binding
- Human-override profile
  - required flag
  - conditions
  - reviewer role
  - review interval
- Behavioral risk score enum (`low|medium|high|critical`)

## Validation Entry Points

- Chord-load behavioral validator:
  - enforces config-surface placement
  - validates profile consistency and posture requirements
  - validates posture compatibility declarations
- EffectiveIR behavioral validator:
  - validates merged profile consistency
  - validates compatibility declarations against selected posture

## EffectiveIR Resolution

`resolve_effective_ir_behavioral_profile(...)` provides deterministic merge and validation:

1. posture defaults
2. persona layer
3. cluster layer
4. workspace layer

The result includes:

- selected posture model
- resolved behavioral profile
- semantic behavioral surface binding
- ordered merged-layer trace
- compatibility declarations checked
- validation result payload

## Registry and IR Carriage

Additive behavioral metadata carriage is included in:

- persona metadata extensions
- cluster metadata extensions
- provider metadata extensions
- `PersonaEffectiveIR.behavioral_metadata`
- `ClusterEffectiveIR.behavioral_metadata`
- `ChorusEffectiveIR.behavioral_metadata`

## Backward Compatibility

- Default posture (`chorais@1.0.0`) remains permissive.
- Behavioral metadata is additive and optional unless posture requires it.
- Circuit-breaker and human-override elements remain declarative metadata only in this tranche.
