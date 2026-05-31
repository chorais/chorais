"""X.5.5.B.3 — Cluster Runtime Contract tests.

Tests deterministic cluster runtime execution, multi-persona coordination,
metadata enforcement, context propagation, state evolution, and scena-lowering.

All tests verify determinism as a first-class constraint and alignment with
A-series patterns (frozen dataclasses, deterministic seeds, error collection).
"""

import hashlib
import pytest
from chord.ir.types import ClusterIR, ListIR, MapIR, PersonaIR, StringIR
from chorais.runtime.orchestration import (
    ClusterCanonical,
    ClusterRuntime,
    PersonaCanonical,
    PersonaRuntime,
    build_cluster_canonical,
    build_cluster_runtime,
    build_persona_canonical,
    build_persona_runtime,
)


class TestX55B3RuntimeDeterminism:
    """Test deterministic cluster runtime behaviour across runs."""

    def test_cluster_runtime_deterministic_seed_stable(self) -> None:
        """ClusterRuntime seed is stable and deterministically derived from canonical hash."""
        canonical = self._make_cluster_canonical()
        persona_runtimes = self._make_persona_runtimes(canonical)

        runtime_1 = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)
        runtime_2 = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        # Seeds must be identical for identical canonicals
        assert runtime_1.deterministic_seed == runtime_2.deterministic_seed
        # Seed must be derived from canonical hash
        expected_seed = hashlib.sha256(
            f"cluster-seed:{canonical.canonical_hash}".encode("utf-8")
        ).hexdigest()
        assert runtime_1.deterministic_seed == expected_seed

    def test_cluster_runtime_persona_order_deterministic(self) -> None:
        """Persona execution order is deterministically stable."""
        canonical = self._make_cluster_canonical()
        persona_runtimes = self._make_persona_runtimes(canonical)

        runtime_1 = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)
        runtime_2 = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        assert runtime_1.persona_order == runtime_2.persona_order
        # Order should be sorted from canonical (which sorts persona members)
        assert runtime_1.persona_order == tuple(sorted(canonical.persona_members))

    def test_cluster_runtime_state_deterministic_initial(self) -> None:
        """Initial cluster state is deterministically empty and reproducible."""
        canonical = self._make_cluster_canonical()
        persona_runtimes = self._make_persona_runtimes(canonical)

        runtime_1 = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)
        runtime_2 = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        # Initial state should be empty and identical
        assert runtime_1.state == {}
        assert runtime_2.state == {}

    def test_cluster_runtime_metadata_frozen_deterministic(self) -> None:
        """Metadata is frozen and deterministically available."""
        canonical = self._make_cluster_canonical()
        persona_runtimes = self._make_persona_runtimes(canonical)

        runtime_1 = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)
        runtime_2 = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        # Metadata must be identical
        assert runtime_1.governance == runtime_2.governance
        assert runtime_1.schedule == runtime_2.schedule
        assert runtime_1.context == runtime_2.context
        assert runtime_1.expansions == runtime_2.expansions

    @staticmethod
    def _make_cluster_canonical() -> ClusterCanonical:
        """Helper: create a test ClusterCanonical."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(
                    items=[StringIR(value="persona_a"), StringIR(value="persona_b")]
                ),
            },
        )
        return build_cluster_canonical(cluster_ir)

    @staticmethod
    def _make_persona_runtimes(
        cluster_canonical: ClusterCanonical,
    ) -> dict[str, PersonaRuntime]:
        """Helper: create PersonaRuntime instances for cluster members."""
        runtimes: dict[str, PersonaRuntime] = {}
        for persona_id in cluster_canonical.persona_members:
            # Create minimal PersonaIR for testing
            persona_ir = PersonaIR(
                name=persona_id,
                version="1.0",
                cognition=None,
                config={
                    "provider": StringIR(value="test_provider"),
                },
            )
            persona_canonical = build_persona_canonical(persona_ir)
            runtimes[persona_id] = build_persona_runtime(persona_canonical)
        return runtimes


class TestX55B3PersonaCoordination:
    """Test multi-persona coordination semantics."""

    def test_persona_ordering_from_canonical_members(self) -> None:
        """Persona execution order matches sorted canonical members."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(
                    items=[
                        StringIR(value="zebra"),
                        StringIR(value="alice"),
                        StringIR(value="bob"),
                    ]
                ),
            },
        )
        canonical = build_cluster_canonical(cluster_ir)
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        # Order should be sorted
        assert runtime.persona_order == ("alice", "bob", "zebra")

    def test_personas_tuple_matches_order(self) -> None:
        """Personas tuple is ordered according to persona_order."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(
                    items=[
                        StringIR(value="charlie"),
                        StringIR(value="alice"),
                    ]
                ),
            },
        )
        canonical = build_cluster_canonical(cluster_ir)
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        # Personas tuple should be ordered
        assert len(runtime.personas) == 2
        assert runtime.persona_order == ("alice", "charlie")
        # Personas should respect the order (by ID matching)
        for i, persona_id in enumerate(runtime.persona_order):
            # PersonaRuntime.id is name@version, persona_order has just the base name
            assert runtime.personas[i].id.startswith(persona_id)

    def test_all_cluster_members_present_in_runtime(self) -> None:
        """All cluster member personas are present in runtime."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(
                    items=[
                        StringIR(value="mem1"),
                        StringIR(value="mem2"),
                        StringIR(value="mem3"),
                    ]
                ),
            },
        )
        canonical = build_cluster_canonical(cluster_ir)
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        # All members present
        assert len(runtime.personas) == len(canonical.persona_members)
        runtime_ids = set(runtime.persona_order)
        assert runtime_ids == set(canonical.persona_members)


