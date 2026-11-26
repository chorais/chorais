"""ECOS-D:5 — CLI Mode B provider transport: real-wired validation suite.

Work unit: ECOS-D:5 (CLI Mode B Transport & Installed Provider Invocation).
Authority: AD-ECOS-D-5-CS-01 (certified-surface gate satisfied — real-wired
provider-path validation mandatory, mock-only validation insufficient);
AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 (ECOS-D:5 advance execution authority;
deterministic-path byte-identity expectations binding); DECOR-ECOS.4;
D-R2/D-R3; P-S4–P-S8; DP-7.

Real-wired mandate (P-S5): every provider-path test executes the REAL
pipeline — real ``RuntimeRegistryHubBuilder`` hub (cwd workspace overlays),
real ``ProviderRegistry.register`` of a shipped production adapter
(``MockProviderAdapter`` — the deterministic no-mock/no-network vehicle),
real ``ExecutionContext``/``ProviderContext`` construction, real
``invoke_provider`` (X.9 gate → request build → ``ProviderExecutionRuntime``
→ backend), real engine bridge crossing, and the real CLI handler surface
through the published parser grammar. No provider-path component is mocked
or stubbed.

Hub-injection seam: ``handle_cognition_run`` builds its own hub internally;
the tests wrap the module's ``build_runtime_hub`` with a function that runs
the REAL builder and performs ONE real registration on the returned hub
(established R5 runtime-hub-injection precedent). The provider path
downstream of the hub is untouched.

Deterministic-path byte-identity is separately pinned by the P3/P4/S7
regression suites (this suite's no-provider test pins the observable
contract at the handler surface). Evidence pair:
tests/results/ECOS/ECOS-D/ECOS-D-5-provider-transport-real-wired.{log,xml}.
"""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from chorais.cli import cognition_integration as cognition_integration_module
from chorais.cli.cognition_integration import (
    DEFAULT_PERSONA_REFERENCE,
    handle_cognition_run,
)
from chorais.cli.main import _build_parser
from chorais.cli.provider_transport import (
    build_cli_delegation_request,
    build_cli_provider_context,
    build_cli_provider_transport,
)
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.runtime.delegated_provider import execute_delegated_provider_request

QUERY = "Summarise the plugin substrate positions"
PROVIDER = "ecosd5-mock"
MODEL = "mock-model"
MOCK_OUTPUT = "ecosd5-mock-output"


# ---------------------------------------------------------------------------
# Harness — P3 pattern: the published CLI grammar through the real parser.
# ---------------------------------------------------------------------------


def _parse(argv: list[str]) -> Any:
    return _build_parser().parse_args(argv)


def _version_context(execution_id: str) -> SimpleNamespace:
    return SimpleNamespace(execution_id=execution_id, trace_id=None)


def _register_ecosd5_mock(monkeypatch: pytest.MonkeyPatch) -> MockProviderAdapter:
    """Runtime-hub injection precedent (R5): the REAL ``build_runtime_hub()``
    runs (workspace overlays, real registries) and one real provider
    registration is added so the handler's internally built hub carries the
    adapter. The provider path downstream of the hub is untouched."""
    real_builder = cognition_integration_module.build_runtime_hub
    adapter = MockProviderAdapter(default_output=MOCK_OUTPUT)

    def builder() -> Any:
        hub = real_builder()
        hub.providers.register(PROVIDER, adapter, identity_version="1.0")
        return hub

    monkeypatch.setattr(cognition_integration_module, "build_runtime_hub", builder)
    return adapter


def _envelope_from_stdout(capsys: pytest.CaptureFixture[str]) -> dict[str, Any]:
    return json.loads(capsys.readouterr().out)


def _real_hub_with_mock() -> tuple[Any, MockProviderAdapter]:
    hub = cognition_integration_module.build_runtime_hub()
    adapter = MockProviderAdapter(default_output=MOCK_OUTPUT)
    hub.providers.register(PROVIDER, adapter, identity_version="1.0")
    return hub, adapter


def _gate_request(execution_id: str) -> Any:
    return build_cli_delegation_request(
        query=QUERY,
        actor_reference=DEFAULT_PERSONA_REFERENCE,
        provider=PROVIDER,
        actor_type="persona",
        execution_id=execution_id,
        trace_id=None,
    )


def _gate_context(hub: Any, execution_id: str) -> Any:
    return build_cli_provider_context(
        hub,
        execution_id=execution_id,
        actor_reference=DEFAULT_PERSONA_REFERENCE,
        actor_type="persona",
    )


def _gate_artefact(
    request: Any,
    *,
    provider_name: str = PROVIDER,
    replay: dict[str, Any] | None = None,
    governance: dict[str, Any] | None = None,
) -> dict[str, Any]:
    if replay is None:
        replay = {
            "delegation_counter": request.runtime_metadata["delegation_counter"],
            "delegation_identity": request.runtime_metadata["delegation_identity"],
        }
    metadata: dict[str, Any] = {
        "replay_metadata": replay,
        "query": QUERY,
    }
    if governance is not None:
        metadata["governance"] = governance
    return {
        "provider_name": provider_name,
        "model_name": None,
        "signal": {"text": QUERY},
        "parameters": {},
        "metadata": metadata,
    }


