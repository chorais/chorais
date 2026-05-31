from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import unittest

from chorais.runtime.replay_contract import hash_provenance_bundle, serialize_provenance_bundle

from tests.replay_golden.scenarios import all_cases, negative_cases, positive_cases, run_case
from tests.replay_golden.utils import (
    canonical_confidence_payload,
    canonical_report_payload,
    canonical_replay_result_payload,
    fixture_hash,
    read_fixture,
    stable_json,
)


class TestReplayGoldensX599(unittest.TestCase):
    def test_positive_replay_goldens(self) -> None:
        for case in positive_cases():
            with self.subTest(case=case.name):
                run = run_case(case)
                self.assertTrue(run.report.equivalent)
                self.assertTrue(run.report.provenance_hash_equal)
                self.assertGreaterEqual(run.report.confidence.score, 0.70)

                self.assertEqual(
                    stable_json(serialize_provenance_bundle(run.replay_provenance)),
                    stable_json(read_fixture(case.name, "provenance_bundle.json")),
                )
                self.assertEqual(
                    stable_json(canonical_replay_result_payload(run.replay_result)),
                    stable_json(read_fixture(case.name, "replay_result.json")),
                )
                self.assertEqual(
                    stable_json(canonical_report_payload(run.report)),
                    stable_json(read_fixture(case.name, "replay_equivalence.json")),
                )
                self.assertEqual(
                    stable_json(canonical_confidence_payload(run.report.confidence)),
                    stable_json(read_fixture(case.name, "canon_confidence.json")),
                )

    def test_negative_replay_goldens(self) -> None:
        for case in negative_cases():
            with self.subTest(case=case.name):
                run = run_case(case)
                self.assertFalse(run.report.equivalent)
                self.assertGreater(len(run.report.mismatches), 0)
                self.assertLess(run.report.confidence.score, 1.0)

                self.assertEqual(
                    stable_json(serialize_provenance_bundle(run.replay_provenance)),
                    stable_json(read_fixture(case.name, "provenance_bundle.json")),
                )
                self.assertEqual(
                    stable_json(canonical_replay_result_payload(run.replay_result)),
                    stable_json(read_fixture(case.name, "replay_result.json")),
                )
                self.assertEqual(
                    stable_json(canonical_report_payload(run.report)),
                    stable_json(read_fixture(case.name, "replay_equivalence.json")),
                )
                self.assertEqual(
                    stable_json(canonical_confidence_payload(run.report.confidence)),
                    stable_json(read_fixture(case.name, "canon_confidence.json")),
                )

    def test_provenance_hash_stability_goldens(self) -> None:
        for case in all_cases():
            with self.subTest(case=case.name):
                run = run_case(case)
                fixture = read_fixture(case.name, "provenance_hash.json")
                payload = serialize_provenance_bundle(run.replay_provenance)
                self.assertEqual(hash_provenance_bundle(run.replay_provenance), fixture["hash"])
                self.assertEqual(fixture_hash(payload), fixture["canonical_hash_of_fixture"])

    def test_replay_equivalence_double_run_goldens(self) -> None:
        for case in positive_cases():
            with self.subTest(case=case.name):
                first = run_case(case)
                second = run_case(case)
                self.assertTrue(first.report.equivalent)
                self.assertTrue(second.report.equivalent)
                self.assertEqual(
                    hash_provenance_bundle(first.replay_provenance),
                    hash_provenance_bundle(second.replay_provenance),
                )
                self.assertEqual(first.report.confidence.score, second.report.confidence.score)

    def test_concurrency_determinism_goldens(self) -> None:
        cases = positive_cases()

        def _run(index: int):
            case = cases[index % len(cases)]
            run = run_case(case)
            return case.name, hash_provenance_bundle(run.replay_provenance), run.report.equivalent

        with ThreadPoolExecutor(max_workers=8) as pool:
            runs = list(pool.map(_run, range(32)))

        for case in cases:
            hashes = [row[1] for row in runs if row[0] == case.name]
            equivalents = [row[2] for row in runs if row[0] == case.name]
            self.assertGreater(len(hashes), 0)
            self.assertEqual(len(set(hashes)), 1)
            self.assertTrue(all(equivalents))


if __name__ == "__main__":
    unittest.main()