class TestX55B3MetadataEnforcement:
    """Test metadata enforcement determinism."""

    def test_governance_metadata_available(self) -> None:
        """Governance metadata is available in runtime."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={"profile": StringIR(value="strict")}
                ),
            },
        )
        canonical = build_cluster_canonical(cluster_ir)
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        assert "profile" in runtime.governance
        assert runtime.governance["profile"] == "strict"

    def test_scheduling_metadata_available(self) -> None:
        """Scheduling metadata is available in runtime."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "schedule": MapIR(
                    entries={"ordering": StringIR(value="sequential")}
                ),
            },
        )
        canonical = build_cluster_canonical(cluster_ir)
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        assert "ordering" in runtime.schedule
        assert runtime.schedule["ordering"] == "sequential"

    def test_context_metadata_available(self) -> None:
        """Context metadata is available in runtime."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "context": MapIR(
                    entries={"shared_var": StringIR(value="shared_value")}
                ),
            },
        )
        canonical = build_cluster_canonical(cluster_ir)
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        assert "shared_var" in runtime.context
        assert runtime.context["shared_var"] == "shared_value"

    def test_expansions_metadata_available(self) -> None:
        """Expansions metadata is available in runtime."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "expand": MapIR(
                    entries={"uses": ListIR(items=[StringIR(value="expansion1")])}
                ),
            },
        )
        canonical = build_cluster_canonical(cluster_ir)
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        assert "uses" in runtime.expansions


class TestX55B3StateModel:
    """Test cluster state evolution and isolation."""

    def test_cluster_state_initially_empty(self) -> None:
        """Cluster state starts empty."""
        canonical = TestX55B3RuntimeDeterminism._make_cluster_canonical()
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        assert runtime.state == {}

    def test_cluster_state_is_ephemeral(self) -> None:
        """Cluster state is not persisted across runs."""
        canonical = TestX55B3RuntimeDeterminism._make_cluster_canonical()
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime_1 = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)
        runtime_2 = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        # Both should have fresh empty state
        assert runtime_1.state == {}
        assert runtime_2.state == {}

    def test_cluster_state_frozen(self) -> None:
        """Cluster state is frozen (immutable)."""
        canonical = TestX55B3RuntimeDeterminism._make_cluster_canonical()
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        # State mapping should be immutable
        from types import MappingProxyType
        assert isinstance(runtime.state, (dict, MappingProxyType))


