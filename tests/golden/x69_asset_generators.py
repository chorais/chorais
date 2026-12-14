from __future__ import annotations

import json
from textwrap import dedent
from types import SimpleNamespace


def render_architecture_diagrams() -> str:
    return dedent(
        """
        # X.6.9 Canonical Registry Architecture and Governance Diagrams

        Version: X.6.9
        Date: 2026-04-13
        Status: Canonical

        ---

        ## Diagram 1: Registry Architecture

        ```mermaid
        graph TD
            L[Loader and Admission] --> H[Runtime Registry Hub]
            H --> CatP[Provider Registry]
            H --> CatR[Persona Registry]
            H --> CatC[Cluster Registry]

            CatP --> Prec[Precedence Layers]
            CatR --> Prec
            CatC --> Prec

            Prec --> Gov[Governance Metadata]
            Prec --> Prov[Provenance]
            Prec --> Ver[Version Compatibility]
            Prec --> Sec[Security Verification]

            Gov --> Eff[EffectiveIR Lowering]
            Prov --> Eff
            Ver --> Eff
            Sec --> Eff
        ```

        ---

        ## Diagram 2: Registry Provenance Flow

        ```mermaid
        flowchart TD
            A[Attachment] --> B[Inheritance]
            B --> C[Merging]
            C --> D[Replay Equivalence Validation]
            D --> E[Provenance-Aware Resolution]
        ```

        ---

        ## Diagram 3: Version Compatibility Flow

        ```mermaid
        flowchart LR
            V0[Version Input] --> V1[Major Evaluation]
            V1 --> V2[Minor Evaluation]
            V2 --> V3[Patch Evaluation]
            V3 --> D[Deprecation Lifecycle Check]
            D --> O[Compatibility Override Check]
            O --> R[Compatibility Outcome]
        ```

        ---

        ## Diagram 4: Security Verification Pipeline

        ```mermaid
        flowchart TD
            S0[Security Input] --> S1[Signature Verification]
            S1 --> S2[Tamper Detection]
            S2 --> S3[Trust Evaluation]
            S3 --> S4[Provenance Validation]
            S4 --> S5[Compatibility Validation]
            S5 --> S6[Governance Metadata Validation]
            S6 --> S7[Fail-Closed or Accept]
        ```

        ---

        ## Diagram 5: Precedence Hierarchy

        ```mermaid
        graph LR
            P1[Runtime Registry Hub] --> P2[Workspace Overlays]
            P2 --> P3[Scena Overlays]
            P3 --> P4[Plugin Overrides]
            P4 --> P5[Loader and Admission]
            P5 --> P6[Stdlib Defaults]
        ```

        ---

        ## Diagram 6: Governance Metadata Flow

        ```mermaid
        flowchart TD
            G0[Metadata Attachment] --> G1[Metadata Inheritance]
            G1 --> G2[Metadata Merging]
            G2 --> G3[Override Semantics Validation]
            G3 --> G4[Governance Envelope-Compatible Result]
        ```

        ---

        ## Diagram 7: Shim Lifecycle

        ```mermaid
        graph LR
            I[Introduction] --> A[Active Compatibility]
            A --> C[Constrained Compatibility]
            C --> SD[Soft Deprecation]
            SD --> HD[Hard Deprecation]
            HD --> R[Removal]

            A -. governance constraints .-> GC[Governance Constraints]
            C -. migration boundaries .-> MB[Migration Boundaries]
            SD -. migration boundaries .-> MB
            HD -. migration boundaries .-> MB
        ```

        ---

        ## Diagram 8: Federation Readiness Model

        ```mermaid
        flowchart TD
            F0[Source Metadata] --> F1[Trust Boundaries]
            F1 --> F2[Conflict Arbitration]
            F2 --> F3[Precedence Boundaries]
            F3 --> F4[Governance-Compatible Federation Contract]
        ```
        """
    ).strip() + "\n"


def render_governance_policies() -> dict[str, str]:
    return {
        "x6-registry-provenance-policy.md": dedent(
            """
            # X.6.9 Registry Provenance Policy

            Version: X.6.9
            Date: 2026-04-13
            Status: Canonical Policy

            ## Invariants
            - provenance must be attached for canonical registry entries
            - provenance merge outcomes must be deterministic
            - provenance replay outcomes must be deterministic

            ## Governance Semantics
            - provenance evidence is required for governance-aware admission
            - provenance cannot be bypassed by overlays or overrides

            ## Error Semantics
            - provenance_attachment_violation
            - provenance_merge_violation
            - provenance_replay_violation

            ## Extension Points
            - remote provenance chains
            - federated provenance attribution

            ## Lifecycle Rules
            - attach at load
            - inherit through resolution
            - merge at overlay boundaries
            - validate during replay checks
            """
        ).strip()
        + "\n",
        "x6-registry-version-compatibility-policy.md": dedent(
            """
            # X.6.9 Registry Version Compatibility Policy

            Version: X.6.9
            Date: 2026-04-13
            Status: Canonical Policy

            ## Invariants
            - compatibility evaluation must be deterministic
            - major/minor/patch checks must be explicit
            - deprecation lifecycle transitions must be governed

            ## Governance Semantics
            - compatibility outcomes must be governance-visible
            - incompatible versions must fail closed unless explicit override policy allows

            ## Error Semantics
            - compatibility_major_violation
            - compatibility_minor_violation
            - compatibility_patch_violation
            - compatibility_deprecation_violation

            ## Extension Points
            - distributed compatibility declarations
            - remote compatibility overrides

            ## Lifecycle Rules
            - evaluate at load and admission
            - enforce deprecation stage transitions
            - apply policy-bound overrides only
            """
        ).strip()
        + "\n",
        "x6-registry-security-policy.md": dedent(
            """
            # X.6.9 Registry Security Policy

            Version: X.6.9
            Date: 2026-04-13
            Status: Canonical Policy

            ## Invariants
            - security verification pipeline must be deterministic
            - unsigned or tampered artifacts must fail closed where policy requires
            - trust evaluation must be explicit and auditable

            ## Governance Semantics
            - security checks are non-bypassable by precedence or overlays
            - governance envelopes must include security-awareness constraints

            ## Error Semantics
            - security_signature_violation
            - security_tamper_violation
            - security_trust_violation
            - security_governance_violation

            ## Extension Points
            - remote signing metadata
            - distributed trust exchange

            ## Lifecycle Rules
            - verify signatures before admission
            - evaluate tamper evidence before precedence resolution
            - record trust outcomes for audit and replay
            """
        ).strip()
        + "\n",
        "x6-registry-precedence-policy.md": dedent(
            """
            # X.6.9 Registry Precedence Policy

            Version: X.6.9
            Date: 2026-04-13
            Status: Canonical Policy

            ## Invariants
            - precedence outcomes must be deterministic
            - overlay and override semantics must be explicit
            - precedence must remain governance-aware

            ## Governance Semantics
            - local governance envelope constraints are authoritative
            - precedence cannot bypass security or provenance requirements

            ## Error Semantics
            - precedence_hierarchy_violation
            - precedence_overlay_violation
            - precedence_override_violation

            ## Extension Points
            - federated precedence resolution
            - multi-tenant precedence overlays

            ## Lifecycle Rules
            - evaluate hierarchy before applying overlays
            - validate overrides against governance constraints
            - emit deterministic precedence decision records
            """
        ).strip()
        + "\n",
        "x6-registry-governance-metadata-policy.md": dedent(
            """
            # X.6.9 Registry Governance Metadata Policy

            Version: X.6.9
            Date: 2026-04-13
            Status: Canonical Policy

            ## Invariants
            - governance metadata merge outcomes must be deterministic
            - canonical pillars cannot be shadowed by extensions
            - lifecycle metadata ordering must be valid

            ## Governance Semantics
            - identity/capability/behavioral/lifecycle/ethics/compatibility/forensics/envelope semantics are binding
            - metadata must remain compatible with admissibility and registry contracts

            ## Error Semantics
            - metadata_schema_violation
            - metadata_merge_violation
            - metadata_override_violation
            - metadata_lifecycle_violation

            ## Extension Points
            - federated governance metadata overlays
            - remote governance attestation metadata

            ## Lifecycle Rules
            - attach at entry admission
            - propagate through lowering and scena construction
            - validate merge/override operations at policy boundaries
            """
        ).strip()
        + "\n",
        "x6-shim-migration-policy.md": dedent(
            """
            # X.6.9 Shim Migration Policy

            Version: X.6.9
            Date: 2026-04-13
            Status: Canonical Policy

            ## Invariants
            - shim lifecycle transitions must be explicit
            - removal criteria must be fully satisfied before removal stage
            - shim behavior must remain deterministic and governance-visible

            ## Governance Semantics
            - shim paths are subordinate to canonical contract surfaces
            - shim paths cannot bypass security, precedence, provenance, or governance envelopes

            ## Error Semantics
            - shim_boundary_violation
            - shim_lifecycle_violation
            - shim_removal_criteria_violation
            - shim_governance_violation

            ## Extension Points
            - shim retirement automation hooks
            - shim migration diagnostics for X.9 tooling

            ## Lifecycle Rules
            - introduction and active compatibility are temporary
            - deprecation stages require migration checkpoints
            - removal requires all criteria and validation gates
            """
        ).strip()
        + "\n",
        "x6-federation-readiness-policy.md": dedent(
            """
            # X.6.9 Federation Readiness Policy

            Version: X.6.9
            Date: 2026-04-13
            Status: Canonical Policy

            ## Invariants
            - federation contract semantics must be deterministic under replay
            - federation must be provenance/version/security/precedence/governance-aware
            - federation must not bypass local governance/security/precedence controls

            ## Governance Semantics
            - local governance envelope remains authoritative
            - trust and conflict policies are subordinate to local admissibility requirements

            ## Error Semantics
            - federation_metadata_violation
            - federation_trust_violation
            - federation_conflict_violation
            - federation_precedence_violation
            - federation_governance_violation

            ## Extension Points
            - distributed registry sync
            - remote trust exchange
            - remote registry signing
            - remote provenance chains
            - federated precedence resolution

            ## Lifecycle Rules
            - define source and federation metadata pre-sync
            - enforce trust and conflict policies during composition
            - require governance conformance before federated admission
            """
        ).strip()
        + "\n",
    }


