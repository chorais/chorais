# Implementation Log — Ticket X.8.6.1

**Ticket:** X.8.6.1 — Extract Evaluator Precedence Surfaces  
**Persona:** Implementer  
**Date:** 2026-04-21  
**Status:** Completed  

---

## 1. Evaluator Categories (Canonical Set)

All evaluators operate within the X.8.2 evaluator contract framework.

**Canonical Evaluator Categories** (strict order):

1. **Governance** (`governance`)  
   Module: `chorais/execution/evaluators/governance.py`  
   Severity order: `INFO | WARN | ERROR | BLOCK`  
   
2. **Security** (`security`)  
   Module: `chorais/execution/evaluators/security.py`  
   Severity order: `INFO | WARN | ERROR | BLOCK`  

3. **Precedence** (`precedence`)  
   Module: `chorais/execution/evaluators/precedence.py`  
   Severity order: `INFO | WARN | ERROR | BLOCK`  
   Special: **only evaluator that may return `transformed_subject`**  

4. **Federation** (`federation`)  
   Module: `chorais/execution/evaluators/federation.py`  
   Severity order: `INFO | WARN | ERROR | BLOCK`  

5. **Compatibility** (`compatibility`)  
   Module: `chorais/execution/evaluators/compatibility.py`  
   Severity order: `INFO | WARN | ERROR | BLOCK`  

6. **Replay Sealing** (`replay_sealing`)  
   Module: `chorais/execution/evaluators/replay_sealing.py`  
   Severity order: `INFO | WARN | ERROR | BLOCK`  

---

## 2. Evaluator Output Model (Canonical)

### 2.1 EvaluatorResult Structure

All evaluators return a canonical `EvaluatorResult` with:

```python
@dataclass(frozen=True)
class EvaluatorResult:
    allowed: bool                          # Pass/fail decision
    diagnostics: tuple[EvaluatorDiagnostic, ...]  # Structured output
    transformed_subject: EvaluatorSubject | None   # Precedence only
```

**Blocking Semantics:**
- If `allowed=False` → pipeline stops immediately  
- If any diagnostic has `severity=BLOCK` → pipeline stops immediately  
- Only one evaluator per pipeline execution may return `transformed_subject` (precedence only)  
- Later evaluators in pipeline receive the transformed subject as input  

### 2.2 EvaluatorDiagnostic Structure

All diagnostics emit a canonical structure:

```python
@dataclass(frozen=True)
class EvaluatorDiagnostic:
    code: str                           # X7<Domain><NN> (e.g., X7G01, X7S10)
    severity: EvaluatorSeverity         # INFO | WARN | ERROR | BLOCK
    evaluator_name: str                 # governance | security | precedence | federation | compatibility | replay_sealing
    message: str                        # Human-readable message
    boundary: str                       # Namespace/boundary identifier
    category: str                       # Registry category (providers|personas|pipes|scenas)
    entry_id: str                       # Entity identifier
    details: Mapping[str, Any]          # Context-specific details
    provenance: DiagnosticProvenance    # Provenance chain
```

**Diagnostic Domains** (namespace by evaluator):

| Evaluator | Domain | Code Pattern |
|-----------|--------|--------------|
| governance | X7G | X7G[0-9]{2} |
| security | X7S | X7S[0-9]{2} |
| precedence | X7P | X7P[0-9]{2} |
| federation | X7F | X7F[0-9]{2} |
| compatibility | X7CP | X7CP[0-9]{2} |
| replay_sealing | X7R | X7R[0-9]{2} |

---

## 3. Evaluator Metadata Fields (Canonical Set)

### 3.1 EvaluatorMetadata Input Envelope

All evaluators consume metadata organized by category:

```python
@dataclass(frozen=True)
class EvaluatorMetadata:
    metadata_extensions: Mapping[str, Any]        # Contracts (governance, security, precedence, federation, compatibility, replay_sealing)
    capability_contracts: Mapping[str, Any]       # Capability details
    lifecycle_metadata: Mapping[str, Any]         # Lifecycle state (PENDING, ACTIVE, GREEN_END, FAILED, ARCHIVED)
    provenance_metadata: Mapping[str, Any]        # Provenance chain
    posture_metadata: Mapping[str, Any]           # Posture details
    workspace_metadata: Mapping[str, Any]         # Workspace context
```

