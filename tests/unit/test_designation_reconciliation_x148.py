"""PC-4 — Trusted-authority allowlist reconciliation tests (V-C3/U-4).

The hard-coded trusted-authority allowlist (tokens tracing to ``registry-hub``)
is reconciled at the designation layer: its tokens are declared legacy-bootstrap
designations, the gate token sets are sourced from the frozen designation
registry, and trust classification outcomes are byte-identical (trust semantics
unchanged). Also covers admission preservation, identity preservation, and the
registry-hub legacy bootstrap labelling on the runtime hub builder.
"""

from __future__ import annotations

from datetime import datetime, timezone
from unittest.mock import MagicMock

import pytest

from chorais.admission_security_gate import (
    LoaderEnforcementAction,
    LoaderTrustClass,
    _AUTHORITATIVE_TRUSTED_AUTHORITIES,
    run_loader_admission_security_gate_authoritative,
)
from chorais.core_identity import (
    RegistryIdentityVersionError,  # re-exported identity error surface (PC-2)
    build_identity_contract,
    canonical_entry_identity,
    resolve_identity_version,
)
from chorais.designation import (
    DECLARED_DESIGNATION_TOKENS,
    DesignationStatus,
    classify_designation,
)
from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.registry_errors import RegistryIdentityVersionError as RegistryIdentityVersionErrorDirect
from chorais.scena.execution_envelope import (
    BindingTrustAction,
    BindingTrustClass,
    _TRUSTED_AUTHORITIES,
    _assess_binding_trust,
)


class TestAllowlistReconciliation:
    def test_gate_token_sets_equal_declared_registry(self) -> None:
        assert _AUTHORITATIVE_TRUSTED_AUTHORITIES == DECLARED_DESIGNATION_TOKENS
        assert _TRUSTED_AUTHORITIES == DECLARED_DESIGNATION_TOKENS

    def test_every_allowlist_token_is_a_declared_designation(self) -> None:
        for token in _AUTHORITATIVE_TRUSTED_AUTHORITIES:
            assert classify_designation(token).status == DesignationStatus.DECLARED

    def test_no_undeclared_token_entered_the_gate_sets(self) -> None:
        assert _AUTHORITATIVE_TRUSTED_AUTHORITIES | _TRUSTED_AUTHORITIES == DECLARED_DESIGNATION_TOKENS


class TestTrustPreservation:
    def _payload(self, authority: str) -> dict[str, object]:
        return {
            "category": "providers",
            "source_type": "workspace",
            "admission_mechanism": "runtime_hub_builder",
            "version": "1.2.3",
            "metadata": {"entry_point": "tests.provider:trusted"},
            "provenance_chain": [{"source": "workspace", "entry_id": "trusted"}],
            "signature_status": "verified",
            "signature_authority": authority,
            "signature_revoked": False,
            "signature_expired": False,
        }

    def test_every_declared_designation_token_trust_classifies_trusted(self) -> None:
        for token in sorted(DECLARED_DESIGNATION_TOKENS):
            result = run_loader_admission_security_gate_authoritative(
                f"trusted_{token}",
                "providers",
                payload=self._payload(token),
                provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
            )
            assert result.accepted is True, token
            assert result.trust_class == LoaderTrustClass.TRUSTED, token
            assert result.enforcement_action == LoaderEnforcementAction.ACCEPT, token

    def test_undeclared_authority_is_untrusted_fail_closed(self) -> None:
        result = run_loader_admission_security_gate_authoritative(
            "untrusted_loader",
            "providers",
            payload=self._payload("rogue-authority"),
            provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
        )
        assert result.accepted is False
        assert result.trust_class == LoaderTrustClass.UNTRUSTED
        assert result.enforcement_action == LoaderEnforcementAction.BLOCK

    def test_gate_case_normalisation_is_unchanged_legacy_behaviour(self) -> None:
        # Recorded ambiguity A-D-1 (D-17 §7): the gate lowercases authorities
        # before comparison — legacy bootstrap behaviour preserved unchanged
        # (trust semantics unchanged). The designation layer classifies
        # exact tokens only; case variants are UNDECLARED there (x147 suite).
        result = run_loader_admission_security_gate_authoritative(
            "variant_loader",
            "providers",
            payload=self._payload("Registry-Hub"),
            provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
        )
        assert result.accepted is True
        assert result.trust_class == LoaderTrustClass.TRUSTED
        assert classify_designation("Registry-Hub").status == DesignationStatus.UNDECLARED

    def test_guest_authorities_unchanged(self) -> None:
        result = run_loader_admission_security_gate_authoritative(
            "guest_loader",
            "providers",
            payload=self._payload("external-ca"),
            provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
        )
        assert result.accepted is True
        assert result.trust_class == LoaderTrustClass.GUEST
        assert result.enforcement_action == LoaderEnforcementAction.WARN

    def test_scena_binding_trust_unchanged_for_declared_tokens(self) -> None:
        for token in sorted(DECLARED_DESIGNATION_TOKENS):
            assessment = _assess_binding_trust(
                category="providers",
                name="openai@1.0",
                metadata={
                    "security_contract": {
                        "trust_level": "trusted",
                        "trust_authority": token,
                        "trust_version": "1.0.0",
                        "signature_status": "verified",
                    },
                    "provenance_contract": {
                        "source_type": "workspace",
                        "provenance_chain": [f"workspace:{token}"],
                    },
                },
                scena_required_trust="trusted",
            )
            assert assessment.trust_class == BindingTrustClass.TRUSTED, token
            assert assessment.action == BindingTrustAction.ACCEPT, token

    def test_scena_binding_trust_unchanged_for_undeclared_token(self) -> None:
        assessment = _assess_binding_trust(
            category="providers",
            name="openai@1.0",
            metadata={
                "security_contract": {
                    "trust_level": "trusted",
                    "trust_authority": "rogue-authority",
                    "trust_version": "1.0.0",
                    "signature_status": "verified",
                },
                "provenance_contract": {
                    "source_type": "workspace",
                    "provenance_chain": ["workspace:openai"],
                },
            },
            scena_required_trust="trusted",
        )
        assert assessment.trust_class == BindingTrustClass.UNTRUSTED
        assert assessment.action == BindingTrustAction.BLOCK


