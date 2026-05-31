"""Meta drift guard for X.4.11.3 session-log freshness."""

from __future__ import annotations

import importlib.util
import os
import sys
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_PATH = REPO_ROOT / "scripts" / "generate_canon_status.py"
SESSION_LOG_PATH = REPO_ROOT / "conversation_history" / "2026-03-31-branch-0-task-x4-runtime-integration-session-log.md"


@unittest.skipIf(
    os.environ.get("CHORUS_CANON_STATUS_DISCOVERY") == "1",
    "Skipping drift check inside canon-status generated discovery run",
)
@unittest.skipUnless(
    os.environ.get("CI") == "1",
    "Session-log freshness check skipped outside CI (set CI=1 to run)",
)
class TestSessionLogIsCurrentX4113(unittest.TestCase):
    def test_session_log_matches_fresh_canon_status(self) -> None:
        spec = importlib.util.spec_from_file_location("generate_canon_status", SCRIPT_PATH)
        if spec is None or spec.loader is None:
            self.fail("unable to load generate_canon_status module")
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)

        fresh = module.generate_canon_status()
        ok, diagnostics = module.verify_session_log_current(SESSION_LOG_PATH, fresh)
        if not ok:
            self.fail("\n".join(diagnostics))


if __name__ == "__main__":
    unittest.main()