### 3.2 Evaluator-Specific Metadata Fields (from metadata_extensions)

#### **Governance Metadata**
Fields consumed: `governance_contract`
- `allowed_operations`: list[str]  
- `allowed_registry_categories`: list[str]  
- `allowed_assets`: list[str]  
- `allowed_scena_states`: list[str]  
- `allowed_ingestion_sources`: list[str]  
- `workspace_id`: str  
- `allow_cross_workspace`: bool  
- `retention_policy`: {allow_archive, allow_purge}  
- `allow_replay`: bool  
- `operation`: str  
- `category`: str  

#### **Security Metadata**
Fields consumed: `security_contract`, `authoritative_security_posture`
- `allowed_postures`: list[str]  
- `trust_level`: str  
- `asset_trust_levels`: dict[str, str]  
- `immutable_subject`: bool  
- `allowed_workspace_ids`: list[str]  
- `allowed_operations`: list[str]  

Authoritative security posture fields:
- `security_level`: str (untrusted | guest | authorized | trusted | high_trust)  
- `loader_trust`: int (0-2)  
- `provider_trust`: int (0-2)  
- `persona_trust`: int (0-2)  
- `pipe_trust`: int (0-2)  

#### **Precedence Metadata**
Fields consumed: `precedence_contract`
- `source_type_priority`: dict[str, int]  
  - workspace: 0 (highest)  
  - stdlib: 1  
  - plugin: 2  
  - remote: 3 (lowest)  
- `rank_bounds`: {min, max}  
- `allow_cross_workspace`: bool  
- `federated_precedence_rules`: {allow_remote_override}  
- `conflict_resolution_strategy`: str  

#### **Federation Metadata**
Fields consumed: `federation_contract`
- `allowed_execution_locations`: list[str]  
- `allowed_execution_regions`: list[str]  
- `allowed_federated_nodes`: list[str]  
- `require_local_execution`: bool  
- `require_remote_execution`: bool  
- `forbid_remote_execution`: bool  
- `allowed_federation_policies`: list[str]  
- `minimum_federated_trust`: str  

#### **Compatibility Metadata**
Fields consumed: `compatibility_contract`
- `required_capabilities`: list[str]  
- `provided_capabilities`: list[str]  
- `capability_version_rules`: dict[str, str]  
- `deprecated_capabilities`: list[str]  
- `allow_deprecated_capabilities`: bool  
- `operation`: str  
- `blocked_lifecycle_states_for_execution`: frozenset[str]  
- `conditionally_blocked_lifecycle_states_for_execution`: frozenset[str]  

#### **Replay Sealing Metadata**
Fields consumed: `replay_sealing_contract`
- `sealing_version`: str  
- `scena_canonical_hash`: str  
- `registry_canonical_hash`: str  
- `execution_envelope_hash`: str  
- `supported_sealing_versions`: frozenset[str]  

### 3.3 EvaluatorContext Input

```python
@dataclass(frozen=True)
class EvaluatorContext:
    workspace_id: str | None              # Current workspace
    posture: str                          # Governance/security posture
    security_level: str                   # trusted | guest | untrusted
    federated_context: Mapping[str, Any]  # Federation details
    timestamp: datetime | None            # Invocation timestamp
    registry_canonical_hash: str | None   # Registry integrity hash
    scena_canonical_hash: str | None      # Scena integrity hash
```

---

## 4. Evaluator Outputs by Category

### 4.1 Governance Evaluator Outputs

**Diagnostic Codes & Outputs:**

