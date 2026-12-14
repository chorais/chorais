from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import MagicMock

from chorais.admission_security_gate import (
    LoaderEnforcementAction,
    LoaderTrustClass,
    run_loader_admission_security_gate_authoritative,
)
from chorais.execution.admission import RegistryExtensionLoader
from chorais.registry_entry_boundary_adapter import run_admission_security_gate_authoritative


def _trusted_payload() -> dict[str, object]:
    return {
        "category": "providers",
        "source_type": "workspace",
        "admission_mechanism": "runtime_hub_builder",
        "version": "1.2.3",
        "metadata": {"entry_point": "tests.provider:trusted"},
        "provenance_chain": [{"source": "workspace", "entry_id": "trusted"}],
        "signature_status": "verified",
        "signature_authority": "registry-hub",
        "signature_revoked": False,
        "signature_expired": False,
    }


def test_authoritative_gate_accepts_trusted_loader() -> None:
    result = run_loader_admission_security_gate_authoritative(
        "trusted_loader",
        "providers",
        payload=_trusted_payload(),
        provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
    )

    assert result.accepted is True
    assert result.trust_class == LoaderTrustClass.TRUSTED
    assert result.enforcement_action == LoaderEnforcementAction.ACCEPT
    assert result.security_metadata.trust_level.value == "trusted"


def test_authoritative_gate_accepts_guest_with_warning() -> None:
    payload = _trusted_payload()
    payload["signature_authority"] = "external-ca"

    result = run_loader_admission_security_gate_authoritative(
        "guest_loader",
        "providers",
        payload=payload,
        provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
    )

    assert result.accepted is True
    assert result.trust_class == LoaderTrustClass.GUEST
    assert result.enforcement_action == LoaderEnforcementAction.WARN
    assert any(diag.code == "X8416" for diag in result.diagnostics)


def test_authoritative_gate_blocks_untrusted_loader() -> None:
    payload = _trusted_payload()
    payload["signature_status"] = "invalid"

    result = run_loader_admission_security_gate_authoritative(
        "bad_sig_loader",
        "providers",
        payload=payload,
        provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
    )

    assert result.accepted is False
    assert result.trust_class == LoaderTrustClass.UNTRUSTED
    assert result.enforcement_action == LoaderEnforcementAction.BLOCK
    assert any(diag.code == "X8413" for diag in result.diagnostics)


def test_authoritative_gate_fails_closed_on_missing_signature() -> None:
    payload = _trusted_payload()
    payload["signature_status"] = "missing"

    result = run_loader_admission_security_gate_authoritative(
        "missing_sig_loader",
        "providers",
        payload=payload,
        provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
    )

    assert result.accepted is False
    assert result.trust_class == LoaderTrustClass.UNKNOWN
    assert result.enforcement_action == LoaderEnforcementAction.FAIL_CLOSED
    assert any(diag.code == "X8412" for diag in result.diagnostics)


def test_authoritative_gate_fails_closed_on_missing_metadata_or_provenance() -> None:
    payload = {
        "category": "providers",
        "source_type": "workspace",
        "version": "1.2.3",
        "metadata": {},
        "provenance_chain": [],
        "signature_status": "verified",
        "signature_authority": "registry-hub",
    }

    result = run_loader_admission_security_gate_authoritative(
        "missing_meta_loader",
        "providers",
        payload=payload,
        provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
    )

    assert result.accepted is False
    assert result.trust_class == LoaderTrustClass.UNKNOWN
    assert result.enforcement_action == LoaderEnforcementAction.FAIL_CLOSED
    assert any(diag.code == "X8414" for diag in result.diagnostics)
    assert any(diag.code == "X8415" for diag in result.diagnostics)


def test_authoritative_gate_is_deterministic() -> None:
    payload = _trusted_payload()
    first = run_loader_admission_security_gate_authoritative(
        "stable_loader",
        "providers",
        payload=payload,
        provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
    )
    second = run_loader_admission_security_gate_authoritative(
        "stable_loader",
        "providers",
        payload=payload,
        provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
    )

    assert first.as_dict()["trust_class"] == second.as_dict()["trust_class"]
    assert first.as_dict()["enforcement_action"] == second.as_dict()["enforcement_action"]
    assert first.security_metadata.canonical_payload() == second.security_metadata.canonical_payload()


def test_wrapper_returns_compat_shape_with_rejection_reason() -> None:
    payload = _trusted_payload()
    payload["signature_status"] = "missing"
    result = run_admission_security_gate_authoritative(
        entry_id="compat_loader",
        payload=payload,
        provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
    )
    assert result.accepted is False
    assert result.rejection_reason is not None
    assert result.security_metadata.get("trust_level") == "untrusted"


def test_registry_loader_blocks_unsigned_entrypoint_before_import() -> None:
    loader = RegistryExtensionLoader(group_prefix="chorus")
    ep = MagicMock()
    # A-1 three-source version-carrier double (name-encoded version,
    # distribution cross-validation) so the version gate passes and this
    # test exercises the X8419 signature gate proper.
    ep.name = "unsafe_plugin@1.0.0"
    ep.value = "plugins.unsafe:adapter"
    ep.dist = SimpleNamespace(version="1.0.0")
    ep.signature_status = "missing"
    ep.signature_authority = ""
    ep.signature_revoked = False
    ep.signature_expired = False
    ep.provenance_chain = [{"source": "entry_point", "entry_name": "unsafe_plugin"}]
    ep.load.side_effect = AssertionError("ep.load must not be called when gate fails")

    loader._load_entry_point(ep, "providers", "_providers")

    assert "unsafe_plugin" not in loader.providers
    assert loader.load_errors
    assert any(diag.get("code") == "X8419" for diag in loader.boundary_diagnostics)
