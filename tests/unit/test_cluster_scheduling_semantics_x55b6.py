"""
X.5.5.B.6 — Cluster Scheduling Semantics

Tests for cluster scheduling metadata interpretation, canonicalisation, deterministic
execution planning, gating, concurrency, and DC concern drafting.
"""

import pytest

from chord.errors import ChordIRError
from chord.ir.types import ClusterIR, ListIR, MapIR, StringIR, ValueIR
from chorais.runtime import (
    build_cluster_canonical,
    build_cluster_scheduling_canonical,
    build_cluster_scheduling_semantics,
    validate_cluster_scheduling_semantics,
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


class TestX55B6SchedulingCanonicalisation:
    def test_scheduling_canonical_stable_across_runs(self) -> None:
        schedule = {
            "profile": _make_string("default_sched"),
            "edges": _make_list([_make_string("alice->bob"), _make_string("bob->carol")]),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))

        s1 = build_cluster_scheduling_canonical(canonical)
        s2 = build_cluster_scheduling_canonical(canonical)

        assert s1.schedule_hash == s2.schedule_hash
        assert s1.execution_plan == s2.execution_plan

    def test_execution_plan_is_deterministic(self) -> None:
        schedule = {
            "edges": _make_list([_make_string("carol->alice"), _make_string("alice->bob")]),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        sched = build_cluster_scheduling_canonical(canonical)

        assert sched.execution_plan == ("carol", "alice", "bob")

    def test_scheduling_hash_changes_with_ordering(self) -> None:
        s1 = {"edges": _make_list([_make_string("alice->bob")])}
        s2 = {"edges": _make_list([_make_string("bob->alice")])}

        c1 = build_cluster_canonical(_make_cluster_ir(schedule=s1))
        c2 = build_cluster_canonical(_make_cluster_ir(schedule=s2))

        h1 = build_cluster_scheduling_canonical(c1).schedule_hash
        h2 = build_cluster_scheduling_canonical(c2).schedule_hash

        assert h1 != h2


class TestX55B6Ordering:
    def test_declared_ordering_respected(self) -> None:
        schedule = {
            "edges": _make_list([_make_string("alice->carol"), _make_string("bob->carol")]),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        semantics = build_cluster_scheduling_semantics(canonical)

        plan = semantics.scheduling_canonical.execution_plan
        assert plan.index("alice") < plan.index("carol")
        assert plan.index("bob") < plan.index("carol")

    def test_conflicting_ordering_produces_error(self) -> None:
        schedule = {
            "edges": _make_list([_make_string("alice->bob"), _make_string("bob->alice")]),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        validation = validate_cluster_scheduling_semantics(canonical)

        assert validation.is_valid is False
        assert any("conflicting ordering constraints" in err for err in validation.errors)

        with pytest.raises(ChordIRError, match="Cluster scheduling semantics validation failed"):
            build_cluster_scheduling_canonical(canonical)

    def test_unknown_ordering_reference_produces_error(self) -> None:
        schedule = {
            "edges": _make_list([_make_string("alice->zoe")]),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        validation = validate_cluster_scheduling_semantics(canonical)

        assert validation.is_valid is False
        assert any("unknown persona 'zoe'" in err for err in validation.errors)

    def test_cycle_disallowed_by_default(self) -> None:
        schedule = {
            "edges": _make_list([_make_string("alice->bob"), _make_string("bob->alice")]),
            "allow_cycles": _make_string("false"),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        validation = validate_cluster_scheduling_semantics(canonical)

        assert validation.is_valid is False
        assert any("allow_cycles is false" in err for err in validation.errors)

    def test_cycle_allowed_when_explicit(self) -> None:
        schedule = {
            "edges": _make_list([_make_string("alice->bob"), _make_string("bob->alice")]),
            "allow_cycles": _make_string("true"),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        validation = validate_cluster_scheduling_semantics(canonical)

        assert any("conflicting ordering constraints" in err for err in validation.errors)


class TestX55B6Gating:
    def test_gating_deterministic(self) -> None:
        schedule = {
            "gating": _make_list(
                [
                    _make_map(
                        {
                            "source": _make_string("alice"),
                            "target": _make_string("bob"),
                            "condition": _make_string("on_success"),
                        }
                    )
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))

        s1 = build_cluster_scheduling_canonical(canonical)
        s2 = build_cluster_scheduling_canonical(canonical)

        assert s1.gating_rules == s2.gating_rules

    def test_invalid_gating_reference_produces_error(self) -> None:
        schedule = {
            "gating": _make_list(
                [
                    _make_map(
                        {
                            "source": _make_string("alice"),
                            "target": _make_string("zoe"),
                            "condition": _make_string("on_success"),
                        }
                    )
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        validation = validate_cluster_scheduling_semantics(canonical)

        assert validation.is_valid is False
        assert any("unknown target persona" in err for err in validation.errors)

    def test_invalid_gating_condition_produces_error(self) -> None:
        schedule = {
            "gating": _make_list(
                [
                    _make_map(
                        {
                            "source": _make_string("alice"),
                            "target": _make_string("bob"),
                            "condition": _make_string("nondeterministic_magic"),
                        }
                    )
                ]
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        validation = validate_cluster_scheduling_semantics(canonical)

        assert validation.is_valid is False
        assert any("unsupported gating condition" in err for err in validation.errors)


class TestX55B6Concurrency:
    def test_concurrency_groups_normalised(self) -> None:
        schedule = {
            "concurrency": _make_map(
                {
                    "groups": _make_list(
                        [
                            _make_list([_make_string("bob"), _make_string("alice")]),
                            _make_list([_make_string("carol")]),
                        ]
                    ),
                    "max_parallel": _make_string("2"),
                }
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        sched = build_cluster_scheduling_canonical(canonical)

        assert sched.max_parallel == 2
        assert ("alice", "bob") in sched.concurrency_groups

    def test_concurrency_conflict_with_ordering_produces_error(self) -> None:
        schedule = {
            "edges": _make_list([_make_string("alice->bob")]),
            "concurrency": _make_map(
                {
                    "groups": _make_list([_make_list([_make_string("alice"), _make_string("bob")])]),
                    "max_parallel": _make_string("2"),
                }
            ),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        validation = validate_cluster_scheduling_semantics(canonical)

        assert validation.is_valid is False
        assert any("concurrency group conflicts with ordering" in err for err in validation.errors)

    def test_unknown_member_in_concurrency_group_produces_error(self) -> None:
        schedule = {
            "concurrency": _make_map(
                {
                    "groups": _make_list([_make_list([_make_string("alice"), _make_string("zoe")])]),
                    "max_parallel": _make_string("2"),
                }
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        validation = validate_cluster_scheduling_semantics(canonical)

        assert validation.is_valid is False
        assert any("concurrency group references unknown persona 'zoe'" in err for err in validation.errors)

    def test_governance_sequential_only_conflicts_with_concurrency(self) -> None:
        governance = {"sequential_only": _make_string("true")}
        schedule = {
            "concurrency": _make_map(
                {
                    "groups": _make_list([_make_list([_make_string("alice"), _make_string("bob")])]),
                    "max_parallel": _make_string("2"),
                }
            )
        }
        canonical = build_cluster_canonical(_make_cluster_ir(governance=governance, schedule=schedule))
        validation = validate_cluster_scheduling_semantics(canonical)

        assert validation.is_valid is False
        assert any("conflicts with governance sequential_only" in err for err in validation.errors)


class TestX55B6RegistryAndScena:
    def test_scheduling_registry_resolution(self) -> None:
        schedule = {"profile": _make_string("sched_known")}
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))

        validation_ok = validate_cluster_scheduling_semantics(
            canonical,
            registries={"scheduling": {"sched_known": {"id": "sched_known"}}},
        )
        validation_bad = validate_cluster_scheduling_semantics(
            canonical,
            registries={"scheduling": {"other": {"id": "other"}}},
        )

        assert validation_ok.is_valid is True
        assert validation_bad.is_valid is False

    def test_scena_schedule_surface_deterministic(self) -> None:
        schedule = {
            "profile": _make_string("sched_a"),
            "edges": _make_list([_make_string("alice->bob")]),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        s1 = build_cluster_scheduling_semantics(canonical)
        s2 = build_cluster_scheduling_semantics(canonical)

        assert s1.scena_schedule == s2.scena_schedule
        assert s1.scena_schedule.get("nodes") is not None
        assert s1.scena_schedule.get("edges") is not None


class TestX55B6ErrorModel:
    def test_scheduling_conflict_with_behavioural_constraints(self) -> None:
        schedule = {
            "concurrency": _make_map({"max_parallel": _make_string("3")}),
        }
        meta = {
            "behavioural": _make_map({"reasoning_mode": _make_string("sequential")}),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule, meta=meta))
        validation = validate_cluster_scheduling_semantics(canonical)

        assert validation.is_valid is False
        assert any("reasoning_mode 'sequential'" in err for err in validation.errors)

    def test_unsorted_expansion_uses_produces_error(self) -> None:
        schedule = {"profile": _make_string("sched_a")}
        expand = {"uses": _make_list([_make_string("zeta"), _make_string("alpha")])}
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule, expand=expand))
        validation = validate_cluster_scheduling_semantics(canonical)

        assert validation.is_valid is False
        assert any("expansions.uses must be sorted" in err for err in validation.errors)


class TestX55B6MetadataAbuseDetection:
    def test_permissive_scheduling_metadata_generates_dc_ticket(self) -> None:
        schedule = {
            "allow_cycles": _make_string("true"),
            "concurrency": _make_map({"max_parallel": _make_string("8")}),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule))
        semantics = build_cluster_scheduling_semantics(canonical)

        assert len(semantics.concerns) > 0
        assert "DC-DRAFT Cluster Scheduling Metadata Permissiveness" in semantics.dc_ticket_draft


class TestX55B6BackwardCompatibility:
    def test_cluster_without_schedule_metadata_is_valid(self) -> None:
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=None, persona_members=["alice", "bob"]))
        validation = validate_cluster_scheduling_semantics(canonical)
        sched = build_cluster_scheduling_canonical(canonical)

        assert validation.is_valid is True
        assert sched.execution_plan == ("alice", "bob")

    def test_existing_cluster_runtime_contract_compatible(self) -> None:
        schedule = {
            "edges": _make_list([_make_string("alice->bob")]),
        }
        canonical = build_cluster_canonical(_make_cluster_ir(schedule=schedule, persona_members=["alice", "bob"]))
        semantics = build_cluster_scheduling_semantics(canonical)

        assert semantics.enforcement.get("local_concurrency_only") is True
        assert semantics.scheduling_canonical.execution_plan == ("alice", "bob")