| Code | Severity | Output | Precedence Relevance |
|------|----------|--------|----------------------|
| X7G01 | ERROR | Missing governance_contract metadata | blocks all |
| X7G10 | BLOCK | Operation disallowed in posture | blocks precedence selection |
| X7G11 | BLOCK | Operation not allowed by contract | blocks precedence selection |
| X7G12 | BLOCK | Registry category access disallowed | blocks precedence selection |
| X7G13 | BLOCK | Asset access disallowed | blocks precedence selection |
| X7G20 | BLOCK | Cross-workspace access blocked | blocks precedence selection |
| X7G30 | BLOCK | Lifecycle state disallowed | blocks precedence selection |
| X7G40 | BLOCK | Archival blocked by retention | blocks archival |
| X7G41 | BLOCK | Purge blocked by retention | blocks purge |
| X7G42 | BLOCK | Replay blocked by policy | blocks replay |
| X7G50 | BLOCK | Ingestion source disallowed | blocks ingestion |
| X7G60 | BLOCK | Missing provenance metadata | blocks all |
| X7G61 | BLOCK | Incomplete provenance | blocks all |

**Output Behavior:**
- Returns `allowed=False` with diagnostics on any violation  
- Returns `allowed=True` with empty diagnostics on pass  
- **No implicit overrides** — policy violations are deterministic blocks  

### 4.2 Security Evaluator Outputs

**Diagnostic Codes & Outputs:**

| Code | Severity | Output | Precedence Relevance |
|------|----------|--------|----------------------|
| X7S01 | ERROR | Missing security_contract metadata | blocks all |
| X7S05 | BLOCK | Posture not allowed by contract | blocks precedence selection |
| X7S06 | BLOCK | Authoritative posture is untrusted | blocks all |
| X7S07 | WARN | Authoritative posture is guest | warning only |
| X7S08 | BLOCK | Security trust chain non-monotonic | blocks all |
| X7S10 | BLOCK | Operation disallowed in security posture | blocks precedence selection |
| X7S11 | BLOCK | Subject trust below minimum | blocks precedence selection |
| X7S12 | BLOCK | Asset trust below minimum | blocks precedence selection |
| X7S20 | BLOCK | Subject immutability violation | blocks all |
| X7S21 | BLOCK | Workspace isolation violated | blocks precedence selection |
| X7S30 | BLOCK | Remote execution not allowed | blocks federation |
| X7S40 | BLOCK | Replay boundary violation | blocks replay |

**Output Behavior:**
- Returns `allowed=False` with diagnostics on any BLOCK/ERROR  
- Returns `allowed=True` with WARN diagnostics if warnings only  
- **No implicit overrides** — security violations are deterministic blocks  

### 4.3 Precedence Evaluator Outputs

**Diagnostic Codes & Outputs:**

| Code | Severity | Output | Effect |
|------|----------|--------|--------|
| X7P01 | ERROR | Missing precedence_contract metadata | blocks pipeline |
| X7P03 | BLOCK | No candidates after normalization | blocks pipeline |
| X7P20 | BLOCK | Ambiguous precedence (tie-break failed) | blocks pipeline; escalation needed |
| X7P30 | BLOCK | Cross-workspace precedence violation | blocks pipeline |
| X7P40 | BLOCK | Remote entry cannot outrank local | blocks pipeline |
| X7P80 | INFO | Deterministic tie-break applied | informational |
| X7P90 | INFO | Deterministic selection completed | informational |

**Output Behavior:**
- **Only evaluator that returns `transformed_subject`**  
- Returns transformed subject with winning candidate selected  
- Returns `allowed=False` if deterministic winner cannot be found  
- Later evaluators in pipeline receive the transformed subject  
- **Implicit behavior:** Precedence deterministically selects one candidate and transforms the subject for subsequent evaluators  

### 4.4 Federation Evaluator Outputs

**Diagnostic Codes & Outputs:**

| Code | Severity | Output | Precedence Relevance |
|------|----------|--------|----------------------|
| X7F01 | ERROR | Missing federation_contract metadata | blocks all |
| X7F10 | BLOCK | Execution must be local but remote requested | blocks remote execution |
| X7F11 | BLOCK | Execution must be remote but local requested | blocks local execution |
| X7F12 | BLOCK | Remote execution forbidden | blocks remote execution |
| X7F20 | BLOCK | Federated node not in allowed set | blocks federated execution |
| X7F21 | BLOCK | Federated trust below minimum | blocks federated execution |
| X7F30 | BLOCK | Cross-workspace federation blocked | blocks federation |
| X7F40 | BLOCK | Federated replay boundary violated | blocks federated replay |

