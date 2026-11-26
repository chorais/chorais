"""X.8.1.N — Scena Execution Envelope & Runtime Binding Contract tests."""

from __future__ import annotations

from dataclasses import FrozenInstanceError
from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryCategory,
    RegistryEntry,
    attach_boundary_metadata,
    construct_registry_entry,
)
from chorais.scena.execution_envelope import (
    EnvelopeSealingMetadata,
    ExecutionContext,
    RuntimeBindingContext,
    ScenaExecutionEnvelope,
    ScenaExecutionEnvelopeError,
    build_scena_execution_envelope,
    replay_equivalent,
    seal_execution_envelope,
    validate_runtime_determinism,
    validate_replay_envelope,
)
from chorais.scena.persistence import InMemoryScenaPersistenceStore, ScenaRecord
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig, ScenaRegistry


class _StubProvider:
    def invoke(self, request: Any) -> dict[str, Any]:
        del request
        return {"output": "ok"}

    def capabilities(self) -> dict[str, Any]:
        return {}


class _StubPipe:
    def __call__(self, input: Any, *, context: Any = None) -> Any:
        del context
        return input


class _FakeCategoryRegistry:
    def __init__(self, *, category: str, namespace: str = "workspace") -> None:
        self._category = category
        self._namespace = namespace
        self._adapters: dict[str, Any] = {}
        self._metadata: dict[str, dict[str, Any]] = {}
        self._capabilities: dict[str, Any] = {}
        self._versions: dict[str, str | None] = {}

    def register(
        self,
        name: str,
        adapter: Any,
        *,
        metadata_extensions: dict[str, Any] | None = None,
        capabilities: Any | None = None,
        identity_version: str | None = None,
    ) -> None:
        self._adapters[name] = adapter
        self._metadata[name] = dict(metadata_extensions or {})
        self._capabilities[name] = capabilities
        self._versions[name] = identity_version

    def get(self, name: str) -> Any:
        return self._adapters[name]

    def list(self) -> list[str]:
        return sorted(self._adapters)

    def capabilities(self, name: str) -> Any:
        return self._capabilities.get(name)

    def get_entry(self, name: str) -> RegistryEntry:
        adapter = self._adapters[name]
        metadata = dict(self._metadata.get(name, {}))
        category_token = {
            "providers": "provider",
            "personas": "persona",
            "pipes": "ingress",  # no pipe enum; ingress is harmless for tests
        }.get(self._category, "workspace")
        entry = construct_registry_entry(
            {"name": name, "version": self._versions.get(name) or "1.0.0", "adapter": adapter},
            BoundaryContext(
                boundary="test_registry",
                category=category_token,
                namespace=self._namespace,
                entry_id=name,
                source="tests",
                metadata=metadata,
            ),
        )
        entry = attach_boundary_metadata(
            entry,
            BoundaryContext(
                boundary="test_registry",
                category=category_token,
                namespace=self._namespace,
                entry_id=name,
                source="tests",
                metadata=metadata,
            ),
        )
        entry.metadata_extensions.update(metadata)
        return entry


class _FakeRuntimeHub:
    def __init__(self, registries: dict[str, Any]) -> None:
        self._registries = registries
        self.last_evaluator_call: dict[str, Any] | None = None

    def get_entry(self, category: str, name: str) -> RegistryEntry:
        return self._registries[category].get_entry(name)

    def get_registry(self, category: str) -> Any:
        return self._registries[category]

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> None:
        self.last_evaluator_call = dict(kwargs)
        return None


