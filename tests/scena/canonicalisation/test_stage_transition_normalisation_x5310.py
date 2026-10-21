"""Test suite for X.5.3.1 — Canonical Stage & Transition Normalisation."""

from __future__ import annotations

import pytest

from chorais.scena.canonical import (
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalScena,
    CanonicalStage,
    CanonicalTransition,
)
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.engine import (
    CanonicalisationEngine,
    default_engine,
)
from chorais.scena.canonicalisation.passes.stage_normalisation import (
    StageNormalisationPass,
    _flatten_origin,
    _stub_canonicalise_metadata,
)
from chorais.scena.canonicalisation.passes.transition_normalisation import (
    TRANSITION_KIND_TO_CANONICAL_TYPE,
    TransitionNormalisationPass,
)
from chorais.scena.errors import ScenaCanonicalisationError
from chorais.scena.expansion.model import (
    ExpandedMetadata,
    ExpandedScena,
    ExpandedStage,
    ExpandedTransition,
    ExpansionOrigin,
)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

def _stage(
    name: str,
    type_: str = "python",
    config: dict | None = None,
    metadata: ExpandedMetadata | None = None,
    origin: ExpansionOrigin | None = None,
    index: int = 0,
) -> ExpandedStage:
    return ExpandedStage(
        name=name,
        type=type_,
        config=config or {},
        metadata=metadata,
        origin=origin or ExpansionOrigin(
            ast_path=f"stages[{index}]",
            semantic_path=f"stages.{name}",
        ),
        index=index,
    )


def _transition(
    from_: str,
    to: str,
    condition: str | None = None,
    metadata: ExpandedMetadata | None = None,
    origin: ExpansionOrigin | None = None,
    source_order: int = 0,
) -> ExpandedTransition:
    return ExpandedTransition(
        from_=from_,
        to=to,
        condition=condition,
        metadata=metadata,
        origin=origin or ExpansionOrigin(
            ast_path=f"transitions",
            semantic_path=f"transitions.{from_}->{to}",
        ),
        source_order=source_order,
    )


def _expanded(
    name: str = "demo",
    stages: list[ExpandedStage] | None = None,
    transitions: list[ExpandedTransition] | None = None,
) -> ExpandedScena:
    return ExpandedScena(
        name=name,
        stages=tuple(stages or []),
        transitions=tuple(transitions or []),
    )


def _run_stage_pass(expanded: ExpandedScena) -> CanonicalisationContext:
    ctx = CanonicalisationContext(expanded=expanded)
    StageNormalisationPass().run(ctx)
    return ctx


def _run_transition_pass(expanded: ExpandedScena) -> CanonicalisationContext:
    ctx = CanonicalisationContext(expanded=expanded)
    StageNormalisationPass().run(ctx)
    TransitionNormalisationPass().run(ctx)
    return ctx


# ---------------------------------------------------------------------------
# 1. StageNormalisationPass — basic construction
# ---------------------------------------------------------------------------

class TestStageNormalisationPassConstruction:
    def test_pass_name_is_stage_normalisation(self) -> None:
        assert StageNormalisationPass.name == "stage_normalisation"

    def test_pass_produces_canonical_stage_objects(self) -> None:
        expanded = _expanded(stages=[_stage("extract")])
        ctx = _run_stage_pass(expanded)
        stage = ctx.get_stage("extract")
        assert isinstance(stage, CanonicalStage)

    def test_stage_id_is_stage_prefix_plus_name(self) -> None:
        expanded = _expanded(stages=[_stage("extract")])
        ctx = _run_stage_pass(expanded)
        stage = ctx.get_stage("extract")
        assert stage is not None
        assert stage.id == "stage_extract"

    def test_stage_name_is_preserved(self) -> None:
        expanded = _expanded(stages=[_stage("extract")])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("extract").name == "extract"  # type: ignore[union-attr]

    def test_stage_type_is_preserved(self) -> None:
        expanded = _expanded(stages=[_stage("extract", type_="sql")])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("extract").type == "sql"  # type: ignore[union-attr]

    def test_stage_config_is_carried_through(self) -> None:
        expanded = _expanded(stages=[_stage("load", config={"dsn": "warehouse", "timeout": 30})])
        ctx = _run_stage_pass(expanded)
        stage = ctx.get_stage("load")
        assert stage is not None
        assert dict(stage.config) == {"dsn": "warehouse", "timeout": 30}

    def test_stage_inputs_default_to_empty(self) -> None:
        expanded = _expanded(stages=[_stage("extract")])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("extract").inputs == ()  # type: ignore[union-attr]

    def test_stage_outputs_default_to_empty(self) -> None:
        expanded = _expanded(stages=[_stage("extract")])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("extract").outputs == ()  # type: ignore[union-attr]

    def test_all_expanded_stages_appear_in_context(self) -> None:
        expanded = _expanded(stages=[_stage("a"), _stage("b"), _stage("c")])
        ctx = _run_stage_pass(expanded)
        assert set(ctx.canon_stage_index.keys()) == {"a", "b", "c"}


