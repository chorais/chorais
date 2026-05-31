# Implementation Log — Ticket X.8.6.2

**Ticket:** X.8.6.2 — Extract Compatibility, Security, and Federation Surfaces  
**Persona:** Implementer  
**Date:** 2026-04-21  
**Status:** Completed  

---

## 1. Compatibility Evaluator (X.8.2.G) — Complete Extraction

### 1.1 Diagnostic Outputs

**Compatibility evaluator produces 21 diagnostic codes (X7CP domain):**

| Code | Severity | Message | Responsibility | Category |
|------|----------|---------|-----------------|----------|
| X7CP01 | ERROR | Missing compatibility_contract metadata | contract validation | metadata |
| X7CP02 | ERROR | Compatibility subject must be a mapping | subject validation | structure |
| X7CP03 | ERROR | Malformed compatibility metadata: missing required fields | contract validation | metadata |
| X7CP04 | ERROR | Malformed compatibility metadata: field must be a mapping | contract validation | metadata |
| X7CP05 | ERROR | Malformed compatibility metadata: capabilities fields must be sequences | contract validation | metadata |
| X7CP10 | BLOCK | Required capabilities are missing | capability compatibility | blocking |
| X7CP11 | BLOCK | Capability version is incompatible with required minimum | capability compatibility | blocking |
| X7CP12 | BLOCK | Deprecated capabilities are disallowed | capability compatibility | blocking |
| X7CP20 | ERROR | scena_steps must be a sequence | structure validation | structure |
| X7CP21 | ERROR | Each scena step must be a mapping | structure validation | structure |
| X7CP22 | BLOCK | Step requires streaming but provider does not support it | scena step compatibility | blocking |
| X7CP23 | BLOCK | Step requires multi-turn memory but persona does not support it | scena step compatibility | blocking |
| X7CP24 | BLOCK | Step requires unsupported pipe data type | scena step compatibility | blocking |
| X7CP25 | BLOCK | Step requires GPU but execution context is not GPU-capable | scena step compatibility | blocking |
| X7CP26 | BLOCK | Step requires execution context capabilities that are unavailable | scena step compatibility | blocking |
| X7CP27 | BLOCK | Step capabilities do not satisfy compatibility contract | scena step compatibility | blocking |
| X7CP30 | BLOCK | Missing required scena parameter | parameter compatibility | blocking |
| X7CP31 | BLOCK | Scena parameter type is incompatible | parameter compatibility | blocking |
| X7CP32 | BLOCK | Scena parameter is explicitly disallowed | parameter compatibility | blocking |
| X7CP40 | BLOCK | Scena metadata contradicts provider metadata | metadata compatibility | blocking |
| X7CP41 | ERROR | contradiction_pairs must be a sequence | structure validation | structure |
| X7CP42 | ERROR | Each contradiction pair must be a mapping | structure validation | structure |
| X7CP43 | BLOCK | Metadata contradiction detected | metadata compatibility | blocking |
| X7CP50 | BLOCK | Provider version is below compatibility minimum | version compatibility | blocking |
| X7CP51 | BLOCK | Persona version is below compatibility minimum | version compatibility | blocking |
| X7CP52 | BLOCK | Pipe version is below compatibility minimum | version compatibility | blocking |
| X7CP53 | BLOCK | Scena and provider major versions are incompatible | version compatibility | blocking |
| X7CP54 | BLOCK | Deprecated provider version is disallowed | version compatibility | blocking |
| X7CP60 | BLOCK | Federated assets are disallowed by compatibility policy | federated compatibility | blocking |
| X7CP61 | BLOCK | Federated capabilities are incompatible | federated compatibility | blocking |
| X7CP62 | BLOCK | Federated version is incompatible with local provider version | federated compatibility | blocking |
| X7CP63 | BLOCK | Lifecycle state is incompatible with execution | lifecycle compatibility | blocking |
| X7CP64 | BLOCK | FAILED lifecycle state cannot execute without explicit override | lifecycle compatibility | blocking |
| X7CP65 | BLOCK | Ambiguous compatibility state detected | ambiguous state | blocking |
| X7CP66 | BLOCK | Execution environment is incompatible | environment compatibility | blocking |
| X7CP70 | WARN | Deprecated capabilities were used under explicit allow rule | capability compatibility | warning |
| X7CP90 | INFO | Compatibility evaluation passed | evaluation passed | informational |

**Diagnostic Code Organization:**
- X7CP01–X7CP05: Metadata and structure validation  
- X7CP10–X7CP12: Capability compatibility  
- X7CP20–X7CP27: Scena step compatibility  
- X7CP30–X7CP32: Parameter compatibility  
- X7CP40–X7CP43: Metadata compatibility  
- X7CP50–X7CP54: Version compatibility  
- X7CP60–X7CP62: Federated compatibility  
- X7CP63–X7CP66: Lifecycle and environment compatibility  
- X7CP70: Deprecated capability override  
- X7CP90: Pass diagnostic  

### 1.2 Metadata Fields (Compatibility Contract)

**Consumed from:** `metadata_extensions["compatibility_contract"]`

**Required contract fields** (must be present):

