from __future__ import annotations

from chorais.scena.expansion.api import expand_scena
from tests.scena.expansion.regression.cases import get_regression_cases

_ALLOWED_GROUPS = {"overlay", "expansion", "inheritance", "metadata", "cycle"}
_ALLOWED_KINDS = {
    "overlay_application",
    "expansion_application",
    "inheritance_application",
    "metadata_resolution",
    "expansion_cycle_detected",
}


def _target_path_is_valid(expanded_dict: dict, target_path: str) -> bool:
    if target_path == "scena.metadata":
        return True

    stages = {stage["name"] for stage in expanded_dict.get("stages", [])}
    transitions = {(tr["from_"], tr["to"]) for tr in expanded_dict.get("transitions", [])}

    if target_path.startswith("stages."):
        stage_name = target_path.split(".", 2)[1]
        return stage_name in stages

    if target_path.startswith("transitions."):
        tail = target_path[len("transitions.") :]
        if "->" not in tail:
            return False
        left, right = tail.split("->", 1)
        return (left, right) in transitions

    return False


def test_trace_contract_compliance_on_regression_cases() -> None:
    for scena in get_regression_cases().values():
        expanded = expand_scena(scena, registry=None)
        expanded_dict = expanded.to_dict()

        seen = set()
        for event in expanded.trace.events:
            payload = event.to_dict()
            assert payload["kind"] in _ALLOWED_KINDS
            assert payload["group"] in _ALLOWED_GROUPS
            assert isinstance(payload["target_path"], str) and payload["target_path"]
            assert isinstance(payload["details"], dict)
            assert "ast_path" in payload
            assert "origin" in payload
            assert "semantic_context" in payload
            assert list(payload["details"].keys()) == sorted(payload["details"].keys())
            assert _target_path_is_valid(expanded_dict, payload["target_path"])
            signature = (payload["kind"], payload["target_path"], repr(payload["details"]))
            assert signature not in seen
            seen.add(signature)
