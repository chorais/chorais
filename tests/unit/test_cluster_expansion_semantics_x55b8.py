"""
X.5.5.B.8 — Cluster Expansion Semantics

Tests for cluster expansion metadata interpretation, canonicalisation, deterministic
pipe/replacement/regex/transformation handling, persona-coordination expansions,
registry resolution, scena lowering, and DC concern drafting.
"""

import pytest

from chord.errors import ChordIRError
from chord.ir.types import BooleanIR, ClusterIR, ListIR, MapIR, StringIR, ValueIR
from chorais.runtime import (
    build_cluster_canonical,
    build_cluster_expansion_canonical,
    build_cluster_expansion_semantics,
    validate_cluster_expansion_semantics,
)


def _make_string(value: str) -> StringIR:
    return StringIR(value)


def _make_map(entries: dict[str, ValueIR]) -> MapIR:
    return MapIR({key: val for key, val in entries.items()})


def _make_list(items: list[ValueIR]) -> ListIR:
    return ListIR(items)


def _make_cluster_ir(
    *,
    name: str = "test_cluster",
    version: str = "1.0",
    persona_members: list[str] | None = None,
    governance: dict[str, ValueIR] | None = None,
    schedule: dict[str, ValueIR] | None = None,
    meta: dict[str, ValueIR] | None = None,
    expand: dict[str, ValueIR] | None = None,
    annotations: dict[str, ValueIR] | None = None,
) -> ClusterIR:
    if persona_members is None:
        persona_members = ["alice", "bob", "carol"]

    config: dict[str, ValueIR] = {
        "cluster_id": _make_string("cluster_test"),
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

    return ClusterIR(name=name, version=version, cognition=None, config=config)


# ---------------------------------------------------------------------------
# 1. Expansion Canonicalisation
# ---------------------------------------------------------------------------


class TestX55B8ExpansionCanonicalisation:
    def test_expansion_canonical_stable_across_runs(self) -> None:
        expand = {
            "uses": _make_list([_make_string("alpha"), _make_string("beta")]),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))

        c1 = build_cluster_expansion_canonical(canonical)
        c2 = build_cluster_expansion_canonical(canonical)

        assert c1.expansion_hash == c2.expansion_hash

    def test_expansion_hash_changes_with_different_uses(self) -> None:
        c1 = build_cluster_canonical(
            _make_cluster_ir(expand={"uses": _make_list([_make_string("alpha")])})
        )
        c2 = build_cluster_canonical(
            _make_cluster_ir(expand={"uses": _make_list([_make_string("beta")])})
        )

        h1 = build_cluster_expansion_canonical(c1).expansion_hash
        h2 = build_cluster_expansion_canonical(c2).expansion_hash

        assert h1 != h2

    def test_expansion_canonical_with_no_expansions(self) -> None:
        canonical = build_cluster_canonical(_make_cluster_ir())
        exp = build_cluster_expansion_canonical(canonical)

        assert exp.pipe_expansions == ()
        assert exp.replacement_expansions == ()
        assert exp.regex_expansions == ()
        assert exp.transformation_expansions == ()
        assert exp.persona_coordination_expansions == ()

    def test_expansion_metadata_deterministic_across_surfaces(self) -> None:
        """Expansion metadata from expand {} and meta {} merges uses deterministically."""
        expand = {"uses": _make_list([_make_string("alpha"), _make_string("beta")])}
        meta = {"expansions": _make_map({"uses": _make_list([_make_string("alpha"), _make_string("beta")])})}

        c1 = build_cluster_canonical(_make_cluster_ir(expand=expand))
        c2 = build_cluster_canonical(_make_cluster_ir(expand=expand, meta=meta))

        e1 = build_cluster_expansion_canonical(c1)
        e2 = build_cluster_expansion_canonical(c2)

        # Both surfaces declare the same uses → resolved refs must be identical
        assert e1.expansion_profile.get("uses") == e2.expansion_profile.get("uses")


# ---------------------------------------------------------------------------
# 2. Pipe / Replacement / Regex / Transformation Expansions
# ---------------------------------------------------------------------------