def render_x710_contract_wiring_snapshot() -> str:
    from pathlib import Path

    from chord.ir.effective_builder import EffectiveIRBuilder
    from chord.ir.types import ChordFileIR
    from chord.stdlib.loader import StdlibRegistry
    from chorais.execution.admission import RegistryExtensionLoader, RuntimeRegistryHubBuilder
    from chorais.registry_entry_boundary_adapter import (
        BoundaryContext,
        attach_boundary_metadata,
        construct_registry_entry,
        validate_registry_entry,
    )

    class _SimpleRuntimeRegistry:
        def __init__(self, items: dict[str, object]) -> None:
            self._items = dict(items)

        def get(self, name: str) -> object:
            return self._items[name]

        def list(self) -> list[str]:
            return sorted(self._items)

        def capabilities(self, name: str) -> dict[str, object]:
            return {"name": name}

    class _FakeEntryPoint:
        def __init__(self, name: str, value: str) -> None:
            self.name = name
            self.value = value
            # X710 re-baseline (AUTHORITY-CHORAIS-MVP-ER-01-WS1-X710-REBASELINE-01):
            # the A-1 three-source version carrier requires a Name@Version-encoded
            # name plus a `dist` distribution metadata object; the pre-A-1
            # synthetic `self.version` attribute is no longer a valid carrier
            # and would fail closed at _resolve_entry_point_identity_version.
            self.dist = SimpleNamespace(version="1.0.0")
            self.provenance_chain = ["workspace", "entry_point_scan"]
            self.signature_status = "signed"
            self.signature_authority = "registry-hub"
            self.signature_revoked = False
            self.signature_expired = False

        def load(self) -> object:
            return object()

    boundary_entry = attach_boundary_metadata(
        construct_registry_entry(
            {"name": "openai", "version": "1.0.0"},
            BoundaryContext(
                boundary="contract_wiring",
                category="provider",
                namespace="workspace",
                entry_id="openai",
                source="test",
            ),
        ),
        BoundaryContext(
            boundary="contract_wiring",
            category="provider",
            namespace="workspace",
            entry_id="openai",
            source="test",
            metadata={
                "provenance_contract": {"source": "workspace"},
                "version_contract": {"schema_version": "1.0.0"},
                "security_contract": {"trust_level": "authorized"},
                "precedence_contract": {"layer": "workspace_overlay"},
                "governance_contract": {"schema_version": "1.0.0"},
                "shim_contract": {"shim_source": "none"},
                "federation_contract": {"source": "workspace"},
            },
        ),
    )
    boundary_diags = validate_registry_entry(boundary_entry)

    admission_loader = RegistryExtensionLoader()
    admission_loader._load_entry_point(
        _FakeEntryPoint("demo-provider@1.0.0", "demo.module:Adapter"),
        "provider",
        "_providers",
    )

    builder = RuntimeRegistryHubBuilder()
    builder.with_provider("openai", object(), identity_version="1.0")
    builder.with_memory("vector", object(), identity_version="1.0")
    builder.with_safety("content_filter", object(), identity_version="1.0")
    builder.with_persona("Analyst@1.0", {"provider": "openai", "model": "gpt-4.1"})
    builder.with_cluster("Review@1.0", {"personas": ["Analyst@1.0"]})
    builder.with_registry("tools", _SimpleRuntimeRegistry({"spellcheck": {"kind": "tool"}}))
    hub = builder.build()

    registry = StdlibRegistry()
    registry._authoritative_boundary_validate(
        category="governor",
        key="legacy_overlay",
        payload={"name": "legacy_overlay", "version": "1.0.0"},
        source=Path("workspace/legacy_overlay.chord"),
        namespace_hint="workspace",
    )

    effective_builder = EffectiveIRBuilder(ChordFileIR(personas={}, clusters={}, assemblies={}))
    effective_builder._capture_boundary_diagnostics(
        boundary="effective_ir_scena_registry_merge",
        category="governor",
        entry_id="legacy_shim_entry",
        version="1.0.0",
        payload={"name": "legacy_shim_entry", "version": "1.0.0"},
    )

    persona_lookup_keys: list[str] = []
    persona_lookup_error: str | None = None
    cluster_personas: list[str] = []
    cluster_lookup_error: str | None = None
    try:
        persona_lookup_keys = sorted(hub.get_persona("Analyst@1.0"))
    except Exception as exc:
        persona_lookup_error = str(exc)
    try:
        cluster_payload = hub.get_cluster("Review@1.0")
        if isinstance(cluster_payload, dict):
            cluster_personas = list(cluster_payload.get("personas", []))
    except Exception as exc:
        cluster_lookup_error = str(exc)

    snapshot = {
        "boundary_adapter": {
            "metadata_extension_keys": sorted(boundary_entry.metadata_extensions),
            "diagnostic_codes": _diag_codes(boundary_diags),
        },
        "admission_ingestion": {
            "admitted_names": sorted(admission_loader.providers),
            "boundary_codes": _diag_codes(admission_loader.boundary_diagnostics),
            "governance_codes": _diag_codes(admission_loader.governance_diagnostics),
            "shim_codes": _diag_codes(admission_loader.shim_diagnostics),
            "federation_codes": _diag_codes(admission_loader.federation_diagnostics),
        },
        "runtime_hub": {
            "categories": hub.categories(),
            "boundary_codes": _diag_codes(hub.boundary_diagnostics),
            "governance_keys": sorted(hub.governance_metadata),
            "federation_keys": sorted(hub.federation_metadata),
            "extra_category_present": "tools" in hub.categories(),
            "persona_lookup_keys": persona_lookup_keys,
            "persona_lookup_error": persona_lookup_error,
            "cluster_personas": cluster_personas,
            "cluster_lookup_error": cluster_lookup_error,
        },
        "loader_boundary": {
            "boundary_codes": _diag_codes(registry.boundary_diagnostics),
            "governance_keys": sorted(registry.governance_metadata),
            "shim_codes": _diag_codes(registry.shim_diagnostics),
            "federation_keys": sorted(registry.federation_metadata),
        },
        "effective_builder": {
            "boundary_codes": _diag_codes(effective_builder.boundary_diagnostics),
            "governance_keys": sorted(effective_builder.governance_metadata),
            "shim_codes": _diag_codes(effective_builder.shim_diagnostics),
            "federation_keys": sorted(effective_builder.federation_metadata),
        },
    }
    return _render_json(snapshot)


