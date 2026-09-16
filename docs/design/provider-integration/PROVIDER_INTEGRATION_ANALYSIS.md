# Chorais Provider Integration Analysis & Infrastructure Mapping

**Analysis Date:** 2026-07-16  
**Scope:** Complete Chorais codebase exploration for provider integration points and existing infrastructure  
**Status:** COMPREHENSIVE

---

## Executive Summary

The Chorais codebase has **multi-layered provider infrastructure** across:
- **Backend provider layer** in `/cognition/provider/` with implementations for OpenAI, Claude, Azure, Gemini, Ollama, VLLM, LocalAI
- **Provider certification system** in `/cognition/provider_certification/` (MPDC 1.0)
- **Provider routing** in `/cognition/router/` (CRC - Core Routing Contract)
- **Provider invocation** in `/cognition/invocation/` (CIC - Core Identity Contract)
- **Provider registry** in `/chorais/providers/` with backend capabilities and metadata
- **Distributed provider infrastructure** in `/chorais/distributed/endpoints/` and `/chorais/distributed/schema/`
- **Frontend visualization** in `/presence/src/routes/` with mesh, performance, chaos dashboards

**Current Status:** Provider infrastructure is primarily **query/LLM focused** with emerging certification and determinism frameworks. Ready for **plugin architecture expansion**.

---

## PART 1: BACKEND ANALYSIS

### 1.1 Provider Base Infrastructure

**File:** [cognition/provider/base.py](cognition/provider/base.py)

```
LLMClient (Abstract Base Class)
├── supports_json: bool = False
├── generate(prompt: Mapping[str, Any]) -> str
│   └── Unified interface for text completion
└── generate_json(prompt: Mapping[str, Any]) -> Mapping[str, Any]
    └── JSON-mode responses (if supports_json=True)

ProviderError(RuntimeError)
├── provider: str
├── code: str
└── message: str
```

**Current Fields:**
- Provider name
- Error code (json_unsupported, etc.)
- Error message

**Missing Provider Fields:**
- [ ] Provider capabilities metadata
- [ ] Provider health status
- [ ] Provider rate limit info
- [ ] Provider cost metrics
- [ ] Provider location/region
- [ ] Provider SLA information
- [ ] Provider security posture

---

### 1.2 Provider Implementations

**Directory:** [cognition/provider/](cognition/provider/)

| File | Provider | Capabilities | Status |
|------|----------|--------------|--------|
| [openai.py](cognition/provider/openai.py) | OpenAI | `supports_json=True`, chat-completions endpoint, temp=0.0 deterministic | ✅ FULL |
| claude.py | Claude (Anthropic) | Messages API, multi-turn | ✅ FULL |
| azure.py | Azure OpenAI | Azure-specific auth, endpoints | ✅ FULL |
| gemini.py | Google Gemini | Content generation API | ✅ FULL |
| ollama.py | Ollama (Local) | Local LLM execution | ✅ FULL |
| vllm.py | vLLM | Quantized model serving | ✅ FULL |
| local.py | Local Inference | Lightweight models | ✅ FULL |
| render.py | Text Prompt Renderer | Prompt formatting & serialization | ✅ FULL |
| error_*.py | Error Handling | Retry, mapping, drift, classification | ✅ FULL |
| dispatcher.py | Provider Selection | Routing between providers | ✅ PARTIAL |

**Key Methods (per provider):**
```python
def __init__(self, model: str, api_key: str | None = None)
    - Model name (provider-specific)
    - API key from environment or parameter
    
def _request(self, body: Mapping[str, Any]) -> Mapping[str, Any]
    - HTTP request handling (urllib.request)
    - Error handling (HTTPError, URLError, timeout)
    - Returns raw JSON response
    
def generate(self, prompt: Mapping[str, Any]) -> str
    - Takes structured prompt dict
    - Returns completion string
    - Deterministic mode (temperature=0.0 for OpenAI)
    
def generate_json(self, prompt: Mapping[str, Any]) -> Mapping[str, Any]
    - JSON-mode response (OpenAI `response_format: {"type": "json_object"}`)
    - Returns parsed dict
```

**Missing Provider Fields/Capabilities:**
- [ ] Provider version metadata
- [ ] Streaming support flag
- [ ] Function calling support flag
- [ ] Vision support flag
- [ ] Max tokens for provider
- [ ] API version tracking
- [ ] Rate limit headers (x-ratelimit-*)
- [ ] Cost-per-token tracking
- [ ] Latency metrics
- [ ] Failure classification

---

### 1.3 Provider Certification System (MPDC 1.0)

**Directory:** [cognition/provider_certification/](cognition/provider_certification/)

#### 3.1a - Provider Profiles Registry

**File:** [mpdc_provider_profiles.py](cognition/provider_certification/mpdc_provider_profiles.py)

```
ProviderName (Enum)
├── OPENAI = "openai"
├── CLAUDE = "claude"
├── OLLAMA = "ollama"
└── DEFAULT = "default"

DriftThresholds (Dataclass)
├── latency_threshold: float = 0.10 (10%)
├── token_threshold: float = 0.10 (10%)
├── safety_threshold: float = 0.00 (0% - exact)
├── memory_threshold: float = 0.00 (0% - exact)
├── tool_threshold: float = 0.00 (0% - exact)
└── replay_threshold: float = 0.00 (0% - exact)

ProviderProfile (Dataclass)
├── provider_name: ProviderName
├── is_deterministic: bool
├── max_tokens: int
├── api_version: str
├── drift_thresholds: DriftThresholds
├── capabilities: Dict[str, bool]
│   └── function_calling, vision, json_mode, etc.
└── to_dict() -> Dict[str, Any]

ProviderProfileRegistry
├── profiles: Dict[ProviderName, ProviderProfile]
├── _initialize_profiles()
│   ├── OpenAI (deterministic=True, max_tokens=4096, api_version="2024-01")
│   │   └── capabilities: function_calling, vision, json_mode
│   ├── Claude (deterministic=False, max_tokens=8192, api_version="2024-06")
│   │   └── capabilities: function_calling, vision, json_mode
│   └── [Ollama, others...]
└── get_profile(provider_name: ProviderName) -> ProviderProfile
```