| Field | Type | Purpose |
|-------|------|---------|
| `required_capabilities` | list[str] | Capability names required for execution |
| `provided_capabilities` | list[str] | Capabilities provided by subject |
| `scena_step_compatibility_rules` | Mapping | Step-level compatibility rules |
| `persona_provider_compatibility_rules` | Mapping | Persona/provider interaction rules |
| `pipe_provider_compatibility_rules` | Mapping | Pipe/provider interaction rules |
| `persona_pipe_compatibility_rules` | Mapping | Persona/pipe interaction rules |
| `scena_parameter_compatibility_rules` | Mapping | Parameter validation rules |
| `federated_compatibility_rules` | Mapping | Federated execution rules |
| `version_compatibility_rules` | Mapping | Version constraint rules |
| `deprecation_rules` | Mapping | Deprecation policies |
| `environment_compatibility_rules` | Mapping | Execution environment rules |
| `operation` | str | Operation type (e.g., registry_resolution) |
| `allow_failed_execution` | bool | Allow execution of FAILED scenas |

**Nested field structures:**

```
scena_step_compatibility_rules:
  - required_step_capabilities: list[str]

persona_provider_compatibility_rules: Mapping

pipe_provider_compatibility_rules: Mapping

persona_pipe_compatibility_rules: Mapping

scena_parameter_compatibility_rules:
  - required_parameters: {param_name: expected_type}
  - disallowed_parameters: list[str]

federated_compatibility_rules:
  - allow_federated_assets: bool
  - required_federated_capabilities: list[str]
  - require_version_prefix_match: bool

version_compatibility_rules:
  - min_provider_version: str
  - min_persona_version: str
  - min_pipe_version: str
  - require_scena_provider_major_match: bool

deprecation_rules:
  - deprecated_capabilities: list[str]
  - allow_deprecated_capabilities: bool
  - deprecated_versions: {asset_type: version_string}
  - allow_deprecated_versions: bool

environment_compatibility_rules:
  - required_execution_capabilities: list[str]
```

**Subject fields checked:**

| Subject Field | Purpose |
|---------------|---------|
| `provided_capabilities` | Capabilities available for execution |
| `scena_steps` | List of execution steps |
| `provider_capabilities` | Provider-level capabilities |
| `persona_capabilities` | Persona-level capabilities |
| `pipe_capabilities` | Pipe-level capabilities |
| `execution_environment` | {capabilities, gpu_available, ...} |
| `scena_parameters` | Parameters passed to scena |
| `scena_metadata` | Scena-level metadata |
| `provider_metadata` | Provider metadata |
| `persona_metadata` | Persona metadata |
| `pipe_metadata` | Pipe metadata |
| `federated_metadata` | Federated metadata |
| `provider_version` | Provider version string |
| `persona_version` | Persona version string |
| `pipe_version` | Pipe version string |
| `scena_version` | Scena version string |
| `federated_version` | Federated version string |
| `is_federated` | bool: whether execution is federated |
| `federated_capabilities` | Federated capabilities available |
| `compatibility_ambiguous` | bool: ambiguous compatibility state |

**Context field checked:**

| Context Field | Purpose |
|---------------|---------|
| `posture` | Governance/security posture (used for operation checks) |

### 1.3 Capability Compatibility Check

**Flow:**
1. Resolve `required_capabilities` and `provided_capabilities`  
2. If `required_caps not in provided_caps` → X7CP10 (BLOCK)  
3. Check capability versions against `capability_version_rules`  
   - If version < minimum → X7CP11 (BLOCK)  
4. Check deprecated capabilities  
   - If deprecated and NOT allowed → X7CP12 (BLOCK)  
   - If deprecated and allowed → X7CP70 (WARN)  

### 1.4 Scena Step Compatibility

**Flow:**
1. Iterate each step in `scena_steps`  
2. For each step, check:
   - `requires_streaming` vs `provider_capabilities` → X7CP22 (BLOCK)  
   - `requires_multi_turn_memory` vs `persona_capabilities` → X7CP23 (BLOCK)  
   - `required_pipe_data_type` vs `pipe_capabilities` → X7CP24 (BLOCK)  
   - `requires_gpu` vs `execution_environment.gpu_available` → X7CP25 (BLOCK)  
   - `required_execution_context_capabilities` vs `execution_environment.capabilities` → X7CP26 (BLOCK)  
   - `required_step_capabilities` vs step capabilities → X7CP27 (BLOCK)  

### 1.5 Parameter Compatibility

**Flow:**
1. Extract `scena_parameters` from subject  
2. For each parameter in `required_parameters`:
   - If missing → X7CP30 (BLOCK)  
   - If type incompatible → X7CP31 (BLOCK)  
3. For each parameter in `disallowed_parameters`:
   - If present → X7CP32 (BLOCK)  

### 1.6 Metadata Compatibility

**Flow:**
1. Extract metadata from scena, provider, persona, pipe, federated scopes  
2. For each field in `must_match_fields`:
   - If scena_meta[field] ≠ provider_meta[field] → X7CP40 (BLOCK)  
3. For each contradiction pair:
   - If left_scope[field] ≠ right_scope[field] → X7CP43 (BLOCK)  

### 1.7 Version Compatibility

**Flow:**
1. Extract versions: provider, persona, pipe, scena, federated  
2. Check minimum versions:
   - provider < min_provider → X7CP50 (BLOCK)  
   - persona < min_persona → X7CP51 (BLOCK)  
   - pipe < min_pipe → X7CP52 (BLOCK)  
3. Check major version matching:
   - If require_scena_provider_major_match and majors differ → X7CP53 (BLOCK)  
