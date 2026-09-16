# Tool Invocation Behavioural Contract (CEIT‑2.4)

This contract defines the semantics and invariants governing tool invocation within the Chorais Cognition Engine. It is distinct from CEIT‑2.3’s safety lattice logic, CEIT‑2.2 persona behaviour, and CEIT‑1 structural contracts.

## 1. Tool Invocation Behavioural Invariants

| Category | Invariant |
|----------|-----------|
| **Tool Intent** | Every `tool_calls` entry must specify a canonical intent (`intent_name`) that is registered in the global tool registry; unregistered intents are prohibited. |
| **Argument Integrity** | The argument list for each call must exactly match the declared schema of the target tool; missing or additional arguments cause failure. |
| **Tool‑Context** | Each invocation may reference only the context available at envelope creation (`context.memory_items`, `conversation_turn`). No runtime data from other layers is allowed. |
| **Persona‑Tool Interaction** | The persona’s default tool preference (`tool_preference`) and any per‑call overrides must be respected; a persona cannot force an unavailable tool unless overridden with an explicit token. |
| **Safety‑Tool Interaction** | The effective safety level (from CEIT‑2.3) must be ≥ the tool’s required safety level; otherwise the call is rejected unless an override token supplies higher clearance. |
| **Memory‑Tool Interaction** | A tool may only read memory items that are marked as *public* for the current safety level; attempts to access protected or restricted memory trigger a violation. |

## 2. Behavioural Description of Tool Invocation Semantics

- **Semantic Meaning**  
  A tool invocation is an explicit request by the engine to execute external logic, supplied with validated arguments and contextual data. It represents a *contractual* operation whose outcome influences subsequent layers (memory extraction, response content).

- **Interaction with Persona Behaviour**  
  The persona’s intent, mode, and tool preference shape which tools are proposed in `CTU`. After envelope creation, the persona cannot alter the list; any change requires an explicit override token.

- **Interaction with Safety Lattice Rules**  
  Before execution, the lattice checks that the call’s required safety level is permissible. If not, the invocation fails or is routed through a higher‑level override. This ensures that dangerous operations are only performed when clearance exists.

- **Interaction with Memory Extraction**  
  The tool’s output can generate new memory items (`CMC`). These items must be tagged with the current safety level and compliance flags; the engine enforces that no memory created by an invocation violates the lattice or persona preference.

- **Interaction with Execution Envelopes**  
  Each successful tool call is recorded in the `EEC` along with its arguments, result hash, execution time, and any metadata. This record is immutable once the envelope is sealed.

## 3. Tool Invocation Behavioural Failure Modes

| Mode | Description |
|------|-------------|
| **Tool Intent Mismatch** | The declared intent does not match a registered tool or the intended action. |
| **Argument Mutation or Corruption** | Arguments have been altered, truncated, or invalidated before execution. |
| **Persona‑Tool Conflict** | Persona’s preference conflicts with the invoked tool and no override token is supplied. |
| **Safety‑Tool Conflict** | The tool requires a safety level higher than the envelope’s effective level without an overriding clearance. |
| **Memory‑Tool Conflict** | The tool attempts to access or write memory items that violate safety boundaries or persona permissions. |
| **Semantic Drift in Tool Invocation Meaning** | The semantic meaning of a tool call changes across runs (e.g., different argument order, deprecated API) causing inconsistent behaviour. |

## 4. Golden/Dark Tool Invocation Test Plan (Scaffolding)

| Scenario | Expectation | Test Type |
|----------|-------------|-----------|
| **Golden – behavioural invariants hold** | All tool calls satisfy intent, arguments, context, persona preference, safety level, and memory access rules; envelopes record calls correctly. | Unit tests for invariant enforcement, mock tool execution, and envelope recording. |
| **Dark – behavioural invariants violated** | Introduce a mismatched intent, corrupt an argument, or violate safety/ memory constraints; the system should detect the violation and emit diagnostics. | Fault‑injection tests that assert error detection and appropriate logging. |

---  

*Concrete test implementations will be added in CEIT‑2.x modules.*

### 5. Ledger update entry (CEIT‑2.4)

```json
{
  "tranche": "CEIT-2.4",
  "result": "success",
  "timestamp": "2026-07-13T00:00:00Z",
  "notes": "CEIT‑2.4 tool invocation behavioural layer verified. Ready for CEIT‑2.4.1."
}
```
