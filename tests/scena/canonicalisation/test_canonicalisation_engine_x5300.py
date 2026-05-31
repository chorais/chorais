"""Architecture tests for X.5.3.0 — Canonicalisation Engine."""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from chorais.scena.canonical import CanonicalScena, CanonicalStage, CanonicalTransition
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.engine import (
    CanonicalisationEngine,
    default_engine,
)
from chorais.scena.canonicalisation.errors import (
    CanonicalisationError,
    CanonicalisationOrderingError,
    CanonicalisationSchemaError,
    has_explicit_severity_policy,
    resolve_severity,
)
from chorais.scena.expansion.model import (
    ExpandedMetadata,
    ExpandedScena,
    ExpandedStage,
    ExpandedTransition,
    ExpansionOrigin,
)


# ---------------------------------------------------------------------------
# Test fixtures
# ---------------------------------------------------------------------------

def _expanded_fixture() -> ExpandedScena:
    """Minimal two-stage expanded fixture for architecture tests."""
    return ExpandedScena(
        name="demo",
        version=None,
        stages=(
            ExpandedStage(
                name="extract",
                type="python",
                config={"entry": "run.py"},
                metadata=ExpandedMetadata(values={"team": "data"}),
                origin=ExpansionOrigin(ast_path="stages[0]", semantic_path="stages.extract"),
                index=0,
            ),
            ExpandedStage(
                name="load",
                type="sql",
                config={"dsn": "warehouse"},
                metadata=None,
                origin=ExpansionOrigin(ast_path="stages[1]", semantic_path="stages.load"),
                index=1,
            ),
        ),
        transitions=(
            ExpandedTransition(
                from_="extract",
                to="load",
                condition="ok",
                metadata=None,
                origin=ExpansionOrigin(ast_path="transitions[0]", semantic_path="transitions.extract->load"),
                index=0,
            ),
        ),
        metadata=ExpandedMetadata(values={"owner": "analytics"}),
    )


# ---------------------------------------------------------------------------
# 1. Error model tests
# ---------------------------------------------------------------------------

def test_canonicalisation_error_is_frozen() -> None:
    err = CanonicalisationError(code="SCENA_CANON_X", message="test error")
    assert err.code == "SCENA_CANON_X"
    assert err.severity == "error"
    with pytest.raises(FrozenInstanceError):
        err.code = "changed"  # type: ignore[misc]


def test_canonicalisation_error_requires_non_empty_code() -> None:
    with pytest.raises(ValueError, match="code"):
        CanonicalisationError(code="", message="msg")


def test_canonicalisation_error_requires_valid_severity() -> None:
    with pytest.raises(ValueError, match="severity"):
        CanonicalisationError(code="SCENA_CANON_X", message="msg", severity="critical")  # type: ignore[arg-type]


def test_canonicalisation_error_details_are_frozen() -> None:
    err = CanonicalisationError(code="SCENA_CANON_X", message="msg", details={"k": "v"})
    from types import MappingProxyType
    assert isinstance(err.details, MappingProxyType)


def test_ordering_error_and_schema_error_are_subtypes() -> None:
    ordering = CanonicalisationOrderingError(
        code="SCENA_CANON_ORDERING_STAGE", message="stage order non-deterministic"
    )
    schema = CanonicalisationSchemaError(
        code="SCENA_CANON_SCHEMA_FIELD", message="field missing"
    )
    assert isinstance(ordering, CanonicalisationError)
    assert isinstance(schema, CanonicalisationError)


def test_severity_policy_ordering_prefix() -> None:
    assert resolve_severity("SCENA_CANON_ORDERING_STAGE") == "error"


def test_severity_policy_schema_missing_prefix_is_warning() -> None:
    assert resolve_severity("SCENA_CANON_SCHEMA_MISSING_FIELD") == "warning"


def test_severity_policy_unmapped_code_falls_back_to_error() -> None:
    assert resolve_severity("UNKNOWN_CODE_XYZ") == "error"


def test_has_explicit_severity_policy_known_code() -> None:
    assert has_explicit_severity_policy("SCENA_CANON_ORDERING_TEST") is True


def test_has_explicit_severity_policy_unknown_code() -> None:
    assert has_explicit_severity_policy("TOTALLY_UNKNOWN_CODE") is False


# ---------------------------------------------------------------------------
# 2. Context seeding tests
# ---------------------------------------------------------------------------

