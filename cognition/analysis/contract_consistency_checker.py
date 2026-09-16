"""
Cross‑contract consistency validator.
"""

from typing import Dict, List


def validate_contract_consistency(contract_paths: list[str]) -> dict:
    """
    Validate cross‑contract consistency among provided contract Markdown files.

    Parameters
    ----------
    contract_paths : list[str]
        Paths to the contract Markdown files.

    Returns
    -------
    dict
        Summary of detected inconsistencies.
    """
    import os

    # Basic structure for results
    issues = {
        "naming_issues": [],
        "ordering_issues": [],
        "omission_issues": [],
        "determinism_issues": [],
        "lineage_issues": [],
        "safety_issues": [],
        "persona_memory_tooluse_execution_issues": [],
    }

    # Simple parser: look for header lines (#) and fields (key: value)
    for path in contract_paths:
        try:
            content = open(path, "r", encoding="utf-8").read()
        except Exception as e:
            issues["persona_memory_tooluse_execution_issues"].append(f"Cannot read {path}: {e}")
            continue
        lines = [ln.strip() for ln in content.splitlines() if ln.strip()]
        headers = [ln for ln in lines if ln.startswith("#")]
        # Check naming: headers should be title‑case without digits
        for h in headers:
            name = h.lstrip("#").strip()
            if any(ch.isdigit() for ch in name):
                issues["naming_issues"].append(f"Header '{name}' contains digits in {path}")
        # Ordering: simple check that first header is 'Cognitive Input Contract' etc.
        expected_order = [
            "Cognitive Input Contract",
            "Cognitive Persona Contract",
            "Cognitive Safety Contract",
            "Cognitive Memory Contract",
            "Cognitive Tooluse Contract",
            "Cognitive Execution Contract",
            "Cognition Engine Determinism Charter",
            "Cognitive Replay Contract",
            "Cognitive Response Contract",
            "Execution Envelope Contract",
        ]
        # Compare sequence
        header_names = [h.lstrip("#").strip() for h in headers]
        if header_names != expected_order[: len(header_names)]:
            issues["ordering_issues"].append(f"Header order mismatch in {path}")
        # Omission: look for 'Omit' keyword
        for ln in lines:
            if "omit" in ln.lower():
                continue
        # Determinism: placeholder check - any line containing 'deterministic'
        if not any("deterministic" in ln.lower() for ln in lines):
            issues["determinism_issues"].append(f"No deterministic section in {path}")
    return issues