def render_x710_metadata_propagation_snapshot() -> str:
    from pathlib import Path

    from chord.ir.effective_builder import EffectiveIRBuilder
    from chord.ir.types import ChordFileIR
    from chord.stdlib.loader import StdlibRegistry
    from chorais.execution.federation_metadata_bridge import (
        FederationContext,
        merge_federation_metadata,
        project_federation_metadata,
    )
    from chorais.execution.governance_metadata_bridge import (
        GovernanceBridgeContext,
        project_governance_metadata,
    )

    registry = StdlibRegistry()
    source = Path("standard_library/personas/core/analyst/1.0.0/analyst.chord")
    key = "core.Analyst@1.0"
    registry._authoritative_boundary_validate(
        category="persona",
        key=key,
        payload={"name": "Analyst", "version": "1.0.0", "source": str(source)},
        source=source,
        namespace_hint="stdlib",
    )
    registry._attach_provenance_metadata(
        category="persona",
        key=key,
        source=source,
        namespace="stdlib",
    )
    registry._attach_federation_metadata(
        category="persona",
        key=key,
        source=source,
        namespace="stdlib",
    )

    merged_federation = merge_federation_metadata(
        registry.federation_metadata[f"persona:{key}"],
        project_federation_metadata(
            FederationContext(
                category="persona",
                entry_name=key,
                source_id=f"workspace:{key}",
                source_type="workspace",
                source_uri="workspace://personas/analyst.chord",
                boundary="loader_overlay_merge",
            )
        ),
        merge_point="overlay_merge:workspace",
    )

    effective_builder = EffectiveIRBuilder(ChordFileIR(personas={}, clusters={}, assemblies={}))
    effective_builder.governance_metadata["governor:registry_overlay"] = project_governance_metadata(
        {"governance": {}, "compatibility": {}},
        GovernanceBridgeContext(
            category="governor",
            entry_name="registry_overlay",
            source_type="scena",
            layer="scena_overlay",
        ),
    ).canonical_payload()
    effective_builder._capture_boundary_diagnostics(
        boundary="effective_ir_scena_registry_merge",
        category="governor",
        entry_id="registry_overlay",
        version="1.0.0",
        payload={"name": "registry_overlay", "version": "1.0.0"},
    )

    snapshot = {
        "loader_persona": {
            "provenance": {
                "source": registry.provenance_metadata[key]["source"],
                "source_type": registry.provenance_metadata[key]["source_type"],
                "import_chain": registry.provenance_metadata[key]["import_chain"],
            },
            "governance_extensions": registry.governance_metadata[f"persona:{key}"]["extensions"],
            "federation": {
                "source_id": registry.federation_metadata[f"persona:{key}"]["source_id"],
                "source_type": registry.federation_metadata[f"persona:{key}"]["source_type"],
                "trust_level": registry.federation_metadata[f"persona:{key}"]["trust_level"],
                "source_lineage": registry.federation_metadata[f"persona:{key}"]["source_lineage"],
            },
        },
        "federation_merge": {
            "source_id": merged_federation["source_id"],
            "source_type": merged_federation["source_type"],
            "source_lineage": merged_federation["source_lineage"],
            "merge_points": merged_federation["merge_points"],
        },
        "effective_builder": {
            "governance_extensions": effective_builder.governance_metadata["governor:registry_overlay"]["extensions"],
            "federation": effective_builder.federation_metadata["governor:registry_overlay"],
            "shim_codes": _diag_codes(effective_builder.shim_diagnostics),
        },
    }
    return _render_json(snapshot)


def render_x710_evaluator_shadow_mode_snapshot() -> str:
    """Authoritative evaluator snapshot (X.8.8.12).

    Renamed from 'shadow mode' to reflect authoritative-only evaluation.
    Shadow precedence removed in X.8.8.6; shim shadow removed in X.8.8.11.
    """
    from chorais.compatibility_gate import evaluate_compatibility_for_resolution
    from chorais.admission_security_gate import run_loader_admission_security_gate_authoritative
    from chorais.execution.federation_metadata_bridge import (
        FederationContext,
        attach_federation_metadata,
        project_federation_metadata,
        validate_federation_metadata,
    )
    from chorais.execution.governance_metadata_bridge import validate_governance_metadata_authoritative
    from chorais.execution.shim_lifecycle_bridge import (
        ShimLifecycleContext,
        attach_shim_coupling_metadata,
        attach_shim_metadata,
        default_shim_metadata,
        evaluate_shim_lifecycle_authoritative,
        validate_shim_metadata,
    )

    compatibility_diags = evaluate_compatibility_for_resolution(
        "Analyst@1.0",
        "1.2.0",
        "persona",
        required_version="1.3.0",
    )
    security_result = run_loader_admission_security_gate_authoritative(
        "legacy_provider",
        "provider",
        payload={
            "source_type": "shim",
            "admission_mechanism": "shim_coercion",
            "loader_layer": "compat_shim",
        },
    )
    # Shadow precedence evaluation removed in X.8.8.6; precedence now authoritative only.
    governance_diags = validate_governance_metadata_authoritative(
        {"category": "provider", "entry_name": "openai"}, diagnostic_mode=True
    )

    shim_entry = {"category": "governor", "entry_name": "legacy_shim_entry", "source_type": "shim"}
    attach_shim_metadata(
        shim_entry,
        default_shim_metadata(
            shim_source="compat_shim",
            lifecycle_stage="deprecated",
            shim_reason="compatibility",
            shim_path="execution.compat.provider_registry_shim",
            deprecation_level="warning",
            override_flags={"legacy": True},
        ),
    )
    attach_shim_coupling_metadata(shim_entry)
    shim_context = ShimLifecycleContext(
        category="governor",
        entry_name="legacy_shim_entry",
        boundary="runtime_hub_coercion",
        source_type="shim",
        fallback_triggered=False,
        lifecycle_stage="deprecated",
    )
    shim_diags = [
        *evaluate_shim_lifecycle_authoritative(shim_entry, shim_context),
        *validate_shim_metadata(shim_entry, shim_context),
    ]

    federation_entry = {
        "category": "provider",
        "entry_name": "legacy_provider",
        "provenance_metadata": {"source_type": "workspace"},
        "governance_metadata": {"extensions": {"source_type": "workspace"}},
    }
    federation_context = FederationContext(
        category="provider",
        entry_name="legacy_provider",
        source_id="compat_shim:legacy_provider",
        source_type="shim",
        source_uri="execution.compat.provider_registry_shim",
        boundary="runtime_hub_coercion",
    )
    attach_federation_metadata(
        federation_entry,
        project_federation_metadata(federation_context),
    )
    federation_diags = validate_federation_metadata(
        federation_entry,
        federation_context,
    )

    snapshot = {
        "compatibility": {"codes": _diag_codes(compatibility_diags)},
        "security": {
            "accepted": security_result.accepted,
            "codes": _diag_codes(security_result.diagnostics),
        },
        # Precedence section removed: shadow precedence evaluation eliminated in X.8.8.6.
        "governance": {"codes": _diag_codes(governance_diags)},
        "shim": {"codes": _diag_codes(shim_diags)},
        "federation": {"codes": _diag_codes(federation_diags)},
    }
    return _render_json(snapshot)


def render_x710_matrix_conformance_snapshot() -> str:
    from chorais.execution.registry_contract_matrix_runner import (
        emit_matrix_diagnostics,
        run_contract_matrix,
    )

    result = run_contract_matrix()
    summary = result["summary"]
    diagnostics = emit_matrix_diagnostics(summary)
    snapshot = {
        "hash": summary["hash"],
        "contract_statuses": {
            contract_id: payload["status"]
            for contract_id, payload in summary["contracts"].items()
        },
        "drift_totals": summary["drift_totals"],
        "metadata": summary["metadata"],
        "first_diagnostic": diagnostics[0],
        "last_diagnostic": diagnostics[-1],
    }
    return _render_json(snapshot)