def test_context_seeds_stage_index_from_expanded() -> None:
    expanded = _expanded_fixture()
    ctx = CanonicalisationContext(expanded=expanded)

    assert ctx.get_stage("extract") is not None
    assert ctx.get_stage("load") is not None
    assert ctx.get_stage("missing") is None


def test_context_seeds_transition_index_from_expanded() -> None:
    expanded = _expanded_fixture()
    ctx = CanonicalisationContext(expanded=expanded)

    assert ctx.get_transition("extract", "load") is not None
    assert ctx.get_transition("load", "extract") is None


def test_context_placeholder_stage_has_stage_prefix_id() -> None:
    expanded = _expanded_fixture()
    ctx = CanonicalisationContext(expanded=expanded)

    stage = ctx.get_stage("extract")
    assert stage is not None
    assert stage.id == "stage_extract"


def test_context_placeholder_stage_carries_type_and_config() -> None:
    expanded = _expanded_fixture()
    ctx = CanonicalisationContext(expanded=expanded)

    stage = ctx.get_stage("extract")
    assert stage is not None
    assert stage.type == "python"
    assert stage.config["entry"] == "run.py"


def test_context_set_stage_replaces_entry() -> None:
    expanded = _expanded_fixture()
    ctx = CanonicalisationContext(expanded=expanded)

    replacement = CanonicalStage(id="stage_extract_canonical", name="extract", type="python", config={}, index=0)
    ctx.set_stage(replacement)

    assert ctx.get_stage("extract") is replacement


def test_context_set_transition_replaces_entry() -> None:
    expanded = _expanded_fixture()
    ctx = CanonicalisationContext(expanded=expanded)

    replacement = CanonicalTransition(from_="extract", to="load", condition="always", index=0)
    ctx.set_transition(replacement)

    assert ctx.get_transition("extract", "load") is replacement


def test_context_add_error_accumulates() -> None:
    expanded = _expanded_fixture()
    ctx = CanonicalisationContext(expanded=expanded)

    err = CanonicalisationError(code="SCENA_CANON_X", message="test")
    ctx.add_error(err)
    assert ctx.errors[-1] is err


def test_context_add_trace_event_accumulates() -> None:
    expanded = _expanded_fixture()
    ctx = CanonicalisationContext(expanded=expanded)

    ctx.add_trace_event({"kind": "stage_normalised", "target": "stages.extract"})
    assert ctx.canon_trace[-1]["kind"] == "stage_normalised"


def test_context_version_seeded_from_expanded_version() -> None:
    from chorais.scena.validated import VersionAST
    expanded = ExpandedScena(
        name="versioned",
        version=VersionAST(raw="1.2.3", major=1, minor=2, patch=3),
    )
    ctx = CanonicalisationContext(expanded=expanded)
    assert ctx.canon_version is not None
    assert ctx.canon_version.major == 1
    assert ctx.canon_version.minor == 2
    assert ctx.canon_version.patch == 3


def test_context_version_none_when_expanded_has_no_version() -> None:
    expanded = ExpandedScena(name="unversioned", version=None)
    ctx = CanonicalisationContext(expanded=expanded)
    assert ctx.canon_version is None


# ---------------------------------------------------------------------------
# 3. Engine pass-ordering tests
# ---------------------------------------------------------------------------

def test_engine_runs_passes_in_declared_order() -> None:
    expanded = _expanded_fixture()
    seen: list[str] = []

    class RecordingPass:
        def __init__(self, name: str) -> None:
            self.name = name

        def run(self, ctx: CanonicalisationContext) -> None:
            seen.append(self.name)
            if self.name == "second":
                stage = ctx.get_stage("extract")
                assert stage is not None
                ctx.set_stage(
                    CanonicalStage(
                        id=stage.id,
                        name=stage.name,
                        type=stage.type,
                        config={"entry": "mutated.py"},
                        index=stage.index,
                    )
                )

    engine = CanonicalisationEngine(passes=[RecordingPass("first"), RecordingPass("second")])
    canon = engine.run(expanded=expanded)

    assert seen == ["first", "second"]
    stage_by_name = {s.name: s for s in canon.stages}
    assert stage_by_name["extract"].config["entry"] == "mutated.py"


def test_default_engine_has_seven_named_placeholder_passes() -> None:
    engine = default_engine()
    names = [p.name for p in engine.passes]
    assert names == [
        "stage_normalisation",
        "transition_normalisation",
        "metadata_normalisation",
        "trace_normalisation",
        "error_normalisation",
        "serialisation",
        "hashing",
    ]


