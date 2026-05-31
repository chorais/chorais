"""X.5.5.B.4 — Cluster Behavioural Semantics tests.

Tests deterministic cluster behavioural metadata interpretation, composition,
canonicalisation, enforcement, registry integration, and scena-lowering.

All tests verify determinism as a first-class constraint and alignment with
A-series patterns (composition-over-inheritance, metadata-driven, error collection).
"""

import pytest
from chord.ir.types import ClusterIR, ListIR, MapIR, StringIR
from chorais.runtime.orchestration import (
    ClusterCanonical,
    build_cluster_canonical,
)


class TestX55B4BehaviouralMetadataResolution:
    """Test deterministic cluster behavioural metadata resolution."""

    def test_reasoning_mode_from_metadata(self) -> None:
        """Cluster reasoning mode extracted from governance metadata."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="depth_first"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        assert "reasoning_mode" in canonical.metadata.governance
        assert canonical.metadata.governance["reasoning_mode"] == "depth_first"

    def test_communication_style_from_metadata(self) -> None:
        """Cluster communication style extracted from governance metadata."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "communication_style": StringIR(value="unified_voice"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        assert "communication_style" in canonical.metadata.governance

    def test_tool_use_strategy_from_metadata(self) -> None:
        """Cluster tool-use strategy extracted from governance metadata."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "tool_use_strategy": StringIR(value="tool_first"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        assert "tool_use_strategy" in canonical.metadata.governance

    def test_memory_strategy_from_metadata(self) -> None:
        """Cluster memory strategy extracted from context metadata."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "context": MapIR(
                    entries={
                        "memory_strategy": StringIR(value="shared"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        assert "memory_strategy" in canonical.metadata.context

    def test_safety_posture_from_metadata(self) -> None:
        """Cluster safety posture extracted from governance metadata."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "safety_posture": StringIR(value="strict"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        assert "safety_posture" in canonical.metadata.governance


class TestX55B4BehaviouralCanonicalisation:
    """Test deterministic cluster behavioural canonicalisation."""

    def test_behavioural_metadata_stable_across_runs(self) -> None:
        """Behavioural metadata canonicalisation is stable."""
        cluster_ir_1 = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="sequential"),
                        "communication_style": StringIR(value="terse"),
                        "safety_posture": StringIR(value="balanced"),
                    }
                ),
            },
        )

        cluster_ir_2 = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="sequential"),
                        "communication_style": StringIR(value="terse"),
                        "safety_posture": StringIR(value="balanced"),
                    }
                ),
            },
        )

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.metadata.governance == canonical_2.metadata.governance
        assert canonical_1.canonical_hash == canonical_2.canonical_hash

    def test_behavioural_keys_sorted_lexicographically(self) -> None:
        """Behavioural metadata keys are sorted in canonical form."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "z_field": StringIR(value="z"),
                        "a_field": StringIR(value="a"),
                        "m_field": StringIR(value="m"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        # Keys should be sorted
        keys = list(canonical.metadata.governance.keys())
        assert keys == sorted(keys)


class TestX55B4BehaviouralComposition:
    """Test cluster behavioural composition semantics."""

    def test_cluster_override_explicit_governance(self) -> None:
        """Explicit cluster governance overrides are applied."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="cluster_override"),
                        "override_level": StringIR(value="explicit"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        # Explicit cluster overrides present
        assert canonical.metadata.governance.get("reasoning_mode") == "cluster_override"
        assert canonical.metadata.governance.get("override_level") == "explicit"

    def test_cluster_augmentation_adds_constraints(self) -> None:
        """Cluster behavioural augmentation adds constraints to persona behaviour."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "safety_posture": StringIR(value="strict"),
                        "constraints": MapIR(
                            entries={
                                "max_tool_calls": StringIR(value="5"),
                                "require_validation": StringIR(value="true"),
                            }
                        ),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        # Constraints augment base behaviour
        assert "safety_posture" in canonical.metadata.governance
        assert "constraints" in canonical.metadata.governance

    def test_cluster_constraint_tightens_persona_safety(self) -> None:
        """Cluster constraints can tighten persona-level safety posture."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "min_safety_level": StringIR(value="strict"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        assert "min_safety_level" in canonical.metadata.governance


class TestX55B4ReasoningModeSemantics:
    """Test cluster reasoning mode semantics."""

    def test_depth_first_reasoning_available(self) -> None:
        """Depth-first reasoning mode can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="depth_first"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        mode = canonical.metadata.governance.get("reasoning_mode")

        assert mode == "depth_first"

    def test_breadth_first_reasoning_available(self) -> None:
        """Breadth-first reasoning mode can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="breadth_first"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        mode = canonical.metadata.governance.get("reasoning_mode")

        assert mode == "breadth_first"

    def test_sequential_reasoning_available(self) -> None:
        """Sequential reasoning mode can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="sequential"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        mode = canonical.metadata.governance.get("reasoning_mode")

        assert mode == "sequential"


class TestX55B4CommunicationStyleSemantics:
    """Test cluster communication style semantics."""

    def test_unified_voice_communication_available(self) -> None:
        """Unified voice communication style can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "communication_style": StringIR(value="unified_voice"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        style = canonical.metadata.governance.get("communication_style")

        assert style == "unified_voice"

    def test_persona_distinct_voices_available(self) -> None:
        """Persona-distinct voice communication style can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "communication_style": StringIR(value="persona_distinct"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        style = canonical.metadata.governance.get("communication_style")

        assert style == "persona_distinct"

    def test_structured_output_available(self) -> None:
        """Structured output style can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "communication_style": StringIR(value="structured"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        style = canonical.metadata.governance.get("communication_style")

        assert style == "structured"


class TestX55B4ToolUseStrategySemantics:
    """Test cluster tool-use strategy semantics."""

    def test_tool_first_strategy_available(self) -> None:
        """Tool-first strategy can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "tool_use_strategy": StringIR(value="tool_first"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        strategy = canonical.metadata.governance.get("tool_use_strategy")

        assert strategy == "tool_first"

    def test_tool_last_strategy_available(self) -> None:
        """Tool-last strategy can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "tool_use_strategy": StringIR(value="tool_last"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        strategy = canonical.metadata.governance.get("tool_use_strategy")

        assert strategy == "tool_last"

    def test_gated_tool_use_available(self) -> None:
        """Gated tool use with persona coordination available."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "tool_use_strategy": StringIR(value="gated"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        strategy = canonical.metadata.governance.get("tool_use_strategy")

        assert strategy == "gated"


class TestX55B4MemoryStrategySemantics:
    """Test cluster memory strategy semantics."""

    def test_shared_memory_strategy_available(self) -> None:
        """Shared memory strategy can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "context": MapIR(
                    entries={
                        "memory_strategy": StringIR(value="shared"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        strategy = canonical.metadata.context.get("memory_strategy")

        assert strategy == "shared"

    def test_persona_isolated_memory_available(self) -> None:
        """Persona-isolated memory strategy can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "context": MapIR(
                    entries={
                        "memory_strategy": StringIR(value="isolated"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        strategy = canonical.metadata.context.get("memory_strategy")

        assert strategy == "isolated"

    def test_memory_first_behaviour_available(self) -> None:
        """Memory-first cluster behaviour can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "context": MapIR(
                    entries={
                        "memory_ordering": StringIR(value="memory_first"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        ordering = canonical.metadata.context.get("memory_ordering")

        assert ordering == "memory_first"


class TestX55B4SafetyPostureSemantics:
    """Test cluster safety posture semantics."""

    def test_strict_safety_posture_available(self) -> None:
        """Strict safety posture can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "safety_posture": StringIR(value="strict"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        posture = canonical.metadata.governance.get("safety_posture")

        assert posture == "strict"

    def test_conservative_safety_posture_available(self) -> None:
        """Conservative safety posture can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "safety_posture": StringIR(value="conservative"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        posture = canonical.metadata.governance.get("safety_posture")

        assert posture == "conservative"

    def test_balanced_safety_posture_available(self) -> None:
        """Balanced safety posture can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "safety_posture": StringIR(value="balanced"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        posture = canonical.metadata.governance.get("safety_posture")

        assert posture == "balanced"

    def test_maximum_safety_posture_available(self) -> None:
        """Maximum safety posture can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "safety_posture": StringIR(value="maximum"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)
        posture = canonical.metadata.governance.get("safety_posture")

        assert posture == "maximum"


class TestX55B4AllBehaviouralDimensionsTogether:
    """Test all five behavioural dimensions working together."""

    def test_all_five_dimensions_available_simultaneously(self) -> None:
        """All five behavioural dimensions can be specified together."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="sequential"),
                        "communication_style": StringIR(value="unified_voice"),
                        "tool_use_strategy": StringIR(value="tool_first"),
                        "safety_posture": StringIR(value="strict"),
                    }
                ),
                "context": MapIR(
                    entries={
                        "memory_strategy": StringIR(value="shared"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        # All dimensions present
        assert "reasoning_mode" in canonical.metadata.governance
        assert "communication_style" in canonical.metadata.governance
        assert "tool_use_strategy" in canonical.metadata.governance
        assert "safety_posture" in canonical.metadata.governance
        assert "memory_strategy" in canonical.metadata.context

    def test_all_dimensions_deterministically_stable(self) -> None:
        """All five dimensions together produce stable hashes."""
        cluster_ir_1 = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="sequential"),
                        "communication_style": StringIR(value="unified_voice"),
                        "tool_use_strategy": StringIR(value="tool_first"),
                        "safety_posture": StringIR(value="strict"),
                    }
                ),
                "context": MapIR(
                    entries={
                        "memory_strategy": StringIR(value="shared"),
                    }
                ),
            },
        )

        cluster_ir_2 = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="sequential"),
                        "communication_style": StringIR(value="unified_voice"),
                        "tool_use_strategy": StringIR(value="tool_first"),
                        "safety_posture": StringIR(value="strict"),
                    }
                ),
                "context": MapIR(
                    entries={
                        "memory_strategy": StringIR(value="shared"),
                    }
                ),
            },
        )

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.canonical_hash == canonical_2.canonical_hash


class TestX55B4BehaviouralModifiers:
    """Test behavioural modifiers via annotations."""

    def test_behavioural_modifier_annotation_available(self) -> None:
        """Behavioural modifier annotations can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "@behavioural_modifier": MapIR(
                    entries={
                        "constraint": StringIR(value="strict_mode"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        # Annotation present in metadata
        assert "@behavioural_modifier" in canonical.metadata.annotations

    def test_safety_modifier_annotation_available(self) -> None:
        """Safety modifier annotations can be specified."""
        cluster_ir = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "@safety_mod": MapIR(
                    entries={
                        "level": StringIR(value="maximum"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        # Annotation present
        assert "@safety_mod" in canonical.metadata.annotations


class TestX55B4BackwardCompatibility:
    """Test backward compatibility with existing patterns."""

    def test_cluster_without_behavioural_metadata_valid(self) -> None:
        """Cluster without behavioural metadata remains valid."""
        cluster_ir = ClusterIR(
            name="simple_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.cluster_id == "simple_cluster@1.0"
        assert len(canonical.persona_members) == 1

    def test_cluster_with_partial_behavioural_metadata_valid(self) -> None:
        """Cluster with only some behavioural dimensions valid."""
        cluster_ir = ClusterIR(
            name="partial_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="sequential"),
                    }
                ),
            },
        )

        canonical = build_cluster_canonical(cluster_ir)

        assert "reasoning_mode" in canonical.metadata.governance
        assert canonical.canonical_hash  # Hash computable


class TestX55B4BehaviouralMetadataHashingStability:
    """Test behavioural metadata hashing is stable."""

    def test_behavioural_metadata_hash_changes_with_reasoning_mode(self) -> None:
        """Hash changes when reasoning mode changes."""
        cluster_ir_1 = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="sequential"),
                    }
                ),
            },
        )

        cluster_ir_2 = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="depth_first"),
                    }
                ),
            },
        )

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.canonical_hash != canonical_2.canonical_hash

    def test_behavioural_metadata_hash_changes_with_safety_posture(self) -> None:
        """Hash changes when safety posture changes."""
        cluster_ir_1 = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "safety_posture": StringIR(value="balanced"),
                    }
                ),
            },
        )

        cluster_ir_2 = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "safety_posture": StringIR(value="strict"),
                    }
                ),
            },
        )

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.canonical_hash != canonical_2.canonical_hash


class TestX55B4DeterminismOfBehaviouralMetadata:
    """Test deterministic behaviour of all metadata handling."""

    def test_behavioural_metadata_keys_deterministic_order(self) -> None:
        """Behavioural metadata keys maintain deterministic order."""
        cluster_ir_1 = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "reasoning_mode": StringIR(value="sequential"),
                        "communication_style": StringIR(value="unified_voice"),
                        "tool_use_strategy": StringIR(value="tool_first"),
                    }
                ),
            },
        )

        cluster_ir_2 = ClusterIR(
            name="test_cluster",
            version="1.0",
            cognition=None,
            config={
                "personas": ListIR(items=[StringIR(value="alice")]),
                "governance": MapIR(
                    entries={
                        "tool_use_strategy": StringIR(value="tool_first"),
                        "reasoning_mode": StringIR(value="sequential"),
                        "communication_style": StringIR(value="unified_voice"),
                    }
                ),
            },
        )

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        # Hashes should be identical despite input order differences
        assert canonical_1.canonical_hash == canonical_2.canonical_hash
        # Keys should be in same order
        keys_1 = list(canonical_1.metadata.governance.keys())
        keys_2 = list(canonical_2.metadata.governance.keys())
        assert keys_1 == keys_2 == sorted(keys_1)
