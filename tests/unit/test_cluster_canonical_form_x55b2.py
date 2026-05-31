"""X.5.5.B.2 — Cluster Canonical Form tests.

Tests deterministic cluster canonical form construction, metadata canonicalization,
membership resolution, hashing stability, and scena-lowering compatibility.

All tests verify determinism as a first-class constraint and alignment with
A-series patterns (frozen dataclasses, stable hashing, error collection).
"""

import pytest
from chord.ir.types import ClusterIR, ListIR, MapIR, PersonaIR, StringIR
from chorais.runtime.orchestration import (
    ClusterCanonical,
    ClusterCanonicalForm,
    MetadataCanonical,
    OrchestrationMetadata,
    build_cluster_canonical,
)


class TestX55B2CanonicalisationDeterminism:
    """Test deterministic cluster canonicalisation across runs."""

    def test_cluster_canonical_is_stable_across_runs(self) -> None:
        """ClusterCanonical hash is stable when constructed identically."""
        cluster_ir = self._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob"),
        )

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.canonical_hash == canonical_2.canonical_hash
        assert canonical_1.cluster_id == canonical_2.cluster_id
        assert canonical_1.persona_members == canonical_2.persona_members

    def test_metadata_surface_canonicalisation_is_deterministic(self) -> None:
        """Metadata surfaces lower deterministically."""
        cluster_ir = self._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob"),
            governance={"profile": "strict"},
            schedule={"ordering": ["alice", "bob"]},
        )

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.metadata.governance == canonical_2.metadata.governance
        assert canonical_1.metadata.schedule == canonical_2.metadata.schedule
        assert canonical_1.metadata.to_dict() == canonical_2.metadata.to_dict()

    @staticmethod
    def _make_cluster_ir(
        name: str = "test_cluster",
        version: str = "1.0",
        persona_members: tuple[str, ...] = (),
        governance: dict | None = None,
        schedule: dict | None = None,
    ) -> ClusterIR:
        """Helper: construct a minimal ClusterIR for testing."""
        config: dict[str, ListIR | MapIR | StringIR] = {}
        
        # Create personas as ListIR of StringIR
        if persona_members:
            config["personas"] = ListIR(items=[StringIR(value=p) for p in persona_members])
        
        if governance:
            # Create governance as MapIR
            governance_entries = {k: StringIR(value=str(v)) for k, v in governance.items()}
            config["governance"] = MapIR(entries=governance_entries)
        
        if schedule:
            # Create schedule as MapIR
            schedule_entries = {}
            for k, v in schedule.items():
                if isinstance(v, list):
                    schedule_entries[k] = ListIR(items=[StringIR(value=str(item)) for item in v])
                else:
                    schedule_entries[k] = StringIR(value=str(v))
            config["schedule"] = MapIR(entries=schedule_entries)
        
        return ClusterIR(
            name=name,
            version=version,
            cognition=None,
            config=config,
        )