def render_x8132_runtime_golden_regeneration_snapshot() -> str:
    from datetime import datetime, timezone

    from chorais.execution import run_runtime_golden_regeneration
    from chorais.execution.admission import RuntimeRegistryHubBuilder
    from chorais.scena.execution_envelope import RuntimeBindingContext, build_scena_execution_envelope
    from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig

    class _StubProvider:
        def invoke(self, request, context):
            del request, context
            return {"output": "ok"}

    class _StubPipe:
        def __call__(self, input, *, context=None):
            del context
            return input

    scena_metadata = {
        "governance_contract": {
            "workspace_id": "ws-x8132",
            "execution_allowed": True,
        },
        "security_contract": {
            # G3-T2 governance schema version convergence: synthetic golden
            # scena fixtures must use canonical operational security metadata.
            "trust_level": "trusted",
            "asset_trust_levels": {},
            "workspace_id": "ws-x8132",
            "provenance_trust_minimum": "authorized",
            "immutable_subject": True,
            "allow_promotion": True,
            "allow_retrieval": True,
            "allow_replay": True,
            "allow_cross_workspace": False,
            "allow_remote_execution": False,
            "allowed_postures": ["restricted", "production"],
        },
        "precedence_contract": {
            "source_type_priority": {"workspace": 0},
        },
        "federation_contract": {
            "federation_boundary": "local",
        },
        "provenance_contract": {
            "source_type": "workspace",
            "source_id": "workspace:ws-x8132",
            "workspace_id": "ws-x8132",
        },
        "scena_lifecycle_contract": {
            "state": "ACTIVE",
            "storage_tier": "HOT",
        },
    }

    hub = (
        RuntimeRegistryHubBuilder()
        .with_provider("openai", _StubProvider(), identity_version="1.0")
        .with_persona("analyst@1.0", {"name": "analyst"})
        .with_pipe("sanitize", _StubPipe(), identity_version="1.0")
        .with_scena_entry(
            "run-x8132-env",
            ScenaConfig(
                run_id="run-x8132-env",
                assembly_id="asm.x8132",
                parameters_hash="sha256:x8132",
                created_at=datetime(2026, 5, 26, 12, 0, tzinfo=timezone.utc),
                owner="tester",
                version="1.0.0",
                posture="production",
            ),
            capabilities=ScenaCapabilityContract(
                required_providers=frozenset({"openai"}),
                required_personas=frozenset({"analyst@1.0"}),
                required_pipes=frozenset({"sanitize"}),
                supports_streaming=True,
            ),
            metadata_extensions=scena_metadata,
        )
        .build()
    )
    envelope = build_scena_execution_envelope(
        "run-x8132-env",
        binding_context=RuntimeBindingContext(
            hub=hub,
            workspace_id="ws-x8132",
            posture="production",
            security_level="trusted",
            timestamp=datetime(2026, 5, 26, 12, 0, tzinfo=timezone.utc),
            environment={
                "runtime_version": "1.0.0",
                "timestamp_recorded": "2026-05-26T12:00:00+00:00",
            },
        ),
    )
    golden_payload = {
        "golden_version": "1.0.0",
        "canonical_runtime": {
            "envelope_hash": envelope.envelope_hash,
            "scena_hash": envelope.provenance.scena_hash,
            "registry_hash": envelope.provenance.registry_hash,
        },
    }
    artifact = run_runtime_golden_regeneration(
        envelope=envelope,
        hub=hub,
        golden_payload=golden_payload,
        expected_scena_hash=envelope.provenance.scena_hash,
        expected_registry_hash=envelope.provenance.registry_hash,
    )
    snapshot = {
        "continuity_hash_present": bool(artifact.continuity_hash),
        "artifact_hash_present": bool(artifact.artifact_hash),
        "conformance_gate": {
            "gate_passed": bool((artifact.conformance_gate or {}).get("gate_passed")),
            "gate_status": str((artifact.conformance_gate or {}).get("gate_status") or ""),
            "gate_hash_present": bool((artifact.conformance_gate or {}).get("gate_hash")),
            "failure_count": len((artifact.conformance_gate or {}).get("gate_failures", [])),
        },
        "handoff": {
            "continuity_status": artifact.handoff.get("continuity_status"),
            "behavioral_determinism_hash_present": bool(artifact.handoff.get("behavioral_determinism_hash")),
            "behavioral_replay_hash_present": bool(artifact.handoff.get("behavioral_replay_hash")),
            "behavioral_golden_hash_present": bool(artifact.handoff.get("behavioral_golden_hash")),
            "behavioral_equivalence_class_present": bool(artifact.handoff.get("behavioral_equivalence_class")),
        },
        "replay": {
            "phase_completed": artifact.replay_result.phase_completed,
            "succeeded": artifact.replay_result.succeeded,
            "envelope_hash_present": bool(artifact.replay_result.envelope_hash),
        },
    }
    return _render_json(snapshot)


def render_x8134_golden_regeneration_canonicalization_snapshot() -> str:
    from chorais.execution import run_golden_regeneration_canonicalization_stage

    stage = run_golden_regeneration_canonicalization_stage()
    snapshot = {
        "stage": "Golden Regeneration Canonicalization Stage (X.8.13.4)",
        "status": stage.status,
        "golden_regeneration_hash_present": bool(stage.golden_regeneration_hash),
        "replay_canonicalization_hash_present": stage.replay_canonicalization_hash_present,
        "replay_continuity_matrix_hash_present": stage.replay_continuity_matrix_hash_present,
        "replay_to_golden_continuity_status": stage.replay_to_golden_continuity_status,
        "behavioral_equivalence_class_present": stage.behavioral_equivalence_class_present,
        "replay_behavioral_equivalence_class_present": stage.replay_behavioral_equivalence_class_present,
        "replay_determinism_fingerprints_present": stage.replay_determinism_fingerprints_present,
        "determinism_fingerprints_present": stage.determinism_fingerprints_present,
        "governance_conformance_status": stage.governance_conformance_status,
        "governance_divergence_aspects": list(stage.governance_divergence_aspects),
        "behavioral_determinism_fingerprints_present": stage.behavioral_determinism_fingerprints_present,
        "behavioral_continuity_status": stage.behavioral_continuity_status,
        "diagnostic_aspects": [item.canonical_payload() for item in stage.diagnostic_aspects],
        "conformance_gate": (
            stage.conformance_gate.canonical_payload()
            if stage.conformance_gate is not None
            else None
        ),
    }
    return _render_json(snapshot)


def render_x8134_golden_regeneration_binding_snapshot() -> str:
    from chorais.execution import run_golden_regeneration_canonicalization_stage

    stage = run_golden_regeneration_canonicalization_stage()
    payload = stage.conformance_payload()
    snapshot = {
        "section": "Golden Regeneration Binding (X.8.13.4)",
        "binding_status": payload.get("binding_status"),
        "golden_regeneration_hash_present": payload.get("golden_regeneration_hash_present"),
        "replay_binding": dict(payload.get("replay_binding") or {}),
        "governance_binding": dict(payload.get("governance_binding") or {}),
        "behavioral_binding": dict(payload.get("behavioral_binding") or {}),
        "diagnostic_aspects": list(payload.get("diagnostic_aspects") or []),
    }
    return _render_json(snapshot)


def render_x8134_golden_regeneration_conformance_gate_snapshot() -> str:
    from chorais.execution import run_golden_regeneration_canonicalization_stage

    stage = run_golden_regeneration_canonicalization_stage()
    payload = stage.conformance_payload()
    gate = dict(payload.get("golden_regeneration_conformance_gate") or {})
    snapshot = {
        "section": "Golden Regeneration Conformance Gate (X.8.13.4)",
        "gate_status": gate.get("status"),
        "gate_hash_present": bool(gate.get("gate_hash")),
        "golden_canonicalization_hash_present": bool(payload.get("golden_regeneration_hash")),
        "replay_binding": dict(payload.get("replay_binding") or {}),
        "governance_binding": dict(payload.get("governance_binding") or {}),
        "behavioral_binding": dict(payload.get("behavioral_binding") or {}),
        "divergence_aspects": [str(item.get("aspect") or "") for item in gate.get("failures", [])],
    }
    return _render_json(snapshot)


def render_x8135_canonical_conformance_hash_snapshot() -> str:
    from chorais.execution.registry_contract_matrix_runner import run_contract_matrix

    summary = run_contract_matrix()["summary"]
    unified = dict(summary.get("canonical_conformance_hash") or {})
    payload = dict(unified.get("payload") or {})
    stage_statuses = dict(payload.get("stage_statuses") or {})
    gate_statuses = dict(payload.get("gate_statuses") or {})
    snapshot = {
        "status": unified.get("status"),
        "unified_conformance_hash": unified.get("conformance_hash"),
        "unified_conformance_hash_present": bool(unified.get("conformance_hash")),
        "canonical_conformance_hash_status": summary.get("canonical_conformance_hash_status"),
        "canonical_conformance_hash_present": bool(summary.get("canonical_conformance_hash_present")),
        "stage_statuses": {
            "x8131": stage_statuses.get("x8131"),
            "x8132": stage_statuses.get("x8132"),
            "x8133": stage_statuses.get("x8133"),
            "x8134": stage_statuses.get("x8134"),
        },
        "gate_statuses": {
            "x8132_behavioral_gate": gate_statuses.get("behavioral"),
            "x8133_replay_gate": gate_statuses.get("replay"),
            "x8134_golden_gate": gate_statuses.get("golden"),
        },
        "continuity_matrices": dict(payload.get("continuity_matrices") or {}),
        "governance_security_enforcement": dict(payload.get("governance_security_enforcement") or {}),
        "determinism_fingerprints": dict(payload.get("determinism_fingerprints") or {}),
        "structural_presence_fields": dict(
            ((payload.get("canonicalization_stages") or {}).get("structural_determinism") or {}).get("structural_presence_fields") or {}
        ),
        "divergence_aspects": [str(item.get("aspect") or "") for item in unified.get("failures", [])],
    }
    return _render_json(snapshot)


def render_x8135_canonical_conformance_hash_gate_snapshot() -> str:
    from chorais.execution.registry_contract_matrix_runner import run_contract_matrix

    summary = run_contract_matrix()["summary"]
    gate = dict(summary.get("canonical_conformance_hash_gate") or {})
    payload = dict(gate.get("payload") or {})
    snapshot = {
        "section": "Canonical Conformance Hash Gate (X.8.13.5)",
        "gate_status": gate.get("status"),
        "gate_hash_present": bool(gate.get("gate_hash")),
        "structural_presence_fields": dict(payload.get("structural_presence_fields") or {}),
        "canonicalization_stage_statuses": dict(payload.get("canonicalization_stage_statuses") or {}),
        "conformance_gate_statuses": dict(payload.get("conformance_gate_statuses") or {}),
        "determinism_fingerprints": dict(payload.get("determinism_fingerprints") or {}),
        "continuity_matrices": dict(payload.get("continuity_matrices") or {}),
        "governance_security": dict(payload.get("governance_security") or {}),
        "divergence_aspects": [str(item.get("aspect") or "") for item in gate.get("failures", [])],
    }
    return _render_json(snapshot)


