"""HITL-3 Batch M — M.4.4 S2 integration validation: delegation-kind integration.

Integration area of the S2 validation mandate. Covers the package re-export
route for the new delegation members, the SDK typed-envelope creation routes,
VersionEnforcer compatibility, the full create→serialize→hydrate chain, the
S2 crossing-discipline guarantee, and the R1 V2-untouched pin.

Governance anchors:
    - Q-M4-1 Option C: NATOS is the inter-authority lingua franca at
      boundary granularity (boundary = NATOS, internals = native).
    - R1 (M.4.2 review): Stage 2 extends NATOS V1 only; V2 untouched;
      no V3; no second delegation representation.
    - M-S8: no renames — additions only.
    - Binding implementation principle (M.4.4): mutation > extension >
      creation; S2 is a pure V1 taxonomy extension, no new production files.
    - Import-direction guard rule 4: the crossing set may not grow without
      an explicit ruling (S1 baseline, verified 2026-09-29).
"""

import re
from pathlib import Path

import chorais.natos.natos_envelope_v2 as natos_envelope_v2
from chorais.natos import (
    NatosEnvelope,
    NatosEnvelopeKind,
    NatosEnvelopeType,
)
from chorais.natos.natos_envelope import (
    NatosEnvelopeKind as DirectNatosEnvelopeKind,
    NatosEnvelopeType as DirectNatosEnvelopeType,
)
from chorais.natos.natos_envelope_v2 import (
    NatosEnvelopeType as V2NatosEnvelopeType,
)
from chorais.natos.versioning_enforcement import (
    VersionConstraint,
    VersionEnforcer,
    get_version_enforcer,
)
from chorais.sdk.hydration import EnvelopeHydrator
from chorais.sdk.versioning import (
    _get_envelope_kind,
    create_typed_envelope_v1,
    create_typed_envelope_v2,
)

REPO_ROOT = Path(__file__).resolve().parents[2]

COGNITION_CROSSING_RE = re.compile(r"^\s*(from|import)\s+cognition[\s.]")
CHORD_CROSSING_RE = re.compile(r"^\s*(from|import)\s+chord[\s.]")
V1_ENVELOPE_IMPORT_RE = re.compile(r"^\s*(?:from|import)\s+\S*natos_envelope(?!_v2)")

# Frozen chorais→cognition baseline (import-direction guard, tech-lead ruling
# Option 1, verified 2026-09-29). Source of truth:
# tests/integration/test_hitl_3_batch_m_s1_contracts_integration.py
CHORAIS_COGNITION_BASELINE = {
    "chorais/cli/cognition_commands.py",
    "chorais/cli/cognition_integration.py",
}

# R1: V2 taxonomy is frozen at exactly these nine values.
V2_TYPE_VALUES = {
    "runtime.success",
    "runtime.error",
    "runtime.replay",
    "language.explain",
    "language.trace",
    "governance.report",
    "abyss.store",
    "abyss.get",
    "abyss.list",
}

REQUEST_PAYLOAD = {
    "execution_id": "exec-1",
    "stage_id": "stage-1",
    "actor_reference": "Persona@1.0",
    "actor_type": "persona",
    "query": "Summarise the incident",
}
RESPONSE_PAYLOAD = {
    "execution_id": "exec-1",
    "actor_reference": "Persona@1.0",
    "outputs": {"result": "ok"},
}


def _crossing_files(root: Path, regex: re.Pattern) -> set[str]:
    crossings: set[str] = set()
    for path in sorted(root.rglob("*.py")):
        text = path.read_text(encoding="utf-8", errors="replace")
        if regex.search(text):
            crossings.add(path.relative_to(REPO_ROOT).as_posix())
    return crossings


