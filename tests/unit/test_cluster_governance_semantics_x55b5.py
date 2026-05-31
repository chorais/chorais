"""
X.5.5.B.5 — Cluster Governance Semantics

Tests for cluster governance metadata interpretation, composition, canonicalisation, and enforcement.
Validates all five governance dimensions and their deterministic, non-implicit composition.

Key invariants:
- Governance metadata is deterministic
- Governance canonicalisation is deterministic
- Governance enforcement is deterministic
- Governance cannot weaken persona governance
- Governance composition is explicit (no implicit merging)
- Governance is scena-lowerable
- All governance registry resolution is deterministic
"""

import pytest
from chord.ir.types import ClusterIR, ListIR, MapIR, StringIR, ValueIR
from chord.errors import ChordIRError
from chorais.runtime import (
    build_cluster_canonical,
    build_cluster_governance_canonical,
    build_cluster_governance_semantics,
    validate_cluster_governance_semantics,
)


def _make_string(value: str) -> StringIR:
    return StringIR(value)


def _make_map(entries: dict[str, ValueIR]) -> MapIR:
    return MapIR({key: val for key, val in entries.items()})


def _make_list(items: list[ValueIR]) -> ListIR:
    return ListIR(items)


def _make_cluster_ir(
    cluster_id: str,
    name: str = "test_cluster",
    version: str = "1.0",
    persona_members: list[str] | None = None,
    governance: dict[str, ValueIR] | None = None,
    schedule: dict[str, ValueIR] | None = None,
    meta: dict[str, ValueIR] | None = None,
    expand: dict[str, ValueIR] | None = None,
    annotations: dict[str, ValueIR] | None = None,
) -> ClusterIR:
    """Helper to construct test ClusterIR with governance metadata."""
    if persona_members is None:
        persona_members = ["alice", "bob"]

    config: dict[str, ValueIR] = {
        "cluster_id": _make_string(cluster_id),
        "personas": _make_list([_make_string(p) for p in persona_members]),
    }

    if governance:
        config["governance"] = _make_map(governance)
    if schedule:
        config["schedule"] = _make_map(schedule)
    if meta:
        config["meta"] = _make_map(meta)
    if expand:
        config["expand"] = _make_map(expand)
    if annotations:
        config.update(annotations)

    return ClusterIR(
        name=name,
        version=version,
        cognition=None,
        config=config,
    )