**Current Fields:**
- Provider name
- Determinism flag
- Max tokens
- API version
- Drift thresholds (latency, tokens, safety, memory, tool, replay)
- Capabilities dict

**Missing Provider Fields:**
- [ ] Provider cost model (per-token pricing)
- [ ] Provider geographic regions
- [ ] Provider SLA/uptime guarantees
- [ ] Provider rate limits (RPM, TPM)
- [ ] Provider model variants (mini, base, large)
- [ ] Provider deprecation timeline
- [ ] Provider security certifications
- [ ] Provider compliance flags

#### 3.1b - Certification Engine

**File:** [mpdc_certification_engine.py](cognition/provider_certification/mpdc_certification_engine.py)

```
DeterminismScore (Enum)
├── CRITICAL_FAILURE = 0.00
├── SEVERE_FAILURE = 0.25
├── MAJOR_FAILURE = 0.50
├── MINOR_FAILURE = 0.80
├── WARNING = 0.95
└── PERFECT = 1.00

ReplayResult (Dataclass)
├── cycle_id: int
├── provider_pair: str
├── output_hash: str
├── latency_ms: float
├── tokens_used: int
├── success: bool
└── error_code: str

DriftAnalysis (Dataclass)
├── provider_pair: str
├── total_cycles: int = 5000
├── matching_cycles: int
├── latency_variance: float
├── token_variance: float
├── determinism_score: float
└── calculate_score() -> float

MismatchDetection (Dataclass)
├── provider_pair: str
├── deterministic_mismatch: bool
├── output_mismatch: bool
├── latency_mismatch: bool
├── token_mismatch: bool
├── safety_mismatch: bool
├── memory_mismatch: bool
└── total_mismatches: int

CertificationEngine
├── replay_results: List[ReplayResult]
├── drift_analyses: Dict[str, DriftAnalysis]
├── mismatches: Dict[str, MismatchDetection]
├── execute_replay_cycle(cycle_id, provider_pair, origin, target)
├── execute_provider_replay(provider_pair, cycle_count)
├── detect_mismatches(provider_pair, origin_det, target_det)
└── calculate_provider_score(provider_pair) -> float
```

**Current Fields:**
- Replay cycles (5000 default)
- Output hashes
- Latency metrics
- Token usage
- Drift variance
- Determinism scoring
- Mismatch detection

**Missing Provider Fields:**
- [ ] Provider failure classification
- [ ] Provider error recovery patterns
- [ ] Provider cost variability
- [ ] Provider response time buckets
- [ ] Provider concurrent request handling
- [ ] Provider cache characteristics
- [ ] Provider input validation patterns

#### 3.1c - Failure Classifier

**File:** [mpdc_failure_classifier.py](cognition/provider_certification/mpdc_failure_classifier.py)

- Classifies provider failures
- Maps error codes to categories
- Provides remediation guidance

**Missing Provider Fields:**
- [ ] Failure severity levels
- [ ] Recovery strategies
- [ ] Retry policies
- [ ] Fallback provider recommendations
- [ ] Mitigation actions

#### 3.1d - Runtime Integration

**File:** [mpdc_runtime_integration.py](cognition/provider_certification/mpdc_runtime_integration.py)

```
MPDCProviderLogEntry
├── provider_pair: str
├── origin_provider: str
├── target_provider: str
├── cycle_count: int
├── success: bool
├── determinism_score: float
└── timestamp: str

MPDCDriftLogEntry
├── provider_pair: str
├── latency_drift: float
├── token_drift: float
├── matching_cycles: int
└── total_cycles: int

MPDCFailureLogEntry
├── failure_id: str
├── provider_pair: str
├── failure_gate: str
├── severity: str
├── error_code: str
└── error_message: str

MPDCMatrixLogEntry
├── matrix_id: str
├── total_scenarios: int
├── certified_providers: int
├── failed_providers: int
└── avg_determinism_score: float
```

---

### 1.4 Provider Routing System (CRC)

**File:** [cognition/router/provider_router.py](cognition/router/provider_router.py)

```
route_provider(
    cic_data: Dict[str, Any],
    registry: Dict[str, Any]
) -> Dict[str, Any]:
    
Returns:
├── selected_provider: str | None
├── reason: str
└── errors: List[str]

Routing Decision Logic:
├── 1. Registry validation
├── 2. CIC mode support (json/text)
├── 3. Provider health filtering
├── 4. Persona compatibility check
├── 5. Policy restrictions evaluation
├── 6. Provider capability matching
├── 7. Cost/latency/region ranking
└── 8. Deterministic tie-breaking
```

**TODOs (Not Yet Implemented):**
- [ ] Input format validation (CIC-1.0 schema)
- [ ] Unsupported mode handling
- [ ] Provider filtering by capabilities
- [ ] Provider health metadata handling
- [ ] Policy constraint evaluation
- [ ] Provider ranking algorithm
- [ ] Capability matching logic
- [ ] Deterministic error formatting

**Missing Provider Fields:**
- [ ] Provider capabilities list
- [ ] Provider health status
- [ ] Provider cost weights
- [ ] Provider latency weights
- [ ] Provider region information
- [ ] Provider model family
- [ ] Provider persona compatibility
- [ ] Provider policy restrictions

---

