from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys


_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from chorais.core_identity import compute_identity_hash, serialize_identity


def main() -> None:
    regenerate_script = _REPO_ROOT / "scripts" / "regenerate_core_hashes.py"
    env = dict(os.environ)
    existing_pythonpath = str(env.get("PYTHONPATH") or "")
    if existing_pythonpath:
        env["PYTHONPATH"] = f"{_REPO_ROOT}:{existing_pythonpath}"
    else:
        env["PYTHONPATH"] = str(_REPO_ROOT)
    subprocess.run(
        [sys.executable, str(regenerate_script)],
        check=True,
        cwd=str(_REPO_ROOT),
        env=env,
    )

    root = _REPO_ROOT
    output = root / "spec" / "core" / "core-artefact-hashes-v1.json"
    payload = json.loads(output.read_text(encoding="utf-8"))
    artefacts = payload.get("artefacts") or {}
    if isinstance(artefacts, dict):
        for key, node in artefacts.items():
            if not isinstance(node, dict):
                continue
            identity = node.get("identity")
            declared = str(node.get("sha256") or "").strip().lower()
            # Force canonical identity byte serialization via public API.
            serialize_identity(identity)
            computed = compute_identity_hash(identity)
            if declared and declared != computed:
                raise SystemExit(f"identity hash mismatch for {key}")


if __name__ == "__main__":
    main()