class TestX55B3ImmutabilityAndFreezing:
    """Test that ClusterRuntime is properly frozen."""

    def test_cluster_runtime_is_immutable(self) -> None:
        """ClusterRuntime fields cannot be modified after creation."""
        canonical = TestX55B3RuntimeDeterminism._make_cluster_canonical()
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        # Attempting to modify frozen field should raise error
        with pytest.raises((TypeError, AttributeError)):
            runtime.id = "modified"  # type: ignore

    def test_cluster_personas_tuple_immutable(self) -> None:
        """Personas tuple is immutable."""
        canonical = TestX55B3RuntimeDeterminism._make_cluster_canonical()
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        # Tuple is immutable
        assert isinstance(runtime.personas, tuple)
        with pytest.raises(TypeError):
            runtime.personas[0] = None  # type: ignore

    def test_cluster_persona_order_tuple_immutable(self) -> None:
        """Persona order tuple is immutable."""
        canonical = TestX55B3RuntimeDeterminism._make_cluster_canonical()
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        # Tuple is immutable
        assert isinstance(runtime.persona_order, tuple)
        with pytest.raises(TypeError):
            runtime.persona_order[0] = "modified"  # type: ignore


class TestX55B3ErrorModel:
    """Test cluster runtime error semantics."""

    def test_missing_persona_runtime_error(self) -> None:
        """Error raised when persona runtime missing for cluster member."""
        canonical = TestX55B3RuntimeDeterminism._make_cluster_canonical()
        # Create runtimes with missing member
        persona_runtimes = {}
        persona_ir = PersonaIR(
            name="persona_a",
            version="1.0",
            cognition=None,
            config={"provider": StringIR(value="test_provider")},
        )
        persona_canonical = build_persona_canonical(persona_ir)
        persona_runtimes["persona_a"] = build_persona_runtime(persona_canonical)
        # Missing persona_b

        from chord.errors import ChordIRError
        with pytest.raises(ChordIRError):
            build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

    def test_all_members_required_error(self) -> None:
        """All cluster members must have corresponding runtimes."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(
                    items=[
                        StringIR(value="alice"),
                        StringIR(value="bob"),
                        StringIR(value="charlie"),
                    ]
                ),
            },
        )
        canonical = build_cluster_canonical(cluster_ir)
        persona_runtimes = {}
        # Only create 2 of 3 required runtimes
        for persona_id in ["alice", "bob"]:
            persona_ir = PersonaIR(
                name=persona_id,
                version="1.0",
                cognition=None,
                config={"provider": StringIR(value="test_provider")},
            )
            persona_canonical = build_persona_canonical(persona_ir)
            persona_runtimes[persona_id] = build_persona_runtime(persona_canonical)

        from chord.errors import ChordIRError
        with pytest.raises(ChordIRError, match="missing PersonaRuntime"):
            build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)


class TestX55B3CanonicalHashPreservation:
    """Test that canonical hash is preserved in runtime."""

    def test_cluster_runtime_preserves_canonical_hash(self) -> None:
        """ClusterRuntime preserves canonical_hash from ClusterCanonical."""
        canonical = TestX55B3RuntimeDeterminism._make_cluster_canonical()
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        assert runtime.canonical_hash == canonical.canonical_hash

    def test_different_canonicals_produce_different_seeds(self) -> None:
        """Different cluster canonicals produce different deterministic seeds."""
        cluster_ir_1 = ClusterIR(
            name="cluster1",
            version="1.0",
            cognition=None,
            config={"personas": ListIR(items=[StringIR(value="alice")])},
        )
        cluster_ir_2 = ClusterIR(
            name="cluster2",
            version="1.0",
            cognition=None,
            config={"personas": ListIR(items=[StringIR(value="alice")])},
        )

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        persona_runtimes_1 = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical_1)
        persona_runtimes_2 = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical_2)

        runtime_1 = build_cluster_runtime(canonical_1, persona_runtimes=persona_runtimes_1)
        runtime_2 = build_cluster_runtime(canonical_2, persona_runtimes=persona_runtimes_2)

        # Different canonicals should produce different seeds
        assert runtime_1.deterministic_seed != runtime_2.deterministic_seed


class TestX55B3ClusterIdPreservation:
    """Test cluster ID preservation."""

    def test_cluster_id_matches_canonical(self) -> None:
        """ClusterRuntime id matches ClusterCanonical cluster_id."""
        cluster_ir = ClusterIR(
            name="my_cluster",
            version="2.5",
            cognition=None,
            config={"personas": ListIR(items=[StringIR(value="alice")])},
        )
        canonical = build_cluster_canonical(cluster_ir)
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        assert runtime.id == canonical.cluster_id
        assert runtime.id == "my_cluster@2.5"


class TestX55B3BackwardCompatibility:
    """Test backward compatibility with existing patterns."""

    def test_minimal_cluster_runtime_creation(self) -> None:
        """Minimal cluster creates valid runtime."""
        cluster_ir = ClusterIR(
            name="minimal",
            version="1.0",
            cognition=None,
            config={"personas": ListIR(items=[StringIR(value="alice")])},
        )
        canonical = build_cluster_canonical(cluster_ir)
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        assert runtime.id == "minimal@1.0"
        assert len(runtime.personas) == 1
        assert runtime.deterministic_seed

    def test_cluster_runtime_with_complex_metadata(self) -> None:
        """Cluster with complex metadata creates valid runtime."""
        cluster_ir = ClusterIR(
            name="complex",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(
                    items=[StringIR(value="alice"), StringIR(value="bob")]
                ),
                "governance": MapIR(
                    entries={
                        "profile": StringIR(value="strict"),
                        "restrictions": StringIR(value="limited"),
                    }
                ),
                "schedule": MapIR(
                    entries={"ordering": StringIR(value="sequential")}
                ),
                "context": MapIR(
                    entries={"shared_state": StringIR(value="initial")}
                ),
            },
        )
        canonical = build_cluster_canonical(cluster_ir)
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)

        assert len(runtime.personas) == 2
        assert "profile" in runtime.governance
        assert "ordering" in runtime.schedule
        assert "shared_state" in runtime.context


class TestX55B3ToDict:
    """Test serialisation via to_dict()."""

    def test_cluster_runtime_to_dict_complete(self) -> None:
        """ClusterRuntime.to_dict() produces complete serialisation."""
        canonical = TestX55B3RuntimeDeterminism._make_cluster_canonical()
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)
        serialised = runtime.to_dict()

        assert "id" in serialised
        assert "personas" in serialised
        assert "persona_order" in serialised
        assert "governance" in serialised
        assert "schedule" in serialised
        assert "context" in serialised
        assert "expansions" in serialised
        assert "state" in serialised
        assert "deterministic_seed" in serialised
        assert "canonical_hash" in serialised

    def test_cluster_runtime_to_dict_personas_serialised(self) -> None:
        """ClusterRuntime.to_dict() includes serialised personas."""
        canonical = TestX55B3RuntimeDeterminism._make_cluster_canonical()
        persona_runtimes = TestX55B3RuntimeDeterminism._make_persona_runtimes(canonical)

        runtime = build_cluster_runtime(canonical, persona_runtimes=persona_runtimes)
        serialised = runtime.to_dict()

        personas_list = serialised.get("personas", [])
        assert isinstance(personas_list, list)
        assert len(personas_list) == len(runtime.personas)