def render_x8136_canonical_conformance_report() -> str:
    from chorais.execution.registry_contract_matrix_runner import assemble_canonical_conformance_report

    report = assemble_canonical_conformance_report()
    return report.render_text_report()


def render_x8133_replay_engine_snapshot() -> str:
    from chorais.execution import run_replay_canonicalization_stage

    stage = run_replay_canonicalization_stage()
    result = stage.replay_result
    snapshot = {
        "engine_api": "RuntimeReplayEngine.run",
        "continuity_status": result.continuity_status,
        "diagnostic_count": len(result.diagnostics),
        "determinism_fingerprint_present": bool(result.determinism_fingerprint),
        "behavioral_equivalence_match": result.behavioral_equivalence_match,
        "replay": {
            "phase_completed": result.replay_result.phase_completed,
            "succeeded": result.replay_result.succeeded,
            "envelope_hash_present": bool(result.replay_result.envelope_hash),
        },
        "golden": {
            "handoff_status": result.golden_artifact.handoff.get("continuity_status"),
            "conformance_gate_passed": bool(result.golden_artifact.conformance_gate.get("gate_passed")),
        },
        "governance": {
            "conformance_status": result.governance_conformance_status,
            "divergence_aspect_count": len(result.governance_divergence_aspects),
        },
        "security": {
            "posture_status": result.security_posture_status,
            "divergence_aspect_count": len(result.security_divergence_aspects),
        },
    }
    return _render_json(snapshot)


def render_x8133_replay_continuity_matrix_snapshot() -> str:
    from chorais.execution import run_replay_canonicalization_stage

    stage = run_replay_canonicalization_stage()
    matrix = stage.continuity_matrix
    snapshot = {
        "engine_api": "RuntimeReplayEngine.run_multi_scenario",
        "matrix_hash_present": bool(matrix.matrix_hash),
        "summary": dict(matrix.summary),
        "entries": [
            {
                "scenario_id": item.scenario_id,
                "continuity_status": item.continuity_status,
                "diagnostic_count": item.diagnostic_count,
                "replay_phase_completed": item.replay_phase_completed,
                "conformance_gate_status": item.conformance_gate_status,
                "determinism_fingerprint_present": bool(item.determinism_fingerprint),
                "governance_conformance_status": item.governance_conformance_status,
                "security_posture_status": item.security_posture_status,
            }
            for item in matrix.entries
        ],
    }
    return _render_json(snapshot)


def render_x8133_replay_canonicalization_stage_snapshot() -> str:
    from chorais.execution import run_replay_canonicalization_stage

    stage = run_replay_canonicalization_stage()
    snapshot = {
        "stage": "Replay Canonicalization Stage (X.8.13.3)",
        "replay_engine": {
            "continuity_status": stage.replay_result.continuity_status,
            "determinism_fingerprint_present": bool(stage.replay_determinism_fingerprint),
            "replay_phase_completed": stage.replay_result.replay_result.phase_completed,
        },
        "continuity_matrix": {
            "matrix_hash_present": bool(stage.continuity_matrix_hash),
            "scenarios_total": int(stage.continuity_matrix.summary.get("scenarios_total", 0)),
            "scenarios_pass": int(stage.continuity_matrix.summary.get("scenarios_pass", 0)),
            "scenarios_diverged": int(stage.continuity_matrix.summary.get("scenarios_diverged", 0)),
            "diagnostic_count": int(stage.continuity_matrix.summary.get("diagnostic_count", 0)),
        },
        "replay_to_golden": {
            "continuity_status": stage.replay_to_golden_continuity_status,
            "behavioral_equivalence_class_present": bool(stage.behavioral_equivalence_class),
            "golden_regeneration_hash_present": bool(stage.golden_regeneration_hash),
        },
        "governance": {
            "conformance_status": stage.governance_conformance_status,
            "divergence_aspects": list(stage.governance_divergence_aspects),
        },
        "security": {
            "posture_status": stage.security_posture_status,
            "divergence_aspects": list(stage.security_divergence_aspects),
        },
        "replay_conformance_gate": (
            stage.replay_conformance_gate.canonical_payload()
            if stage.replay_conformance_gate is not None
            else None
        ),
        "replay_canonicalization_hash_present": bool(stage.replay_canonicalization_hash),
        "replay_diagnostic_count": len(stage.replay_diagnostics),
    }
    return _render_json(snapshot)


def render_x8133_replay_governance_security_divergence_snapshot() -> str:
    from chorais.execution import ReplayEngineRequest, build_default_replay_engine_request, run_replay_canonicalization_stage

    base = build_default_replay_engine_request()
    request = ReplayEngineRequest(
        run_id=base.run_id,
        binding_context=base.binding_context,
        replay_governance={
            "governance_mode": "strict",
            "workspace_governance_level": 1,
            "scena_governance_level": 2,
            "workspace_id": "ws-x8133",
            "execution_allowed": False,
        },
        replay_posture={
            "security": {
                "security_level": "untrusted",
            },
            "trust": {
                "scena_trust": "trusted",
                "binding_trust": "trusted",
                "registry_trust": "trusted",
                "federated_trust": "trusted",
            },
        },
    )
    stage = run_replay_canonicalization_stage(request=request)
    snapshot = {
        "stage": "Replay Governance and Security Divergence (X.8.13.3)",
        "continuity_status": stage.replay_result.continuity_status,
        "governance_conformance_status": stage.governance_conformance_status,
        "security_posture_status": stage.security_posture_status,
        "governance_divergence_aspects": list(stage.governance_divergence_aspects),
        "security_divergence_aspects": list(stage.security_divergence_aspects),
        "replay_conformance_gate": (
            stage.replay_conformance_gate.canonical_payload()
            if stage.replay_conformance_gate is not None
            else None
        ),
    }
    return _render_json(snapshot)


def render_x8133_replay_conformance_gate_snapshot() -> str:
    from chorais.execution import run_replay_canonicalization_stage

    stage = run_replay_canonicalization_stage()
    gate = stage.replay_conformance_gate
    snapshot = {
        "section": "Replay Conformance Gate (X.8.13.3)",
        "gate": gate.canonical_payload() if gate is not None else None,
    }
    return _render_json(snapshot)


def render_x710_schema_and_invariant_snapshot() -> str:
    from chorais.execution.federation_metadata_bridge import FederationContext, project_federation_metadata
    from chorais.execution.governance_metadata_bridge import GovernanceBridgeContext, project_governance_metadata
    from chorais.execution.runtime_registry import RuntimeRegistry
    from chorais.execution.shim_lifecycle_bridge import default_shim_metadata
    from chorais.registry_entry_boundary_adapter import BoundaryContext, construct_registry_entry

    # Canonical authoritative precedence metadata schema (X.8.8.12).
    # Replaces build_precedence_metadata from precedence_shadow_adapter removed in X.8.8.6.
    def _build_canonical_precedence_metadata(
        layer: str,
        source_type: str,
        overlay_depth: int,
        override_flags: dict,
    ) -> dict:
        return {
            "layer": f"{layer}_overlay" if not layer.endswith("_overlay") else layer,
            "overlay_depth": overlay_depth,
            "override_flags": override_flags,
            "precedence_policy": "authoritative",
            "source_type": source_type,
        }

    entry = construct_registry_entry(
        {"name": "openai", "version": "1.0.0"},
        BoundaryContext(
            boundary="schema",
            category="provider",
            namespace="workspace",
            entry_id="openai",
            source="schema_test",
        ),
    )
    entry_valid, entry_violations = entry.validate_invariants()
    governance_payload = project_governance_metadata(
        {"governance": {}, "compatibility": {}},
        GovernanceBridgeContext(
            category="provider",
            entry_name="openai",
            source_type="workspace",
            layer="runtime_registry_hub",
        ),
    ).canonical_payload()
    federation_payload = project_federation_metadata(
        FederationContext(
            category="provider",
            entry_name="openai",
            source_id="workspace:openai",
            source_type="workspace",
            source_uri="workspace://providers/openai.py",
            boundary="runtime_hub_construction",
        )
    )
    snapshot = {
        "registry_entry": {
            "valid": entry_valid,
            "violations": entry_violations,
            "field_names": sorted(entry.__dataclass_fields__),
        },
        "runtime_registry_protocol": {
            "method_names": sorted(
                name
                for name in RuntimeRegistry.__dict__
                if not name.startswith("_") and callable(RuntimeRegistry.__dict__[name])
            ),
        },
        "governance_schema": {
            "pillar_names": sorted(
                key
                for key in governance_payload
                if key in {
                    "identity",
                    "capability",
                    "behavioral",
                    "lifecycle",
                    "ethics",
                    "compatibility",
                    "forensics",
                    "envelope",
                }
            ),
            "extension_keys": sorted(governance_payload["extensions"]),
        },
        "precedence_schema": _build_canonical_precedence_metadata(
            layer="workspace",
            source_type="workspace",
            overlay_depth=1,
            override_flags={"manual": True},
        ),
        "shim_schema": default_shim_metadata(
            shim_source="compat_shim",
            lifecycle_stage="active",
            shim_reason="compatibility",
            shim_path="execution.compat.provider_registry_shim",
            deprecation_level="info",
            override_flags={"legacy": True},
        ).canonical_payload(),
        "federation_schema": federation_payload,
    }
    return _render_json(snapshot)