**Output Behavior:**
- Returns `allowed=False` with diagnostics on any violation  
- Returns `allowed=True` with empty diagnostics on pass  
- **Implicit behavior:** Federation rules may suppress remote candidates from precedence consideration  

### 4.5 Compatibility Evaluator Outputs

**Diagnostic Codes & Outputs:**

| Code | Severity | Output | Precedence Relevance |
|------|----------|--------|----------------------|
| X7CP01 | ERROR | Missing compatibility_contract metadata | blocks all |
| X7CP02 | ERROR | Compatibility subject not a mapping | blocks all |
| X7CP10 | BLOCK | Required capabilities missing | blocks precedence selection |
| X7CP11 | BLOCK | Capability version incompatible | blocks precedence selection |
| X7CP12 | BLOCK | Deprecated capabilities disallowed | blocks precedence selection |
| X7CP20 | BLOCK | Parameter compatibility check failed | blocks precedence selection |
| X7CP30 | BLOCK | Metadata compatibility check failed | blocks precedence selection |
| X7CP40 | BLOCK | Version compatibility check failed | blocks precedence selection |
| X7CP50 | BLOCK | Federated compatibility check failed | blocks precedence selection |
| X7CP60 | BLOCK | Lifecycle compatibility check failed | blocks precedence selection |
| X7CP70 | WARN | Deprecated capabilities under allow rule | warning only |

**Output Behavior:**
- Returns `allowed=False` with diagnostics on BLOCK/ERROR  
- Returns `allowed=True` with WARN diagnostics if warnings only  
- **Implicit behavior:** Compatibility rules may suppress candidates that fail version/capability checks  

### 4.6 Replay Sealing Evaluator Outputs

**Diagnostic Codes & Outputs:**

| Code | Severity | Output | Precedence Relevance |
|------|----------|--------|----------------------|
| X7R01 | ERROR | Missing replay_sealing_contract metadata | blocks all |
| X7R02 | ERROR | Replay sealing subject not a mapping | blocks all |
| X7R10 | BLOCK | Scena canonical hash mismatch | blocks replay |
| X7R11 | BLOCK | Scena hash diverges across surfaces | blocks replay |
| X7R20 | BLOCK | Registry canonical hash mismatch | blocks replay |
| X7R21 | BLOCK | Registry hash diverges across surfaces | blocks replay |
| X7R30 | BLOCK | Execution envelope hash mismatch | blocks replay |
| X7R40 | WARN | Sealing version deprecated | warning only |

**Output Behavior:**
- Returns `allowed=False` with diagnostics on any BLOCK/ERROR  
- Returns `allowed=True` with WARN diagnostics if warnings only  
- **No implicit overrides** — integrity violations are deterministic blocks  

---

## 5. Evaluator Result Semantics (Current State)

### 5.1 Evaluator-Result States Currently Implemented

1. **Allowed** (`allowed=True`)  
   - All checks passed  
   - May include INFO/WARN diagnostics  
   - Execution continues to next evaluator  

2. **Denied** (`allowed=False`, no BLOCK)  
   - Policy violation detected  
   - ERROR severity diagnostics  
   - Pipeline stops  

3. **Blocked** (`allowed=False`, BLOCK severity)  
   - Hard constraint violation  
   - BLOCK severity diagnostics  
   - Pipeline stops immediately  

### 5.2 States NOT Yet Implemented (from X.8.6.3 specification)

The following evaluator-result semantics from the conceptual artefact are **not yet implemented** in the runtime:

- **dominant** — evaluator output overrides all others  
- **fallback** — evaluator output applies only if no dominant result exists  
- **suppressed** — evaluator output is ignored due to conflict or override  
- **ambiguous** — evaluator outputs conflict and cannot be resolved locally  
- **escalate** — authoritative resolution impossible; defer to X.8.7  

Currently, the pipeline implements:
- ✅ allowed (pass)  
- ✅ denied (fail)  
- ✅ blocked (fail + BLOCK)  
- ❌ dominant/fallback/suppressed/ambiguous/escalate (requires X.8.6.5 implementation)  