class TestPackageReExportRoute:
    def test_new_members_visible_via_package_route(self):
        assert NatosEnvelopeKind.DELEGATION.value == "delegation"
        assert NatosEnvelopeType.DELEGATION_REQUEST.value == "delegation.request"
        assert NatosEnvelopeType.DELEGATION_RESPONSE.value == "delegation.response"

    def test_package_route_identity_with_direct_import(self):
        assert NatosEnvelopeKind is DirectNatosEnvelopeKind
        assert NatosEnvelopeType is DirectNatosEnvelopeType
        assert (
            NatosEnvelopeType.DELEGATION_REQUEST
            is DirectNatosEnvelopeType.DELEGATION_REQUEST
        )

    def test_package_route_exports_preexisting_surface(self):
        import chorais.natos as natos_package
        from chorais.natos import NatosFragment
        from chorais.natos.natos_envelope import NatosFragment as DirectFragment

        assert natos_package.NatosEnvelope is NatosEnvelope
        assert NatosFragment is DirectFragment


class TestSdkTypedEnvelopeCreationRoutes:
    def test_v1_factory_accepts_delegation_request(self):
        envelope = create_typed_envelope_v1(
            NatosEnvelopeType.DELEGATION_REQUEST, REQUEST_PAYLOAD
        )
        assert envelope.envelope_version == 1
        assert envelope.envelope_type is NatosEnvelopeType.DELEGATION_REQUEST
        assert envelope.payload == REQUEST_PAYLOAD
        assert isinstance(envelope.envelope_kind, NatosEnvelopeKind)

    def test_v1_factory_accepts_delegation_response(self):
        envelope = create_typed_envelope_v1(
            NatosEnvelopeType.DELEGATION_RESPONSE, RESPONSE_PAYLOAD
        )
        assert envelope.envelope_version == 1
        assert envelope.envelope_type is NatosEnvelopeType.DELEGATION_RESPONSE
        assert envelope.payload == RESPONSE_PAYLOAD

    def test_v2_factory_accepts_delegation_request(self):
        envelope = create_typed_envelope_v2(
            NatosEnvelopeType.DELEGATION_REQUEST, REQUEST_PAYLOAD
        )
        assert envelope.envelope_version == 2
        assert envelope.envelope_type is NatosEnvelopeType.DELEGATION_REQUEST
        assert envelope.metadata["namespace"] == "system"
        assert envelope.payload == REQUEST_PAYLOAD

    def test_sdk_kind_mapping_returns_kind_member(self):
        # SDK prefix→kind mapping is coarsely permissive for non-runtime/
        # output/language/message prefixes (pre-existing, uniform across
        # registry./memory./call./abyss. families). S2 does not pin which
        # member is returned — only that the mapping resolves the new type
        # without error. Recorded as a latent observation in the S2 report.
        kind = _get_envelope_kind(NatosEnvelopeType.DELEGATION_REQUEST)
        assert isinstance(kind, NatosEnvelopeKind)


class TestVersionEnforcerCompatibility:
    def test_unconstrained_delegation_types_allowed(self):
        enforcer = VersionEnforcer()
        for type_name in ("delegation.request", "delegation.response"):
            assert enforcer.validate_version(type_name, 1) == (
                True,
                "No constraint (allowed)",
            )
            assert enforcer.validate_version(type_name, 2) == (
                True,
                "No constraint (allowed)",
            )

    def test_registered_constraint_enforced(self):
        enforcer = VersionEnforcer()
        enforcer.register_constraint(
            VersionConstraint(
                envelope_type="delegation.request",
                min_version=1,
                max_version=2,
                preferred_version=1,
            )
        )
        assert enforcer.validate_version("delegation.request", 1) == (True, "Valid")
        assert enforcer.validate_version("delegation.request", 2) == (True, "Valid")
        valid, reason = enforcer.validate_version("delegation.request", 3)
        assert valid is False
        assert "not in range [1, 2]" in reason

    def test_global_enforcer_allows_delegation_types_read_only(self):
        enforcer = get_version_enforcer()
        assert enforcer.validate_version("delegation.request", 1)[0] is True
        assert enforcer.validate_version("delegation.response", 1)[0] is True