def test_default_engine_placeholder_passes_are_noop_instances() -> None:
    """X.5.3.6 replaced hashing pass with real implementation.

    All canonicalisation pass slots are now concrete implementations.
    """
    from chorais.scena.canonicalisation.passes.error_normalisation import ErrorNormalisationPass
    from chorais.scena.canonicalisation.passes.hashing import HashingPass
    from chorais.scena.canonicalisation.passes.metadata_normalisation import MetadataNormalisationPass
    from chorais.scena.canonicalisation.passes.serialisation import SerialisationPass
    from chorais.scena.canonicalisation.passes.stage_normalisation import StageNormalisationPass
    from chorais.scena.canonicalisation.passes.trace_normalisation import TraceNormalisationPass
    from chorais.scena.canonicalisation.passes.transition_normalisation import TransitionNormalisationPass
    engine = default_engine()
    assert isinstance(engine.passes[0], StageNormalisationPass)
    assert isinstance(engine.passes[1], TransitionNormalisationPass)
    assert isinstance(engine.passes[2], MetadataNormalisationPass)
    assert isinstance(engine.passes[3], TraceNormalisationPass)
    assert isinstance(engine.passes[4], ErrorNormalisationPass)
    assert isinstance(engine.passes[5], SerialisationPass)
    assert isinstance(engine.passes[6], HashingPass)


# ---------------------------------------------------------------------------
# 4. Engine output shape tests
# ---------------------------------------------------------------------------

def test_engine_produces_canonical_scena_from_expanded() -> None:
    expanded = _expanded_fixture()
    engine = CanonicalisationEngine(passes=[])
    canon = engine.run(expanded=expanded)

    assert isinstance(canon, CanonicalScena)
    assert canon.name == "demo"


def test_engine_output_preserves_stage_names() -> None:
    expanded = _expanded_fixture()
    engine = CanonicalisationEngine(passes=[])
    canon = engine.run(expanded=expanded)

    names = {s.name for s in canon.stages}
    assert names == {"extract", "load"}


def test_engine_output_preserves_transitions() -> None:
    expanded = _expanded_fixture()
    engine = CanonicalisationEngine(passes=[])
    canon = engine.run(expanded=expanded)

    assert len(canon.transitions) == 1
    assert canon.transitions[0].from_ == "extract"
    assert canon.transitions[0].to == "load"


def test_engine_output_canonical_scena_is_immutable() -> None:
    expanded = _expanded_fixture()
    engine = CanonicalisationEngine(passes=[])
    canon = engine.run(expanded=expanded)

    with pytest.raises(FrozenInstanceError):
        canon.name = "changed"  # type: ignore[misc]


def test_engine_output_hash_empty_with_no_passes() -> None:
    """hash field remains empty string when engine runs without passes."""
    expanded = _expanded_fixture()
    engine = CanonicalisationEngine(passes=[])
    canon = engine.run(expanded=expanded)

    assert canon.hash == ""


def test_default_engine_populates_hash() -> None:
    """default engine must populate canonical hash via HashingPass."""
    expanded = _expanded_fixture()
    engine = default_engine()
    canon = engine.run(expanded=expanded)

    assert len(canon.hash) == 64
    assert all(c in "0123456789abcdef" for c in canon.hash)


def test_engine_output_errors_empty_before_normalisation_passes() -> None:
    """No errors should be emitted by architecture-only placeholder passes."""
    expanded = _expanded_fixture()
    engine = default_engine()
    canon = engine.run(expanded=expanded)

    assert canon.errors == ()


# ---------------------------------------------------------------------------
# 5. API entry point tests
# ---------------------------------------------------------------------------

def test_canonicalise_api_uses_default_engine(monkeypatch: pytest.MonkeyPatch) -> None:
    expanded = _expanded_fixture()
    sentinel = CanonicalScena(name="sentinel")

    class StubEngine:
        def run(self, expanded: ExpandedScena) -> CanonicalScena:
            _ = expanded
            return sentinel

    monkeypatch.setattr(
        "chorais.scena.canonicalisation.api.default_engine",
        lambda: StubEngine(),
    )

    result = canonicalise(expanded=expanded)
    assert result is sentinel


def test_canonicalise_returns_canonical_scena_type() -> None:
    expanded = _expanded_fixture()
    canon = canonicalise(expanded=expanded)
    assert isinstance(canon, CanonicalScena)