def _asset_meta(
    *,
    workspace_id: str = "ws-1",
    trust_level: str = "authorized",
    precedence_conflict: bool = False,
    federation_boundary: str = "local",
    execution_allowed: bool = True,
) -> dict[str, Any]:
    return {
        "governance_contract": {
            "workspace_id": workspace_id,
            "execution_allowed": execution_allowed,
        },
        "security_contract": {
            "trust_level": trust_level,
            "trust_authority": "registry-hub",
            "trust_version": "1.0.0",
            "trust_compatibility": "compatible",
            "signature_status": "verified",
            "workspace_id": workspace_id,
        },
        "provenance_contract": {
            "source_type": "runtime",
            "source_id": "runtime",
            "source_uri": "runtime://tests",
            "provenance_chain": ["runtime"],
        },
        "precedence_contract": {
            "layer": "workspace_overlay",
            "conflict": precedence_conflict,
        },
        "federation_contract": {
            "federation_boundary": federation_boundary,
        },
        "version_contract": {
            "schema_version": "1.0.0",
        },
    }


def _scena_meta(*, workspace_id: str = "ws-1", trust_level: str = "trusted") -> dict[str, Any]:
    return {
        "governance_contract": {
            "workspace_id": workspace_id,
            "posture": "default",
        },
        "security_contract": {
            "trust_level": trust_level,
            "workspace_id": workspace_id,
        },
        "provenance_contract": {
            "source_type": "runtime",
            "source_id": "runtime",
            "source_uri": "runtime://tests",
        },
        "federation_contract": {
            "federation_boundary": "local",
        },
        "precedence_contract": {
            "layer": "runtime_hub",
        },
        "scena_lifecycle_contract": {
            "state": "ACTIVE",
            "storage_tier": "HOT",
        },
    }


def _build_hub(
    *,
    required_providers: set[str] | None = None,
    required_personas: set[str] | None = None,
    required_pipes: set[str] | None = None,
    provider_meta: dict[str, Any] | None = None,
    persona_meta: dict[str, Any] | None = None,
    pipe_meta: dict[str, Any] | None = None,
    scena_meta: dict[str, Any] | None = None,
) -> tuple[_FakeRuntimeHub, str]:
    providers = _FakeCategoryRegistry(category="providers")
    pipes = _FakeCategoryRegistry(category="pipes")
    personas = _FakeCategoryRegistry(category="personas")

    providers.register(
        "openai",
        _StubProvider(),
        metadata_extensions=provider_meta or _asset_meta(),
     identity_version="1.0")

    personas.register(
        "analyst@1.0",
        {"name": "analyst"},
        metadata_extensions=persona_meta or _asset_meta(),
    )

    pipes.register(
        "sanitize",
        _StubPipe(),
        metadata_extensions=pipe_meta or _asset_meta(),
     identity_version="1.0")

    scenas = ScenaRegistry()
    run_id = "run-x81n-001"
    scena_config = ScenaConfig(
        run_id=run_id,
        assembly_id="asm.execution",
        parameters_hash="sha256:test",
        created_at=datetime(2026, 4, 14, 12, 0, tzinfo=timezone.utc),
        owner="tester",
        version="1.0.0",
        posture="default",
    )
    scenas.register(
        run_id,
        scena_config,
        capabilities=ScenaCapabilityContract(
            required_providers=frozenset(required_providers or {"openai"}),
            required_personas=frozenset(required_personas or {"analyst@1.0"}),
            required_pipes=frozenset(required_pipes or {"sanitize"}),
        ),
        metadata_extensions=scena_meta or _scena_meta(),
    )

    hub = _FakeRuntimeHub(
        {
            "providers": providers,
            "personas": personas,
            "pipes": pipes,
            "scenas": scenas,
        }
    )
    return hub, run_id