class TestX55B8PipeExpansions:
    def test_pipe_expansion_applied_deterministically(self) -> None:
        expand = {
            "pipe": _make_list(
                [
                    _make_map(
                        {
                            "stage": _make_string("normalize"),
                            "target": _make_string("metadata"),
                            "phase": _make_string("ir_resolution"),
                        }
                    )
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))

        c1 = build_cluster_expansion_canonical(canonical)
        c2 = build_cluster_expansion_canonical(canonical)

        assert c1.pipe_expansions == c2.pipe_expansions
        assert len(c1.pipe_expansions) == 1

    def test_pipe_expansion_unknown_stage_without_ref_produces_error(self) -> None:
        expand = {
            "pipe": _make_list(
                [_make_map({"stage": _make_string("nondeterministic_magic"), "target": _make_string("metadata")})]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))
        validation = validate_cluster_expansion_semantics(canonical)

        assert validation.is_valid is False
        assert any("is not registry-defined or built-in" in err for err in validation.errors)

    def test_pipe_expansion_item_without_stage_is_silently_ignored(self) -> None:
        """Items with no stage are normalised away — cluster without pipe errors is valid."""
        expand = {
            "pipe": _make_list([_make_map({"target": _make_string("metadata")})])
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))
        validation = validate_cluster_expansion_semantics(canonical)

        # normalise silently drops items missing a stage; no error expected
        assert validation.is_valid is True
        exp = build_cluster_expansion_canonical(canonical)
        assert exp.pipe_expansions == ()