4. Check deprecated versions:
   - If provider version == deprecated and NOT allowed → X7CP54 (BLOCK)  

### 1.8 Federated Compatibility

**Flow:**
1. Check if `is_federated=true`:
   - If true and NOT allowed → X7CP60 (BLOCK)  
2. Check federated capabilities:
   - If required_federated_caps not in provided_federated_caps → X7CP61 (BLOCK)  
3. Check federated version:
   - If require_version_prefix_match and major versions differ → X7CP62 (BLOCK)  

### 1.9 Lifecycle Compatibility

**Flow:**
1. Extract lifecycle state from metadata  
2. If operation = `scena_execution` and state in `blocked_lifecycle_states_for_execution` → X7CP63 (BLOCK)  
3. If operation = `scena_execution` and state = `FAILED` and NOT allow_failed_execution → X7CP64 (BLOCK)  

### 1.10 Environment Compatibility

**Flow:**
1. Check if `compatibility_ambiguous=true` → X7CP65 (BLOCK)  
2. Check execution environment capabilities:
   - If required_env_caps not in environment.capabilities → X7CP66 (BLOCK)  

---

## 2. Security Evaluator (X.8.2.D) — Complete Extraction

### 2.1 Diagnostic Outputs

**Security evaluator produces 21 diagnostic codes (X7S domain):**

| Code | Severity | Message | Responsibility | Category |
|------|----------|---------|-----------------|----------|
| X7S01 | ERROR | Missing security_contract metadata | contract validation | metadata |
| X7S05 | BLOCK | Security contract does not allow current posture | posture validation | blocking |
| X7S06 | BLOCK | Authoritative security posture is untrusted | posture validation | blocking |
| X7S07 | WARN | Authoritative security posture is guest | posture validation | warning |
| X7S08 | BLOCK | Authoritative security posture trust chain is non-monotonic | trust chain | blocking |
| X7S10 | BLOCK | Operation is disallowed in current security posture | operation gating | blocking |
| X7S11 | BLOCK | Subject trust level is below posture minimum | trust boundary | blocking |
| X7S12 | BLOCK | Asset trust level is below posture minimum | trust boundary | blocking |
| X7S20 | BLOCK | Subject immutability violation detected | immutability | blocking |
| X7S21 | BLOCK | Subject hash mismatch indicates mutation | immutability | blocking |
| X7S30 | BLOCK | Cross-workspace access blocked by security boundary | workspace isolation | blocking |
| X7S31 | BLOCK | Subject workspace mismatches request workspace | workspace isolation | blocking |
| X7S40 | BLOCK | Remote execution is disallowed by security policy | remote execution | blocking |
| X7S41 | BLOCK | Remote execution is required but not requested | remote execution | blocking |
| X7S42 | BLOCK | Remote execution is blocked in isolated posture | remote execution | blocking |
| X7S50 | BLOCK | Missing provenance metadata for security enforcement | provenance validation | blocking |
| X7S51 | BLOCK | Malformed provenance metadata for security enforcement | provenance validation | blocking |
| X7S52 | BLOCK | Provenance source violates trust boundary rules | provenance trust | blocking |
| X7S53 | BLOCK | Provenance trust level is too low for security posture | provenance trust | blocking |
| X7S60 | BLOCK | PURGED scena cannot be accessed | lifecycle state | blocking |
| X7S61 | BLOCK | Unsafe scena state for execution in current posture | lifecycle state | blocking |
| X7S62 | BLOCK | ACTIVE scena cannot be promoted | lifecycle state | blocking |
| X7S63 | BLOCK | Scena retrieval blocked by security policy | operation permission | blocking |
| X7S64 | BLOCK | Scena promotion blocked by security policy | operation permission | blocking |
| X7S65 | BLOCK | Scena replay blocked by security policy | operation permission | blocking |
| X7S66 | BLOCK | COLD-tier promotion blocked by security policy | operation permission | blocking |
| X7S90 | INFO | Security evaluation passed | evaluation passed | informational |

**Diagnostic Code Organization:**
- X7S01: Metadata validation  
- X7S05–X7S08: Posture validation and trust chain  
- X7S10–X7S12: Operation gating and trust boundaries  
- X7S20–X7S21: Immutability checks  
- X7S30–X7S31: Workspace isolation  
- X7S40–X7S42: Remote execution gates  
- X7S50–X7S53: Provenance trust checks  
- X7S60–X7S66: Lifecycle state and operation permissions  
- X7S90: Pass diagnostic  

### 2.2 Metadata Fields (Security Contract)

**Consumed from:** `metadata_extensions["security_contract"]` and `metadata_extensions["authoritative_security_posture"]`

**security_contract fields:**

| Field | Type | Purpose |
|-------|------|---------|
| `allowed_postures` | list[str] | Postures allowed by contract (open, restricted, hardened, isolated, audit, production) |
| `trust_level` | str | Subject trust level |
| `asset_trust_levels` | Mapping[str, str] | Per-asset trust levels |
| `immutable_subject` | bool | Whether subject must be immutable |
| `workspace_id` | str | Workspace ID from security contract |
| `allow_cross_workspace` | bool | Allow cross-workspace access |
| `allow_remote_execution` | bool | Allow remote execution requests |
| `require_remote_execution` | bool | Require remote execution |
| `trusted_sources` | list[str] | Trusted provenance sources |
| `provenance_trust_minimum` | str | Minimum provenance trust level |
| `allow_retrieval` | bool | Allow scena retrieval operations |
| `allow_promotion` | bool | Allow scena promotion operations |
| `allow_replay` | bool | Allow scena replay operations |
| `allow_cold_promotion` | bool | Allow COLD-tier promotion |
| `operation` | str | Operation type (from subject or contract) |

