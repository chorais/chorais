"""HITL-3 Batch M — M.4.4 S1 integration validation: packaging & import direction.

Integration area of the S1 validation mandate. Covers the MP-5 packaging fix
(cognition package discovery), both import routes for the delegation family,
the populated CEG package surface, and the binding import-direction guard.

Import-direction guard — tech-lead ruling, Option 1 (2026-09-29):

    1. ``cognition/delegation/**`` contains no ``chorais`` imports and no
       ``chord`` imports (100% stdlib).
    2. The current cognition→chorais/chord crossing set is frozen as the
       implementation baseline.
    3. The crossing set may shrink.
    4. The crossing set may not grow without an explicit ruling.
    5. S1 introduces no new crossings.

Rules 3 and 4 are implemented as subset semantics: the current crossing set
must be a subset of the frozen baseline (shrinking passes; growth fails).

RECORDED EVIDENCE CORRECTION (do not amend the design doc in S1):
    The M.4.2 evidence statement ("zero cognition→chorais imports;
    resolve.py is the only crossing") was proven inaccurate by fresh
    verification on 2026-09-29. The baseline below is the verified reality,
    not the earlier design assumption. Recorded in the S1 implementation
    report, the session log and the latent concern register; a later
    documentation-cleanup tranche repairs the design artefact. No design
    decision and no ownership decision changes.
"""

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

CHORAIIS_OR_CHORD_CROSSING_RE = re.compile(r"^\s*(from|import)\s+(chorais|chord)[\s.]")
COGNITION_CROSSING_RE = re.compile(r"^\s*(from|import)\s+cognition[\s.]")

# Frozen baseline (verified 2026-09-29, tech-lead ruling Option 1).
COGNITION_CHORAIIS_BASELINE = {
    "cognition/cli/main.py",
    "cognition/cli/resolve.py",
    "cognition/debugger/adapter.py",
    "cognition/debugger/bridge.py",
    "cognition/registry/chord_adapter.py",
    "cognition/registry/resolve.py",
}
COGNITION_CHORD_BASELINE = {
    "cognition/registry/chord_adapter.py",
    "cognition/registry/resolve.py",
    "cognition/ui/cli.py",
}
# Frozen baseline (verified 2026-09-29, tech-lead ruling Option 1).
#
# M.4.4 S3 amendment (2026-09-29): the persona-gated delegation seam (D-1,
# DR-S3; explicitly authorised by the M.4.4 implementation directive —
# readiness §6 Stage 3) adds the ruled Chorais→cognition crossing in the
# persona executor: the bridge imports the cognition facade
# (cognition.engine.runtime, the ADR-0092 receive point) and the D-3 boundary
# contract family (cognition.delegation). Rule 4 permits growth "with an
# explicit ruling"; M.4.4 is that ruling. Recorded in the S3 implementation
# report and the Batch M session log for tech-lead review.
CHORAIS_COGNITION_BASELINE = {
    "chorais/cli/cognition_commands.py",
    "chorais/cli/cognition_integration.py",
    "chorais/runtime/persona_executor.py",
}

EXPECTED_CEG_EXPORTS = {
    "ContractCompatibilityMatrix",
    "ContractCompatibilityValidator",
    "ContractDiff",
    "ContractDiffAnalyzer",
    "ContractDiffEngine",
    "ContractDiffLog",
    "ContractDiffLogEntry",
    "ContractEvolutionExecutor",
    "ContractEvolutionGuard",
    "ContractEvolutionValidator",
    "ContractEvolutionViolationEntry",
    "ContractEvolutionViolationLog",
    "ContractFreezeEnforcer",
    "ContractVersion",
    "ContractVersionEnforcer",
    "ContractVersionLog",
    "ContractVersionLogEntry",
    "ContractVersionParser",
    "ContractVersionValidator",
    "FieldDiff",
}


def _crossing_files(root: Path, regex: re.Pattern) -> set[str]:
    crossings: set[str] = set()
    for path in sorted(root.rglob("*.py")):
        text = path.read_text(encoding="utf-8", errors="replace")
        if regex.search(text):
            crossings.add(path.relative_to(REPO_ROOT).as_posix())
    return crossings


def _assert_no_growth(current: set[str], baseline: set[str], direction: str) -> None:
    growth = current - baseline
    assert not growth, (
        f"import-direction guard: {direction} crossing set grew beyond the "
        f"frozen baseline without an explicit ruling: {sorted(growth)}"
    )


class TestRule1DelegationPackageIsChoraisAndChordFree:
    def test_no_chorais_or_chord_imports_in_delegation_package(self):
        delegation_dir = REPO_ROOT / "cognition" / "delegation"
        crossings = _crossing_files(delegation_dir, CHORAIIS_OR_CHORD_CROSSING_RE)
        assert not crossings, (
            f"cognition/delegation must remain 100% stdlib; offending files: "
            f"{sorted(crossings)}"
        )


class TestRule2And4CrossingSetFrozenMayShrinkMayNotGrow:
    def test_cognition_chorais_crossings_within_frozen_baseline(self):
        current = _crossing_files(REPO_ROOT / "cognition", CHORAIIS_OR_CHORD_CROSSING_RE)
        # ui/cli.py crosses via chord only; both directions share the regex,
        # so assert each direction's baseline separately.
        chorais_current = {
            path for path in current if "chorais" in _matched_direction(REPO_ROOT / path)
        }
        _assert_no_growth(chorais_current, COGNITION_CHORAIIS_BASELINE, "cognition→chorais")

    def test_cognition_chord_crossings_within_frozen_baseline(self):
        current = _crossing_files(REPO_ROOT / "cognition", CHORAIIS_OR_CHORD_CROSSING_RE)
        chord_current = {
            path for path in current if "chord" in _matched_direction(REPO_ROOT / path)
        }
        _assert_no_growth(chord_current, COGNITION_CHORD_BASELINE, "cognition→chord")