class TestX55B8ReplacementExpansions:
    def test_replacement_expansion_deterministic(self) -> None:
        expand = {
            "replace": _make_list(
                [
                    _make_map(
                        {
                            "target": _make_string("governance"),
                            "key": _make_string("max_retries"),
                            "value": _make_string("3"),
                        }
                    )
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))

        c1 = build_cluster_expansion_canonical(canonical)
        c2 = build_cluster_expansion_canonical(canonical)

        assert c1.replacement_expansions == c2.replacement_expansions

    def test_conflicting_replacement_produces_error(self) -> None:
        expand = {
            "replace": _make_list(
                [
                    _make_map(
                        {
                            "target": _make_string("governance"),
                            "key": _make_string("max_retries"),
                            "value": _make_string("3"),
                        }
                    ),
                    _make_map(
                        {
                            "target": _make_string("governance"),
                            "key": _make_string("max_retries"),
                            "value": _make_string("5"),
                        }
                    ),
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))
        validation = validate_cluster_expansion_semantics(canonical)

        assert validation.is_valid is False
        assert any("conflicting replacement expansion" in err for err in validation.errors)

    def test_replacement_item_without_key_is_silently_ignored(self) -> None:
        """Items without a key are normalised away — cluster expansion remains valid."""
        expand = {
            "replace": _make_list(
                [_make_map({"target": _make_string("governance"), "value": _make_string("3")})]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))
        validation = validate_cluster_expansion_semantics(canonical)

        # normalise silently drops items missing a key; no error expected
        assert validation.is_valid is True
        exp = build_cluster_expansion_canonical(canonical)
        assert exp.replacement_expansions == ()


class TestX55B8RegexExpansions:
    def test_regex_expansion_deterministic(self) -> None:
        expand = {
            "regex": _make_list(
                [
                    _make_map(
                        {
                            "target": _make_string("metadata"),
                            "match": _make_string("foo"),
                            "replace": _make_string("bar"),
                            "flags": _make_string(""),
                        }
                    )
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))

        c1 = build_cluster_expansion_canonical(canonical)
        c2 = build_cluster_expansion_canonical(canonical)

        assert c1.regex_expansions == c2.regex_expansions

    def test_regex_with_locale_flag_produces_error(self) -> None:
        expand = {
            "regex": _make_list(
                [
                    _make_map(
                        {
                            "target": _make_string("metadata"),
                            "match": _make_string("foo"),
                            "replace": _make_string("bar"),
                            "flags": _make_string("l"),
                        }
                    )
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))
        validation = validate_cluster_expansion_semantics(canonical)

        assert validation.is_valid is False
        assert any("locale or unicode toggles" in err for err in validation.errors)

    def test_regex_with_backreference_produces_error(self) -> None:
        expand = {
            "regex": _make_list(
                [
                    _make_map(
                        {
                            "target": _make_string("metadata"),
                            "match": _make_string("(foo)"),
                            "replace": _make_string("\\1bar"),
                            "flags": _make_string(""),
                        }
                    )
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))
        validation = validate_cluster_expansion_semantics(canonical)

        assert validation.is_valid is False
        assert any("backreferences" in err for err in validation.errors)


class TestX55B8TransformationExpansions:
    def test_transformation_deterministic(self) -> None:
        expand = {
            "transform": _make_list(
                [
                    _make_map(
                        {
                            "target": _make_string("governance"),
                            "op": _make_string("set"),
                            "key": _make_string("audit_mode"),
                            "value": _make_string("strict"),
                        }
                    )
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))

        c1 = build_cluster_expansion_canonical(canonical)
        c2 = build_cluster_expansion_canonical(canonical)

        assert c1.transformation_expansions == c2.transformation_expansions

    def test_forbidden_ops_produce_error(self) -> None:
        for forbidden in ("random", "timestamp", "uuid", "env", "fuzzy_match"):
            expand = {
                "transform": _make_list(
                    [
                        _make_map(
                            {
                                "target": _make_string("governance"),
                                "op": _make_string(forbidden),
                            }
                        )
                    ]
                )
            }
            canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))
            validation = validate_cluster_expansion_semantics(canonical)

            assert validation.is_valid is False
            assert any("forbidden" in err for err in validation.errors), forbidden

    def test_unknown_op_without_ref_produces_error(self) -> None:
        expand = {
            "transform": _make_list(
                [_make_map({"target": _make_string("governance"), "op": _make_string("magic_transform")})]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))
        validation = validate_cluster_expansion_semantics(canonical)

        assert validation.is_valid is False
        assert any("is not registry-defined or built-in" in err for err in validation.errors)


# ---------------------------------------------------------------------------
# 3. Registry Resolution
# ---------------------------------------------------------------------------


class TestX55B8RegistryResolution:
    def test_expansion_registry_resolution_deterministic(self) -> None:
        expand = {"uses": _make_list([_make_string("exp_known")])}
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))

        validation_ok = validate_cluster_expansion_semantics(
            canonical,
            registries={"expansion": {"exp_known": {"id": "exp_known"}}},
        )
        validation_bad = validate_cluster_expansion_semantics(
            canonical,
            registries={"expansion": {"other": {"id": "other"}}},
        )

        assert validation_ok.is_valid is True
        assert validation_bad.is_valid is False
        assert any("not declared in expansion registry" in err for err in validation_bad.errors)

    def test_metadata_registry_restricts_allowed_targets(self) -> None:
        expand = {
            "replace": _make_list(
                [
                    _make_map(
                        {
                            "target": _make_string("governance"),
                            "key": _make_string("setting"),
                            "value": _make_string("x"),
                        }
                    )
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))

        validation_ok = validate_cluster_expansion_semantics(
            canonical,
            registries={"metadata": {"expansion_allowed_targets": ["governance", "scheduling"]}},
        )
        validation_bad = validate_cluster_expansion_semantics(
            canonical,
            registries={"metadata": {"expansion_allowed_targets": ["scheduling"]}},
        )

        assert validation_ok.is_valid is True
        assert validation_bad.is_valid is False
        assert any("not allowed by metadata registry policy" in err for err in validation_bad.errors)

    def test_no_fuzzy_matching_allowed(self) -> None:
        config = {
            "cluster_id": _make_string("cluster_test"),
            "personas": _make_list([_make_string("alice")]),
            "expand": _make_map({"fuzzy": BooleanIR(True)}),
        }
        cluster_ir = ClusterIR(name="t", version="1.0", cognition=None, config=config)
        canonical = build_cluster_canonical(cluster_ir)
        validation = validate_cluster_expansion_semantics(canonical)

        assert validation.is_valid is False
        assert any("fuzzy matching" in err for err in validation.errors)


# ---------------------------------------------------------------------------
# 4. Scena Lowering
# ---------------------------------------------------------------------------


class TestX55B8ScenaLowering:
    def test_scena_expansions_surface_deterministic(self) -> None:
        expand = {
            "uses": _make_list([_make_string("alpha"), _make_string("beta")]),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))

        s1 = build_cluster_expansion_semantics(canonical)
        s2 = build_cluster_expansion_semantics(canonical)

        assert s1.scena_expansions == s2.scena_expansions
        assert s1.semantics_hash == s2.semantics_hash

    def test_scena_expansions_contains_ir_resolution(self) -> None:
        canonical = build_cluster_canonical(_make_cluster_ir())
        sem = build_cluster_expansion_semantics(canonical)

        assert "ir_resolution" in sem.scena_expansions
        assert "coordination" in sem.scena_expansions


# ---------------------------------------------------------------------------
# 5. Error Model
# ---------------------------------------------------------------------------


class TestX55B8ErrorModel:
    def test_unsorted_expansion_uses_produces_error(self) -> None:
        expand = {"uses": _make_list([_make_string("zeta"), _make_string("alpha")])}
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))
        validation = validate_cluster_expansion_semantics(canonical)

        assert validation.is_valid is False
        assert any("expansions.uses must be sorted" in err for err in validation.errors)

    def test_no_weaken_governance_safety_posture(self) -> None:
        governance = {"safety_posture": _make_string("cluster-strict")}
        expand = {
            "replace": _make_list(
                [
                    _make_map(
                        {
                            "target": _make_string("governance"),
                            "key": _make_string("safety_posture"),
                            "value": _make_string("cluster-balanced"),
                        }
                    )
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(governance=governance, expand=expand))
        validation = validate_cluster_expansion_semantics(canonical)

        assert validation.is_valid is False
        assert any("must not weaken governance safety posture" in err for err in validation.errors)

    def test_validation_failure_raises_on_build_canonical(self) -> None:
        expand = {
            "pipe": _make_list([_make_map({"stage": _make_string("forbidden_stage")})])
        }
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))

        with pytest.raises(ChordIRError, match="Cluster expansion semantics validation failed"):
            build_cluster_expansion_canonical(canonical)

    def test_errors_are_stable_across_runs(self) -> None:
        expand = {"uses": _make_list([_make_string("z"), _make_string("a")])}
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))

        v1 = validate_cluster_expansion_semantics(canonical)
        v2 = validate_cluster_expansion_semantics(canonical)

        assert v1.errors == v2.errors


