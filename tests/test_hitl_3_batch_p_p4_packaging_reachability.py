"""HITL-3 Batch P — P4 packaging & installed-reachability pins (P-R7).

P4 scope (P-R7 — Batch P Work Session 3 Authority): "Packaging and installed
reachability." Objectives (verbatim): package cognition* surfaces; evidence
installed-script execution; demonstrate installed reachability; preserve
previously-evidenced Batch P capabilities.

Charter §8 row P4 exit evidence: "Packaging evidence; installed-script
reachability evidence." §9 PC4: "Installed-script reachability of the
cognition CLIs is evidenced (packaging gap closed; ``cognition*``
included)."

In-suite pins cover the static packaging surface and the P4 trace-store
root-derivation surface change. The installed-script execution itself is
evidenced out-of-suite in
``tests/results/HITL-3/Batch-P/p4-installed-reachability.txt`` (wheel built
offline from this tree, installed into a fresh venv with no repository code
on ``sys.path``, and the published ``chorais cognition`` surface exercised
from a non-repository working directory — the P2 live-crossing precedent for
evidence that needs an environment outside the test suite).

Authority at execution: P-R7 (session-log §10.1); governing set: Batch P
charter, DECOR-X.9.1, existing authority grants, standing constraints,
residual discipline. No ADR activity; no engine-file modification (this
suite pins, it does not change, engine surfaces).
"""

from __future__ import annotations

import tomllib
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
PYPROJECT_PATH = REPO_ROOT / "pyproject.toml"


def _load_pyproject() -> dict:
    with PYPROJECT_PATH.open("rb") as handle:
        return tomllib.load(handle)


class TestP4PackagingEvidence:
    """Packaging pins — the cognition* gap (Batch-O assessment §11.8) is closed."""

    def test_packages_find_includes_cognition_wildcard(self) -> None:
        data = _load_pyproject()
        include = data["tool"]["setuptools"]["packages"]["find"]["include"]
        assert "cognition*" in include

    def test_packages_find_include_list_is_the_five_published_surfaces(self) -> None:
        data = _load_pyproject()
        include = data["tool"]["setuptools"]["packages"]["find"]["include"]
        # The published distribution packages exactly these five top-level
        # surfaces — no test, fixture, archive, or governance content leaks in.
        assert sorted(include) == [
            "chorais*",
            "chord*",
            "cognition*",
            "ensemble*",
            "sutarti*",
        ]

    def test_cognition_console_scripts_declared(self) -> None:
        data = _load_pyproject()
        scripts = data["project"]["scripts"]
        assert scripts["cognition"] == "cognition.cli.main:main"
        assert scripts["cognition-ui"] == "cognition.ui.cli:main"
        assert scripts["chorais"] == "chorais.cli.main:main"

    def test_cognition_package_layout_is_publishable(self) -> None:
        # The two cognition console-script entry modules and the package root
        # exist in the tree that the wheel is built from.
        assert (REPO_ROOT / "cognition" / "__init__.py").is_file()
        assert (REPO_ROOT / "cognition" / "cli" / "main.py").is_file()
        assert (REPO_ROOT / "cognition" / "ui" / "cli.py").is_file()


class TestP4TraceStoreRootDerivation:
    """The P4 surface change: DEFAULT_TRACE_DIR is cwd-rooted (P-R7).

    In an installed (non-editable) distribution a module-derived root resolves
    to site-packages, which is not an operator-evidence location. The P4
    derivation roots the accepted D4 location (outputs/traces/) at the working
    directory — matching build_runtime_hub()'s existing cwd workspace-overlays
    convention — so the installed surface writes runtime evidence beside the
    operator's working state. The D4 location NAME is unchanged; in-repo runs
    from the repository root resolve to the identical path as before.

    The in-suite pin is a source pin: a functional derivation pin would need
    ``importlib.reload``, which rebinds the module's function objects and
    breaks the M-S7 one-implementation identity pin (module-identity is
    asserted across the two CLI surface modules). The BEHAVIOURAL proof of
    the cwd-rooted store is the installed-reachability evidence: the fresh-venv
    installed ``chorais cognition run`` persisted its artefact under
    ``<working-directory>/outputs/traces/`` outside the repository
    (``p4-installed-reachability.txt``).
    """

    def test_derivation_pins_module_root_for_engine_and_cwd_for_store(self) -> None:
        import chorais.cli.cognition_integration as integration

        source = Path(integration.__file__).read_text(encoding="utf-8")
        # The engine's repo-root fallback stays module-derived (stdlib loader
        # falls back to cwd / CHORAIS_STD_DIR when the packaged root carries no
        # standard_library/ — cognition/registry/resolve.py contract).
        assert "REPO_ROOT = Path(__file__).resolve().parents[2]" in source
        # The trace store is cwd-rooted (P4 surface change, recorded).
        assert 'DEFAULT_TRACE_DIR = Path.cwd() / "outputs" / "traces"' in source

    def test_p3_persistence_and_retrieval_surfaces_still_exported(self) -> None:
        # P-R7 objective: preserve previously-evidenced Batch P capabilities —
        # the P3 evidence-object and retrieval mechanism remain importable.
        from chorais.cli.cognition_integration import (  # noqa: F401
            persist_run_trace_artefact,
            retrieve_run_trace_artefact,
        )

        import inspect

        persist_params = inspect.signature(persist_run_trace_artefact).parameters
        retrieve_params = inspect.signature(retrieve_run_trace_artefact).parameters
        assert "out_path" in persist_params
        assert "trace_hash" in retrieve_params and "trace_root" in retrieve_params