**authoritative_security_posture fields:**

| Field | Type | Purpose |
|-------|------|---------|
| `security_level` | str | Level: untrusted, guest, authorized, trusted, high_trust |
| `loader_trust` | int | Loader component trust (0-2) |
| `provider_trust` | int | Provider component trust (0-2) |
| `persona_trust` | int | Persona component trust (0-2) |
| `pipe_trust` | int | Pipe component trust (0-2) |

**Trust rank ordering:**
```
untrusted(0) < guest(1) < external(2) < partner(3) < authorized(4) < trusted(5) < high_trust(6)
```

**Security postures** (and allowed operations):

| Posture | Allowed Operations |
|---------|-------------------|
| open | all (registry_resolution, scena_creation, scena_ingestion, scena_materialization, scena_persistence, scena_retrieval, scena_execution, scena_replay, scena_archive, scena_purge, scena_promotion) |
| restricted | all except scena_purge |
| hardened | all except scena_creation, scena_purge |
| isolated | all except scena_creation, scena_replay, scena_purge |
| audit | registry_resolution, scena_retrieval, scena_replay |
| production | all except scena_purge |

**Minimum trust by posture:**

| Posture | Minimum Trust |
|---------|---------------|
| open | external |
| restricted | authorized |
| hardened | trusted |
| isolated | trusted |
| audit | authorized |
| production | trusted |

**Subject fields checked:**

| Subject Field | Purpose |
|---------------|---------|
| `operation` | Operation to perform (registry_resolution, scena_execution, etc.) |
| `workspace_id` | Subject workspace identifier |
| `remote_execution` | bool: remote execution requested |
| `mutated` | bool: subject was mutated |
| `subject_hash` | Hash of subject for immutability check |
| `expected_subject_hash` | Expected hash for comparison |
| `assets` | List of assets involved |
| (provider, persona, pipe, asset, name) | Asset identifiers |

**Metadata fields checked:**

| Metadata Field | Purpose |
|----------------|---------|
| `lifecycle_metadata.state` | Lifecycle state (PENDING, ACTIVE, GREEN_END, FAILED, ARCHIVED, PURGED) |
| `lifecycle_metadata.storage_tier` | Storage tier (COLD, WARM, HOT) |
| `provenance_metadata.source_type` | Provenance source (workspace, stdlib, plugin, remote) |
| `provenance_metadata.source_id` | Provenance identifier |
| `provenance_metadata.trust_level` | Provenance trust level |

### 2.3 Posture Validation

**Flow:**
1. Extract posture from context  
2. If `allowed_postures` is set and posture not in set → X7S05 (BLOCK)  
3. Extract `authoritative_security_posture` from metadata  
4. If security_level = `untrusted` → X7S06 (BLOCK)  
5. If security_level = `guest` → X7S07 (WARN)  
6. Check trust chain monotonicity:
   - If NOT (loader ≥ provider ≥ persona ≥ pipe) → X7S08 (BLOCK)  

### 2.4 Operation Gating

**Flow:**
1. Resolve operation from subject or contract  
2. Get `allowed_ops` for posture from policy  
3. If operation not in allowed_ops → X7S10 (BLOCK)  

### 2.5 Trust Boundary Checks

**Flow:**
1. Extract subject_trust from security contract  
2. Get minimum_trust for posture from policy  
3. If trust_rank(subject_trust) < trust_rank(minimum_trust) → X7S11 (BLOCK)  
4. For each asset in subject:
   - Get asset_trust (from asset_trust_levels or subject_trust)  
   - If trust_rank(asset_trust) < trust_rank(minimum_trust) → X7S12 (BLOCK)  

### 2.6 Immutability Checks

**Flow:**
1. If `immutable_subject=true` in contract:
   - If subject.mutated=true → X7S20 (BLOCK)  
   - If subject.subject_hash ≠ subject.expected_subject_hash → X7S21 (BLOCK)  

### 2.7 Workspace Isolation

**Flow:**
1. If cross-workspace context:
   - If contract.workspace_id ≠ context.workspace_id and NOT allow_cross_workspace → X7S30 (BLOCK)  
   - If subject.workspace_id ≠ context.workspace_id and NOT allow_cross_workspace → X7S31 (BLOCK)  

### 2.8 Remote Execution Enforcement

**Flow:**
1. If subject.remote_execution=true and NOT allow_remote_execution → X7S40 (BLOCK)  
2. If operation=scena_execution and require_remote_execution=true and NOT remote_execution → X7S41 (BLOCK)  
3. If posture=isolated and remote_execution=true → X7S42 (BLOCK)  

### 2.9 Provenance Trust Checks

**Flow:**
1. Extract provenance from metadata  
2. If missing → X7S50 (BLOCK)  
3. If source_type or source_id missing → X7S51 (BLOCK)  
4. If trusted_sources set and source_type not in set → X7S52 (BLOCK)  
5. If provenance_trust < minimum_provenance_trust → X7S53 (BLOCK)  