class TestScenaExecutionEnvelopeUnitX81N:
    def test_envelope_construction_is_deterministic(self) -> None:
        hub, run_id = _build_hub()
        ts = datetime(2026, 4, 14, 12, 30, tzinfo=timezone.utc)
        ctx = RuntimeBindingContext(hub=hub, workspace_id="ws-1", timestamp=ts)

        env_a = build_scena_execution_envelope(run_id, binding_context=ctx)
        env_b = build_scena_execution_envelope(run_id, binding_context=ctx)

        assert env_a.envelope_id == env_b.envelope_id
        assert env_a.envelope_hash == env_b.envelope_hash
        assert env_a.provenance.envelope_hash == env_b.provenance.envelope_hash
        assert env_a.provenance.registry_hash == env_b.provenance.registry_hash

    def test_binding_resolves_expected_assets(self) -> None:
        hub, run_id = _build_hub()
        env = build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
        )
        assert isinstance(env, ScenaExecutionEnvelope)
        assert sorted(env.bound_providers) == ["openai"]
        assert sorted(env.bound_personas) == ["analyst@1.0"]
        assert sorted(env.bound_pipes) == ["sanitize"]

    def test_envelope_contains_runtime_metadata_and_context_payloads(self) -> None:
        hub, run_id = _build_hub()
        ts = datetime(2026, 4, 14, 12, 45, tzinfo=timezone.utc)
        env = build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(
                hub=hub,
                workspace_id="ws-1",
                timestamp=ts,
            ),
        )
        assert "execution" in env.runtime_metadata
        assert "posture" in env.runtime_metadata
        assert "scena" in env.runtime_metadata
        assert "behavioral_matrix" in env.runtime_metadata
        assert "behavioral_trace" in env.runtime_metadata
        bindings = env.runtime_metadata.get("bindings", {})
        provider_meta = bindings.get("provider_metadata", {}).get("openai", {})
        persona_meta = bindings.get("persona_metadata", {}).get("analyst@1.0", {})
        pipe_meta = bindings.get("pipe_metadata", {}).get("sanitize", {})
        assert provider_meta.get("loader_trust_level") in {"trusted", "authorized"}
        assert provider_meta.get("loader_signature_status") in {"verified", "missing", "unverified"}
        assert persona_meta.get("loader_source_type") in {"workspace", "runtime", "unknown"}
        assert pipe_meta.get("loader_trust_level") in {"trusted", "authorized"}
        assert env.runtime_context["workspace_id"] == "ws-1"
        assert env.runtime_context["scena_hash"] == env.provenance.scena_hash
        assert env.runtime_context["registry_hash"] == env.provenance.registry_hash
        assert isinstance(env.sealing, EnvelopeSealingMetadata)
        assert env.sealing is not None
        assert env.sealing.envelope_hash == env.envelope_hash
        assert env.sealing.scena_hash == env.provenance.scena_hash
        assert env.sealing.registry_hash == env.provenance.registry_hash
        assert env.sealing.security_posture_hash == env.runtime_context["security_posture_hash"]
        assert env.sealing.sealing_posture == env.runtime_metadata["execution"]["runtime_posture"]
        security_posture = env.runtime_metadata["posture"]["security"]
        behavioral_matrix = env.runtime_metadata["behavioral_matrix"]
        behavioral_trace = env.runtime_metadata["behavioral_trace"]
        assert behavioral_matrix["evaluation_result"] == "pass"
        assert behavioral_trace["determinism_hash"] == behavioral_matrix["behavioral_determinism_hash"]
        assert set(
            [
                "security_level",
                "loader_trust",
                "provider_trust",
                "persona_trust",
                "pipe_trust",
                "federated_trust",
                "allowed_providers",
                "allowed_personas",
                "allowed_pipes",
                "allowed_federated_nodes",
                "provenance",
            ]
        ).issubset(set(security_posture))

    def test_replay_validation_accepts_canonical_envelope(self) -> None:
        hub, run_id = _build_hub()
        ts = datetime(2026, 4, 14, 13, 0, tzinfo=timezone.utc)
        env = build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(
                hub=hub,
                workspace_id="ws-1",
                timestamp=ts,
            ),
        )
        validate_replay_envelope(env)

    def test_replay_validation_blocks_hash_divergence(self) -> None:
        hub, run_id = _build_hub()
        ts = datetime(2026, 4, 14, 13, 5, tzinfo=timezone.utc)
        env = build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(
                hub=hub,
                workspace_id="ws-1",
                timestamp=ts,
            ),
        )
        tampered = ScenaExecutionEnvelope(
            envelope_id=env.envelope_id,
            run_id=env.run_id,
            scena_config=env.scena_config,
            bound_providers=dict(env.bound_providers),
            bound_personas=dict(env.bound_personas),
            bound_pipes=dict(env.bound_pipes),
            execution_context=env.execution_context,
            provenance=env.provenance,
            evaluator_results=env.evaluator_results,
            evaluator_diagnostics=env.evaluator_diagnostics,
            provenance_chain=env.provenance_chain,
            envelope_hash="deadbeef",
            sealing=env.sealing,
            runtime_metadata=dict(env.runtime_metadata),
            runtime_context=dict(env.runtime_context),
        )
        with pytest.raises(ScenaExecutionEnvelopeError, match="hash mismatch"):
            validate_replay_envelope(tampered)

    def test_envelope_uses_deterministic_recorded_timestamp_when_unspecified(self) -> None:
        hub, run_id = _build_hub()
        env_a = build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
        )
        env_b = build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
        )
        assert env_a.execution_context.timestamp == env_b.execution_context.timestamp
        assert env_a.execution_context.timestamp == env_a.scena_config.created_at

    def test_runtime_determinism_validation_blocks_missing_posture_hash(self) -> None:
        hub, run_id = _build_hub()
        ts = datetime(2026, 4, 14, 13, 10, tzinfo=timezone.utc)
        env = build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(
                hub=hub,
                workspace_id="ws-1",
                timestamp=ts,
            ),
        )
        tampered = ScenaExecutionEnvelope(
            envelope_id=env.envelope_id,
            run_id=env.run_id,
            scena_config=env.scena_config,
            bound_providers=dict(env.bound_providers),
            bound_personas=dict(env.bound_personas),
            bound_pipes=dict(env.bound_pipes),
            execution_context=env.execution_context,
            provenance=env.provenance,
            evaluator_results=env.evaluator_results,
            evaluator_diagnostics=env.evaluator_diagnostics,
            provenance_chain=env.provenance_chain,
            envelope_hash=env.envelope_hash,
            sealing=env.sealing,
            runtime_metadata=dict(env.runtime_metadata),
            runtime_context={k: v for k, v in dict(env.runtime_context).items() if k != "posture_hash"},
        )
        with pytest.raises(ScenaExecutionEnvelopeError, match="posture hash"):
            validate_runtime_determinism(tampered)

    def test_replay_validation_blocks_security_posture_hash_divergence(self) -> None:
        hub, run_id = _build_hub()
        env = build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
        )
        tampered = ScenaExecutionEnvelope(
            envelope_id=env.envelope_id,
            run_id=env.run_id,
            scena_config=env.scena_config,
            bound_providers=dict(env.bound_providers),
            bound_personas=dict(env.bound_personas),
            bound_pipes=dict(env.bound_pipes),
            execution_context=env.execution_context,
            provenance=env.provenance,
            evaluator_results=env.evaluator_results,
            evaluator_diagnostics=env.evaluator_diagnostics,
            provenance_chain=env.provenance_chain,
            envelope_hash=env.envelope_hash,
            sealing=EnvelopeSealingMetadata(
                sealing_version=env.sealing.sealing_version,
                sealing_timestamp=env.sealing.sealing_timestamp,
                sealing_posture=env.sealing.sealing_posture,
                sealing_provenance=env.sealing.sealing_provenance,
                scena_hash=env.sealing.scena_hash,
                registry_hash=env.sealing.registry_hash,
                envelope_hash=env.sealing.envelope_hash,
                security_posture_hash="deadbeef",
            ) if env.sealing is not None else None,
            runtime_metadata=dict(env.runtime_metadata),
            runtime_context=dict(env.runtime_context),
        )
        with pytest.raises(ScenaExecutionEnvelopeError, match="security posture hash"):
            validate_replay_envelope(tampered)

    def test_execution_context_is_immutable(self) -> None:
        context = ExecutionContext(
            run_id="r1",
            workspace_id="ws-1",
            posture="default",
            security_level="authorized",
            timestamp=datetime(2026, 4, 14, 12, 0, tzinfo=timezone.utc),
            parameters={"x": 1},
            environment={"env": "test"},
        )
        with pytest.raises(FrozenInstanceError):
            context.posture = "strict"  # type: ignore[misc]
        with pytest.raises(TypeError):
            context.parameters["x"] = 2  # type: ignore[index]

    def test_missing_provider_blocks_envelope_creation(self) -> None:
        hub, run_id = _build_hub(required_providers={"missing-provider"})
        with pytest.raises(ScenaExecutionEnvelopeError, match="X7C61"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
            )

    def test_governance_violation_blocks(self) -> None:
        provider_meta = _asset_meta(execution_allowed=False)
        hub, run_id = _build_hub(provider_meta=provider_meta)
        with pytest.raises(ScenaExecutionEnvelopeError, match="X7C62"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
            )

    def test_workspace_boundary_violation_blocks(self) -> None:
        provider_meta = _asset_meta(workspace_id="ws-other")
        hub, run_id = _build_hub(provider_meta=provider_meta)
        with pytest.raises(ScenaExecutionEnvelopeError, match="X7C63"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
            )

    def test_security_violation_blocks_untrusted_in_strict(self) -> None:
        provider_meta = _asset_meta(trust_level="untrusted")
        hub, run_id = _build_hub(provider_meta=provider_meta)
        with pytest.raises(ScenaExecutionEnvelopeError, match="X7C64"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(
                    hub=hub,
                    workspace_id="ws-1",
                    posture="strict",
                    allow_untrusted_assets=False,
                ),
            )

    def test_precedence_conflict_blocks(self) -> None:
        provider_meta = _asset_meta(precedence_conflict=True)
        hub, run_id = _build_hub(provider_meta=provider_meta)
        with pytest.raises(ScenaExecutionEnvelopeError, match="X7C65"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
            )

    def test_federation_remote_blocked_without_permission(self) -> None:
        provider_meta = _asset_meta(federation_boundary="remote")
        hub, run_id = _build_hub(provider_meta=provider_meta)
        with pytest.raises(ScenaExecutionEnvelopeError, match="X7C66"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(
                    hub=hub,
                    workspace_id="ws-1",
                    allow_remote_execution=False,
                ),
            )

    def test_expected_registry_hash_mismatch_blocks(self) -> None:
        hub, run_id = _build_hub()
        with pytest.raises(ScenaExecutionEnvelopeError, match="X7C67"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(
                    hub=hub,
                    workspace_id="ws-1",
                    expected_registry_hash="mismatched",
                ),
            )

    def test_diagnostics_are_emitted_on_failure(self) -> None:
        diags: list[dict[str, Any]] = []
        hub, run_id = _build_hub(required_providers={"missing-provider"})
        with pytest.raises(ScenaExecutionEnvelopeError):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(
                    hub=hub,
                    workspace_id="ws-1",
                    attach_diagnostic=diags.append,
                ),
            )
        assert diags
        assert diags[0]["code"] == "X7C61"

    def test_guest_trust_is_allowed_with_warning_when_scena_is_guest(self) -> None:
        provider_meta = _asset_meta(trust_level="guest")
        provider_meta["security_contract"]["trust_authority"] = "external-ca"
        persona_meta = _asset_meta(trust_level="guest")
        persona_meta["security_contract"]["trust_authority"] = "external-ca"
        pipe_meta = _asset_meta(trust_level="guest")
        pipe_meta["security_contract"]["trust_authority"] = "external-ca"
        hub, run_id = _build_hub(
            provider_meta=provider_meta,
            persona_meta=persona_meta,
            pipe_meta=pipe_meta,
            scena_meta=_scena_meta(trust_level="guest"),
        )

        diagnostics: list[dict[str, Any]] = []
        env = build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(
                hub=hub,
                workspace_id="ws-1",
                attach_diagnostic=diagnostics.append,
            ),
        )
        assert env.runtime_metadata["execution"]["runtime_trust_level"] in {"guest", "trusted"}
        assert any(item.get("code") == "X8421" for item in diagnostics)

    def test_missing_signature_fails_closed(self) -> None:
        provider_meta = _asset_meta()
        provider_meta["security_contract"]["signature_status"] = "missing"
        hub, run_id = _build_hub(provider_meta=provider_meta)
        with pytest.raises(ScenaExecutionEnvelopeError, match="X8423"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
            )

    def test_invalid_trust_metadata_blocks(self) -> None:
        provider_meta = _asset_meta()
        provider_meta["security_contract"]["trust_compatibility"] = "incompatible"
        hub, run_id = _build_hub(provider_meta=provider_meta)
        with pytest.raises(ScenaExecutionEnvelopeError, match="X8422"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
            )

    def test_trust_mismatch_blocks_when_scena_requires_trusted(self) -> None:
        provider_meta = _asset_meta(trust_level="guest")
        provider_meta["security_contract"]["trust_authority"] = "external-ca"
        hub, run_id = _build_hub(provider_meta=provider_meta)
        with pytest.raises(ScenaExecutionEnvelopeError, match="X8424|X8422"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
            )

    def test_runtime_metadata_contains_binding_trust_posture(self) -> None:
        hub, run_id = _build_hub()
        env = build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
        )
        trust_posture = env.runtime_metadata["posture"]["trust"]
        assert "scena_trust" in trust_posture
        assert "binding_trust" in trust_posture
        assert "registry_trust" in trust_posture
        assert isinstance(trust_posture.get("trust_provenance"), list)

    def test_trust_classification_is_deterministic_for_identical_inputs(self) -> None:
        provider_meta = _asset_meta()
        hub_a, run_id_a = _build_hub(provider_meta=provider_meta)
        hub_b, run_id_b = _build_hub(provider_meta=provider_meta)
        ts = datetime(2026, 4, 14, 16, 30, tzinfo=timezone.utc)
        env_a = build_scena_execution_envelope(
            run_id_a,
            binding_context=RuntimeBindingContext(hub=hub_a, workspace_id="ws-1", timestamp=ts),
        )
        env_b = build_scena_execution_envelope(
            run_id_b,
            binding_context=RuntimeBindingContext(hub=hub_b, workspace_id="ws-1", timestamp=ts),
        )
        assert env_a.runtime_metadata["posture"]["trust"] == env_b.runtime_metadata["posture"]["trust"]

    def test_envelope_hash_changes_when_binding_trust_changes(self) -> None:
        base_meta = _asset_meta()
        guest_meta = _asset_meta(trust_level="guest")
        guest_meta["security_contract"]["trust_authority"] = "external-ca"
        guest_persona_meta = _asset_meta(trust_level="guest")
        guest_persona_meta["security_contract"]["trust_authority"] = "external-ca"
        guest_pipe_meta = _asset_meta(trust_level="guest")
        guest_pipe_meta["security_contract"]["trust_authority"] = "external-ca"

        hub_a, run_id_a = _build_hub(provider_meta=base_meta)
        hub_b, run_id_b = _build_hub(
            provider_meta=guest_meta,
            persona_meta=guest_persona_meta,
            pipe_meta=guest_pipe_meta,
            scena_meta=_scena_meta(trust_level="guest"),
        )
        ts = datetime(2026, 4, 14, 16, 45, tzinfo=timezone.utc)
        env_a = build_scena_execution_envelope(
            run_id_a,
            binding_context=RuntimeBindingContext(hub=hub_a, workspace_id="ws-1", timestamp=ts),
        )
        env_b = build_scena_execution_envelope(
            run_id_b,
            binding_context=RuntimeBindingContext(hub=hub_b, workspace_id="ws-1", timestamp=ts),
        )
        assert env_a.envelope_hash != env_b.envelope_hash

    def test_evaluator_payload_receives_asset_trust_levels(self) -> None:
        hub, run_id = _build_hub()
        build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
        )
        assert hub.last_evaluator_call is not None
        metadata_extensions = hub.last_evaluator_call["metadata_extensions"]
        security = metadata_extensions["security_contract"]
        assert "asset_trust_levels" in security
        assert "provider:openai" in security["asset_trust_levels"]
        assert "openai" in security["asset_trust_levels"]