# ---------------------------------------------------------------------------
# 2. StageNormalisationPass — ordering and index assignment
# ---------------------------------------------------------------------------

class TestStageNormalisationOrdering:
    def test_stages_sorted_by_canonical_id(self) -> None:
        """Input order zyx → canonical output abc."""
        expanded = _expanded(stages=[
            _stage("zebra", index=0),
            _stage("apple", index=1),
            _stage("mango", index=2),
        ])
        ctx = _run_stage_pass(expanded)
        # Internal dict keyed by name; check indices reflect sorted order
        assert ctx.get_stage("apple").index == 0  # type: ignore[union-attr]
        assert ctx.get_stage("mango").index == 1  # type: ignore[union-attr]
        assert ctx.get_stage("zebra").index == 2  # type: ignore[union-attr]

    def test_stage_indices_are_contiguous_and_zero_based(self) -> None:
        expanded = _expanded(stages=[_stage("c"), _stage("a"), _stage("b")])
        ctx = _run_stage_pass(expanded)
        indices = sorted(s.index for s in ctx.canon_stage_index.values())
        assert indices == [0, 1, 2]

    def test_stage_ordering_is_deterministic_regardless_of_input_order(self) -> None:
        names = ["load", "extract", "transform"]
        expanded_asc = _expanded(stages=[_stage(n) for n in sorted(names)])
        expanded_desc = _expanded(stages=[_stage(n) for n in sorted(names, reverse=True)])
        ctx_asc = _run_stage_pass(expanded_asc)
        ctx_desc = _run_stage_pass(expanded_desc)
        for name in names:
            assert ctx_asc.get_stage(name).index == ctx_desc.get_stage(name).index  # type: ignore[union-attr]

    def test_single_stage_has_index_zero(self) -> None:
        expanded = _expanded(stages=[_stage("only")])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("only").index == 0  # type: ignore[union-attr]

    def test_engine_ordered_stages_reflect_canonical_sort(self) -> None:
        """After full engine run, stages are returned in id-sorted order."""
        expanded = _expanded(stages=[_stage("z"), _stage("a"), _stage("m")])
        engine = CanonicalisationEngine(passes=[StageNormalisationPass()])
        canon = engine.run(expanded)
        ids = [s.id for s in canon.stages]
        assert ids == sorted(ids)


# ---------------------------------------------------------------------------
# 3. StageNormalisationPass — field normalisation
# ---------------------------------------------------------------------------

class TestStageNormalisationFieldNormalisation:
    def test_name_whitespace_is_stripped(self) -> None:
        expanded = ExpandedScena(
            name="demo",
            stages=(ExpandedStage(name="  extract  ", type="python"),),
        )
        ctx = _run_stage_pass(expanded)
        # Keyed by stripped name
        stage = ctx.get_stage("extract")
        assert stage is not None
        assert stage.name == "extract"

    def test_type_whitespace_is_stripped(self) -> None:
        expanded = ExpandedScena(
            name="demo",
            stages=(ExpandedStage(name="s1", type="  sql  "),),
        )
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("s1").type == "sql"  # type: ignore[union-attr]

    def test_config_keys_are_sorted(self) -> None:
        expanded = _expanded(stages=[
            _stage("s1", config={"z": 1, "a": 2, "m": 3})
        ])
        ctx = _run_stage_pass(expanded)
        keys = list(ctx.get_stage("s1").config.keys())  # type: ignore[union-attr]
        assert keys == sorted(keys)

    def test_non_canonical_fields_not_in_stage(self) -> None:
        """ExpandedStage.origin.overlays / expansions are not on CanonicalStage."""
        origin = ExpansionOrigin(
            ast_path="stages[0]",
            semantic_path="stages.s1",
            overlays=("overlay_x",),
        )
        expanded = _expanded(stages=[_stage("s1", origin=origin)])
        ctx = _run_stage_pass(expanded)
        stage = ctx.get_stage("s1")
        # CanonicalStage has no 'overlays' or 'expansions' attribute
        assert not hasattr(stage, "overlays")
        assert not hasattr(stage, "expansions")