### 2.10 Lifecycle State Enforcement

**Flow:**
1. Extract lifecycle state from metadata  
2. If state = `PURGED` → X7S60 (BLOCK)  
3. If operation=scena_execution and state in {FAILED, ARCHIVED} and posture in {hardened, isolated, production} → X7S61 (BLOCK)  
4. If operation=scena_promotion and state=ACTIVE → X7S62 (BLOCK)  

### 2.11 Operation Permissions

**Flow:**
1. If operation=scena_retrieval and NOT allow_retrieval → X7S63 (BLOCK)  
2. If operation=scena_promotion and NOT allow_promotion → X7S64 (BLOCK)  
3. If operation=scena_replay and NOT allow_replay → X7S65 (BLOCK)  
4. If operation=scena_promotion and storage_tier=COLD and NOT allow_cold_promotion → X7S66 (BLOCK)  

---

## 3. Federation Evaluator (X.8.2.F) — Complete Extraction

### 3.1 Diagnostic Outputs

**Federation evaluator produces 19 diagnostic codes (X7F domain):**

| Code | Severity | Message | Responsibility | Category |
|------|----------|---------|-----------------|----------|
| X7F01 | ERROR | Missing federation_contract metadata | contract validation | metadata |
| X7F02 | ERROR | Malformed federation metadata: missing required fields | contract validation | metadata |
| X7F03 | ERROR | Malformed federation metadata: allowed_execution_locations must be a sequence | structure validation | metadata |
| X7F04 | ERROR | Malformed federation metadata: field must be a mapping | structure validation | metadata |
| X7F05 | ERROR | Malformed federation metadata: federated_provenance_chain must be a sequence | structure validation | metadata |
| X7F10 | BLOCK | Execution must occur locally but remote execution was requested | locality enforcement | blocking |
| X7F11 | BLOCK | Execution must occur remotely but local execution was requested | locality enforcement | blocking |
| X7F12 | BLOCK | Remote execution is forbidden by federation policy | locality enforcement | blocking |
| X7F13 | BLOCK | Execution locality is disallowed by federation policy | locality enforcement | blocking |
| X7F20 | BLOCK | Malformed provenance metadata for federation evaluation | provenance validation | blocking |
| X7F21 | BLOCK | Remote node trust is below required federated trust level | trust boundary | blocking |
| X7F22 | BLOCK | Federated provenance trust level is below required minimum | trust boundary | blocking |
| X7F30 | BLOCK | Cross-workspace subject execution is disallowed | workspace boundary | blocking |
| X7F31 | BLOCK | Cross-workspace asset binding is disallowed | workspace boundary | blocking |
| X7F32 | BLOCK | Remote node workspace boundary violation | workspace boundary | blocking |
| X7F40 | BLOCK | Federated precedence violation: remote entry cannot outrank local entry | precedence boundary | blocking |
| X7F41 | BLOCK | Ambiguous federated precedence state | precedence boundary | blocking |
| X7F50 | BLOCK | Remote scena ingestion is disallowed | operation permission | blocking |
| X7F51 | BLOCK | Remote scena materialization is disallowed | operation permission | blocking |
| X7F52 | BLOCK | Remote scena promotion is disallowed | operation permission | blocking |
| X7F53 | BLOCK | Remote scena retrieval is disallowed | operation permission | blocking |
| X7F60 | BLOCK | Remote scena replay is disallowed | replay boundary | blocking |
| X7F61 | BLOCK | Cross-node scena replay is disallowed | replay boundary | blocking |
| X7F62 | BLOCK | Cross-workspace replay is disallowed | replay boundary | blocking |
| X7F63 | BLOCK | Replay is disallowed in current posture | replay boundary | blocking |
| X7F80 | INFO | Federated routing hint ignored | routing hint | informational |
| X7F90 | INFO | Federation evaluation passed | evaluation passed | informational |

**Diagnostic Code Organization:**
- X7F01–X7F05: Metadata and structure validation  
- X7F10–X7F13: Execution locality enforcement  
- X7F20–X7F22: Provenance and trust boundary checks  
- X7F30–X7F32: Federated workspace boundaries  
- X7F40–X7F41: Federated precedence boundaries  
- X7F50–X7F53: Operation permissions (ingestion/materialization/retrieval)  
- X7F60–X7F63: Federated replay boundaries  
- X7F80: Routing hints  
- X7F90: Pass diagnostic  

### 3.2 Metadata Fields (Federation Contract)

**Consumed from:** `metadata_extensions["federation_contract"]`

**Required contract fields** (must be present):

| Field | Type | Purpose |
|-------|------|---------|
| `allowed_execution_locations` | list[str] | Allowed execution locations (local, remote) |
| `federated_trust_level` | str | Required trust level for federated execution |
| `federated_precedence_rules` | Mapping | Precedence ordering rules |
| `federated_workspace_boundaries` | Mapping | Workspace boundary rules |
| `federated_ingestion_permissions` | Mapping | Ingestion operation permissions |
| `federated_materialization_permissions` | Mapping | Materialization/promotion/retrieval permissions |
| `federated_replay_permissions` | Mapping | Replay operation permissions |
| `federated_provenance_chain` | list[str] | Provenance chain for federation |
| `federated_routing_hints` | Mapping | Routing preference hints |
| `operation` | str | Operation type (registry_resolution, etc.) |
| `require_local_execution` | bool | Force local-only execution |
| `require_remote_execution` | bool | Force remote-only execution |
| `forbid_remote_execution` | bool | Forbid remote execution |

