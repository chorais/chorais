"""
Static analysis for TODOs, missing logic, and gaps.
"""

from typing import Dict


def scan_codebase_for_placeholders(root: str) -> dict:
    """
    Scan the codebase starting at `root` to find placeholders and gaps.

    Parameters
    ----------
    root : str
        Root directory of the codebase.

    Returns
    -------
    dict
        Mapping of issue types to lists of file paths.
    """
    import os
    import re

    # Initialize result structure
    results = {
        "todos": [],
        "placeholders": [],
        "missing_defaults": [],
        "missing_ordering": [],
        "missing_contract_refs": [],
        "missing_determinism_guards": [],
    }

    # Patterns to detect issues
    todo_pat = re.compile(r"#\s*TODO", re.IGNORECASE)
    placeholder_pat = re.compile(
        r"placeholder|stub|pass  # placeholder implementation", re.IGNORECASE
    )
    missing_default_pat = re.compile(r"missing default logic", re.IGNORECASE)
    missing_ordering_pat = re.compile(r"ordering issue", re.IGNORECASE)
    missing_contract_pat = re.compile(r"no contract reference", re.IGNORECASE)
    missing_determinism_pat = re.compile(r"no determinism guard", re.IGNORECASE)

    for dirpath, _, filenames in os.walk(root):
        for fname in filenames:
            if not fname.endswith((".py", ".js", ".ts")):
                continue
            fpath = os.path.join(dirpath, fname)
            try:
                text = open(fpath, "r", encoding="utf-8").read()
            except Exception:
                continue
            if todo_pat.search(text):
                results["todos"].append(os.path.relpath(fpath, root))
            if placeholder_pat.search(text):
                results["placeholders"].append(os.path.relpath(fpath, root))
            if missing_default_pat.search(text):
                results["missing_defaults"].append(os.path.relpath(fpath, root))
            if missing_ordering_pat.search(text):
                results["missing_ordering"].append(os.path.relpath(fpath, root))
            if missing_contract_pat.search(text):
                results["missing_contract_refs"].append(os.path.relpath(fpath, root))
            if missing_determinism_pat.search(text):
                results["missing_determinism_guards"].append(os.path.relpath(fpath, root))

    return results
