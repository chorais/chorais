from __future__ import annotations

import unittest

from chorais.runtime.provider_fidelity import evaluate_provider_fidelity


class TestProviderFidelityX5912(unittest.TestCase):
    def test_provider_fidelity_within_threshold(self) -> None:
        baseline = [
            "success", "success", "success", "success", "success",
            "transient_failure", "transient_failure", "rate_limit", "rate_limit", "permanent_failure",
        ]
        observed = [
            "success", "success", "success", "success", "transient_failure",
            "transient_failure", "rate_limit", "rate_limit", "permanent_failure", "success",
        ]
        report = evaluate_provider_fidelity(
            baseline_samples=baseline,
            observed_samples=observed,
            threshold=0.15,
        )
        self.assertLessEqual(report.total_variation_distance, 0.15)
        self.assertTrue(report.drift_within_threshold)

    def test_provider_fidelity_drift_detected(self) -> None:
        baseline = ["success"] * 8 + ["rate_limit"] * 2
        observed = ["permanent_failure"] * 7 + ["rate_limit"] * 3
        report = evaluate_provider_fidelity(
            baseline_samples=baseline,
            observed_samples=observed,
            threshold=0.20,
        )
        self.assertGreater(report.total_variation_distance, 0.20)
        self.assertFalse(report.drift_within_threshold)


if __name__ == "__main__":
    unittest.main()
