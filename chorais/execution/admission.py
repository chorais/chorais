"""
RegistryExtensionLoader and RuntimeRegistryHubBuilder — auto-load extension
points for RuntimeRegistryHub.

Supports two wiring modes:
1. Static (manual): callers register adapters directly via the fluent builder.
2. Auto-admission: entry points declared under the ``chorus.*`` groups are
   scanned at build time and loaded into the corresponding category registry.

Entry point group conventions::

    [options.entry_points]
    chorus.providers =
        openai@1.0.0 = mypackage.providers:OpenAIProviderAdapter
    chorus.memory =
        vector@1.0.0 = mypackage.memory:VectorMemoryBackend
    chorus.safety =
        content_filter@1.0.0 = mypackage.safety:ContentFilterPipeline

The entry-point name MUST encode ``Name@Version`` (A-1 three-source version
 carrier, ADR-0151): the name-declared version is cross-validated exactly
against the supplying distribution's ``EntryPoint.dist.version``; any
missing or inconsistent version fails closed.

Each entry point value must resolve to either:
- A zero-argument callable (class or factory function) → called to produce the
  adapter instance.
- An already-constructed adapter instance (module-level singleton) → used as-is.

Mixed wiring is supported: static registrations always take precedence over
auto-admitted ones with the same name.

Isolation guarantee: a single broken entry point does not abort the scan.
Errors are collected in ``RegistryExtensionLoader.load_errors``.
"""

from __future__ import annotations

from importlib import import_module
from importlib.metadata import entry_points
from typing import Any, Literal, Mapping

from chorais.registry_errors import RegistryIdentityVersionError