class TestX55B2MembershipCanonicalization:
    """Test cluster membership canonicalisation and resolution."""

    def test_persona_members_are_sorted_lexicographically(self) -> None:
        """Member list is sorted lexicographically in canonical form."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("zebra", "alice", "bob", "charlie"),
        )

        canonical = build_cluster_canonical(cluster_ir)

        # Members should be sorted
        assert canonical.persona_members == ("alice", "bob", "charlie", "zebra")

    def test_duplicate_members_removed_in_canonical_form(self) -> None:
        """Duplicate persona members are deduplicated."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob", "alice", "charlie", "bob"),
        )

        canonical = build_cluster_canonical(cluster_ir)

        # Duplicates removed and sorted
        assert canonical.persona_members == ("alice", "bob", "charlie")
        # Hash should be stable
        canonical_2 = build_cluster_canonical(cluster_ir)
        assert canonical.canonical_hash == canonical_2.canonical_hash

    def test_empty_membership_is_valid_canonical_form(self) -> None:
        """Cluster with no members produces valid canonical form."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=(),
        )

        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.persona_members == ()
        assert canonical.canonical_hash  # Hash computable even with no members


class TestX55B2MetadataCanonicalisation:
    """Test metadata surface canonicalisation."""

    def test_metadata_keys_are_sorted_lexicographically(self) -> None:
        """Metadata dict keys are sorted in canonical form."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice",),
            governance={"z_field": "z", "a_field": "a", "m_field": "m"},
        )

        canonical = build_cluster_canonical(cluster_ir)

        # Metadata should have sorted keys through _freeze_mapping
        metadata_dict = canonical.metadata.governance
        keys = list(metadata_dict.keys())
        assert keys == sorted(keys)

    def test_metadata_explicit_override_rules_honored(self) -> None:
        """Cluster metadata overrides are deterministic."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob"),
            governance={"profile": "cluster_strict", "override_level": "explicit"},
        )

        canonical = build_cluster_canonical(cluster_ir)

        # Explicit cluster governance is preserved
        assert canonical.metadata.governance.get("profile") == "cluster_strict"
        assert canonical.metadata.governance.get("override_level") == "explicit"


class TestX55B2CanonicalHashing:
    """Test canonical hashing stability and determinism."""

    def test_hash_is_stable_for_identical_canonical_forms(self) -> None:
        """Identical cluster canonical forms produce identical hashes."""
        cluster_ir_1 = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob", "charlie"),
            governance={"profile": "standard"},
        )

        cluster_ir_2 = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob", "charlie"),
            governance={"profile": "standard"},
        )

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.canonical_hash == canonical_2.canonical_hash

    def test_hash_changes_when_membership_differs(self) -> None:
        """Hash changes when persona membership changes."""
        cluster_ir_1 = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob"),
        )

        cluster_ir_2 = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob", "charlie"),
        )

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.canonical_hash != canonical_2.canonical_hash

    def test_hash_changes_when_metadata_differs(self) -> None:
        """Hash changes when metadata changes."""
        cluster_ir_1 = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob"),
            governance={"profile": "standard"},
        )

        cluster_ir_2 = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob"),
            governance={"profile": "strict"},
        )

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.canonical_hash != canonical_2.canonical_hash

    def test_hash_changes_when_cluster_id_differs(self) -> None:
        """Hash changes when cluster name or version changes."""
        cluster_ir_1 = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob"),
        )

        cluster_ir_2 = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="2.0",  # Different version
            persona_members=("alice", "bob"),
        )

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        # Different versions should produce different hashes
        assert canonical_1.canonical_hash != canonical_2.canonical_hash


class TestX55B2ClusterCanonicalForm:
    """Test ClusterCanonicalForm integration with MetadataCanonical."""

    def test_cluster_canonical_form_combines_canonical_and_metadata(self) -> None:
        """ClusterCanonicalForm correctly combines ClusterCanonical + MetadataCanonical."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob"),
            governance={"profile": "standard"},
        )

        canonical = build_cluster_canonical(cluster_ir)
        metadata_canonical = MetadataCanonical(
            owner_id=canonical.cluster_id,
            owner_kind="cluster",
            governance=canonical.metadata.governance,
            schedule=canonical.metadata.schedule,
            context=canonical.metadata.context,
            expansions=canonical.metadata.expansions,
            meta=canonical.metadata.meta,
            annotations=canonical.metadata.annotations,
        )

        form = ClusterCanonicalForm(canonical=canonical, metadata_canonical=metadata_canonical)

        # Form hash is deterministic
        assert form.form_hash
        assert form.canonical.cluster_id == canonical.cluster_id
        assert form.metadata_canonical.owner_id == canonical.cluster_id

    def test_cluster_canonical_form_is_deterministic(self) -> None:
        """ClusterCanonicalForm produces stable form_hash."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob"),
        )

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        metadata_1 = MetadataCanonical(
            owner_id=canonical_1.cluster_id,
            owner_kind="cluster",
            governance=canonical_1.metadata.governance,
            schedule=canonical_1.metadata.schedule,
            context=canonical_1.metadata.context,
            expansions=canonical_1.metadata.expansions,
            meta=canonical_1.metadata.meta,
            annotations=canonical_1.metadata.annotations,
        )
        metadata_2 = MetadataCanonical(
            owner_id=canonical_2.cluster_id,
            owner_kind="cluster",
            governance=canonical_2.metadata.governance,
            schedule=canonical_2.metadata.schedule,
            context=canonical_2.metadata.context,
            expansions=canonical_2.metadata.expansions,
            meta=canonical_2.metadata.meta,
            annotations=canonical_2.metadata.annotations,
        )

        form_1 = ClusterCanonicalForm(canonical=canonical_1, metadata_canonical=metadata_1)
        form_2 = ClusterCanonicalForm(canonical=canonical_2, metadata_canonical=metadata_2)

        assert form_1.form_hash == form_2.form_hash


class TestX55B2MetadataSurfaces:
    """Test individual metadata surface canonicalisation."""

    def test_governance_surface_is_canonical(self) -> None:
        """Governance metadata is deterministically canonicalised."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice",),
            governance={
                "profile": "strict",
                "restrictions": {"capabilities": ["read", "write"]},
                "error_handling": {"strategy": "fail_fast"},
            },
        )

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.metadata.governance == canonical_2.metadata.governance

    def test_scheduling_surface_is_canonical(self) -> None:
        """Scheduling metadata is deterministically canonicalised."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob"),
            schedule={
                "profile": "standard",
                "ordering": ["alice", "bob"],
                "gating": {"bob": ["alice_success"]},
            },
        )

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.metadata.schedule == canonical_2.metadata.schedule

    def test_context_surface_is_canonical(self) -> None:
        """Context metadata is deterministically canonicalised."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice",),
        )
        # Add context via config (using proper ValueIR types)
        context_entries = {
            "shared_state": MapIR(entries={"var1": StringIR(value="value1")}),
            "execution_params": MapIR(entries={"timeout": StringIR(value="30")}),
        }
        cluster_ir.config["context"] = MapIR(entries=context_entries)

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.metadata.context == canonical_2.metadata.context

    def test_expansion_surface_is_canonical(self) -> None:
        """Expansion metadata is deterministically canonicalised."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice",),
        )
        expansion_entries = {
            "uses": ListIR(items=[StringIR(value="pipe_expansion"), StringIR(value="regex_expansion")]),
            "pipe_rules": MapIR(entries={"rule1": StringIR(value="value1")}),
        }
        cluster_ir.config["expand"] = MapIR(entries=expansion_entries)

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.metadata.expansions == canonical_2.metadata.expansions

    def test_annotations_surface_is_canonical(self) -> None:
        """Annotations are deterministically canonicalised."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice",),
        )
        # Annotations are special - they're extracted from fields with @ prefix
        cluster_ir.config["@feature_flag"] = MapIR(entries={"enabled": StringIR(value="True")})
        cluster_ir.config["@tracking"] = MapIR(entries={"version": StringIR(value="2")})

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.metadata.annotations == canonical_2.metadata.annotations


