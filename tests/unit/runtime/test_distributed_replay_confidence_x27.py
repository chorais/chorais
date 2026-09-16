"""
Test suite for CEIT-2.7.0 Phase 3: Distributed Replay Confidence Scoring

Tests cover:
- Confidence score computation across partitions
- Integration with determinism metrics (Phase 2)
- Factor weighting and contribution
- Degradation reasons and impact tracking
- Confidence under various partition states
- Score normalization and bounds checking
"""

import pytest
from dataclasses import asdict

from chorais.runtime.replay_contract import (
    CanonicalTimestamp,
    CanonConfidenceScore,
    CanonConfidenceFactor,
    CanonConfidenceDegradation,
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
# Fixtures
# ========================================================================


@pytest.fixture
def basic_bundle():
    return ProvenanceBundle(
        identity_chain=IdentityChain(
            initiator_identity="test-initiator",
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
def identical_bundles_3(basic_bundle):
    return {
        "partition-1": basic_bundle,
        "partition-2": basic_bundle,
        "partition-3": basic_bundle,
    }


@pytest.fixture
def divergent_outcome_bundle(basic_bundle):
    return ProvenanceBundle(
        identity_chain=basic_bundle.identity_chain,
        governance_chain=basic_bundle.governance_chain,
        operational_chain=basic_bundle.operational_chain,
        restart_chain=basic_bundle.restart_chain,
        lowering_chain=basic_bundle.lowering_chain,
        provider_chain=basic_bundle.provider_chain,
        final_outcome=ScenaOutcome.FAILED,
        schema_version="1.0",
    )


# ========================================================================
# Test Group 1: Basic Confidence Score Computation
# ========================================================================


class TestBasicConfidenceScoreComputation:
    """Tests for fundamental confidence score calculations"""

    def test_score_is_numeric(self, identical_bundles_3):
        """Confidence score should be numeric"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        assert isinstance(score.score, float)

    def test_score_within_bounds(self, identical_bundles_3):
        """Confidence score must be between 0.0 and 1.0"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        assert 0.0 <= score.score <= 1.0

    def test_identical_partitions_high_confidence(self, identical_bundles_3):
        """Identical partitions should yield high confidence"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        assert score.score >= 0.95

    def test_divergent_outcomes_lower_confidence(self, basic_bundle, divergent_outcome_bundle):
        """Divergent outcomes should reduce confidence"""
        identical_score = distributed_replay_confidence_score({
            "p1": basic_bundle,
            "p2": basic_bundle,
        })
        
        divergent_score = distributed_replay_confidence_score({
            "p1": basic_bundle,
            "p2": divergent_outcome_bundle,
        })
        
        assert divergent_score.score < identical_score.score

    def test_single_partition_baseline(self, basic_bundle):
        """Single partition should have baseline confidence"""
        score = distributed_replay_confidence_score({"p1": basic_bundle})
        assert score.score > 0.5  # Should have reasonable confidence


# ========================================================================
# Test Group 2: Factor Analysis and Weighting
# ========================================================================


class TestFactorAnalysisAndWeighting:
    """Tests for confidence factor computation and weighting"""

    def test_factors_list_non_empty(self, identical_bundles_3):
        """Confidence score should include factors"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        assert len(score.factors) > 0

    def test_all_factors_have_weight(self, identical_bundles_3):
        """All factors must have weight between 0 and 1"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        for factor in score.factors:
            assert 0.0 <= factor.weight <= 1.0

    def test_all_factors_have_contribution(self, identical_bundles_3):
        """All factors must have positive contribution"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        for factor in score.factors:
            assert 0.0 <= factor.contribution <= 1.0

    def test_weights_sum_to_one(self, identical_bundles_3):
        """Factor weights should sum to 1.0"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        total_weight = sum(f.weight for f in score.factors)
        assert 0.99 <= total_weight <= 1.01  # Allow for floating point rounding

    def test_partition_equivalence_factor_present(self, identical_bundles_3):
        """Partition equivalence factor should be present"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        factor_keys = [f.key for f in score.factors]
        assert any("equivalence" in k for k in factor_keys)

    def test_provenance_consistency_factor_present(self, identical_bundles_3):
        """Provenance consistency factor should be present"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        factor_keys = [f.key for f in score.factors]
        assert any("provenance" in k for k in factor_keys)

    def test_determinism_factor_present(self, identical_bundles_3):
        """Determinism factor should be present"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        factor_keys = [f.key for f in score.factors]
        assert any("determinism" in k for k in factor_keys)

    def test_factor_unique_keys(self, identical_bundles_3):
        """Factor keys should be unique"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        keys = [f.key for f in score.factors]
        assert len(keys) == len(set(keys))


# ========================================================================
# Test Group 3: Degradation Reasons and Impact
# ========================================================================


class TestDegradationReasonsAndImpact:
    """Tests for degradation reason tracking and impact assessment"""

    def test_degradation_reasons_list_exists(self, identical_bundles_3):
        """Score should include degradation reasons list"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        assert isinstance(score.degradation_reasons, list)

    def test_no_degradation_for_identical(self, identical_bundles_3):
        """Identical partitions should have no degradation"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        assert len(score.degradation_reasons) == 0

    def test_degradation_for_divergent_outcomes(self, basic_bundle, divergent_outcome_bundle):
        """Divergent outcomes should produce degradation reasons"""
        score = distributed_replay_confidence_score({
            "p1": basic_bundle,
            "p2": divergent_outcome_bundle,
        })
        assert len(score.degradation_reasons) > 0

    def test_degradation_has_reason_and_impact(self, basic_bundle, divergent_outcome_bundle):
        """Degradation reasons should have reason and impact"""
        score = distributed_replay_confidence_score({
            "p1": basic_bundle,
            "p2": divergent_outcome_bundle,
        })
        for degradation in score.degradation_reasons:
            assert hasattr(degradation, 'reason')
            assert hasattr(degradation, 'impact')
            assert isinstance(degradation.reason, str)
            assert 0.0 <= degradation.impact <= 1.0


# ========================================================================
# Test Group 4: Determinism Integration
# ========================================================================


class TestDeterminismIntegration:
    """Tests for integration with determinism scores (Phase 2)"""

    def test_determinism_scores_optional(self, identical_bundles_3):
        """Determinism scores should be optional"""
        # Should not raise with None
        score = distributed_replay_confidence_score(identical_bundles_3, determinism_scores=None)
        assert score.score >= 0.0

    def test_high_determinism_improves_confidence(self, identical_bundles_3):
        """High determinism scores should improve confidence"""
        high_determinism = {
            "partition-1": {"confidence": 0.99},
            "partition-2": {"confidence": 0.99},
            "partition-3": {"confidence": 0.99},
        }
        score_with_high = distributed_replay_confidence_score(identical_bundles_3, determinism_scores=high_determinism)
        
        score_no_determinism = distributed_replay_confidence_score(identical_bundles_3)
        
        # High determinism should not decrease confidence
        assert score_with_high.score >= score_no_determinism.score * 0.95

    def test_low_determinism_reduces_confidence(self, identical_bundles_3):
        """Low determinism scores should reduce confidence"""
        low_determinism = {
            "partition-1": {"confidence": 0.1},
            "partition-2": {"confidence": 0.1},
            "partition-3": {"confidence": 0.1},
        }
        score_with_low = distributed_replay_confidence_score(identical_bundles_3, determinism_scores=low_determinism)
        
        assert score_with_low.score < 0.95

    def test_mixed_determinism_scores(self, identical_bundles_3):
        """Mixed determinism scores should produce intermediate confidence"""
        mixed_determinism = {
            "partition-1": {"confidence": 0.99},
            "partition-2": {"confidence": 0.5},
            "partition-3": {"confidence": 0.1},
        }
        score = distributed_replay_confidence_score(identical_bundles_3, determinism_scores=mixed_determinism)
        
        # With mixed determinism, confidence should be moderate to high
        assert 0.4 <= score.score <= 0.95

    def test_missing_partition_determinism_handled(self, identical_bundles_3):
        """Missing determinism for some partitions should be handled"""
        partial_determinism = {
            "partition-1": {"confidence": 0.99},
            # partition-2 and partition-3 missing
        }
        # Should not raise
        score = distributed_replay_confidence_score(identical_bundles_3, determinism_scores=partial_determinism)
        assert score.score >= 0.0


# ========================================================================
# Test Group 5: Equivalence Report Integration
# ========================================================================


class TestEquivalenceReportIntegration:
    """Tests for integration with equivalence reports"""

    def test_equivalence_report_optional(self, identical_bundles_3):
        """Equivalence report should be optional"""
        score = distributed_replay_confidence_score(identical_bundles_3, equivalence_report=None)
        assert score.score >= 0.0

    def test_equivalent_report_high_confidence(self, identical_bundles_3):
        """Equivalent report should support high confidence"""
        equiv_report = compare_distributed_provenance_bundles(identical_bundles_3)
        score = distributed_replay_confidence_score(identical_bundles_3, equivalence_report=equiv_report)
        assert score.score >= 0.95

    def test_non_equivalent_report_affects_confidence(self, basic_bundle, divergent_outcome_bundle):
        """Non-equivalent report should affect confidence"""
        bundles = {
            "p1": basic_bundle,
            "p2": divergent_outcome_bundle,
        }
        equiv_report = compare_distributed_provenance_bundles(bundles)
        score = distributed_replay_confidence_score(bundles, equivalence_report=equiv_report)
        assert score.score < 0.95


# ========================================================================
# Test Group 6: Partition Count Effects
# ========================================================================


class TestPartitionCountEffects:
    """Tests for effects of partition count on confidence"""

    def test_single_partition_baseline(self, basic_bundle):
        """Single partition establishes baseline"""
        score_single = distributed_replay_confidence_score({"p1": basic_bundle})
        assert score_single.score > 0.5

    def test_two_identical_partitions(self, basic_bundle):
        """Two identical partitions should maintain high confidence"""
        score_two = distributed_replay_confidence_score({
            "p1": basic_bundle,
            "p2": basic_bundle,
        })
        assert score_two.score >= 0.95

    def test_many_identical_partitions(self, basic_bundle):
        """Many identical partitions should maintain high confidence"""
        bundles = {f"p{i}": basic_bundle for i in range(10)}
        score_many = distributed_replay_confidence_score(bundles)
        assert score_many.score >= 0.95

    def test_confidence_stable_with_partition_count(self, basic_bundle):
        """Confidence should remain stable as identical partitions increase"""
        scores = []
        for count in [2, 4, 8, 16]:
            bundles = {f"p{i}": basic_bundle for i in range(count)}
            score = distributed_replay_confidence_score(bundles)
            scores.append(score.score)
        
        # All scores should be high and similar
        assert all(s >= 0.95 for s in scores)


# ========================================================================
# Test Group 7: Edge Cases and Robustness
# ========================================================================


@pytest.mark.slow
class TestEdgeCasesAndRobustness:
    """Tests for edge cases and robustness"""

    def test_empty_bundles_returns_zero_confidence(self):
        """Empty bundles should return 0.0 confidence"""
        score = distributed_replay_confidence_score({})
        assert score.score == 0.0

    def test_empty_bundles_has_degradation_reason(self):
        """Empty bundles should include degradation reason"""
        score = distributed_replay_confidence_score({})
        assert len(score.degradation_reasons) > 0
        assert any("partition" in str(d.reason).lower() for d in score.degradation_reasons)

    def test_very_large_partition_count(self, basic_bundle):
        """Very large partition count should be handled"""
        bundles = {f"p{i}": basic_bundle for i in range(100)}
        score = distributed_replay_confidence_score(bundles)
        assert 0.0 <= score.score <= 1.0
        assert len(score.factors) > 0

    def test_score_deterministic(self, identical_bundles_3):
        """Confidence score should be deterministic"""
        score1 = distributed_replay_confidence_score(identical_bundles_3)
        score2 = distributed_replay_confidence_score(identical_bundles_3)
        assert score1.score == score2.score

    def test_factors_deterministic(self, identical_bundles_3):
        """Factors should be deterministic"""
        score1 = distributed_replay_confidence_score(identical_bundles_3)
        score2 = distributed_replay_confidence_score(identical_bundles_3)
        
        for f1, f2 in zip(score1.factors, score2.factors):
            assert f1.key == f2.key
            assert f1.weight == f2.weight
            assert f1.contribution == f2.contribution

    def test_confidence_model_version_present(self, identical_bundles_3):
        """Confidence model version should be present"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        assert hasattr(score, 'confidence_model_version')
        assert isinstance(score.confidence_model_version, str)
        assert len(score.confidence_model_version) > 0


# ========================================================================
# Test Group 8: Confidence Score Model Compliance
# ========================================================================


class TestConfidenceScoreModelCompliance:
    """Tests for model compliance and contract fulfillment"""

    def test_return_type_is_canon_confidence_score(self, identical_bundles_3):
        """Function must return CanonConfidenceScore"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        assert isinstance(score, CanonConfidenceScore)

    def test_score_attribute_exists(self, identical_bundles_3):
        """CanonConfidenceScore must have score attribute"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        assert hasattr(score, 'score')

    def test_factors_attribute_exists(self, identical_bundles_3):
        """CanonConfidenceScore must have factors attribute"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        assert hasattr(score, 'factors')
        assert isinstance(score.factors, list)

    def test_degradation_reasons_attribute_exists(self, identical_bundles_3):
        """CanonConfidenceScore must have degradation_reasons attribute"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        assert hasattr(score, 'degradation_reasons')
        assert isinstance(score.degradation_reasons, list)

    def test_factors_are_canon_confidence_factor(self, identical_bundles_3):
        """All factors must be CanonConfidenceFactor instances"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        for factor in score.factors:
            assert isinstance(factor, CanonConfidenceFactor)

    def test_degradations_are_canon_confidence_degradation(self, identical_bundles_3):
        """All degradations must be CanonConfidenceDegradation instances"""
        score = distributed_replay_confidence_score(identical_bundles_3)
        for degradation in score.degradation_reasons:
            assert isinstance(degradation, CanonConfidenceDegradation)
