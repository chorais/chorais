from __future__ import annotations

from chorais.scena.expansion.api import expand_scena
from chorais.scena.expansion.errors import has_explicit_severity_policy, resolve_severity
from tests.scena.expansion.regression.cases import get_regression_cases


def test_all_emitted_error_codes_have_explicit_policy_or_emit_missing_warning() -> None:
    for scena in get_regression_cases().values():
        expanded = expand_scena(scena, registry=None)
        errors = list(expanded.errors)

        missing_policy = [err for err in errors if err.code == "SCENA_SEVERITY_POLICY_MISSING"]
        missing_codes = {
            str(err.details.get("missing_code"))
            for err in missing_policy
            if isinstance(err.details, dict) and err.details.get("missing_code")
        }

        for err in errors:
            if err.code == "SCENA_SEVERITY_POLICY_MISSING":
                assert err.severity == "warning"
                continue
            assert has_explicit_severity_policy(err.code) or err.code in missing_codes


def test_severity_resolution_is_stable_for_emitted_codes() -> None:
    for scena in get_regression_cases().values():
        expanded = expand_scena(scena, registry=None)
        for err in expanded.errors:
            if err.code == "SCENA_SEVERITY_POLICY_MISSING":
                assert err.severity == "warning"
                continue
            assert err.severity == resolve_severity(err.code)
