"""ECOS-CORE Stratum 1 — ADR-0101 plugin substrate unit tests.

Covers acceptance criteria AC-0101-1…AC-0101-8, AC-0101-10…AC-0101-13
(CORE-D2-ADR-0101-ACCEPTANCE-CRITERIA.md).
"""

from __future__ import annotations

import dataclasses
import pytest

from chorais.execution.plugin_admission import (
    PLUGIN_ORIGIN_METADATA_KEY,
    AdmissionOutcome,
    AtomicAdmissionError,
    InMemoryPluginRegistrySink,
    PluginOriginLossError,
    RegistrationEntry,
    admit_plugin,
    assert_fabrication_distinguishable,
    assert_plugin_origin_preserved,
    build_registration_entries,
    derive_registrations,
    is_fabricated_source,
    plugin_origin_from_metadata,
)
from chorais.execution.plugin_identity_contract import (
    PLUGIN_IDENTITY_VOCABULARY_TERM,
    FrozenPluginIdentityFacts,
    PluginIdentity,
    PluginIdentityError,
    ReplayIdentityMismatchError,
    ShorthandResolutionError,
    composed_registry_object_address,
    freeze_plugin_identity_facts,
    frozen_facts_from_replay_record,
    frozen_facts_to_replay_record,
    is_shorthand_reference,
    parse_plugin_identity,
    resolve_shorthand,
    validate_replay_identity_facts,
)
from chorais.execution.plugin_manifest_contract import (
    PluginManifest,
    ManifestAdmissibilityError,
    ManifestAuthorityError,
    assert_manifest_authoritative,
    validate_manifest_admissibility,
)


def _manifest(**overrides):
    base = dict(
        name="qdrant",
        version="2.1.0",
        namespace="plugins",
        metadata={"publisher": "example"},
        declarations={"vector-storage": {}},
        registrations=(
            {"name": "qdrant-db", "category": "memory", "payload": {"engine": "qdrant"}},
            {"name": "qdrant-client", "category": "provider", "payload": {}},
        ),
        distribution={"distribution_id": "dist:qdrant"},
    )
    base.update(overrides)
    return PluginManifest(**base)


# ---------------------------------------------------------------------------
# AC-0101-1 — identity format (§6.2, §6.3, §7.1)
# ---------------------------------------------------------------------------


def test_identity_serialises_name_at_version():
    identity = PluginIdentity(name="qdrant", version="2.1.0")
    assert identity.qualified() == "qdrant@2.1.0"


def test_composed_registry_object_address_renders_namespace_qualified_form():
    assert (
        composed_registry_object_address("plugins", "qdrant", "qdrant-db", "2.1.0")
        == "plugins.qdrant.qdrant-db@2.1.0"
    )


def test_identities_differing_only_in_version_are_unequal():
    a = PluginIdentity(name="qdrant", version="1.0.0")
    b = PluginIdentity(name="qdrant", version="2.0.0")
    assert a != b
    assert a.qualified() != b.qualified()


def test_parse_plugin_identity_roundtrip():
    identity = parse_plugin_identity("chorais-memory@5.0.2")
    assert identity.name == "chorais-memory"
    assert identity.version == "5.0.2"
    assert identity.qualified() == "chorais-memory@5.0.2"


def test_vocabulary_term_admitted():
    assert PLUGIN_IDENTITY_VOCABULARY_TERM == "plugin identity"


# ---------------------------------------------------------------------------
# AC-0101-2 — immutability (§6.4)
# ---------------------------------------------------------------------------


def test_realised_identity_is_immutable_after_admission():
    identity = PluginIdentity(name="qdrant", version="2.1.0").with_admitted()
    assert identity.admitted is True
    with pytest.raises(dataclasses.FrozenInstanceError):
        identity.version = "9.9.9"  # type: ignore[misc]
    with pytest.raises(dataclasses.FrozenInstanceError):
        identity.name = "renamed"  # type: ignore[misc]


# ---------------------------------------------------------------------------
# AC-0101-3 — identity persistence (§6.5)
# ---------------------------------------------------------------------------


def test_identity_outlives_registration_removal():
    manifest = _manifest()
    sink = InMemoryPluginRegistrySink()
    outcome = admit_plugin(manifest, sink)
    assert outcome.admitted is True

    for address in outcome.registry_object_addresses:
        assert sink.remove(address) is True
    assert sink.objects() == ()

    # The Plugin Identity itself is untouched and still constructible/parsable.
    identity = parse_plugin_identity(outcome.plugin_identity)
    assert identity.qualified() == "qdrant@2.1.0"


# ---------------------------------------------------------------------------
# AC-0101-4 — shorthand resolution (§6.6)
# ---------------------------------------------------------------------------


def test_shorthand_references_are_not_identities():
    assert is_shorthand_reference("qdrant") is True
    assert is_shorthand_reference("qdrant@latest") is True
    assert is_shorthand_reference("qdrant@2.1.0") is False
    with pytest.raises(ShorthandResolutionError):
        parse_plugin_identity("qdrant@latest")
    with pytest.raises(PluginIdentityError):
        parse_plugin_identity("qdrant")


