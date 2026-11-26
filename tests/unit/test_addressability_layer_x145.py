"""PC-4 M-C6 — Addressability layer tests (ADR-0152 identity → reference → locator).

Covers: addressability instantiation, tier classification, reference-form
classification, fail-closed reference resolution, fail-closed locator
resolution, and chain validation. Identity semantics are consumed, never
redefined (PC-2 closed). Diagnostic code space X7500–X7549.
"""

from __future__ import annotations

from unittest.mock import MagicMock

import pytest

from chorais.addressability import (
    ADDRESSABILITY_DIAGNOSTIC_CODE_SPACE,
    DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE,
    AddressabilityError,
    AddressabilityLocator,
    AddressabilityReferenceKind,
    AddressabilityTier,
    LocatorResolutionError,
    ReferenceResolutionError,
    parse_addressability_reference,
    resolve_addressability_locator,
    resolve_addressability_reference,
    validate_addressability_chain,
)
from chorais.core_identity import canonical_entry_identity


class TestTierModel:
    def test_realised_tiers_are_identity_reference_locator(self) -> None:
        assert AddressabilityTier.IDENTITY.value == "identity"
        assert AddressabilityTier.REFERENCE.value == "reference"
        assert AddressabilityTier.LOCATOR.value == "locator"
        assert len(AddressabilityTier) == 3

    def test_discovery_expression_tier_is_out_of_scope(self) -> None:
        assert DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE is True

    def test_diagnostic_code_space_is_allocated(self) -> None:
        assert ADDRESSABILITY_DIAGNOSTIC_CODE_SPACE == "X7500-X7549"


class TestReferenceClassification:
    def test_canonical_form(self) -> None:
        reference = parse_addressability_reference("providers:openai@1.0")
        assert reference.kind == AddressabilityReferenceKind.CANONICAL
        assert reference.category == "providers"
        assert reference.name == "openai"
        assert reference.version == "1.0"
        assert reference.shorthand is False

    def test_qualified_form(self) -> None:
        reference = parse_addressability_reference("openai@1.0")
        assert reference.kind == AddressabilityReferenceKind.QUALIFIED
        assert reference.category is None
        assert reference.version == "1.0"

    def test_composed_namespace_family_form(self) -> None:
        reference = parse_addressability_reference("example.chorais.qdrant.qdrant-db@2.0")
        assert reference.kind == AddressabilityReferenceKind.COMPOSED
        assert reference.version == "2.0"

    def test_shorthand_forms_are_never_identities(self) -> None:
        for raw in ("openai", "openai@latest", "example.plugin.registration"):
            reference = parse_addressability_reference(raw)
            assert reference.kind == AddressabilityReferenceKind.SHORTHAND
            assert reference.shorthand is True

    def test_unversioned_category_form_is_a_reference(self) -> None:
        reference = parse_addressability_reference("providers:openai")
        assert reference.kind == AddressabilityReferenceKind.UNVERSIONED
        assert reference.version is None
        assert reference.shorthand is True

    def test_case_is_preserved_no_implicit_equivalence(self) -> None:
        reference = parse_addressability_reference("Providers:OpenAI@1.0")
        assert reference.category == "Providers"
        assert reference.name == "OpenAI"

    @pytest.mark.parametrize(
        "raw",
        ["", "   ", "name@@1.0", "cat:name@1.0@2.0", "cat:@1.0", ":name@1.0", "cat:name@lat@est"],
    )
    def test_malformed_forms_fail_closed(self, raw: str) -> None:
        with pytest.raises(AddressabilityError, match="X7500"):
            parse_addressability_reference(raw)

    def test_reference_never_promotes_to_identity_tier(self) -> None:
        reference = parse_addressability_reference("providers:openai@1.0")
        assert reference.tier == AddressabilityTier.REFERENCE


class TestReferenceResolution:
    def test_canonical_reference_resolves_through_identity_surface(self) -> None:
        resolution = resolve_addressability_reference("providers:openai@1.0")
        assert resolution.version == "1.0"
        assert resolution.canonical_identity == "providers:openai@1.0"
        assert resolution.chain_ready is True
        # Canonical form is computed by the PC-2 identity surface, never re-derived.
        assert resolution.canonical_identity == canonical_entry_identity(
            category="providers", name="openai", version="1.0"
        )

    def test_shorthand_fails_closed_without_declared_version(self) -> None:
        with pytest.raises(ReferenceResolutionError, match="X7501"):
            resolve_addressability_reference("openai")
        with pytest.raises(ReferenceResolutionError, match="X7501"):
            resolve_addressability_reference("openai@latest")

    def test_shorthand_resolves_with_explicit_declared_version(self) -> None:
        resolution = resolve_addressability_reference(
            "openai", declared_version="1.0", category="providers"
        )
        assert resolution.version == "1.0"
        assert resolution.canonical_identity == "providers:openai@1.0"

    def test_unversioned_reference_requires_declared_version(self) -> None:
        with pytest.raises(ReferenceResolutionError, match="X7501"):
            resolve_addressability_reference("providers:openai")
        resolution = resolve_addressability_reference("providers:openai", declared_version="1.0")
        assert resolution.canonical_identity == "providers:openai@1.0"

    def test_version_conflict_fails_closed(self) -> None:
        with pytest.raises(ReferenceResolutionError, match="X7502"):
            resolve_addressability_reference("openai@1.0", declared_version="2.0")

    def test_name_carried_version_validated_by_identity_surface(self) -> None:
        # A agreeing name-carried and declared version resolves; the identity
        # surface (resolve_identity_version) remains the versioning authority.
        resolution = resolve_addressability_reference("openai@1.0", declared_version="1.0")
        assert resolution.version == "1.0"
        assert resolution.chain_ready is False

    def test_category_qualified_resolution_forms_canonical_identity(self) -> None:
        resolution = resolve_addressability_reference("openai@1.0", category="providers")
        assert resolution.canonical_identity == "providers:openai@1.0"

    def test_category_iless_resolution_is_not_chain_ready(self) -> None:
        resolution = resolve_addressability_reference("openai@1.0")
        assert resolution.canonical_identity is None
        assert resolution.chain_ready is False

    def test_namespace_is_carried_not_invented(self) -> None:
        resolution = resolve_addressability_reference(
            "openai@1.0", category="providers", namespace="workspace"
        )
        assert resolution.namespace == "workspace"
        assert resolve_addressability_reference("openai@1.0", category="providers").namespace is None


