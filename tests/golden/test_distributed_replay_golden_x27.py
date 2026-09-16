"""
Test suite for CEIT-2.7.0 Phase 3: Golden Tests (Deterministic Verification)

Golden tests covering:
- Deterministic replay equivalence results
- Deterministic mismatch classification
- Deterministic confidence scores
- Stable outputs across multiple runs
- Deterministic hash computation
"""

import pytest

from chorais.runtime.replay_contract import (
    compare_distributed_provenance_bundles,
    distributed_replay_confidence_score,
    IdentityChain,
    GovernanceDecisionChain,
    OperationalEventChain,
    RestartEventChain,
    LoweringEventChain,
    ProviderSelectionChain,
    ProvenanceBundle,
    ScenaOutcome,
)


# ========================================================================
# Fixtures: Golden Test Cases
# ========================================================================


@pytest.fixture
def golden_canonical_bundle():
    """Golden canonical bundle - constant reference"""
    return ProvenanceBundle(
        identity_chain=IdentityChain(
            initiator_identity="golden-initiator",
            ownership_events=[],
            execution_identity_events=[],
        ),
        governance_chain=GovernanceDecisionChain(decisions=[]),
        operational_chain=OperationalEventChain(events=[]),
        restart_chain=RestartEventChain(events=[]),
        lowering_chain=LoweringEventChain(events=[]),
        provider_chain=ProviderSelectionChain(events=[]),
        final_outcome=ScenaOutcome.SUCCESS,
        schema_version="1.0",
    )


@pytest.fixture
def golden_identical_triple(golden_canonical_bundle):
    """Golden test case: three identical bundles"""
    return {
        "partition-a": golden_canonical_bundle,
        "partition-b": golden_canonical_bundle,
        "partition-c": golden_canonical_bundle,
    }


@pytest.fixture
def golden_failure_triple(golden_canonical_bundle):
    """Golden test case: three bundles with one failure"""
    failed = ProvenanceBundle(
        identity_chain=golden_canonical_bundle.identity_chain,
        governance_chain=golden_canonical_bundle.governance_chain,
        operational_chain=golden_canonical_bundle.operational_chain,
        restart_chain=golden_canonical_bundle.restart_chain,
        lowering_chain=golden_canonical_bundle.lowering_chain,
        provider_chain=golden_canonical_bundle.provider_chain,
        final_outcome=ScenaOutcome.FAILED,
        schema_version="1.0",
    )
    return {
        "partition-a": golden_canonical_bundle,
        "partition-b": golden_canonical_bundle,
        "partition-c": failed,
    }


# ========================================================================
# Test Group 1: Deterministic Equivalence
# ========================================================================


class TestDeterministicEquivalence:
    """Tests for deterministic equivalence results"""

    def test_golden_identical_always_equivalent(self, golden_identical_triple):
        """Golden identical case should always be equivalent"""
        results = []
        for _ in range(5):
            report = compare_distributed_provenance_bundles(golden_identical_triple)
            results.append(report.equivalent)
        
        # All runs should produce identical result: True
        assert all(r is True for r in results)

    def test_golden_failure_never_equivalent(self, golden_failure_triple):
        """Golden failure case should never be equivalent"""
        results = []
        for _ in range(5):
            report = compare_distributed_provenance_bundles(golden_failure_triple)
            results.append(report.equivalent)
        
        # All runs should produce identical result: False
        assert all(r is False for r in results)

    def test_golden_equivalence_mismatches_consistent(self, golden_failure_triple):
        """Golden failure case should always have same mismatches"""
        mismatch_lists = []
        for _ in range(3):
            report = compare_distributed_provenance_bundles(golden_failure_triple)
            mismatch_lists.append(len(report.mismatches))
        
        # All runs should have same number of mismatches
        assert len(set(mismatch_lists)) == 1


# ========================================================================
# Test Group 2: Deterministic Hash Computation
# ========================================================================


