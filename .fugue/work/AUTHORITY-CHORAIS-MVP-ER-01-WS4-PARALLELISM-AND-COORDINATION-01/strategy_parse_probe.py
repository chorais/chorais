#!/usr/bin/env python3
"""WS-4 strategy parse validation probe (Determination §5, §11; STG-01..STG-04).

Runs the actual Chord chain per strategy sample:
  parse -> AST -> FileIR -> EffectiveIR -> materialisation (ScenaAST.from_effective_ir)

Records ACTUAL parser behaviour. No inference. No implementation. Read-only.

Usage: python3 strategy_parse_probe.py  (run from the chorais repo root)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from chord.errors import ChordParseError  # noqa: F401  (imported for clarity)
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.parser.ast import parse_chord_text
from chorais.scena.ast import ScenaAST

SAMPLES_DIR = Path(__file__).parent / "strategy-samples"


def _find_strategy_in_ast(node, path="ast"):
    """Recursively locate any 'strategy' key in the parsed AST dict."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "strategy":
                yield path, value
            yield from _find_strategy_in_ast(value, f"{path}.{key}")
    elif isinstance(node, list):
        for index, item in enumerate(node):
            yield from _find_strategy_in_ast(item, f"{path}[{index}]")


def probe_sample(path: Path) -> dict:
    result: dict = {"sample": path.name}

    # STG-01: parse
    try:
        ast = parse_chord_text(path.read_text(encoding="utf-8"), filename=str(path))
        result["stg01_parse"] = "PASS"
    except Exception as exc:  # ChordParseError and friends
        result["stg01_parse"] = f"FAIL: {type(exc).__name__}: {exc}"
        return result

    # STG-02: strategy survives AST construction
    found = list(_find_strategy_in_ast(ast))
    if found:
        result["stg02_ast"] = "PASS"
        result["stg02_ast_values"] = [
            {"path": p, "value": v} for p, v in found
        ]
    else:
        result["stg02_ast"] = "FAIL: no 'strategy' key found anywhere in AST"

    # L1 IR build: strategy on StageIR
    file_ir = IRBuilder().build_file_ir(ast)
    l1_values = {}
    for scena_ir in file_ir.scenas.values():
        for stage in scena_ir.stages.values():
            if stage.parallel_strategy is not None or stage.parallel_mode:
                l1_values[stage.name] = {
                    "parallel_mode": stage.parallel_mode,
                    "parallel_strategy": stage.parallel_strategy,
                    "strategy_type": type(stage.parallel_strategy).__name__,
                }
    result["l1_ir"] = l1_values or "no parallel/strategy stage found"

    # EffectiveIR build (mirrors build_pipeline_artifacts registry usage)
    from chord.cli_helpers.pipeline import _BootstrapRegistry  # same minimal registry

    registry = _BootstrapRegistry(choruses=dict(file_ir.choruses))
    scena_ir = next(iter(file_ir.scenas.values()))
    try:
        effective_ir = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena_ir, registry)
    except Exception as exc:
        result["effective_ir"] = f"FAIL: {type(exc).__name__}: {exc}"
        return result

    eff_values = {}
    for stage in effective_ir.stages.values():
        if stage.parallel_strategy is not None or stage.parallel_mode:
            eff_values[stage.name] = {
                "parallel_mode": stage.parallel_mode,
                "parallel_strategy": stage.parallel_strategy,
                "strategy_type": type(stage.parallel_strategy).__name__,
            }
    result["effective_ir"] = eff_values or "no parallel/strategy stage found"
    if eff_values:
        result["stg03_effective_ir"] = "PASS"
    else:
        result["stg03_effective_ir"] = "FAIL"
        return result

    # STG-04: materialisation (current behaviour — expected loud refusal)
    try:
        ScenaAST.from_effective_ir(effective_ir)
        result["stg04_materialisation"] = "PASS (materialised — unexpected at this stage)"
    except Exception as exc:
        result["stg04_materialisation"] = f"LOUD-REFUSAL: {type(exc).__name__}: {exc}"

    return result


def main() -> int:
    samples = sorted(SAMPLES_DIR.glob("*.chord"))
    print(f"probing {len(samples)} strategy samples against the actual parser chain\n")
    out = [probe_sample(path) for path in samples]
    print(json.dumps(out, indent=2, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