# ---------------------------------------------------------------------------
# 4. StageNormalisationPass — origin flattening
# ---------------------------------------------------------------------------

class TestStageOriginFlattening:
    def test_ast_origin_when_no_overlay_or_expansion(self) -> None:
        origin = ExpansionOrigin(ast_path="stages[0]", semantic_path="stages.s1")
        expanded = _expanded(stages=[_stage("s1", origin=origin)])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("s1").origin.source_type == "ast"  # type: ignore[union-attr]

    def test_overlay_origin_when_overlay_applied(self) -> None:
        origin = ExpansionOrigin(
            semantic_path="stages.s1",
            overlays=("overlay_prod",),
        )
        expanded = _expanded(stages=[_stage("s1", origin=origin)])
        ctx = _run_stage_pass(expanded)
        canon_origin = ctx.get_stage("s1").origin  # type: ignore[union-attr]
        assert canon_origin.source_type == "overlay"
        assert canon_origin.source_name == "overlay_prod"

    def test_expansion_origin_takes_precedence_over_overlay(self) -> None:
        origin = ExpansionOrigin(
            semantic_path="stages.s1",
            overlays=("overlay_x",),
            expansions=("expansion_y",),
        )
        expanded = _expanded(stages=[_stage("s1", origin=origin)])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("s1").origin.source_type == "expansion"  # type: ignore[union-attr]

    def test_inheritance_origin_when_inherited_from(self) -> None:
        origin = ExpansionOrigin(
            semantic_path="stages.s1",
            inherited_from=("base_scena",),
        )
        expanded = _expanded(stages=[_stage("s1", origin=origin)])
        ctx = _run_stage_pass(expanded)
        canon_origin = ctx.get_stage("s1").origin  # type: ignore[union-attr]
        assert canon_origin.source_type == "inheritance"
        assert canon_origin.source_name == "base_scena"

    def test_most_recent_overlay_used_as_source_name(self) -> None:
        origin = ExpansionOrigin(
            overlays=("first_overlay", "second_overlay"),
        )
        expanded = _expanded(stages=[_stage("s1", origin=origin)])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("s1").origin.source_name == "second_overlay"  # type: ignore[union-attr]

    def test_origin_path_uses_semantic_path(self) -> None:
        origin = ExpansionOrigin(ast_path="stages[0]", semantic_path="stages.s1")
        expanded = _expanded(stages=[_stage("s1", origin=origin)])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("s1").origin.path == "stages.s1"  # type: ignore[union-attr]

    def test_origin_path_falls_back_to_ast_path(self) -> None:
        origin = ExpansionOrigin(ast_path="stages[0]")
        expanded = _expanded(stages=[_stage("s1", origin=origin)])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("s1").origin.path == "stages[0]"  # type: ignore[union-attr]

    def test_origin_path_falls_back_to_generated_path(self) -> None:
        origin = ExpansionOrigin()  # no paths at all
        expanded = _expanded(stages=[_stage("s1", origin=origin)])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("s1").origin.path == "stages.s1"  # type: ignore[union-attr]


# ---------------------------------------------------------------------------
# 5. StageNormalisationPass — metadata stub
# ---------------------------------------------------------------------------

class TestStageMetadataStub:
    def test_none_expanded_metadata_produces_none_canonical_metadata(self) -> None:
        expanded = _expanded(stages=[_stage("s1", metadata=None)])
        ctx = _run_stage_pass(expanded)
        assert ctx.get_stage("s1").metadata is None  # type: ignore[union-attr]

    def test_expanded_metadata_values_carried_through(self) -> None:
        meta = ExpandedMetadata(values={"team": "data", "env": "prod"})
        expanded = _expanded(stages=[_stage("s1", metadata=meta)])
        ctx = _run_stage_pass(expanded)
        stage = ctx.get_stage("s1")
        assert stage is not None
        assert stage.metadata is not None
        assert dict(stage.metadata.values) == {"team": "data", "env": "prod"}

    def test_expansion_origin_not_in_canonical_metadata(self) -> None:
        """ExpandedMetadata.origin must not appear in CanonicalMetadata."""
        meta = ExpandedMetadata(
            values={"k": "v"},
            origin=ExpansionOrigin(ast_path="metadata"),
        )
        expanded = _expanded(stages=[_stage("s1", metadata=meta)])
        ctx = _run_stage_pass(expanded)
        canon_meta = ctx.get_stage("s1").metadata  # type: ignore[union-attr]
        assert canon_meta is not None
        assert not hasattr(canon_meta, "origin")

    def test_stub_canonicalise_metadata_none(self) -> None:
        assert _stub_canonicalise_metadata(None) is None

    def test_stub_canonicalise_metadata_preserves_values(self) -> None:
        meta = ExpandedMetadata(values={"x": 1})
        result = _stub_canonicalise_metadata(meta)
        assert result is not None
        assert dict(result.values) == {"x": 1}