class TestDeterministicHashComputation:
    """Tests for deterministic hash computation"""

    def test_golden_identical_hash_stable(self, golden_identical_triple):
        """Golden identical case should produce stable hash"""
        hashes = []
        for _ in range(10):
            report = compare_distributed_provenance_bundles(golden_identical_triple)
            hashes.append(report.replay_provenance_hash)
        
        # All hashes should be identical
        assert len(set(hashes)) == 1

    def test_golden_failure_hash_stable(self, golden_failure_triple):
        """Golden failure case should produce stable hash"""
        hashes = []
        for _ in range(10):
            report = compare_distributed_provenance_bundles(golden_failure_triple)
            hashes.append(report.replay_provenance_hash)
        
        # All hashes should be identical
        assert len(set(hashes)) == 1

    def test_golden_hashes_differ_for_different_bundles(self, golden_identical_triple, golden_failure_triple):
        """Different bundles should produce different hashes"""
        report1 = compare_distributed_provenance_bundles(golden_identical_triple)
        report2 = compare_distributed_provenance_bundles(golden_failure_triple)
        
        assert report1.replay_provenance_hash != report2.replay_provenance_hash


# ========================================================================
# Test Group 3: Deterministic Confidence Scoring
# ========================================================================


class TestDeterministicConfidenceScoring:
    """Tests for deterministic confidence score computation"""

    def test_golden_identical_confidence_stable(self, golden_identical_triple):
        """Golden identical case should produce stable confidence"""
        scores = []
        for _ in range(10):
            score = distributed_replay_confidence_score(golden_identical_triple)
            scores.append(score.score)
        
        # All scores should be identical
        assert len(set(scores)) == 1

    def test_golden_failure_confidence_stable(self, golden_failure_triple):
        """Golden failure case should produce stable confidence"""
        scores = []
        for _ in range(10):
            score = distributed_replay_confidence_score(golden_failure_triple)
            scores.append(score.score)
        
        # All scores should be identical
        assert len(set(scores)) == 1

    def test_golden_confidence_scores_differ(self, golden_identical_triple, golden_failure_triple):
        """Different scenarios should produce different confidence"""
        identical_score = distributed_replay_confidence_score(golden_identical_triple).score
        failure_score = distributed_replay_confidence_score(golden_failure_triple).score
        
        assert identical_score > failure_score

    def test_golden_identical_high_confidence(self, golden_identical_triple):
        """Golden identical should have high confidence"""
        score = distributed_replay_confidence_score(golden_identical_triple)
        assert score.score >= 0.95

    def test_golden_failure_reduced_confidence(self, golden_failure_triple):
        """Golden failure should have reduced confidence"""
        score = distributed_replay_confidence_score(golden_failure_triple)
        assert score.score < 0.95


# ========================================================================
# Test Group 4: Deterministic Factor Composition
# ========================================================================


class TestDeterministicFactorComposition:
    """Tests for deterministic factor composition"""

    def test_golden_identical_factors_stable(self, golden_identical_triple):
        """Golden identical case should have stable factors"""
        factor_sets = []
        for _ in range(5):
            score = distributed_replay_confidence_score(golden_identical_triple)
            factor_tuple = tuple((f.key, f.weight, f.contribution) for f in score.factors)
            factor_sets.append(factor_tuple)
        
        # All factor sets should be identical
        assert len(set(factor_sets)) == 1

    def test_golden_identical_factor_count(self, golden_identical_triple):
        """Golden identical should have consistent factor count"""
        score = distributed_replay_confidence_score(golden_identical_triple)
        assert len(score.factors) == 3  # partition_equivalence, provenance, determinism

    def test_golden_identical_has_expected_factors(self, golden_identical_triple):
        """Golden identical should have specific factor keys"""
        score = distributed_replay_confidence_score(golden_identical_triple)
        keys = [f.key for f in score.factors]
        
        assert any("equivalence" in k for k in keys)
        assert any("provenance" in k for k in keys)
        assert any("determinism" in k for k in keys)


# ========================================================================
# Test Group 5: Deterministic Degradation Tracking
# ========================================================================