def render_x710_contract_integration_summary() -> str:
    lines = [
        "# X.6-X.7 Contract Integration Summary",
        "",
        "Version: X.8.8",
        "Date: 2026-05-19",
        "Status: Authoritative Conformance",
        "",
        "## Integration Posture",
        "- Canonical boundary objects are constructed at loader, admission, runtime hub, effective builder, and compat shim boundaries.",
        "- Governance, precedence, shim lifecycle, and federation metadata are attached and enforced on runtime surfaces.",
        "- Runtime precedence and shim lifecycle surfaces execute through authoritative evaluators with structured diagnostics.",
        "",
        "## Boundary Wiring",
        "- Loader ingestion uses `construct_registry_entry(...)` plus boundary/governance/shim/federation attachment in `StdlibRegistry._authoritative_boundary_validate(...)`.",
        "- Admission ingestion uses `RegistryExtensionLoader` and `RegistryCategoryLoader` to construct boundary entries and emit deterministic diagnostics.",
        "- Runtime hub construction materializes category registries and enforces authoritative precedence arbitration.",
        "- Effective IR merge surfaces capture boundary entries and emit authoritative diagnostics in `EffectiveIRBuilder._capture_boundary_diagnostics(...)`.",
        "- Compat shim coercion executes authoritative precedence/governance/lifecycle checks during `coerce_runtime_registry_hub(...)`.",
        "",
        "## Evaluator Wiring",
        "- Precedence arbitration is integrated across loader overlays, admission merge, runtime hub construction, effective IR merge, and compat shim paths.",
        "- Governance metadata validation is integrated at boundary attachment points and persisted in runtime-visible diagnostic buckets.",
        "- Shim lifecycle and federation metadata validation are active on real surfaces under authoritative mode.",
        "- Compatibility diagnostics remain visible, while precedence/governance/lifecycle enforcement surfaces are authoritative.",
        "- Admission security evaluation executes authoritative gate validation via `run_loader_admission_security_gate_authoritative(...)`.",
        "",
        "## Conformance Notes",
        "- X.8.8 closes precedence/lifecycle shadow and fallback paths on active runtime surfaces.",
        "- Golden and conformance artifacts are regenerated from authoritative generators to establish the X.8.8 closure baseline.",
    ]
    return "\n".join(lines) + "\n"


def render_x710_updated_architecture_diagrams() -> str:
    return dedent(
        """
        # X.6-X.7 Updated Registry Integration Diagrams

        Version: X.7.10
        Date: 2026-04-13
        Status: Shadow-Wired

        ---

        ## Diagram 1: Boundary Wiring

        ```mermaid
        graph TD
            L[Stdlib Loader] --> BE[Boundary Entry Adapter]
            D[Admission Loaders] --> BE
            H[Runtime Registry Hub] --> BE
            E[EffectiveIR Builder] --> BE
            C[Compat Shim] --> BE

            BE --> G[Governance Bridge]
            BE --> P[Precedence Shadow Adapter]
            BE --> S[Security Shadow Gate]
            BE --> SH[Shim Lifecycle Bridge]
            BE --> F[Federation Metadata Bridge]
        ```

        ---

        ## Diagram 2: Authoritative vs Shadow Paths

        ```mermaid
        flowchart LR
            PR[Procedural Loader and Registry Logic] --> OUT[Runtime Resolution Outcome]
            CR[Canonical Contract Objects] --> SD[Shadow Diagnostics]
            CE[Canonical Evaluators] --> SD
            SD --> X8[X.8 Authoritative Enforcement Preparation]
        ```

        ---

        ## Diagram 3: Metadata Propagation

        ```mermaid
        flowchart TD
            SRC[stdlib/plugin/workspace/scena/shim] --> PROV[Provenance Metadata]
            SRC --> GOV[Governance Metadata]
            SRC --> FED[Federation Metadata]
            GOV --> HUB[Runtime Hub Diagnostics]
            PROV --> EFF[EffectiveIR Diagnostics]
            FED --> EFF
            FED --> HUB
        ```

        ---

        ## Diagram 4: Matrix and Golden Conformance

        ```mermaid
        flowchart TD
            M[X.7.8 Matrix Runner] --> SUM[Deterministic Summary]
            SUM --> HASH[Conformance Hash]
            HASH --> GOLDEN[X.7.10 Golden Snapshots]
            GOLDEN --> DOCS[Governance and Architecture Docs]
        ```
        """
    ).strip() + "\n"