# ---------------------------------------------------------------------------
# 6. StageNormalisationPass — replaces seeded context placeholders
# ---------------------------------------------------------------------------

class TestStageNormalisationReplacesPlaceholders:
    def test_pass_replaces_seeded_stages_in_context(self) -> None:
        """StageNormalisationPass produces genuinely normalised (not just seeded) stages."""
        expanded = _expanded(stages=[_stage("b", index=0), _stage("a", index=1)])
        # Before pass: seeded in input order → b has index 0, a has index 1
        ctx = CanonicalisationContext(expanded=expanded)
        assert ctx.get_stage("b").index == 0  # type: ignore[union-attr]
        assert ctx.get_stage("a").index == 1  # type: ignore[union-attr]
        # After pass: alphabetical order → a has index 0, b has index 1
        StageNormalisationPass().run(ctx)
        assert ctx.get_stage("a").index == 0  # type: ignore[union-attr]
        assert ctx.get_stage("b").index == 1  # type: ignore[union-attr]

    def test_pass_clears_and_replaces_entire_index(self) -> None:
        """No stale seeded stages survive after the pass runs."""
        expanded = _expanded(stages=[_stage("x"), _stage("y")])
        ctx = CanonicalisationContext(expanded=expanded)
        # Manually add a stale entry that should be wiped
        ctx.canon_stage_index["stale"] = CanonicalStage(
            id="stage_stale", name="stale", type="python"
        )
        StageNormalisationPass().run(ctx)
        assert "stale" not in ctx.canon_stage_index
        assert set(ctx.canon_stage_index.keys()) == {"x", "y"}


# ---------------------------------------------------------------------------
# 7. TransitionNormalisationPass — basic construction
# ---------------------------------------------------------------------------