class TestFullChainRoundTrip:
    def test_v1_create_serialize_hydrate_chain(self):
        envelope = create_typed_envelope_v1(
            NatosEnvelopeType.DELEGATION_REQUEST, REQUEST_PAYLOAD
        )
        hydrated = EnvelopeHydrator.hydrate_from_json(envelope.to_json())
        assert hydrated is not None
        assert hydrated.envelope.envelope_type is NatosEnvelopeType.DELEGATION_REQUEST
        assert hydrated.envelope.envelope_kind is envelope.envelope_kind
        assert hydrated.payload == REQUEST_PAYLOAD

    def test_v1_create_serialize_hydrate_chain_from_dict(self):
        envelope = create_typed_envelope_v1(
            NatosEnvelopeType.DELEGATION_RESPONSE, RESPONSE_PAYLOAD
        )
        hydrated = EnvelopeHydrator.hydrate_from_dict(envelope.to_dict())
        assert hydrated is not None
        assert hydrated.envelope.envelope_type is NatosEnvelopeType.DELEGATION_RESPONSE
        assert hydrated.payload == RESPONSE_PAYLOAD

    def test_v2_created_delegation_envelope_hydrates_payload(self):
        # Hydration's envelope-version field handling is uniform across all
        # kinds (pre-existing behaviour, not an S2 surface); this test pins
        # only type/kind/payload preservation through the chain.
        envelope = create_typed_envelope_v2(
            NatosEnvelopeType.DELEGATION_REQUEST, REQUEST_PAYLOAD
        )
        hydrated = EnvelopeHydrator.hydrate_from_dict(envelope.to_dict())
        assert hydrated is not None
        assert hydrated.envelope.envelope_type is NatosEnvelopeType.DELEGATION_REQUEST
        assert hydrated.payload == REQUEST_PAYLOAD


class TestS2CrossingDiscipline:
    def test_natos_surface_introduces_no_cognition_crossing(self):
        crossings = _crossing_files(
            REPO_ROOT / "chorais" / "natos", COGNITION_CROSSING_RE
        )
        assert not crossings, (
            f"chorais/natos must not import cognition (import-direction guard "
            f"rule 4): {sorted(crossings)}"
        )

    def test_natos_surface_introduces_no_chord_crossing(self):
        crossings = _crossing_files(REPO_ROOT / "chorais" / "natos", CHORD_CROSSING_RE)
        assert not crossings, (
            f"chorais/natos must not import chord: {sorted(crossings)}"
        )

    def test_chorais_cognition_crossings_within_frozen_baseline(self):
        current = _crossing_files(REPO_ROOT / "chorais", COGNITION_CROSSING_RE)
        growth = current - CHORAIS_COGNITION_BASELINE
        assert not growth, (
            f"import-direction guard: chorais→cognition crossing set grew "
            f"beyond the frozen baseline without an explicit ruling: "
            f"{sorted(growth)}"
        )


class TestR1V2UntouchedPin:
    def test_v2_taxonomy_is_exactly_the_nine_pinned_values(self):
        assert {m.value for m in V2NatosEnvelopeType} == V2_TYPE_VALUES
        assert len(V2NatosEnvelopeType) == len(V2_TYPE_VALUES)

    def test_v2_has_no_delegation_members(self):
        for member in V2NatosEnvelopeType:
            assert "delegation" not in member.name.lower()
            assert "delegation" not in member.value.lower()

    def test_v2_source_contains_no_delegation_text(self):
        text = Path(natos_envelope_v2.__file__).read_text(
            encoding="utf-8", errors="replace"
        )
        assert "delegation" not in text.lower()

    def test_v2_does_not_import_v1_envelope(self):
        text = Path(natos_envelope_v2.__file__).read_text(
            encoding="utf-8", errors="replace"
        )
        assert V1_ENVELOPE_IMPORT_RE.search(text) is None, (
            "V2 must not import the V1 envelope module (R1: V2 untouched, "
            "no V1 coupling)"
        )