class TestLocatorResolution:
    def test_locator_resolves_through_injected_lookup(self) -> None:
        locator = AddressabilityLocator(category="providers", canonical_id="providers:openai@1.0")
        target = object()
        result = resolve_addressability_locator(locator, lookup=lambda category, cid: target)
        assert result.status == "resolved"
        assert result.target is target
        assert result.tier == AddressabilityTier.LOCATOR

    def test_absent_target_fails_closed(self) -> None:
        locator = AddressabilityLocator(category="providers", canonical_id="providers:ghost@1.0")
        with pytest.raises(LocatorResolutionError, match="X7503"):
            resolve_addressability_locator(locator, lookup=lambda category, cid: None)

    def test_locator_canonical_id_must_match_category(self) -> None:
        locator = AddressabilityLocator(category="memory", canonical_id="providers:openai@1.0")
        with pytest.raises(AddressabilityError, match="X7500"):
            resolve_addressability_locator(locator, lookup=lambda category, cid: object())

    def test_locator_rejects_non_canonical_canonical_id(self) -> None:
        locator = AddressabilityLocator(category="providers", canonical_id="openai@1.0")
        with pytest.raises(AddressabilityError, match="X7500"):
            resolve_addressability_locator(locator, lookup=lambda category, cid: object())

    def test_empty_locator_fails_closed(self) -> None:
        with pytest.raises(AddressabilityError, match="X7500"):
            resolve_addressability_locator(
                AddressabilityLocator(category="", canonical_id=""), lookup=lambda c, i: None
            )


class TestChainValidation:
    def test_chain_holds_when_tiers_name_the_same_thing(self) -> None:
        resolution = validate_addressability_chain(
            "providers:openai@1.0", "providers:openai@1.0"
        )
        assert resolution.canonical_identity == "providers:openai@1.0"

    def test_chain_mismatch_fails_closed(self) -> None:
        with pytest.raises(AddressabilityError, match="X7504"):
            validate_addressability_chain("providers:openai@1.0", "providers:openai@2.0")

    def test_chain_is_exact_canonical_match_no_equivalence(self) -> None:
        # The reference resolves to the lower-cased canonical form; a chain
        # asserting a case-variant canonical id must fail (no implicit equivalence).
        assert canonical_entry_identity(
            category="Providers", name="OpenAI", version="1.0"
        ) == "providers:openai@1.0"
        with pytest.raises(AddressabilityError, match="X7504"):
            validate_addressability_chain("Providers:OpenAI@1.0", "providers:OpenAI@1.0")

    def test_chain_requires_category_qualified_resolution(self) -> None:
        with pytest.raises(AddressabilityError, match="X7504"):
            validate_addressability_chain("openai@1.0", "providers:openai@1.0")

    def test_chain_supplies_category_for_qualified_reference(self) -> None:
        resolution = validate_addressability_chain(
            "openai@1.0", "providers:openai@1.0", category="providers"
        )
        assert resolution.canonical_identity == "providers:openai@1.0"

    def test_chain_requires_non_empty_canonical_id(self) -> None:
        with pytest.raises(AddressabilityError, match="X7504"):
            validate_addressability_chain("providers:openai@1.0", "  ")

    def test_chain_with_shorthand_requires_declared_version(self) -> None:
        with pytest.raises(ReferenceResolutionError, match="X7501"):
            validate_addressability_chain("openai", "providers:openai@1.0")
        resolution = validate_addressability_chain(
            "openai", "providers:openai@1.0", declared_version="1.0", category="providers"
        )
        assert resolution.canonical_identity == "providers:openai@1.0"


class TestLayerBoundary:
    def test_locator_lookup_is_injected_no_registry_consultation_subsystem(self) -> None:
        # The layer owns no registry state: the lookup callable is supplied by
        # the caller (exclusion: no registry consultation subsystem).
        lookup = MagicMock(return_value=None)
        locator = AddressabilityLocator(category="providers", canonical_id="providers:x@1.0")
        with pytest.raises(LocatorResolutionError):
            resolve_addressability_locator(locator, lookup=lookup)
        lookup.assert_called_once_with("providers", "providers:x@1.0")