# ---------------------------------------------------------------------------
# 6. Backward Compatibility
# ---------------------------------------------------------------------------


class TestX55B8BackwardCompatibility:
    def test_cluster_without_expand_metadata_is_valid(self) -> None:
        canonical = build_cluster_canonical(_make_cluster_ir(expand=None))
        validation = validate_cluster_expansion_semantics(canonical)
        exp = build_cluster_expansion_canonical(canonical)

        assert validation.is_valid is True
        assert exp.pipe_expansions == ()
        assert exp.replacement_expansions == ()

    def test_existing_cluster_scheduling_semantics_unaffected(self) -> None:
        from chorais.runtime import build_cluster_scheduling_semantics

        schedule = {"edges": _make_list([_make_string("alice->bob")])}
        canonical = build_cluster_canonical(
            _make_cluster_ir(schedule=schedule, persona_members=["alice", "bob"])
        )

        sched = build_cluster_scheduling_semantics(canonical)
        exp = build_cluster_expansion_semantics(canonical)

        assert sched.scheduling_canonical.execution_plan == ("alice", "bob")
        assert exp.enforcement.get("deterministic") is True

    def test_enforcement_surface_keys_present(self) -> None:
        canonical = build_cluster_canonical(_make_cluster_ir())
        sem = build_cluster_expansion_semantics(canonical)

        assert "ir_resolution" in sem.enforcement
        assert "runtime_plan" in sem.enforcement
        assert sem.enforcement.get("no_ir_mutation") is True


# ---------------------------------------------------------------------------
# 7. Metadata Abuse Detection
# ---------------------------------------------------------------------------


class TestX55B8MetadataAbuseDetection:
    def test_permissive_regex_count_generates_dc_ticket(self) -> None:
        regex_rules = [
            _make_map(
                {
                    "target": _make_string("metadata"),
                    "match": _make_string(f"pattern_{i}"),
                    "replace": _make_string(f"replace_{i}"),
                    "flags": _make_string(""),
                }
            )
            for i in range(6)
        ]
        expand = {"regex": _make_list(regex_rules)}
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))
        sem = build_cluster_expansion_semantics(canonical)

        assert len(sem.concerns) > 0
        assert "DC-DRAFT Cluster Expansion Metadata Permissiveness" in sem.dc_ticket_draft

    def test_permissive_uses_length_generates_dc_ticket(self) -> None:
        uses = [_make_string(f"use_{i}") for i in range(9)]
        expand = {"uses": _make_list(sorted(uses, key=lambda x: x.value))}
        canonical = build_cluster_canonical(_make_cluster_ir(expand=expand))
        sem = build_cluster_expansion_semantics(canonical)

        assert len(sem.concerns) > 0
        assert "DC-DRAFT Cluster Expansion Metadata Permissiveness" in sem.dc_ticket_draft

    def test_no_concerns_means_no_dc_ticket(self) -> None:
        canonical = build_cluster_canonical(_make_cluster_ir())
        sem = build_cluster_expansion_semantics(canonical)

        assert sem.concerns == ()
        assert sem.dc_ticket_draft == ""