---

## 6. Implicit Override Behaviours (Extracted)

### 6.1 Precedence Precedence over Earlier Evaluators

**Observation:** The precedence evaluator may transform the subject before passing it to federation/compatibility/replay_sealing evaluators.

**Implicit behavior:**
```
governance evaluates original subject → allowed=True
security evaluates original subject → allowed=True
precedence evaluates original subject → allowed=True + transformed_subject
federation evaluates **transformed subject** (not original)
compatibility evaluates **transformed subject** (not original)
replay_sealing evaluates **transformed subject** (not original)
```

**Effect:** Precedence effectively selects which candidate is evaluated by downstream evaluators.

### 6.2 Pipeline Ordering as Implicit Override

**Observation:** Evaluator order is **locked and deterministic**:

```
GOVERNANCE (0) → SECURITY (1) → PRECEDENCE (2) → FEDERATION (3) → COMPATIBILITY (4) → REPLAY_SEALING (5)
```

**Implicit behavior:**
- Earlier evaluators cannot be overridden by later evaluators  
- Governance > Security > Precedence > Federation > Compatibility > Replay Sealing  
- If any evaluator blocks, pipeline stops immediately  
- No evaluator can undo or suppress a prior evaluator's block  

### 6.3 Context-Aware Posture Enforcement

**Observation:** Security and governance both enforce posture, but in different domains.

**Implicit behavior:**
- Governance posture (open|restricted|locked|audit|production)  
- Security posture (open|restricted|hardened|isolated|audit|production)  
- Trust ranks are enforced cumulatively:  
  ```
  loader_trust >= provider_trust >= persona_trust >= pipe_trust
  ```
- Non-monotonic trust chains block execution (implicit security override)  

### 6.4 Capability Compatibility as Candidate Filter

**Observation:** Compatibility evaluator blocks candidates that fail capability checks.

**Implicit behavior:**
```
Precedence selects candidate X
Compatibility checks candidate X capabilities
If capabilities missing → allowed=False → pipeline blocked
If capabilities present but deprecated → allowed=True + WARN → continues
```

**Effect:** Compatibility can suppress candidate selection retroactively.

### 6.5 Federation as Locality Gatekeeper

**Observation:** Federation evaluator enforces locality constraints independent of governance/security.

**Implicit behavior:**
```
If require_local_execution=true AND remote_requested → BLOCK (X7F10)
If require_remote_execution=true AND local_requested → BLOCK (X7F11)
If forbid_remote_execution=true AND remote_requested → BLOCK (X7F12)
```

**Effect:** Federation can override precedence candidate selection if locality is not met.

### 6.6 Replay Sealing as Integrity Gatekeeper

**Observation:** Replay sealing evaluator runs last and blocks if hashes diverge.

**Implicit behavior:**
```
Scena hash mismatch → BLOCK (X7R10)
Registry hash mismatch → BLOCK (X7R20)
Execution envelope mismatch → BLOCK (X7R30)
```

**Effect:** Replay sealing can reject any candidate selected earlier if integrity check fails.

---

## 7. Provider/Persona/Node Divergence (Extracted)

### 7.1 Provider Divergence

**Observation:** Precedence evaluator normalizes candidates before selection.

**Fields extracted per candidate:**
- `name`: provider name  
- `precedence_rank`: provider rank  
- `source_type`: workspace | stdlib | plugin | remote  
- `workspace_id`: provider workspace  
- `trust_level`: provider trust (unknown|untrusted|guest|external|partner|authorized|trusted|high_trust)  
- `version`: provider version  
- `provenance_chain`: provider lineage  
- `federation_rank`: provider federation rank  

**Divergence pattern:**
```python
Candidates may come from:
- workspace (source_priority=0, highest)
- stdlib (source_priority=1)
- plugin (source_priority=2)
- remote (source_priority=3, lowest)

Tie-break uses:
1. source_priority
2. workspace_id (local workspace wins)
3. trust_level (higher trust wins)
4. version (semver ordering)
5. federation_rank
6. name (alphabetical)
7. provenance_id
8. run_id
```

### 7.2 Persona Divergence