def test_shorthand_resolves_to_concrete_identity_before_use():
    registry = {"qdrant": PluginIdentity(name="qdrant", version="2.1.0")}
    resolved = resolve_shorthand("qdrant@latest", registry.get)
    assert resolved.qualified() == "qdrant@2.1.0"
    resolved_bare = resolve_shorthand("qdrant", registry.get)
    assert resolved_bare.qualified() == "qdrant@2.1.0"


# ---------------------------------------------------------------------------
# AC-0101-5 — version inheritance (§6.7, §7, §7.1)
# ---------------------------------------------------------------------------


def test_registry_objects_inherit_plugin_version():
    manifest = _manifest()
    identity = PluginIdentity(name=manifest.name, version=manifest.version)
    records = derive_registrations(manifest)
    entries = build_registration_entries(manifest, identity, records)
    assert all(entry.version == "2.1.0" for entry in entries)
    assert all(entry.namespace == "plugins" for entry in entries)
    assert entries[0].composed_address == "plugins.qdrant.qdrant-db@2.1.0"
    assert entries[1].composed_address == "plugins.qdrant.qdrant-client@2.1.0"


def test_payload_declared_versions_do_not_override_inherited_version():
    manifest = _manifest(
        registrations=(
            {
                "name": "qdrant-db",
                "category": "memory",
                "payload": {"version": "0.0.1"},
            },
        )
    )
    identity = PluginIdentity(name=manifest.name, version=manifest.version)
    entries = build_registration_entries(manifest, identity, derive_registrations(manifest))
    assert entries[0].version == "2.1.0"


def test_stdlib_workspace_versioning_unaffected_by_composed_addressing():
    # §7.1: composed addressing does not affect other namespace families.
    assert composed_registry_object_address("stdlib", "qdrant", "x", "1.0.0").startswith("stdlib.")
    assert composed_registry_object_address("workspace", "qdrant", "x", "1.0.0").startswith("workspace.")


# ---------------------------------------------------------------------------
# AC-0101-6 — manifest authority (§5.3)
# ---------------------------------------------------------------------------


def test_runtime_metadata_cannot_override_manifest_content():
    manifest = _manifest()
    assert_manifest_authoritative(manifest, {"publisher": "runtime"})  # non-identity fields pass
    with pytest.raises(ManifestAuthorityError):
        assert_manifest_authoritative(manifest, {"version": "0.0.1"})
    with pytest.raises(ManifestAuthorityError):
        assert_manifest_authoritative(manifest, {"name": "renamed"})
    with pytest.raises(ManifestAuthorityError):
        assert_manifest_authoritative(manifest, {"namespace": "workspace"})


# ---------------------------------------------------------------------------
# AC-0101-7 — namespace admissibility (§11)
# ---------------------------------------------------------------------------


def test_manifest_without_namespace_fails_admissibility():
    manifest = PluginManifest(name="qdrant", version="2.1.0", namespace="")
    admissible, violations = validate_manifest_admissibility(manifest)
    assert admissible is False
    assert any("namespace" in v for v in violations)


def test_admission_fails_loudly_on_missing_namespace():
    sink = InMemoryPluginRegistrySink()
    with pytest.raises(ManifestAdmissibilityError):
        admit_plugin(PluginManifest(name="qdrant", version="2.1.0", namespace=""), sink)
    assert sink.objects() == ()


def test_unknown_namespace_family_fails_admissibility():
    manifest = _manifest(namespace="unknown-family")
    admissible, violations = validate_manifest_admissibility(manifest)
    assert admissible is False
    assert any("namespace-family model" in v for v in violations)


# ---------------------------------------------------------------------------
# AC-0101-8 — atomic admission (§12.1–12.2) — dark cases in dark suite
# ---------------------------------------------------------------------------


def test_admission_enters_full_coherent_set():
    manifest = _manifest()
    sink = InMemoryPluginRegistrySink()
    outcome = admit_plugin(manifest, sink)
    assert isinstance(outcome, AdmissionOutcome)
    assert outcome.admitted is True
    assert outcome.plugin_identity == "qdrant@2.1.0"
    assert len(outcome.registry_object_addresses) == 2
    assert len(sink.objects()) == 2


def test_admission_with_zero_registrations_admits_identity_alone():
    manifest = _manifest(registrations=())
    sink = InMemoryPluginRegistrySink()
    outcome = admit_plugin(manifest, sink)
    assert outcome.admitted is True
    assert outcome.registry_object_addresses == ()
    assert outcome.plugin_identity == "qdrant@2.1.0"


def test_duplicate_composed_address_is_coherent_set_violation():
    manifest = _manifest(
        registrations=(
            {"name": "same", "category": "memory", "payload": {}},
            {"name": "same", "category": "provider", "payload": {}},
        )
    )
    sink = InMemoryPluginRegistrySink()
    with pytest.raises(AtomicAdmissionError):
        admit_plugin(manifest, sink)
    assert sink.objects() == ()