### 1.5 Provider Invocation System (CIC)

**File:** [cognition/invocation/provider_invoker.py](cognition/invocation/provider_invoker.py)

```
invoke_provider(
    provider_name: str,
    cic_data: Dict[str, Any],
    registry: Dict[str, Any]
) -> Dict[str, Any]:
    
Returns:
├── provider: str
├── request_payload: dict | str | None
├── raw_response: dict | None
└── errors: List[str]

Invocation Process:
├── 1. Provider existence validation
├── 2. CIC mode support verification (json/text)
├── 3. Deterministic payload construction
│   ├── JSON mode: controlled keys (persona, query, context, behaviour_state)
│   └── Text mode: rendered text via render_text_mode()
└── 4. Adapter invocation (placeholder for actual implementation)
```

**Current Fields:**
- Provider name
- Request payload (dict or str)
- Raw provider response
- Error list

**Missing Provider Fields:**
- [ ] Request metadata (trace ID, user ID, request timestamp)
- [ ] Provider version used
- [ ] Authentication details
- [ ] Rate limit headers in response
- [ ] Response processing metadata
- [ ] Provider-specific response fields
- [ ] Invocation timing metadata

---

### 1.6 Provider Registry Infrastructure

**Directory:** [chorais/providers/](chorais/providers/)

#### 6.1a - Provider Models

**File:** [models.py](chorais/providers/models.py)

```
ProviderSource (Literal)
├── "user", "system", "memory", "ingress"
├── "provider", "tool", "event"

ProviderErrorType (Literal)
├── "rate_limit", "timeout", "invalid_request"
├── "backend_error", "unknown"

ProviderBackoffStrategy (Literal)
├── "none", "linear", "exponential"

ProviderSignal (Dataclass - frozen)
├── text: str (non-empty)
├── metadata: Mapping[str, Any]
├── source: ProviderSource = "user"
└── timestamp: datetime (UTC)

ProviderRequest (Implied structure)
├── Text-based request to provider
├── With structured input

ProviderResponse (Implied structure)
├── Response from provider
├── With error information

ProviderExecutionError
├── provider_name: str | None
├── scena_name: str | None
├── context_metadata: Mapping[str, Any]
```

**Missing Provider Fields:**
- [ ] Provider throttling information
- [ ] Provider quota usage
- [ ] Provider session handling
- [ ] Provider context persistence
- [ ] Provider request ID mapping
- [ ] Provider response caching metadata

#### 6.1b - Provider Adapter Protocol

**File:** [adapter.py](chorais/providers/adapter.py)

```
ProviderAdapter (Protocol)
├── invoke(request: ProviderRequest) -> ProviderResponse
└── capabilities() -> ProviderBackendCapabilities

ProviderBackendKind (Literal)
├── "llm"
└── "embeddings"

Errors:
├── ProviderNotFoundError (when adapter not in registry)
├── ProviderInvocationError (when adapter invocation fails)
└── ProviderNormalizationError (when request/response normalization fails)
```

**Adapter Interface Fields:**
- Invoke method (takes ProviderRequest)
- Capabilities method (returns ProviderBackendCapabilities)
- Backend kind (llm or embeddings)

**Missing Provider Fields:**
- [ ] Adapter version
- [ ] Supported versions
- [ ] Configuration schema
- [ ] Health check method
- [ ] Shutdown procedure
- [ ] Initialization parameters

#### 6.1c - Provider Registry

**File:** [registry.py](chorais/providers/registry.py)

```
ProviderRegistry(BaseCategoryRegistry)
├── category_name = "providers"
├── _entry_category = "provider"
├── _required_metadata_domains:
│   ├── "version_contract"
│   ├── "security_contract"
│   ├── "provenance_contract"
│   ├── "federation_contract"
│   └── "governance_contract"
├── _provider_metadata_extensions: Dict[str, ProviderMetadataExtension]
├── register(name, adapter, capabilities, boundary, source, namespace, metadata_extensions)
├── register_backend(name, ...)
└── [other registry methods...]

ProviderMetadataExtension (Dataclass)
├── posture: str = "chorais@1.0.0"
├── governance: GovernanceProfile | None
├── behavioral: BehavioralProfile | None
├── lifecycle_governance: LifecycleGovernanceProfile | None
├── forensics: ForensicsProfile | None
├── ethics: EthicalProfile | None
├── compatibility_profile: CompatibilityProfile | None
├── compatibility: CompatibilityDeclaration | None
└── metadata: Dict[str, Any]
```

**Current Fields:**
- Provider name
- Provider adapter
- Provider capabilities
- Metadata extensions (governance, behavioral, lifecycle, forensics, ethics, compatibility)
- Posture identifier

**Missing Provider Fields:**
- [ ] Provider tier/tier classification
- [ ] Provider SLA configuration
- [ ] Provider rate limits
- [ ] Provider cost model
- [ ] Provider geographic regions
- [ ] Provider compliance certifications
- [ ] Provider deprecation info
- [ ] Provider update schedule

---

### 1.7 Envelope System

**Directory:** [cognition/e2e_envelope/](cognition/e2e_envelope/)

**File:** [ece_schema.py](cognition/e2e_envelope/ece_schema.py)