class TestTransitionNormalisationPassConstruction:
    def test_pass_name_is_transition_normalisation(self) -> None:
        assert TransitionNormalisationPass.name == "transition_normalisation"

    def test_pass_produces_canonical_transition_objects(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b")],
        )
        ctx = _run_transition_pass(expanded)
        trans = ctx.get_transition("a", "b")
        assert isinstance(trans, CanonicalTransition)

    def test_from_and_to_are_preserved(self) -> None:
        expanded = _expanded(
            stages=[_stage("extract"), _stage("load")],
            transitions=[_transition("extract", "load")],
        )
        ctx = _run_transition_pass(expanded)
        trans = ctx.get_transition("extract", "load")
        assert trans is not None
        assert trans.from_ == "extract"
        assert trans.to == "load"

    def test_type_defaults_to_default(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b")],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").type == "default"  # type: ignore[union-attr]

    def test_condition_is_preserved(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b", condition="x > 0")],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").condition == "x > 0"  # type: ignore[union-attr]

    def test_none_condition_is_preserved(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b", condition=None)],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").condition is None  # type: ignore[union-attr]

    def test_all_expanded_transitions_appear_in_context(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b"), _stage("c")],
            # a→c is conditional: a stage may carry at most one always-class
            # (always|default) outgoing edge (ADR-0094 §4.1).
            transitions=[
                _transition("a", "b"),
                _transition("b", "c"),
                _transition("a", "c", condition="route_c"),
            ],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b") is not None
        assert ctx.get_transition("b", "c") is not None
        assert ctx.get_transition("a", "c") is not None


# ---------------------------------------------------------------------------
# 8. TransitionNormalisationPass — ordering and index assignment
# ---------------------------------------------------------------------------

class TestTransitionNormalisationOrdering:
    def test_transitions_sorted_by_authored_order(self) -> None:
        """Authored (source_order, from_, to) is the ordering key (WU-2 §2.2/S8).

        Input order (b→c, a→c, a→b) — a→c is conditional to respect the
        single always-class edge rule (ADR-0094 §4.1).
        """
        expanded = _expanded(
            stages=[_stage("a"), _stage("b"), _stage("c")],
            transitions=[
                _transition("b", "c", source_order=0),
                _transition("a", "c", condition="alt", source_order=1),
                _transition("a", "b", source_order=2),
            ],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("b", "c").index == 0  # type: ignore[union-attr]
        assert ctx.get_transition("a", "c").index == 1  # type: ignore[union-attr]
        assert ctx.get_transition("a", "b").index == 2  # type: ignore[union-attr]

    def test_transition_indices_are_contiguous_and_zero_based(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b"), _stage("c")],
            transitions=[_transition("c", "a"), _transition("b", "c"), _transition("a", "b")],
        )
        ctx = _run_transition_pass(expanded)
        indices = sorted(t.index for t in ctx.canon_transition_index.values())
        assert indices == [0, 1, 2]

    def test_transition_ordering_is_deterministic_regardless_of_input_order(self) -> None:
        # a→b is conditional to respect the single always-class edge rule.
        edge_list = [("z", "y"), ("a", "z"), ("a", "b")]
        stages = [_stage(n) for n in {"z", "y", "a", "b"}]
        expanded_fwd = _expanded(
            stages=stages,
            transitions=[
                _transition(*e, condition="alt" if e == ("a", "b") else None)
                for e in edge_list
            ],
        )
        expanded_rev = _expanded(
            stages=stages,
            transitions=[
                _transition(*e, condition="alt" if e == ("a", "b") else None)
                for e in reversed(edge_list)
            ],
        )
        ctx_fwd = _run_transition_pass(expanded_fwd)
        ctx_rev = _run_transition_pass(expanded_rev)
        for from_, to in edge_list:
            assert ctx_fwd.get_transition(from_, to).index == ctx_rev.get_transition(from_, to).index  # type: ignore[union-attr]

    def test_single_transition_has_index_zero(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b")],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").index == 0  # type: ignore[union-attr]

    def test_engine_ordered_transitions_reflect_canonical_sort(self) -> None:
        # a→b is conditional to respect the single always-class edge rule.
        expanded = _expanded(
            stages=[_stage("a"), _stage("b"), _stage("c")],
            transitions=[
                _transition("c", "a", source_order=0),
                _transition("a", "c", source_order=1),
                _transition("a", "b", condition="alt", source_order=2),
            ],
        )
        engine = CanonicalisationEngine(passes=[StageNormalisationPass(), TransitionNormalisationPass()])
        canon = engine.run(expanded)
        pairs = [(t.from_, t.to) for t in canon.transitions]
        # Authored (source_order, from_, to) ordering — authored intent first.
        assert pairs == [("c", "a"), ("a", "c"), ("a", "b")]


# ---------------------------------------------------------------------------
# 9. TransitionNormalisationPass — field normalisation
# ---------------------------------------------------------------------------

class TestTransitionNormalisationFieldNormalisation:
    def test_from_whitespace_is_stripped(self) -> None:
        expanded = ExpandedScena(
            name="demo",
            stages=(ExpandedStage(name="a", type="python"), ExpandedStage(name="b", type="python")),
            transitions=(ExpandedTransition(from_="  a  ", to="b", condition=None),),
        )
        ctx = _run_transition_pass(expanded)
        # The key in the index after stripping is ("a", "b")
        trans = ctx.get_transition("a", "b")
        assert trans is not None
        assert trans.from_ == "a"

    def test_to_whitespace_is_stripped(self) -> None:
        expanded = ExpandedScena(
            name="demo",
            stages=(ExpandedStage(name="a", type="python"), ExpandedStage(name="b", type="python")),
            transitions=(ExpandedTransition(from_="a", to="  b  ", condition=None),),
        )
        ctx = _run_transition_pass(expanded)
        trans = ctx.get_transition("a", "b")
        assert trans is not None
        assert trans.to == "b"

    def test_non_canonical_expansion_fields_not_on_transition(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b", origin=ExpansionOrigin(overlays=("ov",)))],
        )
        ctx = _run_transition_pass(expanded)
        trans = ctx.get_transition("a", "b")
        assert trans is not None
        assert not hasattr(trans, "overlays")


# ---------------------------------------------------------------------------
# 10. TransitionNormalisationPass — origin flattening
# ---------------------------------------------------------------------------

class TestTransitionOriginFlattening:
    def test_ast_origin_when_no_overlay_or_expansion(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b", origin=ExpansionOrigin(semantic_path="transitions.a->b"))],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").origin.source_type == "ast"  # type: ignore[union-attr]

    def test_overlay_origin_when_overlay_applied(self) -> None:
        origin = ExpansionOrigin(overlays=("overlay_dev",), semantic_path="transitions.a->b")
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b", origin=origin)],
        )
        ctx = _run_transition_pass(expanded)
        trans_origin = ctx.get_transition("a", "b").origin  # type: ignore[union-attr]
        assert trans_origin.source_type == "overlay"
        assert trans_origin.source_name == "overlay_dev"

    def test_expansion_takes_precedence_in_transition(self) -> None:
        origin = ExpansionOrigin(
            overlays=("ov",),
            expansions=("exp_x",),
            semantic_path="transitions.a->b",
        )
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b", origin=origin)],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").origin.source_type == "expansion"  # type: ignore[union-attr]


