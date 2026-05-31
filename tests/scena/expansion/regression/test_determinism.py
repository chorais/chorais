from __future__ import annotations

from chorais.scena.expansion.api import expand_scena
from tests.scena.expansion.regression.cases import get_regression_cases, permute_case


def _stable(value: object) -> object:
    if isinstance(value, dict):
        return {k: _stable(value[k]) for k in sorted(value.keys(), key=str)}
    if isinstance(value, list):
        return [_stable(item) for item in value]
    return value


def _dump(scena_name: str, seed: int) -> dict:
    case = get_regression_cases()[scena_name]
    permuted = permute_case(case, seed)
    expanded = expand_scena(permuted, registry=None)
    payload = {
        "expanded_scena": expanded.to_dict(),
        "trace": expanded.trace.to_dict(),
        "errors": [err.to_dict() for err in expanded.errors],
    }
    return _stable(payload)


def test_determinism_ten_runs_per_case_with_permutations() -> None:
    for case_name in sorted(get_regression_cases().keys()):
        baseline = _dump(case_name, 0)
        for seed in range(1, 10):
            assert _dump(case_name, seed) == baseline