```
ECEStatus (Enum)
├── CREATED = "created"
├── VALIDATED = "validated"
├── EXECUTED = "executed"
└── FAILED = "failed"

ECESchema (Dataclass - canonical envelope)
├── ece_id: str
├── ece_hash: str
├── contracts: Dict[str, Any]
│   ├── cic (Core Identity Contract)
│   ├── crc (Core Routing Contract)
│   ├── cec (Core Execution Contract)
│   ├── cmc (Core Memory Contract)
│   ├── ctc_r (Core Tool Contract Runtime)
│   ├── pec (Provider Execution Contract) ← PROVIDER FIELD
│   ├── qnc (Query Normalization Contract)
│   ├── rdbc (Replay Determinism Boundary Check)
│   ├── ceps (Canonical Execution Persona State)
│   ├── ceg (Contract Evolution Gate)
│   ├── pwi (Pipeline Watermark Integration)
│   ├── dst (Deterministic Stress Testing)
│   └── fim (Fault Injection Matrix)
├── invariants: Dict[str, Any]
├── stress: Dict[str, Any]
├── faults: Dict[str, Any]
├── providers: Dict[str, Any] ← PROVIDER FIELD
├── replay: Dict[str, Any]
├── persona: Dict[str, Any]
├── memory: Dict[str, Any]
├── tools: Dict[str, Any]
├── query: Dict[str, Any]
├── safety: Dict[str, Any]
├── contract_evolution: Dict[str, Any]
├── pipeline: Dict[str, Any]
├── status: ECEStatus
├── timestamp: str
├── validation_errors: List[str]
└── compute_hash() -> str

ECEBuilder
├── schema: ECESchema
├── with_cic_contract(cic_config)
├── with_crc_contract(crc_config)
├── with_cec_contract(cec_config)
├── with_cmc_contract(cmc_config)
├── with_ctc_r_contract(ctc_r_config)
├── with_pec_contract(pec_config) ← PROVIDER FIELD
├── with_qnc_contract(qnc_config)
├── with_rdbc_contract(rdbc_config)
├── with_ceps_contract(ceps_config)
├── with_ceg_contract(ceg_config)
├── with_pwi_contract(pwi_config)
├── with_dst_contract(dst_config)
├── with_fim_contract(fim_config)
├── add_contract_component(component)
├── add_invariant(invariant)
└── add_failure_gate(gate)
```

**Provider-Specific Envelope Fields:**
- `contracts["pec"]` - Provider Execution Contract
- `providers` - Provider configuration dict
- Both fields currently undefined/empty - **EXPANSION OPPORTUNITY**

**Missing Provider Fields in Envelope:**
- [ ] Provider selection metadata
- [ ] Provider fallback chains
- [ ] Provider health snapshots
- [ ] Provider certification status
- [ ] Provider determinism guarantees
- [ ] Provider error policies

---

### 1.8 Query Normalization System

**File:** [cognition/query/query_normalizer.py](cognition/query/query_normalizer.py)

```
NormalizationErrorCode (Enum)
├── INVALID_UTF8 = "QNC_ENCODING_001"
├── NULL_BYTE_DETECTED = "QNC_ENCODING_002"
├── INVALID_CONTROL_SEQUENCE = "QNC_ENCODING_003"
└── EMPTY_QUERY = "QNC_VALIDATION_001"

QueryNormalizer
├── FORBIDDEN_CONTROL_CHARS: List[int]
├── decode_utf8(raw_bytes) -> (success, decoded_str, error_code)
├── validate_no_null_bytes(text) -> (success, error_code)
├── validate_no_control_sequences(text) -> (success, error_code)
├── normalize_unicode_nfc(text) -> str
└── normalize_whitespace(text, mode) -> str
    └── Modes: TRIM_ALL, PRESERVE_INTERNAL
```

**Current Fields:**
- UTF-8 decoding
- Null byte detection
- Control character filtering
- Unicode NFC normalization
- Whitespace normalization

**Missing Provider Fields:**
- [ ] Provider-specific query formatting
- [ ] Provider language detection
- [ ] Provider token estimation
- [ ] Provider endpoint-specific constraints

---

### 1.9 Contract System

**Directory:** [cognition/contracts/](cognition/contracts/)

```
ContractVersion (Dataclass)
├── major: int
├── minor: int
├── patch: int
└── Comparison operators: ==, <, <=, >, >=

ContractVersionParser
└── parse(version_str) -> Optional[ContractVersion]

ContractVersionValidator
├── is_major_version_bump(old, new) -> bool
├── is_minor_version_bump(old, new) -> bool
├── is_patch_version_bump(old, new) -> bool
├── is_version_increase(old, new) -> bool
└── is_version_same(old, new) -> bool
```

**Current Fields:**
- Version (major.minor.patch)
- Version validation

**Missing Provider Fields:**
- [ ] Provider contract version mapping
- [ ] Provider API version compatibility
- [ ] Provider breaking changes tracking

---

### 1.10 Replay System

**Directory:** [cognition/replay/](cognition/replay/)

Files:
- `replay_classifier.py` - Failure classification during replay
- `replay_drift.py` - Drift detection
- `replay_envelope.py` - Replay envelope structure
- `replay_runtime_integration.py` - Integration with ECE
- `replay_validator.py` - Replay validation

**Purpose:** Determinism verification through replay testing

**Missing Provider Fields:**
- [ ] Provider determinism flags
- [ ] Provider replay caching
- [ ] Provider output stability metrics

---

### 1.11 Simulation System

**Directory:** [cognition/simulation/](cognition/simulation/)

Files:
- `cluster_simulator.py` - Simulates distributed clusters
- `evaluator.py` - Evaluates simulation results
- `metrics.py` - Simulation metrics collection
- `persona_scoring.py` - Persona performance scoring

**Missing Provider Fields:**
- [ ] Provider capacity simulation
- [ ] Provider failure scenario testing
- [ ] Provider load distribution

---

## PART 2: FRONTEND (PRESENCE) ANALYSIS

### 2.1 Mesh UI

**Directory:** [presence/src/routes/mesh/](presence/src/routes/mesh/)