# ---------------------------------------------------------------------------
# 11. _flatten_origin helper unit tests
# ---------------------------------------------------------------------------

class TestFlattenOriginHelper:
    def test_ast_when_empty_origin(self) -> None:
        result = _flatten_origin(ExpansionOrigin(), "s1", "stages")
        assert result.source_type == "ast"
        assert result.source_name is None
        assert result.path == "stages.s1"

    def test_overlay_source_type(self) -> None:
        result = _flatten_origin(
            ExpansionOrigin(overlays=("ov",), semantic_path="stages.s1"),
            "s1", "stages",
        )
        assert result.source_type == "overlay"
        assert result.source_name == "ov"

    def test_expansion_over_overlay(self) -> None:
        result = _flatten_origin(
            ExpansionOrigin(overlays=("ov",), expansions=("exp",)),
            "s1", "stages",
        )
        assert result.source_type == "expansion"

    def test_most_recent_expansion_is_source_name(self) -> None:
        result = _flatten_origin(
            ExpansionOrigin(expansions=("first", "last")),
            "s1", "stages",
        )
        assert result.source_name == "last"

    def test_semantic_path_over_ast_path(self) -> None:
        result = _flatten_origin(
            ExpansionOrigin(ast_path="ast_p", semantic_path="sem_p"),
            "s1", "stages",
        )
        assert result.path == "sem_p"

    def test_ast_path_when_no_semantic_path(self) -> None:
        result = _flatten_origin(
            ExpansionOrigin(ast_path="ast_p"),
            "s1", "stages",
        )
        assert result.path == "ast_p"


# ---------------------------------------------------------------------------
# 12. Integration — default_engine with real passes
# ---------------------------------------------------------------------------

class TestIntegrationDefaultEngine:
    def test_default_engine_has_stage_normalisation_pass(self) -> None:
        engine = default_engine()
        names = [p.name for p in engine.passes]
        assert "stage_normalisation" in names

    def test_default_engine_has_transition_normalisation_pass(self) -> None:
        engine = default_engine()
        names = [p.name for p in engine.passes]
        assert "transition_normalisation" in names

    def test_default_engine_stage_pass_is_not_noop(self) -> None:
        engine = default_engine()
        stage_pass = next(p for p in engine.passes if p.name == "stage_normalisation")
        assert isinstance(stage_pass, StageNormalisationPass)

    def test_default_engine_transition_pass_is_not_noop(self) -> None:
        engine = default_engine()
        trans_pass = next(p for p in engine.passes if p.name == "transition_normalisation")
        assert isinstance(trans_pass, TransitionNormalisationPass)

    def test_full_engine_produces_canonical_scena(self) -> None:
        expanded = _expanded(
            stages=[_stage("load"), _stage("extract")],
            transitions=[_transition("extract", "load", condition="ok")],
        )
        canon = default_engine().run(expanded)
        assert isinstance(canon, CanonicalScena)

    def test_full_engine_stages_in_canonical_order(self) -> None:
        expanded = _expanded(stages=[_stage("load"), _stage("extract"), _stage("transform")])
        canon = default_engine().run(expanded)
        ids = [s.id for s in canon.stages]
        assert ids == sorted(ids)

    def test_full_engine_transitions_in_canonical_order(self) -> None:
        # a→b is conditional to respect the single always-class edge rule.
        expanded = _expanded(
            stages=[_stage("a"), _stage("b"), _stage("c")],
            transitions=[
                _transition("c", "a", source_order=0),
                _transition("a", "c", source_order=1),
                _transition("a", "b", condition="alt", source_order=2),
            ],
        )
        canon = default_engine().run(expanded)
        keys = [(t.from_, t.to) for t in canon.transitions]
        # Authored (source_order, from_, to) ordering — authored intent first.
        assert keys == [("c", "a"), ("a", "c"), ("a", "b")]

    def test_full_engine_stage_count_matches_expanded(self) -> None:
        expanded = _expanded(stages=[_stage("x"), _stage("y"), _stage("z")])
        canon = default_engine().run(expanded)
        assert len(canon.stages) == 3

    def test_full_engine_transition_count_matches_expanded(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b"), _transition("b", "a")],
        )
        canon = default_engine().run(expanded)
        assert len(canon.transitions) == 2

    def test_canonicalise_api_produces_valid_canonical_scena(self) -> None:
        expanded = _expanded(
            stages=[_stage("load"), _stage("extract")],
            transitions=[_transition("extract", "load")],
        )
        canon = canonicalise(expanded)
        assert isinstance(canon, CanonicalScena)
        assert len(canon.stages) == 2
        assert len(canon.transitions) == 1