**Observation:** Security evaluator enforces persona-scoped trust boundaries.

**Fields:**
- `persona_trust`: int (0-2)  
- `allowed_personas`: list[str]  
- `persona_provenance`: list[str]  

**Divergence pattern:**
```
Persona trust must be <= provider_trust and >= pipe_trust.
Non-monotonic trust chains block execution.
Allowed personas list may restrict which personas can invoke.
```

### 7.3 Node Divergence (Federated)

**Observation:** Federation evaluator normalizes federated node constraints.

**Fields:**
- `federated_node_id`: remote node identifier  
- `federated_trust_level`: trust in remote node  
- `allowed_federated_nodes`: list[str]  
- `federation_provenance`: list[str]  
- `routing_policy`: local | remote | hybrid  

**Divergence pattern:**
```
Federated nodes can diverge by:
- locality (local vs remote execution)
- trust level (minimum_remote_trust_by_posture)
- allowed node whitelist
- allowed execution regions
- routing policy (hybrid allows both, local/remote restrict)

Federation can suppress candidates that violate locality/trust boundaries.
```

### 7.4 Cross-Divergence Normalization

**Observation:** Pipeline normalizes divergences across surfaces before passing to later evaluators.

**Current normalization:**
1. **Governance** validates workspace boundaries  
2. **Security** validates trust chains and persona boundaries  
3. **Precedence** selects deterministic winner and transforms subject  
4. **Federation** validates federated node constraints  
5. **Compatibility** validates capability availability  
6. **Replay Sealing** validates integrity across surfaces  

**Implicit divergence resolution:**
```
If provider workspace != request workspace:
  - Governance blocks unless allow_cross_workspace=true
  - Precedence penalizes in sort key (workspace_priority=1)
  
If persona trust non-monotonic:
  - Security blocks (X7S08)
  
If federated node not allowed:
  - Federation blocks (X7F20)
  
If capability missing:
  - Compatibility blocks (X7CP10)
```

---

## 8. Summary of Extracted Surfaces

### 8.1 Evaluator Outputs
- ✅ 6 evaluator categories identified  
- ✅ All diagnostic codes extracted (X7G, X7S, X7P, X7F, X7CP, X7R)  
- ✅ Blocking semantics documented  
- ✅ Transformed subject contract extracted  

### 8.2 Evaluator Metadata Fields
- ✅ 6 metadata contract fields extracted per category  
- ✅ Context model extracted (workspace, posture, security_level, federation)  
- ✅ Lifecycle/provenance/capability metadata extracted  

### 8.3 Evaluator Categories
- ✅ All 6 canonical categories extracted  
- ✅ Strict pipeline ordering documented  
- ✅ Invocation context variations documented  

### 8.4 Implicit Override Behaviours
- ✅ Precedence subject transformation extracted  
- ✅ Pipeline ordering as implicit priority extracted  
- ✅ Context-aware posture enforcement extracted  
- ✅ Capability filtering as candidate suppression extracted  
- ✅ Federation locality gating extracted  
- ✅ Replay sealing integrity gating extracted  

### 8.5 Provider/Persona/Node Divergence
- ✅ Provider source type divergence extracted (workspace|stdlib|plugin|remote)  
- ✅ Provider trust ranking extracted  
- ✅ Persona trust chaining constraints extracted  
- ✅ Federated node locality/trust divergence extracted  
- ✅ Cross-divergence normalization patterns extracted  

---

## 9. Findings Relevant to X.8.6.3–X.8.6.4

### 9.1 Missing States for X.8.6.5 Implementation

The conceptual artefact (X.8.6.3) defines evaluator-result states that are **not yet implemented**:
- **dominant**: evaluator output overrides all others  
- **fallback**: evaluator output applies only if no dominant result  
- **suppressed**: evaluator output is ignored  
- **ambiguous**: evaluator outputs conflict  
- **escalate**: authoritative resolution impossible  

**Recommendation:** X.8.6.5 must implement these states as new result variants.

### 9.2 Precedence Over Other Surfaces (X.8.6.4)