```
Routes:
├── /mesh (+page.svelte)
│   └── List all mesh nodes with topology visualization
└── /mesh/[node] ([node]/+page.svelte)
    └── Individual node details
        ├── Routing information
        ├── Certification status
        ├── Fastlane cache status
        ├── Provenance chain
        └── Capabilities list
```

**File:** [presence/src/routes/mesh/[node]/+page.svelte](presence/src/routes/mesh/%5Bnode%5D/+page.svelte)

```
MeshNode Details View
├── node_name (heading)
├── node_health (badge with color)
├── node_posture (security posture badge)
├── node_trust_rank (trust level)
├── Tabs:
│   ├── Routing (edges and connections)
│   ├── Certification (certificate chain)
│   ├── Fastlane (cache status)
│   ├── Provenance (audit trail)
│   └── Capabilities (provider capabilities)
└── MeshAdapter integration (fetch node data)

Color Coding:
├── Health: healthy (green), degraded (yellow), unhealthy (red)
└── Trust: high (green), medium (blue), low (yellow), untrusted (red)
```

**Missing Provider Visualization Fields:**
- [ ] Provider version info
- [ ] Provider capability icons
- [ ] Provider health metrics
- [ ] Provider cost indicators
- [ ] Provider rate limit status

---

### 2.2 Performance Dashboard

**Directory:** [presence/src/routes/performance/](presence/src/routes/performance/)

```
Routes:
├── /performance (+page.svelte)
│   └── Overall performance metrics
└── /performance/[node] ([node]/+page.svelte)
    └── Node-specific performance
```

**Missing Provider Visualization Fields:**
- [ ] Provider latency graphs
- [ ] Provider error rate trends
- [ ] Provider cost breakdown
- [ ] Provider throughput metrics
- [ ] Provider concurrent request handling

---

### 2.3 Chaos UI

**Directory:** [presence/src/routes/chaos/](presence/src/routes/chaos/)

```
Routes:
├── /chaos (+page.svelte)
│   └── Chaos engineering dashboard
├── /chaos/certification
│   └── Certification failure injection
├── /chaos/fastlane
│   └── Cache degradation testing
├── /chaos/node
│   └── Node failure simulation
├── /chaos/provenance
│   └── Provenance chain disruption
└── /chaos/routing
    └── Routing path manipulation
```

**Missing Provider Chaos Controls:**
- [ ] Provider failure injection
- [ ] Provider latency injection
- [ ] Provider rate limit simulation
- [ ] Provider error rate injection
- [ ] Provider capacity degradation

---

### 2.4 Backend Mesh API

**File:** [chorais/web/api/routing_endpoints.py](chorais/web/api/routing_endpoints.py)

```
Endpoints:
├── GET /api/mesh/topology
│   └── Get complete mesh topology
├── GET /api/mesh/topology/{topology_id}
│   └── Get specific topology
├── GET /api/mesh/nodes
│   └── List mesh nodes with optional filtering
│   └── Filters: health, posture, trust_rank
├── GET /api/mesh/nodes/{node_id}
│   └── Get single node details
├── GET /api/mesh/nodes/{node_id}/routing
│   └── Get node routing edges
├── GET /api/mesh/nodes/{node_id}/certification
│   └── Get certification chain
├── GET /api/mesh/nodes/{node_id}/fastlane
│   └── Get fastlane cache status
└── GET /api/mesh/nodes/{node_id}/provenance
    └── Get provenance chain
```

**Missing Provider Endpoints:**
- [ ] GET /api/providers (list all providers)
- [ ] GET /api/providers/{provider_id} (provider details)
- [ ] GET /api/providers/{provider_id}/capabilities (capabilities)
- [ ] GET /api/providers/{provider_id}/metrics (performance metrics)
- [ ] GET /api/providers/{provider_id}/certification (certification status)
- [ ] POST /api/providers/{provider_id}/health-check (health check)
- [ ] GET /api/providers/{provider_id}/errors (error history)
- [ ] GET /api/providers/{provider_id}/routing-weight (routing weight)

---

### 2.5 Mesh Models & Adapter

**File:** [chorais/web/mesh/models.py](chorais/web/mesh/models.py)