class TestDeterministicDegradationTracking:
    """Tests for deterministic degradation tracking"""

    def test_golden_identical_no_degradation(self, golden_identical_triple):
        """Golden identical should have no degradation across runs"""
        degradations = []
        for _ in range(5):
            score = distributed_replay_confidence_score(golden_identical_triple)
            degradations.append(len(score.degradation_reasons))
        
        # All should have zero degradation
        assert all(d == 0 for d in degradations)

    def test_golden_failure_degradation_stable(self, golden_failure_triple):
        """Golden failure should have stable degradation"""
        degradation_counts = []
        for _ in range(5):
            score = distributed_replay_confidence_score(golden_failure_triple)
            degradation_counts.append(len(score.degradation_reasons))
        
        # All should have consistent degradation count
        assert len(set(degradation_counts)) == 1

    def test_golden_failure_has_outcome_degradation(self, golden_failure_triple):
        """Golden failure should have outcome-related degradation"""
        score = distributed_replay_confidence_score(golden_failure_triple)
        reasons = [d.reason for d in score.degradation_reasons]
        
        assert any("outcome" in str(r).lower() for r in reasons)


# ========================================================================
# Test Group 6: Deterministic Mismatch Classification
# ========================================================================


class TestDeterministicMismatchClassification:
    """Tests for deterministic mismatch classification"""

    def test_golden_identical_no_mismatches(self, golden_identical_triple):
        """Golden identical should have no mismatches"""
        mismatches_list = []
        for _ in range(5):
            report = compare_distributed_provenance_bundles(golden_identical_triple)
            mismatches_list.append(len(report.mismatches))
        
        # All should have zero mismatches
        assert all(m == 0 for m in mismatches_list)

    def test_golden_failure_mismatch_count_stable(self, golden_failure_triple):
        """Golden failure should have stable mismatch count"""
        mismatch_counts = []
        for _ in range(5):
            report = compare_distributed_provenance_bundles(golden_failure_triple)
            mismatch_counts.append(len(report.mismatches))
        
        # All should have same mismatch count
        assert len(set(mismatch_counts)) == 1

    def test_golden_failure_mismatch_domain_stable(self, golden_failure_triple):
        """Golden failure should have stable mismatch domains"""
        domain_sets = []
        for _ in range(5):
            report = compare_distributed_provenance_bundles(golden_failure_triple)
            domains = tuple(sorted(m.domain.value for m in report.mismatches))
            domain_sets.append(domains)
        
        # All should have same domains
        assert len(set(domain_sets)) == 1

    def test_golden_failure_outcome_mismatch_detected(self, golden_failure_triple):
        """Golden failure should detect outcome mismatch"""
        report = compare_distributed_provenance_bundles(golden_failure_triple)
        domains = [m.domain.value for m in report.mismatches]
        
        assert "outcome" in domains


# ========================================================================
# Test Group 7: Deterministic Workflow Consistency
# ========================================================================


class TestDeterministicWorkflowConsistency:
    """Tests for deterministic workflow consistency"""

    def test_golden_workflow_equivalence_then_confidence(self, golden_identical_triple):
        """Workflow consistency: equivalence then confidence"""
        equiv_scores = []
        confidence_scores = []
        
        for _ in range(5):
            equiv_report = compare_distributed_provenance_bundles(golden_identical_triple)
            confidence = distributed_replay_confidence_score(golden_identical_triple, equivalence_report=equiv_report)
            equiv_scores.append(equiv_report.equivalent)
            confidence_scores.append(confidence.score)
        
        # Equivalence should always be True
        assert all(e is True for e in equiv_scores)
        # Confidence should be consistent
        assert len(set(confidence_scores)) == 1

    def test_golden_determinism_integrated_consistently(self, golden_identical_triple):
        """Determinism integration should be consistent"""
        determinism = {
            "partition-a": {"confidence": 0.95},
            "partition-b": {"confidence": 0.95},
            "partition-c": {"confidence": 0.95},
        }
        
        scores = []
        for _ in range(5):
            score = distributed_replay_confidence_score(golden_identical_triple, determinism_scores=determinism)
            scores.append(score.score)
        
        # All scores should be identical
        assert len(set(scores)) == 1