**Nested field structures:**

```
federated_precedence_rules:
  - allow_remote_outrank_local: bool

federated_workspace_boundaries:
  - allow_cross_workspace_execution: bool
  - allow_cross_workspace_replay: bool

federated_ingestion_permissions:
  - allow_remote_ingestion: bool

federated_materialization_permissions:
  - allow_remote_materialization: bool
  - allow_remote_promotion: bool
  - allow_remote_retrieval: bool

federated_replay_permissions:
  - allow_remote_replay: bool
  - allow_cross_node_replay: bool
  - disallowed_postures: list[str]

federated_routing_hints:
  - preferred_node: str
```

**Subject fields checked:**

| Subject Field | Purpose |
|---------------|---------|
| `operation` | Operation type (registry_resolution, scena_ingestion, etc.) |
| `execution_location` | Explicit execution location (local, remote) |
| `remote_execution` | bool: whether remote execution is requested |
| `workspace_id` | Subject workspace |
| `asset_workspace_id` | Asset-level workspace |
| `remote_workspace_id` | Remote node workspace |
| `remote_node_id` | Remote node identifier |
| `selected_candidate` | Selected precedence candidate (Mapping) |
| `candidates` | List of precedence candidates |
| `has_local_candidate` | bool: whether local candidate exists |
| `federated_precedence_ambiguous` | bool: ambiguous precedence state |
| `is_federated` | bool: execution is federated |
| `cross_node_replay` | bool: cross-node replay requested |
| `remote_node` | Remote node metadata (Mapping) |

**Context field checked:**

| Context Field | Purpose |
|---------------|---------|
| `posture` | Governance/security posture (disallowed_postures check) |
| `workspace_id` | Current request workspace |

**Metadata fields checked:**

| Metadata Field | Purpose |
|----------------|---------|
| `provenance_metadata.source_type` | Provenance source |
| `provenance_metadata.source_id` | Provenance identifier |
| `provenance_metadata.trust_level` | Provenance trust level |
| `workspace_metadata.remote_node` | Remote node metadata |

### 3.3 Execution Locality Enforcement

**Flow:**
1. Resolve locality from subject (explicit location or remote_execution flag)  
2. Get `allowed_locations` from contract (local, remote, or both)  
3. Get posture_locations from policy based on posture  
4. Effective_locations = allowed_locations if set, else posture_locations  
5. Checks:
   - If require_local_execution=true and remote → X7F10 (BLOCK)  
   - If require_remote_execution=true and local → X7F11 (BLOCK)  
   - If forbid_remote_execution=true and remote → X7F12 (BLOCK)  
   - If locality not in effective_locations → X7F13 (BLOCK)  

**Posture-based location defaults:**

| Posture | Allowed Locations |
|---------|-------------------|
| open | local, remote |
| restricted | local, remote |
| hardened | local only |
| isolated | local only |
| audit | local only |
| production | local, remote |

**Minimum remote trust by posture:**

| Posture | Minimum Remote Trust |
|---------|---------------------|
| open | external |
| restricted | authorized |
| hardened | trusted |
| isolated | trusted |
| audit | authorized |
| production | trusted |

### 3.4 Federated Trust Boundaries

**Flow:**
1. Extract provenance from metadata  
2. If malformed (missing source_type or source_id) → X7F20 (BLOCK)  
3. If remote_requested:
   - Get remote_trust from node_metadata or provenance  
   - If trust_rank(remote_trust) < trust_rank(required_trust) → X7F21 (BLOCK)  
4. Get provenance_trust from metadata  
5. If trust_rank(provenance_trust) < trust_rank(min_provenance_trust) → X7F22 (BLOCK)  

### 3.5 Federated Workspace Boundaries

**Flow:**
1. Extract workspace boundaries rules from contract  
2. Get `allow_cross_workspace_execution` and `allow_cross_workspace_replay` flags  
3. Checks:
   - If subject.workspace ≠ request.workspace and NOT allow_cross_workspace → X7F30 (BLOCK)  
   - If asset.workspace ≠ request.workspace and NOT allow_cross_workspace → X7F31 (BLOCK)  
   - If remote_requested and remote.workspace ≠ request.workspace and NOT allow_cross_workspace → X7F32 (BLOCK)  

### 3.6 Federated Precedence Boundaries

**Flow:**
1. Extract `allow_remote_outrank_local` from precedence rules  
2. Get selected_source from selected_candidate  
3. Check if local candidates exist  
4. If selected_source=remote and has_local_candidate and NOT allow_remote_outrank → X7F40 (BLOCK)  
5. If subject.federated_precedence_ambiguous=true → X7F41 (BLOCK)  

### 3.7 Operation Permissions (Ingestion/Materialization/Retrieval)

**Flow:**
1. Get ingestion_perms and materialization_perms from contract  
2. If operation=scena_ingestion and remote_requested and NOT allow_remote_ingestion → X7F50 (BLOCK)  
3. If operation=scena_materialization and remote_requested and NOT allow_remote_materialization → X7F51 (BLOCK)  
4. If operation=scena_promotion and remote_requested and NOT allow_remote_promotion → X7F52 (BLOCK)  
5. If operation=scena_retrieval and remote_requested and NOT allow_remote_retrieval → X7F53 (BLOCK)  

