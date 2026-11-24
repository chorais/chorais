from __future__ import annotations

from copy import deepcopy

from tests.fastlane._fastlane_helpers import governed_vs_ungoverned_snapshots, run_golden_bundle
from tests.admission.suite._admission_suite_helpers import governed_metadata, ungoverned_metadata


def test_fastlane_governance_schema_and_flow_classification() -> None:
    snapshots = governed_vs_ungoverned_snapshots()
    governed_decision = snapshots["governed"]["enforcement_decisions"][0]
    ungoverned_decision = snapshots["ungoverned"]["enforcement_decisions"][0]

    assert governed_decision["safe_metadata_snapshot"]["governance_schema_version"] == "chorais-governance:1.0.0"
    assert governed_decision["allowed"] is True
    assert ungoverned_decision["allowed"] is True
    assert ungoverned_decision["safe_metadata_snapshot"]["governance_schema_version"] == ""


def test_fastlane_governance_posture_and_metadata_immutability() -> None:
    governed = governed_metadata()
    ungoverned = ungoverned_metadata()
    governed_before = deepcopy(governed)
    ungoverned_before = deepcopy(ungoverned)

    first = run_golden_bundle()
    second = run_golden_bundle()

    assert first.envelope_payload["runtime_metadata"]["execution"]["runtime_posture"] == "default"
    assert second.envelope_payload["runtime_metadata"]["execution"]["runtime_posture"] == "default"
    assert governed == governed_before
    assert ungoverned == ungoverned_before