class TestAdmissionPreservation:
    class _StubProvider:
        def invoke(self, request, context):
            del request, context
            return {"output": "ok"}

    def test_manual_registration_succeeds_with_legacy_bootstrap_token(self) -> None:
        hub = (
            RuntimeRegistryHubBuilder()
            .with_provider("openai", self._StubProvider(), identity_version="1.0")
            .build()
        )
        adapter = hub.providers.get("openai")
        assert adapter is not None
        metadata = hub.providers.get_metadata_extensions("openai")
        security = metadata["security_contract"]
        # The synthetic authority token is retained unchanged (trust semantics
        # unchanged) and is a declared legacy-bootstrap designation.
        assert security["trust_authority"] == "registry-hub"
        assert classify_designation(security["trust_authority"]).status == DesignationStatus.DECLARED
        assert classify_designation("registry-hub").designation.grants_nothing is True

    def test_manual_registration_identity_fields_unchanged(self) -> None:
        hub = (
            RuntimeRegistryHubBuilder()
            .with_provider("openai", self._StubProvider(), identity_version="1.0")
            .build()
        )
        entry = hub.providers.get_entry("openai")
        # Identity semantics (PC-2) surface unchanged through registration:
        # version is declared (fail-closed), namespace is workspace context.
        assert entry.version == "1.0"
        assert entry.namespace == "workspace"
        assert entry.category == "provider"


class TestIdentityPreservation:
    def test_fail_closed_versioning_unchanged(self) -> None:
        assert resolve_identity_version("researcher@1.0", None) == "1.0"
        assert resolve_identity_version("researcher", "2.0") == "2.0"
        with pytest.raises(RegistryIdentityVersionError):
            resolve_identity_version("researcher@1.0", "2.0")
        with pytest.raises(RegistryIdentityVersionError):
            resolve_identity_version("researcher", None)
        # The error surface is the PC-2 registry error type (single class, no dup).
        assert RegistryIdentityVersionError is RegistryIdentityVersionErrorDirect

    def test_canonical_identity_unchanged(self) -> None:
        assert canonical_entry_identity(category="Personas", name="Analyst@1.0") == "personas:analyst@1.0"

    def test_identity_contract_schema_unchanged(self) -> None:
        contract = build_identity_contract(
            category="providers",
            name="openai@1.0",
            namespace="workspace",
            adapter=MagicMock(),
            metadata_extensions={},
        )
        assert contract["schema"] == "x13.core.identity.v2"
        assert contract["payload"]["version"] == "1.0"
        assert contract["payload"]["namespace"] == "workspace"


class TestDesignationIsNotAuthority:
    def test_designation_surface_confers_nothing_on_admission_outcomes(self) -> None:
        # Designation classification alone must not flip any gate outcome:
        # the same payload with an undeclared authority blocks regardless of
        # the token's classification surface existing.
        payload = {
            "category": "providers",
            "source_type": "workspace",
            "admission_mechanism": "runtime_hub_builder",
            "version": "1.2.3",
            "metadata": {"entry_point": "tests.provider:x"},
            "provenance_chain": [{"source": "workspace", "entry_id": "x"}],
            "signature_status": "verified",
            "signature_authority": "rogue-authority",
            "signature_revoked": False,
            "signature_expired": False,
        }
        result = run_loader_admission_security_gate_authoritative(
            "rogue_loader",
            "providers",
            payload=payload,
            provenance={"source_type": "workspace", "source": "runtime_hub_builder"},
        )
        assert result.accepted is False
        assert result.trust_class == LoaderTrustClass.UNTRUSTED