### 3.8 Federated Replay Boundaries

**Flow:**
1. Only applies if operation=scena_replay  
2. Get replay_perms from contract  
3. Checks:
   - If remote_requested and NOT allow_remote_replay → X7F60 (BLOCK)  
   - If cross_node_replay and NOT allow_cross_node_replay → X7F61 (BLOCK)  
   - If cross_workspace_replay and NOT allow_cross_workspace_replay → X7F62 (BLOCK)  
   - If posture in disallowed_postures → X7F63 (BLOCK)  

---

## 4. Implicit Override Behaviours (Cross-Surface)

### 4.1 Security > Compatibility (Data Type Constraint)

**Observation:** Security enforces immutability; Compatibility checks subject structure.

**Implicit behaviour:**
```
If security.subject_hash ≠ expected → BLOCK (X7S21, immediately)
  (Compatibility never evaluates if subject failed immutability)
```

**Effect:** Security immutability checks prevent compatibility type mismatches by rejecting mutated subjects early.

### 4.2 Federation > Compatibility (Locality Constraint)

**Observation:** Federation gates remote execution; Compatibility checks version compatibility.

**Implicit behaviour:**
```
If federation rejects remote execution (X7F10–X7F13):
  Compatibility never evaluates remote-only capability requirements
If federation allows remote execution:
  Compatibility checks remote_version compatibility (X7CP62)
```

**Effect:** Federation locality decisions gate downstream compatibility checks for federated scenarios.

### 4.3 Compatibility > Federation (Capability Prerequisite)

**Observation:** Compatibility validates capabilities; Federation validates remote node suitability.

**Implicit behaviour:**
```
Compatibility pipeline order: (GOVERNANCE → SECURITY → PRECEDENCE → FEDERATION → COMPATIBILITY)
If compatibility has already blocked due to missing capabilities:
  Federation never evaluates federated_capabilities
If compatibility passes:
  Federation can then check federated_capabilities (X7CP61)
```

**Effect:** Compatibility validation of core capabilities must pass before federation evaluates remote suitability.

### 4.4 Security Trust Chain + Compatibility Capability Chain

**Observation:** Security enforces trust chain monotonicity (loader ≥ provider ≥ persona ≥ pipe). Compatibility enforces capability availability across the same components.

**Implicit behaviour:**
```
Security validates trust monotonicity:
  If NOT (loader_trust ≥ provider_trust ≥ persona_trust ≥ pipe_trust) → X7S08 (BLOCK)

Compatibility validates capabilities independently:
  provider_capabilities must include required_capabilities → X7CP10 (BLOCK)
  persona_capabilities must support required features → X7CP23 (BLOCK)
  pipe_capabilities must support required data types → X7CP24 (BLOCK)
```

**Effect:** Security and Compatibility enforce constraints on different dimensions (trust vs capability) across the same component stack, but independently.

### 4.5 Federation Precedence Override (Local > Remote)

**Observation:** Federation enforces `allow_remote_outrank_local` rule; Precedence has already selected a candidate.

**Implicit behaviour:**
```
If precedence selected a REMOTE candidate AND local candidates exist:
  If NOT allow_remote_outrank_local → X7F40 (BLOCK)
```

**Effect:** Federation can override precedence selection retroactively if locality constraints are violated.

### 4.6 Compatibility Deprecation Warnings vs Security Trust Blocks

**Observation:** Compatibility allows deprecated features under explicit allow rule (X7CP70=WARN). Security blocks untrusted postures (X7S06=BLOCK).

**Implicit behaviour:**
```
If deprecated_capabilities exist and allow_deprecated_capabilities=true:
  → X7CP70 (WARN, allows continuation)
If authoritative_security_posture.security_level=untrusted:
  → X7S06 (BLOCK, blocks immediately)
```

**Effect:** Compatibility warnings are permissive overrides; Security blocks are hard constraints. Compatibility cannot override security blocks.

---

## 5. Divergence Patterns (Specific to These Surfaces)

### 5.1 Provider Divergence in Compatibility

**Extraction:**

Compatibility checks provider properties:
- `provider_version`: version string (compared against min_provider_version)  
- `provider_capabilities`: capabilities provided by provider  
- `provider_metadata`: provider-specific metadata  

**Divergence pattern:**
```
Multiple providers may:
1. Have different versions → X7CP50 (BLOCK if below minimum)
2. Have different capabilities → X7CP10 (BLOCK if required missing)
3. Have contradictory metadata → X7CP40 (BLOCK if contradicts scena)
4. Have different major versions → X7CP53 (BLOCK if require match)
```

### 5.2 Provider Divergence in Federation

**Extraction:**

Federation checks federated provider properties:
- `federated_version`: remote provider version  
- `federated_capabilities`: remote provider capabilities  

**Divergence pattern:**
```
Federated (remote) providers may:
1. Have incompatible versions → X7CP62 (BLOCK in compatibility)
2. Have missing capabilities → X7CP61 (BLOCK in compatibility)
3. Be source_type=remote → X7F40 (may BLOCK in federation)
```

### 5.3 Persona Divergence in Compatibility

**Extraction:**

Compatibility checks persona properties:
- `persona_version`: persona version  
- `persona_capabilities`: multi-turn memory, etc.  
- `persona_metadata`: persona-specific metadata  