# ---------------------------------------------------------------------------
# Real-wired provider path (handler surface → bridge → real backend)
# ---------------------------------------------------------------------------


class TestECOSD5RealWiredProviderPath:
    def test_full_provider_path_executes_real_pipeline(
        self,
        tmp_path: Path,
        capsys: pytest.CaptureFixture[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        adapter = _register_ecosd5_mock(monkeypatch)
        trace_out = tmp_path / "operator" / "evidence" / "run.json"
        args = _parse(
            [
                "cognition",
                "run",
                QUERY,
                "--persona",
                DEFAULT_PERSONA_REFERENCE,
                "--provider",
                PROVIDER,
                "--model",
                MODEL,
                "--trace-out",
                str(trace_out),
            ]
        )
        exit_code = handle_cognition_run(
            args, version_context=_version_context("exec-ecosd5-5-real-1")
        )
        assert exit_code == 0
        envelope = _envelope_from_stdout(capsys)
        assert envelope["envelope_type"] == "delegation.response"
        payload = envelope["payload"]
        outputs = payload["outputs"]
        assert outputs["output"] == MOCK_OUTPUT
        assert outputs["provider"]["provider_name"] == PROVIDER
        assert outputs["provider"]["model_name"] == MODEL

        # Real backend evidence: exactly one real invocation through the
        # registered adapter, carrying the delegated request contract.
        assert adapter.invocation_count == 1
        call = adapter.calls[0]
        assert call["provider_name"] == PROVIDER
        assert call["model"] == MODEL
        assert QUERY in call["prompt"]
        call_metadata = call["metadata"]
        assert call_metadata["delegation_execution_id"] == "exec-ecosd5-5-real-1"
        assert call_metadata["delegation_counter"] == 1
        assert (
            call_metadata["delegation_identity"]
            == payload["replay_metadata"]["delegation_identity"]
        )
        # CLI D-5 posture: the empty governance contract is carried as-is;
        # the admission gate (ungoverned metadata → allowed) remained the
        # enforcement instrument inside invoke_provider.
        assert call_metadata["governance_contract"] == {}

        # Real per-run trace artefact persisted at the --trace-out operator
        # override (runtime evidence, never under tests/results/).
        assert trace_out.is_file()
        artefact = json.loads(trace_out.read_text(encoding="utf-8"))
        assert artefact["execution_id"] == "exec-ecosd5-5-real-1"
        assert artefact["chain"]["envelope_chain"]["verified"] is True

    def test_deterministic_path_unchanged_without_provider(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        trace_out = tmp_path / "operator" / "evidence" / "det.json"
        args = _parse(
            [
                "cognition",
                "run",
                QUERY,
                "--persona",
                DEFAULT_PERSONA_REFERENCE,
                "--trace-out",
                str(trace_out),
            ]
        )
        exit_code = handle_cognition_run(
            args, version_context=_version_context("exec-ecosd5-5-det-1")
        )
        assert exit_code == 0
        envelope = _envelope_from_stdout(capsys)
        assert envelope["envelope_type"] == "delegation.response"
        payload = envelope["payload"]
        # No provider block on the deterministic path (byte-identity surface).
        assert "provider" not in payload["outputs"]
        # D-8 echo: fresh CLI execution — counter 1, identity echoed verbatim.
        assert payload["replay_metadata"]["delegation_counter"] == 1
        assert payload["replay_metadata"]["delegation_identity"]
        assert trace_out.is_file()


# ---------------------------------------------------------------------------
# Loud resolution gates (M-S9 family; no silent defaults)
# ---------------------------------------------------------------------------


class TestECOSD5LoudResolutionGates:
    def test_unknown_provider_fails_loudly(
        self,
        tmp_path: Path,
        capsys: pytest.CaptureFixture[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        _register_ecosd5_mock(monkeypatch)
        args = _parse(
            [
                "cognition",
                "run",
                QUERY,
                "--persona",
                DEFAULT_PERSONA_REFERENCE,
                "--provider",
                "ecosd5-unregistered",
                "--model",
                MODEL,
                "--trace-out",
                str(tmp_path / "t.json"),
            ]
        )
        exit_code = handle_cognition_run(
            args, version_context=_version_context("exec-ecosd5-5-unknown-1")
        )
        assert exit_code == 1
        out = capsys.readouterr().out
        assert "ecosd5-unregistered" in out
        assert "not available" in out

    def test_provider_without_model_fails_loudly(
        self,
        tmp_path: Path,
        capsys: pytest.CaptureFixture[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        _register_ecosd5_mock(monkeypatch)
        args = _parse(
            [
                "cognition",
                "run",
                QUERY,
                "--persona",
                DEFAULT_PERSONA_REFERENCE,
                "--provider",
                PROVIDER,
                "--trace-out",
                str(tmp_path / "t.json"),
            ]
        )
        exit_code = handle_cognition_run(
            args, version_context=_version_context("exec-ecosd5-5-nomodel-1")
        )
        assert exit_code == 1
        out = capsys.readouterr().out
        assert "--model" in out

    def test_model_without_provider_fails_loudly(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        args = _parse(
            [
                "cognition",
                "run",
                QUERY,
                "--persona",
                DEFAULT_PERSONA_REFERENCE,
                "--model",
                MODEL,
                "--trace-out",
                str(tmp_path / "t.json"),
            ]
        )
        exit_code = handle_cognition_run(
            args, version_context=_version_context("exec-ecosd5-5-noprovider-1")
        )
        assert exit_code == 1
        out = capsys.readouterr().out
        assert "--provider" in out


# ---------------------------------------------------------------------------
# Shared substrate gates (direct, real pipeline, real registration)
# ---------------------------------------------------------------------------


class TestECOSD5SubstrateGates:
    def test_routing_drift_fails_loudly_before_any_provider_call(self) -> None:
        hub, adapter = _real_hub_with_mock()
        request = _gate_request("exec-ecosd5-5-gate-1")
        context = _gate_context(hub, "exec-ecosd5-5-gate-1")
        artefact = _gate_artefact(request, provider_name="other-provider")
        with pytest.raises(ValueError, match="delegation routing drift"):
            execute_delegated_provider_request(
                artefact,
                provider_name=PROVIDER,
                model_name=MODEL,
                request=request,
                context=context,
                require_governance_carriage=False,
            )
        assert adapter.invocation_count == 0

    def test_replay_echo_drift_fails_loudly_before_any_provider_call(self) -> None:
        hub, adapter = _real_hub_with_mock()
        request = _gate_request("exec-ecosd5-5-gate-2")
        context = _gate_context(hub, "exec-ecosd5-5-gate-2")
        artefact = _gate_artefact(
            request,
            replay={
                "delegation_counter": 2,
                "delegation_identity": request.runtime_metadata["delegation_identity"],
            },
        )
        with pytest.raises(ValueError, match="replay drift"):
            execute_delegated_provider_request(
                artefact,
                provider_name=PROVIDER,
                model_name=MODEL,
                request=request,
                context=context,
                require_governance_carriage=False,
            )
        assert adapter.invocation_count == 0

    def test_cr08_governance_carriage_enforced_when_required(self) -> None:
        # Host persona posture (require_governance_carriage=True, pinned by
        # PersonaExecutor._delegated_provider_execution): an artefact without
        # an authored governance contract fails loudly (CR-08) — the
        # ungoverned-default path never becomes the operational path.
        hub, adapter = _real_hub_with_mock()
        request = _gate_request("exec-ecosd5-5-gate-3")
        context = _gate_context(hub, "exec-ecosd5-5-gate-3")
        artefact = _gate_artefact(request)  # no governance key
        with pytest.raises(ValueError, match="CR-08"):
            execute_delegated_provider_request(
                artefact,
                provider_name=PROVIDER,
                model_name=MODEL,
                request=request,
                context=context,
                require_governance_carriage=True,
            )
        assert adapter.invocation_count == 0

    def test_cr08_satisfied_by_authored_contract_when_required(self) -> None:
        hub, _adapter = _real_hub_with_mock()
        request = _gate_request("exec-ecosd5-5-gate-4")
        context = _gate_context(hub, "exec-ecosd5-5-gate-4")
        artefact = _gate_artefact(
            request,
            governance={
                "profile_id": "default",
                "governance_contract": {"governance_schema_version": "1.0.0"},
            },
        )
        response = execute_delegated_provider_request(
            artefact,
            provider_name=PROVIDER,
            model_name=MODEL,
            request=request,
            context=context,
            require_governance_carriage=True,
        )
        assert response["provider_name"] == PROVIDER
        assert response["output_text"] == MOCK_OUTPUT

    def test_cli_transport_executes_without_governance_carriage_requirement(self) -> None:
        # CLI Mode B posture (AD-ECOS-D-5-CS-01): the explicit operator-facing
        # --provider invocation is the authorisation; the empty contract is
        # carried as-is and the admission gate remains the enforcement instrument.
        # Execution proceeds through the REAL pipeline (real hub → real
        # registered adapter → real invoke_provider).
        hub, adapter = _real_hub_with_mock()
        request = _gate_request("exec-ecosd5-5-gate-5")
        context = _gate_context(hub, "exec-ecosd5-5-gate-5")
        artefact = _gate_artefact(request)  # no governance key
        response = execute_delegated_provider_request(
            artefact,
            provider_name=PROVIDER,
            model_name=MODEL,
            request=request,
            context=context,
            require_governance_carriage=False,
        )
        assert response["provider_name"] == PROVIDER
        assert response["model_name"] == MODEL
        assert response["output_text"] == MOCK_OUTPUT
        assert adapter.invocation_count == 1
        call = adapter.calls[0]
        assert call["model"] == MODEL
        assert call["metadata"]["governance_contract"] == {}
        assert call["metadata"]["delegation_identity"] == (
            request.runtime_metadata["delegation_identity"]
        )