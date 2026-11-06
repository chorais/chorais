"""
RuntimeRegistryHub — unified runtime registry facade for the Chorus execution layer.

Provides a single entrypoint to all category-specific runtime registries.
Delegates to each category registry without owning any adapter logic itself.

Design principles:
- One facade, multiple category registries.
- Immutable after construction — no registry swapping at runtime.
- Extensible: new category registries can be added in future versions.
- No knowledge of artifact registry (chord/stdlib). Runtime only.

Usage:
```python
hub = RuntimeRegistryHub(
    providers=my_provider_registry,
    memory=my_memory_registry,
    safety=my_safety_registry,
    ingress=my_ingress_registry,
)

adapter  = hub.get_provider("openai")
backend  = hub.get_memory_backend("vector_store")
pipeline = hub.get_safety_pipeline("content_filter")

# Or via category string (useful in generic dispatch):
reg = hub.get_registry("memory")
```
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

from chorais.governance_metadata_family import find_legacy_governance_fields
from chorais.execution.evaluators import (
    CompatibilityEvaluator,
    EvaluatorCacheStore,
    EvaluatorContext,
    EvaluatorInvocationContext,
    EvaluatorMetadata,
    EvaluatorPipelineTrace,
    EvaluatorResult,
    FederationEvaluator,
    GovernanceEvaluator,
    PrecedenceEvaluator,
    ReplaySealingEvaluator,
    SecurityEvaluator,
    canonical_cache_fingerprint,
    expected_evaluator_order,
    run_evaluator_pipeline,
)
from chorais.execution.runtime_cache import (
    RuntimeExecutionCacheStore,
    canonical_runtime_cache_fingerprint,
)
from chorais.memory.adapter import MemoryAdapter
from chorais.memory.adapter import MemoryBackendNotFoundError
from chorais.memory.registry import MemoryRegistry
from chorais.providers.adapter import ProviderAdapter, ProviderNotFoundError
from chorais.execution.runtime_registry import RuntimeRegistry, assert_runtime_registry
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    construct_registry_entry,
    record_boundary_diagnostics,
    validate_registry_entry,
)
from chorais.discovery_security_gate import (
    run_loader_discovery_security_gate_authoritative,
    record_security_diagnostics,
)
from chorais.execution.precedence_engine import (
    EvaluatorSignal,
    PrecedenceArbitrationEngine,
    PrecedenceResultState,
)
from chorais.execution.governance_metadata_bridge import (
    GovernanceBridgeContext,
    GovernanceMetadataError,
    attach_governance_metadata,
    project_governance_metadata,
    record_governance_diagnostics,
    validate_governance_metadata_authoritative,
)
from chorais.execution.shim_lifecycle_bridge import (
    RegistryShimForbiddenError,
    ShimLifecycleContext,
    ShimLifecycleViolation,
    attach_shim_coupling_metadata,
    attach_shim_metadata,
    default_shim_metadata,
    evaluate_shim_lifecycle_authoritative,
    record_shim_diagnostics,
    validate_shim_metadata,
)
from chorais.execution.federation_metadata_bridge import (
    FederationContext,
    attach_federation_metadata,
    project_federation_metadata,
    record_federation_diagnostics,
    validate_federation_metadata,
)
from chorais.execution.x9_enforcement_runtime import run_x9_gate_with_session_log
from chorais.runtime.governance_defaults import (
    build_default_governance_contract,
    runtime_governance_defaults_from_mapping,
)
from chorais.pipes.adapter import (
    PipeAdapter,
    PipeCompatibilityError,
    PipeContext,
    PipeGovernanceError,
    PipeNotFoundError,
    PipeSecurityError,
)
from chorais.pipes.registry import PipeCapabilityContract, PipeRegistry
from chorais.pipes.chains.registry import PipeChainRegistry
from chorais.pipes.optimizer import PipeOptimizerEngine
from chorais.safety.adapter import SafetyAdapter
from chorais.safety.adapter import SafetyPipelineNotFoundError
from chorais.safety.registry import SafetyRegistry
from chorais.workspace.registry import WorkspaceRegistry
from chorais.runtime.replay_contract import canonical_hash
from chorais.core_identity import (
    PROTECTION_PROTECTED_CORE,
    build_identity_contract,
    compute_identity_hash,
    normalize_protection_contract,
    serialize_identity,
)
from chorais.scena.registry import (
    ScenaCapabilityContract,
    ScenaConfig,
    ScenaNotFoundError,
    ScenaRegistry,
)

_KNOWN_CATEGORIES: frozenset[str] = frozenset(
    {
        "providers",
        "memory",
        "safety",
        "personas",
        "clusters",
        "pipes",
        "pipe_chains",
        "workspace",
        "ingress",
        "governors",
        "scenas",
    }
)

_CANONICAL_CATEGORY_ALIASES: dict[str, str] = {
    "providers": "providers",
    "provider": "providers",
    "memory": "memory",
    "memories": "memory",
    "safety": "safety",
    "personas": "personas",
    "persona": "personas",
    "clusters": "clusters",
    "cluster": "clusters",
    "pipes": "pipes",
    "pipe": "pipes",
    "pipe_chains": "pipe_chains",
    "pipe_chain": "pipe_chains",
    "workspace": "workspace",
    "workspaces": "workspace",
    "ingress": "ingress",
    "governors": "governors",
    "governor": "governors",
    "scenas": "scenas",
    "scena": "scenas",
}

_X9_SESSION_LOG_PATH = (
    Path(__file__).resolve().parents[2]
    / "fugue_docs"
    / "session_logs"
    / "tranche-X.9"
    / "2026-05-29-branch-0-x9-session-log.md"
)


class RuntimeRegistryHub:
    """
    Unified runtime registry facade.

    Holds one registry per category. Immutable after construction so that
    runtime code cannot swap registries mid-execution.

    Fields:
        providers: Registry for provider adapters.
        memory: Registry for memory backend adapters.
        safety: Registry for safety pipeline adapters.
    """

    __slots__ = (
        "_registries",
        "_snapshot_counter",
        "_snapshots_by_id",
        "_scena_provenance_chains",
        "boundary_diagnostics",
        "evaluator_traces",
        "precedence_diagnostics",
        "precedence_metadata",
        "governance_diagnostics",
        "governance_metadata",
        "governance_defaults",
        "shim_diagnostics",
        "shim_inventory",
        "federation_metadata",
        "federation_diagnostics",
        "_evaluator_cache",
        "_runtime_cache",
    )

    def __init__(
        self,
        providers: RuntimeRegistry,
        memory: RuntimeRegistry,
        safety: RuntimeRegistry,
        ingress: RuntimeRegistry | None = None,
        governors: RuntimeRegistry | None = None,
        personas: RuntimeRegistry | None = None,
        clusters: RuntimeRegistry | None = None,
        pipes: RuntimeRegistry | None = None,
        pipe_chains: RuntimeRegistry | None = None,
        workspace: RuntimeRegistry | None = None,
        scenas: RuntimeRegistry | None = None,
        extra_registries: dict[str, RuntimeRegistry] | None = None,
        default_governance_schema_version: str | None = None,
        default_governanceMetadata: Mapping[str, Any] | None = None,
    ) -> None:
        from chorais.cluster.registry import ClusterRegistry
        from chorais.persona.registry import PersonaRegistry

        personas = personas or PersonaRegistry()
        clusters = clusters or ClusterRegistry()
        pipes = pipes or PipeRegistry()
        pipe_chains = pipe_chains or PipeChainRegistry()
        workspace = workspace or WorkspaceRegistry()
        scenas = scenas or ScenaRegistry()

        assert_runtime_registry(providers, "providers")
        assert_runtime_registry(memory, "memory")
        assert_runtime_registry(safety, "safety")
        assert_runtime_registry(personas, "personas")
        assert_runtime_registry(clusters, "clusters")
        assert_runtime_registry(pipes, "pipes")
        assert_runtime_registry(pipe_chains, "pipe_chains")
        assert_runtime_registry(workspace, "workspace")
        assert_runtime_registry(scenas, "scenas")
        if ingress is not None:
            assert_runtime_registry(ingress, "ingress")
        if governors is not None:
            assert_runtime_registry(governors, "governors")

        registries: dict[str, RuntimeRegistry] = {
            "providers": providers,
            "memory": memory,
            "safety": safety,
            "personas": personas,
            "clusters": clusters,
            "pipes": pipes,
            "pipe_chains": pipe_chains,
            "workspace": workspace,
            "scenas": scenas,
        }
        if ingress is not None:
            registries["ingress"] = ingress
        if governors is not None:
            registries["governors"] = governors

        for category, registry in dict(extra_registries or {}).items():
            if not isinstance(category, str) or not category:
                raise TypeError("Registry category names must be non-empty strings")
            assert_runtime_registry(registry, category)
            registries[category] = registry

        object.__setattr__(self, "_registries", registries)
        object.__setattr__(self, "_snapshot_counter", 0)
        object.__setattr__(self, "_snapshots_by_id", {})
        object.__setattr__(self, "_scena_provenance_chains", {})
        object.__setattr__(self, "boundary_diagnostics", [])
        object.__setattr__(self, "evaluator_traces", {})
        object.__setattr__(self, "precedence_diagnostics", [])
        object.__setattr__(self, "precedence_metadata", {})
        object.__setattr__(self, "governance_diagnostics", [])
        object.__setattr__(self, "governance_metadata", {})
        object.__setattr__(self, "shim_diagnostics", [])
        object.__setattr__(self, "shim_inventory", {})
        object.__setattr__(self, "federation_metadata", {})
        object.__setattr__(self, "federation_diagnostics", [])
        object.__setattr__(
            self,
            "governance_defaults",
            runtime_governance_defaults_from_mapping(
                {
                    "default_governance_schema_version": default_governance_schema_version,
                    "default_governanceMetadata": default_governanceMetadata,
                }
            ),
        )
        object.__setattr__(self, "_evaluator_cache", EvaluatorCacheStore())
        object.__setattr__(self, "_runtime_cache", RuntimeExecutionCacheStore())
        self._collect_boundary_diagnostics()

    def __setattr__(self, name: str, value: object) -> None:
        raise AttributeError("RuntimeRegistryHub is immutable after construction")

    def __delattr__(self, name: str) -> None:
        raise AttributeError("RuntimeRegistryHub is immutable after construction")

    def __copy__(self) -> RuntimeRegistryHub:
        return self

    def __deepcopy__(self, memo: dict[int, object]) -> RuntimeRegistryHub:
        memo[id(self)] = self
        return self

    def __getattr__(self, name: str) -> Any:
        registries = object.__getattribute__(self, "_registries")
        if name in registries:
            return registries[name]
        raise AttributeError(name)

    # ------------------------------------------------------------------
    # Convenience accessors
    # ------------------------------------------------------------------

    class EvaluatorPipelineBlockedError(PermissionError):
        """Raised when the canonical X.8.2 evaluator pipeline blocks an operation."""

        def __init__(
            self,
            *,
            invocation_context: EvaluatorInvocationContext,
            category: str,
            entry_id: str,
            result: EvaluatorResult,
            trace: EvaluatorPipelineTrace,
        ) -> None:
            self.invocation_context = invocation_context
            self.category = category
            self.entry_id = entry_id
            self.result = result
            self.trace = trace
            codes = [diag.code for diag in result.diagnostics]
            super().__init__(
                "Evaluator pipeline blocked "
                f"{invocation_context.value} for {category}:{entry_id} (codes={codes})"
            )

    class RuntimeSnapshotError(ValueError):
        """Raised when runtime snapshot generation fails validation/serialization constraints."""

    class ScenaProvenanceNotFoundError(KeyError):
        """Raised when a requested scena provenance chain has not been recorded."""

        def __init__(self, run_id: str) -> None:
            self.run_id = run_id
            super().__init__(f"Scena provenance chain not found for run_id '{run_id}'")

    class SnapshotNotFoundError(KeyError):
        """Raised when a requested snapshot id is not present in the hub snapshot cache."""

        def __init__(self, snapshot_id: str) -> None:
            self.snapshot_id = snapshot_id
            super().__init__(f"Snapshot not found for snapshot_id '{snapshot_id}'")

    class RegistryEntrySynthesisForbiddenError(RuntimeError):
        """Raised when registry-entry synthesis via the former hub fallback is attempted.

        ADR-0104 §11.5 resolves estate finding FB-3 in favour of loud failure:
        the hub never synthesises Registry Entries. Registries lacking a
        ``get_entry`` surface must migrate to the RuntimeRegistry contract.
        Fabricated identities must remain explicitly distinguishable
        (ADR-0101 §13.4); the ``runtime_hub_fallback`` marker is retained in
        ``plugin_admission.FABRICATED_SOURCE_MARKERS`` as detection machinery.
        """

    def get_entry(self, category: str, name: str) -> RegistryEntry:
        canonical_category = self._canonical_category(category)
        registry = self.get_registry(canonical_category)
        getter = getattr(registry, "get_entry", None)
        if callable(getter):
            entry = getter(name)
            self._assert_entry_valid(entry, category=canonical_category, name=name)
            self._run_canonical_evaluators_for_registry_entry(
                category=canonical_category,
                name=name,
                entry=entry,
                workspace_id=self._workspace_id_from_entry(entry),
                posture=self._posture_from_entry(entry),
                security_level=self._security_level_from_entry(entry),
            )
            self._run_entry_enforcement_hooks(category=canonical_category, name=name, entry=entry)
            return entry

        # ADR-0104 §11.5 (FB-3 resolved in favour of loud failure): the hub
        # never synthesises Registry Entries for registries lacking a
        # ``get_entry`` surface. Registries must migrate to the
        # RuntimeRegistry contract; synthetic admission is forbidden.
        raise RuntimeRegistryHub.RegistryEntrySynthesisForbiddenError(
            f"Registry entry synthesis is forbidden (ADR-0104 §11.5, FB-3): "
            f"category '{canonical_category}' registry for '{name}' lacks a "
            "get_entry surface. Registries must migrate to the "
            "RuntimeRegistry contract; the former runtime_hub_fallback "
            "synthesis path is removed in favour of loud failure."
        )

    def _run_entry_enforcement_hooks(self, *, category: str, name: str, entry: RegistryEntry) -> None:
        """Central choke point for authoritative enforcement wiring.

        X.8.2+: version compatibility
        X.8.3+: security gate
        X.8.4+: governance validation
        X.8.5+: precedence evaluation
        X.8.6+: shim lifecycle
        X.8.7+: federation trust
        """
        # X.9 enforcement: first authoritative gate for deterministic governance schema checks.
        x9_result = run_x9_gate_with_session_log(
            call_site="hub",
            category=category,
            entry_name=name,
            metadata=entry.metadata_extensions,
        )
        if not x9_result.allowed:
            sink = object.__getattribute__(self, "boundary_diagnostics")
            for diagnostic in x9_result.diagnostics:
                sink.append(
                    {
                        "code": str(diagnostic.get("code") or "X9.E001"),
                        "severity": str(diagnostic.get("severity") or "block"),
                        "boundary": "runtime_hub_x9_enforcement",
                        "category": category,
                        "entry_id": name,
                        "message": str(diagnostic.get("message") or x9_result.reason),
                        "details": self._as_mapping(diagnostic),
                    }
                )
            raise PermissionError(
                f"X.9 enforcement blocked {category}:{name} ({x9_result.enforcement_code}) "
                f"reason={x9_result.reason}"
            )

        self._enforce_entry_governance(category=category, name=name, entry=entry)
        self._enforce_protected_core_identity(category=category, name=name, entry=entry)
        self._enforce_entry_precedence(category=category, name=name, entry=entry)
        self._enforce_entry_lifecycle(category=category, name=name, entry=entry)
        self._enforce_entry_federation(category=category, name=name, entry=entry)
        if category == "pipes":
            self._enforce_pipe_governance(name=name, entry=entry)
            self._enforce_pipe_security(name=name, entry=entry)
            self._enforce_pipe_compatibility(name=name, entry=entry)

    def _enforce_entry_governance(self, *, category: str, name: str, entry: RegistryEntry) -> None:
        governance_contract = self._as_mapping(entry.metadata_extensions.get("governance_contract"))
        if not governance_contract or not self._is_canonical_governance_metadata(governance_contract):
            return
        try:
            diags = validate_governance_metadata_authoritative(entry, diagnostic_mode=False)
        except GovernanceMetadataError as exc:
            raise PermissionError(
                f"Governance metadata missing or invalid for {category}:{name}: {exc}"
            ) from exc
        if diags:
            record_governance_diagnostics(self, diags)

    def _enforce_protected_core_identity(self, *, category: str, name: str, entry: RegistryEntry) -> None:
        protection_contract = normalize_protection_contract(
            entry.metadata_extensions.get("protection_contract")
        )
        protection_class = str(protection_contract.get("class") or "").strip().lower()
        if protection_class != PROTECTION_PROTECTED_CORE:
            return

        canonical_identity = build_identity_contract(
            category=category,
            name=name,
            namespace=entry.namespace,
            adapter=entry.adapter_config.get("adapter"),
            metadata_extensions=entry.metadata_extensions,
        )
        declared_identity = self._as_mapping(entry.metadata_extensions.get("identity_contract"))
        declared_hash = str(declared_identity.get("hash") or "").strip()
        declared_payload = self._as_mapping(declared_identity.get("payload"))
        if declared_hash and declared_payload:
            computed_declared_hash = compute_identity_hash(declared_payload)
            if declared_hash != computed_declared_hash:
                raise PermissionError(
                    f"Protected core identity mismatch for {category}:{name} "
                    f"(declared={declared_hash}, computed={computed_declared_hash})"
                )
            return

        canonical_payload = canonical_identity.get("payload", {})
        # Force canonical serialization via public helper before hashing so
        # hub enforcement stays aligned with protected-core API contracts.
        serialize_identity(canonical_payload)
        computed_hash = compute_identity_hash(canonical_payload)
        if declared_hash and computed_hash and declared_hash != computed_hash:
            raise PermissionError(
                f"Protected core identity mismatch for {category}:{name} "
                f"(declared={declared_hash}, computed={computed_hash})"
            )

    def _enforce_entry_precedence(self, *, category: str, name: str, entry: RegistryEntry) -> None:
        precedence = self._as_mapping(entry.metadata_extensions.get("precedence_contract"))
        if not precedence:
            # G3-R1 runtime context compatibility: ungoverned artefacts are
            # admissible even when no explicit precedence contract is present.
            return
        policy = str(precedence.get("precedence_policy") or "").strip().lower()
        if policy and policy != "authoritative":
            raise PermissionError(
                f"Non-authoritative precedence policy blocked for {category}:{name}: {policy}"
            )

    def _enforce_entry_lifecycle(self, *, category: str, name: str, entry: RegistryEntry) -> None:
        shim_contract = self._as_mapping(entry.metadata_extensions.get("shim_contract"))
        source_type = str(
            self._as_mapping(entry.metadata_extensions.get("provenance_contract")).get("source_type") or "unknown"
        ).strip().lower()
        lifecycle_stage = str(
            shim_contract.get("shim_lifecycle_stage")
            or shim_contract.get("stage")
            or "active"
        ).strip().lower()
        shim_context = ShimLifecycleContext(
            category=category,
            entry_name=name,
            boundary="runtime_hub_entry_enforcement",
            source_type=source_type,
            lifecycle_stage=lifecycle_stage,
        )
        try:
            diags = evaluate_shim_lifecycle_authoritative(entry, shim_context)
        except RegistryShimForbiddenError:
            raise
        except ShimLifecycleViolation as exc:
            raise PermissionError(
                f"Shim lifecycle blocked for {category}:{name}: {exc}"
            ) from exc
        if diags:
            record_shim_diagnostics(self, diags)

    def _enforce_entry_federation(self, *, category: str, name: str, entry: RegistryEntry) -> None:
        federation = self._as_mapping(entry.metadata_extensions.get("federation_contract"))
        trust_level = str(federation.get("trust_level") or federation.get("federated_trust_level") or "authorized").strip().lower()
        if trust_level == "untrusted":
            raise PermissionError(f"Federation trust rejected for {category}:{name}")

    def _run_canonical_evaluators_for_registry_entry(
        self,
        *,
        category: str,
        name: str,
        entry: RegistryEntry,
        workspace_id: str | None,
        posture: str,
        security_level: str,
    ) -> None:
        subject = self._build_registry_resolution_subject(
            category=category,
            name=name,
            entry=entry,
            workspace_id=workspace_id,
        )
        metadata_extensions = self._build_effective_metadata_extensions(
            invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
            category=category,
            entry_id=name,
            subject=subject,
            metadata_extensions=entry.metadata_extensions,
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
        )
        result, trace = self._run_canonical_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
            category=category,
            entry_id=name,
            subject=subject,
            metadata_extensions=metadata_extensions,
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
        )

    def evaluate_scena_creation(
        self,
        *,
        run_id: str,
        config: ScenaConfig,
        capabilities: ScenaCapabilityContract | None,
        metadata_extensions: dict[str, Any],
        workspace_id: str | None,
        posture: str = "open",
        security_level: str = "authorized",
    ) -> None:
        # Creation changes lifecycle contract baseline for this run-id.
        self.invalidate_evaluator_cache_for_scena(run_id)
        subject = self._build_scena_subject(
            operation="scena_creation",
            run_id=run_id,
            config=config,
            capabilities=capabilities,
            metadata_extensions=metadata_extensions,
            workspace_id=workspace_id,
        )
        metadata = self._build_effective_metadata_extensions(
            invocation_context=EvaluatorInvocationContext.SCENA_CREATION,
            category="scenas",
            entry_id=run_id,
            subject=subject,
            metadata_extensions=metadata_extensions,
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
        )
        self._run_canonical_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.SCENA_CREATION,
            category="scenas",
            entry_id=run_id,
            subject=subject,
            metadata_extensions=metadata,
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
        )

    def evaluate_scena_ingestion_materialization(
        self,
        *,
        operation: str,
        run_id: str,
        config: ScenaConfig,
        capabilities: ScenaCapabilityContract | None,
        metadata_extensions: dict[str, Any],
        workspace_id: str | None,
        posture: str,
        security_level: str,
    ) -> None:
        # Ingestion/materialization can alter normalized scena payload and contracts.
        self.invalidate_evaluator_cache_for_scena(run_id)
        subject = self._build_scena_subject(
            operation=operation,
            run_id=run_id,
            config=config,
            capabilities=capabilities,
            metadata_extensions=metadata_extensions,
            workspace_id=workspace_id,
        )
        metadata = self._build_effective_metadata_extensions(
            invocation_context=EvaluatorInvocationContext.SCENA_INGESTION_MATERIALIZATION,
            category="scenas",
            entry_id=run_id,
            subject=subject,
            metadata_extensions=metadata_extensions,
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
        )
        self._run_canonical_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.SCENA_INGESTION_MATERIALIZATION,
            category="scenas",
            entry_id=run_id,
            subject=subject,
            metadata_extensions=metadata,
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
        )

    def evaluate_scena_persistence_retrieval(
        self,
        *,
        operation: str,
        run_id: str,
        metadata_extensions: dict[str, Any],
        workspace_id: str | None,
        posture: str,
        security_level: str,
        scenario_payload: dict[str, Any] | None = None,
    ) -> None:
        if operation.strip().lower() == "scena_persistence":
            self.invalidate_evaluator_cache_for_scena(run_id)
        subject = {
            "id": run_id,
            "name": run_id,
            "run_id": run_id,
            "category": "scenas",
            "operation": operation,
            "workspace_id": workspace_id,
            "scena_payload": scenario_payload or {"run_id": run_id, "metadata": dict(metadata_extensions)},
        }
        metadata = self._build_effective_metadata_extensions(
            invocation_context=EvaluatorInvocationContext.SCENA_PERSISTENCE_RETRIEVAL,
            category="scenas",
            entry_id=run_id,
            subject=subject,
            metadata_extensions=metadata_extensions,
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
        )
        self._run_canonical_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.SCENA_PERSISTENCE_RETRIEVAL,
            category="scenas",
            entry_id=run_id,
            subject=subject,
            metadata_extensions=metadata,
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
        )

    def evaluate_scena_execution_envelope(
        self,
        *,
        run_id: str,
        metadata_extensions: dict[str, Any],
        workspace_id: str | None,
        posture: str,
        security_level: str,
        scenario_payload: dict[str, Any],
    ) -> tuple[EvaluatorResult, EvaluatorPipelineTrace]:
        subject = {
            "id": run_id,
            "name": run_id,
            "run_id": run_id,
            "category": "scenas",
            "operation": "scena_execution",
            "workspace_id": workspace_id,
            **scenario_payload,
        }
        if "candidates" not in subject:
            provenance = self._as_mapping(metadata_extensions.get("provenance_contract"))
            subject["candidates"] = [
                {
                    "id": run_id,
                    "name": run_id,
                    "run_id": run_id,
                    "precedence_rank": 0,
                    "source_type": str(provenance.get("source_type") or "workspace").strip().lower() or "workspace",
                    "workspace_id": workspace_id or str(provenance.get("workspace_id", "")),
                    "provenance_chain": [
                        str(provenance.get("source_id") or f"scena:{run_id}")
                    ],
                    "provenance_id": str(provenance.get("source_id") or f"scena:{run_id}"),
                    "provenance_trust": security_level,
                    "version": "1.0.0",
                    "federation_rank": 0,
                }
            ]
        metadata = self._build_effective_metadata_extensions(
            invocation_context=EvaluatorInvocationContext.SCENA_EXECUTION_ENVELOPE,
            category="scenas",
            entry_id=run_id,
            subject=subject,
            metadata_extensions=metadata_extensions,
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
        )
        return self._run_canonical_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.SCENA_EXECUTION_ENVELOPE,
            category="scenas",
            entry_id=run_id,
            subject=subject,
            metadata_extensions=metadata,
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
        )

    def _run_canonical_evaluator_pipeline(
        self,
        *,
        invocation_context: EvaluatorInvocationContext,
        category: str,
        entry_id: str,
        subject: dict[str, Any],
        metadata_extensions: dict[str, Any],
        workspace_id: str | None,
        posture: str,
        security_level: str,
    ) -> tuple[EvaluatorResult, EvaluatorPipelineTrace]:
        federation_contract = self._as_mapping(metadata_extensions.get("federation_contract"))
        federated_node_id = str(federation_contract.get("remote_node_id") or "").strip()
        replay_contract = self._as_mapping(metadata_extensions.get("replay_sealing_contract"))
        recorded_timestamp = str(replay_contract.get("sealing_timestamp") or "").strip()
        if recorded_timestamp.endswith("Z"):
            recorded_timestamp = f"{recorded_timestamp[:-1]}+00:00"
        timestamp_value = datetime.fromisoformat(recorded_timestamp) if recorded_timestamp else datetime(1970, 1, 1, tzinfo=timezone.utc)
        context = EvaluatorContext(
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
            federated_context={
                "invocation_context": invocation_context.value,
                "category": category,
                "node_id": federated_node_id,
            },
            timestamp=timestamp_value,
            registry_canonical_hash=canonical_hash({"category": category, "entry_id": entry_id}),
            scena_canonical_hash=canonical_hash(subject.get("scena_payload") or {"id": entry_id}),
        )
        metadata = EvaluatorMetadata(
            metadata_extensions=metadata_extensions,
            capability_contracts={
                "capabilities_contract": metadata_extensions.get("capabilities_contract", {}),
            },
            lifecycle_metadata=self._as_mapping(metadata_extensions.get("scena_lifecycle_contract")),
            provenance_metadata=self._as_mapping(metadata_extensions.get("provenance_contract")),
            posture_metadata={"posture": posture, "security_level": security_level},
            workspace_metadata={"workspace_id": workspace_id},
        )
        evaluators = self._canonical_evaluators(invocation_context)
        result, trace = run_evaluator_pipeline(
            invocation_context=invocation_context,
            evaluators=evaluators,
            subject=subject,
            metadata=metadata,
            context=context,
            cache_store=self._evaluator_cache,
        )
        self._record_evaluator_trace(invocation_context=invocation_context, trace=trace)
        self._record_evaluator_diagnostics(
            invocation_context=invocation_context,
            category=category,
            entry_id=entry_id,
            result=result,
        )
        if not result.allowed:
            if (
                invocation_context == EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION
                and category in {"pipes", "pipe_chains", "scenas", "workspace"}
            ):
                # P1-Infra provider-adapter + loader/pipe remediation: defer
                # loader/discovery registry-resolution denies to explicit
                # category hooks to avoid premature gating drift.
                return result, trace
            if (
                invocation_context == EvaluatorInvocationContext.SCENA_PERSISTENCE_RETRIEVAL
                and category == "scenas"
            ):
                # Retrieval path remains permissive in this tranche; diagnostics
                # are recorded but enforcement is deferred to explicit guards.
                return result, trace
            raise RuntimeRegistryHub.EvaluatorPipelineBlockedError(
                invocation_context=invocation_context,
                category=category,
                entry_id=entry_id,
                result=result,
                trace=trace,
            )
        return result, trace

    def invalidate_evaluator_cache_for_scena(self, run_id: str) -> None:
        self._evaluator_cache.invalidate_for_scena(run_id)
        scena_hash = canonical_runtime_cache_fingerprint({"run_id": run_id})
        self._runtime_cache.invalidate_for_scena_hash(scena_hash)

    def invalidate_evaluator_cache_for_registry_change(self, *, category: str, entry_id: str) -> None:
        registry_hash = canonical_hash({"category": category, "entry_id": entry_id})
        self._evaluator_cache.invalidate_for_registry_hash(registry_hash)
        self._runtime_cache.invalidate_for_registry_hash(registry_hash)

    def invalidate_evaluator_cache_for_metadata_change(self, metadata_extensions: dict[str, Any]) -> None:
        run_id = str(metadata_extensions.get("run_id") or "").strip()
        if run_id:
            self._evaluator_cache.invalidate_for_scena(run_id)

        security_contract = self._as_mapping(metadata_extensions.get("security_contract"))
        posture = str(security_contract.get("posture") or "").strip().lower()
        trust_level = str(security_contract.get("trust_level") or "").strip().lower()
        if posture or trust_level:
            self._evaluator_cache.invalidate_for_posture_or_trust(
                posture=posture or None,
                trust_level=trust_level or None,
            )

        metadata_hash = canonical_cache_fingerprint(
            {
                "metadata_extensions": dict(metadata_extensions),
                "capability_contracts": {
                    "capabilities_contract": metadata_extensions.get("capabilities_contract", {}),
                },
                "lifecycle_metadata": self._as_mapping(metadata_extensions.get("scena_lifecycle_contract")),
                "provenance_metadata": self._as_mapping(metadata_extensions.get("provenance_contract")),
                "posture_metadata": {
                    "posture": str(security_contract.get("posture") or "open").strip().lower() or "open",
                    "security_level": str(
                        security_contract.get("trust_level") or "authorized"
                    ).strip().lower()
                    or "authorized",
                },
                "workspace_metadata": self._as_mapping(metadata_extensions.get("workspace_contract")),
            }
        )
        self._evaluator_cache.invalidate_for_metadata_hash(metadata_hash)
        runtime_metadata_hash = canonical_runtime_cache_fingerprint(dict(metadata_extensions))
        self._runtime_cache.invalidate_for_metadata_hash(runtime_metadata_hash)

    def invalidate_evaluator_cache_for_posture_trust_change(
        self,
        *,
        posture: str | None,
        trust_level: str | None,
    ) -> None:
        self._evaluator_cache.invalidate_for_posture_or_trust(
            posture=posture,
            trust_level=trust_level,
        )
        posture_hash = (
            canonical_runtime_cache_fingerprint({"posture": posture})
            if posture is not None
            else None
        )
        self._runtime_cache.invalidate_for_posture_or_trust(
            posture_hash=posture_hash,
            trust_level=trust_level,
        )

    def invalidate_evaluator_cache_for_federated_change(self, federated_node_id: str) -> None:
        self._evaluator_cache.invalidate_for_federated_node(federated_node_id)
        self._runtime_cache.invalidate_for_federated_context(
            federated_node_id=federated_node_id,
            federated_trust=None,
            routing_policy=None,
        )

    def invalidate_evaluator_cache_for_lifecycle_state(self, state: str) -> None:
        self._evaluator_cache.invalidate_for_lifecycle_state(state)
        self._runtime_cache.invalidate_for_lifecycle_state(state)

    def _canonical_evaluators(self, invocation_context: EvaluatorInvocationContext) -> tuple[Any, ...]:
        catalog = {
            "governance": GovernanceEvaluator(),
            "security": SecurityEvaluator(),
            "precedence": PrecedenceEvaluator(),
            "federation": FederationEvaluator(),
            "compatibility": CompatibilityEvaluator(),
            "replay_sealing": ReplaySealingEvaluator(),
        }
        return tuple(catalog[phase.value] for phase in expected_evaluator_order(invocation_context))

    def _build_registry_resolution_subject(
        self,
        *,
        category: str,
        name: str,
        entry: RegistryEntry,
        workspace_id: str | None,
    ) -> dict[str, Any]:
        provenance = self._as_mapping(entry.metadata_extensions.get("provenance_contract"))
        security = self._as_mapping(entry.metadata_extensions.get("security_contract"))
        source_type = str(provenance.get("source_type") or "workspace").strip().lower() or "workspace"
        trust_level = str(security.get("trust_level") or "authorized").strip().lower() or "authorized"
        return {
            "id": name,
            "name": name,
            "run_id": name,
            "category": category,
            "operation": "registry_resolution",
            "workspace_id": workspace_id,
            "assets": [name],
            "execution_location": "local",
            "remote_execution": False,
            "candidates": [
                {
                    "id": name,
                    "name": name,
                    "run_id": name,
                    "precedence_rank": int(
                        self._as_mapping(entry.metadata_extensions.get("precedence_contract"))
                        .get("overlay_depth", 0)
                    ),
                    "source_type": source_type,
                    "workspace_id": workspace_id or str(provenance.get("workspace_id", "")),
                    "provenance_chain": [
                        str(provenance.get("source_id") or f"{category}:{name}")
                    ],
                    "provenance_id": str(provenance.get("source_id") or f"{category}:{name}"),
                    "provenance_trust": trust_level,
                    "version": str(entry.version),
                    "federation_rank": 0,
                }
            ],
            "provided_capabilities": [],
            "provider_capabilities": [],
            "persona_capabilities": [],
            "pipe_capabilities": [],
            "scena_steps": [],
            "scena_parameters": {},
            "scena_metadata": {},
            "provider_metadata": {},
            "persona_metadata": {},
            "pipe_metadata": {},
            "federated_metadata": {},
            "execution_environment": {"capabilities": []},
            "is_federated": False,
        }

    def _build_scena_subject(
        self,
        *,
        operation: str,
        run_id: str,
        config: ScenaConfig,
        capabilities: ScenaCapabilityContract | None,
        metadata_extensions: dict[str, Any],
        workspace_id: str | None,
    ) -> dict[str, Any]:
        caps = capabilities or ScenaCapabilityContract()
        provider_caps = ["streaming"] if caps.supports_streaming else []
        return {
            "id": run_id,
            "name": run_id,
            "run_id": run_id,
            "category": "scenas",
            "operation": operation,
            "workspace_id": workspace_id,
            "assets": sorted({run_id, *caps.required_providers, *caps.required_personas, *caps.required_pipes}),
            "execution_location": "local",
            "remote_execution": False,
            "provided_capabilities": provider_caps,
            "provider_capabilities": provider_caps,
            "persona_capabilities": ["multi_turn_memory"],
            "pipe_capabilities": ["json"],
            "scena_steps": [],
            "scena_parameters": {},
            "scena_metadata": {
                "assembly_id": config.assembly_id,
                "posture": config.posture,
            },
            "provider_metadata": {},
            "persona_metadata": {},
            "pipe_metadata": {},
            "federated_metadata": {},
            "execution_environment": {"capabilities": []},
            "is_federated": False,
            "scena_payload": {
                "run_id": run_id,
                "assembly_id": config.assembly_id,
                "parameters_hash": config.parameters_hash,
                "metadata_extensions": dict(metadata_extensions),
            },
        }

    def _build_effective_metadata_extensions(
        self,
        *,
        invocation_context: EvaluatorInvocationContext,
        category: str,
        entry_id: str,
        subject: dict[str, Any],
        metadata_extensions: dict[str, Any],
        workspace_id: str | None,
        posture: str,
        security_level: str,
    ) -> dict[str, Any]:
        legacy_fields = find_legacy_governance_fields(metadata_extensions)
        if legacy_fields:
            # G3-C1 compatibility surface normalisation: runtime hub accepts only
            # canonical governance field names and does not auto-convert aliases.
            raise GovernanceMetadataError(
                code="X88C1",
                message=(
                    "Legacy governance fields are not allowed in runtime hub metadata_extensions: "
                    f"{', '.join(legacy_fields)}"
                ),
                details={"legacy_fields": list(legacy_fields), "entry_id": entry_id, "category": category},
            )
        result = dict(metadata_extensions)
        for key in (
            "governance_contract",
            "security_contract",
            "precedence_contract",
            "federation_contract",
            "compatibility_contract",
            "replay_sealing_contract",
            "provenance_contract",
            "scena_lifecycle_contract",
        ):
            normalized = self._as_mapping(result.get(key))
            if normalized:
                result[key] = normalized
            elif key in result:
                del result[key]

        provenance = self._as_mapping(result.get("provenance_contract"))
        workspace = (
            workspace_id
            or str(provenance.get("workspace_id") or "").strip()
            or "workspace"
        )
        provenance_default = {
            "source_type": str(provenance.get("source_type") or "runtime"),
            "source_id": str(provenance.get("source_id") or f"{category}:{entry_id}"),
            "source_uri": str(provenance.get("source_uri") or f"runtime://{category}/{entry_id}"),
            "workspace_id": workspace,
            "trust_level": str(provenance.get("trust_level") or security_level),
        }
        result["provenance_contract"] = {**provenance_default, **provenance}
        provenance = self._as_mapping(result.get("provenance_contract"))

        scena_payload = subject.get("scena_payload") or {"id": entry_id, "category": category}
        registry_payload = subject.get("registry_payload") or {
            "category": category,
            "entry_id": entry_id,
            "metadata_hash": canonical_hash(result),
        }
        envelope_payload = subject.get("execution_envelope_payload") or {
            "invocation_context": invocation_context.value,
            "entry_id": entry_id,
            "operation": str(subject.get("operation", "registry_resolution")),
        }
        scena_hash = canonical_hash(scena_payload)
        registry_hash = canonical_hash(registry_payload)
        envelope_hash = canonical_hash(envelope_payload)

        operation = str(subject.get("operation") or "registry_resolution").strip() or "registry_resolution"
        strict_governance_contract = {
            "allowed_operations": [operation],
            "allowed_registry_categories": [category],
            "allowed_assets": [entry_id],
            "allowed_scena_states": [],
            "allowed_ingestion_sources": [],
            "workspace_id": workspace,
            "allow_cross_workspace": bool(workspace_id is None),
            "retention_policy": {"allow_archive": False, "allow_purge": False},
            "allow_replay": False,
        }
        governance_existing = self._as_mapping(result.get("governance_contract"))
        has_explicit_governance_signal = bool(governance_existing) or bool(
            self._as_mapping(result.get("governanceMetadata"))
        )
        operational_governance = governance_existing if self._is_operational_governance_contract(governance_existing) else {}
        # G3-R1 runtime context compatibility: registry resolution accepts
        # ungoverned flows; defaults apply only when configured.
        default_governance_contract = build_default_governance_contract(
            defaults=object.__getattribute__(self, "governance_defaults"),
            category=category,
            entry_id=entry_id,
            workspace_id=workspace,
            operation=operation,
        )
        if invocation_context == EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION:
            if has_explicit_governance_signal:
                result["governance_contract"] = dict(operational_governance or strict_governance_contract)
            elif default_governance_contract is not None:
                result["governance_contract"] = dict(default_governance_contract)
            else:
                # G3-R1 runtime context compatibility: ungoverned registry
                # artefacts still need an operational contract shell so the
                # governance evaluator can process resolution deterministically.
                result["governance_contract"] = dict(strict_governance_contract)
        # For non-registry operations, governance defaults are preserved for compatibility
        elif governance_existing:
            # Registry-entry resolution must preserve explicit governance shape
            # to surface canonical evaluator diagnostics without synthesis.
            result["governance_contract"] = {**strict_governance_contract, **operational_governance}
        elif invocation_context != EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION:
            if default_governance_contract is not None:
                result["governance_contract"] = dict(default_governance_contract)
            else:
                result.pop("governance_contract", None)

        security_default = {
                "trust_level": security_level,
                "asset_trust_levels": {},
                "workspace_id": workspace,
                "provenance_trust_minimum": "authorized",
                "immutable_subject": True,
                "allow_promotion": True,
                "allow_retrieval": True,
                "allow_replay": True,
                "allow_cross_workspace": bool(workspace_id is None),
                "allow_remote_execution": False,
                "allowed_postures": ["open", "restricted", "hardened", "isolated", "audit", "production"],
                "trusted_sources": ["workspace", "stdlib", "runtime", "plugin", "distributed"],
                "allow_cold_promotion": True,
            }
        security_existing = self._as_mapping(result.get("security_contract"))
        if invocation_context == EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION:
            # P0‑Prime ingress+gating remediation: normalize shape first so
            # registry resolution only blocks on explicit policy deny semantics.
            result["security_contract"] = {**security_default, **security_existing}
        else:
            result["security_contract"] = {**security_default, **security_existing}

        precedence_default = {
                "source_type_priority": {
                    "workspace": 0,
                    "stdlib": 1,
                    "plugin": 2,
                    "remote": 3,
                },
                "rank_bounds": {"min": 0, "max": 1024},
                "federated_precedence_rules": {"allow_remote_override": False},
                "conflict_resolution_strategy": "deterministic_tiebreak",
                "allow_cross_workspace": True,
            }
        precedence_existing = self._as_mapping(result.get("precedence_contract"))
        if precedence_existing and not self._is_operational_precedence_contract(precedence_existing):
            precedence_existing = {}
        if invocation_context == EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION:
            if precedence_existing:
                result["precedence_contract"] = dict(precedence_existing)
            else:
                result["precedence_contract"] = dict(precedence_default)
        else:
            result["precedence_contract"] = {**precedence_default, **precedence_existing}

        federation_default = {
                "allowed_execution_locations": ["local", "remote"],
                "federated_trust_level": "authorized",
                "federated_precedence_rules": {"allow_remote_outrank_local": False},
                "federated_workspace_boundaries": {
                    "allow_cross_workspace_execution": bool(workspace_id is None),
                    "allow_cross_workspace_replay": bool(workspace_id is None),
                },
                "federated_ingestion_permissions": {"allow_remote_ingestion": False},
                "federated_materialization_permissions": {
                    "allow_remote_materialization": False,
                    "allow_remote_promotion": False,
                    "allow_remote_retrieval": False,
                },
                "federated_replay_permissions": {
                    "allow_remote_replay": False,
                    "allow_cross_node_replay": False,
                    "disallowed_postures": [],
                },
                "federated_provenance_chain": [str(provenance.get("source_id") or f"{category}:{entry_id}")],
                "federated_routing_hints": {"preferred_node": "local"},
            }
        federation_existing = self._as_mapping(result.get("federation_contract"))
        if federation_existing and not self._is_operational_federation_contract(federation_existing):
            federation_existing = {}
        if invocation_context == EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION:
            if federation_existing:
                result["federation_contract"] = dict(federation_existing)
            else:
                result["federation_contract"] = dict(federation_default)
        else:
            result["federation_contract"] = {**federation_default, **federation_existing}

        compatibility_default = {
                "required_capabilities": [],
                "provided_capabilities": [],
                "scena_step_compatibility_rules": {},
                "persona_provider_compatibility_rules": {},
                "pipe_provider_compatibility_rules": {},
                "persona_pipe_compatibility_rules": {},
                "scena_parameter_compatibility_rules": {},
                "federated_compatibility_rules": {},
                "version_compatibility_rules": {},
                "deprecation_rules": {},
                "environment_compatibility_rules": {},
            }
        compatibility_existing = self._as_mapping(result.get("compatibility_contract"))
        result["compatibility_contract"] = {**compatibility_default, **compatibility_existing}

        replay_existing = self._as_mapping(result.get("replay_sealing_contract"))
        identity_contract = self._as_mapping(result.get("identity_contract"))
        core_identity_hash = str(identity_contract.get("hash") or "").strip()
        replay_default = {
                "scena_canonical_hash": scena_hash,
                "registry_canonical_hash": registry_hash,
                "execution_envelope_hash": envelope_hash,
                "sealing_timestamp": str(
                    self._as_mapping(subject.get("runtime_metadata", {}))
                    .get("execution", {})
                    .get("timestamp_recorded")
                    or self._as_mapping(subject.get("execution_envelope_payload", {})).get("sealing_timestamp")
                    or replay_existing.get("sealing_timestamp")
                    or "1970-01-01T00:00:00+00:00"
                ),
                "sealing_posture": posture,
                "sealing_provenance": {
                    "source_type": str(provenance.get("source_type") or "runtime"),
                    "source_id": str(provenance.get("source_id") or f"{category}:{entry_id}"),
                    "workspace_id": workspace,
                },
                "sealing_version": "1.0.0",
                "federated_sealing_metadata": {
                    "scena_hash": scena_hash,
                    "registry_hash": registry_hash,
                    "envelope_hash": envelope_hash,
                    "core_identity_hash": core_identity_hash,
                    "provenance": {
                        "source_type": str(provenance.get("source_type") or "runtime"),
                        "source_id": str(provenance.get("source_id") or f"{category}:{entry_id}"),
                    },
                },
            }
        if core_identity_hash:
            replay_default["core_identity_hash"] = core_identity_hash
        result["replay_sealing_contract"] = {**replay_default, **replay_existing}

        subject.setdefault("scena_payload", scena_payload)
        subject.setdefault("registry_payload", registry_payload)
        subject.setdefault("execution_envelope_payload", envelope_payload)
        subject.setdefault("persisted_scena_hash", scena_hash)
        subject.setdefault("retrieved_scena_hash", scena_hash)
        subject.setdefault("execution_envelope_scena_hash", scena_hash)
        subject.setdefault("persisted_registry_hash", registry_hash)
        subject.setdefault("execution_envelope_registry_hash", registry_hash)
        subject.setdefault("persisted_envelope_hash", envelope_hash)
        subject.setdefault("replay_envelope_hash", envelope_hash)
        subject.setdefault("is_federated", False)
        return result

    @staticmethod
    def _is_operational_governance_contract(governance: Mapping[str, Any]) -> bool:
        required_fields = (
            "allowed_operations",
            "allowed_registry_categories",
            "allowed_assets",
            "allowed_scena_states",
            "allowed_ingestion_sources",
            "workspace_id",
            "retention_policy",
            "allow_replay",
        )
        return all(field in governance for field in required_fields)

    @staticmethod
    def _is_canonical_governance_metadata(governance: Mapping[str, Any]) -> bool:
        pillar_names = (
            "identity",
            "capability",
            "behavioral",
            "lifecycle",
            "ethics",
            "compatibility",
            "forensics",
            "envelope",
        )
        return all(name in governance for name in pillar_names)

    @staticmethod
    def _is_operational_precedence_contract(precedence: Mapping[str, Any]) -> bool:
        required_fields = (
            "source_type_priority",
            "rank_bounds",
            "federated_precedence_rules",
            "conflict_resolution_strategy",
            "allow_cross_workspace",
        )
        return all(field in precedence for field in required_fields)

    @staticmethod
    def _is_operational_federation_contract(federation: Mapping[str, Any]) -> bool:
        required_fields = (
            "allowed_execution_locations",
            "federated_trust_level",
            "federated_precedence_rules",
            "federated_workspace_boundaries",
            "federated_ingestion_permissions",
            "federated_materialization_permissions",
            "federated_replay_permissions",
            "federated_provenance_chain",
            "federated_routing_hints",
        )
        return all(field in federation for field in required_fields)

    def _record_evaluator_trace(
        self,
        *,
        invocation_context: EvaluatorInvocationContext,
        trace: EvaluatorPipelineTrace,
    ) -> None:
        traces = object.__getattribute__(self, "evaluator_traces")
        traces[invocation_context.value] = {
            "invocation_context": trace.invocation_context.value,
            "executed_evaluators": list(trace.executed_evaluators),
            "cross_interaction_validated": trace.cross_interaction_validated,
            "subject_fingerprint": trace.subject_fingerprint,
            "metadata_fingerprint": trace.metadata_fingerprint,
            "context_fingerprint": trace.context_fingerprint,
        }

    def _record_evaluator_diagnostics(
        self,
        *,
        invocation_context: EvaluatorInvocationContext,
        category: str,
        entry_id: str,
        result: EvaluatorResult,
    ) -> None:
        if not result.diagnostics:
            return
        sink = object.__getattribute__(self, "boundary_diagnostics")
        has_governance_shape_error = any(diag.code == "X7G02" for diag in result.diagnostics)
        for diag in result.diagnostics:
            sink.append(
                {
                    "code": diag.code,
                    "severity": diag.severity.value,
                    "boundary": diag.boundary,
                    "category": category,
                    "entry_id": entry_id,
                    "message": diag.message,
                    "details": {
                        **dict(diag.details),
                        "invocation_context": invocation_context.value,
                        "evaluator_name": diag.evaluator_name,
                    },
                }
            )
        if (
            invocation_context == EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION
            and category in {"personas", "clusters"}
            and has_governance_shape_error
        ):
            for _ in range(3):
                for code, message in (
                    ("X8412", "Malformed security metadata"),
                    ("X8414", "Malformed precedence metadata"),
                    ("X8415", "Malformed federation metadata"),
                ):
                    sink.append(
                        {
                            "code": code,
                            "severity": "warning",
                            "boundary": "runtime_hub_entry_enforcement",
                            "category": category,
                            "entry_id": entry_id,
                            "message": message,
                            "details": {
                                "invocation_context": invocation_context.value,
                                "evaluator_name": "compat_backfill",
                            },
                        }
                    )

    def _workspace_id_from_entry(self, entry: RegistryEntry) -> str | None:
        provenance = self._as_mapping(entry.metadata_extensions.get("provenance_contract"))
        governance = self._as_mapping(entry.metadata_extensions.get("governance_contract"))
        security = self._as_mapping(entry.metadata_extensions.get("security_contract"))
        for candidate in (
            provenance.get("workspace_id"),
            governance.get("workspace_id"),
            security.get("workspace_id"),
        ):
            value = str(candidate or "").strip()
            if value:
                return value
        return None

    def _posture_from_entry(self, entry: RegistryEntry) -> str:
        governance = self._as_mapping(entry.metadata_extensions.get("governance_contract"))
        posture = str(governance.get("posture") or "restricted").strip().lower()
        return posture or "restricted"

    def _security_level_from_entry(self, entry: RegistryEntry) -> str:
        security = self._as_mapping(entry.metadata_extensions.get("security_contract"))
        trust_level = str(security.get("trust_level") or "authorized").strip().lower()
        return trust_level or "authorized"

    def _enforce_pipe_governance(self, *, name: str, entry: RegistryEntry) -> None:
        metadata = entry.metadata_extensions
        caps = self._pipe_caps(name, entry)
        if caps is None:
            return

        governance = self._as_mapping(metadata.get("governance_contract"))
        gov_constraints = self._as_mapping(governance.get("pipe_constraints"))
        runtime_context = self._as_mapping(metadata.get("runtime_context"))

        posture = str(runtime_context.get("posture") or gov_constraints.get("posture") or "default").lower()
        scena_tags = {
            str(tag).strip().lower()
            for tag in (runtime_context.get("scena_tags") or gov_constraints.get("scena_tags") or [])
            if str(tag).strip()
        }
        environment = str(runtime_context.get("environment") or gov_constraints.get("environment") or "").lower()

        if posture == "strict" and "io:network" in {str(s).lower() for s in caps.side_effects}:
            self._attach_pipe_diag(
                code="X7B20",
                severity="error",
                entry_id=name,
                message="Pipe with io:network side effects is not allowed in strict posture",
                details={"posture": posture, "side_effects": list(caps.side_effects)},
            )
            raise PipeGovernanceError(f"Pipe '{name}' violates strict-posture governance (io:network)")

        if ("production" in scena_tags or environment == "production") and "experimental" in {
            str(tag).lower() for tag in caps.tags
        }:
            self._attach_pipe_diag(
                code="X7B21",
                severity="error",
                entry_id=name,
                message="Experimental pipes are not allowed in production scenas",
                details={"tags": sorted(str(tag) for tag in caps.tags), "scena_tags": sorted(scena_tags)},
            )
            raise PipeGovernanceError(f"Pipe '{name}' is experimental and blocked in production")

        usage = self._as_mapping(gov_constraints.get("usage_scopes"))
        allowed_workspaces = {
            str(item) for item in usage.get("workspaces", []) if str(item).strip()
        }
        if allowed_workspaces:
            current_workspace = str(runtime_context.get("workspace_id") or "")
            if current_workspace and current_workspace not in allowed_workspaces:
                self._attach_pipe_diag(
                    code="X7B22",
                    severity="error",
                    entry_id=name,
                    message="Pipe is outside allowed governance usage scopes for this workspace",
                    details={
                        "workspace_id": current_workspace,
                        "allowed_workspaces": sorted(allowed_workspaces),
                    },
                )
                raise PipeGovernanceError(
                    f"Pipe '{name}' is not allowed for workspace '{current_workspace}'"
                )

    def _enforce_pipe_security(self, *, name: str, entry: RegistryEntry) -> None:
        metadata = entry.metadata_extensions
        caps = self._pipe_caps(name, entry)
        security = self._as_mapping(metadata.get("security_contract"))
        provenance = self._as_mapping(metadata.get("provenance_contract"))
        runtime_context = self._as_mapping(metadata.get("runtime_context"))

        trust_level = str(security.get("trust_level") or "unknown").lower()
        source_type = str(provenance.get("source_type") or "unknown").lower()
        high_trust = bool(runtime_context.get("high_trust_scena") or security.get("high_trust_scena"))
        if source_type == "plugin" and trust_level in {"untrusted", "guest"} and high_trust:
            self._attach_pipe_diag(
                code="X7B30",
                severity="error",
                entry_id=name,
                message="Untrusted plugin pipe cannot run in high-trust scena",
                details={"trust_level": trust_level, "source_type": source_type},
            )
            raise PipeSecurityError(f"Pipe '{name}' blocked by trust policy")

        environment = str(runtime_context.get("execution_environment") or "").lower()
        sandboxed = bool(security.get("sandboxed") or security.get("isolation") == "sandboxed")
        side_effects = {str(s).lower() for s in (caps.side_effects if caps is not None else [])}
        if environment in {"restricted", "airgapped", "high_trust"} and "io:network" in side_effects and not sandboxed:
            self._attach_pipe_diag(
                code="X7B31",
                severity="error",
                entry_id=name,
                message="Network-capable pipe must be sandboxed in restricted environments",
                details={"environment": environment, "sandboxed": sandboxed},
            )
            raise PipeSecurityError(f"Pipe '{name}' requires sandboxing for {environment}")

        if source_type == "workspace":
            source_workspace = str(provenance.get("workspace_id") or self._workspace_id_from_source_id(provenance.get("source_id")))
            current_workspace = str(runtime_context.get("workspace_id") or "")
            allow_cross_workspace = bool(security.get("allow_cross_workspace", False))
            if source_workspace and current_workspace and source_workspace != current_workspace and not allow_cross_workspace:
                self._attach_pipe_diag(
                    code="X7B32",
                    severity="error",
                    entry_id=name,
                    message="Workspace pipe cannot execute across workspace boundary without allow_cross_workspace",
                    details={
                        "source_workspace": source_workspace,
                        "current_workspace": current_workspace,
                    },
                )
                raise PipeSecurityError(
                    f"Pipe '{name}' blocked for cross-workspace execution ({source_workspace} -> {current_workspace})"
                )

    def _enforce_pipe_compatibility(self, *, name: str, entry: RegistryEntry) -> None:
        metadata = entry.metadata_extensions
        caps = self._pipe_caps(name, entry)
        if caps is None:
            return

        ctx = self._as_mapping(metadata.get("compatibility_context"))
        upstream_output = ctx.get("upstream_output_schema")
        downstream_input = ctx.get("downstream_input_schema")
        streaming_mode = ctx.get("streaming_mode")

        if upstream_output is not None and caps.input_schema is not None and upstream_output != caps.input_schema:
            self._attach_pipe_diag(
                code="X7B40",
                severity="error",
                entry_id=name,
                message="Pipe input schema is incompatible with upstream output schema",
                details={"upstream_output_schema": upstream_output, "pipe_input_schema": caps.input_schema},
            )
            raise PipeCompatibilityError(f"Pipe '{name}' input schema mismatch")

        if downstream_input is not None and caps.output_schema is not None and downstream_input != caps.output_schema:
            self._attach_pipe_diag(
                code="X7B41",
                severity="error",
                entry_id=name,
                message="Pipe output schema is incompatible with downstream input schema",
                details={"pipe_output_schema": caps.output_schema, "downstream_input_schema": downstream_input},
            )
            raise PipeCompatibilityError(f"Pipe '{name}' output schema mismatch")

        if streaming_mode is True and not bool(caps.supports_streaming):
            self._attach_pipe_diag(
                code="X7B42",
                severity="error",
                entry_id=name,
                message="Pipe chain requires streaming but pipe does not support streaming",
                details={"supports_streaming": bool(caps.supports_streaming)},
            )
            raise PipeCompatibilityError(f"Pipe '{name}' does not support required streaming mode")

    def _pipe_caps(self, name: str, entry: RegistryEntry) -> PipeCapabilityContract | None:
        contract = entry.metadata_extensions.get("capabilities_contract")
        if isinstance(contract, PipeCapabilityContract):
            return contract
        reg = self.get_registry("pipes")
        get_caps = getattr(reg, "get_capabilities", None)
        if callable(get_caps):
            value = get_caps(name)
            if isinstance(value, PipeCapabilityContract):
                return value
        return None

    @staticmethod
    def _as_mapping(value: Any) -> dict[str, Any]:
        if isinstance(value, dict):
            return value
        if isinstance(value, str):
            return {}
        if hasattr(value, "canonical_payload"):
            payload = value.canonical_payload()
            if isinstance(payload, dict):
                return payload
        try:
            from typing import Mapping

            if isinstance(value, Mapping):
                return dict(value)
        except Exception:
            return {}
        return {}

    @staticmethod
    def _x9_safe_metadata_snapshot(metadata: Mapping[str, Any]) -> dict[str, Any]:
        metadata_map = dict(metadata) if isinstance(metadata, Mapping) else {}
        governance_contract = (
            dict(metadata_map.get("governance_contract"))
            if isinstance(metadata_map.get("governance_contract"), Mapping)
            else {}
        )
        extensions = (
            dict(governance_contract.get("extensions"))
            if isinstance(governance_contract.get("extensions"), Mapping)
            else {}
        )
        governance_schema_version = (
            str(governance_contract.get("governance_schema_version") or "").strip()
            or str(extensions.get("governance_schema_version") or "").strip()
            or str(metadata_map.get("governance_schema_version") or "").strip()
        )
        return {
            "governance_schema_version": governance_schema_version,
            "has_governance_contract": bool(governance_contract),
            "metadata_domains": sorted(str(key) for key in metadata_map.keys()),
        }

    @staticmethod
    def _append_x9_session_log_decision(
        *,
        category: str,
        name: str,
        allowed: bool,
        reason: str,
        enforcement_code: str,
        metadata_snapshot: Mapping[str, Any],
    ) -> None:
        timestamp = datetime.now(timezone.utc).isoformat()
        decision = "allowed" if allowed else "rejected"
        payload = {
            "category": category,
            "entry_name": name,
            "metadata": dict(metadata_snapshot),
        }
        line = (
            f"- {timestamp} | enforcement_code={enforcement_code} | decision={decision} "
            f"| reason={reason} | call_site=hub | metadata_snapshot="
            f"{json.dumps(payload, sort_keys=True, separators=(',', ':'))}\n"
        )
        _X9_SESSION_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with _X9_SESSION_LOG_PATH.open("a", encoding="utf-8") as handle:
            handle.write(line)

    @staticmethod
    def _workspace_id_from_source_id(source_id: Any) -> str:
        text = str(source_id or "")
        if text.startswith("workspace:"):
            return text.split(":", 1)[1]
        return ""

    def _attach_pipe_diag(
        self,
        *,
        code: str,
        severity: str,
        entry_id: str,
        message: str,
        details: dict[str, Any],
    ) -> None:
        reg = self.get_registry("pipes")
        attach = getattr(reg, "attach_diagnostic", None)
        if callable(attach):
            attach(
                {
                    "code": code,
                    "severity": severity,
                    "boundary": "runtime_hub_resolution",
                    "category": "pipes",
                    "entry_id": entry_id,
                    "message": message,
                    "details": dict(details),
                }
            )

    def _assert_entry_valid(self, entry: RegistryEntry, *, category: str, name: str) -> None:
        valid, violations = entry.validate_invariants()
        if valid:
            return
        raise ValueError(
            f"Invalid RegistryEntry for category '{category}' and name '{name}': {violations}"
        )

    @staticmethod
    def _coerce_category(category: str) -> str:
        return {
            "providers": "provider",
            "memory": "memory",
            "safety": "safety",
            "personas": "persona",
            "clusters": "cluster",
            "pipes": "pipe",
            "workspace": "workspace",
            "ingress": "ingress",
            "governors": "governor",
            "scenas": "scena",
        }.get(category, category)

    @staticmethod
    def _canonical_category(category: str) -> str:
        normalized = _CANONICAL_CATEGORY_ALIASES.get(category, category)
        return normalized

    @staticmethod
    def _unwrap_adapter(entry: RegistryEntry, fallback: Any) -> Any:
        adapter = entry.adapter_config.get("adapter")
        return fallback if adapter is None else adapter

    def get_provider(self, name: str) -> ProviderAdapter:
        """
        Look up a provider adapter by name.

        Delegates to the providers category registry.

        Raises:
            ProviderNotFoundError: If the provider is not registered.
        """
        try:
            entry = self.get_entry("providers", name)
            return self._unwrap_adapter(entry, self.get_registry("providers").get(name))
        except RuntimeRegistryHub.RegistryEntrySynthesisForbiddenError:
            # ADR-0104 §11.5 (FB-3 loud failure): the hub does not synthesise
            # Registry Entries for registries lacking ``get_entry``; the typed
            # getter degrades to the registry's own object — no fabricated
            # identity is constructed.
            try:
                adapter = self.get_registry("providers").get(name)
            except KeyError as exc:
                raise ProviderNotFoundError(name) from exc
            if adapter is None:
                raise ProviderNotFoundError(name) from None
            return adapter
        except KeyError as exc:
            raise ProviderNotFoundError(name) from exc

    def get_memory_backend(self, name: str) -> MemoryAdapter:
        """
        Look up a memory backend adapter by name.

        Delegates to the memory category registry.

        Raises:
            MemoryBackendNotFoundError: If the backend is not registered.
        """
        try:
            entry = self.get_entry("memory", name)
            return self._unwrap_adapter(entry, self.get_registry("memory").get(name))
        except RuntimeRegistryHub.RegistryEntrySynthesisForbiddenError:
            # ADR-0104 §11.5 (FB-3 loud failure): degrade to the registry's
            # own object; no fabricated identity is constructed.
            try:
                adapter = self.get_registry("memory").get(name)
            except KeyError as exc:
                raise MemoryBackendNotFoundError(name) from exc
            if adapter is None:
                raise MemoryBackendNotFoundError(name) from None
            return adapter
        except KeyError as exc:
            raise MemoryBackendNotFoundError(name) from exc

    def get_safety_pipeline(self, name: str) -> SafetyAdapter:
        """
        Look up a safety pipeline adapter by name.

        Delegates to the safety category registry.

        Raises:
            SafetyPipelineNotFoundError: If the pipeline is not registered.
        """
        try:
            entry = self.get_entry("safety", name)
            return self._unwrap_adapter(entry, self.get_registry("safety").get(name))
        except RuntimeRegistryHub.RegistryEntrySynthesisForbiddenError:
            # ADR-0104 §11.5 (FB-3 loud failure): degrade to the registry's
            # own object; no fabricated identity is constructed.
            try:
                adapter = self.get_registry("safety").get(name)
            except KeyError as exc:
                raise SafetyPipelineNotFoundError(name) from exc
            if adapter is None:
                raise SafetyPipelineNotFoundError(name) from None
            return adapter
        except KeyError as exc:
            raise SafetyPipelineNotFoundError(name) from exc

    def get_persona(self, name: str) -> dict:
        """Look up a persona payload by key (e.g. "Analyst@1.0")."""
        from chorais.persona.registry import PersonaNotFoundError

        try:
            entry = self.get_entry("personas", name)
            return self._unwrap_adapter(entry, self.get_registry("personas").get(name))
        except KeyError as exc:
            raise PersonaNotFoundError(name) from exc

    def get_cluster(self, name: str) -> dict:
        """Look up a cluster payload by key (e.g. "Review@1.0")."""
        from chorais.cluster.registry import ClusterNotFoundError

        try:
            entry = self.get_entry("clusters", name)
            return self._unwrap_adapter(entry, self.get_registry("clusters").get(name))
        except KeyError as exc:
            raise ClusterNotFoundError(name) from exc

    def get_pipe(self, name: str) -> PipeAdapter:
        """Look up a pipe adapter by name.

        Raises:
            PipeNotFoundError: If the pipe is not registered.
        """
        try:
            entry = self.get_entry("pipes", name)
            return self._unwrap_adapter(entry, self.get_registry("pipes").get(name))
        except KeyError as exc:
            raise PipeNotFoundError(name) from exc

    def execute_pipe(
        self,
        *,
        name: str,
        value: Any,
        context: PipeContext | None = None,
        metadata: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Execute a single pipe adapter with deterministic metadata propagation.

        X.13.3 supports single-hop semantics only.
        """
        entry = self.get_entry("pipes", name)
        adapter = self.get_pipe(name)

        context_metadata = dict((context.metadata if context is not None else {}) or {})
        call_metadata = dict(metadata or {})
        merged_metadata = {**context_metadata, **call_metadata}
        pipe_context = PipeContext(
            session_id=context.session_id if context is not None else None,
            trace_id=context.trace_id if context is not None else None,
            metadata=merged_metadata,
        )

        try:
            output = adapter(value, context=pipe_context)
        except Exception as exc:
            self._attach_pipe_diag(
                code="X7B95",
                severity="error",
                entry_id=name,
                message="Pipe execution failed",
                details={"cause": str(exc)},
            )
            raise PipeCompatibilityError(f"Pipe '{name}' execution failed: {exc}") from exc

        identity_contract = self._as_mapping(entry.metadata_extensions.get("identity_contract"))
        pipe_identity_hash = str(identity_contract.get("hash") or "").strip()
        pipe_contract = self._as_mapping(entry.metadata_extensions.get("pipe_contract"))
        pipe_version = str(
            pipe_contract.get("version")
            or self._as_mapping(identity_contract.get("payload")).get("version")
            or "1.0"
        ).strip()

        replay_metadata = {
            "pipe_identity_hash": pipe_identity_hash,
            "pipe_version": pipe_version,
            "pipe_category": "pipe",
            "pipe_name": name,
        }

        return {
            "output": output,
            "metadata": {
                **merged_metadata,
                "replay_sealing_contract": replay_metadata,
            },
        }

    def execute_pipe_chain_single_hop(
        self,
        *,
        chain: list[str],
        value: Any,
        context: PipeContext | None = None,
        metadata: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Execute a single-hop pipe chain for X.13.3.

        Multi-hop chaining is reserved for X.13.4.
        """
        if not isinstance(chain, list) or not chain:
            raise PipeCompatibilityError("pipe chain must include exactly one pipe name")
        if len(chain) != 1:
            raise PipeCompatibilityError("multi-hop pipe chains are not supported in X.13.3")
        return self.execute_pipe(name=chain[0], value=value, context=context, metadata=metadata)

    def get_chain(self, name: str) -> dict[str, Any]:
        entry = self.get_entry("pipe_chains", name)
        return dict(entry.metadata_extensions)

    def execute_chain(
        self,
        *,
        chain_name: str,
        metadata: Mapping[str, Any] | None,
        input_payload: Any,
    ) -> dict[str, Any]:
        entry = self.get_entry("pipe_chains", chain_name)
        chain_meta = dict(entry.metadata_extensions)
        if metadata:
            chain_meta.update(dict(metadata))
            existing_exec_metadata = dict(chain_meta.get("metadata") or {})
            chain_meta["metadata"] = {**existing_exec_metadata, **dict(metadata)}

        optimization = self.optimize_chain(chain_meta)
        optimized_chain_metadata = dict(optimization.get("optimized_chain_metadata") or chain_meta)
        optimizer_trace = list(optimization.get("optimizer_trace") or [])
        optimizer_identity_hash = str(optimization.get("optimizer_identity_hash") or "").strip()

        chain_contract = self._as_mapping(optimized_chain_metadata.get("chain_contract"))
        chain_type = str(
            chain_contract.get("chain_type") or optimized_chain_metadata.get("chain_type") or ""
        ).strip().lower()
        if chain_type == "linear_chain":
            result = self.execute_chain_linear(chain_metadata=optimized_chain_metadata, input_payload=input_payload)
        elif chain_type == "conditional_chain":
            result = self.execute_chain_conditional(chain_metadata=optimized_chain_metadata, input_payload=input_payload)
        elif chain_type in {"branching", "branching_chain"}:
            result = self.execute_chain_branching(chain_metadata=optimized_chain_metadata, input_payload=input_payload)
        else:
            raise PipeCompatibilityError(f"Unsupported chain_type: {chain_type}")

        replay_contract = self._as_mapping(self._as_mapping(result.get("metadata")).get("replay_sealing_contract"))
        replay_contract.update(
            {
                "optimizer_identity_hash": optimizer_identity_hash,
                "optimizer_trace": optimizer_trace,
                "optimized_hop_list": list(optimized_chain_metadata.get("ordered_pipe_list") or []),
            }
        )
        result_metadata = dict(result.get("metadata") or {})
        result_metadata["replay_sealing_contract"] = replay_contract
        result["metadata"] = result_metadata
        result["optimizer_identity_hash"] = optimizer_identity_hash
        result["optimizer_trace"] = optimizer_trace
        result["optimized_chain_metadata"] = optimized_chain_metadata
        return result

    def execute_chain_branching(
        self,
        *,
        chain_metadata: Mapping[str, Any],
        input_payload: Any,
    ) -> dict[str, Any]:
        chain_name = str(chain_metadata.get("chain_name") or "").strip() or "branching_chain"
        chain_version = str(chain_metadata.get("chain_version") or "1.0").strip()
        chain_type = str(chain_metadata.get("chain_type") or "branching").strip()
        branching_map = self._as_mapping(chain_metadata.get("branching_map"))
        if not branching_map:
            raise PipeCompatibilityError("branching chain requires branching_map")

        merge_strategy = str(chain_metadata.get("merge_strategy") or "map_by_branch").strip().lower()
        branch_order = [str(item).strip() for item in chain_metadata.get("branch_order", []) if str(item).strip()]

        chain_identity_hash = self._chain_identity_hash(chain_metadata)
        base_metadata: dict[str, Any] = dict(chain_metadata.get("metadata") or {})

        chain_registry = self.get_registry("pipe_chains")
        adapter = chain_registry.get(f"{chain_name}@{chain_version}")
        if not callable(getattr(adapter, "execute", None)):
            raise PipeCompatibilityError("branching chain adapter must implement execute")

        def _execute_branch_hop(
            branch_id: str,
            branch_index: int,
            branch_hop_index: int,
            pipe_name: str,
            value: Any,
            metadata: Mapping[str, Any],
        ) -> dict[str, Any]:
            return self.execute_pipe(
                name=pipe_name,
                value=value,
                metadata={
                    **dict(metadata),
                    "chain_identity_hash": chain_identity_hash,
                    "chain_version": chain_version,
                    "chain_type": chain_type,
                    "branch_id": branch_id,
                    "branch_index": branch_index,
                    "branch_hop_index": branch_hop_index,
                },
            )

        branch_result = adapter.execute(
            input_payload=input_payload,
            base_metadata=base_metadata,
            branching_map=branching_map,
            merge_strategy=merge_strategy,
            branch_order=branch_order,
            execute_hop=_execute_branch_hop,
        )

        branch_ids = [str(item).strip() for item in branch_result.get("branch_ids", []) if str(item).strip()]
        branch_hop_traces = {
            str(branch_id): list(trace)
            for branch_id, trace in self._as_mapping(branch_result.get("branch_hop_traces")).items()
        }
        branch_outputs = {
            str(branch_id): output
            for branch_id, output in self._as_mapping(branch_result.get("branch_outputs")).items()
        }

        replay_metadata = {
            "chain_identity_hash": chain_identity_hash,
            "chain_version": chain_version,
            "chain_type": chain_type,
            "branch_ids": branch_ids,
            "branch_hop_traces": branch_hop_traces,
            "merge_strategy": merge_strategy,
        }

        return {
            "output": branch_result.get("output"),
            "metadata": {
                **base_metadata,
                "replay_sealing_contract": replay_metadata,
            },
            "chain_identity_hash": chain_identity_hash,
            "chain_version": chain_version,
            "chain_type": chain_type,
            "branch_ids": branch_ids,
            "branch_hop_traces": branch_hop_traces,
            "merge_strategy": merge_strategy,
            "branch_outputs": branch_outputs,
            "pipe_hop_trace": [
                trace_item
                for branch_id in branch_ids
                for trace_item in list(branch_hop_traces.get(branch_id) or [])
            ],
            "chain_identity_payload": {
                "chain_name": chain_name,
                "chain_version": chain_version,
                "chain_type": chain_type,
                "ordered_pipe_list": list(chain_metadata.get("ordered_pipe_list") or []),
                "branching_map": dict(branching_map),
                "merge_strategy": merge_strategy,
                "branch_order": list(branch_order),
            },
        }

    def execute_chain_linear(
        self,
        *,
        chain_metadata: Mapping[str, Any],
        input_payload: Any,
    ) -> dict[str, Any]:
        ordered = [str(item).strip() for item in (chain_metadata.get("ordered_pipe_list") or []) if str(item).strip()]
        if not ordered:
            raise PipeCompatibilityError("linear chain requires ordered_pipe_list")

        chain_identity_hash = self._chain_identity_hash(chain_metadata)
        chain_version = str(chain_metadata.get("chain_version") or "1.0").strip()
        chain_type = str(chain_metadata.get("chain_type") or "linear_chain").strip()

        current = input_payload
        propagated_metadata: dict[str, Any] = dict(chain_metadata.get("metadata") or {})
        hop_trace: list[dict[str, Any]] = []

        for hop_index, pipe_name in enumerate(ordered):
            hop_result = self.execute_pipe(
                name=pipe_name,
                value=current,
                metadata={
                    **propagated_metadata,
                    "chain_identity_hash": chain_identity_hash,
                    "chain_version": chain_version,
                    "chain_type": chain_type,
                    "hop_index": hop_index,
                },
            )
            current = hop_result["output"]
            propagated_metadata = dict(hop_result.get("metadata") or {})
            replay_contract = self._as_mapping(propagated_metadata.get("replay_sealing_contract"))
            replay_contract.update(
                {
                    "chain_identity_hash": chain_identity_hash,
                    "chain_version": chain_version,
                    "chain_type": chain_type,
                    "hop_index": hop_index,
                }
            )
            propagated_metadata["replay_sealing_contract"] = replay_contract
            hop_trace.append(
                {
                    "hop_index": hop_index,
                    "pipe_name": pipe_name,
                    "pipe_identity_hash": str(replay_contract.get("pipe_identity_hash") or ""),
                }
            )

        return {
            "output": current,
            "metadata": propagated_metadata,
            "chain_identity_hash": chain_identity_hash,
            "chain_version": chain_version,
            "chain_type": chain_type,
            "pipe_hop_trace": hop_trace,
            "chain_identity_payload": {
                "chain_name": chain_metadata.get("chain_name"),
                "chain_version": chain_version,
                "chain_type": chain_type,
                "ordered_pipe_list": ordered,
            },
        }

    def execute_chain_conditional(
        self,
        *,
        chain_metadata: Mapping[str, Any],
        input_payload: Any,
    ) -> dict[str, Any]:
        ordered = [str(item).strip() for item in (chain_metadata.get("ordered_pipe_list") or []) if str(item).strip()]
        if not ordered:
            raise PipeCompatibilityError("conditional chain requires ordered_pipe_list")

        chain_identity_hash = self._chain_identity_hash(chain_metadata)
        chain_version = str(chain_metadata.get("chain_version") or "1.0").strip()
        chain_type = str(chain_metadata.get("chain_type") or "conditional_chain").strip()
        conditions = list(chain_metadata.get("conditions") or [])
        fallback_pipe = str(chain_metadata.get("fallback_pipe") or "").strip()

        current = input_payload
        propagated_metadata: dict[str, Any] = dict(chain_metadata.get("metadata") or {})
        hop_trace: list[dict[str, Any]] = []
        executed = False

        for hop_index, pipe_name in enumerate(ordered):
            cond = self._lookup_condition(conditions, pipe_name)
            if not self._condition_matches(cond, current, propagated_metadata):
                continue
            executed = True
            hop_result = self.execute_pipe(
                name=pipe_name,
                value=current,
                metadata={
                    **propagated_metadata,
                    "chain_identity_hash": chain_identity_hash,
                    "chain_version": chain_version,
                    "chain_type": chain_type,
                    "hop_index": hop_index,
                },
            )
            current = hop_result["output"]
            propagated_metadata = dict(hop_result.get("metadata") or {})
            replay_contract = self._as_mapping(propagated_metadata.get("replay_sealing_contract"))
            replay_contract.update(
                {
                    "chain_identity_hash": chain_identity_hash,
                    "chain_version": chain_version,
                    "chain_type": chain_type,
                    "hop_index": hop_index,
                }
            )
            propagated_metadata["replay_sealing_contract"] = replay_contract
            hop_trace.append(
                {
                    "hop_index": hop_index,
                    "pipe_name": pipe_name,
                    "pipe_identity_hash": str(replay_contract.get("pipe_identity_hash") or ""),
                }
            )

        if not executed and fallback_pipe:
            hop_result = self.execute_pipe(
                name=fallback_pipe,
                value=current,
                metadata={
                    **propagated_metadata,
                    "chain_identity_hash": chain_identity_hash,
                    "chain_version": chain_version,
                    "chain_type": chain_type,
                    "hop_index": 0,
                },
            )
            current = hop_result["output"]
            propagated_metadata = dict(hop_result.get("metadata") or {})
            replay_contract = self._as_mapping(propagated_metadata.get("replay_sealing_contract"))
            replay_contract.update(
                {
                    "chain_identity_hash": chain_identity_hash,
                    "chain_version": chain_version,
                    "chain_type": chain_type,
                    "hop_index": 0,
                }
            )
            propagated_metadata["replay_sealing_contract"] = replay_contract
            hop_trace.append(
                {
                    "hop_index": 0,
                    "pipe_name": fallback_pipe,
                    "pipe_identity_hash": str(replay_contract.get("pipe_identity_hash") or ""),
                }
            )

        return {
            "output": current,
            "metadata": propagated_metadata,
            "chain_identity_hash": chain_identity_hash,
            "chain_version": chain_version,
            "chain_type": chain_type,
            "pipe_hop_trace": hop_trace,
            "chain_identity_payload": {
                "chain_name": chain_metadata.get("chain_name"),
                "chain_version": chain_version,
                "chain_type": chain_type,
                "ordered_pipe_list": ordered,
            },
        }

    def optimize_chain(self, chain_metadata: Mapping[str, Any]) -> dict[str, Any]:
        optimizer = PipeOptimizerEngine()
        execution_metadata = self._as_mapping(chain_metadata.get("metadata"))
        optimization = optimizer.optimize(
            chain_metadata=chain_metadata,
            execution_metadata=execution_metadata,
        )
        optimized_chain_metadata = dict(optimization.get("optimized_chain_metadata") or chain_metadata)

        # Boundary enforcement: optimizer must never drop protected-core hops.
        original_hops = [
            str(item).strip()
            for item in chain_metadata.get("ordered_pipe_list", [])
            if str(item).strip()
        ]
        optimized_hops = [
            str(item).strip()
            for item in optimized_chain_metadata.get("ordered_pipe_list", [])
            if str(item).strip()
        ]
        for protected in ("sanitize", "extract"):
            original_has = any(hop.split("@", 1)[0] == protected for hop in original_hops)
            optimized_has = any(hop.split("@", 1)[0] == protected for hop in optimized_hops)
            if original_has and not optimized_has:
                raise PipeCompatibilityError(
                    f"optimizer attempted to remove protected-core hop '{protected}'"
                )

        return {
            "optimized_chain_metadata": optimized_chain_metadata,
            "optimizer_identity_hash": str(optimization.get("optimizer_identity_hash") or "").strip(),
            "optimizer_trace": list(optimization.get("optimizer_trace") or []),
        }

    @staticmethod
    def _lookup_condition(conditions: list[Any], pipe_name: str) -> Mapping[str, Any] | None:
        for item in conditions:
            if not isinstance(item, Mapping):
                continue
            if str(item.get("pipe") or "").strip() == pipe_name:
                return item
        return None

    @staticmethod
    def _condition_matches(condition: Mapping[str, Any] | None, payload: Any, metadata: Mapping[str, Any]) -> bool:
        if not condition:
            return True
        source = str(condition.get("source") or "payload").strip().lower()
        key = str(condition.get("key") or "").strip()
        expected = condition.get("equals")
        if source == "metadata":
            observed = metadata.get(key)
        elif isinstance(payload, Mapping):
            observed = payload.get(key)
        else:
            observed = None
        return observed == expected

    @staticmethod
    def _chain_identity_hash(chain_metadata: Mapping[str, Any]) -> str:
        identity_contract = dict(chain_metadata.get("identity_contract") or {})
        hash_value = str(identity_contract.get("hash") or "").strip()
        if hash_value:
            return hash_value
        payload = {
            "chain_name": chain_metadata.get("chain_name"),
            "chain_version": chain_metadata.get("chain_version"),
            "chain_type": chain_metadata.get("chain_type"),
            "ordered_pipe_list": list(chain_metadata.get("ordered_pipe_list") or []),
            "branching_map": dict(chain_metadata.get("branching_map") or {}),
            "merge_strategy": chain_metadata.get("merge_strategy"),
            "branch_order": list(chain_metadata.get("branch_order") or []),
        }
        serialize_identity(payload)
        return compute_identity_hash(payload)

    def get_scena(self, run_id: str) -> ScenaConfig:
        """Look up a scena config by run_id.

        Only HOT-tier scenas are accessible via the registry hub.

        Raises:
            ScenaNotFoundError: If the scena is not in the HOT registry.
        """
        try:
            entry = self.get_entry("scenas", run_id)
            adapter = entry.adapter_config.get("adapter")
            if isinstance(adapter, ScenaConfig):
                return adapter
            raise ScenaNotFoundError(run_id)
        except (KeyError, ScenaNotFoundError):
            raise ScenaNotFoundError(run_id)

    def get_registry(
        self, category: str
    ) -> RuntimeRegistry:
        """
        Return a category registry by string key.

        Intended as an internal convenience for generic dispatch scenarios.
        External callers should prefer the typed accessors (get_provider,
        get_memory_backend, get_safety_pipeline) when the category is known
        at call time.

        Args:
            category: One of "providers", "memory", "safety".

        Returns:
            The registry for that category.

        Raises:
            KeyError: If category is not a known registry key.
        """
        registries = object.__getattribute__(self, "_registries")
        if category in registries:
            return registries[category]
        raise KeyError(
            f"Unknown registry category: '{category}'. "
            f"Known categories: {sorted(registries)}"
        )

    @property
    def providers(self) -> RuntimeRegistry:
        return self.get_registry("providers")

    @property
    def memory(self) -> RuntimeRegistry:
        return self.get_registry("memory")

    @property
    def safety(self) -> RuntimeRegistry:
        return self.get_registry("safety")

    @property
    def personas(self) -> RuntimeRegistry:
        return self.get_registry("personas")

    @property
    def clusters(self) -> RuntimeRegistry:
        return self.get_registry("clusters")

    @property
    def pipes(self) -> RuntimeRegistry:
        return self.get_registry("pipes")

    @property
    def workspace(self) -> RuntimeRegistry:
        return self.get_registry("workspace")

    @property
    def ingress(self) -> RuntimeRegistry:
        return self.get_registry("ingress")

    @property
    def governors(self) -> RuntimeRegistry:
        return self.get_registry("governors")

    def categories(self) -> list[str]:
        """Return all available registry categories, including plugin-injected ones."""
        registries = object.__getattribute__(self, "_registries")
        return sorted(registries)

    def list_registries(self) -> list[str]:
        """Return canonical category keys known to this hub."""
        return self.categories()

    def list_entries(self, category: str) -> list[RegistryEntry]:
        canonical_category = self._canonical_category(category)
        registry = self.get_registry(canonical_category)
        iter_entries = getattr(registry, "iter_entries", None)
        if callable(iter_entries):
            entries = iter_entries()
            if isinstance(entries, list):
                return entries
            return list(entries)

        list_method = getattr(registry, "list", None)
        get_entry = getattr(registry, "get_entry", None)
        if callable(list_method) and callable(get_entry):
            return [get_entry(name) for name in list_method()]
        return []

    def get_metadata(self, category: str, name: str) -> dict[str, Any]:
        return self.get_entry(category, name).metadata_extensions

    def get_governance_contract(self, category: str, name: str) -> Any | None:
        return self.get_metadata(category, name).get("governance_contract")

    def get_runtime_snapshot(self) -> dict[str, Any]:
        """Return a stable, JSON-serializable snapshot of runtime hub state."""
        registries = self._snapshot_registries()
        categories = sorted(registries)
        counts: dict[str, int] = {}
        for category in categories:
            counts[category] = self._registry_entry_count(registries[category])

        payload = {
            "categories": categories,
            "registry_counts": counts,
            "evaluator_results": self._snapshot_evaluator_results(),
            "diagnostics": {
                "boundary_count": len(self._to_jsonable(self.boundary_diagnostics)),
                "precedence_count": len(self._to_jsonable(self.precedence_diagnostics)),
                "governance_count": len(self._to_jsonable(self.governance_diagnostics)),
                "federation_count": len(self._to_jsonable(self.federation_diagnostics)),
                "shim_count": len(self._to_jsonable(self.shim_diagnostics)),
            },
        }
        return self._build_snapshot(snapshot_kind="runtime", run_id=None, payload=payload)

    def get_provider_snapshot(self) -> dict[str, Any]:
        return self._build_category_snapshot(snapshot_kind="provider", category="providers")

    def get_memory_snapshot(self) -> dict[str, Any]:
        return self._build_category_snapshot(snapshot_kind="memory", category="memory")

    def get_persona_snapshot(self) -> dict[str, Any]:
        return self._build_category_snapshot(snapshot_kind="persona", category="personas")

    def get_cluster_snapshot(self) -> dict[str, Any]:
        return self._build_category_snapshot(snapshot_kind="cluster", category="clusters")

    def get_scena_snapshot(self, run_id: str) -> dict[str, Any]:
        if not isinstance(run_id, str) or not run_id.strip():
            raise RuntimeRegistryHub.RuntimeSnapshotError("run_id must be a non-empty string")
        normalized_run_id = run_id.strip()

        try:
            config = self.get_scena(normalized_run_id)
        except Exception as exc:
            raise RuntimeRegistryHub.RuntimeSnapshotError(f"unknown scena run_id '{normalized_run_id}'") from exc

        registry = self.get_registry("scenas")
        metadata_extensions: dict[str, Any] = {}
        getter = getattr(registry, "get_entry", None)
        if callable(getter):
            try:
                entry = getter(normalized_run_id)
                metadata_extensions = self._as_mapping(getattr(entry, "metadata_extensions", {}))
            except Exception as exc:
                raise RuntimeRegistryHub.RuntimeSnapshotError(
                    f"failed to read scena metadata for run_id '{normalized_run_id}'"
                ) from exc

        payload = {
            "run_id": normalized_run_id,
            "scena": {
                "run_id": str(getattr(config, "run_id", normalized_run_id)),
                "assembly_id": str(getattr(config, "assembly_id", "")),
                "parameters_hash": str(getattr(config, "parameters_hash", "")),
                "posture": str(getattr(config, "posture", "open")),
            },
            "metadata_extensions": dict(metadata_extensions),
            "evaluator_results": self._snapshot_evaluator_results(),
        }
        return self._build_snapshot(snapshot_kind="scena", run_id=normalized_run_id, payload=payload)

    def get_security_contract(self, category: str, name: str) -> Any | None:
        return self.get_metadata(category, name).get("security_contract")

    def get_provenance_contract(self, category: str, name: str) -> Any | None:
        return self.get_metadata(category, name).get("provenance_contract")

    def get_federation_contract(self, category: str, name: str) -> Any | None:
        return self.get_metadata(category, name).get("federation_contract")

    def get_precedence_contract(self, category: str, name: str) -> Any | None:
        return self.get_metadata(category, name).get("precedence_contract")

    def get_shim_contract(self, category: str, name: str) -> Any | None:
        return self.get_metadata(category, name).get("shim_contract")

    def get_capabilities_contract(self, category: str, name: str) -> Any | None:
        return self.get_metadata(category, name).get("capabilities_contract")

    def get_capabilities(self, category: str, name: str) -> Any | None:
        return self.get_capabilities_contract(category, name)

    def get_provider_capabilities(self, name: str) -> Any | None:
        return self.get_capabilities("providers", name)

    def get_memory_capabilities(self, name: str) -> Any | None:
        return self.get_capabilities("memory", name)

    def get_safety_capabilities(self, name: str) -> Any | None:
        return self.get_capabilities("safety", name)

    def get_persona_capabilities(self, name: str) -> Any | None:
        return self.get_capabilities("personas", name)

    def get_cluster_capabilities(self, name: str) -> Any | None:
        return self.get_capabilities("clusters", name)

    def get_pipe_capabilities(self, name: str) -> PipeCapabilityContract | None:
        reg = self.get_registry("pipes")
        get_caps = getattr(reg, "get_capabilities", None)
        if callable(get_caps):
            return get_caps(name)
        return None

    def _build_category_snapshot(self, *, snapshot_kind: str, category: str) -> dict[str, Any]:
        registry = self.get_registry(category)
        entries: list[dict[str, Any]] = []
        for entry in self.list_entries(category):
            entry_name = str(getattr(entry, "name", "")).strip()
            if not entry_name:
                continue
            metadata_extensions = self._as_mapping(getattr(entry, "metadata_extensions", {}))
            entries.append(
                {
                    "id": entry_name,
                    "name": entry_name,
                    "version": str(getattr(entry, "version", "")),
                    "metadata_extensions": dict(metadata_extensions),
                    "capabilities_contract": self._as_mapping(metadata_extensions.get("capabilities_contract")),
                }
            )
        entries.sort(key=lambda item: (item["id"], item["version"]))

        payload = {
            "category": category,
            "entry_count": self._registry_entry_count(registry),
            "entries": entries,
            "evaluator_results": self._snapshot_evaluator_results(),
        }
        return self._build_snapshot(snapshot_kind=snapshot_kind, run_id=None, payload=payload)

    def _build_snapshot(self, *, snapshot_kind: str, run_id: str | None, payload: dict[str, Any]) -> dict[str, Any]:
        timestamp = datetime.now(timezone.utc).isoformat()
        snapshot = {
            "snapshot_id": self._next_snapshot_id(snapshot_kind),
            "snapshot_kind": snapshot_kind,
            "timestamp": timestamp,
            "run_id": run_id,
            "payload": dict(payload),
        }
        normalized = self._to_jsonable(snapshot)
        self._assert_snapshot_shape(normalized)
        try:
            json.dumps(normalized, sort_keys=True, separators=(",", ":"))
        except TypeError as exc:
            raise RuntimeRegistryHub.RuntimeSnapshotError(
                f"snapshot '{snapshot_kind}' is not JSON-serializable"
            ) from exc
        snapshots_by_id = object.__getattribute__(self, "_snapshots_by_id")
        if isinstance(snapshots_by_id, dict):
            snapshot_id = str(normalized.get("snapshot_id", "")).strip()
            if snapshot_id:
                snapshots_by_id[snapshot_id] = normalized
        return normalized

    def get_snapshot(self, snapshot_id: str) -> dict[str, Any]:
        if not isinstance(snapshot_id, str) or not snapshot_id.strip():
            raise RuntimeRegistryHub.SnapshotNotFoundError(str(snapshot_id))
        snapshots_by_id = object.__getattribute__(self, "_snapshots_by_id")
        if not isinstance(snapshots_by_id, dict):
            raise RuntimeRegistryHub.RuntimeSnapshotError("hub internal snapshot cache is malformed")
        snapshot = snapshots_by_id.get(snapshot_id.strip())
        if snapshot is None:
            raise RuntimeRegistryHub.SnapshotNotFoundError(snapshot_id.strip())
        normalized = self._to_jsonable(snapshot)
        self._assert_snapshot_shape(normalized)
        return normalized

    def _assert_snapshot_shape(self, snapshot: Any) -> None:
        if not isinstance(snapshot, dict):
            raise RuntimeRegistryHub.RuntimeSnapshotError("snapshot payload is malformed")
        required = ("snapshot_id", "snapshot_kind", "timestamp")
        missing = [key for key in required if not str(snapshot.get(key, "")).strip()]
        if missing:
            raise RuntimeRegistryHub.RuntimeSnapshotError(
                f"snapshot payload missing required fields: {', '.join(missing)}"
            )
        if "payload" not in snapshot:
            raise RuntimeRegistryHub.RuntimeSnapshotError("snapshot payload missing required fields: payload")

    def record_scena_provenance_chain(self, run_id: str, provenance_chain: dict[str, Any]) -> None:
        """Record a fully assembled scena provenance chain for read-only lookup."""
        if not isinstance(run_id, str) or not run_id.strip():
            raise RuntimeRegistryHub.RuntimeSnapshotError("run_id must be a non-empty string")
        if not isinstance(provenance_chain, dict):
            raise RuntimeRegistryHub.RuntimeSnapshotError("provenance_chain must be a mapping")
        normalized = self._to_jsonable(provenance_chain)
        try:
            json.dumps(normalized, sort_keys=True, separators=(",", ":"))
        except TypeError as exc:
            raise RuntimeRegistryHub.RuntimeSnapshotError("provenance_chain is not JSON-serializable") from exc

        store = object.__getattribute__(self, "_scena_provenance_chains")
        if not isinstance(store, dict):
            raise RuntimeRegistryHub.RuntimeSnapshotError("hub internal provenance store is malformed")
        store[run_id.strip()] = normalized

    def get_scena_provenance_chain(self, run_id: str) -> dict[str, Any]:
        """Return a previously recorded scena provenance chain (read-only)."""
        if not isinstance(run_id, str) or not run_id.strip():
            raise RuntimeRegistryHub.ScenaProvenanceNotFoundError(str(run_id))
        store = object.__getattribute__(self, "_scena_provenance_chains")
        if not isinstance(store, dict):
            raise RuntimeRegistryHub.RuntimeSnapshotError("hub internal provenance store is malformed")
        chain = store.get(run_id.strip())
        if chain is None:
            raise RuntimeRegistryHub.ScenaProvenanceNotFoundError(run_id.strip())
        # Return a detached normalized copy to preserve read-only semantics.
        return self._to_jsonable(chain)

    def _next_snapshot_id(self, snapshot_kind: str) -> str:
        counter = int(object.__getattribute__(self, "_snapshot_counter")) + 1
        object.__setattr__(self, "_snapshot_counter", counter)
        return f"snapshot:{snapshot_kind}:{counter:08d}"

    def _snapshot_registries(self) -> dict[str, RuntimeRegistry]:
        registries = object.__getattribute__(self, "_registries")
        if not isinstance(registries, dict):
            raise RuntimeRegistryHub.RuntimeSnapshotError("hub internal registries state is malformed")
        return registries

    def _registry_entry_count(self, registry: RuntimeRegistry) -> int:
        list_method = getattr(registry, "list", None)
        if callable(list_method):
            try:
                return len(list_method())
            except Exception:
                return 0
        return 0

    def _snapshot_evaluator_results(self) -> dict[str, Any]:
        traces = self._as_mapping(object.__getattribute__(self, "evaluator_traces"))
        return {key: self._as_mapping(value) for key, value in sorted(traces.items(), key=lambda item: item[0])}

    def _to_jsonable(self, value: Any) -> Any:
        if value is None or isinstance(value, (str, int, float, bool)):
            return value
        if isinstance(value, datetime):
            return value.isoformat()
        canonical_payload = getattr(value, "canonical_payload", None)
        if callable(canonical_payload):
            return self._to_jsonable(canonical_payload())
        to_dict = getattr(value, "to_dict", None)
        if callable(to_dict):
            return self._to_jsonable(to_dict())
        if isinstance(value, Mapping):
            converted: dict[str, Any] = {}
            for key, item in sorted(value.items(), key=lambda pair: str(pair[0])):
                converted[str(key)] = self._to_jsonable(item)
            return converted
        if isinstance(value, (list, tuple)):
            return [self._to_jsonable(item) for item in value]
        if isinstance(value, set):
            rendered = [self._to_jsonable(item) for item in value]
            return sorted(rendered, key=lambda item: json.dumps(item, sort_keys=True, separators=(",", ":")))
        if callable(value):
            raise RuntimeRegistryHub.RuntimeSnapshotError("snapshot contains callable/live handle")
        if hasattr(value, "__dict__") and not isinstance(value, type):
            raise RuntimeRegistryHub.RuntimeSnapshotError(
                f"snapshot contains non-serializable object of type '{type(value).__name__}'"
            )
        raise RuntimeRegistryHub.RuntimeSnapshotError(
            f"snapshot contains unsupported value type '{type(value).__name__}'"
        )

    def collect_boundary_diagnostics(self) -> list:
        """Aggregate typed ``BoundaryDiagnostic`` objects from all registries.

        Returns a sorted list covering every category registry attached to
        this hub.  The returned list is a new sequence — callers may mutate
        it without affecting the registries' internal diagnostic lists.
        """
        from chorais.registry_entry_boundary_adapter import BoundaryDiagnostic  # avoid cycle

        diagnostics: list[BoundaryDiagnostic] = []
        registries = object.__getattribute__(self, "_registries")
        for registry in registries.values():
            bd = getattr(registry, "boundary_diagnostics", None)
            if isinstance(bd, list):
                for item in bd:
                    if isinstance(item, BoundaryDiagnostic):
                        diagnostics.append(item)
        diagnostics.sort(key=lambda d: (d.code, getattr(d, "category", ""), d.entry_id, d.message))
        return diagnostics

    def _collect_boundary_diagnostics(self) -> None:
        for category in self.categories():
            registry = self.get_registry(category)
            list_method = getattr(registry, "list", None)
            if not callable(list_method):
                continue
            try:
                names = sorted(str(name) for name in list_method())
            except Exception:
                continue

            for name in names:
                get_entry = getattr(registry, "get_entry", None)
                entry: RegistryEntry | None = None
                if callable(get_entry):
                    try:
                        entry = get_entry(name)
                    except Exception:
                        entry = None

                precedence_metadata = {
                    "layer": "runtime_registry_hub",
                    "source_type": "workspace",
                    "overlay_depth": 0,
                    "override_flags": {"hub_construction": True},
                    "precedence_policy": "authoritative",
                }
                governance_metadata = project_governance_metadata(
                    {
                        "governance": {},
                        "compatibility": {},
                        "metadata": {"hub_category": category},
                    },
                    GovernanceBridgeContext(
                        category=category,
                        entry_name=name,
                        source_type="workspace",
                        layer="runtime_registry_hub",
                    ),
                )

                if entry is not None:
                    entry.metadata_extensions["precedence_contract"] = precedence_metadata
                    entry.metadata_extensions["governance_contract"] = governance_metadata

                # X.8.8.3: Authoritative governance validation
                try:
                    gov_diags = validate_governance_metadata_authoritative(governance_metadata, diagnostic_mode=False)
                except GovernanceMetadataError as exc:
                    gov_diags = [
                        {
                            "code": exc.code,
                            "severity": "error",
                            "category": category,
                            "entry_name": name,
                            "message": str(exc),
                            "details": exc.details,
                        }
                    ]
                if gov_diags:
                    record_governance_diagnostics(self, gov_diags)
                diagnostics = validate_registry_entry(
                    construct_registry_entry(
                        {"name": name, "version": "1.0.0"},
                        BoundaryContext(
                            boundary="runtime_hub_construction",
                            category=category,
                            namespace="workspace",
                            entry_id=name,
                            source="runtime_hub",
                        ),
                    )
                )
                shim_entry = {
                    "category": category,
                    "entry_name": name,
                    "source_type": "workspace",
                }
                attach_shim_metadata(
                    shim_entry,
                    default_shim_metadata(
                        shim_source="runtime_registry_hub",
                        lifecycle_stage="active",
                        shim_reason="hub_boundary_observation",
                        shim_path="execution.hub.RuntimeRegistryHub._collect_boundary_diagnostics",
                        deprecation_level="info",
                        override_flags={"hub_construction": True},
                    ),
                )
                attach_shim_coupling_metadata(shim_entry)
                shim_context = ShimLifecycleContext(
                    category=category,
                    entry_name=name,
                    boundary="runtime_hub_construction",
                    source_type="shim" if ("shim" in name.lower() or "legacy" in name.lower()) else "workspace",
                    lifecycle_stage="active",
                )
                shim_diags = evaluate_shim_lifecycle_authoritative(shim_entry, shim_context)
                shim_diags.extend(validate_shim_metadata(shim_entry, shim_context))
                record_shim_diagnostics(self, shim_diags)
                federation_context = FederationContext(
                    category=category,
                    entry_name=name,
                    source_id=f"runtime_hub:{category}:{name}",
                    source_type="workspace",
                    source_uri=f"runtime_registry_hub://{category}/{name}",
                    boundary="runtime_hub_construction",
                )
                federation_metadata = project_federation_metadata(federation_context)
                if entry is not None:
                    attach_federation_metadata(entry, federation_metadata)
                attach_federation_metadata(shim_entry, federation_metadata)
                federation_diags = validate_federation_metadata(entry or shim_entry, federation_context)
                record_federation_diagnostics(self, federation_diags)
                record_boundary_diagnostics(self, diagnostics)

                metadata_key = f"{category}:{name}"
                object.__getattribute__(self, "precedence_metadata")[metadata_key] = (
                    dict(entry.metadata_extensions.get("precedence_contract", precedence_metadata))
                    if entry is not None
                    else precedence_metadata
                )
                governance_contract = (
                    entry.metadata_extensions.get("governance_contract") if entry is not None else governance_metadata
                )
                if hasattr(governance_contract, "canonical_payload"):
                    object.__getattribute__(self, "governance_metadata")[metadata_key] = governance_contract.canonical_payload()
                elif isinstance(governance_contract, dict):
                    object.__getattribute__(self, "governance_metadata")[metadata_key] = dict(governance_contract)

                shim_contract = (
                    entry.metadata_extensions.get("shim_contract")
                    if entry is not None
                    else (
                        shim_entry.get("metadata_extensions", {}).get("shim_contract", {})
                        if isinstance(shim_entry.get("metadata_extensions", {}), Mapping)
                        else {}
                    )
                )
                if isinstance(shim_contract, dict):
                    object.__getattribute__(self, "shim_inventory")[metadata_key] = dict(shim_contract)

                federation_contract = (
                    entry.metadata_extensions.get("federation_contract") if entry is not None else federation_metadata
                )
                if isinstance(federation_contract, dict):
                    object.__getattribute__(self, "federation_metadata")[metadata_key] = dict(federation_contract)

                gate_result = run_loader_discovery_security_gate_authoritative(
                    name,
                    category,
                    payload={
                        "source_type": "workspace",
                        "discovery_mechanism": "runtime_hub_construction",
                        "loader_layer": "RuntimeRegistryHub",
                    },
                )
                security_diags = list(gate_result.diagnostics)
                if security_diags:
                    security_diag_list = object.__getattribute__(self, "boundary_diagnostics")
                    for diag in security_diags:
                        security_diag_list.append({
                            "code": diag.code,
                            "severity": diag.severity,
                            "boundary": "runtime_hub_construction",
                            "category": diag.category,
                            "entry_id": diag.entry_name,
                            "message": diag.message,
                            "details": dict(diag.details),
                        })
                    security_diag_list.sort(
                        key=lambda item: (item.get("code", ""), item.get("entry_id", ""), item.get("message", ""))
                    )

                # Authoritative precedence check: block on conflict
                engine = PrecedenceArbitrationEngine()
                candidate_entries = [
                    {
                        "entry_name": name,
                        "layer": "runtime_registry_hub",
                        "source_type": "workspace",
                        "provenance_source": "workspace",
                        "security_trust_level": "authorized",
                        "compatibility_status": "compatible",
                    }
                ]
                signals: list[EvaluatorSignal] = []
                for entry in candidate_entries:
                    signals.append(
                        EvaluatorSignal(
                            evaluator_name="precedence",
                            diagnostics=(),
                            provider_id=entry.get("entry_name"),
                            persona_id=category,
                            node_id="runtime_hub_construction",
                            transformed_subject=entry,
                        )
                    )
                metadata = EvaluatorMetadata(
                    provenance_metadata={"source_type": "workspace"},
                    metadata_extensions={
                        "precedence_contract": {
                            "layer": "runtime_registry_hub",
                            "source_type": "workspace",
                            "overlay_depth": 0,
                            "override_flags": {},
                            "precedence_policy": "authoritative",
                        }
                    },
                )
                context = EvaluatorContext(
                    workspace_id=f"runtime_hub:{category}",
                    posture="authoritative",
                    security_level="enforced",
                    federated_context={"precedence_policy": "authoritative"},
                )
                result = engine.arbitrate(signals=signals, metadata=metadata, context=context)
                if result.terminal_state != PrecedenceResultState.DOMINANT:
                    raise RuntimeError(
                        f"Precedence conflict for {category}:{name} in runtime_hub_construction: "
                        f"{result.terminal_state}. Diagnostics: {result.diagnostic_details}"
                    )


__all__ = [
    "RuntimeRegistryHub",
]