class TestScenaExecutionEnvelopeIntegrationX81N:
    def test_execution_fails_if_binding_fails(self) -> None:
        hub, run_id = _build_hub(required_pipes={"missing-pipe"})
        with pytest.raises(ScenaExecutionEnvelopeError):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
            )

    def test_replay_seal_produces_stable_hashes(self) -> None:
        hub, run_id = _build_hub()
        ctx = RuntimeBindingContext(
            hub=hub,
            workspace_id="ws-1",
            timestamp=datetime(2026, 4, 14, 14, 0, tzinfo=timezone.utc),
        )
        env = build_scena_execution_envelope(run_id, binding_context=ctx)
        seal_a = seal_execution_envelope(env)
        seal_b = seal_execution_envelope(env)
        assert seal_a.envelope_hash == seal_b.envelope_hash
        assert dict(seal_a.bound_asset_hashes) == dict(seal_b.bound_asset_hashes)

    def test_replay_envelope_matches_original_envelope(self) -> None:
        hub, run_id = _build_hub()
        ts = datetime(2026, 4, 14, 14, 30, tzinfo=timezone.utc)
        ctx = RuntimeBindingContext(hub=hub, workspace_id="ws-1", timestamp=ts)
        env_a = build_scena_execution_envelope(run_id, binding_context=ctx)
        env_b = build_scena_execution_envelope(run_id, binding_context=ctx)
        assert replay_equivalent(env_a, env_b) is True

    def test_federation_rule_enforced(self) -> None:
        provider_meta = _asset_meta(federation_boundary="federated")
        hub, run_id = _build_hub(provider_meta=provider_meta)
        with pytest.raises(ScenaExecutionEnvelopeError, match="X7C66"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
            )

    def test_precedence_rule_enforced(self) -> None:
        provider_meta = _asset_meta(precedence_conflict=True)
        hub, run_id = _build_hub(provider_meta=provider_meta)
        with pytest.raises(ScenaExecutionEnvelopeError, match="X7C65"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(hub=hub, workspace_id="ws-1"),
            )

    def test_integrity_preflight_uses_persistence_store(self) -> None:
        # Persist a tampered scena record; envelope creation must fail with X7C68.
        hub, run_id = _build_hub()
        store = InMemoryScenaPersistenceStore()
        valid_env = build_scena_execution_envelope(
            run_id,
            binding_context=RuntimeBindingContext(
                hub=hub,
                workspace_id="ws-1",
                timestamp=datetime(2026, 4, 14, 15, 0, tzinfo=timezone.utc),
            ),
        )
        scenas = hub.get_registry("scenas")
        scena_entry = scenas.get_entry(run_id)
        scena_cfg = scena_entry.adapter_config["adapter"]
        scena_caps = scenas.capabilities(run_id)
        from chorais.scena.persistence import serialize_scena

        record = serialize_scena(scena_cfg, scena_caps, scena_entry.metadata_extensions)
        tampered = ScenaRecord(
            run_id=record.run_id,
            assembly_id=record.assembly_id,
            parameters_hash=record.parameters_hash,
            created_at=record.created_at,
            owner=record.owner,
            version=record.version,
            scena_config=record.scena_config,
            capabilities_contract=record.capabilities_contract,
            metadata_extensions=record.metadata_extensions,
            canonical_hash="deadbeef",
        )
        store.write(run_id, tampered)

        with pytest.raises(ScenaExecutionEnvelopeError, match="X7C68"):
            build_scena_execution_envelope(
                run_id,
                binding_context=RuntimeBindingContext(
                    hub=hub,
                    workspace_id="ws-1",
                    persistence_store=store,
                    timestamp=valid_env.execution_context.timestamp,
                ),
            )