**Current implicit ordering:**
1. Governance (operation/category/asset allow-lists)  
2. Security (trust boundaries, immutability)  
3. Precedence (deterministic candidate selection + subject transformation)  
4. Federation (locality enforcement)  
5. Compatibility (capability validation)  
6. Replay Sealing (integrity verification)  

**Observation:** Security does NOT override Governance; they operate independently on different surfaces. Precedence DOES influence Federation/Compatibility/Replay Sealing by transforming the subject.

### 9.3 Metadata Conflict Resolution (X.8.6.6)

**Current state:**
- Each evaluator reads its own metadata contract independently  
- No cross-evaluator metadata conflict resolution  
- Metadata is immutable during pipeline execution  

**Observation:** Metadata normalisation layer (X.8.6.6) is needed to resolve conflicts when multiple evaluators have conflicting metadata keys.

### 9.4 Divergence Normalisation (X.8.6.7)

**Current state:**
- Governance normalizes workspace divergence  
- Security normalizes persona trust divergence  
- Precedence normalizes provider source/version divergence  
- Federation normalizes federated node divergence  

**Observation:** These normalizations are implicit and scattered. X.8.6.7 should centralize normalization before precedence evaluation.

---

## 10. Notes for Ticket X.8.6.5 (Precedence Engine)

### Requirements for Core Arbitration Logic

From extracted surfaces, the precedence engine must:

1. **Enforce total ordering:**
   ```
   Evaluator Category Priority:
   - Security > Federation > Governance > Compatibility > Performance > Diagnostic
   ```

2. **Resolve evaluator conflicts:**
   ```
   If multiple evaluators emit BLOCK diagnostics:
   - Security BLOCK always wins
   - Federation BLOCK only if no security block
   - Governance/Compatibility blocks are equal priority
   - Escalate if multiple blocks exist
   ```

3. **Normalize metadata before evaluation:**
   ```
   Metadata precedence:
   - security_metadata > federation_metadata > compatibility_metadata > governance_metadata
   ```

4. **Handle ambiguous precedence:**
   ```
   If two candidates have equal sort key:
   - Check tie-break rules (name, provenance_id, run_id)
   - If still equal → escalate (ambiguous state)
   ```

5. **Suppress non-authoritative outputs:**
   ```
   If candidate marked as suppressed:
   - Do not pass to behavioural matrix
   - Include in escalation metadata
   ```

---

## 11. Acceptance Criteria — COMPLETE

✅ A complete list of evaluator outputs.  
✅ A complete list of evaluator metadata fields.  
✅ A complete list of evaluator categories.  
✅ A description of any implicit precedence or override behaviours.  
✅ A description of provider/persona/node divergence.  
✅ Implementation log entry (this document).  

---

## 12. Files Consulted

- `/home/calum/dev/chorus/chorais/execution/evaluators/contract.py`  
- `/home/calum/dev/chorus/chorais/execution/evaluators/governance.py`  
- `/home/calum/dev/chorus/chorais/execution/evaluators/security.py`  
- `/home/calum/dev/chorus/chorais/execution/evaluators/precedence.py`  
- `/home/calum/dev/chorus/chorais/execution/evaluators/federation.py`  
- `/home/calum/dev/chorus/chorais/execution/evaluators/compatibility.py`  
- `/home/calum/dev/chorus/chorais/execution/evaluators/replay_sealing.py`  
- `/home/calum/dev/chorus/chorais/execution/evaluators/pipeline.py`  
- `/home/calum/dev/chorus/chorais/execution/runtime_evaluator_invocation.py`  
- `/home/calum/dev/chorus/tests/unit/test_governance_evaluator_x82c.py`  
- `/home/calum/dev/chorus/tests/unit/test_precedence_evaluator_x82e.py`  

---

## 13. End of Log

**Ticket X.8.6.1 is COMPLETE.**

All evaluator surfaces have been extracted and documented. Implementation is ready to proceed to Ticket X.8.6.2 (Compatibility, Security, and Federation Surfaces Extraction).

---

**Implementation completed by:** Implementer Persona  
**Grounding:** Method B (Technical-First), DECOR-aligned  
**Metadata:** Preserved across all extraction activities  
**Determinism:** All findings are reproducible from source code  