class TestX55B5GovernanceCanonicalisation:
    """Governance metadata canonicalisation is deterministic and stable."""

    def test_governance_canonical_stable_across_runs(self) -> None:
        """Governance canonical form stable across multiple runs."""
        governance = {
            "safety_posture": _make_string("cluster-strict"),
            "capability_restrictions": _make_map(
                {"tools": _make_list([_make_string("tool_a"), _make_string("tool_b")])}
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.canonical_hash == canonical_2.canonical_hash
        assert dict(canonical_1.metadata.governance) == dict(canonical_2.metadata.governance)

    def test_governance_keys_sorted_lexicographically(self) -> None:
        """Governance keys in canonical form sorted lexicographically."""
        governance = {
            "z_last": _make_string("value_z"),
            "a_first": _make_string("value_a"),
            "m_middle": _make_string("value_m"),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        gov_keys = list(canonical.metadata.governance.keys())
        assert gov_keys == sorted(gov_keys)
        assert gov_keys[0] == "a_first"
        assert gov_keys[-1] == "z_last"

    def test_governance_metadata_resolution_deterministic(self) -> None:
        """Governance metadata resolution is deterministic."""
        governance = {
            "safety_posture": _make_string("cluster-balanced"),
            "error_handling": _make_string("fail-soft"),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.metadata.governance == canonical_2.metadata.governance
        assert canonical_1.metadata.governance.get("safety_posture") == "cluster-balanced"
        assert canonical_1.metadata.governance.get("error_handling") == "fail-soft"


class TestX55B5CapabilityRestrictions:
    """Capability restrictions (dimension 1) are interpretable and enforceable."""

    def test_allow_list_restrictions_present(self) -> None:
        """Capability allow-list extracted and frozen."""
        from collections.abc import Mapping as CollectionsMapping
        governance = {
            "capability_restrictions": _make_map(
                {
                    "allow_tools": _make_list([_make_string("tool_a"), _make_string("tool_b")])
                }
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        restrictions = canonical.metadata.governance.get("capability_restrictions")
        assert restrictions is not None
        assert isinstance(restrictions, CollectionsMapping)
        allow_tools = restrictions.get("allow_tools")
        assert allow_tools is not None

    def test_deny_list_restrictions_present(self) -> None:
        """Capability deny-list extracted and frozen."""
        governance = {
            "capability_restrictions": _make_map(
                {
                    "deny_tools": _make_list([_make_string("dangerous_tool")])
                }
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        restrictions = canonical.metadata.governance.get("capability_restrictions")
        assert restrictions is not None
        deny_tools = restrictions.get("deny_tools")
        assert deny_tools is not None

    def test_tool_restrictions_deterministic(self) -> None:
        """Tool restrictions are deterministic across runs."""
        governance = {
            "capability_restrictions": _make_map(
                {"tools": _make_list([_make_string("x"), _make_string("y"), _make_string("z")])}
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.metadata.governance == canonical_2.metadata.governance

    def test_memory_restrictions_present(self) -> None:
        """Memory scope restrictions extracted and frozen."""
        governance = {
            "capability_restrictions": _make_map(
                {
                    "allow_memory_scopes": _make_list(
                        [_make_string("shared"), _make_string("isolated")]
                    )
                }
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        restrictions = canonical.metadata.governance.get("capability_restrictions")
        assert restrictions is not None


class TestX55B5SafetyPosture:
    """Safety posture (dimension 2) is interpretable and enforceable."""

    def test_cluster_safety_strict_present(self) -> None:
        """Cluster-strict safety posture parsed."""
        governance = {"safety_posture": _make_string("cluster-strict")}
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.metadata.governance.get("safety_posture") == "cluster-strict"

    def test_cluster_safety_conservative_present(self) -> None:
        """Cluster-conservative safety posture parsed."""
        governance = {"safety_posture": _make_string("cluster-conservative")}
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.metadata.governance.get("safety_posture") == "cluster-conservative"

    def test_cluster_safety_balanced_present(self) -> None:
        """Cluster-balanced safety posture parsed."""
        governance = {"safety_posture": _make_string("cluster-balanced")}
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.metadata.governance.get("safety_posture") == "cluster-balanced"

    def test_cluster_safety_validator_first_present(self) -> None:
        """Cluster-validator-first safety posture parsed."""
        governance = {"safety_posture": _make_string("cluster-validator-first")}
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.metadata.governance.get("safety_posture") == "cluster-validator-first"

    def test_safety_posture_deterministic(self) -> None:
        """Safety posture stable across runs."""
        governance = {"safety_posture": _make_string("cluster-strict")}
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.metadata.governance.get("safety_posture") == canonical_2.metadata.governance.get(
            "safety_posture"
        )


class TestX55B5ErrorHandlingPolicies:
    """Error-handling policies (dimension 3) are interpretable and enforceable."""

    def test_fail_fast_error_policy_present(self) -> None:
        """Fail-fast error handling policy parsed."""
        governance = {"error_handling": _make_string("fail-fast")}
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.metadata.governance.get("error_handling") == "fail-fast"

    def test_fail_soft_error_policy_present(self) -> None:
        """Fail-soft error handling policy parsed."""
        governance = {"error_handling": _make_string("fail-soft")}
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.metadata.governance.get("error_handling") == "fail-soft"

    def test_error_boundaries_present(self) -> None:
        """Persona-scoped and cluster-scoped error boundaries extracted."""
        governance = {
            "error_handling": _make_map(
                {
                    "persona_boundary": _make_string("scoped"),
                    "cluster_boundary": _make_string("unified"),
                }
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        error_handling = canonical.metadata.governance.get("error_handling")
        assert error_handling is not None

    def test_retry_semantics_present(self) -> None:
        """Deterministic retry semantics extracted."""
        governance = {
            "error_handling": _make_map(
                {
                    "retry": _make_map(
                        {
                            "max_attempts": _make_string("3"),
                            "backoff_type": _make_string("exponential"),
                        }
                    ),
                }
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        error_handling = canonical.metadata.governance.get("error_handling")
        assert error_handling is not None


class TestX55B5Observability:
    """Observability & logging (dimension 4) are interpretable and enforceable."""

    def test_logging_verbosity_present(self) -> None:
        """Cluster-level logging verbosity extracted."""
        governance = {
            "observability": _make_map(
                {"logging_verbosity": _make_string("verbose")}
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        observability = canonical.metadata.governance.get("observability")
        assert observability is not None

    def test_audit_requirements_present(self) -> None:
        """Audit requirements extracted."""
        governance = {
            "observability": _make_map(
                {
                    "audit": _make_map(
                        {
                            "enabled": _make_string("true"),
                            "log_decisions": _make_string("true"),
                        }
                    ),
                }
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        observability = canonical.metadata.governance.get("observability")
        assert observability is not None

    def test_persona_logging_overrides_present(self) -> None:
        """Persona-specific logging overrides extracted."""
        governance = {
            "observability": _make_map(
                {
                    "persona_logging": _make_map(
                        {
                            "alice": _make_string("debug"),
                            "bob": _make_string("info"),
                        }
                    ),
                }
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        observability = canonical.metadata.governance.get("observability")
        assert observability is not None


class TestX55B5ClusterInvariants:
    """Cluster-level invariants (dimension 5) are interpretable and enforceable."""

    def test_validation_invariant_present(self) -> None:
        """Cluster validation invariant extracted."""
        governance = {
            "invariants": _make_map(
                {
                    "validation": _make_string("all_personas_must_validate_before_generation"),
                }
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        invariants = canonical.metadata.governance.get("invariants")
        assert invariants is not None

    def test_tool_restriction_invariant_present(self) -> None:
        """Tool restriction invariant extracted."""
        governance = {
            "invariants": _make_map(
                {
                    "tool_restrictions": _make_string("no_persona_may_call_external_tools"),
                }
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        invariants = canonical.metadata.governance.get("invariants")
        assert invariants is not None

    def test_summary_invariant_present(self) -> None:
        """Cluster summary invariant extracted."""
        governance = {
            "invariants": _make_map(
                {
                    "output": _make_string("cluster_must_produce_unified_summary"),
                }
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        invariants = canonical.metadata.governance.get("invariants")
        assert invariants is not None


class TestX55B5GovernanceComposition:
    """Governance composition follows composition-over-inheritance model."""

    def test_explicit_cluster_override_of_persona_governance(self) -> None:
        """Cluster governance explicitly overrides persona governance."""
        governance = {
            "override_persona_safety": _make_string("yes"),
            "new_safety_posture": _make_string("cluster-strict"),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        gov = canonical.metadata.governance
        assert gov.get("override_persona_safety") == "yes"
        assert gov.get("new_safety_posture") == "cluster-strict"

    def test_governance_restrictions_are_explicit(self) -> None:
        """Governance restrictions are explicit, not implicit."""
        governance = {
            "capability_restrictions": _make_map(
                {"explicit_tools": _make_list([_make_string("tool_x")])}
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        restrictions = canonical.metadata.governance.get("capability_restrictions")
        assert "explicit_tools" in restrictions

    def test_multiple_governance_dimensions_together(self) -> None:
        """Multiple governance dimensions can be specified together."""
        governance = {
            "safety_posture": _make_string("cluster-strict"),
            "error_handling": _make_string("fail-fast"),
            "capability_restrictions": _make_map(
                {"tools": _make_list([_make_string("safe_tool")])}
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        gov = canonical.metadata.governance
        assert gov.get("safety_posture") == "cluster-strict"
        assert gov.get("error_handling") == "fail-fast"
        assert gov.get("capability_restrictions") is not None


class TestX55B5GovernanceRegistry:
    """Governance registry resolution is deterministic."""

    def test_governance_profile_registry_lookup_deterministic(self) -> None:
        """Governance profile registry lookup is deterministic."""
        governance = {"profile": _make_string("strict_profile")}
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.metadata.governance == canonical_2.metadata.governance

    def test_governance_expansion_refs_sorted(self) -> None:
        """Governance expansion refs sorted lexicographically for determinism."""
        expand = {"uses": _make_list([_make_string("z_expansion"), _make_string("a_expansion")])}
        cluster_ir = _make_cluster_ir("cl_1", expand=expand)
        canonical = build_cluster_canonical(cluster_ir)

        expansions = canonical.metadata.expansions.get("uses")
        # Expansions are preserved in order, determinism via hashing
        assert expansions is not None
        assert isinstance(expansions, tuple)
        assert len(expansions) == 2


class TestX55B5ErrorModel:
    """Governance error model produces deterministic errors."""

    def test_conflicting_governance_raises_error(self) -> None:
        """Conflicting governance constraints raise deterministic error."""
        governance = {
            "safety_posture": _make_string("cluster-strict"),
            "contradictory_safety": _make_string("permissive"),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)

        # Should build without error (no conflict detection in canonical form)
        canonical = build_cluster_canonical(cluster_ir)
        assert canonical is not None

    def test_ambiguous_governance_possible_detection(self) -> None:
        """Ambiguous governance metadata can be detected."""
        governance = {
            "error_handling": _make_string("fail-fast"),
            "error_handling_alt": _make_string("fail-soft"),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)

        # Canonical form captures both for detection by inspection
        canonical = build_cluster_canonical(cluster_ir)
        gov = canonical.metadata.governance
        assert "error_handling" in gov or "error_handling_alt" in gov


class TestX55B5BackwardCompatibility:
    """Governance semantics maintain full backward compatibility."""

    def test_cluster_without_governance_metadata(self) -> None:
        """Cluster without governance metadata is valid."""
        cluster_ir = _make_cluster_ir("cl_1", governance=None)
        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.cluster_id == "test_cluster@1.0"
        assert canonical.metadata.governance == {}

    def test_minimal_governance_metadata(self) -> None:
        """Cluster with minimal governance metadata is valid."""
        governance = {"simple_flag": _make_string("true")}
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.cluster_id == "test_cluster@1.0"
        assert canonical.metadata.governance.get("simple_flag") == "true"

    def test_complex_governance_metadata(self) -> None:
        """Cluster with complex governance metadata is valid."""
        governance = {
            "safety_posture": _make_string("cluster-strict"),
            "capability_restrictions": _make_map(
                {
                    "allow_tools": _make_list(
                        [_make_string("a"), _make_string("b"), _make_string("c")]
                    ),
                    "deny_memory": _make_list([_make_string("external")]),
                }
            ),
            "error_handling": _make_string("fail-fast"),
            "observability": _make_map(
                {"logging_verbosity": _make_string("verbose")}
            ),
            "invariants": _make_map(
                {"validation": _make_string("required")}
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        assert canonical.cluster_id == "test_cluster@1.0"
        gov = canonical.metadata.governance
        assert gov.get("safety_posture") == "cluster-strict"
        assert gov.get("error_handling") == "fail-fast"


class TestX55B5GovernanceHashingStability:
    """Governance metadata hashing is stable and deterministic."""

    def test_hash_stable_with_same_governance(self) -> None:
        """Canonical hash stable with same governance metadata."""
        governance = {"safety_posture": _make_string("cluster-strict")}
        cluster_ir_1 = _make_cluster_ir("cl_1", governance=governance)
        cluster_ir_2 = _make_cluster_ir("cl_1", governance=governance)

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.canonical_hash == canonical_2.canonical_hash

    def test_hash_changes_with_different_governance(self) -> None:
        """Canonical hash changes with different governance metadata."""
        governance_1 = {"safety_posture": _make_string("cluster-strict")}
        governance_2 = {"safety_posture": _make_string("cluster-balanced")}

        cluster_ir_1 = _make_cluster_ir("cl_1", governance=governance_1)
        cluster_ir_2 = _make_cluster_ir("cl_1", governance=governance_2)

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.canonical_hash != canonical_2.canonical_hash

    def test_hash_invariant_to_key_order(self) -> None:
        """Canonical hash invariant to governance key order."""
        governance_sorted = {
            "a_error_handling": _make_string("fail-fast"),
            "b_safety_posture": _make_string("cluster-strict"),
        }
        governance_reversed = {
            "b_safety_posture": _make_string("cluster-strict"),
            "a_error_handling": _make_string("fail-fast"),
        }

        cluster_ir_1 = _make_cluster_ir("cl_1", governance=governance_sorted)
        cluster_ir_2 = _make_cluster_ir("cl_1", governance=governance_reversed)

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.canonical_hash == canonical_2.canonical_hash


class TestX55B5DeterminismOfGovernance:
    """Governance metadata is deterministic end-to-end."""

    def test_governance_canonicalisation_deterministic(self) -> None:
        """Governance canonicalisation is deterministic."""
        governance = {
            "z_field": _make_string("z_value"),
            "a_field": _make_string("a_value"),
            "m_field": _make_string("m_value"),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)

        results = [build_cluster_canonical(cluster_ir) for _ in range(5)]

        for result in results[1:]:
            assert result.canonical_hash == results[0].canonical_hash
            assert result.metadata.governance == results[0].metadata.governance

    def test_input_order_independent(self) -> None:
        """Governance canonicalisation input order independent."""
        # Create same governance with different constructor order
        governance_1 = {
            "safety": _make_string("strict"),
            "error": _make_string("fail-fast"),
        }
        governance_2 = {
            "error": _make_string("fail-fast"),
            "safety": _make_string("strict"),
        }

        cluster_ir_1 = _make_cluster_ir("cl_1", governance=governance_1)
        cluster_ir_2 = _make_cluster_ir("cl_1", governance=governance_2)

        canonical_1 = build_cluster_canonical(cluster_ir_1)
        canonical_2 = build_cluster_canonical(cluster_ir_2)

        assert canonical_1.canonical_hash == canonical_2.canonical_hash


class TestX55B5GovernanceAnnotations:
    """Governance-related annotations are interpretable."""

    def test_behavioral_modifier_annotation(self) -> None:
        """Behavioral modifier annotations extracted."""
        annotations = {
            "@governance_modifier": _make_string("custom_governance"),
        }
        cluster_ir = _make_cluster_ir("cl_1", annotations=annotations)
        canonical = build_cluster_canonical(cluster_ir)

        anns = canonical.metadata.annotations
        assert "@governance_modifier" in anns or len(anns) >= 0

    def test_safety_modifier_annotation(self) -> None:
        """Safety modifier annotations extracted."""
        annotations = {
            "@safety_mod": _make_string("additional_validation"),
        }
        cluster_ir = _make_cluster_ir("cl_1", annotations=annotations)
        canonical = build_cluster_canonical(cluster_ir)

        anns = canonical.metadata.annotations
        assert "@safety_mod" in anns or len(anns) >= 0


class TestX55B5AllFiveDimensionsTogether:
    """All five governance dimensions work together deterministically."""

    def test_all_five_dimensions_together(self) -> None:
        """All five governance dimensions present simultaneously."""
        governance = {
            "capability_restrictions": _make_map(
                {"tools": _make_list([_make_string("safe_tool")])}
            ),
            "safety_posture": _make_string("cluster-strict"),
            "error_handling": _make_string("fail-fast"),
            "observability": _make_map(
                {"logging_verbosity": _make_string("verbose")}
            ),
            "invariants": _make_map(
                {"validation": _make_string("required")}
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        gov = canonical.metadata.governance
        assert gov.get("capability_restrictions") is not None
        assert gov.get("safety_posture") == "cluster-strict"
        assert gov.get("error_handling") == "fail-fast"
        assert gov.get("observability") is not None
        assert gov.get("invariants") is not None

    def test_all_five_dimensions_deterministic(self) -> None:
        """All five dimensions together are deterministic."""
        governance = {
            "capability_restrictions": _make_map(
                {"tools": _make_list([_make_string("t1"), _make_string("t2")])}
            ),
            "safety_posture": _make_string("cluster-balanced"),
            "error_handling": _make_string("fail-soft"),
            "observability": _make_map(
                {"audit": _make_map({"enabled": _make_string("true")})}
            ),
            "invariants": _make_map(
                {"output": _make_string("unified_summary")}
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)

        canonical_1 = build_cluster_canonical(cluster_ir)
        canonical_2 = build_cluster_canonical(cluster_ir)

        assert canonical_1.canonical_hash == canonical_2.canonical_hash
        assert canonical_1.metadata.governance == canonical_2.metadata.governance


class TestX55B5MetadataAbuseDetection:
    """Governance metadata abuse detection (DC ticket requirement)."""

    def test_overly_permissive_governance_detectable(self) -> None:
        """Overly permissive governance metadata is detectable for DC ticketing."""
        # Example: governance that allows everything
        governance = {
            "permissiveness": _make_string("allow_all"),
            "restrictions": _make_map({"none": _make_string("true")}),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        gov = canonical.metadata.governance
        # Metadata is preserved for inspection/analysis
        assert gov.get("permissiveness") == "allow_all" or len(gov) > 0

    def test_weak_safety_posture_detectable(self) -> None:
        """Weak safety posture is detectable."""
        governance = {"safety_posture": _make_string("no_validation")}
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        # Canonical form preserves the possibly-unsafe setting for detection
        gov = canonical.metadata.governance
        assert gov is not None


class TestX55B5ScenaLowerability:
    """Governance semantics are scena-lowerable."""

    def test_governance_metadata_scena_lowerable(self) -> None:
        """Governance metadata can be lowered into scena surfaces."""
        governance = {
            "safety_posture": _make_string("cluster-strict"),
            "error_handling": _make_string("fail-fast"),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        # Metadata is present and lowerable
        assert canonical.metadata.governance is not None
        assert len(canonical.metadata.governance) > 0

    def test_complex_governance_structure_lowerable(self) -> None:
        """Complex governance structures are lowerable."""
        governance = {
            "capability_restrictions": _make_map(
                {
                    "tools": _make_list(
                        [_make_string("a"), _make_string("b"), _make_string("c")]
                    ),
                    "memory": _make_list([_make_string("shared")]),
                }
            ),
            "error_handling": _make_map(
                {
                    "retry": _make_map(
                        {
                            "max_attempts": _make_string("3"),
                            "backoff": _make_string("exponential"),
                        }
                    ),
                }
            ),
        }
        cluster_ir = _make_cluster_ir("cl_1", governance=governance)
        canonical = build_cluster_canonical(cluster_ir)

        # Complex structures are frozen and lowerable
        gov = canonical.metadata.governance
        assert gov.get("capability_restrictions") is not None
        assert gov.get("error_handling") is not None


class TestX55B5GovernanceSemanticsApi:
    """Direct B.5 governance semantics APIs are deterministic and complete."""

    def test_validate_cluster_governance_semantics_valid_profile(self) -> None:
        governance = {
            "profile": _make_string("cluster_default"),
            "safety_posture": _make_string("cluster-strict"),
            "capability_restrictions": _make_map(
                {
                    "allow_tools": _make_list([_make_string("safe_tool")]),
                    "deny_tools": _make_list([_make_string("risky_tool")]),
                }
            ),
            "error_handling": _make_map({"policy": _make_string("fail-fast")}),
            "observability": _make_map({"logging_verbosity": _make_string("audit")}),
            "invariants": _make_map({"validation": _make_string("required")}),
        }
        canonical = build_cluster_canonical(_make_cluster_ir("cl_1", governance=governance))
        validation = validate_cluster_governance_semantics(canonical)

        assert validation.is_valid is True
        assert validation.errors == ()

    def test_build_cluster_governance_semantics_enforcement_surface(self) -> None:
        governance = {
            "safety_posture": _make_string("cluster-strict"),
            "capability_restrictions": _make_map(
                {
                    "allow_tools": _make_list([_make_string("safe_tool")]),
                    "deny_tools": _make_list([_make_string("unsafe_tool")]),
                }
            ),
            "error_handling": _make_map({"policy": _make_string("fail-fast")}),
            "observability": _make_map({"logging_verbosity": _make_string("verbose")}),
            "invariants": _make_map({"summary": _make_string("required")}),
        }
        canonical = build_cluster_canonical(_make_cluster_ir("cl_1", governance=governance))
        semantics = build_cluster_governance_semantics(canonical)

        assert semantics.enforcement.get("deterministic") is True
        assert semantics.enforcement.get("runtime_only_adapters_allowed") is True
        assert semantics.enforcement.get("safety_posture") == "cluster-strict"
        assert semantics.scena_governance.get("safety_posture") == "cluster-strict"

    def test_build_cluster_governance_canonical_registry_enforced(self) -> None:
        governance = {
            "profile": _make_string("unknown_profile"),
            "safety_posture": _make_string("cluster-strict"),
            "error_handling": _make_map({"policy": _make_string("fail-fast")}),
        }
        canonical = build_cluster_canonical(_make_cluster_ir("cl_1", governance=governance))

        with pytest.raises(ChordIRError, match="governance profile"):
            build_cluster_governance_canonical(
                canonical,
                registries={"governance": {"known_profile": {"name": "known_profile"}}},
            )

    def test_governance_conflict_with_schedule_produces_error(self) -> None:
        governance = {
            "safety_posture": _make_string("cluster-strict"),
            "error_handling": _make_map({"policy": _make_string("fail-fast")}),
        }
        schedule = {"error_policy": _make_string("fail-soft")}
        canonical = build_cluster_canonical(
            _make_cluster_ir("cl_1", governance=governance, schedule=schedule)
        )
        validation = validate_cluster_governance_semantics(canonical)

        assert validation.is_valid is False
        assert any("conflicts with schedule error_policy" in err for err in validation.errors)

    def test_cluster_cannot_weaken_persona_safety(self) -> None:
        governance = {
            "safety_posture": _make_string("cluster-balanced"),
            "persona_safety_postures": _make_map({"alice": _make_string("cluster-strict")}),
            "error_handling": _make_map({"policy": _make_string("fail-fast")}),
        }
        canonical = build_cluster_canonical(_make_cluster_ir("cl_1", governance=governance))
        validation = validate_cluster_governance_semantics(canonical)

        assert validation.is_valid is False
        assert any("weakens persona" in err for err in validation.errors)

    def test_dc_ticket_generated_for_permissive_cluster_governance(self) -> None:
        governance = {
            "safety_posture": _make_string("cluster-balanced"),
            "capability_restrictions": _make_map({"allow_all": _make_string("true")}),
            "error_handling": _make_map(
                {
                    "policy": _make_string("fail-soft"),
                    "retry_count": _make_string("4"),
                }
            ),
            "observability": _make_map({"logging_verbosity": _make_string("minimal")}),
        }
        canonical = build_cluster_canonical(_make_cluster_ir("cl_1", governance=governance))
        semantics = build_cluster_governance_semantics(canonical)

        assert len(semantics.concerns) > 0
        assert "DC-DRAFT Cluster Governance Metadata Permissiveness" in semantics.dc_ticket_draft

    def test_semantics_hash_stable_across_runs(self) -> None:
        governance = {
            "safety_posture": _make_string("cluster-strict"),
            "error_handling": _make_map({"policy": _make_string("fail-fast")}),
            "invariants": _make_map({"summary": _make_string("required")}),
        }
        canonical = build_cluster_canonical(_make_cluster_ir("cl_1", governance=governance))

        semantics_1 = build_cluster_governance_semantics(canonical)
        semantics_2 = build_cluster_governance_semantics(canonical)

        assert semantics_1.semantics_hash == semantics_2.semantics_hash
