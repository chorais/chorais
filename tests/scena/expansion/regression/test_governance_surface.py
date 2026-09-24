from __future__ import annotations

from pathlib import Path


_SESSION_LOG = (
    Path(__file__).resolve().parents[4]
    / "archive"
    / "fugue_docs"
    / "session_logs"
    / "tranche-X.5"
    / "2026-04-04-branch-0-task-x5-2-expansion-engine-session-log.md"
)


def _section(text: str, header: str) -> str:
    marker = f"## {header}"
    start = text.find(marker)
    assert start != -1, f"Missing section: {header}"
    tail = text[start + len(marker) :]
    next_idx = tail.find("\n## ")
    if next_idx == -1:
        return tail
    return tail[:next_idx]


def test_parking_lot_contains_cleanup_authoritative_note() -> None:
    content = _SESSION_LOG.read_text(encoding="utf-8")
    parking = _section(content, "Gap Parking Lot (To Resolve During X.5.2)")

    assert "This parking-lot has been cleaned as part of X.5.2.9-prep." in parking
    assert "authoritative risk board for X.5.2.9 regression locking" in parking


def test_parking_lot_items_are_resolved_or_none_remaining() -> None:
    content = _SESSION_LOG.read_text(encoding="utf-8")
    parking = _section(content, "Gap Parking Lot (To Resolve During X.5.2)")

    assert "(Resolved 2026-04-04, X.5.2.1 and reinforced by X.5.2.6)" in parking
    assert "(Resolved 2026-04-04, X.5.2.2.1 with X.5.2.6 ordering guarantees)" in parking
    assert "(Resolved 2026-04-04, X.5.2.7.1)" in parking
    assert "(Resolved 2026-04-04, X.5.2.8.1)" in parking
    assert "Remaining unresolved items:" in parking
    assert "- None in X.5.2 scope." in parking


def test_decision_log_references_resolved_governance_items() -> None:
    content = _SESSION_LOG.read_text(encoding="utf-8")
    decisions = _section(content, "Decision Log")

    assert "X.5.2.2.1" in decisions
    assert "X.5.2.7.1" in decisions
    assert "X.5.2.8.1" in decisions
    assert "X.5.2.9-prep" in decisions