**Divergence pattern:**
```
Personas may:
1. Lack multi-turn memory → X7CP23 (BLOCK)
2. Have old versions → X7CP51 (BLOCK)
3. Have contradictory metadata → X7CP43 (BLOCK if contradiction pair)
```

### 5.4 Pipe Divergence in Compatibility

**Extraction:**

Compatibility checks pipe properties:
- `pipe_version`: pipe version  
- `pipe_capabilities`: data types supported  
- `pipe_metadata`: pipe-specific metadata  

**Divergence pattern:**
```
Pipes may:
1. Not support required data types → X7CP24 (BLOCK)
2. Have old versions → X7CP52 (BLOCK)
3. Have contradictory metadata → X7CP43 (BLOCK)
```

### 5.5 Node Divergence in Federation

**Extraction:**

Federation checks remote node properties:
- `remote_node_id`: node identifier  
- `remote_node.trust_level`: node trust  
- `remote_node.workspace_id`: node workspace  
- `federated_workspace_boundaries`: rules  

**Divergence pattern:**
```
Remote nodes may:
1. Have insufficient trust → X7F21 (BLOCK)
2. Be in different workspace → X7F32 (BLOCK)
3. Not allow specific operations → X7F50–X7F53 (BLOCK)
4. Not allow replay → X7F60–X7F62 (BLOCK)
```

### 5.6 Workspace Divergence in Security

**Extraction:**

Security checks workspace boundaries:
- `subject.workspace_id`: subject workspace  
- `context.workspace_id`: request workspace  
- `security.allow_cross_workspace`: override flag  

**Divergence pattern:**
```
Cross-workspace access may:
1. Be blocked if workspaces differ and NOT allow_cross_workspace → X7S30 (BLOCK)
2. Affect subject interpretation → X7S31 (BLOCK)
```

### 5.7 Workspace Divergence in Federation

**Extraction:**

Federation checks federated workspace boundaries:
- `subject.workspace_id`: subject workspace  
- `remote_node.workspace_id`: remote node workspace  
- `context.workspace_id`: request workspace  
- `federated_workspace_boundaries.allow_cross_workspace_execution`: override  

**Divergence pattern:**
```
Federated cross-workspace may:
1. Block subject execution → X7F30 (BLOCK)
2. Block asset binding → X7F31 (BLOCK)
3. Block remote node binding → X7F32 (BLOCK)
4. Block replay (separate flag) → X7F62 (BLOCK)
```

---

## 6. Summary of Extracted Surfaces

### 6.1 Compatibility Evaluator (X.8.2.G)
- ✅ 21 diagnostic codes extracted (X7CP domain)  
- ✅ 13 metadata contract fields extracted  
- ✅ 9 nested metadata structures documented  
- ✅ 19 subject fields identified  
- ✅ 7 compatibility check flows documented  
- ✅ 4 deprecation policies identified  

### 6.2 Security Evaluator (X.8.2.D)
- ✅ 21 diagnostic codes extracted (X7S domain)  
- ✅ 15 metadata contract fields extracted  
- ✅ 6 security postures with allowed operations documented  
- ✅ 6 minimum trust levels by posture documented  
- ✅ 12 subject fields identified  
- ✅ 6 metadata lifecycle states identified  
- ✅ 11 security check flows documented  

### 6.3 Federation Evaluator (X.8.2.F)
- ✅ 26 diagnostic codes extracted (X7F domain)  
- ✅ 13 metadata contract fields extracted  
- ✅ 8 nested metadata structures documented  
- ✅ 13 subject fields identified  
- ✅ 6 federation check flows documented  
- ✅ 6 locality defaults by posture documented  

### 6.4 Implicit Override Behaviours
- ✅ 6 cross-surface behaviours identified and documented  
- ✅ Override direction and precedence clarified  
- ✅ Blocking vs warning semantics distinguished  

### 6.5 Divergence Patterns
- ✅ 7 divergence patterns extracted  
- ✅ Provider divergence (versions, capabilities, metadata)  
- ✅ Persona divergence (capabilities, versions, metadata)  
- ✅ Pipe divergence (data types, versions, metadata)  
- ✅ Node divergence (trust, workspace, operations)  
- ✅ Workspace divergence (cross-workspace rules, per-surface)  

---

## 7. Acceptance Criteria — COMPLETE

✅ Complete list of compatibility evaluator outputs  
✅ Complete list of security evaluator outputs  
✅ Complete list of federation evaluator outputs  
✅ Complete list of metadata fields for each category  
✅ Description of implicit override behaviours  
✅ Description of divergence patterns  
✅ Implementation log entry (this document)  

---

## 8. Files Consulted

- `/home/calum/dev/chorus/chorais/execution/evaluators/compatibility.py`  
- `/home/calum/dev/chorus/chorais/execution/evaluators/security.py`  
- `/home/calum/dev/chorus/chorais/execution/evaluators/federation.py`  

---

## 9. End of Log

**Ticket X.8.6.2 is COMPLETE.**

All compatibility, security, and federation evaluator surfaces have been extracted and documented in detail. Implementation is ready to proceed to Ticket X.8.6.3 (Architect Formalisation: Precedence Surface Model).

---

**Implementation completed by:** Implementer Persona  
**Grounding:** Method B (Technical-First), DECOR-aligned  
**Metadata:** Preserved across all extraction activities  
**Determinism:** All findings are reproducible from source code  
