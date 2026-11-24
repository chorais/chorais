from __future__ import annotations

from copy import deepcopy

from tests.fastlane._fastlane_helpers import digest, run_golden_bundle
from tests.admission.suite._admission_suite_helpers import governed_metadata, ungoverned_metadata


def test_fastlane_no_ir_drift() -> None:
    first = run_golden_bundle()
    second = run_golden_bundle()

    assert first.chord["canonical"] == second.chord["canonical"]
    assert first.chord["executable_plan"] == second.chord["executable_plan"]
    assert digest(first.chord) == digest(second.chord)


def test_fastlane_no_metadata_drift() -> None:
    governed = governed_metadata()
    ungoverned = ungoverned_metadata()
    governed_before = deepcopy(governed)
    ungoverned_before = deepcopy(ungoverned)

    _ = run_golden_bundle()

    assert governed == governed_before
    assert ungoverned == ungoverned_before
    assert digest({"governed": governed, "ungoverned": ungoverned}) == digest(
        {"governed": governed_before, "ungoverned": ungoverned_before}
    )