# ---------------------------------------------------------------------------
# AC-0101-10 — provenance preservation (§9)
# ---------------------------------------------------------------------------


def test_every_admitted_registry_object_carries_full_plugin_origin():
    manifest = _manifest()
    sink = InMemoryPluginRegistrySink()
    outcome = admit_plugin(manifest, sink)
    for entry in sink.objects():
        origin = assert_plugin_origin_preserved(entry.metadata_extensions)
        assert origin.distribution == "dist:qdrant"
        assert origin.plugin_identity == "qdrant@2.1.0"
        assert origin.plugin_version == "2.1.0"
        assert origin.namespace == "plugins"


def test_origin_loss_is_loud():
    with pytest.raises(PluginOriginLossError):
        plugin_origin_from_metadata({})
    with pytest.raises(PluginOriginLossError):
        plugin_origin_from_metadata({PLUGIN_ORIGIN_METADATA_KEY: {"plugin_name": "qdrant"}})


# ---------------------------------------------------------------------------
# AC-0101-11/12 — freeze boundary and replay facts (§8.1–8.2)
# ---------------------------------------------------------------------------


def test_frozen_facts_are_immutable_and_complete():
    identity = PluginIdentity(name="qdrant", version="2.1.0").with_admitted()
    facts = freeze_plugin_identity_facts(identity, "plugins.qdrant.qdrant-db@2.1.0")
    assert facts.plugin_identity == "qdrant@2.1.0"
    assert facts.plugin_version == "2.1.0"
    assert facts.registry_object_identity == "plugins.qdrant.qdrant-db@2.1.0"
    with pytest.raises(dataclasses.FrozenInstanceError):
        facts.plugin_identity = "qdrant@3.0.0"  # type: ignore[misc]


def test_replay_record_roundtrip_preserves_three_identity_facts():
    identity = PluginIdentity(name="qdrant", version="2.1.0").with_admitted()
    facts = freeze_plugin_identity_facts(identity, "plugins.qdrant.qdrant-db@2.1.0")
    record = frozen_facts_to_replay_record(facts)
    assert sorted(record) == ["plugin_identity", "plugin_version", "registry_object_identity"]
    restored = frozen_facts_from_replay_record(record)
    assert restored == facts


def test_replay_mismatch_invalidates_replay():
    identity = PluginIdentity(name="qdrant", version="2.1.0").with_admitted()
    original = freeze_plugin_identity_facts(identity, "plugins.qdrant.qdrant-db@2.1.0")
    replay_identity = PluginIdentity(name="qdrant", version="3.0.0").with_admitted()
    replay = freeze_plugin_identity_facts(replay_identity, "plugins.qdrant.qdrant-db@2.1.0")
    with pytest.raises(ReplayIdentityMismatchError):
        validate_replay_identity_facts(original, replay)
    # Matching facts validate cleanly.
    validate_replay_identity_facts(original, frozen_facts_from_replay_record(frozen_facts_to_replay_record(original)))


def test_replay_record_missing_facts_is_invalid():
    with pytest.raises(ReplayIdentityMismatchError):
        frozen_facts_from_replay_record({"plugin_identity": "qdrant@2.1.0"})


# ---------------------------------------------------------------------------
# AC-0101-13 — fabrication identifiability (§13.4)
# ---------------------------------------------------------------------------


def test_fabricated_source_markers_are_recognised():
    assert is_fabricated_source("runtime_hub_fallback") is True
    assert is_fabricated_source("hub_builder") is False
    # Embedded markers must remain distinguishable: a source that embeds the
    # fabricated marker anywhere in its identity is fabricated, not resolved.
    assert is_fabricated_source("runtime_hub_fallback:acme.tools@1.2.0") is True


def test_fabricated_source_never_enters_admission():
    manifest = _manifest(
        registrations=(
            {"name": "ghost", "category": "provider", "payload": {"source": "runtime_hub_fallback"}},
        )
    )
    sink = InMemoryPluginRegistrySink()
    with pytest.raises(AtomicAdmissionError):
        admit_plugin(manifest, sink)
    assert sink.objects() == ()
    with pytest.raises(AtomicAdmissionError):
        assert_fabrication_distinguishable("runtime_hub_fallback")
    with pytest.raises(AtomicAdmissionError):
        assert_fabrication_distinguishable("runtime_hub_fallback:acme.tools@1.2.0")


# ---------------------------------------------------------------------------
# AC-0101-14 — isolation of concerns (§6.3, §14)
# ---------------------------------------------------------------------------


def test_admission_does_not_touch_compatibility_or_aliases():
    import chorais.execution.plugin_admission as admission
    import chorais.execution.plugin_identity_contract as identity_mod
    import chorais.execution.plugin_manifest_contract as manifest_mod

    for module in (admission, identity_mod, manifest_mod):
        names = set(dir(module))
        # No compatibility machinery defined by the substrate (ADR-0006 authoritative).
        assert not any("compat" in n.lower() for n in names if n.isupper() or n.startswith("validate_compatibility"))
        # No alias mechanism (§14).
        assert not any("alias" in n.lower() for n in names)