```
NodeHealth (Enum)
├── HEALTHY = "healthy"
├── DEGRADED = "degraded"
├── UNHEALTHY = "unhealthy"
└── UNKNOWN = "unknown"

NodePosture (Enum)
├── PRODUCTION = "production"
├── STAGING = "staging"
├── RESTRICTED = "restricted"
├── AUDIT = "audit"
└── OPEN = "open"

NodeTrustRank (Enum)
├── UNTRUSTED = "untrusted"
├── LOW = "low"
├── MEDIUM = "medium"
└── HIGH = "high"

CertificationStatus (Enum)
├── ISSUED = "issued"
├── ACTIVE = "active"
├── REVOKED = "revoked"
├── EXPIRED = "expired"
└── SUSPENDED = "suspended"

FastlaneStatus (Enum)
├── WARM = "warm"
├── COLD = "cold"
└── DEGRADED = "degraded"

NodeCapability (Dataclass - frozen)
├── capability_id: str
├── capability_name: str
├── capability_version: str
└── provider_id: Optional[str] ← PROVIDER LINK

RoutingEdge (Dataclass - frozen)
├── source_node_id: str
├── target_node_id: str
├── edge_weight: float
├── edge_type: str (direct, fallback, conditional)
└── edge_metadata: Dict[str, Any]

RoutingPlan (Dataclass - frozen)
├── plan_id: str
├── source_node_id: str
├── target_node_id: str
├── path_nodes: tuple[str, ...]
├── plan_hash: str
├── graph_hash: str
├── ttl_seconds: int
├── rbac_tier: str
└── created_at: str

CertificationMetadata (Dataclass - frozen)
├── certificate_id: str
├── issuer_id: str
├── subject_id: str
├── status: CertificationStatus
├── issued_at: str
├── expires_at: str
├── chain_length: int
└── chain_hash: str

FastlaneMetadata (Dataclass - frozen)
├── cache_status: FastlaneStatus
├── routing_cache_size: int
├── schema_cache_size: int
├── envelope_cache_size: int
├── certification_cache_size: int
├── plugin_metadata_cache_size: int
├── provenance_cache_size: int
├── cache_hit_rate: float
└── last_cache_update: str

ProvenanceEntry (Dataclass - frozen)
├── entry_id: str
├── entry_type: str (request, response, decision, enforcement)
├── timestamp_utc: str
├── actor_id: Optional[str]
├── action: Optional[str]
└── details: Dict[str, Any]

ProvenanceSummary (Dataclass - frozen)
├── chain_id: str
├── chain_length: int
├── earliest_entry: Optional[str]
├── latest_entry: Optional[str]
├── entry_types: FrozenSet[str]
└── chain_hash: str

MeshNode (contains all above plus)
├── node_id: str
├── node_name: str
├── node_health: NodeHealth
├── node_posture: NodePosture
├── node_trust_rank: NodeTrustRank
├── node_host: str
├── node_port: int
├── capabilities: tuple[NodeCapability, ...]
├── routing_edges_out: tuple[RoutingEdge, ...]
├── routing_plan: Optional[RoutingPlan]
├── certification: Optional[CertificationMetadata]
├── fastlane: Optional[FastlaneMetadata]
├── provenance: Optional[ProvenanceSummary]
└── to_dict() -> Dict[str, Any]

MeshTopology
├── topology_id: str
├── nodes: frozenset[MeshNode]
├── captured_at: str
├── topology_hash: str
└── compute_hash() -> str
```

**Adapter:** [chorais/web/mesh/adapter.py](chorais/web/mesh/adapter.py)

```
MeshAdapter
├── mesh_node_from_distributed(node_data, certification_metadata, fastlane_metadata, ...)
├── mesh_node_from_provider(provider_data)
├── [conversions to other formats...]
```

**Missing Provider Fields in Mesh Models:**
- [ ] Provider version
- [ ] Provider cost metrics
- [ ] Provider rate limit status
- [ ] Provider error rate
- [ ] Provider response time P50/P95/P99
- [ ] Provider throughput
- [ ] Provider capacity utilization

---

### 2.6 Presence Library

**Directory:** [presence/src/lib/](presence/src/lib/)

```
├── api/ (API client abstractions)
├── chaos/ (Chaos engineering UI components)
├── components/ (Reusable Svelte components)
├── live/ (LiveView/WebSocket components)
├── mesh/ (Mesh visualization & adapter)
├── performance/ (Performance metrics components)
├── plugins/ (Plugin system UI)
├── security/ (Security/auth components)
└── stores/ (Svelte stores for state management)
```

**Missing Provider Components:**
- [ ] ProviderSelector component
- [ ] ProviderCapabilities component
- [ ] ProviderMetrics component
- [ ] ProviderHealth component
- [ ] ProviderCost component
- [ ] ProviderErrorRate component

---

## PART 3: DISTRIBUTED INFRASTRUCTURE ANALYSIS

### 3.1 Distributed Endpoints

**Directory:** [chorais/distributed/endpoints/](chorais/distributed/endpoints/)

Files:
- `base.py` - Base distributed request/response envelopes
- `contracts.py` - Request/response contract models
- `execution.py` - Execution endpoints
- `governance.py` - Governance enforcement
- `provenance.py` - Provenance tracking
- `rbac.py` - Role-based access control
- `routing.py` - Routing endpoints
- `safety.py` - Safety evaluation
- `audit.py` - Audit logging

**Key Endpoints (partial):**

```
GET /api/distributed/routing/nodes
├── List available routing nodes
├── Returns: NodeInfo[], total_count
└── Requires: ROUTING permission

POST /api/distributed/routing/plan
├── Generate routing plan (dry-run)
├── Input: PlanRequest (source, target, request_type, constraints)
├── Returns: PlanResponse (success, plan_id, governance_approved)
└── Requires: ROUTING permission

GET /api/distributed/safety/posture
├── Evaluate safety posture
├── Returns: SafetyResponse
└── Requires: SAFETY permission

POST /api/distributed/safety/evaluate
├── Combined safety evaluation
├── Returns: SafetyResponse with scores
└── Requires: SAFETY permission

GET /api/distributed/provenance/{chain_id}
├── Get provenance chain details
├── Returns: ProvenanceResponse
└── Requires: AUDIT permission
```

**Missing Provider Endpoints:**
- [ ] GET /api/distributed/providers (list providers)
- [ ] GET /api/distributed/providers/{provider_id}/routing-weight
- [ ] GET /api/distributed/providers/{provider_id}/certification
- [ ] POST /api/distributed/providers/{provider_id}/health-check
- [ ] GET /api/distributed/providers/{provider_id}/metrics
- [ ] POST /api/distributed/providers/{provider_id}/fallback
- [ ] GET /api/distributed/providers/{provider_id}/capacity

---

### 3.2 Distributed Schema

**Directory:** [chorais/distributed/schema/](chorais/distributed/schema/)

```
base.py
├── SchemaError (hierarchy)
│   ├── StructuralSchemaError
│   ├── SemanticSchemaError
│   ├── VersionSchemaError
│   └── CompatibilitySchemaError
├── SchemaVersion (major.minor.patch)
├── SchemaMetadata
├── DeterministicEncoder (JSON encoder with sorted keys)

[Other schema modules...]
├── capability.py (Node capabilities)
├── compatibility.py (Compatibility checking)
├── endpoints.py (Endpoint schemas)
├── governance.py (Governance metadata)
├── persona.py (Persona definitions)
├── plugin.py (Plugin metadata)
├── posture.py (Security posture)
├── provenance.py (Provenance data)
├── rbac.py (RBAC definitions)
├── registry.py (Registry entries)
├── scena.py (SCENA policy)
├── trust.py (Trust metrics)
├── validator.py (Schema validation)
├── versioning.py (Version management)
```