class TestX55B2BackwardCompatibility:
    """Test backward compatibility with existing cluster declarations."""

    def test_simple_cluster_ir_canonicalises_successfully(self) -> None:
        """Simple cluster IR canonicalises without errors."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="simple_cluster",
            version="1.0",
            persona_members=("persona_1", "persona_2"),
        )

        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.cluster_id == "simple_cluster@1.0"
        assert canonical.name == "simple_cluster"
        assert canonical.version == "1.0"
        assert canonical.canonical_hash

    def test_cluster_with_minimal_metadata_canonicalises(self) -> None:
        """Cluster with minimal metadata canonicalises."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="minimal_cluster",
            version="1.0",
            persona_members=("alice",),
            governance={"profile": "default"},
        )

        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.metadata.governance.get("profile") == "default"
        assert canonical.canonical_hash

    def test_cluster_identity_encoding_is_stable(self) -> None:
        """Cluster identity (name@version) is deterministically encoded."""
        cluster_ir_1 = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="my_cluster",
            version="2.5",
        )

        cluster_ir_2 = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="my_cluster",
            version="2.5",
        )

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.cluster_id == canonical_2.cluster_id == "my_cluster@2.5"


class TestX55B2ImmutabilityAndFreezeing:
    """Test that ClusterCanonical is properly frozen."""

    def test_cluster_canonical_is_immutable(self) -> None:
        """ClusterCanonical fields cannot be modified after creation."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice",),
        )

        canonical = build_cluster_canonical(cluster_ir)

        # Attempting to modify frozen field should raise error
        with pytest.raises((TypeError, AttributeError)):  # FrozenInstanceError is a subclass of AttributeError
            canonical.cluster_id = "modified"  # type: ignore

    def test_metadata_mappings_are_frozen(self) -> None:
        """Metadata mappings are frozen and immutable."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice",),
            governance={"profile": "standard"},
        )

        canonical = build_cluster_canonical(cluster_ir)

        # Mapping should be immutable
        with pytest.raises(TypeError):
            canonical.metadata.governance["new_key"] = "value"  # type: ignore


class TestX55B2ToDict:
    """Test serialisation via to_dict()."""

    def test_cluster_canonical_to_dict_is_complete(self) -> None:
        """ClusterCanonical.to_dict() produces complete serialisation."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice", "bob"),
            governance={"profile": "standard"},
        )

        canonical = build_cluster_canonical(cluster_ir)
        serialised = canonical.to_dict()

        assert "cluster_id" in serialised
        assert "name" in serialised
        assert "version" in serialised
        assert "persona_members" in serialised
        assert "canonical_hash" in serialised
        assert "metadata" in serialised

    def test_cluster_canonical_to_dict_has_metadata_surfaces(self) -> None:
        """Serialised dict includes all metadata surfaces."""
        cluster_ir = TestX55B2CanonicalisationDeterminism._make_cluster_ir(
            name="test_cluster",
            version="1.0",
            persona_members=("alice",),
            governance={"profile": "standard"},
            schedule={"ordering": ["alice"]},
        )

        canonical = build_cluster_canonical(cluster_ir)
        serialised = canonical.to_dict()
        metadata_dict = serialised.get("metadata", {})

        assert "governance" in metadata_dict
        assert "schedule" in metadata_dict
        assert "context" in metadata_dict
        assert "expansions" in metadata_dict
        assert "meta" in metadata_dict
        assert "annotations" in metadata_dict
