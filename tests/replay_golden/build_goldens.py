from __future__ import annotations

from chorais.runtime.replay_contract import hash_provenance_bundle, serialize_provenance_bundle

from tests.replay_golden.scenarios import all_cases, run_case
from tests.replay_golden.utils import (
    canonical_confidence_payload,
    canonical_report_payload,
    canonical_replay_result_payload,
    fixture_hash,
    write_fixture,
)


def main() -> None:
    for case in all_cases():
        run = run_case(case)
        provenance_payload = serialize_provenance_bundle(run.replay_provenance)
        replay_result_payload = canonical_replay_result_payload(run.replay_result)
        report_payload = canonical_report_payload(run.report)
        confidence_payload = canonical_confidence_payload(run.report.confidence)

        write_fixture(case.name, "provenance_bundle.json", provenance_payload)
        write_fixture(case.name, "replay_result.json", replay_result_payload)
        write_fixture(case.name, "replay_equivalence.json", report_payload)
        write_fixture(case.name, "canon_confidence.json", confidence_payload)
        write_fixture(
            case.name,
            "provenance_hash.json",
            {
                "hash": hash_provenance_bundle(run.replay_provenance),
                "canonical_hash_of_fixture": fixture_hash(provenance_payload),
            },
        )


if __name__ == "__main__":
    main()