# ---------------------------------------------------------------------------
# 13. Determinism across runs
# ---------------------------------------------------------------------------

class TestDeterminism:
    def test_same_expanded_scena_produces_identical_stage_ids(self) -> None:
        expanded = _expanded(stages=[_stage("b"), _stage("a"), _stage("c")])
        canon1 = default_engine().run(expanded)
        canon2 = default_engine().run(expanded)
        assert [s.id for s in canon1.stages] == [s.id for s in canon2.stages]

    def test_same_expanded_scena_produces_identical_transition_ordering(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b"), _stage("c")],
            transitions=[_transition("c", "a"), _transition("a", "b")],
        )
        canon1 = default_engine().run(expanded)
        canon2 = default_engine().run(expanded)
        assert [(t.from_, t.to) for t in canon1.transitions] == [
            (t.from_, t.to) for t in canon2.transitions
        ]

    def test_shuffled_input_stages_produce_same_canonical_output(self) -> None:
        stages_fwd = [_stage("c"), _stage("a"), _stage("b")]
        stages_rev = list(reversed(stages_fwd))
        canon1 = default_engine().run(_expanded(stages=stages_fwd))
        canon2 = default_engine().run(_expanded(stages=stages_rev))
        assert [s.id for s in canon1.stages] == [s.id for s in canon2.stages]
        assert [s.index for s in canon1.stages] == [s.index for s in canon2.stages]

    def test_structure_hash_stable_after_normalisation(self) -> None:
        expanded = _expanded(
            stages=[_stage("b"), _stage("a")],
            transitions=[_transition("b", "a")],
        )
        canon = default_engine().run(expanded)
        assert canon.structure_hash() == canon.structure_hash()

    def test_ordering_hash_stable_after_normalisation(self) -> None:
        expanded = _expanded(stages=[_stage("x"), _stage("y")])
        canon = default_engine().run(expanded)
        assert canon.ordering_hash() == canon.ordering_hash()

    def test_canonicalised_scena_is_immutable(self) -> None:
        from dataclasses import FrozenInstanceError
        expanded = _expanded(stages=[_stage("s1")])
        canon = default_engine().run(expanded)
        with pytest.raises(FrozenInstanceError):
            canon.name = "changed"  # type: ignore[misc]


# ---------------------------------------------------------------------------
# 14. Schema compliance (AC6)
# ---------------------------------------------------------------------------

class TestSchemaCompliance:
    def test_canonical_stage_to_dict_has_all_required_fields(self) -> None:
        expanded = _expanded(stages=[_stage("s1", config={"k": "v"})])
        canon = default_engine().run(expanded)
        d = canon.stages[0].to_dict()
        required = {"id", "name", "type", "config", "metadata", "index", "origin", "inputs", "outputs"}
        assert required.issubset(d.keys())

    def test_canonical_transition_to_dict_has_all_required_fields(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b", condition="ok")],
        )
        canon = default_engine().run(expanded)
        d = canon.transitions[0].to_dict()
        required = {"from", "to", "type", "condition", "metadata", "index", "origin"}
        assert required.issubset(d.keys())

    def test_canonical_stage_origin_is_canonical_origin(self) -> None:
        expanded = _expanded(stages=[_stage("s1")])
        canon = default_engine().run(expanded)
        assert isinstance(canon.stages[0].origin, CanonicalOrigin)

    def test_canonical_transition_origin_is_canonical_origin(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b")],
        )
        canon = default_engine().run(expanded)
        assert isinstance(canon.transitions[0].origin, CanonicalOrigin)