**Missing Provider Schema Fields:**
- [ ] Provider capability schema
- [ ] Provider compatibility schema
- [ ] Provider versioning schema
- [ ] Provider governance schema
- [ ] Provider posture schema
- [ ] Provider trust schema

---

## PART 4: PROVIDER INTEGRATION POINT SUMMARY

### Current Provider Integration Points

| Layer | Current | File | Status |
|-------|---------|------|--------|
| **Backend Base** | LLM client interface | cognition/provider/base.py | ✅ |
| **Provider Impl** | 7 providers (OpenAI, Claude, Azure, Gemini, Ollama, VLLM, Local) | cognition/provider/*.py | ✅ |
| **Provider Registry** | Registry + capabilities | chorais/providers/registry.py | ✅ |
| **Certification** | MPDC 1.0 (determinism testing) | cognition/provider_certification/ | ✅ PARTIAL |
| **Routing** | CRC (provider selection) | cognition/router/provider_router.py | 🟡 STUBS |
| **Invocation** | CIC (provider execution) | cognition/invocation/provider_invoker.py | 🟡 STUBS |
| **Envelope** | PEC (provider execution contract) | cognition/e2e_envelope/ece_schema.py | 🟡 EMPTY |
| **Query** | Query normalization | cognition/query/query_normalizer.py | ✅ |
| **Distributed** | Routing/safety endpoints | chorais/distributed/endpoints/ | 🟡 PARTIAL |
| **Mesh Model** | Provider capability link | chorais/web/mesh/models.py | 🟡 LINK ONLY |
| **Mesh API** | Mesh topology API | chorais/web/api/routing_endpoints.py | 🟡 PARTIAL |
| **Mesh UI** | Mesh node visualization | presence/src/routes/mesh/ | 🟡 PARTIAL |

---

## PART 5: MISSING PROVIDER INFRASTRUCTURE

### 5.1 Provider Health & Monitoring

**Missing Implementations:**
- [ ] Provider health check endpoint
- [ ] Provider latency tracking
- [ ] Provider error rate calculation
- [ ] Provider uptime monitoring
- [ ] Provider capacity tracking
- [ ] Provider rate limit handling

**Suggested Files to Create:**
- `cognition/provider/health.py` - Health check interface
- `cognition/provider/metrics.py` - Metrics collection
- `chorais/web/api/provider_endpoints.py` - Provider admin endpoints

### 5.2 Provider Cost Management

**Missing Implementations:**
- [ ] Cost model definition
- [ ] Cost tracking per request
- [ ] Provider cost comparison
- [ ] Budget enforcement
- [ ] Cost reporting

**Suggested Files to Create:**
- `cognition/provider/cost.py` - Cost models
- `chorais/web/api/cost_endpoints.py` - Cost tracking API

### 5.3 Provider Capabilities Discovery

**Missing Implementations:**
- [ ] Capability negotiation
- [ ] Feature detection
- [ ] Version compatibility checking
- [ ] Capability requirements matching

**Suggested Files to Create:**
- `cognition/provider/capabilities.py` - Capability management
- `chorais/web/api/capabilities_endpoints.py` - Capability discovery API

### 5.4 Provider Error Handling & Recovery

**Missing Implementations:**
- [ ] Retry policies per provider
- [ ] Fallback chain management
- [ ] Error classification per provider
- [ ] Recovery strategies

**Suggested Files to Create:**
- `cognition/provider/error_recovery.py` - Recovery strategies
- `cognition/provider/retry_policies.py` - Retry logic

### 5.5 Provider Performance Analysis

**Missing Implementations:**
- [ ] Request latency tracking
- [ ] Throughput measurement
- [ ] Response time percentiles
- [ ] Error rate trends
- [ ] Performance comparison

**Suggested Files to Create:**
- `chorais/observability/provider_telemetry.py` - Telemetry collection
- `presence/src/routes/providers/` - Provider analytics UI

---

## PART 6: PROVIDER EXTENSION ROADMAP

### Phase 1: Core Infrastructure (Foundation)
- [ ] Implement `provider/health.py` module
- [ ] Create `provider/metrics.py` for telemetry
- [ ] Build provider admin endpoints in `web/api/provider_endpoints.py`
- [ ] Add provider models to mesh (extend MeshNode)
- [ ] Create provider UI routes in `presence/src/routes/providers/`

### Phase 2: Capability & Discovery
- [ ] Implement capability negotiation in `provider/capabilities.py`
- [ ] Create feature detection per provider
- [ ] Build capability endpoints in `web/api/capabilities_endpoints.py`
- [ ] Extend routing logic for capability-based selection
- [ ] Add capability visualization in UI

### Phase 3: Cost Management
- [ ] Implement cost model in `provider/cost.py`
- [ ] Track costs per request
- [ ] Build cost endpoints in `web/api/cost_endpoints.py`
- [ ] Create cost dashboard in `presence/src/routes/cost/`
- [ ] Add budget enforcement

### Phase 4: Error Handling & Recovery
- [ ] Implement retry policies in `provider/retry_policies.py`
- [ ] Build error recovery in `provider/error_recovery.py`
- [ ] Extend provider router with fallback logic
- [ ] Add error rate tracking
- [ ] Create error dashboard in UI

### Phase 5: Determinism & Certification (Enhanced)
- [ ] Complete MPDC 1.0 implementation
- [ ] Add provider tier classification
- [ ] Implement provider compatibility matrix
- [ ] Build certification dashboard in UI
- [ ] Add compliance reporting

### Phase 6: Distributed Provider Management
- [ ] Implement distributed provider registry
- [ ] Add provider replication
- [ ] Build distributed endpoints for provider management
- [ ] Implement provider federation
- [ ] Add cross-cluster provider visibility

---

## APPENDIX: FILE STRUCTURE QUICK REFERENCE

### Backend Provider Files
```
cognition/provider/
├── base.py ...................... Provider base interface (LLMClient)
├── openai.py ..................... OpenAI implementation
├── claude.py ..................... Anthropic Claude implementation
├── azure.py ...................... Azure OpenAI implementation
├── gemini.py ..................... Google Gemini implementation
├── ollama.py ..................... Ollama implementation
├── vllm.py ....................... VLLM implementation
├── local.py ...................... Local inference implementation
├── render.py ..................... Text prompt rendering
├── dispatcher.py ................. Provider selection/dispatch
├── error_classifier.py ........... Error classification
├── error_drift.py ................ Drift detection
├── error_envelope.py ............. Error envelope structure
├── error_mapping.py .............. Error code mapping
└── error_retry.py ................ Retry logic

cognition/provider_certification/
├── mpdc_certification_engine.py .. Determinism certification
├── mpdc_failure_classifier.py .... Failure classification
├── mpdc_provider_matrix.py ....... Provider capability matrix
├── mpdc_provider_profiles.py ..... Provider profiles & drift thresholds
└── mpdc_runtime_integration.py ... ECE integration

cognition/router/
└── provider_router.py ............ Provider selection/routing

cognition/invocation/
└── provider_invoker.py ........... Provider invocation logic

chorais/providers/
├── adapter.py .................... Provider adapter protocol
├── models.py ..................... Provider data models
└── registry.py ................... Provider registry

cognition/e2e_envelope/
├── ece_builder.py ................ Envelope fluent builder
├── ece_schema.py ................. Envelope schema definition
├── ece_serializer.py ............. Envelope serialization
└── ece_validator.py .............. Envelope validation
```

### Distributed Infrastructure Files
```
chorais/distributed/endpoints/
├── base.py ....................... Distributed request envelope
├── contracts.py .................. Request/response contracts
├── execution.py .................. Execution endpoints
├── governance.py ................. Governance enforcement
├── provenance.py ................. Provenance tracking
├── rbac.py ....................... RBAC enforcement
├── routing.py .................... Routing endpoints
├── safety.py ..................... Safety evaluation
└── audit.py ...................... Audit logging

chorais/distributed/schema/
├── base.py ....................... Schema base classes
├── capability.py ................. Capability schema
├── compatibility.py .............. Compatibility schema
├── endpoints.py .................. Endpoint schema
├── governance.py ................. Governance schema
├── persona.py .................... Persona schema
├── plugin.py ..................... Plugin metadata schema
├── posture.py .................... Security posture schema
├── provenance.py ................. Provenance schema
├── rbac.py ....................... RBAC schema
├── registry.py ................... Registry schema
├── scena.py ...................... SCENA policy schema
├── trust.py ...................... Trust metric schema
├── validator.py .................. Schema validator
└── versioning.py ................. Version schema
```

### Frontend UI Files
```
presence/src/routes/mesh/
├── +page.svelte .................. Mesh topology view
└── [node]/
    └── +page.svelte .............. Node detail view

presence/src/routes/performance/
├── +page.svelte .................. Overall performance dashboard
└── [node]/
    └── +page.svelte .............. Node performance details

presence/src/routes/chaos/
├── +page.svelte .................. Chaos dashboard
├── certification/ ................ Certification chaos
├── fastlane/ ..................... Cache chaos
├── node/ ......................... Node failure injection
├── provenance/ ................... Provenance disruption
└── routing/ ...................... Routing disruption

presence/src/lib/
├── mesh/ ......................... Mesh models & adapter
├── api/ .......................... API clients
├── chaos/ ........................ Chaos UI components
├── components/ ................... Reusable components
├── live/ ......................... WebSocket components
├── performance/ .................. Performance components
├── plugins/ ...................... Plugin UI
├── security/ ..................... Auth/security UI
└── stores/ ....................... Svelte stores
```

### API Endpoints Files
```
chorais/web/api/
└── routing_endpoints.py .......... Routing/mesh API endpoints

chorais/web/mesh/
├── models.py ..................... Mesh data models
├── adapter.py .................... Mesh↔subsystem adapter
├── endpoints.py .................. Mesh API endpoints
├── performance_endpoints.py ....... Performance metrics endpoints
├── telemetry_endpoints.py ........ Telemetry endpoints
└── telemetry_models.py ........... Telemetry data models
```

---

## Conclusion

The Chorais codebase has a **solid foundation for provider integration** with:
- ✅ 7 LLM/embedding providers implemented
- ✅ Provider registry with capabilities tracking
- ✅ Provider certification framework (MPDC 1.0)
- ✅ Provider routing infrastructure (CRC)
- ✅ Provider invocation framework (CIC)
- ✅ Envelope system with provider contract placeholders
- ✅ Distributed provider endpoints foundation
- ✅ Mesh visualization with provider capability links

**Ready for expansion into:**
- 🔄 Provider health monitoring
- 🔄 Provider cost management
- 🔄 Enhanced capability discovery
- 🔄 Error recovery strategies
- 🔄 Performance analytics
- 🔄 Distributed provider federation

**Immediate Next Steps:**
1. Implement provider health check system
2. Add provider metrics collection
3. Build provider admin/management UI
4. Extend provider capabilities model
5. Implement cost tracking and budgeting

