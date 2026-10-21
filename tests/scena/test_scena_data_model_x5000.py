"""Tests for X.5.0.0 scena semantic data model contracts."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError

from chord.ir.types import (
    DependencyIR,
    RegistryOverlayEffectiveIR,
    ResourcesEffectiveIR,
    RunChorusEffectiveIR,
    ScenaEffectiveIR,
    StringIR,
)
from chorais.scena.ast import OverlayAST, ScenaAST, VersionAST, ast_path, pretty_print
from chorais.scena.canonical import CanonicalScena
from chorais.scena.errors import (
    ScenaCompilationError,
    ScenaExpansionError,
    ScenaValidationError,
    ScenaVersionError,
)
from chorais.scena.expansion.model import (
    ExpandedMetadata,
    ExpandedScena,
    ExpandedStage,
    ExpandedTransition,
    ExpansionOrigin,
)
from chorais.scena.types import ScenaSemanticPipeline
from chorais.scena.validated import ValidatedScena
from chorais.scena.versioning import (
    CompatibilityRule,
    MigrationMetadata,
    ScenaVersion,
    is_version_compatible,
)


def _expanded_direct(validated: ValidatedScena) -> ExpandedScena:
    """Direct validated→expanded construction for data-model plumbing tests.

    S5/R2 (ECOS-A WU-5) removed the X.5.0.3 placeholder ExpandedScena model;
    the expansion engine applies full overlay/metadata semantics (covered by
    tests/scena/expansion), which this fixture's registry-shaped effective IR
    is not built to satisfy. These tests exercise model wiring, not expansion.
    """
    return ExpandedScena(
        name=validated.name,
        version=validated.version,
        stages=tuple(
            ExpandedStage(
                name=stage.name,
                type=stage.type,
                config=dict(stage.config),
                metadata=ExpandedMetadata(values=dict(stage.metadata.values))
                if stage.metadata
                else ExpandedMetadata(),
                origin=ExpansionOrigin(
                    ast_path=f"stages[{stage.index}]",
                    semantic_path=f"stages.{stage.name}",
                ),
                index=stage.index,
                source_order=stage.source_order,
            )
            for stage in validated.stages
        ),
        transitions=tuple(
            ExpandedTransition(
                from_=transition.from_,
                to=transition.to,
                condition=transition.condition,
                kind=transition.kind,
                metadata=ExpandedMetadata(values=dict(transition.metadata.values))
                if transition.metadata
                else ExpandedMetadata(),
                origin=ExpansionOrigin(
                    ast_path=f"transitions[{transition.index}]",
                    semantic_path=f"transitions.{transition.from_}->{transition.to}",
                ),
                index=transition.index,
                source_order=transition.source_order,
            )
            for transition in validated.transitions
        ),
    )


def _effective_scena() -> ScenaEffectiveIR:
    return ScenaEffectiveIR(
        name="semantic_demo",
        version="1.2.3",
        resources=ResourcesEffectiveIR(categories={}),
        registry=RegistryOverlayEffectiveIR(entries={"backend": StringIR("mock")}),
        run=RunChorusEffectiveIR(name="demo_chorus", version="1.0.0"),
        uses=[DependencyIR(dependency_type="expansion", name="base", version="1.0.0")],
        metadata={"owner": StringIR("x5")},
    )


class TestAstModel(unittest.TestCase):
    def test_ast_constructs_from_effective_ir(self) -> None:
        ast = ScenaAST.from_effective_ir(_effective_scena())
        self.assertEqual(ast.name, "semantic_demo")
        self.assertEqual(ast.version.raw, "1.2.3")
        self.assertEqual(len(ast.overlays), 1)
        self.assertEqual(ast.overlays[0].target, "backend")
        self.assertEqual(ast.metadata.values["owner"], "x5")

    def test_ast_is_immutable(self) -> None:
        ast = ScenaAST(name="demo", version=VersionAST.from_string("1.0.0"))
        with self.assertRaises(FrozenInstanceError):
            ast.name = "changed"  # type: ignore[misc]

    def test_ast_preserves_ordering(self) -> None:
        overlays = (
            OverlayAST(target="a", values={"v": 1}),
            OverlayAST(target="b", values={"v": 2}),
        )
        ast = ScenaAST(
            name="ordered",
            version=VersionAST.from_string("1.0.0"),
            overlays=overlays,
            source_order=("overlay:a", "overlay:b"),
        )
        self.assertEqual([overlay.target for overlay in ast.overlays], ["a", "b"])
        self.assertEqual(list(ast.source_order), ["overlay:a", "overlay:b"])


class TestValidatedModel(unittest.TestCase):
    def test_validated_structure_and_defaults(self) -> None:
        ast = ScenaAST.from_effective_ir(_effective_scena())
        validated = ValidatedScena.from_ast(ast)
        self.assertEqual(validated.name, ast.name)
        self.assertTrue(validated.is_valid)

    def test_validated_error_mapping(self) -> None:
        ast = ScenaAST.from_effective_ir(_effective_scena())
        err = ScenaValidationError(
            code="X5-VAL-001",
            message="missing field",
            ast_path=("scena", "stages", "0"),
            suggested_fix="Add required field",
            severity="error",
        )
        validated = ValidatedScena.from_ast(ast)
        validated = ValidatedScena(
            name=validated.name,
            version=validated.version,
            stages=validated.stages,
            transitions=validated.transitions,
            overlays=validated.overlays,
            expansions=validated.expansions,
            metadata=validated.metadata,
            errors=(err,),
        )
        self.assertFalse(validated.is_valid)
        self.assertEqual(validated.errors[0].code, "X5-VAL-001")


class TestExpandedModel(unittest.TestCase):
    def test_expanded_structure_and_metadata(self) -> None:
        # S5/R2 (ECOS-A WU-5): the X.5.0.3 placeholder model (and its
        # from_validated mapping) was merged away. The expansion engine applies
        # full overlay/metadata semantics (covered by tests/scena/expansion);
        # this data-model fixture uses a direct expanded construction.
        expanded = _expanded_direct(
            ValidatedScena.from_ast(ScenaAST.from_effective_ir(_effective_scena()))
        )
        self.assertEqual(expanded.name, "semantic_demo")
        self.assertFalse(expanded.has_errors)
        # The fixture's effective IR declares registry entries and a run chorus
        # but no stages (the retired placeholder test pinned its own synthetic
        # trace entry instead).
        self.assertEqual(len(expanded.stages), 0)


class TestCanonicalModel(unittest.TestCase):
    def test_canonical_ordering_is_deterministic(self) -> None:
        canonical_1 = CanonicalScena.from_expanded(
            _expanded_direct(
                ValidatedScena.from_ast(ScenaAST.from_effective_ir(_effective_scena()))
            )
        )
        canonical_2 = CanonicalScena.from_expanded(
            _expanded_direct(
                ValidatedScena.from_ast(ScenaAST.from_effective_ir(_effective_scena()))
            )
        )
        self.assertEqual(canonical_1.to_dict(), canonical_2.to_dict())

    def test_canonical_hashing(self) -> None:
        canonical = CanonicalScena.from_expanded(
            _expanded_direct(
                ValidatedScena.from_ast(ScenaAST.from_effective_ir(_effective_scena()))
            )
        )
        digest = canonical.structure_hash()
        self.assertEqual(len(digest), 64)
        self.assertEqual(digest, canonical.structure_hash())


class TestErrorModel(unittest.TestCase):
    def test_error_codes_and_paths(self) -> None:
        err = ScenaExpansionError(
            code="X5-EXP-001",
            message="cycle detected",
            ast_path=("scena", "expansions", "base"),
            suggested_fix="Remove cycle",
            severity="error",
        )
        payload = err.to_dict()
        self.assertEqual(payload["code"], "X5-EXP-001")
        self.assertEqual(payload["ast_path"], ["scena", "expansions", "base"])
        self.assertEqual(payload["suggested_fix"], "Remove cycle")

    def test_error_variants_construct(self) -> None:
        compile_err = ScenaCompilationError(
            code="X5-CMP-001",
            message="compile failure",
            ast_path=("scena",),
            suggested_fix="Fix config",
            severity="error",
        )
        version_err = ScenaVersionError(
            code="X5-VER-001",
            message="unsupported version",
            ast_path=("scena", "version"),
            suggested_fix="Upgrade scena",
            severity="warning",
        )
        self.assertEqual(compile_err.code, "X5-CMP-001")
        self.assertEqual(version_err.severity, "warning")


class TestVersioningModel(unittest.TestCase):
    def test_version_compatibility(self) -> None:
        version = ScenaVersion.parse("1.2.0")
        rule = CompatibilityRule(
            min_supported=ScenaVersion.parse("1.0.0"),
            max_supported=ScenaVersion.parse("1.9.0"),
        )
        self.assertTrue(is_version_compatible(version, rule))

    def test_migration_metadata(self) -> None:
        migration = MigrationMetadata(
            from_version=ScenaVersion.parse("1.0.0"),
            to_version=ScenaVersion.parse("2.0.0"),
            migration_id="x5-major-upgrade",
            notes="Split stage metadata",
            automated=True,
        )
        self.assertEqual(str(migration.from_version), "1.0.0")
        self.assertEqual(str(migration.to_version), "2.0.0")
        self.assertTrue(migration.automated)


class TestPipelineType(unittest.TestCase):
    def test_pipeline_type_ordering_and_typing(self) -> None:
        ast = ScenaAST.from_effective_ir(_effective_scena())
        validated = ValidatedScena.from_ast(ast)
        expanded = _expanded_direct(validated)
        canonical = CanonicalScena.from_expanded(expanded)

        class _CompiledStageStandIn:
            """Stand-in for the executable-plan leg (L1 plan family retired)."""

            name = "semantic_demo"

        pipeline = ScenaSemanticPipeline(
            ast=ast,
            validated=validated,
            expanded=expanded,
            canonical=canonical,
            compiled=_CompiledStageStandIn(),
        )
        self.assertEqual(pipeline.ast.name, "semantic_demo")
        self.assertEqual(pipeline.validated.name, "semantic_demo")
        self.assertEqual(pipeline.expanded.name, "semantic_demo")
        self.assertEqual(pipeline.canonical.name, "semantic_demo")
        self.assertEqual(pipeline.compiled.name, "semantic_demo")


if __name__ == "__main__":
    unittest.main()