# ---------------------------------------------------------------------------
# Transition-kind mapping (ADR-0094 §4.1 — applied once at L2) + enforcement
# ---------------------------------------------------------------------------


class TestTransitionKindMapping:
    def test_mapping_table_matches_contract(self) -> None:
        assert TRANSITION_KIND_TO_CANONICAL_TYPE == {
            "goto": "always",
            "when": "conditional",
            "on_error": "error",
            "default": "default",
            "never": "never",
        }

    def test_goto_maps_to_always(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[
                ExpandedTransition(
                    from_="a",
                    to="b",
                    condition=None,
                    kind="goto",
                    origin=ExpansionOrigin(ast_path="transitions"),
                )
            ],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").type == "always"  # type: ignore[union-attr]

    def test_when_maps_to_conditional(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[
                ExpandedTransition(
                    from_="a", to="b", condition="stage.a != None", kind="when"
                )
            ],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").type == "conditional"  # type: ignore[union-attr]

    def test_on_error_maps_to_error(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[
                ExpandedTransition(from_="a", to="b", condition=None, kind="on_error")
            ],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").type == "error"  # type: ignore[union-attr]

    def test_default_stays_default_at_canonical_layer(self) -> None:
        # M.2.1 layer ruling: kind-less/default edges retain the canonical
        # "default" type at L2; the executable predicate layer lowers to always.
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[_transition("a", "b")],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").type == "default"  # type: ignore[union-attr]

    def test_never_is_reserved_pass_through(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[
                ExpandedTransition(from_="a", to="b", condition=None, kind="never")
            ],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").type == "never"  # type: ignore[union-attr]


class TestTransitionCanonicalisationErrors:
    def test_when_without_condition_is_canonicalisation_error(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[
                ExpandedTransition(from_="a", to="b", condition=None, kind="when")
            ],
        )
        with pytest.raises(ScenaCanonicalisationError) as excinfo:
            _run_transition_pass(expanded)
        assert excinfo.value.code == "SCENA_CANON_TRANSITION_CONDITION_REQUIRED"

    def test_unknown_kind_is_canonicalisation_error(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b")],
            transitions=[
                ExpandedTransition(from_="a", to="b", condition=None, kind="maybe")
            ],
        )
        with pytest.raises(ScenaCanonicalisationError) as excinfo:
            _run_transition_pass(expanded)
        assert excinfo.value.code == "SCENA_CANON_TRANSITION_UNKNOWN_KIND"

    def test_two_always_class_edges_from_one_stage_is_error(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b"), _stage("c")],
            transitions=[_transition("a", "b"), _transition("a", "c")],
        )
        with pytest.raises(ScenaCanonicalisationError) as excinfo:
            _run_transition_pass(expanded)
        assert excinfo.value.code == "SCENA_CANON_TRANSITION_ALWAYS_CLASS_CONFLICT"

    def test_goto_and_default_from_one_stage_is_error(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b"), _stage("c")],
            transitions=[
                ExpandedTransition(from_="a", to="b", condition=None, kind="goto"),
                ExpandedTransition(from_="a", to="c", condition=None, kind="default"),
            ],
        )
        with pytest.raises(ScenaCanonicalisationError) as excinfo:
            _run_transition_pass(expanded)
        assert excinfo.value.code == "SCENA_CANON_TRANSITION_ALWAYS_CLASS_CONFLICT"

    def test_conditional_plus_single_default_is_legal(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b"), _stage("c")],
            transitions=[
                ExpandedTransition(from_="a", to="b", condition="x == 1", kind="when"),
                _transition("a", "c"),
            ],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").type == "conditional"  # type: ignore[union-attr]
        assert ctx.get_transition("a", "c").type == "default"  # type: ignore[union-attr]

    def test_error_edges_are_not_always_class(self) -> None:
        expanded = _expanded(
            stages=[_stage("a"), _stage("b"), _stage("c")],
            transitions=[
                ExpandedTransition(from_="a", to="b", condition=None, kind="on_error"),
                _transition("a", "c"),
            ],
        )
        ctx = _run_transition_pass(expanded)
        assert ctx.get_transition("a", "b").type == "error"  # type: ignore[union-attr]
        assert ctx.get_transition("a", "c").type == "default"  # type: ignore[union-attr]