from chorais.governance_metadata_family import (
    CANONICAL_GOVERNANCE_SCHEMA_VERSION,
    ensure_canonical_governance_metadata,
    find_legacy_governance_fields,
)
from chorais.execution.governance_metadata_bridge import GovernanceBridgeContext, project_governance_metadata
from chorais.cluster.registry import ClusterCapabilities, ClusterRegistry
from chorais.execution.runtime_registry import RegistryProvider, RuntimeRegistry, assert_runtime_registry
from chorais.memory.adapter import MemoryAdapter
from chorais.memory.registry import MemoryCapabilities, MemoryRegistry
from chorais.persona.registry import PersonaCapabilities, PersonaRegistry
from chorais.providers.adapter import ProviderAdapter
from chorais.providers.registry import ProviderCapabilities, ProviderRegistry
from chorais.safety.adapter import SafetyAdapter
from chorais.safety.registry import SafetyCapabilities, SafetyRegistry
from chorais.execution.hub import RuntimeRegistryHub
from chorais.pipes.adapter import PipeAdapter
from chorais.pipes.chains.adapters import BranchingChainAdapter, ConditionalChainAdapter, LinearChainAdapter
from chorais.pipes.chains.registry import PipeChainCapabilityContract, PipeChainRegistry
from chorais.pipes.optimizer import compute_optimizer_identity_hash
from chorais.pipes.registry import PipeCapabilityContract, PipeRegistry
from chorais.workspace.registry import WorkspaceRegistry, WorkspaceStoredAdapter
from chorais.scena.registry import (
    ScenaCapabilityContract,
    ScenaConfig,
    ScenaRegistry,
)
from chorais.scena.ingestion import (
    GovernanceContext,
    create_scena as create_runtime_scena,
    ingest_scena_payload,
)
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    construct_registry_entry,
    attach_boundary_metadata,
    record_boundary_diagnostics,
    run_admission_security_gate_authoritative,
    validate_registry_entry,
)
from chorais.execution.evaluators.contract import EvaluatorContext, EvaluatorMetadata
from chorais.execution.precedence_engine import EvaluatorSignal, PrecedenceArbitrationEngine, PrecedenceResultState
from chorais.execution.shim_lifecycle_bridge import (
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
from chorais.execution.admission_runtime import run_admission_gate_with_decision_log
from chorais.core_identity import (
    build_identity_contract,
    compute_identity_hash,
    normalize_protection_contract,
    protection_class_for_entry,
    split_name_and_version,
)
from chorais.runtime.surface_fence import UnsupportedRuntimeSurfaceError


def _authoritative_precedence_metadata(
    *,
    layer: str,
    source_type: str,
    overlay_depth: int,
    override_flags: dict[str, bool] | None = None,
) -> dict[str, Any]:
    return {
        "layer": layer,
        "source_type": source_type,
        "overlay_depth": overlay_depth,
        "override_flags": dict(override_flags or {}),
        "precedence_policy": "authoritative",
    }


def _resolve_entry_point_identity_version(ep: Any, *, subject: str) -> str:
    """A-1 three-source version carrier (D9 as interpreted by
    AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §3).

    1. The entry-point **name** encodes ``Name@Version`` (e.g. ``probe@0.1.0``)
       — the explicit, authoritative version-bearing declaration (§3.1).
    2. The supplying distribution's ``EntryPoint.dist.version`` is
       independently obtained and cross-validated (§3.2).
    3. Manifest agreement is enforced where the plugin manifest is admitted
       (CS-P2 loader / ``admit_plugin`` identity), against the version
       recorded here (§3.3).

    Any missing, empty or inconsistent version fails closed with
    :class:`RegistryIdentityVersionError`. No default version, no normalisation
    (``1.0`` is never silently widened to ``1.0.0``), no identity aliasing,
    no substitution of distribution metadata for an absent declaration.
    """
    raw_name = str(getattr(ep, "name", "") or "").strip()
    try:
        _base, name_version = split_name_and_version(raw_name)
    except RegistryIdentityVersionError as exc:
        raise RegistryIdentityVersionError(
            f"{subject} entry point '{raw_name}' declares no version; "
            "entry-point admission requires a Name@Version name-encoded "
            "version declaration (fail-closed versioning, ADR-0151; "
            "A-1 three-source version carrier)"
        ) from exc
    dist = getattr(ep, "dist", None)
    dist_version = str(getattr(dist, "version", "") or "").strip() if dist is not None else ""
    if not dist_version:
        raise RegistryIdentityVersionError(
            f"entry point '{raw_name}' carries no supplying distribution "
            "version; distribution metadata (EntryPoint.dist.version) must "
            "cross-validate the name-declared version (fail-closed "
            "versioning, ADR-0151; A-1 three-source version carrier)"
        )
    if dist_version != name_version:
        raise RegistryIdentityVersionError(
            f"entry point '{raw_name}' declares inconsistent versions: "
            f"name-carried={name_version!r} distribution={dist_version!r}; "
            "versions match exactly (fail-closed versioning, ADR-0151; "
            "A-1 three-source version carrier)"
        )
    return name_version


# ---------------------------------------------------------------------------
# I-11 local-development loader policy (bounded provider-loader extension)
# ---------------------------------------------------------------------------

# AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01 §4/§7/§9: a
# minimal policy input for explicitly authorised local-development provider
# candidates. This is NOT a new trust model, registry category or governance
# mechanism — it selects the existing shadow-compatible loading posture
# (pipes-category precedent) for candidates that satisfy every LD-1..LD-8
# condition, and leaves the strict pathway byte-unchanged for everyone else.
_LOCAL_DEVELOPMENT_PLUGIN_REQUIRED_FIELDS = ("distribution", "version", "basis", "environment")

# An entry point carrying any authoritative envelope evidence (signature or
# provenance attributes) always routes to the existing strict pathway:
# authorisation never downgrades signature evidence (I11-05/I11-13 posture).
_LOCAL_DEVELOPMENT_ENVELOPE_ATTRS = (
    "signature_status",
    "signature_authority",
    "signature_revoked",
    "signature_expired",
    "provenance_chain",
)


def _normalise_local_development_plugin_policy(
    policy: Mapping[str, Mapping[str, Any]] | None,
) -> dict[str, dict[str, str]]:
    """Normalise the I-11 local-development plugin policy input.

    Each record explicitly registers a local-development plugin (LD-1) by
    entry-point name with exact distribution identity (LD-2), environment
    scope (LD-4) and authorisation basis (LD-5). Malformed records fail
    closed loudly at loader construction. An absent policy selects the
    existing strict provider loading posture unchanged (Addendum I-11
    I11-25/I11-26).
    """
    if policy is None:
        return {}
    normalised: dict[str, dict[str, str]] = {}
    for raw_name, raw_record in policy.items():
        name = str(raw_name or "").strip()
        if not name:
            raise ValueError(
                "local-development plugin policy entries require a non-empty "
                "entry-point name (I-11 loader policy)"
            )
        if not isinstance(raw_record, Mapping):
            raise ValueError(
                f"local-development plugin policy record '{name}' must be a "
                "mapping (I-11 loader policy)"
            )
        record: dict[str, str] = {}
        for field in _LOCAL_DEVELOPMENT_PLUGIN_REQUIRED_FIELDS:
            value = str(raw_record.get(field, "") or "").strip()
            if not value:
                raise ValueError(
                    f"local-development plugin policy record '{name}' requires "
                    f"a non-empty '{field}' (LD-1/LD-2/LD-4/LD-5, "
                    "AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01 §4)"
                )
            record[field] = value
        normalised[name] = record
    return normalised


def _classify_local_development_provider_candidate(
    *, ep: Any, category: str, policy: Mapping[str, Mapping[str, str]]
) -> tuple[bool, str]:
    """I-11 origin classification for a provider candidate (ruling §3/§6.2).

    Eligibility requires every applicable LD-1..LD-8 condition to hold:
    explicit policy registration with exact-match distribution identity, and
    no pre-existing authoritative envelope evidence on the entry point.
    """
    name = str(getattr(ep, "name", "") or "")
    record = policy.get(name)
    if record is None:
        return False, "no local-development policy registration for this entry point (LD-1)"
    if category != "providers":
        return False, "local-development loader policy applies only to the providers category (ruling §7)"
    dist = getattr(ep, "dist", None)
    dist_name = str(getattr(dist, "name", "") or "").strip() if dist is not None else ""
    dist_version = str(getattr(dist, "version", "") or "").strip() if dist is not None else ""
    if not dist_name or not dist_version:
        return False, "supplying distribution identity unavailable (LD-2)"
    if dist_name != record["distribution"]:
        return False, "distribution identity does not match the local-development registration (LD-2)"
    if dist_version != record["version"]:
        return False, "distribution version does not match the local-development registration (LD-2)"
    for attr in _LOCAL_DEVELOPMENT_ENVELOPE_ATTRS:
        if hasattr(ep, attr):
            return False, "entry point carries authoritative envelope evidence; strict pathway applies"
    return True, "explicitly authorised local-development candidate"


# ---------------------------------------------------------------------------
# Error type
# ---------------------------------------------------------------------------


class RegistryAdmissionError(Exception):
    """Raised when a single entry point fails to load or instantiate.

    Does **not** abort the scan — collected in
    ``RegistryExtensionLoader.load_errors``.
    """

    def __init__(self, entry_point: str, category: str, cause: Exception) -> None:
        super().__init__(
            f"Failed to load '{category}' adapter from entry point '{entry_point}': {cause}"
        )
        self.entry_point = entry_point
        self.category = category
        self.cause = cause


# ---------------------------------------------------------------------------
# Admission ingestion-boundary seam
# ---------------------------------------------------------------------------


class AdmissionIngestionBoundary:
    """Shared ingestion-boundary seam for the admission loaders.

    Encapsulates the duplicated
    security-gate → admission-gate → construct → attach → validate → record
    sequence previously inlined in ``RegistryExtensionLoader._load_entry_point``
    and ``RegistryCategoryLoader.ingest_entry_points``. Caller differences
    (payloads, contexts, shim/federation metadata, admission-diagnostic
    detail level) are supplied as explicit parameters; the seam never
    branches on caller identity. Boundary labels and diagnostic dict shapes
    are byte-identical to the pre-seam implementations.
    """

    def __init__(self, host: Any) -> None:
        self._host = host

    # ------------------------------------------------------------------
    # Internal recording helpers
    # ------------------------------------------------------------------

    def _append_boundary_diagnostic(self, diagnostic: dict[str, Any]) -> None:
        self._host._boundary_diagnostics.append(diagnostic)
        self._host._boundary_diagnostics.sort(
            key=lambda item: (
                item.get("code", ""),
                item.get("entry_id", ""),
                item.get("message", ""),
            )
        )

    def _record_load_error(self, *, entry_point: str, category: str, reason: str) -> None:
        self._host._load_errors.append(
            RegistryAdmissionError(
                entry_point=entry_point,
                category=category,
                cause=RuntimeError(reason),
            )
        )

    # ------------------------------------------------------------------
    # Gate phase
    # ------------------------------------------------------------------

    def run_security_gate(
        self,
        *,
        entry_id: str,
        payload: dict[str, Any],
        provenance: dict[str, str],
        entry_point_value: str,
        boundary: str,
        category: str,
    ) -> Any:
        """Run the authoritative admission security gate.

        On rejection, records the X8419 boundary diagnostic and the load
        error, byte-identical to the pre-seam implementation. The caller is
        responsible for not proceeding when ``gate_result.accepted`` is
        False.
        """
        gate_result = run_admission_security_gate_authoritative(
            entry_id=entry_id,
            payload=payload,
            provenance=provenance,
        )
        if not gate_result.accepted:
            self._append_boundary_diagnostic(
                {
                    "code": "X8419",
                    "severity": "error",
                    "boundary": boundary,
                    "category": category,
                    "entry_id": entry_id,
                    "message": gate_result.rejection_reason or "authoritative loader security gate rejected entry",
                    "details": {
                        "warnings": list(gate_result.warnings),
                        "entry_point": entry_point_value,
                        "security_metadata": dict(gate_result.security_metadata),
                    },
                }
            )
            self._record_load_error(
                entry_point=entry_id,
                category=category,
                reason=gate_result.rejection_reason
                or "authoritative loader security gate rejected entry",
            )
        return gate_result

    def run_admission_gate(
        self,
        *,
        call_site: str,
        category: str,
        entry_name: str,
        metadata: dict[str, Any],
        extra_context: dict[str, str],
        boundary: str,
        load_error_category: str,
        elevate_primary_admission_diagnostic: bool,
    ) -> bool:
        """Run the admission gate with decision log.

        On rejection, records the admission boundary diagnostic and the load
        error. ``elevate_primary_admission_diagnostic`` selects whether the
        first admission diagnostic is elevated into the boundary message and
        mirrored under ``details["admission_diagnostic"]``; the two shapes
        are preserved byte-identically from the pre-seam implementations.
        """
        admission_result = run_admission_gate_with_decision_log(
            call_site=call_site,
            category=category,
            entry_name=entry_name,
            metadata=metadata,
            extra_context=extra_context,
        )
        if admission_result.allowed:
            return True
        if elevate_primary_admission_diagnostic:
            primary = (
                dict(admission_result.diagnostics[0])
                if admission_result.diagnostics and isinstance(admission_result.diagnostics[0], Mapping)
                else {}
            )
            message = str(primary.get("message") or admission_result.reason)
            details: dict[str, Any] = {
                "admission_diagnostic": primary,
                "admission_diagnostics": list(admission_result.diagnostics),
            }
        else:
            message = admission_result.reason
            details = {"admission_diagnostics": list(admission_result.diagnostics)}
        self._append_boundary_diagnostic(
            {
                "code": admission_result.enforcement_code,
                "severity": "error",
                "boundary": boundary,
                "category": category,
                "entry_id": entry_name,
                "message": message,
                "details": details,
            }
        )
        self._record_load_error(
            entry_point=entry_name,
            category=load_error_category,
            reason=admission_result.reason,
        )
        return False

    # ------------------------------------------------------------------
    # Construct + attach phase
    # ------------------------------------------------------------------

    def construct_and_attach(
        self,
        *,
        payload: dict[str, Any],
        context: BoundaryContext,
        shim_metadata: Any,
        federation_context: FederationContext,
        boundary_metadata_context: BoundaryContext | None = None,
    ) -> Any:
        """Construct the registry entry and attach boundary/shim/federation metadata."""
        entry = construct_registry_entry(payload, context)
        if boundary_metadata_context is not None:
            entry = attach_boundary_metadata(entry, boundary_metadata_context)
        attach_shim_metadata(entry, shim_metadata)
        attach_shim_coupling_metadata(entry)
        attach_federation_metadata(entry, project_federation_metadata(federation_context))
        return entry

    # ------------------------------------------------------------------
    # Validate + record phase
    # ------------------------------------------------------------------

    def validate_and_record(
        self,
        *,
        entry: Any,
        category: str,
        entry_name: str,
        entry_point_value: str,
        boundary: str,
        federation_context: FederationContext,
        run_entry_security_gate: bool = False,
    ) -> list[Any]:
        """Validate the entry, record boundary/shim/federation diagnostics.

        ``run_entry_security_gate`` enables the post-validation authoritative
        security gate whose rejection appends a ``security.gate_rejected``
        diagnostic before recording — byte-identical to the pre-seam
        implementation.
        """
        diagnostics = validate_registry_entry(entry)
        if "governanceMetadata" in entry.metadata_extensions:
            explicit_governance_metadata = _extract_explicit_governance_metadata(
                {"governanceMetadata": entry.metadata_extensions.get("governanceMetadata")}
            )
            if explicit_governance_metadata is not None:
                # G3-T2 governance schema version convergence: keep schema
                # version only inside canonical governanceMetadata.
                entry.metadata_extensions["governanceMetadata"] = explicit_governance_metadata
        if run_entry_security_gate:
            auth_gate_result = run_admission_security_gate_authoritative(
                entry_id=entry_name,
                payload={"entry_point": str(entry_point_value), "category": category},
                provenance={"source": "entry_point"},
            )
            if not auth_gate_result.accepted and diagnostics:
                diagnostics.append(
                    type(diagnostics[0])(
                        code="security.gate_rejected",
                        severity="error",
                        boundary=boundary,
                        category=category,
                        entry_id=entry_name,
                        message=auth_gate_result.rejection_reason or "security gate rejected",
                        details={"warnings": list(auth_gate_result.warnings)},
                    )
                )
        record_boundary_diagnostics(self._host, diagnostics)

        shim_context = ShimLifecycleContext(
            category=category,
            entry_name=entry_name,
            boundary=boundary,
            source_type="shim",
            lifecycle_stage="active",
        )
        shim_diags = evaluate_shim_lifecycle_authoritative(entry, shim_context)
        shim_diags.extend(validate_shim_metadata(entry, shim_context))
        record_shim_diagnostics(self._host, shim_diags, attr_name="_shim_diagnostics")
        federation_diags = validate_federation_metadata(entry, federation_context)
        record_federation_diagnostics(self._host, federation_diags, attr_name="_federation_diagnostics")
        return diagnostics


# ---------------------------------------------------------------------------
# Low-level entry point scanner
# ---------------------------------------------------------------------------


class RegistryExtensionLoader:
    """Scan Python entry point groups to admit adapter implementations.

    Uses ``importlib.metadata.entry_points`` (Python 3.12 dict-style API).

    Each admitted entry point is:
    1. Loaded via ``ep.load()``.
    2. Instantiated if it is a bare class/type (no-arg call).
    3. Stored by entry point name in the corresponding category bucket.

    Errors during load/instantiation are isolated and accumulated in
    ``load_errors``; the scan continues for all remaining entry points.

    Args:
        group_prefix: Namespace prefix for entry point groups.
            Defaults to ``"chorus"``.  The loader scans:
            ``{group_prefix}.providers``, ``{group_prefix}.memory``,
            ``{group_prefix}.safety``.
        local_development_plugins: Optional I-11 loader policy mapping
            explicitly authorised local-development plugin entry-point names
            to registration records (``distribution``, ``version``,
            ``basis``, ``environment``). Only eligible provider candidates
            receive the bounded shadow-compatible loading posture; every
            other candidate keeps the existing strict pathway.
    """

    def __init__(
        self,
        group_prefix: str = "chorus",
        *,
        local_development_plugins: Mapping[str, Mapping[str, Any]] | None = None,
    ) -> None:
        self._group_prefix = group_prefix
        # I-11 (AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01
        # §7): minimal policy input; malformed entries fail closed loudly.
        self._local_development_plugins = _normalise_local_development_plugin_policy(
            local_development_plugins
        )
        self._providers: dict[str, ProviderAdapter] = {}
        self._memory: dict[str, MemoryAdapter] = {}
        self._safety: dict[str, SafetyAdapter] = {}
        self._pipes: dict[str, PipeAdapter] = {}
        self._pipe_caps: dict[str, PipeCapabilityContract] = {}
        self._pipe_metadata: dict[str, dict[str, Any]] = {}
        self._pipe_chains: dict[str, object] = {}
        self._pipe_chain_caps: dict[str, PipeChainCapabilityContract] = {}
        self._pipe_chain_metadata: dict[str, dict[str, Any]] = {}
        self._scenas: dict[str, ScenaConfig] = {}
        self._scena_caps: dict[str, PipeCapabilityContract] = {}
        self._scena_metadata: dict[str, dict[str, Any]] = {}
        self._entry_point_versions: dict[str, str] = {}
        self._load_errors: list[RegistryAdmissionError] = []
        self._boundary_diagnostics: list[dict[str, Any]] = []
        self._precedence_diagnostics: list[dict[str, Any]] = []
        self._governance_diagnostics: list[dict[str, Any]] = []
        self._shim_diagnostics: list[dict[str, Any]] = []
        self._federation_diagnostics: list[dict[str, Any]] = []
        self._ingestion_boundary = AdmissionIngestionBoundary(self)

    # ------------------------------------------------------------------
    # Read-only views
    # ------------------------------------------------------------------

    @property
    def providers(self) -> dict[str, ProviderAdapter]:
        """Admitted provider adapters keyed by entry point name."""
        return dict(self._providers)

    @property
    def memory(self) -> dict[str, MemoryAdapter]:
        """Admitted memory backend adapters keyed by entry point name."""
        return dict(self._memory)

    @property
    def safety(self) -> dict[str, SafetyAdapter]:
        """Admitted safety pipeline adapters keyed by entry point name."""
        return dict(self._safety)

    @property
    def pipes(self) -> dict[str, PipeAdapter]:
        """Admitted pipe adapters keyed by entry point name."""
        return dict(self._pipes)

    @property
    def pipe_capabilities(self) -> dict[str, PipeCapabilityContract]:
        return dict(self._pipe_caps)

    @property
    def pipe_metadata(self) -> dict[str, dict[str, Any]]:
        return {name: dict(meta) for name, meta in self._pipe_metadata.items()}

    @property
    def scenas(self) -> dict[str, ScenaConfig]:
        return dict(self._scenas)

    @property
    def scena_capabilities(self) -> dict[str, ScenaCapabilityContract]:
        return dict(self._scena_caps)

    @property
    def scena_metadata(self) -> dict[str, dict[str, Any]]:
        return {name: dict(meta) for name, meta in self._scena_metadata.items()}

    @property
    def entry_point_versions(self) -> dict[str, str]:
        """Declared identity versions keyed by entry point name (ADR-0151)."""
        return dict(self._entry_point_versions)

    @property
    def load_errors(self) -> list[RegistryAdmissionError]:
        """Per-entry-point errors collected during the last scan."""
        return list(self._load_errors)

    @property
    def boundary_diagnostics(self) -> list[dict[str, Any]]:
        return list(self._boundary_diagnostics)

    @property
    def precedence_diagnostics(self) -> list[dict[str, Any]]:
        return list(self._precedence_diagnostics)

    @property
    def governance_diagnostics(self) -> list[dict[str, Any]]:
        return list(self._governance_diagnostics)

    @property
    def shim_diagnostics(self) -> list[dict[str, Any]]:
        return list(self._shim_diagnostics)

    @property
    def federation_diagnostics(self) -> list[dict[str, Any]]:
        return list(self._federation_diagnostics)

    # ------------------------------------------------------------------
    # Admission
    # ------------------------------------------------------------------

    def ingest_entry_points(self) -> None:
        """Scan all three category entry point groups.

        Populates ``providers``, ``memory``, and ``safety`` from installed
        packages that declare the corresponding entry points.  Errors are
        accumulated in ``load_errors`` rather than raised.
        """
        self._load_errors.clear()
        self._providers.clear()
        self._memory.clear()
        self._safety.clear()
        self._pipes.clear()
        self._pipe_caps.clear()
        self._pipe_metadata.clear()
        self._scenas.clear()
        self._scena_caps.clear()
        self._scena_metadata.clear()
        self._boundary_diagnostics.clear()
        self._precedence_diagnostics.clear()
        self._governance_diagnostics.clear()
        self._shim_diagnostics.clear()
        self._federation_diagnostics.clear()
        self._ingest_group(f"{self._group_prefix}.providers", "_providers")
        self._ingest_group(f"{self._group_prefix}.memory", "_memory")
        self._ingest_group(f"{self._group_prefix}.safety", "_safety")
        self._ingest_group(f"{self._group_prefix}.pipes", "_pipes")
        self._ingest_group(f"{self._group_prefix}.scenas", "_scenas")

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _ingest_group(self, group: str, bucket_attr: str) -> None:
        eps = entry_points(group=group)
        category = bucket_attr.lstrip("_")
        for ep in eps:
            self._load_entry_point(ep, category, bucket_attr)

    def _record_local_development_loader_decision(
        self,
        *,
        ep: Any,
        eligible: bool,
        reason: str,
        record: Mapping[str, str] | None,
    ) -> None:
        """I-11 loading-decision auditability (ruling §8.4).

        Records origin classification, basis of authorisation, selected loader
        policy and outcome. Never fabricates signature or provenance claims:
        missing signature evidence is recorded as missing.
        """
        dist = getattr(ep, "dist", None)
        self._boundary_diagnostics.append(
            {
                "code": "I11-LOCAL-DEV-LOAD",
                "severity": "warning",
                "boundary": "admission_ingestion",
                "category": "providers",
                "entry_id": str(getattr(ep, "name", "") or ""),
                "message": (
                    "Local-development provider loading decision recorded "
                    "(I-11, AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01)"
                ),
                "details": {
                    "origin_classification": "LOCAL-DEVELOPER" if eligible else "UNKNOWN-ORIGIN",
                    "loader_policy": "shadow_compatible" if eligible else "strict",
                    "outcome": "eligible-for-bounded-loading" if eligible else "strict-pathway-applied",
                    "classification_reason": reason,
                    "distribution": str(getattr(dist, "name", "") or "") if dist is not None else "",
                    "distribution_version": (
                        str(getattr(dist, "version", "") or "") if dist is not None else ""
                    ),
                    "authorisation_basis": str((record or {}).get("basis", "") or ""),
                    "environment_scope": str((record or {}).get("environment", "") or ""),
                    "entry_point": str(getattr(ep, "value", "")),
                    "signature_evidence": "missing",
                },
            }
        )
        self._boundary_diagnostics.sort(
            key=lambda item: (item.get("code", ""), item.get("entry_id", ""), item.get("message", ""))
        )

    def _load_entry_point(self, ep: Any, category: str, bucket_attr: str) -> None:
        try:
            # PC-2 fail-closed versioning (ADR-0151) via the A-1 three-source
            # version carrier: the entry-point name must encode Name@Version
            # and the supplying distribution metadata must cross-validate it;
            # versionless or inconsistent admission fails closed as a
            # collected load error rather than fabricating a default.
            ep_version = _resolve_entry_point_identity_version(ep, subject="plugin")
            self._entry_point_versions[ep.name] = ep_version
            gate_payload: dict[str, Any]
            local_dev_record: dict[str, str] | None = None
            if category == "pipes":
                # Phase 2 option-1 remediation: plugin pipe admission keeps
                # X7.4 shadow compatibility semantics (warning-first) so load
                # failures surface as X7B98 rather than pre-load X8419 blocks.
                gate_payload = {
                    "category": category,
                    "source_type": "entry_point",
                    "admission_mechanism": "entry_point_scan",
                    "version": ep_version,
                }
            else:
                # I-11 (AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-
                # DISPOSITION-01 §7): provider candidates explicitly authorised
                # as local-development plugins use the accepted pipes-category
                # shadow-compatible payload (minimal keys only, so the
                # authoritative envelope gate never triggers); missing
                # signature evidence stays recorded as missing via the
                # shadow-gate X7402 warning — never claimed verified. Every
                # other candidate keeps the strict payload byte-unchanged.
                local_eligible, local_reason = _classify_local_development_provider_candidate(
                    ep=ep, category=category, policy=self._local_development_plugins
                )
                if local_eligible:
                    gate_payload = {
                        "category": category,
                        "source_type": "entry_point",
                        "admission_mechanism": "entry_point_scan",
                        "version": ep_version,
                    }
                    local_dev_record = dict(self._local_development_plugins[str(getattr(ep, "name", ""))])
                    self._record_local_development_loader_decision(
                        ep=ep, eligible=True, reason=local_reason, record=local_dev_record
                    )
                else:
                    if str(getattr(ep, "name", "")) in self._local_development_plugins:
                        # Policy-named candidate that failed classification:
                        # record the strict-posture decision for auditability
                        # (ruling §8.4) without altering strict behaviour.
                        self._record_local_development_loader_decision(
                            ep=ep, eligible=False, reason=local_reason, record=None
                        )
                    gate_payload = {
                        "category": category,
                        "source_type": "entry_point",
                        "admission_mechanism": "entry_point_scan",
                        "version": ep_version,
                        "metadata": {
                            "entry_point": str(getattr(ep, "value", "")),
                            "group": self._group_prefix,
                        },
                        "provenance_chain": list(getattr(ep, "provenance_chain", []))
                        if isinstance(getattr(ep, "provenance_chain", []), list)
                        else [],
                        "signature_status": str(getattr(ep, "signature_status", "missing") or "missing"),
                        "signature_authority": str(getattr(ep, "signature_authority", "") or ""),
                        "signature_revoked": bool(getattr(ep, "signature_revoked", False)),
                        "signature_expired": bool(getattr(ep, "signature_expired", False)),
                    }
            gate_result = self._ingestion_boundary.run_security_gate(
                entry_id=ep.name,
                payload=gate_payload,
                provenance={
                    "source": "entry_point",
                    "source_type": "entry_point",
                    "source_uri": str(getattr(ep, "value", "")),
                },
                entry_point_value=str(getattr(ep, "value", "")),
                boundary="admission_ingestion",
                category=category,
            )
            if not gate_result.accepted:
                return

            obj = ep.load()

            admission_metadata = _build_admission_metadata(gate_payload, ep)
            if not self._ingestion_boundary.run_admission_gate(
                call_site="admission",
                category=category,
                entry_name=ep.name,
                metadata=admission_metadata,
                extra_context={"source_type": "entry_point"},
                boundary="admission_ingestion",
                load_error_category=category,
                elevate_primary_admission_diagnostic=True,
            ):
                return

            if category == "pipes":
                adapter, caps, metadata_extensions = self._resolve_plugin_pipe_payload(
                    name=ep.name,
                    payload=obj,
                    entry_point_value=str(ep.value),
                )
                self._pipes[ep.name] = adapter
                if caps is not None:
                    self._pipe_caps[ep.name] = caps
                self._pipe_metadata[ep.name] = metadata_extensions
                return

            if category == "scenas":
                scena, caps, metadata_extensions = self._resolve_plugin_scena_payload(
                    name=ep.name,
                    payload=obj,
                    entry_point_value=str(ep.value),
                )
                self._scenas[ep.name] = scena
                if caps is not None:
                    self._scena_caps[ep.name] = caps
                self._scena_metadata[ep.name] = metadata_extensions
                return

            # Bare class/type → instantiate with no arguments.
            if isinstance(obj, type):
                obj = obj()

            _federation_context = FederationContext(
                category=category,
                entry_name=ep.name,
                source_id=f"entry_point:{ep.name}",
                source_type="plugin",
                source_uri=str(ep.value),
                boundary="admission_ingestion",
            )
            entry = self._ingestion_boundary.construct_and_attach(
                payload={"name": ep.name, "version": ep_version, "entry_point": str(ep.value)},
                context=BoundaryContext(
                    boundary="admission_ingestion",
                    category=category,
                    namespace="plugins",
                    entry_id=ep.name,
                    source="entry_point",
                    metadata={
                        "shim_contract": {
                            "shim_name": "entry_point_loader",
                        }
                    },
                ),
                boundary_metadata_context=BoundaryContext(
                    boundary="admission_ingestion",
                    category=category,
                    namespace="plugins",
                    entry_id=ep.name,
                    source="entry_point",
                    metadata={
                        "provenance_contract": {
                            "source": "entry_point",
                            "group": self._group_prefix,
                        },
                        "precedence_contract": _authoritative_precedence_metadata(
                            layer="loader_admission",
                            source_type="entry_point",
                            overlay_depth=0,
                            override_flags={"admission": True},
                        ),
                        "security_contract": dict(gate_result.security_metadata),
                    },
                ),
                shim_metadata=default_shim_metadata(
                    shim_source="entry_point_loader",
                    lifecycle_stage="active",
                    shim_reason="admission_boundary_contract",
                    shim_path="execution.admission.RegistryExtensionLoader._load_entry_point",
                    deprecation_level="info",
                    override_flags={"admission_contract": True},
                ),
                federation_context=_federation_context,
            )
            self._ingestion_boundary.validate_and_record(
                entry=entry,
                category=category,
                entry_name=ep.name,
                entry_point_value=str(ep.value),
                boundary="admission_ingestion",
                federation_context=_federation_context,
                run_entry_security_gate=True,
            )

            getattr(self, bucket_attr)[ep.name] = obj
        except Exception as exc:
            if category == "pipes":
                self._boundary_diagnostics.append(
                    {
                        "code": "X7B98",
                        "severity": "error",
                        "boundary": "admission_ingestion",
                        "category": "pipes",
                        "entry_id": ep.name,
                        "message": f"Failed to load plugin pipe '{ep.name}'",
                        "details": {"cause": str(exc), "entry_point": str(getattr(ep, "value", ""))},
                    }
                )
                self._boundary_diagnostics.sort(
                    key=lambda item: (item.get("code", ""), item.get("entry_id", ""), item.get("message", ""))
                )
            if category == "scenas":
                self._boundary_diagnostics.append(
                    {
                        "code": "X7C98",
                        "severity": "error",
                        "boundary": "admission_ingestion",
                        "category": "scenas",
                        "entry_id": ep.name,
                        "message": f"Failed to load plugin scena '{ep.name}'",
                        "details": {"cause": str(exc), "entry_point": str(getattr(ep, "value", ""))},
                    }
                )
                self._boundary_diagnostics.sort(
                    key=lambda item: (item.get("code", ""), item.get("entry_id", ""), item.get("message", ""))
                )
            self._load_errors.append(
                RegistryAdmissionError(
                    entry_point=ep.name,
                    category=category,
                    cause=exc,
                )
            )

    def _resolve_plugin_pipe_payload(
        self,
        *,
        name: str,
        payload: Any,
        entry_point_value: str,
    ) -> tuple[PipeAdapter, PipeCapabilityContract | None, dict[str, Any]]:
        adapter_obj = payload
        caps: PipeCapabilityContract | None = None
        metadata_overlay: dict[str, Any] = {}

        if isinstance(payload, Mapping):
            if "adapter" in payload:
                adapter_obj = payload["adapter"]
            elif "factory" in payload and callable(payload["factory"]):
                adapter_obj = payload["factory"]

            if "capabilities" in payload:
                caps = _coerce_pipe_capabilities(payload["capabilities"])

            meta = payload.get("metadata_extensions")
            if isinstance(meta, Mapping):
                metadata_overlay = dict(meta)

        adapter = _coerce_pipe_adapter(adapter_obj)

        metadata_extensions = _build_pipe_metadata_extensions(
            name=name,
            adapter=adapter,
            # Fail-closed (ADR-0151): a plugin pipe payload must declare an
            # explicit version; absence fails the load through X7B98.
            version=str(payload.get("version") or "") if isinstance(payload, Mapping) else "",
            source_type="plugin",
            layer="plugin_override",
            source_id=f"plugin:{name}",
            source_uri=entry_point_value,
            trust_level="trusted",
            provenance_extras={
                "plugin_id": name,
                "entry_point": entry_point_value,
                "group": f"{self._group_prefix}.pipes",
            },
            governance_payload={
                "governance": {},
                "compatibility": {},
                "metadata": {"entry_point": entry_point_value},
            },
        )
        metadata_extensions.update(metadata_overlay)
        return adapter, caps, metadata_extensions

    def _resolve_plugin_scena_payload(
        self,
        *,
        name: str,
        payload: Any,
        entry_point_value: str,
    ) -> tuple[ScenaConfig, ScenaCapabilityContract | None, dict[str, Any]]:
        payload_map = payload if isinstance(payload, Mapping) else {}
        if callable(payload) and not isinstance(payload, Mapping):
            payload_map = payload()  # type: ignore[assignment]
        if not isinstance(payload_map, Mapping):
            raise TypeError("Scena plugin payload must be a mapping or callable returning mapping")

        governance_context = GovernanceContext(
            register_scena=lambda *_args, **_kwargs: None,
            source_type="plugin",
            source_id=f"plugin:{name}",
            source_uri=entry_point_value,
            trust_level=str(payload_map.get("trust_level", "trusted")),
            posture=str(payload_map.get("posture", "default")),
            allow_scena_creation=bool(payload_map.get("allow_scena_creation", True)),
        )
        run_id = ingest_scena_payload(
            payload_map,
            governance_context=governance_context,
            source_type="plugin",
            source_id=f"plugin:{name}",
            source_uri=entry_point_value,
            boundary="plugin_scena_ingestion",
        )
        adapter = _coerce_scena_config(payload_map, run_id=run_id)
        caps = _coerce_scena_capabilities(payload_map.get("capabilities"))
        metadata = _build_scena_metadata_extensions(
            run_id=run_id,
            payload=payload_map,
            source_type="plugin",
            source_id=f"plugin:{name}",
            source_uri=entry_point_value,
            trust_level=str(payload_map.get("trust_level", "trusted")),
            posture=str(payload_map.get("posture", "default")),
        )
        return adapter, caps, metadata


class RegistryCategoryLoader:
    """Ingest plugin-provided runtime registry categories.

    Scans ``{group_prefix}.registry_providers`` entry points. Each entry point
    must resolve to a RegistryProvider with ``category_name`` and
    ``create_registry()``.
    """

    def __init__(self, group_prefix: str = "chorus") -> None:
        self._group_prefix = group_prefix
        self._registries: dict[str, RuntimeRegistry[Any, Any]] = {}
        self._load_errors: list[RegistryAdmissionError] = []
        self._boundary_diagnostics: list[dict[str, Any]] = []
        self._governance_diagnostics: list[dict[str, Any]] = []
        self._shim_diagnostics: list[dict[str, Any]] = []
        self._federation_diagnostics: list[dict[str, Any]] = []
        self._ingestion_boundary = AdmissionIngestionBoundary(self)

    @property
    def registries(self) -> dict[str, RuntimeRegistry[Any, Any]]:
        return dict(self._registries)

    @property
    def load_errors(self) -> list[RegistryAdmissionError]:
        return list(self._load_errors)

    @property
    def boundary_diagnostics(self) -> list[dict[str, Any]]:
        return list(self._boundary_diagnostics)

    @property
    def governance_diagnostics(self) -> list[dict[str, Any]]:
        return list(self._governance_diagnostics)

    @property
    def shim_diagnostics(self) -> list[dict[str, Any]]:
        return list(self._shim_diagnostics)

    @property
    def federation_diagnostics(self) -> list[dict[str, Any]]:
        return list(self._federation_diagnostics)

    def ingest_entry_points(self) -> None:
        self._load_errors.clear()
        self._registries.clear()
        self._boundary_diagnostics.clear()
        self._governance_diagnostics.clear()
        self._shim_diagnostics.clear()
        self._federation_diagnostics.clear()
        group = f"{self._group_prefix}.registry_providers"
        for ep in entry_points(group=group):
            try:
                # A3-A REMOVED (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §5):
                # identity version fabrication during admission is not
                # conformant with ADR-0151. Admission now uses the A-1
                # three-source version carrier (Name@Version name encoding
                # cross-validated against the supplying distribution),
                # consistent with the RegistryExtensionLoader gate above.
                ep_version = _resolve_entry_point_identity_version(
                    ep, subject="registry-provider"
                )
                loaded = ep.load()
                provider = loaded() if isinstance(loaded, type) else loaded
                if not isinstance(provider, RegistryProvider):
                    raise TypeError("entry point does not implement RegistryProvider")

                category = provider.category_name
                if not isinstance(category, str) or not category:
                    raise TypeError("RegistryProvider.category_name must be a non-empty string")

                admission_metadata = _build_admission_registry_provider_metadata(ep)
                if not self._ingestion_boundary.run_admission_gate(
                    call_site="admission",
                    category=category,
                    entry_name=ep.name,
                    metadata=admission_metadata,
                    extra_context={"source_type": "registry_provider"},
                    boundary="admission_ingestion",
                    load_error_category="registry_providers",
                    elevate_primary_admission_diagnostic=False,
                ):
                    continue

                registry = provider.create_registry()
                assert_runtime_registry(registry, category)

                _federation_context = FederationContext(
                    category=category,
                    entry_name=ep.name,
                    source_id=f"registry_provider:{ep.name}",
                    source_type="plugin",
                    source_uri=str(ep.value),
                    boundary="admission_ingestion",
                )
                entry = self._ingestion_boundary.construct_and_attach(
                    payload={"name": ep.name, "version": ep_version, "category": category},
                    context=BoundaryContext(
                        boundary="admission_ingestion",
                        category=category,
                        namespace="plugins",
                        entry_id=ep.name,
                        source="registry_provider",
                    ),
                    shim_metadata=default_shim_metadata(
                        shim_source="registry_provider_loader",
                        lifecycle_stage="active",
                        shim_reason="registry_provider_boundary_contract",
                        shim_path="execution.admission.RegistryCategoryLoader.ingest_entry_points",
                        deprecation_level="info",
                        override_flags={"registry_provider": True},
                    ),
                    federation_context=_federation_context,
                )
                self._ingestion_boundary.validate_and_record(
                    entry=entry,
                    category=category,
                    entry_name=ep.name,
                    entry_point_value=str(ep.value),
                    boundary="admission_ingestion",
                    federation_context=_federation_context,
                )
                self._registries[category] = registry
            except Exception as exc:
                self._load_errors.append(
                    RegistryAdmissionError(
                        entry_point=ep.name,
                        category="registry_providers",
                        cause=exc,
                    )
                )


# ---------------------------------------------------------------------------
# Fluent builder
# ---------------------------------------------------------------------------


class RuntimeRegistryHubBuilder:
    """Fluent builder for ``RuntimeRegistryHub``.

    Supports both static adapter wiring and auto-load via entry points.
    Static (manual) registrations always take precedence over any adapter
    admitted with the same name.

    Typical usage::

        hub = (
            RuntimeRegistryHubBuilder()
            .with_provider("openai", openai_adapter)
            .with_provider_capabilities("openai", ProviderCapabilities(supports_tools=True))
            .with_memory("vector", vector_backend)
            .with_safety("content_filter", filter_pipeline)
            .ingest()   # pulls in any installed entry points
            .build()
        )

    Admission is optional.  ``build()`` can be called without ever calling
    ``ingest()``.
    """

    def __init__(self) -> None:
        self._providers: dict[str, ProviderAdapter] = {}
        self._provider_caps: dict[str, ProviderCapabilities] = {}
        self._memory: dict[str, MemoryAdapter] = {}
        self._memory_caps: dict[str, MemoryCapabilities] = {}
        self._safety: dict[str, SafetyAdapter] = {}
        self._safety_caps: dict[str, SafetyCapabilities] = {}
        self._personas: dict[str, dict[str, Any]] = {}
        self._persona_caps: dict[str, PersonaCapabilities] = {}
        self._clusters: dict[str, dict[str, Any]] = {}
        self._cluster_caps: dict[str, ClusterCapabilities] = {}
        self._category_registries: dict[str, RuntimeRegistry[Any, Any]] = {}
        self._workspace_registry = WorkspaceRegistry()
        self._scena_registry = ScenaRegistry()
        self._pipes: dict[str, PipeAdapter] = {}
        self._pipe_caps: dict[str, PipeCapabilityContract] = {}
        self._pipe_metadata: dict[str, dict[str, Any]] = {}
        self._pipe_chains: dict[str, object] = {}
        self._pipe_chain_caps: dict[str, PipeChainCapabilityContract] = {}
        self._pipe_chain_metadata: dict[str, dict[str, Any]] = {}
        self._scenas: dict[str, ScenaConfig] = {}
        self._scena_caps: dict[str, ScenaCapabilityContract] = {}
        self._scena_metadata: dict[str, dict[str, Any]] = {}
        # PC-2 (ADR-0151): declared identity versions for manually-registered
        # entries whose names do not carry one. No silent default exists.
        self._provider_versions: dict[str, str] = {}
        self._memory_versions: dict[str, str] = {}
        self._safety_versions: dict[str, str] = {}
        self._persona_versions: dict[str, str] = {}
        self._cluster_versions: dict[str, str] = {}
        self._pipe_versions: dict[str, str] = {}
        self._admission_errors: list[RegistryAdmissionError] = []
        self.boundary_diagnostics: list[dict[str, Any]] = []
        self.precedence_diagnostics: list[dict[str, Any]] = []
        self.governance_diagnostics: list[dict[str, Any]] = []
        self.shim_diagnostics: list[dict[str, Any]] = []
        self.federation_diagnostics: list[dict[str, Any]] = []
        self.precedence_metadata: dict[str, dict[str, Any]] = {}

    # ------------------------------------------------------------------
    # Manual registration
    # ------------------------------------------------------------------

    def with_provider(
        self, name: str, adapter: ProviderAdapter, *, identity_version: str | None = None
    ) -> RuntimeRegistryHubBuilder:
        """Register a provider adapter under *name*."""
        self._providers[name] = adapter
        if identity_version is not None:
            self._provider_versions[name] = identity_version
        return self

    def with_provider_capabilities(
        self, name: str, caps: ProviderCapabilities
    ) -> RuntimeRegistryHubBuilder:
        """Register capabilities for the provider named *name*."""
        self._provider_caps[name] = caps
        return self

    def with_memory(
        self, name: str, adapter: MemoryAdapter, *, identity_version: str | None = None
    ) -> RuntimeRegistryHubBuilder:
        """Register a memory backend adapter under *name*."""
        self._memory[name] = adapter
        if identity_version is not None:
            self._memory_versions[name] = identity_version
        return self

    def with_memory_capabilities(
        self, name: str, caps: MemoryCapabilities
    ) -> RuntimeRegistryHubBuilder:
        """Register capabilities for the memory backend named *name*."""
        self._memory_caps[name] = caps
        return self

    def with_safety(
        self, name: str, pipeline: SafetyAdapter, *, identity_version: str | None = None
    ) -> RuntimeRegistryHubBuilder:
        """Register a safety pipeline adapter under *name*."""
        self._safety[name] = pipeline
        if identity_version is not None:
            self._safety_versions[name] = identity_version
        return self

    def with_safety_capabilities(
        self, name: str, caps: SafetyCapabilities
    ) -> RuntimeRegistryHubBuilder:
        """Register capabilities for the safety pipeline named *name*."""
        self._safety_caps[name] = caps
        return self

    def with_persona(
        self, name: str, payload: dict[str, Any], *, identity_version: str | None = None
    ) -> RuntimeRegistryHubBuilder:
        """Register a persona payload under *name* (Name@Version)."""
        self._personas[name] = dict(payload)
        if identity_version is not None:
            self._persona_versions[name] = identity_version
        return self

    def with_persona_capabilities(
        self, name: str, caps: PersonaCapabilities
    ) -> RuntimeRegistryHubBuilder:
        """Register capabilities for the persona named *name*."""
        self._persona_caps[name] = caps
        return self

    def with_cluster(
        self, name: str, payload: dict[str, Any], *, identity_version: str | None = None
    ) -> RuntimeRegistryHubBuilder:
        """Register a cluster payload under *name* (Name@Version)."""
        self._clusters[name] = dict(payload)
        if identity_version is not None:
            self._cluster_versions[name] = identity_version
        return self

    def with_cluster_capabilities(
        self, name: str, caps: ClusterCapabilities
    ) -> RuntimeRegistryHubBuilder:
        """Register capabilities for the cluster named *name*."""
        self._cluster_caps[name] = caps
        return self

    def with_pipe(
        self, name: str, adapter: PipeAdapter, *, identity_version: str | None = None
    ) -> RuntimeRegistryHubBuilder:
        """Register a pipe adapter under *name*."""
        return self.with_pipe_entry(name, adapter, identity_version=identity_version)

    def with_pipe_entry(
        self,
        name: str,
        adapter: PipeAdapter,
        *,
        identity_version: str | None = None,
        metadata_extensions: Mapping[str, Any] | None = None,
    ) -> RuntimeRegistryHubBuilder:
        """Register a pipe adapter with optional canonical metadata extensions."""
        self._pipes[name] = _coerce_pipe_adapter(adapter)
        if identity_version is not None:
            self._pipe_versions[name] = identity_version
        if metadata_extensions is not None:
            self._pipe_metadata[name] = dict(metadata_extensions)
        return self

    def with_workspace_entry(
        self,
        name: str,
        *,
        workspace_category: str,
        adapter: Any,
        identity_version: str | None = None,
        capabilities: Any | None = None,
        metadata_extensions: Mapping[str, Any] | None = None,
        source: str = "workspace_registry",
        boundary: str = "workspace_registry_registration",
    ) -> RuntimeRegistryHubBuilder:
        """Register a workspace-scoped entry in the canonical workspace registry."""
        self._workspace_registry.register(
            name,
            adapter,
            identity_version=identity_version,
            capabilities=capabilities,
            metadata_extensions=dict(metadata_extensions or {}),
            workspace_category=workspace_category,
            source=source,
            boundary=boundary,
            namespace="workspace",
        )
        return self

    def with_scena_entry(
        self,
        name: str,
        adapter: ScenaConfig,
        *,
        capabilities: ScenaCapabilityContract | None = None,
        metadata_extensions: Mapping[str, Any] | None = None,
        source: str = "scena_registry",
        boundary: str = "scena_registry_registration",
    ) -> "RuntimeRegistryHubBuilder":
        """Register a scena entry (keyed by run_id) into the scena registry."""
        if not isinstance(adapter, ScenaConfig):
            self._append_scena_diag(
                code="X7C90",
                severity="error",
                boundary=boundary,
                entry_id=name,
                message="Scena adapter must be ScenaConfig",
                details={"source": source},
            )
            raise TypeError("Scena adapter must be ScenaConfig")
        self._scenas[name] = adapter
        if capabilities is not None:
            self._scena_caps[name] = capabilities
        if metadata_extensions is not None:
            self._scena_metadata[name] = dict(metadata_extensions)
        return self

    def create_scena(
        self,
        assembly_id: str,
        parameters: dict[str, Any],
        *,
        owner: str,
        workspace_id: str | None,
        version: str,
        governance_context: GovernanceContext,
    ) -> str:
        """Canonical runtime scena creation API (X.8.1.L)."""
        ctx = GovernanceContext(
            register_scena=lambda run_id, cfg, caps, metadata, boundary, source: self.with_scena_entry(
                run_id,
                cfg,
                capabilities=caps,
                metadata_extensions=metadata,
                boundary=boundary,
                source=source,
            ),
            attach_diagnostic=self._append_scena_diag_from_context,
            source_type=governance_context.source_type,
            source_id=governance_context.source_id,
            source_uri=governance_context.source_uri,
            trust_level=governance_context.trust_level,
            posture=governance_context.posture,
            allow_scena_creation=governance_context.allow_scena_creation,
            allowed_assemblies=governance_context.allowed_assemblies,
            forbidden_parameter_keys=set(governance_context.forbidden_parameter_keys),
        )
        return create_runtime_scena(
            assembly_id,
            parameters,
            owner=owner,
            workspace_id=workspace_id,
            governance_context=ctx,
            version=version,
        )

    def with_stdlib_scena_manifest(
        self,
        manifest: Mapping[str, Any],
        *,
        source_id: str = "stdlib",
    ) -> "RuntimeRegistryHubBuilder":
        self._ingest_scena_manifest(
            manifest=manifest,
            source_type="stdlib",
            source_id=source_id,
            source_uri="stdlib://manifest",
            boundary="stdlib_scena_ingestion",
            trust_level="trusted",
        )
        return self

    def with_workspace_scena_manifest(
        self,
        manifest: Mapping[str, Any],
        *,
        workspace_id: str = "workspace",
        workspace_root: str | None = None,
    ) -> "RuntimeRegistryHubBuilder":
        self._ingest_scena_manifest(
            manifest=manifest,
            source_type="workspace",
            source_id=f"workspace:{workspace_id}",
            source_uri=f"workspace://{workspace_root or workspace_id}",
            boundary="workspace_scena_ingestion",
            trust_level="authorized",
        )
        return self

    def with_plugin_scena_manifest(
        self,
        manifest: Mapping[str, Any],
        *,
        plugin_id: str,
    ) -> "RuntimeRegistryHubBuilder":
        self._ingest_scena_manifest(
            manifest=manifest,
            source_type="plugin",
            source_id=f"plugin:{plugin_id}",
            source_uri=f"plugin://{plugin_id}",
            boundary="plugin_scena_ingestion",
            trust_level="trusted",
        )
        return self

    def with_distributed_scena_manifest(
        self,
        manifest: Mapping[str, Any],
        *,
        node_id: str,
    ) -> "RuntimeRegistryHubBuilder":
        raise UnsupportedRuntimeSurfaceError(
            surface="RuntimeRegistryHubBuilder",
            operation="with_distributed_scena_manifest",
            code="runtime.admission.unsupported_mode",
            message="distributed scena manifest admission is not supported for the MVP runtime surface",
            supported_surfaces=("workspace", "stdlib", "runtime", "plugin"),
            details={"source_type": "distributed", "node_id": node_id},
        )
        self._ingest_scena_manifest(
            manifest=manifest,
            source_type="distributed",
            source_id=f"distributed:{node_id}",
            source_uri=f"distributed://{node_id}",
            boundary="distributed_scena_ingestion",
            trust_level="authorized",
        )
        return self

    def _ingest_scena_manifest(
        self,
        *,
        manifest: Mapping[str, Any],
        source_type: str,
        source_id: str,
        source_uri: str,
        boundary: str,
        trust_level: str,
    ) -> None:
        items = manifest.get("scenas") if isinstance(manifest, Mapping) else None
        if not isinstance(items, list):
            self._append_scena_diag(
                code="X7C91",
                severity="error",
                boundary=boundary,
                entry_id="*",
                message="Scena manifest must define a list under 'scenas'",
                details={"source_type": source_type},
            )
            return

        for raw in items:
            if not isinstance(raw, Mapping):
                self._append_scena_diag(
                    code="X7C92",
                    severity="error",
                    boundary=boundary,
                    entry_id="*",
                    message="Scena manifest item must be a mapping",
                    details={"source_type": source_type},
                )
                continue

            try:
                ctx = GovernanceContext(
                    register_scena=lambda run_id, cfg, caps, metadata, reg_boundary, source: self.with_scena_entry(
                        run_id,
                        cfg,
                        capabilities=caps,
                        metadata_extensions=metadata,
                        boundary=reg_boundary,
                        source=source,
                    ),
                    attach_diagnostic=self._append_scena_diag_from_context,
                    source_type=source_type,
                    source_id=source_id,
                    source_uri=source_uri,
                    trust_level=trust_level,
                    posture=str(raw.get("posture", "default")),
                    allow_scena_creation=bool(raw.get("allow_scena_creation", True)),
                )
                ingest_scena_payload(
                    raw,
                    governance_context=ctx,
                    source_type=source_type,
                    source_id=source_id,
                    source_uri=source_uri,
                    boundary=boundary,
                )
            except Exception as exc:
                self._append_scena_diag(
                    code="X7C93",
                    severity="error",
                    boundary=boundary,
                    entry_id=str(raw.get("run_id", "*")),
                    message="Failed to ingest scena manifest item",
                    details={"source_type": source_type, "cause": str(exc)},
                )

    def _append_scena_diag_from_context(self, diagnostic: dict[str, Any]) -> None:
        self._append_scena_diag(
            code=str(diagnostic.get("code", "X7C99")),
            severity=str(diagnostic.get("severity", "warning")),
            boundary=str(diagnostic.get("boundary", "scena_registry_ingestion")),
            entry_id=str(diagnostic.get("entry_id", "*")),
            message=str(diagnostic.get("message", "Scena diagnostic")),
            details=diagnostic.get("details") if isinstance(diagnostic.get("details"), Mapping) else {},
        )

    def _append_scena_diag(
        self,
        *,
        code: str,
        severity: str,
        boundary: str,
        entry_id: str,
        message: str,
        details: Mapping[str, Any] | None = None,
    ) -> None:
        self.boundary_diagnostics.append(
            {
                "code": code,
                "severity": severity,
                "boundary": boundary,
                "category": "scenas",
                "entry_id": entry_id,
                "message": message,
                "details": dict(details or {}),
            }
        )
        self.boundary_diagnostics.sort(
            key=lambda item: (item.get("code", ""), item.get("entry_id", ""), item.get("message", ""))
        )

    def with_pipe_capabilities(
        self, name: str, caps: PipeCapabilityContract
    ) -> RuntimeRegistryHubBuilder:
        """Register capabilities for the pipe named *name*."""
        self._pipe_caps[name] = _coerce_pipe_capabilities(caps)
        return self

    def with_stdlib_pipe_manifest(
        self,
        manifest: Mapping[str, Any],
        *,
        source_id: str = "stdlib",
    ) -> RuntimeRegistryHubBuilder:
        """Load stdlib-defined pipes from manifest and register into the builder."""
        self._ingest_pipe_manifest(
            manifest=manifest,
            source_type="stdlib",
            layer="stdlib_default",
            source_id=source_id,
            boundary="stdlib_pipe_ingestion",
            trust_level="trusted",
        )
        return self

    def with_workspace_pipe_manifest(
        self,
        manifest: Mapping[str, Any],
        *,
        workspace_id: str = "workspace",
        workspace_root: str | None = None,
    ) -> RuntimeRegistryHubBuilder:
        """Load workspace-defined pipes from manifest and register into the builder."""
        self._ingest_pipe_manifest(
            manifest=manifest,
            source_type="workspace",
            layer="workspace_overlay",
            source_id=f"workspace:{workspace_id}",
            boundary="workspace_pipe_ingestion",
            trust_level="authorized",
            root_hint=workspace_root,
        )
        return self

    def with_stdlib_pipe_chain_manifest(
        self,
        manifest: Mapping[str, Any],
        *,
        source_id: str = "stdlib",
    ) -> RuntimeRegistryHubBuilder:
        self._ingest_pipe_chain_manifest(
            manifest=manifest,
            source_type="stdlib",
            source_id=source_id,
            boundary="stdlib_pipe_chain_ingestion",
            trust_level="trusted",
        )
        return self

    def with_workspace_pipe_chain_manifest(
        self,
        manifest: Mapping[str, Any],
        *,
        workspace_id: str = "workspace",
    ) -> RuntimeRegistryHubBuilder:
        self._ingest_pipe_chain_manifest(
            manifest=manifest,
            source_type="workspace",
            source_id=f"workspace:{workspace_id}",
            boundary="workspace_pipe_chain_ingestion",
            trust_level="authorized",
        )
        return self

    def _ingest_pipe_chain_manifest(
        self,
        *,
        manifest: Mapping[str, Any],
        source_type: str,
        source_id: str,
        boundary: str,
        trust_level: str,
    ) -> None:
        items = manifest.get("pipe_chains") if isinstance(manifest, Mapping) else None
        if not isinstance(items, list):
            self._append_pipe_diag(
                code="X7B96",
                severity="error",
                boundary=boundary,
                entry_id="*",
                message="Pipe-chain manifest must define a list under 'pipe_chains'",
                details={"source_type": source_type},
            )
            return

        for raw in items:
            if not isinstance(raw, Mapping):
                self._append_pipe_diag(
                    code="X7B97",
                    severity="error",
                    boundary=boundary,
                    entry_id="*",
                    message="Pipe-chain manifest item must be a mapping",
                    details={"source_type": source_type},
                )
                continue

            name = str(raw.get("name") or "").strip()
            chain_type = str(raw.get("chain_type") or "").strip().lower()
            ordered = [str(item).strip() for item in raw.get("ordered_pipe_list", []) if str(item).strip()]
            if not name or chain_type not in {"linear_chain", "conditional_chain", "branching", "branching_chain"}:
                self._append_pipe_diag(
                    code="X7B98",
                    severity="error",
                    boundary=boundary,
                    entry_id=name or "*",
                    message="Pipe-chain item requires name and valid chain_type",
                    details={"source_type": source_type},
                )
                continue
            if not ordered:
                self._append_pipe_diag(
                    code="X7B99",
                    severity="error",
                    boundary=boundary,
                    entry_id=name,
                    message="Pipe-chain item requires non-empty ordered_pipe_list",
                    details={"source_type": source_type},
                )
                continue

            # Fail-closed identity versioning (ADR-0151): a chain manifest item
            # must declare its version exactly; there is no silent default.
            chain_version = str(raw.get("version") or "").strip()
            if not chain_version:
                self._append_pipe_diag(
                    code="X7B97",
                    severity="error",
                    boundary=boundary,
                    entry_id=name,
                    message="Pipe-chain manifest item requires version",
                    details={"source_type": source_type},
                )
                continue

            missing = [pipe_name for pipe_name in ordered if pipe_name not in self._pipes]
            if missing:
                self._append_pipe_diag(
                    code="X7B64",
                    severity="error",
                    boundary=boundary,
                    entry_id=name,
                    message="Pipe-chain references unknown pipe(s)",
                    details={"missing_pipes": missing, "source_type": source_type},
                )
                continue

            branching_map = raw.get("branching_map")
            merge_strategy = str(raw.get("merge_strategy") or "map_by_branch").strip().lower()
            branch_order = [str(item).strip() for item in raw.get("branch_order", []) if str(item).strip()]

            if chain_type in {"branching", "branching_chain"}:
                if not isinstance(branching_map, Mapping) or not branching_map:
                    self._append_pipe_diag(
                        code="X7B97",
                        severity="error",
                        boundary=boundary,
                        entry_id=name,
                        message="branching chain requires non-empty branching_map",
                        details={"source_type": source_type},
                    )
                    continue
                if merge_strategy not in {"map_by_branch", "list_by_branch", "first_non_null"}:
                    self._append_pipe_diag(
                        code="X7B99",
                        severity="error",
                        boundary=boundary,
                        entry_id=name,
                        message="unsupported branching merge_strategy",
                        details={"source_type": source_type, "merge_strategy": merge_strategy},
                    )
                    continue
                branch_missing: list[str] = []
                for branch_id, branch_cfg in branching_map.items():
                    if not str(branch_id).strip() or not isinstance(branch_cfg, Mapping):
                        branch_missing.append(str(branch_id))
                        continue
                    branch_pipes = [
                        str(item).strip()
                        for item in branch_cfg.get("ordered_pipe_list", [])
                        if str(item).strip()
                    ]
                    if not branch_pipes:
                        branch_missing.append(str(branch_id))
                        continue
                    for pipe_name in branch_pipes:
                        if pipe_name not in self._pipes:
                            branch_missing.append(f"{branch_id}:{pipe_name}")
                if branch_missing:
                    self._append_pipe_diag(
                        code="X7B64",
                        severity="error",
                        boundary=boundary,
                        entry_id=name,
                        message="branching chain references invalid branch definitions or unknown pipe(s)",
                        details={"invalid_references": sorted(branch_missing), "source_type": source_type},
                    )
                    continue
                adapter = BranchingChainAdapter()
            elif chain_type == "conditional_chain":
                adapter = ConditionalChainAdapter()
            else:
                adapter = LinearChainAdapter()

            metadata_extensions = {
                "chain_name": name,
                "chain_version": chain_version,
                "chain_type": "branching" if chain_type in {"branching", "branching_chain"} else chain_type,
                "ordered_pipe_list": ordered,
                "conditions": list(raw.get("conditions") or []),
                "fallback_pipe": str(raw.get("fallback_pipe") or "").strip() or None,
                "branching_map": dict(branching_map or {}),
                "merge_strategy": merge_strategy,
                "branch_order": branch_order,
                "chain_contract": {
                    "category": "pipe_chain",
                    "name": name,
                    "version": chain_version,
                    "chain_type": "branching" if chain_type in {"branching", "branching_chain"} else chain_type,
                },
                "compatibility_contract": {
                    "compatibility_level": "stable",
                    "compatibility_override": None,
                    "compatibility_evaluator_inputs": {
                        "category": "pipe_chain",
                        "chain_name": name,
                        "version": chain_version,
                        "source_type": source_type,
                    },
                },
                "protection_contract": {"class": "overrideable"},
                "security_contract": {
                    "trust_level": trust_level,
                    "allow_cross_workspace": False,
                },
                "provenance_contract": {
                    "source_type": source_type,
                    "source_id": source_id,
                    "source_uri": f"{source_type}://pipe_chains/{name}",
                },
                "precedence_contract": {
                    "layer": "workspace_overlay" if source_type == "workspace" else "stdlib_default",
                    "source_type": source_type,
                    "no_override_protected_core": True,
                },
            }

            optimizer_contract = raw.get("optimizer_contract")
            if isinstance(optimizer_contract, Mapping):
                optimizer_version = str(optimizer_contract.get("optimizer_version") or "1.0").strip()
                optimizer_trace = list(optimizer_contract.get("optimizer_trace") or [])
                optimized_hop_list = [
                    str(item).strip()
                    for item in optimizer_contract.get("optimized_hop_list", [])
                    if str(item).strip()
                ]
                if optimizer_version != "1.0":
                    self._append_pipe_diag(
                        code="X7B99",
                        severity="error",
                        boundary=boundary,
                        entry_id=name,
                        message="unsupported optimizer_version for pipe-chain",
                        details={"optimizer_version": optimizer_version, "source_type": source_type},
                    )
                    continue
                if not isinstance(optimizer_trace, list):
                    self._append_pipe_diag(
                        code="X7B97",
                        severity="error",
                        boundary=boundary,
                        entry_id=name,
                        message="optimizer_trace must be a list",
                        details={"source_type": source_type},
                    )
                    continue
                unknown_optimized = [pipe for pipe in optimized_hop_list if pipe not in self._pipes]
                if unknown_optimized:
                    self._append_pipe_diag(
                        code="X7B64",
                        severity="error",
                        boundary=boundary,
                        entry_id=name,
                        message="optimized_hop_list references unknown pipes",
                        details={"unknown_pipes": unknown_optimized, "source_type": source_type},
                    )
                    continue
                optimizer_identity_hash = compute_optimizer_identity_hash(
                    chain_metadata=metadata_extensions,
                    optimized_chain_metadata={**metadata_extensions, "ordered_pipe_list": optimized_hop_list or ordered},
                    optimizer_trace=optimizer_trace,
                )
                metadata_extensions["optimizer_contract"] = {
                    "optimizer_version": optimizer_version,
                    "optimizer_trace": optimizer_trace,
                    "optimized_hop_list": optimized_hop_list or ordered,
                    "optimizer_identity_hash": optimizer_identity_hash,
                }
                metadata_extensions["optimized_compatibility_contract"] = {
                    "compatibility_level": "stable",
                    "compatibility_override": None,
                    "compatibility_evaluator_inputs": {
                        "category": "pipe_chain",
                        "chain_name": name,
                        "version": chain_version,
                        "optimizer_version": optimizer_version,
                        "source_type": source_type,
                    },
                }
            identity_contract = build_identity_contract(
                category="pipe_chains",
                name=f"{name}@{metadata_extensions['chain_version']}",
                namespace="workspace",
                adapter=adapter,
                metadata_extensions=metadata_extensions,
            )
            identity_contract["hash"] = compute_identity_hash(identity_contract.get("payload", {}))
            metadata_extensions["identity_contract"] = identity_contract

            chain_id = f"{name}@{metadata_extensions['chain_version']}"
            self._pipe_chains[chain_id] = adapter
            self._pipe_chain_metadata[chain_id] = metadata_extensions
            self._pipe_chain_caps[chain_id] = PipeChainCapabilityContract(
                tags=("x13.4", chain_type),
                allowed_chain_types=("linear_chain", "conditional_chain", "branching"),
            )

    def _ingest_pipe_manifest(
        self,
        *,
        manifest: Mapping[str, Any],
        source_type: str,
        layer: str,
        source_id: str,
        boundary: str,
        trust_level: str,
        root_hint: str | None = None,
    ) -> None:
        items = manifest.get("pipes") if isinstance(manifest, Mapping) else None
        if not isinstance(items, list):
            self._append_pipe_diag(
                code="X7B90",
                severity="error",
                boundary=boundary,
                entry_id="*",
                message="Pipe manifest must define a list under 'pipes'",
                details={"source_type": source_type},
            )
            return

        for raw in items:
            if not isinstance(raw, Mapping):
                self._append_pipe_diag(
                    code="X7B91",
                    severity="error",
                    boundary=boundary,
                    entry_id="*",
                    message="Pipe manifest item must be a mapping",
                    details={"source_type": source_type, "item": str(raw)},
                )
                continue

            name = str(raw.get("name", "")).strip()
            module_name = str(raw.get("module", "")).strip()
            factory_name = str(raw.get("factory", "")).strip()

            if not name or not module_name or not factory_name:
                self._append_pipe_diag(
                    code="X7B92",
                    severity="error",
                    boundary=boundary,
                    entry_id=name or "*",
                    message="Pipe manifest item requires name/module/factory",
                    details={"source_type": source_type},
                )
                continue

            try:
                module = import_module(module_name)
                factory = getattr(module, factory_name)
                adapter = _coerce_pipe_adapter(factory)
                caps = _coerce_pipe_capabilities(raw.get("capabilities"))

                metadata_extensions = _build_pipe_metadata_extensions(
                    name=name,
                    adapter=adapter,
                    # Fail-closed (ADR-0151): a pipe manifest item must declare
                    # its version; absence fails the item through X7B93.
                    version=str(raw.get("version") or ""),
                    source_type=source_type,
                    layer=layer,
                    source_id=source_id,
                    source_uri=f"{module_name}:{factory_name}",
                    trust_level=trust_level,
                    provenance_extras={
                        "module": module_name,
                        "factory": factory_name,
                        "path": root_hint or "",
                        "version": str(raw.get("version") or ""),
                    },
                    governance_payload=raw.get("governance") if isinstance(raw.get("governance"), Mapping) else {
                        "governance": {},
                        "compatibility": {},
                        "metadata": {"source_type": source_type, "module": module_name},
                    },
                )

                if not self._pipe_precedence_allows(
                    name=name,
                    source_type=source_type,
                    incoming_metadata=metadata_extensions,
                    boundary=boundary,
                ):
                    continue

                if source_type == "workspace":
                    self.with_workspace_entry(
                        name,
                        workspace_category="pipes",
                        adapter=adapter,
                        capabilities=caps,
                        metadata_extensions=metadata_extensions,
                        # Fail-closed (ADR-0151): absent manifest version reaches
                        # the workspace registry unversioned and fails X7B93.
                        identity_version=str(raw.get("version") or "").strip() or None,
                        source="workspace_manifest",
                        boundary=boundary,
                    )
                else:
                    self.with_pipe_entry(name, adapter, metadata_extensions=metadata_extensions)
                    if caps is not None:
                        self.with_pipe_capabilities(name, caps)
            except Exception as exc:
                self._append_pipe_diag(
                    code="X7B93",
                    severity="error",
                    boundary=boundary,
                    entry_id=name or "*",
                    message=f"Failed to ingest pipe manifest item '{name or '<unnamed>'}'",
                    details={
                        "source_type": source_type,
                        "module": module_name,
                        "factory": factory_name,
                        "cause": str(exc),
                    },
                )

    def _pipe_precedence_allows(
        self,
        *,
        name: str,
        source_type: str,
        incoming_metadata: Mapping[str, Any],
        boundary: str,
    ) -> bool:
        existing_metadata = self._pipe_metadata.get(name)
        if not isinstance(existing_metadata, Mapping):
            return True

        existing_protection = normalize_protection_contract(existing_metadata.get("protection_contract"))
        existing_class = str(existing_protection.get("class") or "").strip().lower()
        if existing_class != "protected_core":
            return True

        if source_type in {"workspace", "plugin"}:
            self._append_pipe_diag(
                code="X7B94",
                severity="error",
                boundary=boundary,
                entry_id=name,
                message="Protected-core pipe precedence blocks workspace/plugin override",
                details={
                    "name": name,
                    "source_type": source_type,
                    "existing_protection_class": existing_class,
                },
            )
            return False

        return True

    def _append_pipe_diag(
        self,
        *,
        code: str,
        severity: str,
        boundary: str,
        entry_id: str,
        message: str,
        details: Mapping[str, Any] | None = None,
    ) -> None:
        self.boundary_diagnostics.append(
            {
                "code": code,
                "severity": severity,
                "boundary": boundary,
                "category": "pipes",
                "entry_id": entry_id,
                "message": message,
                "details": dict(details or {}),
            }
        )
        self.boundary_diagnostics.sort(
            key=lambda item: (item.get("code", ""), item.get("entry_id", ""), item.get("message", ""))
        )

    def with_registry(
        self,
        category_name: str,
        registry: RuntimeRegistry[Any, Any],
    ) -> RuntimeRegistryHubBuilder:
        """Register a category registry directly (including plugin categories)."""
        assert_runtime_registry(registry, category_name)
        self._category_registries[category_name] = registry
        return self

    def with_ensemble_ecosystem_loaders(
        self,
        *,
        provider_bundle_roots: list[str] | None = None,
        persona_bundle_roots: list[str] | None = None,
        scena_bundle_roots: list[str] | None = None,
        workspace_roots: list[str] | None = None,
        load_provider_adapters: bool = False,
    ) -> RuntimeRegistryHubBuilder:
        """Ingest ensemble ecosystem bundles into hub-visible categories.

        This method is additive and opt-in so existing runtime admission and
        precedence behavior remains unchanged by default.
        """

        from pathlib import Path

        from chorais.runtime.runtime_classes import to_canonical_dict
        from ensemble.personas.loader import PersonaBundleLoader
        from ensemble.providers.loader import ProviderBundleLoader
        from ensemble.scena_library.loader import ScenaLibraryLoader
        from ensemble.workspace.loader import WorkspaceAssetLoader

        provider_loader = ProviderBundleLoader(
            bundle_roots=[Path(item) for item in provider_bundle_roots] if provider_bundle_roots else None
        )
        persona_loader = PersonaBundleLoader(
            bundle_roots=[Path(item) for item in persona_bundle_roots] if persona_bundle_roots else None
        )
        scena_loader = ScenaLibraryLoader(
            bundle_roots=[Path(item) for item in scena_bundle_roots] if scena_bundle_roots else None
        )
        workspace_loader = WorkspaceAssetLoader(
            workspace_roots=[Path(item) for item in workspace_roots] if workspace_roots else None
        )

        provider_loader.load()
        persona_loader.load()
        scena_loader.load()
        workspace_loader.load()

        for persona_id in persona_loader.list_persona_ids():
            record = persona_loader.get_persona(persona_id)
            self.with_persona(persona_id, to_canonical_dict(record.metadata))

        for provider_id in provider_loader.list_provider_ids():
            record = provider_loader.get_provider(provider_id)
            caps = record.metadata.capabilities
            self._provider_caps[provider_id] = ProviderCapabilities(
                supports_streaming=caps.supports_streaming,
                supports_batch=caps.supports_batch,
                supported_models=tuple(caps.supported_models),
                metadata=dict(caps.metadata),
                supports_tools=caps.supports_tools,
                supports_vision=caps.supports_vision,
            )
            if load_provider_adapters:
                try:
                    self.with_provider(
                        provider_id,
                        provider_loader.load_adapter(provider_id),
                        identity_version=str(record.metadata.version),
                    )
                except Exception as exc:
                    self.boundary_diagnostics.append(
                        {
                            "code": "X10N2_PROVIDER_ADAPTER_LOAD",
                            "severity": "warning",
                            "boundary": "ensemble_provider_loader",
                            "category": "providers",
                            "entry_id": provider_id,
                            "message": "Provider adapter failed to load from ensemble bundle",
                            "details": {"cause": str(exc)},
                        }
                    )

            self.with_workspace_entry(
                f"provider_bundle:{provider_id}",
                workspace_category="providers",
                adapter=to_canonical_dict(record.metadata),
                identity_version=str(record.metadata.version),
                source="ensemble_loader",
                boundary="ensemble_provider_loader",
            )

        for template_id in scena_loader.list_template_ids():
            template = scena_loader.get_template(template_id)
            self.with_workspace_entry(
                f"scena_template:{template_id}",
                workspace_category="pipes",
                adapter=to_canonical_dict(template),
                identity_version=scena_loader.template_identity_version(template_id),
                source="ensemble_loader",
                boundary="ensemble_scena_loader",
            )

        for macro_id in scena_loader.list_macro_ids():
            macro = scena_loader.get_macro(macro_id)
            self.with_workspace_entry(
                f"scena_macro:{macro_id}",
                workspace_category="pipes",
                adapter=to_canonical_dict(macro),
                identity_version=scena_loader.macro_identity_version(macro_id),
                source="ensemble_loader",
                boundary="ensemble_scena_loader",
            )

        self.with_workspace_assets(workspace_roots=workspace_roots)

        self.precedence_metadata["ensemble_loader"] = _authoritative_precedence_metadata(
            layer="workspace_overlay",
            source_type="plugin",
            overlay_depth=3,
            override_flags={"dynamic": False},
        )
        return self

    def with_workspace_assets(
        self,
        *,
        workspace_roots: list[str] | None = None,
        load_provider_adapters: bool = False,
    ) -> RuntimeRegistryHubBuilder:
        """Load workspace asset manifests and register canonical workspace entries."""

        from pathlib import Path

        from chorais.runtime.runtime_classes import to_canonical_dict
        from ensemble.workspace.loader import WorkspaceAssetLoader

        workspace_loader = WorkspaceAssetLoader(
            workspace_roots=[Path(item) for item in workspace_roots] if workspace_roots else None
        )
        workspace_loader.load()
        snapshot = workspace_loader.snapshot()

        for record in snapshot.personas:
            payload = to_canonical_dict(record.payload)
            persona_id = str(payload.get("persona_id") or record.asset_id)
            self.with_persona(persona_id, payload)
            self.with_workspace_entry(
                f"workspace_persona:{persona_id}",
                workspace_category="personas",
                adapter=payload,
                # Fail-closed (ADR-0151): absent manifest version fails at
                # workspace-registry registration.
                identity_version=str(payload.get("version") or "").strip() or None,
                source="workspace_manifest",
                boundary="workspace_asset_loader",
            )

        for record in snapshot.providers:
            payload = to_canonical_dict(record.payload)
            provider_id = str(payload.get("provider_id") or record.asset_id)
            self.with_workspace_entry(
                f"workspace_provider:{provider_id}",
                workspace_category="providers",
                adapter=payload,
                identity_version=str(payload.get("version") or "").strip() or None,
                source="workspace_manifest",
                boundary="workspace_asset_loader",
            )

            capabilities = payload.get("capabilities")
            if isinstance(capabilities, Mapping):
                self._provider_caps[provider_id] = ProviderCapabilities(
                    supports_streaming=bool(capabilities.get("supports_streaming", False)),
                    supports_batch=bool(capabilities.get("supports_batch", False)),
                    supported_models=tuple(capabilities.get("supported_models") or ()),
                    metadata=dict(capabilities.get("metadata") or {}),
                    supports_tools=bool(capabilities.get("supports_tools", False)),
                    supports_vision=bool(capabilities.get("supports_vision", False)),
                )

            if load_provider_adapters:
                adapter_ref = payload.get("adapter")
                if isinstance(adapter_ref, Mapping):
                    entrypoint = str(adapter_ref.get("entrypoint", "")).strip()
                    if ":" in entrypoint:
                        module_name, factory_name = entrypoint.split(":", 1)
                        try:
                            module = import_module(module_name)
                            factory = getattr(module, factory_name)
                            adapter = factory() if isinstance(factory, type) else factory
                            self.with_provider(provider_id, adapter)
                        except Exception as exc:
                            self.boundary_diagnostics.append(
                                {
                                    "code": "X10N3_WORKSPACE_PROVIDER_ADAPTER_LOAD",
                                    "severity": "warning",
                                    "boundary": "workspace_asset_loader",
                                    "category": "providers",
                                    "entry_id": provider_id,
                                    "message": "Workspace provider adapter failed to load",
                                    "details": {"cause": str(exc)},
                                }
                            )

        for record in snapshot.pipes:
            payload = to_canonical_dict(record.payload)
            name = str(payload.get("name") or record.asset_id)
            module_name = str(payload.get("module", "")).strip()
            factory_name = str(payload.get("factory", "")).strip()
            if not module_name or not factory_name:
                self._append_pipe_diag(
                    code="X10N3W01",
                    severity="warning",
                    boundary="workspace_asset_loader",
                    entry_id=name,
                    message="Workspace pipe requires module/factory for runtime materialization",
                    details={"source": str(record.metadata_path)},
                )
            else:
                try:
                    module = import_module(module_name)
                    factory = getattr(module, factory_name)
                    adapter = _coerce_pipe_adapter(factory)
                    caps = _coerce_pipe_capabilities(payload.get("capabilities"))
                    self.with_workspace_entry(
                        name,
                        workspace_category="pipes",
                        adapter=adapter,
                        capabilities=caps,
                        identity_version=str(payload.get("version") or "").strip() or None,
                        source="workspace_manifest",
                        boundary="workspace_asset_loader",
                    )
                except Exception as exc:
                    self._append_pipe_diag(
                        code="X10N3W02",
                        severity="warning",
                        boundary="workspace_asset_loader",
                        entry_id=name,
                        message="Workspace pipe failed to load",
                        details={"source": str(record.metadata_path), "cause": str(exc)},
                    )

        for record in snapshot.scena_templates:
            payload = to_canonical_dict(record.payload)
            template_id = str(payload.get("template_id") or record.asset_id)
            self.with_workspace_entry(
                f"workspace_scena_template:{template_id}",
                workspace_category="scena_templates",
                adapter=payload,
                identity_version=str(payload.get("version") or "").strip() or None,
                source="workspace_manifest",
                boundary="workspace_asset_loader",
            )

        for record in snapshot.assemblies:
            payload = to_canonical_dict(record.payload)
            assembly_id = str(payload.get("assembly_id") or record.asset_id)
            self.with_workspace_entry(
                f"workspace_assembly:{assembly_id}",
                workspace_category="assemblies",
                adapter=payload,
                identity_version=str(payload.get("version") or "").strip() or None,
                source="workspace_manifest",
                boundary="workspace_asset_loader",
            )

        self.precedence_metadata["workspace_assets"] = _authoritative_precedence_metadata(
            layer="workspace_overlay",
            source_type="workspace",
            overlay_depth=4,
            override_flags={"dynamic": False},
        )
        return self

    def with_plugin_bundles(
        self,
        *,
        provider_bundle_roots: list[str] | None = None,
        persona_bundle_roots: list[str] | None = None,
        scena_bundle_roots: list[str] | None = None,
        load_provider_adapters: bool = False,
    ) -> RuntimeRegistryHubBuilder:
        """Alias for bundle-style plugin ingestion through ensemble loaders."""

        return self.with_ensemble_ecosystem_loaders(
            provider_bundle_roots=provider_bundle_roots,
            persona_bundle_roots=persona_bundle_roots,
            scena_bundle_roots=scena_bundle_roots,
            load_provider_adapters=load_provider_adapters,
        )

    def with_workspace_overlays(
        self,
        *,
        workspace_roots: list[str] | None = None,
        load_provider_adapters: bool = False,
    ) -> RuntimeRegistryHubBuilder:
        """Alias for workspace overlay ingestion over existing layers."""

        return self.with_workspace_assets(
            workspace_roots=workspace_roots,
            load_provider_adapters=load_provider_adapters,
        )

    # ------------------------------------------------------------------
    # Auto-admission
    # ------------------------------------------------------------------

    def ingest(
        self,
        group_prefix: str = "chorus",
        override_precedence: Literal["static", "dynamic"] = "static",
        local_development_plugins: Mapping[str, Mapping[str, Any]] | None = None,
    ) -> RuntimeRegistryHubBuilder:
        """Auto-load adapters via installed entry points.

        Scans ``{group_prefix}.providers``, ``{group_prefix}.memory``,
        ``{group_prefix}.safety``, and ``{group_prefix}.pipes``.
        Admitted adapters fill in only the names
        not already present from manual ``with_*`` calls.

        Admission errors are collected in ``admission_errors`` and do not
        raise from this method.

        Args:
            group_prefix: Entry point group prefix. Defaults to ``"chorus".
            local_development_plugins: Optional I-11 loader policy for
                explicitly authorised local-development plugins (forwarded to
                the provider entry-point loader).
        """
        loader = RegistryExtensionLoader(
            group_prefix=group_prefix,
            local_development_plugins=local_development_plugins,
        )
        category_loader = RegistryCategoryLoader(group_prefix=group_prefix)

        loader.ingest_entry_points()
        category_loader.ingest_entry_points()

        self._admission_errors = loader.load_errors + category_loader.load_errors
        self.boundary_diagnostics = sorted(
            [*loader.boundary_diagnostics, *category_loader.boundary_diagnostics],
            key=lambda item: (item.get("code", ""), item.get("entry_id", ""), item.get("message", "")),
        )
        self.precedence_diagnostics = sorted(
            [*loader.precedence_diagnostics],
            key=lambda item: (
                item.get("category", ""),
                item.get("entry_name", ""),
                item.get("precedence_layer", ""),
            ),
        )
        self.governance_diagnostics = sorted(
            [*loader.governance_diagnostics, *category_loader.governance_diagnostics],
            key=lambda item: (
                item.get("category", ""),
                item.get("entry_name", ""),
                item.get("severity", ""),
            ),
        )
        self.shim_diagnostics = sorted(
            [*loader.shim_diagnostics, *category_loader.shim_diagnostics],
            key=lambda item: (
                item.get("category", ""),
                item.get("entry_name", ""),
                item.get("severity", ""),
                item.get("code", ""),
            ),
        )
        self.federation_diagnostics = sorted(
            [*loader.federation_diagnostics, *category_loader.federation_diagnostics],
            key=lambda item: (
                item.get("category", ""),
                item.get("entry_name", ""),
                item.get("severity", ""),
                item.get("code", ""),
            ),
        )

        for name, adapter in loader.providers.items():
            if override_precedence == "dynamic" or name not in self._providers:
                self._providers[name] = adapter
                self._provider_versions[name] = loader.entry_point_versions[name]
            self.precedence_metadata[f"provider:{name}"] = _authoritative_precedence_metadata(
                layer="loader_admission" if override_precedence == "dynamic" else "runtime_registry_hub",
                source_type="entry_point",
                overlay_depth=1,
                override_flags={"dynamic": override_precedence == "dynamic"},
            )

        for name, adapter in loader.memory.items():
            if override_precedence == "dynamic" or name not in self._memory:
                self._memory[name] = adapter
                self._memory_versions[name] = loader.entry_point_versions[name]
            self.precedence_metadata[f"memory:{name}"] = _authoritative_precedence_metadata(
                layer="loader_admission" if override_precedence == "dynamic" else "runtime_registry_hub",
                source_type="entry_point",
                overlay_depth=1,
                override_flags={"dynamic": override_precedence == "dynamic"},
            )

        for name, adapter in loader.safety.items():
            if override_precedence == "dynamic" or name not in self._safety:
                self._safety[name] = adapter
                self._safety_versions[name] = loader.entry_point_versions[name]
            self.precedence_metadata[f"safety:{name}"] = _authoritative_precedence_metadata(
                layer="loader_admission" if override_precedence == "dynamic" else "runtime_registry_hub",
                source_type="entry_point",
                overlay_depth=1,
                override_flags={"dynamic": override_precedence == "dynamic"},
            )

        for name, adapter in loader.pipes.items():
            if override_precedence == "dynamic" or name not in self._pipes:
                self._pipes[name] = adapter
            caps = loader.pipe_capabilities.get(name)
            if caps is not None and (override_precedence == "dynamic" or name not in self._pipe_caps):
                self._pipe_caps[name] = caps
            metadata = loader.pipe_metadata.get(name)
            if metadata is not None and (override_precedence == "dynamic" or name not in self._pipe_metadata):
                self._pipe_metadata[name] = metadata
            self.precedence_metadata[f"pipe:{name}"] = _authoritative_precedence_metadata(
                layer="plugin_override" if override_precedence == "dynamic" else "runtime_registry_hub",
                source_type="plugin",
                overlay_depth=1,
                override_flags={"dynamic": override_precedence == "dynamic"},
            )

        for run_id, scena in loader.scenas.items():
            if override_precedence == "dynamic" or run_id not in self._scenas:
                self._scenas[run_id] = scena
            caps = loader.scena_capabilities.get(run_id)
            if caps is not None and (override_precedence == "dynamic" or run_id not in self._scena_caps):
                self._scena_caps[run_id] = caps
            metadata = loader.scena_metadata.get(run_id)
            if metadata is not None and (override_precedence == "dynamic" or run_id not in self._scena_metadata):
                self._scena_metadata[run_id] = metadata
            self.precedence_metadata[f"scena:{run_id}"] = _authoritative_precedence_metadata(
                layer="plugin_override" if override_precedence == "dynamic" else "runtime_registry_hub",
                source_type="plugin",
                overlay_depth=1,
                override_flags={"dynamic": override_precedence == "dynamic"},
            )

        for category, registry in category_loader.registries.items():
            if override_precedence == "dynamic" or category not in self._category_registries:
                self._category_registries[category] = registry

        self._evaluate_loader_admission_precedence_authoritative(override_precedence=override_precedence)

        return self

    def _evaluate_loader_admission_precedence_authoritative(self, *, override_precedence: str) -> None:
        categories = (
            ("provider", self._providers),
            ("memory", self._memory),
            ("safety", self._safety),
            ("pipe", self._pipes),
            ("scena", self._scenas),
        )
        engine = PrecedenceArbitrationEngine()
        for category, bucket in categories:
            for name in sorted(bucket):
                if override_precedence == "dynamic":
                    candidate_entries = [
                        {
                            "entry_name": name,
                            "layer": "loader_admission",
                            "source_type": "entry_point",
                            "provenance_source": "entry_point",
                            "security_trust_level": "authorized",
                            "compatibility_status": "compatible",
                        }
                    ]
                else:
                    candidate_entries = [
                        {
                            "entry_name": name,
                            "layer": "runtime_registry_hub",
                            "source_type": "workspace",
                            "provenance_source": "workspace",
                            "security_trust_level": "authorized",
                            "compatibility_status": "compatible",
                        },
                        {
                            "entry_name": name,
                            "layer": "loader_admission",
                            "source_type": "entry_point",
                            "provenance_source": "entry_point",
                            "security_trust_level": "authorized",
                            "compatibility_status": "compatible",
                        },
                    ]
                signals = [
                    EvaluatorSignal(
                        evaluator_name="precedence",
                        diagnostics=(),
                        provider_id=None,
                        persona_id=None,
                        node_id=None,
                        transformed_subject=entry,
                    )
                    for entry in candidate_entries
                ]
                metadata = EvaluatorMetadata(provenance_metadata={"source_type": "workspace"})
                context = EvaluatorContext(
                    workspace_id=f"runtime_hub_admission:{category}",
                    posture="authoritative",
                    security_level="enforced",
                    federated_context={"precedence_policy": "authoritative"},
                )
                result = engine.arbitrate(signals=signals, metadata=metadata, context=context)
                if result.terminal_state != PrecedenceResultState.DOMINANT or result.authoritative_outcome is None:
                    self._precedence_diagnostics.append(
                        {
                            "category": category,
                            "entry_name": name,
                            "precedence_layer": "runtime_hub_admission",
                            "terminal_state": result.terminal_state.value,
                            "diagnostics": dict(result.diagnostic_details),
                        }
                    )
                    raise RuntimeError(
                        "Runtime registry admission blocked by authoritative precedence conflict "
                        f"for {category}:{name} in runtime_hub_admission: {result.terminal_state}. "
                        f"Diagnostics: {result.diagnostic_details}"
                    )

    @property
    def admission_errors(self) -> list[RegistryAdmissionError]:
        """Entry point errors from the most recent ``ingest()`` call."""
        return list(self._admission_errors)

    def _authoritative_gate_for_manual_registration(
        self,
        *,
        entry_id: str,
        category: str,
        adapter: Any,
        capabilities: Any | None,
        metadata_extensions: Mapping[str, Any] | None,
    ) -> dict[str, Any]:
        payload = {
            "category": category,
            "source_type": "workspace",
            "admission_mechanism": "runtime_hub_builder",
            "version": "1.0.0",
            "metadata": {
                # Phase 1: authoritative gate requires a concrete entry_point marker.
                "entry_point": entry_id,
                "adapter_type": type(adapter).__name__,
                "has_capabilities": capabilities is not None,
                "metadata_extensions": dict(metadata_extensions or {}),
            },
            "provenance_chain": [
                {
                    "source": "runtime_hub_builder",
                    "entry_id": entry_id,
                    "category": category,
                }
            ],
            "signature_status": "verified",
            # PC-4 (V-C3/U-4): "registry-hub" is a declared legacy-bootstrap
            # designation (chorais.designation), NOT an Authority Domain or
            # trust authority. Token retained unchanged — retiring it would
            # alter trust classification (excluded). Designation grants nothing.
            "signature_authority": "registry-hub",
            "signature_revoked": False,
            "signature_expired": False,
        }
        gate_result = run_admission_security_gate_authoritative(
            entry_id=entry_id,
            payload=payload,
            provenance={
                "source": "runtime_hub_builder",
                "source_type": "workspace",
                "source_uri": f"workspace://runtime_hub_builder/{category}/{entry_id}",
            },
        )
        if not gate_result.accepted:
            raise RuntimeError(
                gate_result.rejection_reason
                or f"authoritative loader security gate rejected {category}:{entry_id}"
            )
        return dict(gate_result.security_metadata)

    def _operational_manual_security_contract(
        self,
        *,
        security_metadata: Mapping[str, Any],
    ) -> dict[str, Any]:
        # G3-T2 governance schema version convergence: manual registry-builder
        # entries must emit the canonical operational security contract shape
        # expected by registry-resolution evaluators.
        signature_status = str(security_metadata.get("signature_status") or "").strip().lower()
        if signature_status in {"", "missing", "unverified"}:
            signature_status = "verified"
        return {
            **dict(security_metadata),
            "trust_level": str(security_metadata.get("trust_level") or "authorized"),
            "asset_trust_levels": dict(security_metadata.get("asset_trust_levels") or {}),
            "workspace_id": str(security_metadata.get("workspace_id") or "workspace"),
            "provenance_trust_minimum": str(
                security_metadata.get("provenance_trust_minimum") or "authorized"
            ),
            "immutable_subject": bool(security_metadata.get("immutable_subject", True)),
            "allow_promotion": bool(security_metadata.get("allow_promotion", True)),
            "allow_retrieval": bool(security_metadata.get("allow_retrieval", True)),
            "allow_replay": bool(security_metadata.get("allow_replay", True)),
            "allow_cross_workspace": bool(security_metadata.get("allow_cross_workspace", False)),
            "allow_remote_execution": bool(security_metadata.get("allow_remote_execution", False)),
            "allowed_postures": list(
                security_metadata.get("allowed_postures")
                or ["open", "restricted", "hardened", "isolated", "audit", "production"]
            ),
            "signature_status": signature_status,
            # PC-4 (V-C3/U-4): "registry-hub" default is a declared legacy-
            # bootstrap designation (chorais.designation), retained unchanged
            # (trust semantics unchanged); designation grants nothing.
            "trust_authority": str(
                security_metadata.get("trust_authority")
                or security_metadata.get("federation_trust_anchor")
                or "registry-hub"
            ),
            "trust_version": str(security_metadata.get("trust_version") or "1.0.0"),
        }

    # ------------------------------------------------------------------
    # Build
    # ------------------------------------------------------------------

    def build(self) -> RuntimeRegistryHub:
        """Construct and return an immutable ``RuntimeRegistryHub``.

        All manually-registered and admitted adapters are committed to
        their respective category registries.  Capabilities are applied
        after all adapters are registered so that capability lookups work
        regardless of registration order.
        """
        providers_reg = ProviderRegistry()
        for name, adapter in self._providers.items():
            security_metadata = self._operational_manual_security_contract(
                security_metadata=self._authoritative_gate_for_manual_registration(
                entry_id=name,
                category="provider",
                adapter=adapter,
                capabilities=self._provider_caps.get(name),
                metadata_extensions=None,
                )
            )
            providers_reg.register(
                name,
                adapter,
                capabilities=self._provider_caps.get(name),
                identity_version=self._provider_versions.get(name),
                boundary="runtime_hub_builder",
                source="hub_builder",
                metadata_extensions={
                    "protection_contract": {
                        "class": protection_class_for_entry(
                            category="providers", name=name, version=self._provider_versions.get(name)
                        )
                    },
                    "precedence_contract": self.precedence_metadata.get(f"provider:{name}", {}),
                    "security_contract": security_metadata,
                    "provenance_contract": {
                        "source_type": "workspace",
                        "source_id": f"runtime_hub_builder:provider:{name}",
                        "source_uri": f"workspace://runtime_hub_builder/provider/{name}",
                        "provenance_chain": [f"runtime_hub_builder:provider:{name}"],
                    },
                    "version_contract": {"schema_version": "1.0.0"},
                },
            )

        memory_reg = MemoryRegistry()
        for name, adapter in self._memory.items():
            security_metadata = self._operational_manual_security_contract(
                security_metadata=self._authoritative_gate_for_manual_registration(
                entry_id=name,
                category="memory",
                adapter=adapter,
                capabilities=self._memory_caps.get(name),
                metadata_extensions=None,
                )
            )
            memory_reg.register(
                name,
                adapter,
                capabilities=self._memory_caps.get(name),
                identity_version=self._memory_versions.get(name),
                boundary="runtime_hub_builder",
                source="hub_builder",
                metadata_extensions={
                    "protection_contract": {
                        "class": protection_class_for_entry(
                            category="memory", name=name, version=self._memory_versions.get(name)
                        )
                    },
                    "precedence_contract": self.precedence_metadata.get(f"memory:{name}", {}),
                    "security_contract": security_metadata,
                    "provenance_contract": {
                        "source_type": "workspace",
                        "source_id": f"runtime_hub_builder:memory:{name}",
                        "source_uri": f"workspace://runtime_hub_builder/memory/{name}",
                        "provenance_chain": [f"runtime_hub_builder:memory:{name}"],
                    },
                    "version_contract": {"schema_version": "1.0.0"},
                },
            )

        safety_reg = SafetyRegistry()
        for name, pipeline in self._safety.items():
            security_metadata = self._operational_manual_security_contract(
                security_metadata=self._authoritative_gate_for_manual_registration(
                entry_id=name,
                category="safety",
                adapter=pipeline,
                capabilities=self._safety_caps.get(name),
                metadata_extensions=None,
                )
            )
            safety_reg.register(
                name,
                pipeline,
                capabilities=self._safety_caps.get(name),
                identity_version=self._safety_versions.get(name),
                boundary="runtime_hub_builder",
                source="hub_builder",
                metadata_extensions={
                    "precedence_contract": self.precedence_metadata.get(f"safety:{name}", {}),
                    "security_contract": security_metadata,
                    "provenance_contract": {
                        "source_type": "workspace",
                        "source_id": f"runtime_hub_builder:safety:{name}",
                        "source_uri": f"workspace://runtime_hub_builder/safety/{name}",
                        "provenance_chain": [f"runtime_hub_builder:safety:{name}"],
                    },
                    "version_contract": {"schema_version": "1.0.0"},
                },
            )

        persona_reg = PersonaRegistry()
        for name, payload in self._personas.items():
            security_metadata = self._operational_manual_security_contract(
                security_metadata=self._authoritative_gate_for_manual_registration(
                entry_id=name,
                category="persona",
                adapter=payload,
                capabilities=self._persona_caps.get(name),
                metadata_extensions=payload,
                )
            )
            persona_reg.register(
                name,
                payload,
                capabilities=self._persona_caps.get(name),
                identity_version=self._persona_versions.get(name),
                boundary="runtime_hub_builder",
                source="hub_builder",
                metadata_extensions={
                    "protection_contract": {
                        "class": protection_class_for_entry(
                            category="personas", name=name, version=self._persona_versions.get(name)
                        )
                    },
                    "precedence_contract": self.precedence_metadata.get(f"persona:{name}", {}),
                    "security_contract": security_metadata,
                    "provenance_contract": {
                        "source_type": "workspace",
                        "source_id": f"runtime_hub_builder:persona:{name}",
                        "source_uri": f"workspace://runtime_hub_builder/persona/{name}",
                        "provenance_chain": [f"runtime_hub_builder:persona:{name}"],
                    },
                    "version_contract": {"schema_version": "1.0.0"},
                },
            )

        cluster_reg = ClusterRegistry()
        for name, payload in self._clusters.items():
            security_metadata = self._operational_manual_security_contract(
                security_metadata=self._authoritative_gate_for_manual_registration(
                entry_id=name,
                category="cluster",
                adapter=payload,
                capabilities=self._cluster_caps.get(name),
                metadata_extensions=payload,
                )
            )
            cluster_reg.register(
                name,
                payload,
                capabilities=self._cluster_caps.get(name),
                identity_version=self._cluster_versions.get(name),
                boundary="runtime_hub_builder",
                source="hub_builder",
                metadata_extensions={
                    "protection_contract": {
                        "class": protection_class_for_entry(
                            category="clusters", name=name, version=self._cluster_versions.get(name)
                        )
                    },
                    "precedence_contract": self.precedence_metadata.get(f"cluster:{name}", {}),
                    "security_contract": security_metadata,
                    "provenance_contract": {
                        "source_type": "workspace",
                        "source_id": f"runtime_hub_builder:cluster:{name}",
                        "source_uri": f"workspace://runtime_hub_builder/cluster/{name}",
                        "provenance_chain": [f"runtime_hub_builder:cluster:{name}"],
                    },
                    "version_contract": {"schema_version": "1.0.0"},
                },
            )

        pipe_reg = PipeRegistry()
        for name, adapter in self._pipes.items():
            metadata_extensions = dict(self._pipe_metadata.get(name, {}))
            security_metadata = self._operational_manual_security_contract(
                security_metadata=self._authoritative_gate_for_manual_registration(
                entry_id=name,
                category="pipe",
                adapter=adapter,
                capabilities=self._pipe_caps.get(name),
                metadata_extensions=metadata_extensions,
                )
            )
            metadata_extensions.setdefault(
                "precedence_contract",
                self.precedence_metadata.get(f"pipe:{name}", {}),
            )
            metadata_extensions.setdefault(
                "protection_contract",
                {
                    "class": protection_class_for_entry(
                        category="pipes", name=name, version=self._pipe_versions.get(name)
                    )
                },
            )
            metadata_extensions.setdefault("security_contract", security_metadata)
            metadata_extensions.setdefault(
                "provenance_contract",
                {
                    "source_type": "workspace",
                    "source_id": f"runtime_hub_builder:pipe:{name}",
                    "source_uri": f"workspace://runtime_hub_builder/pipe/{name}",
                    "provenance_chain": [f"runtime_hub_builder:pipe:{name}"],
                },
            )
            metadata_extensions.setdefault("version_contract", {"schema_version": "1.0.0"})
            pipe_reg.register(
                name,
                adapter,
                capabilities=self._pipe_caps.get(name),
                identity_version=self._pipe_versions.get(name),
                boundary="runtime_hub_builder",
                source="hub_builder",
                metadata_extensions=metadata_extensions,
            )
            if "." not in name:
                pipe_reg.attach_diagnostic(
                    {
                        "code": "X7B02",
                        "severity": "warning",
                        "boundary": "runtime_hub_builder",
                        "category": "pipe",
                        "entry_id": name,
                        "message": "Pipe names should be namespace-qualified",
                        "details": {"name": name},
                    }
                )

        pipe_chains_reg = PipeChainRegistry()
        for name, adapter in self._pipe_chains.items():
            metadata_extensions = dict(self._pipe_chain_metadata.get(name, {}))
            if not self._chain_precedence_allows(
                name=name,
                metadata_extensions=metadata_extensions,
                boundary="runtime_hub_builder",
            ):
                continue
            pipe_chains_reg.register(
                name,
                adapter,
                capabilities=self._pipe_chain_caps.get(name),
                boundary="runtime_hub_builder",
                source="hub_builder",
                metadata_extensions=metadata_extensions,
            )

        workspace_reg = self._category_registries.get("workspace", self._workspace_registry)
        workspace_entries = []
        iter_entries = getattr(workspace_reg, "iter_entries", None)
        if callable(iter_entries):
            workspace_entries = list(iter_entries())

        for ws_entry in workspace_entries:
            ws_name = str(getattr(ws_entry, "id", ""))
            if not ws_name:
                continue
            ws_meta = getattr(ws_entry, "metadata_extensions", {})
            if not isinstance(ws_meta, dict):
                continue
            ws_category = str(ws_meta.get("workspace_category", "")).strip().lower()
            adapter_cfg = getattr(ws_entry, "adapter_config", {})
            stored_adapter = adapter_cfg.get("adapter") if isinstance(adapter_cfg, dict) else None
            if isinstance(stored_adapter, WorkspaceStoredAdapter):
                adapter = stored_adapter.adapter
                ws_category = stored_adapter.workspace_category or ws_category
            else:
                adapter = stored_adapter
            caps = ws_meta.get("capabilities_contract")
            register_meta = dict(ws_meta)
            register_meta.pop("workspace_category", None)

            if ws_category == "pipes":
                pipe_reg.register(
                    ws_name,
                    adapter,
                    identity_version=str(getattr(ws_entry, "version", "") or ""),
                    capabilities=caps,
                    boundary="workspace_registry_materialization",
                    source="workspace_registry",
                    metadata_extensions=register_meta,
                )
            elif ws_category == "providers" and callable(getattr(adapter, "invoke", None)):
                provider_caps = caps if isinstance(caps, ProviderCapabilities) else None
                providers_reg.register(
                    ws_name,
                    adapter,
                    identity_version=str(getattr(ws_entry, "version", "") or ""),
                    capabilities=provider_caps,
                    boundary="workspace_registry_materialization",
                    source="workspace_registry",
                    metadata_extensions=register_meta,
                )
            elif ws_category == "personas" and isinstance(adapter, dict):
                persona_reg.register(
                    ws_name,
                    adapter,
                    identity_version=str(getattr(ws_entry, "version", "") or ""),
                    capabilities=caps,
                    boundary="workspace_registry_materialization",
                    source="workspace_registry",
                    metadata_extensions=register_meta,
                )
            elif ws_category == "clusters" and isinstance(adapter, dict):
                cluster_reg.register(
                    ws_name,
                    adapter,
                    identity_version=str(getattr(ws_entry, "version", "") or ""),
                    capabilities=caps,
                    boundary="workspace_registry_materialization",
                    source="workspace_registry",
                    metadata_extensions=register_meta,
                )

        def _diag_to_dict(item: Any) -> dict[str, Any]:
            """Convert a BoundaryDiagnostic or dict to a normalised dict."""
            if isinstance(item, dict):
                return item
            return {
                "code": getattr(item, "code", ""),
                "severity": getattr(item, "severity", ""),
                "boundary": getattr(item, "boundary", ""),
                "category": getattr(item, "category", ""),
                "entry_id": getattr(item, "entry_id", ""),
                "message": getattr(item, "message", ""),
                "details": dict(getattr(item, "details", {})),
            }

        scena_reg = ScenaRegistry()
        for run_id, scena_config in self._scenas.items():
            scena_meta = dict(self._scena_metadata.get(run_id, {}))
            scena_meta.setdefault(
                "precedence_contract",
                self.precedence_metadata.get(f"scena:{run_id}", {}),
            )
            scena_reg.ingest_scena(
                run_id,
                scena_config,
                capabilities=self._scena_caps.get(run_id),
                boundary="runtime_hub_builder",
                source="hub_builder",
                metadata_extensions=scena_meta,
            )

        scenas_final = self._category_registries.get("scenas", scena_reg)

        self.boundary_diagnostics = sorted(
            [
                *self.boundary_diagnostics,
                *[_diag_to_dict(d) for d in providers_reg.boundary_diagnostics],
                *[_diag_to_dict(d) for d in memory_reg.boundary_diagnostics],
                *[_diag_to_dict(d) for d in safety_reg.boundary_diagnostics],
                *[_diag_to_dict(d) for d in persona_reg.boundary_diagnostics],
                *[_diag_to_dict(d) for d in cluster_reg.boundary_diagnostics],
                *[_diag_to_dict(d) for d in pipe_reg.boundary_diagnostics],
                *[_diag_to_dict(d) for d in pipe_chains_reg.boundary_diagnostics],
                *[_diag_to_dict(d) for d in getattr(workspace_reg, "boundary_diagnostics", [])],
                *[_diag_to_dict(d) for d in getattr(scena_reg, "boundary_diagnostics", [])],
            ],
            key=lambda item: (item.get("code", ""), item.get("entry_id", ""), item.get("message", "")),
        )

        providers_final = self._category_registries.get("providers", providers_reg)
        memory_final = self._category_registries.get("memory", memory_reg)
        safety_final = self._category_registries.get("safety", safety_reg)
        personas_final = self._category_registries.get("personas", persona_reg)
        clusters_final = self._category_registries.get("clusters", cluster_reg)

        pipes_final = self._category_registries.get("pipes", pipe_reg)
        pipe_chains_final = self._category_registries.get("pipe_chains", pipe_chains_reg)
        workspace_final = workspace_reg

        extra_categories = {
            category: registry
            for category, registry in self._category_registries.items()
            if category not in {"providers", "memory", "safety", "personas", "clusters", "pipes", "workspace", "scenas"}
        }
        extra_categories["pipe_chains"] = pipe_chains_final

        for name in sorted(self._providers):
            diagnostics = validate_registry_entry(
                construct_registry_entry(
                    {"name": name, "version": "1.0.0"},
                    BoundaryContext(
                        boundary="runtime_hub_construction",
                        category="provider",
                        namespace="workspace",
                        entry_id=name,
                        source="hub_builder",
                    ),
                )
            )
            record_boundary_diagnostics(self, diagnostics)

        for name in sorted(self._memory):
            diagnostics = validate_registry_entry(
                construct_registry_entry(
                    {"name": name, "version": "1.0.0"},
                    BoundaryContext(
                        boundary="runtime_hub_construction",
                        category="memory",
                        namespace="workspace",
                        entry_id=name,
                        source="hub_builder",
                    ),
                )
            )
            record_boundary_diagnostics(self, diagnostics)

        for name in sorted(self._personas):
            diagnostics = validate_registry_entry(
                construct_registry_entry(
                    {"name": name, "version": "1.0.0"},
                    BoundaryContext(
                        boundary="runtime_hub_construction",
                        category="persona",
                        namespace="workspace",
                        entry_id=name,
                        source="hub_builder",
                    ),
                )
            )
            record_boundary_diagnostics(self, diagnostics)

        for name in sorted(self._clusters):
            diagnostics = validate_registry_entry(
                construct_registry_entry(
                    {"name": name, "version": "1.0.0"},
                    BoundaryContext(
                        boundary="runtime_hub_construction",
                        category="cluster",
                        namespace="workspace",
                        entry_id=name,
                        source="hub_builder",
                    ),
                )
            )
            record_boundary_diagnostics(self, diagnostics)

        for name in sorted(self._pipes):
            diagnostics = validate_registry_entry(
                construct_registry_entry(
                    {"name": name, "version": "1.0.0"},
                    BoundaryContext(
                        boundary="runtime_hub_construction",
                        category="pipe",
                        namespace="workspace",
                        entry_id=name,
                        source="hub_builder",
                    ),
                )
            )
            record_boundary_diagnostics(self, diagnostics)

        for name in sorted(self._pipe_chains):
            diagnostics = validate_registry_entry(
                construct_registry_entry(
                    {"name": name, "version": "1.0.0"},
                    BoundaryContext(
                        boundary="runtime_hub_construction",
                        category="pipe_chain",
                        namespace="workspace",
                        entry_id=name,
                        source="hub_builder",
                    ),
                )
            )
            record_boundary_diagnostics(self, diagnostics)

        for ws_entry in workspace_entries:
            ws_name = str(getattr(ws_entry, "id", ""))
            if not ws_name:
                continue
            diagnostics = validate_registry_entry(
                construct_registry_entry(
                    {"name": ws_name, "version": "1.0.0"},
                    BoundaryContext(
                        boundary="runtime_hub_construction",
                        category="workspace",
                        namespace="workspace",
                        entry_id=ws_name,
                        source="hub_builder",
                    ),
                )
            )
            record_boundary_diagnostics(self, diagnostics)

        return RuntimeRegistryHub(
            providers=providers_final,
            memory=memory_final,
            safety=safety_final,
            personas=personas_final,
            clusters=clusters_final,
            pipes=pipes_final,
            pipe_chains=pipe_chains_final,
            workspace=workspace_final,
            scenas=scenas_final,
            extra_registries=extra_categories,
        )

    def _chain_precedence_allows(
        self,
        *,
        name: str,
        metadata_extensions: Mapping[str, Any],
        boundary: str,
    ) -> bool:
        existing_metadata = self._pipe_chain_metadata.get(name)
        if not isinstance(existing_metadata, Mapping):
            return True
        existing_protection = normalize_protection_contract(existing_metadata.get("protection_contract"))
        incoming_protection = normalize_protection_contract(metadata_extensions.get("protection_contract"))
        if str(existing_protection.get("class") or "").strip().lower() == "protected_core" and str(
            incoming_protection.get("class") or ""
        ).strip().lower() != "protected_core":
            self._append_pipe_diag(
                code="X7B65",
                severity="error",
                boundary=boundary,
                entry_id=name,
                message="Pipe-chain precedence cannot override protected-core definition",
                details={"name": name},
            )
            return False
        return True


__all__ = [
    "RegistryCategoryLoader",
    "RegistryAdmissionError",
    "RegistryExtensionLoader",
    "RuntimeRegistryHubBuilder",
]


def _coerce_pipe_adapter(candidate: Any) -> PipeAdapter:
    adapter = candidate() if isinstance(candidate, type) else candidate
    if not callable(adapter):
        raise TypeError("Pipe adapter must be callable")
    return adapter


def _coerce_pipe_capabilities(candidate: Any) -> PipeCapabilityContract | None:
    if candidate is None:
        return None
    if isinstance(candidate, PipeCapabilityContract):
        return candidate
    if isinstance(candidate, Mapping):
        return PipeCapabilityContract(
            input_schema=candidate.get("input_schema"),
            output_schema=candidate.get("output_schema"),
            supports_streaming=bool(candidate.get("supports_streaming", False)),
            side_effects=[str(item) for item in candidate.get("side_effects", [])],
            tags={str(item) for item in candidate.get("tags", [])},
        )
    raise TypeError("Pipe capabilities must be PipeCapabilityContract or mapping")


def _build_pipe_metadata_extensions(
    *,
    name: str,
    adapter: PipeAdapter,
    version: str,
    source_type: str,
    layer: str,
    source_id: str,
    source_uri: str,
    trust_level: str,
    provenance_extras: Mapping[str, Any] | None = None,
    governance_payload: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    precedence_contract = _authoritative_precedence_metadata(
        layer=layer,
        source_type=source_type,
        overlay_depth=0,
        override_flags={"source_loaded": True},
    )
    explicit_governance = _extract_explicit_governance_metadata(governance_payload or {})
    governance_contract = project_governance_metadata(
        {
            "compatibility": {
                "evaluator_inputs": {
                    "source_type": source_type,
                    "layer": layer,
                    "entry_name": name,
                    "source_id": source_id,
                    "source_uri": source_uri,
                    "trust_level": trust_level,
                }
            }
        },
        GovernanceBridgeContext(
            category="pipes",
            entry_name=name,
            source_type=source_type,
            layer=layer,
            overlay_depth=0,
            risk_class="low",
            impact_class="low",
            trust_boundary="internal",
            governance_schema_version=None,
        ),
    )
    federation_contract = project_federation_metadata(
        FederationContext(
            category="pipes",
            entry_name=name,
            source_id=source_id,
            source_type=source_type,
            source_uri=source_uri,
            boundary=f"{source_type}_pipe_ingestion",
            governance_schema_version=(
                explicit_governance.get("governance_schema_version")
                if explicit_governance is not None
                else None
            ),
        )
    )

    provenance_contract = {
        "source_type": source_type,
        "source_id": source_id,
        "source_uri": source_uri,
        **dict(provenance_extras or {}),
    }

    # Fail-closed identity versioning (ADR-0151): the pipe version must be
    # declared by the payload/manifest — exactly, non-empty. No silent default.
    canonical_version = str(version or "").strip()
    if not canonical_version:
        raise ValueError("Pipe payload requires version")
    metadata_extensions = {
        "pipe_contract": {
            "category": "pipe",
            "name": name,
            "version": canonical_version,
            "metadata_schema_ref": "docs/design/capabilities/pipes/contracts/pipe-metadata-schema.md",
            "execution_contract_ref": "docs/design/capabilities/pipes/contracts/pipe-execution-contract.md",
            "governance_contract_ref": "docs/design/capabilities/pipes/contracts/pipe-governance-contract.md",
        },
        "protection_contract": {
            "class": protection_class_for_entry(category="pipes", name=name)
        },
        "compatibility_contract": {
            "compatibility_level": "stable",
            "compatibility_override": None,
            "compatibility_evaluator_inputs": {
                "category": "pipe",
                "canonical_name": name,
                "version": canonical_version,
                "source_type": source_type,
            },
        },
        "governance_contract": governance_contract,
        "security_contract": {
            "trust_level": trust_level,
            "asset_trust_levels": {},
            "workspace_id": str(provenance_contract.get("workspace_id") or "workspace"),
            "provenance_trust_minimum": "authorized",
            "immutable_subject": True,
            "allow_promotion": True,
            "allow_retrieval": True,
            "allow_replay": True,
            "allow_cross_workspace": False,
            "allow_remote_execution": False,
            "allowed_postures": ["open", "restricted", "hardened", "isolated", "audit", "production"],
            "trusted_sources": ["workspace", "stdlib", "runtime", "plugin", "distributed"],
            "allow_cold_promotion": True,
            "source_type": source_type,
            "source_id": source_id,
            "source_uri": source_uri,
            "gate": "x8.1h_pipe_ingestion",
        },
        "provenance_contract": provenance_contract,
        "federation_contract": federation_contract,
        "precedence_contract": precedence_contract,
    }

    identity_contract = build_identity_contract(
        category="pipes",
        name=f"{name}@{canonical_version}",
        namespace="workspace",
        adapter=adapter,
        metadata_extensions=metadata_extensions,
        version=canonical_version,
    )
    identity_contract["hash"] = compute_identity_hash(identity_contract.get("payload", {}))
    metadata_extensions["identity_contract"] = identity_contract

    if explicit_governance is not None:
        # G3-T2 governance schema version convergence: autoload emits
        # governance schema version only within canonical governanceMetadata.
        metadata_extensions["governanceMetadata"] = explicit_governance
    return metadata_extensions


def _coerce_scena_capabilities(candidate: Any) -> ScenaCapabilityContract | None:
    if candidate is None:
        return None
    if isinstance(candidate, ScenaCapabilityContract):
        return candidate
    if isinstance(candidate, Mapping):
        return ScenaCapabilityContract(
            required_providers=frozenset(str(item) for item in candidate.get("required_providers", [])),
            required_personas=frozenset(str(item) for item in candidate.get("required_personas", [])),
            required_pipes=frozenset(str(item) for item in candidate.get("required_pipes", [])),
            required_posture=str(candidate.get("required_posture")) if candidate.get("required_posture") is not None else None,
            supports_streaming=bool(candidate.get("supports_streaming", False)),
            input_schema=str(candidate.get("input_schema")) if candidate.get("input_schema") is not None else None,
            output_schema=str(candidate.get("output_schema")) if candidate.get("output_schema") is not None else None,
        )
    raise TypeError("Scena capabilities must be ScenaCapabilityContract or mapping")


def _coerce_scena_config(candidate: Mapping[str, Any], *, run_id: str) -> ScenaConfig:
    assembly_id = str(candidate.get("assembly_id", "")).strip()
    if not assembly_id:
        raise ValueError("Scena payload requires assembly_id")
    owner = str(candidate.get("owner", "system"))
    # Fail-closed (ADR-0151): a scena payload must declare its version.
    version = str(candidate.get("version") or "").strip()
    if not version:
        raise ValueError("Scena payload requires version")
    posture = str(candidate.get("posture", "default"))
    params = candidate.get("parameters")
    params_mapping = dict(params) if isinstance(params, Mapping) else {}
    from chorais.scena.ingestion import _compute_parameters_hash  # local import to avoid cycle at load

    return ScenaConfig(
        run_id=run_id,
        assembly_id=assembly_id,
        parameters_hash=_compute_parameters_hash(params_mapping),
        owner=owner,
        version=version,
        posture=posture,
    )


def _build_scena_metadata_extensions(
    *,
    run_id: str,
    payload: Mapping[str, Any],
    source_type: str,
    source_id: str,
    source_uri: str,
    trust_level: str,
    posture: str,
) -> dict[str, Any]:
    assembly_id = str(payload.get("assembly_id", ""))
    owner = str(payload.get("owner", "system"))
    workspace_id = payload.get("workspace_id")
    workspace = str(workspace_id) if workspace_id is not None else "workspace"
    lifecycle = payload.get("scena_lifecycle_contract")
    lifecycle_map = dict(lifecycle) if isinstance(lifecycle, Mapping) else {}
    lifecycle_map.setdefault("state", str(payload.get("state", "PENDING")))
    lifecycle_map.setdefault("storage_tier", str(payload.get("storage_tier", "HOT")))

    layer = {
        "runtime": "runtime_hub",
        "workspace": "workspace_overlay",
        "stdlib": "stdlib_default",
        "plugin": "plugin_override",
        "distributed": "distributed_overlay",
    }.get(source_type, "runtime_hub")

    allowed_operations = [
        "registry_resolution",
        "scena_creation",
        "scena_ingestion",
        "scena_materialization",
        "scena_persistence",
        "scena_retrieval",
        "scena_execution",
        "scena_replay",
        "scena_archive",
        "scena_purge",
    ]
    allowed_registry_categories = [
        "scenas",
        "providers",
        "personas",
        "pipes",
        "memory",
        "safety",
        "workspace",
        "clusters",
        "governors",
        "ingress",
    ]
    allowed_assets = sorted({run_id, assembly_id} - {""})
    allowed_scena_states = [
        "PENDING",
        "ACTIVE",
        "FAILED",
        "GREEN_END",
        "ARCHIVED",
        "PURGED",
    ]
    allowed_ingestion_sources = sorted(
        {"workspace", "stdlib", "plugin", "runtime", "distributed", str(source_type).strip().lower()}
        - {""}
    )
    governance_policy_inputs = {
        "allowed_operations": allowed_operations,
        "allowed_registry_categories": allowed_registry_categories,
        "allowed_assets": allowed_assets,
        "allowed_scena_states": allowed_scena_states,
        "allowed_ingestion_sources": allowed_ingestion_sources,
        "workspace_id": workspace,
        "allow_cross_workspace": bool(payload.get("allow_cross_workspace", False)),
        "retention_policy": {
            "allow_archive": bool(payload.get("allow_archive", True)),
            "allow_purge": bool(payload.get("allow_purge", True)),
        },
        "allow_replay": bool(payload.get("allow_replay", True)),
    }
    governance_contract = project_governance_metadata(
        {
            "compatibility": {
                "evaluator_inputs": governance_policy_inputs,
            }
        },
        GovernanceBridgeContext(
            category="scenas",
            entry_name=run_id,
            source_type=source_type,
            layer=layer,
            overlay_depth=0,
            risk_class="low",
            impact_class="low",
            trust_boundary="internal",
            governance_schema_version=None,
        ),
    )

    metadata_extensions = {
        "governance_contract": governance_contract,
        "security_contract": {
            "trust_level": trust_level,
            "asset_trust_levels": {},
            "workspace_id": workspace,
            "provenance_trust_minimum": "authorized",
            "immutable_subject": True,
            "allow_promotion": True,
            "allow_retrieval": True,
            "allow_replay": True,
            "allow_cross_workspace": bool(payload.get("allow_cross_workspace", False)),
            "allow_remote_execution": False,
            "allowed_postures": ["open", "restricted", "hardened", "isolated", "audit", "production"],
            "trusted_sources": ["workspace", "stdlib", "runtime", "plugin", "distributed"],
            "allow_cold_promotion": True,
            "source_type": source_type,
            "source_id": source_id,
            "source_uri": source_uri,
            "immutable": True,
        },
        "provenance_contract": {
            "source_type": source_type,
            "source_id": source_id,
            "source_uri": source_uri,
            "workspace_id": workspace,
            "owner": owner,
            "assembly_id": assembly_id,
        },
        "federation_contract": {
            "source_id": source_id,
            "source_type": source_type,
            "source_uri": source_uri,
            "trust_level": trust_level,
            "precedence_policy": "local-default",
            "conflict_policy": "local-default",
            "federation_boundary": "local",
            "extension_points": [],
            "source_lineage": [source_id],
        },
        "precedence_contract": {
            "layer": layer,
            "source_type": source_type,
            "overlay_depth": 0,
            "override_flags": {"source_loaded": True},
            "precedence_policy": "authoritative",
            "federation_precedence": None,
        },
        "scena_lifecycle_contract": lifecycle_map,
        "materialization_contract": {
            "force_hot": lifecycle_map.get("state") in {"PENDING", "ACTIVE"},
            "require_governance_inspection": False,
            "immediate_replay": False,
            "referenced_by_active_chain": False,
        },
        "scena_identity_contract": {
            "run_id": run_id,
            "assembly_id": assembly_id,
            "owner": owner,
        },
    }
    explicit_governance = _extract_explicit_governance_metadata(payload)
    if explicit_governance is not None:
        # G3-T2 governance schema version convergence: scena autoload keeps
        # governance schema version exclusively in governanceMetadata.
        metadata_extensions["governanceMetadata"] = explicit_governance
        metadata_extensions["governance_policy_inputs"] = governance_policy_inputs
    return metadata_extensions


def _extract_explicit_governance_metadata(payload: Mapping[str, Any]) -> dict[str, Any] | None:
    raw = payload.get("governanceMetadata")
    if not isinstance(raw, Mapping):
        return None
    legacy_fields = find_legacy_governance_fields(raw)
    if legacy_fields:
        # G3-C2 compatibility surface cleanup: autoload rejects legacy
        # governance field families and never auto-upgrades them.
        raise ValueError(
            "Legacy governance metadata fields are not allowed in autoload payload: "
            f"{', '.join(legacy_fields)}"
        )
    return dict(ensure_canonical_governance_metadata(raw, context="registry_autoload"))


def _build_admission_metadata(gate_payload: Mapping[str, Any], ep: Any) -> dict[str, Any]:
    metadata: dict[str, Any] = {}
    gate_metadata = gate_payload.get("metadata")
    if isinstance(gate_metadata, Mapping):
        metadata.update(dict(gate_metadata))

    governance_contract: dict[str, Any] = {}
    for field in ("governance_schema_version", "governanceId", "governance_profile_id", "posture_ref"):
        value = getattr(ep, field, None)
        if isinstance(value, str) and value.strip():
            governance_contract[field] = value.strip()

    allowlist = getattr(ep, "provider_allowlist", None)
    if isinstance(allowlist, (list, tuple, set, frozenset)):
        governance_contract["provider_allowlist"] = [
            item.strip() for item in allowlist if isinstance(item, str) and item.strip()
        ]
    elif isinstance(allowlist, str) and allowlist.strip():
        governance_contract["provider_allowlist"] = [allowlist.strip()]

    # Autoload compatibility: only synthesize canonical governance schema
    # metadata for payloads that provide no explicit governance fields at all.
    # If a plugin declares partial governance (for example governanceId without
    # schema), preserve that payload so admission dark-path enforcement can reject it.
    if not governance_contract:
        governance_contract = {
            "governance_schema_version": CANONICAL_GOVERNANCE_SCHEMA_VERSION,
            "governanceId": f"autoload:{str(getattr(ep, 'name', 'unknown') or 'unknown')}",
            "governance_profile_id": "default",
        }

    metadata["governance_contract"] = governance_contract
    if isinstance(governance_contract.get("governance_schema_version"), str):
        metadata.setdefault("governance_schema_version", governance_contract["governance_schema_version"])
    return metadata


def _build_admission_registry_provider_metadata(ep: Any) -> dict[str, Any]:
    metadata = _build_admission_metadata({}, ep)
    source_uri = str(getattr(ep, "value", "") or "")
    if source_uri:
        metadata.setdefault("source_uri", source_uri)
    return metadata