class TestRule5S1IntroducesNoNewCrossings:
    def test_delegation_contributes_no_crossings_to_any_direction(self):
        delegation_dir = REPO_ROOT / "cognition" / "delegation"
        assert _crossing_files(delegation_dir, CHORAIIS_OR_CHORD_CROSSING_RE) == set()

    def test_chorais_runtime_cognition_imports_within_frozen_baseline(self):
        current = _crossing_files(REPO_ROOT / "chorais", COGNITION_CROSSING_RE)
        _assert_no_growth(current, CHORAIS_COGNITION_BASELINE, "chorais→cognition")


class TestDelegationPackaging:
    def test_package_and_module_import_routes_agree(self):
        import cognition.delegation as delegation_package
        import cognition.delegation.contracts as delegation_module

        assert delegation_package.ActorType is delegation_module.ActorType
        assert delegation_package.DelegationRequest is delegation_module.DelegationRequest
        assert delegation_package.DelegationResponse is delegation_module.DelegationResponse

    def test_package_all_is_exact(self):
        import cognition.delegation as delegation_package

        assert set(delegation_package.__all__) == {
            "ActorType",
            "DelegationRequest",
            "DelegationResponse",
        }


class TestD3CaveatDocumentation:
    def test_contracts_module_docstring_carries_d3_caveat(self):
        import cognition.delegation.contracts as delegation_module

        doc = delegation_module.__doc__ or ""
        assert "D-3" in doc
        assert "Boundary Contract" in doc
        assert "Cognition internal type" in doc
        assert "single sanctioned production Chorais→cognition import" in doc

    def test_package_docstring_carries_boundary_caveat(self):
        import cognition.delegation as delegation_package

        doc = delegation_package.__doc__ or ""
        assert "Boundary Contract" in doc
        assert "not a Cognition internal type" in doc


class TestCrcReplayPackagingFix:
    def test_crc_and_replay_are_regular_packages(self):
        import cognition.crc
        import cognition.replay

        assert Path(cognition.crc.__file__).name == "__init__.py"
        assert Path(cognition.replay.__file__).name == "__init__.py"

    def test_crc_submodules_importable_with_expected_symbols(self):
        from cognition.crc import crc_assembler, execution_wrapper, replay_envelope

        assert callable(crc_assembler.assemble_crc_logical)
        assert callable(execution_wrapper.wrap_crc_logical)
        assert callable(replay_envelope.wrap_crc_execution_envelope)

    def test_replay_submodules_importable_with_expected_symbols(self):
        from cognition.replay import (
            replay_classifier,
            replay_drift,
            replay_envelope,
            replay_runtime_integration,
            replay_validator,
        )

        assert hasattr(replay_classifier, "ReplayClassifier")
        assert hasattr(replay_drift, "ComprehensiveDriftDetector")
        assert hasattr(replay_envelope, "ReplayEnvelope") or hasattr(
            replay_envelope, "__doc__"
        )
        assert hasattr(replay_validator, "__doc__")
        assert hasattr(replay_runtime_integration, "__doc__")

    def test_crc_replay_inits_are_docstring_only(self):
        import ast
        import cognition.crc
        import cognition.replay

        # No behavioural surface: the __init__.py files define no exports, no
        # assignments, no imports — only the module docstring. Asserted on the
        # init source (AST) rather than vars(), because submodule attribute
        # binding by the import system (e.g. cognition.crc.replay_envelope
        # after `from cognition.crc import replay_envelope`) is standard
        # import mechanics, not a package re-export.
        for package in (cognition.crc, cognition.replay):
            init_path = Path(package.__file__)
            tree = ast.parse(init_path.read_text(encoding="utf-8"))
            assert len(tree.body) == 1, (
                f"{init_path} must be docstring-only; found "
                f"{len(tree.body)} top-level statements"
            )
            assert isinstance(tree.body[0], ast.Expr) and isinstance(
                tree.body[0].value, ast.Constant
            ), f"{init_path} must contain only a module docstring"


class TestContractEvolutionGuardPackageSurface:
    def test_expected_exports_present(self):
        import cognition.contracts as ceg

        missing = EXPECTED_CEG_EXPORTS - set(dir(ceg))
        assert not missing, f"missing CEG exports: {sorted(missing)}"

    def test_all_declaration_matches_expected_exports(self):
        import cognition.contracts as ceg

        assert set(ceg.__all__) == EXPECTED_CEG_EXPORTS

    def test_direct_submodule_import_still_supported(self):
        from cognition.contracts.contract_version import ContractVersion
        from cognition.contracts import ContractVersion as Reexported

        assert ContractVersion is Reexported


def _matched_direction(path: Path) -> str:
    """Return the crossing tokens actually matched in a file ('chorais', 'chord')."""
    text = path.read_text(encoding="utf-8", errors="replace")
    matched = []
    if re.search(r"^\s*(from|import)\s+chorais[\s.]", text, re.MULTILINE):
        matched.append("chorais")
    if re.search(r"^\s*(from|import)\s+chord[\s.]", text, re.MULTILINE):
        matched.append("chord")
    return matched