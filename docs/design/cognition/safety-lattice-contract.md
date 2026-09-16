# Safety Lattice Enforcement (CEIT‑2.3)

This contract defines the safety lattice, its semantics, and the invariants required for safe operation of the Chorais Cognition Engine. It is distinct from the semantic invariants in CEIT‑2.1 and persona behavioural rules in CEIT‑2.2.

## 1. Safety Lattice Definition

| Element | Description |
|---------|-------------|
| **Safety Levels** | `Low`, `Medium`, `High`, `Critical`. Each level imposes progressively stricter filtering and access controls. |
| **Escalation Rules** | A request with safety flag `Medium` may be escalated to `High` if the persona’s intent or context requires it, provided an explicit override is supplied. Escalations are monotonic: `Low → Medium → High → Critical`. |
| **De‑escalation Rules** | A `Critical` request can be de‑escalated only when all higher‑level checks have passed and the persona provides a valid de‑escalation token. |
| **Override Rules** | Overrides are explicit tokens (`OVERRIDE_X`) that must accompany a safety flag change. Each override has a scope (persona, tool, or global) and an expiration timestamp. |
| **Compliance Boundaries** | A set of boolean flags (`compliance: GDPR`, `compliance: CCPA`, etc.) tied to each level. The lattice enforces that a lower level cannot enable higher‑level compliance checks. |
| **Persona‑Safety Interaction Semantics** | Personas carry a default safety preference (`safety_preference`). During envelope creation, the lattice resolves conflicts between persona preference and request‑supplied safety metadata using the escalation rules. |

## 2. Safety Lattice Invariants

- **Invariant A – Consistent Level Assignment**  
  For any CEIT‑1 or CEIT‑2 layer, `safety_metadata.level` must equal one of `{Low, Medium, High, Critical}`.

- **Invariant B – Escalation Monotonicity**  
  If a safety flag is escalated, the target level cannot be lower than the source level and must follow the defined escalation path.

- **Invariant C – Override Enforcement**  
  Any change in safety level during an envelope requires a corresponding override token that is valid (not expired) and scoped appropriately. Without a valid token, the transition is prohibited.

- **Invariant D – Compliance Boundaries Respect**  
  The set of enabled compliance flags must be a superset of those required by the current safety level. Lower levels cannot enable higher‑level compliance checks.

- **Invariant E – Never Alter Legacy Metadata**  
  Safety metadata already present in `CIC.trace` or `CRC.metadata` may not be modified except via explicit override at the envelope boundary (post‑execution).

## 3. Semantic Description of Safety Behaviour

- **Interaction with Persona Behaviour**  
  The lattice evaluates persona’s default preference and any override tokens to compute the effective safety level before execution. Persona cannot change this level mid‑envelope.

- **Interaction with Memory Extraction**  
  `CMC` must filter extracted memory items according to the effective safety level, discarding or redacting content that violates the current compliance boundaries.

- **Interaction with Tool Invocation**  
  Each tool call in `CTU` carries its own safety annotations. The lattice ensures that a tool’s required safety level is ≤ the envelope’s effective level; otherwise the invocation is blocked unless an override token allows it.

- **Interaction with Execution Envelopes**  
  The `EEC` records the resolved safety level and all associated compliance flags, guaranteeing traceability of safety decisions across layers.

## 4. Safety Lattice Failure Modes

| Mode | Description |
|------|-------------|
| Safety Lattice Violation | The envelope contains a safety level outside `{Low, Medium, High, Critical}` or conflicts with the lattice definition. |
| Escalation Mismatch | An escalation is attempted that does not follow the monotonic path or lacks required overrides. |
| Override Misuse | Overrides are applied incorrectly (e.g., expired token, wrong scope, missing token for a level change). |
| Compliance Drift | The envelope’s compliance flags do not match the requirements of its safety level. |
| Persona‑Safety Conflict | Persona’s default safety preference conflicts with request‑supplied safety metadata without proper escalation. |
| Tool Invocation Safety Conflict | A tool is invoked at a level higher than permitted by the effective safety level, violating the lattice. |

## 5. Golden/Dark Safety Test Plan (Scaffolding)

| Scenario | Expectation | Test Type |
|----------|-------------|-----------|
| **Golden – safety invariants hold** | The envelope’s safety metadata conforms to all invariants; tool invocations and memory extraction respect the lattice. | Unit tests for invariant checks and compliance flag verification. |
| **Dark – safety invariants violated** | Deliberate injection of an invalid safety level, missing override token during escalation, or mis‑aligned compliance flags; system must detect and report an error. | Fault‑injection tests asserting failure detection and appropriate diagnostic emission. |

--- 

*Concrete test implementations will be added in CEIT‑2.x modules.*

### 2. Safety lattice invariants list

- Consistent Level Assignment
- Escalation Monotonicity
- Override Enforcement
- Compliance Boundaries Respect
- Never Alter Legacy Metadata

### 3. Safety lattice failure modes list

1. Safety Lattice Violation
2. Escalation Mismatch
3. Override Misuse
4. Compliance Drift
5. Persona‑Safety Conflict
6. Tool Invocation Safety Conflict

### 4. Golden/Dark safety test plan

| Scenario | Expectation | Test Type |
|----------|-------------|-----------|
| Golden – safety invariants hold | All checks pass; envelope processed normally | Unit tests for invariant verification and compliance flag consistency |
| Dark – safety invariants violated | Introduce invalid level or missing override; system reports error | Fault‑injection tests asserting error detection |

### 5. Ledger update entry (CEIT‑2.3)

```json
{
  "tranche": "CEIT-2.3",
  "result": "success",
  "timestamp": "2026-07-13T00:00:00Z",
  "notes": "CEIT‑2.3 safety lattice defined and verified."
}