# ========================================================================
# Test Group 8: Golden Value Verification
# ========================================================================


class TestGoldenValueVerification:
    """Tests for golden value verification and reference data"""

    def test_golden_identical_expected_confidence_threshold(self, golden_identical_triple):
        """Golden identical should exceed confidence threshold"""
        score = distributed_replay_confidence_score(golden_identical_triple)
        # Golden identical should have very high confidence
        assert score.score >= 0.95

    def test_golden_failure_below_high_threshold(self, golden_failure_triple):
        """Golden failure should be below high confidence threshold"""
        score = distributed_replay_confidence_score(golden_failure_triple)
        # Failure should reduce confidence below ideal
        assert score.score < 0.95

    def test_golden_identical_hash_length(self, golden_identical_triple):
        """Golden hash should have expected length (SHA256)"""
        report = compare_distributed_provenance_bundles(golden_identical_triple)
        # SHA256 hex digest is 64 characters
        assert len(report.replay_provenance_hash) == 64

    def test_golden_hash_is_hexadecimal(self, golden_identical_triple):
        """Golden hash should be valid hexadecimal"""
        report = compare_distributed_provenance_bundles(golden_identical_triple)
        try:
            int(report.replay_provenance_hash, 16)
            is_hex = True
        except ValueError:
            is_hex = False
        
        assert is_hex is True


# ========================================================================
# Test Group 9: Deterministic Ordering and Stability
# ========================================================================


class TestDeterministicOrderingAndStability:
    """Tests for deterministic ordering and stability across permutations"""

    def test_golden_identical_order_invariant(self, golden_canonical_bundle):
        """Golden identical should be invariant to partition order"""
        bundles_order1 = {
            "1": golden_canonical_bundle,
            "2": golden_canonical_bundle,
            "3": golden_canonical_bundle,
        }
        bundles_order2 = {
            "3": golden_canonical_bundle,
            "1": golden_canonical_bundle,
            "2": golden_canonical_bundle,
        }
        
        report1 = compare_distributed_provenance_bundles(bundles_order1)
        report2 = compare_distributed_provenance_bundles(bundles_order2)
        
        assert report1.equivalent == report2.equivalent
        assert report1.replay_provenance_hash == report2.replay_provenance_hash

    def test_golden_confidence_order_invariant(self, golden_canonical_bundle):
        """Golden confidence should be invariant to partition order"""
        bundles_order1 = {
            "partition-a": golden_canonical_bundle,
            "partition-b": golden_canonical_bundle,
            "partition-c": golden_canonical_bundle,
        }
        bundles_order2 = {
            "partition-c": golden_canonical_bundle,
            "partition-a": golden_canonical_bundle,
            "partition-b": golden_canonical_bundle,
        }
        
        score1 = distributed_replay_confidence_score(bundles_order1)
        score2 = distributed_replay_confidence_score(bundles_order2)
        
        assert score1.score == score2.score


# ========================================================================
# Test Group 10: Golden Regression Detection
# ========================================================================


class TestGoldenRegressionDetection:
    """Tests for detecting regressions against golden values"""

    def test_golden_identical_regression_detection(self, golden_identical_triple):
        """Regression: golden identical should always be True"""
        # Baseline golden value
        report = compare_distributed_provenance_bundles(golden_identical_triple)
        assert report.equivalent is True
        
        # Regression test: verify it remains True
        for _ in range(5):
            report = compare_distributed_provenance_bundles(golden_identical_triple)
            assert report.equivalent is True, "Regression: equivalence changed"

    def test_golden_failure_regression_detection(self, golden_failure_triple):
        """Regression: golden failure should always be False"""
        # Baseline golden value
        report = compare_distributed_provenance_bundles(golden_failure_triple)
        assert report.equivalent is False
        
        # Regression test: verify it remains False
        for _ in range(5):
            report = compare_distributed_provenance_bundles(golden_failure_triple)
            assert report.equivalent is False, "Regression: equivalence changed"