def render_x710_x8_conformance_report() -> str:
    from chorais.execution.registry_contract_matrix_runner import run_contract_matrix

    summary = run_contract_matrix()["summary"]
    runtime_golden = json.loads(render_x8132_runtime_golden_regeneration_snapshot())
    replay_engine = json.loads(render_x8133_replay_engine_snapshot())
    replay_matrix = json.loads(render_x8133_replay_continuity_matrix_snapshot())
    replay_stage = json.loads(render_x8133_replay_canonicalization_stage_snapshot())
    replay_gate = json.loads(render_x8133_replay_conformance_gate_snapshot())
    golden_canonicalization = json.loads(render_x8134_golden_regeneration_canonicalization_snapshot())
    golden_binding = json.loads(render_x8134_golden_regeneration_binding_snapshot())
    golden_gate = json.loads(render_x8134_golden_regeneration_conformance_gate_snapshot())
    x8135_hash = json.loads(render_x8135_canonical_conformance_hash_snapshot())
    x8135_gate = json.loads(render_x8135_canonical_conformance_hash_gate_snapshot())
    x8136_report = render_x8136_canonical_conformance_report().rstrip("\n")
    lines = [
        "# X.8 Conformance Report (X.8.8 Authoritative Baseline)",
        "",
        "Version: X.8.8",
        "Date: 2026-05-19",
        "Status: Authoritative Baseline Recorded",
        "",
        "## Contract Conformance",
        "- architecture diagrams: canonical baseline",
        "- governance policies: canonical plus authoritative integration summary",
        "- metadata schemas: attached and enforced on runtime boundaries",
        "- invariants: validated through contract tests plus authoritative golden snapshots",
        "- ADR references: present for contract surfaces",
        "- extension points: runtime hub supports extra registry categories; federation remains local metadata",
        "- golden tests: canonical wiring, propagation, evaluator, matrix, and schema goldens",
        "",
        "## Domain Conformance",
        "- governance conformance: authoritative",
        "- provenance conformance: attached and validated",
        "- compatibility conformance: diagnostics-active",
        "- security conformance: authoritative gate-active",
        "- precedence conformance: authoritative across loader/admission/hub/effective builder/bootstrap",
        "- shim lifecycle conformance: authoritative and diagnostics-active",
        "- federation readiness conformance: local metadata attached and merged, no remote sync",
        "",
        "## Matrix Baseline",
        f"- conformance_hash: {summary['hash']}",
        f"- drift_totals: error={summary['drift_totals']['error']} warning={summary['drift_totals']['warning']} info={summary['drift_totals']['info']}",
        f"- contracts_recorded: {', '.join(summary['contracts'].keys())}",
        "",
        "## Runtime Golden Regeneration Baseline",
        f"- continuity_hash_present: {runtime_golden['continuity_hash_present']}",
        f"- artifact_hash_present: {runtime_golden['artifact_hash_present']}",
        f"- behavioral_conformance_gate_passed: {runtime_golden['conformance_gate']['gate_passed']}",
        f"- behavioral_conformance_gate_status: {runtime_golden['conformance_gate']['gate_status']}",
        f"- behavioral_conformance_gate_hash_present: {runtime_golden['conformance_gate']['gate_hash_present']}",
        f"- behavioral_conformance_gate_failure_count: {runtime_golden['conformance_gate']['failure_count']}",
        f"- handoff_status: {runtime_golden['handoff']['continuity_status']}",
        f"- behavioral_determinism_hash_present: {runtime_golden['handoff']['behavioral_determinism_hash_present']}",
        f"- behavioral_replay_hash_present: {runtime_golden['handoff']['behavioral_replay_hash_present']}",
        f"- behavioral_golden_hash_present: {runtime_golden['handoff']['behavioral_golden_hash_present']}",
        f"- behavioral_equivalence_class_present: {runtime_golden['handoff']['behavioral_equivalence_class_present']}",
        f"- replay_phase_completed: {runtime_golden['replay']['phase_completed']}",
        f"- replay_envelope_hash_present: {runtime_golden['replay']['envelope_hash_present']}",
        "",
        "## Replay Engine Baseline",
        f"- replay_engine_api: {replay_engine['engine_api']}",
        f"- replay_engine_continuity_status: {replay_engine['continuity_status']}",
        f"- replay_engine_diagnostic_count: {replay_engine['diagnostic_count']}",
        f"- replay_engine_determinism_fingerprint_present: {replay_engine['determinism_fingerprint_present']}",
        f"- replay_engine_behavioral_equivalence_match: {replay_engine['behavioral_equivalence_match']}",
        f"- replay_engine_phase_completed: {replay_engine['replay']['phase_completed']}",
        f"- replay_engine_envelope_hash_present: {replay_engine['replay']['envelope_hash_present']}",
        f"- replay_engine_golden_handoff_status: {replay_engine['golden']['handoff_status']}",
        f"- replay_engine_golden_gate_passed: {replay_engine['golden']['conformance_gate_passed']}",
        "",
        "## Replay Continuity Matrix Baseline",
        f"- replay_matrix_api: {replay_matrix['engine_api']}",
        f"- replay_matrix_hash_present: {replay_matrix['matrix_hash_present']}",
        f"- replay_matrix_scenarios_total: {replay_matrix['summary']['scenarios_total']}",
        f"- replay_matrix_scenarios_pass: {replay_matrix['summary']['scenarios_pass']}",
        f"- replay_matrix_scenarios_diverged: {replay_matrix['summary']['scenarios_diverged']}",
        f"- replay_matrix_diagnostic_count: {replay_matrix['summary']['diagnostic_count']}",
        "",
        "## Replay Canonicalization Stage (X.8.13.3)",
        f"- replay_engine_continuity_status: {replay_stage['replay_engine']['continuity_status']}",
        f"- replay_engine_determinism_fingerprint_present: {replay_stage['replay_engine']['determinism_fingerprint_present']}",
        f"- replay_engine_phase_completed: {replay_stage['replay_engine']['replay_phase_completed']}",
        f"- continuity_matrix_hash_present: {replay_stage['continuity_matrix']['matrix_hash_present']}",
        f"- continuity_matrix_summary: total={replay_stage['continuity_matrix']['scenarios_total']} pass={replay_stage['continuity_matrix']['scenarios_pass']} diverged={replay_stage['continuity_matrix']['scenarios_diverged']} diagnostics={replay_stage['continuity_matrix']['diagnostic_count']}",
        f"- replay_to_golden_continuity_status: {replay_stage['replay_to_golden']['continuity_status']}",
        f"- governance_conformance_status: {replay_stage['governance']['conformance_status']}",
        f"- governance_divergence_aspects: {', '.join(replay_stage['governance']['divergence_aspects']) if replay_stage['governance']['divergence_aspects'] else 'none'}",
        f"- security_posture_status: {replay_stage['security']['posture_status']}",
        f"- security_divergence_aspects: {', '.join(replay_stage['security']['divergence_aspects']) if replay_stage['security']['divergence_aspects'] else 'none'}",
        f"- replay_canonicalization_hash_present: {replay_stage['replay_canonicalization_hash_present']}",
        "",
        "## Replay Conformance Gate (X.8.13.3)",
        f"- gate_status: {replay_gate['gate']['gate_status']}",
        f"- continuity_matrix_summary: total={replay_gate['gate']['continuity_matrix_summary']['scenarios_total']} pass={replay_gate['gate']['continuity_matrix_summary']['scenarios_pass']} diverged={replay_gate['gate']['continuity_matrix_summary']['scenarios_diverged']} diagnostics={replay_gate['gate']['continuity_matrix_summary']['diagnostic_count']}",
        f"- governance_conformance_status: {replay_gate['gate']['governance_conformance_status']}",
        f"- security_posture_status: {replay_gate['gate']['security_posture_status']}",
        f"- replay_canonicalization_hash_present: {replay_gate['gate']['replay_canonicalization_hash_present']}",
        f"- replay_to_golden_continuity_status: {replay_gate['gate']['replay_to_golden_continuity_status']}",
        f"- behavioral_equivalence_class_present: {replay_gate['gate']['behavioral_equivalence_class_present']}",
        f"- replay_determinism_fingerprint_present: {replay_gate['gate']['replay_determinism_fingerprint_present']}",
        f"- matrix_determinism_fingerprint_present: {replay_gate['gate']['matrix_determinism_fingerprint_present']}",
        f"- divergence_aspects: {', '.join(replay_gate['gate']['divergence_aspects']) if replay_gate['gate']['divergence_aspects'] else 'none'}",
        f"- gate_hash_present: {bool(replay_gate['gate']['gate_hash'])}",
        "",
        "## Golden Regeneration Canonicalization (X.8.13.4)",
        f"- canonicalization_status: {golden_canonicalization['status']}",
        f"- golden_regeneration_hash_present: {golden_canonicalization['golden_regeneration_hash_present']}",
        f"- replay_canonicalization_hash_present: {golden_canonicalization['replay_canonicalization_hash_present']}",
        f"- replay_continuity_matrix_hash_present: {golden_canonicalization['replay_continuity_matrix_hash_present']}",
        f"- replay_to_golden_continuity_status: {golden_canonicalization['replay_to_golden_continuity_status']}",
        f"- behavioral_equivalence_class_present: {golden_canonicalization['behavioral_equivalence_class_present']}",
        f"- replay_behavioral_equivalence_class_present: {golden_canonicalization['replay_behavioral_equivalence_class_present']}",
        f"- replay_determinism_fingerprints_present: {golden_canonicalization['replay_determinism_fingerprints_present']}",
        f"- determinism_fingerprints_present: {golden_canonicalization['determinism_fingerprints_present']}",
        f"- governance_conformance_status: {golden_canonicalization['governance_conformance_status']}",
        f"- governance_divergence_aspects: {', '.join(golden_canonicalization['governance_divergence_aspects']) if golden_canonicalization['governance_divergence_aspects'] else 'none'}",
        f"- behavioral_determinism_fingerprints_present: {golden_canonicalization['behavioral_determinism_fingerprints_present']}",
        f"- behavioral_continuity_status: {golden_canonicalization['behavioral_continuity_status']}",
        f"- divergence_aspects: {', '.join(item['aspect'] for item in golden_canonicalization['diagnostic_aspects']) if golden_canonicalization['diagnostic_aspects'] else 'none'}",
        "",
        "## Golden Regeneration Binding (X.8.13.4)",
        f"- binding_status: {golden_binding['binding_status']}",
        f"- replay_binding_status: {golden_binding['replay_binding'].get('status')}",
        f"- replay_binding_summary: replay_hash={golden_binding['replay_binding'].get('replay_canonicalization_hash_present')} matrix_hash={golden_binding['replay_binding'].get('replay_continuity_matrix_hash_present')} continuity={golden_binding['replay_binding'].get('replay_to_golden_continuity_status')} equivalence={golden_binding['replay_binding'].get('replay_behavioral_equivalence_class_present')} determinism={golden_binding['replay_binding'].get('replay_determinism_fingerprints_present')}",
        f"- governance_binding_status: {golden_binding['governance_binding'].get('status')}",
        f"- governance_binding_summary: status={golden_binding['governance_binding'].get('governance_conformance_status')} divergences={', '.join(golden_binding['governance_binding'].get('governance_divergence_aspects') or []) if golden_binding['governance_binding'].get('governance_divergence_aspects') else 'none'}",
        f"- behavioral_binding_status: {golden_binding['behavioral_binding'].get('status')}",
        f"- behavioral_binding_summary: equivalence={golden_binding['behavioral_binding'].get('behavioral_equivalence_class_present')} determinism={golden_binding['behavioral_binding'].get('behavioral_determinism_fingerprints_present')} continuity={golden_binding['behavioral_binding'].get('behavioral_continuity_status')}",
        f"- golden_canonicalization_hash_present: {golden_binding['golden_regeneration_hash_present']}",
        f"- divergence_aspects: {', '.join(item['aspect'] for item in golden_binding['diagnostic_aspects']) if golden_binding['diagnostic_aspects'] else 'none'}",
        "",
        "## Golden Regeneration Conformance Gate (X.8.13.4)",
        f"- gate_status: {golden_gate['gate_status']}",
        f"- gate_hash_present: {golden_gate['gate_hash_present']}",
        f"- replay_binding_evidence: status={golden_gate['replay_binding'].get('status')} replay_hash={golden_gate['replay_binding'].get('replay_canonicalization_hash_present')} matrix_hash={golden_gate['replay_binding'].get('replay_continuity_matrix_hash_present')} continuity={golden_gate['replay_binding'].get('replay_to_golden_continuity_status')} equivalence={golden_gate['replay_binding'].get('replay_behavioral_equivalence_class_present')} determinism={golden_gate['replay_binding'].get('replay_determinism_fingerprints_present')}",
        f"- governance_binding_evidence: status={golden_gate['governance_binding'].get('status')} governance_status={golden_gate['governance_binding'].get('governance_conformance_status')} divergences={', '.join(golden_gate['governance_binding'].get('governance_divergence_aspects') or []) if golden_gate['governance_binding'].get('governance_divergence_aspects') else 'none'}",
        f"- behavioral_binding_evidence: status={golden_gate['behavioral_binding'].get('status')} equivalence={golden_gate['behavioral_binding'].get('behavioral_equivalence_class_present')} determinism={golden_gate['behavioral_binding'].get('behavioral_determinism_fingerprints_present')} continuity={golden_gate['behavioral_binding'].get('behavioral_continuity_status')}",
        f"- golden_canonicalization_hash_present: {golden_gate['golden_canonicalization_hash_present']}",
        f"- divergence_aspects: {', '.join(item for item in golden_gate['divergence_aspects'] if item) if golden_gate['divergence_aspects'] else 'none'}",
        "",
        "## Canonical Conformance Hash (X.8.13.5)",
        f"- unified_hash: {x8135_hash['unified_conformance_hash']}",
        f"- unified_hash_present: {x8135_hash['unified_conformance_hash_present']}",
        f"- hash_status: {x8135_hash['canonical_conformance_hash_status']}",
        f"- stage_statuses: x8131={x8135_hash['stage_statuses']['x8131']} x8132={x8135_hash['stage_statuses']['x8132']} x8133={x8135_hash['stage_statuses']['x8133']} x8134={x8135_hash['stage_statuses']['x8134']}",
        f"- gate_statuses: behavioral={x8135_hash['gate_statuses']['x8132_behavioral_gate']} replay={x8135_hash['gate_statuses']['x8133_replay_gate']} golden={x8135_hash['gate_statuses']['x8134_golden_gate']}",
        f"- continuity_matrix_summary: total={x8135_hash['continuity_matrices'].get('replay_continuity_matrix_summary', {}).get('scenarios_total')} pass={x8135_hash['continuity_matrices'].get('replay_continuity_matrix_summary', {}).get('scenarios_pass')} diverged={x8135_hash['continuity_matrices'].get('replay_continuity_matrix_summary', {}).get('scenarios_diverged')} diagnostics={x8135_hash['continuity_matrices'].get('replay_continuity_matrix_summary', {}).get('diagnostic_count')}",
        f"- behavioral_continuity_summary: status={x8135_hash['continuity_matrices'].get('behavioral_continuity_summary', {}).get('status')} gate={x8135_hash['continuity_matrices'].get('behavioral_continuity_summary', {}).get('gate_status')} failures={x8135_hash['continuity_matrices'].get('behavioral_continuity_summary', {}).get('gate_failure_count')}",
        f"- golden_continuity_summary: status={x8135_hash['continuity_matrices'].get('golden_continuity_summary', {}).get('status')} gate={x8135_hash['continuity_matrices'].get('golden_continuity_summary', {}).get('gate_status')} failures={x8135_hash['continuity_matrices'].get('golden_continuity_summary', {}).get('failure_count')}",
        f"- governance_security: governance={x8135_hash['governance_security_enforcement'].get('governance_conformance_status')} security={x8135_hash['governance_security_enforcement'].get('security_posture_conformance_status')} golden_governance={x8135_hash['governance_security_enforcement'].get('golden_governance_conformance_status')}",
        f"- determinism_fingerprints: scena={x8135_hash['determinism_fingerprints'].get('scena_determinism', {}).get('fingerprint_present')} behavioral={x8135_hash['determinism_fingerprints'].get('behavioral_determinism', {}).get('fingerprint_present')} replay={x8135_hash['determinism_fingerprints'].get('replay_determinism', {}).get('fingerprint_present')} golden={x8135_hash['determinism_fingerprints'].get('golden_determinism', {}).get('fingerprint_present')}",
        f"- divergence_aspects: {', '.join(item for item in x8135_hash['divergence_aspects'] if item) if x8135_hash['divergence_aspects'] else 'none'}",
        "",
        "## Canonical Conformance Hash Gate (X.8.13.5)",
        f"- gate_status: {x8135_gate['gate_status']}",
        f"- gate_hash_present: {x8135_gate['gate_hash_present']}",
        f"- structural_presence_fields: replay={x8135_gate['structural_presence_fields'].get('replay_succeeded')} envelope={x8135_gate['structural_presence_fields'].get('envelope_hash_present')} scena={x8135_gate['structural_presence_fields'].get('scena_hash_present')} registry={x8135_gate['structural_presence_fields'].get('registry_hash_present')} scena_fingerprint={x8135_gate['structural_presence_fields'].get('scena_determinism_fingerprint_present')}",
        f"- canonicalization_stage_statuses: x8131={x8135_gate['canonicalization_stage_statuses'].get('x8131')} x8132={x8135_gate['canonicalization_stage_statuses'].get('x8132')} x8133={x8135_gate['canonicalization_stage_statuses'].get('x8133')} x8134={x8135_gate['canonicalization_stage_statuses'].get('x8134')}",
        f"- conformance_gate_statuses: behavioral={x8135_gate['conformance_gate_statuses'].get('behavioral')} replay={x8135_gate['conformance_gate_statuses'].get('replay')} golden={x8135_gate['conformance_gate_statuses'].get('golden')}",
        f"- gate_determinism_fingerprints: scena={x8135_gate['determinism_fingerprints'].get('scena_determinism', {}).get('fingerprint_present')} behavioral={x8135_gate['determinism_fingerprints'].get('behavioral_determinism', {}).get('fingerprint_present')} replay={x8135_gate['determinism_fingerprints'].get('replay_determinism', {}).get('fingerprint_present')} golden={x8135_gate['determinism_fingerprints'].get('golden_determinism', {}).get('fingerprint_present')}",
        f"- gate_continuity_matrix_summary: total={x8135_gate['continuity_matrices'].get('replay_continuity_matrix_summary', {}).get('scenarios_total')} pass={x8135_gate['continuity_matrices'].get('replay_continuity_matrix_summary', {}).get('scenarios_pass')} diverged={x8135_gate['continuity_matrices'].get('replay_continuity_matrix_summary', {}).get('scenarios_diverged')} diagnostics={x8135_gate['continuity_matrices'].get('replay_continuity_matrix_summary', {}).get('diagnostic_count')}",
        f"- gate_governance_security: governance={x8135_gate['governance_security'].get('governance_conformance_status')} security={x8135_gate['governance_security'].get('security_posture_conformance_status')} golden_governance={x8135_gate['governance_security'].get('golden_governance_conformance_status')}",
        f"- gate_divergence_aspects: {', '.join(item for item in x8135_gate['divergence_aspects'] if item) if x8135_gate['divergence_aspects'] else 'none'}",
        "",
        x8136_report,
        "",
        "## Notes",
        "X.8.8 records the authoritative baseline for golden and conformance drift detection.",
        "The conformance hash is regenerated from the current authoritative matrix summary.",
        "Runtime golden regeneration now enforces replay->golden behavioral continuity at generation time.",
        "X.8.13.3 introduces a first-class replay engine API with deterministic continuity comparison surfaces.",
        "X.8.13.4 introduces a first-class golden regeneration canonicalization stage and hash-bound conformance summary evidence.",
        "X.8.13.5 finalizes a unified canonical conformance hash binding across X.8.13.1-X.8.13.4 stages and gates.",
        "X.8.13.5 Delta 02 adds a structurally required canonical conformance hash gate with deterministic gate hash enforcement.",
        "X.8.13.6 assembles a deterministic canonical conformance report with governance-visible integrity summary binding.",
    ]
    return "\n".join(lines) + "\n"


def _render_json(payload: object) -> str:
    return json.dumps(_normalize(payload), indent=2, sort_keys=True) + "\n"


def _normalize(value: object) -> object:
    if isinstance(value, dict):
        return {str(key): _normalize(val) for key, val in sorted(value.items(), key=lambda item: str(item[0]))}
    if isinstance(value, (list, tuple, set)):
        return [_normalize(item) for item in value]
    if hasattr(value, "canonical_payload") and callable(getattr(value, "canonical_payload")):
        return _normalize(value.canonical_payload())
    if hasattr(value, "isoformat") and callable(getattr(value, "isoformat")):
        return value.isoformat()
    return value


def _diag_codes(diagnostics: object) -> list[str]:
    codes: list[str] = []
    for item in diagnostics if isinstance(diagnostics, (list, tuple)) else []:
        if isinstance(item, dict) and "code" in item:
            codes.append(str(item["code"]))
        elif hasattr(item, "code"):
            codes.append(str(getattr(item, "code")))
    return sorted(codes)
