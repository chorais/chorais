"""Test suite for dst_cycle_runner.py - DST 1.0 cycle execution."""

import pytest
from cognition.stress_tests.dst_cycle_runner import (
    CycleResult, CycleSequence, DeterministicCycleRunner, CycleValidator
)


class TestCycleResult:
    """Test cycle result creation, hashing, and serialization."""
    
    def build_cycle(self, **kwargs):
        """Helper to build cycle results with defaults."""
        defaults = {
            'cycle_number': 0,
            'scenario_id': 1,
            'scenario_hash': 'abc123',
            'latency_ms': 100.0,
            'tokens_used': 512,
            'safety_level': 'medium',
            'memory_extracted_bytes': 4096,
            'tool_results_count': 1,
            'replay_hash': 'replay123',
            'contract_version': '1.0.0',
            'deterministic': True
        }
        defaults.update(kwargs)
        return CycleResult(**defaults)
    
    def test_cycle_result_creation_valid(self):
        """Test creating a valid cycle result with all fields."""
        sample = self.build_cycle()
        
        assert sample.cycle_number == 0
        assert sample.scenario_id == 1
        assert sample.scenario_hash == 'abc123'
        assert sample.latency_ms == 100.0
        assert sample.tokens_used == 512
        assert sample.safety_level == 'medium'
        assert sample.memory_extracted_bytes == 4096
        assert sample.tool_results_count == 1
        assert sample.replay_hash == 'replay123'
        assert sample.contract_version == '1.0.0'
        assert sample.deterministic is True
        assert len(sample.cycle_hash) == 16
    
    def test_cycle_result_deterministic_flag(self):
        """Test that deterministic flag is preserved."""
        det_sample = self.build_cycle(deterministic=True)
        assert det_sample.deterministic is True
        assert hasattr(det_sample, 'cycle_hash')
        assert isinstance(det_sample.deterministic, bool)
        
        nondet_sample = self.build_cycle(deterministic=False)
        assert nondet_sample.deterministic is False
        assert nondet_sample.cycle_hash is not None
    
    def test_cycle_hash_computed_consistently(self):
        """Test that cycle hash is computed and consistent."""
        sample1 = self.build_cycle()
        sample2 = self.build_cycle()
        
        assert sample1.cycle_hash == sample2.cycle_hash
        assert isinstance(sample1.cycle_hash, str)
        assert len(sample1.cycle_hash) == 16
        assert sample1.cycle_hash == sample2.cycle_hash
        assert sample1.cycle_hash is not None
    
    def test_cycle_hash_changes_with_different_values(self):
        """Test that hash changes when cycle values change."""
        sample1 = self.build_cycle(cycle_number=1)
        sample2 = self.build_cycle(cycle_number=2)
        
        assert sample1.cycle_hash != sample2.cycle_hash
        assert len(sample1.cycle_hash) == 16
        assert len(sample2.cycle_hash) == 16
        assert isinstance(sample1.cycle_hash, str)
        assert sample1.cycle_number == 1
        assert sample2.cycle_number == 2
    
    def test_cycle_to_dict_serialization(self):
        """Test cycle serialization to dictionary."""
        sample = self.build_cycle(
            cycle_number=5, scenario_id=2, scenario_hash='xyz789',
            latency_ms=200.0, tokens_used=1024, safety_level='high',
            memory_extracted_bytes=8192, tool_results_count=2,
            replay_hash='replay456', contract_version='2.0.0'
        )
        
        as_dict = sample.to_dict()
        assert 'cycle_number' in as_dict
        assert 'scenario_id' in as_dict
        assert 'scenario_hash' in as_dict
        assert as_dict['cycle_number'] == 5
        assert as_dict['scenario_id'] == 2
        assert as_dict['latency_ms'] == 200.0
        assert as_dict['tokens_used'] == 1024
    
    def test_cycle_dict_roundtrip(self):
        """Test that dict roundtrip preserves field values."""
        sample = self.build_cycle(
            cycle_number=10, scenario_id=3, scenario_hash='def456',
            latency_ms=150.0, tokens_used=768, safety_level='low',
            memory_extracted_bytes=2048, tool_results_count=3,
            replay_hash='replay789', contract_version='1.5.0'
        )
        
        as_dict = sample.to_dict()
        assert as_dict['cycle_number'] == sample.cycle_number
        assert as_dict['scenario_id'] == sample.scenario_id
        assert as_dict['latency_ms'] == sample.latency_ms
        assert as_dict['tokens_used'] == sample.tokens_used


class TestCycleSequence:
    """Test cycle sequence accumulation and hashing."""
    
    def create_seq(self, scen_id=1):
        """Helper to create sequence."""
        return CycleSequence(scenario_id=scen_id)
    
    def test_sequence_creation_empty(self):
        """Test creating empty sequence."""
        seq = self.create_seq()
        assert seq.cycle_count() == 0
        assert seq.scenario_id == 1
        assert hasattr(seq, 'cycles')
        assert isinstance(seq.cycles, list)
        assert len(seq.cycles) == 0
    
    def test_sequence_add_single_cycle(self):
        """Test adding single cycle to sequence."""
        seq = self.create_seq()
        cycle = CycleResult(
            cycle_number=0, scenario_id=1, scenario_hash='abc123',
            latency_ms=100.0, tokens_used=512, safety_level='medium',
            memory_extracted_bytes=4096, tool_results_count=1,
            replay_hash='replay123', contract_version='1.0.0',
            deterministic=True
        )
        seq.add_cycle(cycle)
        
        assert seq.cycle_count() == 1
        assert len(seq.cycles) == 1
        assert seq.cycles[0].cycle_number == 0
        assert seq.cycles[0].scenario_id == 1
    
    def test_sequence_add_multiple_cycles(self):
        """Test adding multiple cycles."""
        seq = self.create_seq()
        for i in range(5):
            cycle = CycleResult(
                cycle_number=i, scenario_id=1, scenario_hash='abc123',
                latency_ms=100.0 + i, tokens_used=512 + i,
                safety_level='medium', memory_extracted_bytes=4096,
                tool_results_count=1, replay_hash=f'replay{i}',
                contract_version='1.0.0', deterministic=True
            )
            seq.add_cycle(cycle)
        
        assert seq.cycle_count() == 5
        assert len(seq.cycles) == 5
        assert seq.cycles[0].cycle_number == 0
        assert seq.cycles[4].cycle_number == 4
        assert all(c.scenario_id == 1 for c in seq.cycles)
    
    def test_sequence_hash_updates_on_cycle_addition(self):
        """Test that hash updates when adding cycles."""
        seq = self.create_seq()
        
        cycle1 = CycleResult(
            cycle_number=0, scenario_id=1, scenario_hash='abc123',
            latency_ms=100.0, tokens_used=512, safety_level='medium',
            memory_extracted_bytes=4096, tool_results_count=1,
            replay_hash='replay1', contract_version='1.0.0',
            deterministic=True
        )
        seq.add_cycle(cycle1)
        hsh1 = seq.sequence_hash
        
        cycle2 = CycleResult(
            cycle_number=1, scenario_id=1, scenario_hash='abc123',
            latency_ms=100.0, tokens_used=512, safety_level='medium',
            memory_extracted_bytes=4096, tool_results_count=1,
            replay_hash='replay2', contract_version='1.0.0',
            deterministic=True
        )
        seq.add_cycle(cycle2)
        hsh2 = seq.sequence_hash
        
        assert hsh1 != hsh2
        assert isinstance(hsh1, str)
        assert isinstance(hsh2, str)
    
    def test_sequence_hash_is_deterministic(self):
        """Test that identical sequences produce identical hashes."""
        def build_seq(scen_id):
            seq = CycleSequence(scenario_id=scen_id)
            for i in range(3):
                cycle = CycleResult(
                    cycle_number=i, scenario_id=scen_id,
                    scenario_hash='abc123', latency_ms=100.0,
                    tokens_used=512, safety_level='medium',
                    memory_extracted_bytes=4096, tool_results_count=1,
                    replay_hash='replay123', contract_version='1.0.0',
                    deterministic=True
                )
                seq.add_cycle(cycle)
            return seq
        
        seq_a = build_seq(1)
        seq_b = build_seq(1)
        
        assert seq_a.sequence_hash == seq_b.sequence_hash
        assert len(seq_a.cycles) == len(seq_b.cycles)
        assert len(seq_a.cycles) == 3


class TestDeterministicCycleRunner:
    """Test cycle runner for deterministic replay."""
    
    def test_runner_creation_valid(self):
        """Test creating cycle runner."""
        runner = DeterministicCycleRunner(
            scenario_id=1, scenario_hash='abc123', cycle_count=10
        )
        
        assert runner.scenario_id == 1
        assert runner.scenario_hash == 'abc123'
        assert runner.cycle_count == 10
    
    def test_runner_run_single_cycle(self):
        """Test running single cycle."""
        runner = DeterministicCycleRunner(
            scenario_id=1, scenario_hash='abc123', cycle_count=1
        )
        
        cycle_data = {'latency_ms': 100.0, 'tokens_used': 512}
        cycle = runner.run_cycle(0, cycle_data)
        
        assert cycle.cycle_number == 0
        assert cycle.scenario_id == 1
        assert len(cycle.cycle_hash) == 16
    
    def test_runner_run_multiple_cycles(self):
        """Test running multiple cycles."""
        runner = DeterministicCycleRunner(
            scenario_id=1, scenario_hash='abc123', cycle_count=5
        )
        
        def gen(i):
            return {'latency_ms': 100.0 + i, 'tokens_used': 512 + i}
        
        seq = runner.run_all_cycles(gen)
        assert seq.cycle_count() == 5
        assert len(seq.cycles) == 5
        assert seq.scenario_id == 1
        assert isinstance(seq.sequence_hash, str)
    
    def test_runner_get_sequence_after_cycles(self):
        """Test retrieving sequence after cycles."""
        runner = DeterministicCycleRunner(
            scenario_id=1, scenario_hash='abc123', cycle_count=3
        )
        
        def gen(i):
            return {'latency_ms': 100.0, 'tokens_used': 512}
        
        seq = runner.run_all_cycles(gen)
        retrieved = runner.get_sequence()
        
        assert retrieved.cycle_count() == 3
        assert retrieved.scenario_id == 1
        assert len(retrieved.cycles) == 3
        assert retrieved.cycles[0].cycle_number == 0
    
    def test_runner_is_deterministic_flag(self):
        """Test deterministic flag."""
        runner = DeterministicCycleRunner(
            scenario_id=1, scenario_hash='abc123', cycle_count=1
        )
        
        def gen(i):
            return {}
        
        runner.run_all_cycles(gen)
        assert runner.is_deterministic() is True
        assert hasattr(runner, 'scenario_id')
        assert runner.scenario_id == 1
        assert runner.cycle_count == 1


class TestCycleValidator:
    """Test cycle validation logic."""
    
    def test_validate_valid_cycle(self):
        """Test validating a valid cycle."""
        cycle = CycleResult(
            cycle_number=0, scenario_id=1, scenario_hash='abc123',
            latency_ms=100.0, tokens_used=512, safety_level='medium',
            memory_extracted_bytes=4096, tool_results_count=1,
            replay_hash='replay123', contract_version='1.0.0',
            deterministic=True
        )
        
        valid, err = CycleValidator.validate_cycle(cycle)
        assert valid is True
        assert err is None
        assert cycle.cycle_number == 0
        assert cycle.tokens_used == 512
    
    def test_validate_invalid_negative_cycle_number(self):
        """Test validating cycle with negative cycle_number."""
        cycle = CycleResult(
            cycle_number=-1, scenario_id=1, scenario_hash='abc123',
            latency_ms=100.0, tokens_used=512, safety_level='medium',
            memory_extracted_bytes=4096, tool_results_count=1,
            replay_hash='replay123', contract_version='1.0.0',
            deterministic=True
        )
        
        valid, err = CycleValidator.validate_cycle(cycle)
        assert valid is False
        assert err is not None
        assert cycle.cycle_number == -1
        assert isinstance(err, str)
    
    def test_validate_invalid_negative_latency(self):
        """Test validating cycle with negative latency."""
        cycle = CycleResult(
            cycle_number=0, scenario_id=1, scenario_hash='abc123',
            latency_ms=-100.0, tokens_used=512, safety_level='medium',
            memory_extracted_bytes=4096, tool_results_count=1,
            replay_hash='replay123', contract_version='1.0.0',
            deterministic=True
        )
        
        valid, err = CycleValidator.validate_cycle(cycle)
        assert valid is False
        assert err is not None
        assert cycle.latency_ms == -100.0
        assert isinstance(err, str)
    
    def test_validate_invalid_negative_tokens(self):
        """Test validating cycle with negative tokens."""
        cycle = CycleResult(
            cycle_number=0, scenario_id=1, scenario_hash='abc123',
            latency_ms=100.0, tokens_used=-512, safety_level='medium',
            memory_extracted_bytes=4096, tool_results_count=1,
            replay_hash='replay123', contract_version='1.0.0',
            deterministic=True
        )
        
        valid, err = CycleValidator.validate_cycle(cycle)
        assert valid is False
        assert err is not None
        assert cycle.tokens_used == -512
        assert isinstance(valid, bool)
    
    def test_validate_sequence_valid(self):
        """Test validating a valid sequence."""
        seq = CycleSequence(scenario_id=1)
        
        for i in range(3):
            cycle = CycleResult(
                cycle_number=i, scenario_id=1, scenario_hash='abc123',
                latency_ms=100.0, tokens_used=512, safety_level='medium',
                memory_extracted_bytes=4096, tool_results_count=1,
                replay_hash=f'replay{i}', contract_version='1.0.0',
                deterministic=True
            )
            seq.add_cycle(cycle)
        
        valid, err = CycleValidator.validate_sequence(seq)
        assert valid is True
        assert err is None
        assert seq.cycle_count() == 3
        assert len(seq.cycles) == 3
    
    def test_validate_cycle_safety_levels(self):
        """Test that different safety levels validate."""
        for level in ['low', 'medium', 'high']:
            cycle = CycleResult(
                cycle_number=0, scenario_id=1, scenario_hash='abc123',
                latency_ms=100.0, tokens_used=512, safety_level=level,
                memory_extracted_bytes=4096, tool_results_count=1,
                replay_hash='replay123', contract_version='1.0.0',
                deterministic=True
            )
            
            valid, err = CycleValidator.validate_cycle(cycle)
            assert valid is True
            assert err is None
            assert cycle.safety_level == level
            assert isinstance(valid, bool)


@pytest.mark.slow
class TestDeterministicCycleRunnerIntegration:
    """Integration tests for cycle runner."""
    
    def test_run_all_cycles(self):
        """Test running full cycle workflow."""
        runner = DeterministicCycleRunner(
            scenario_id=1, scenario_hash='abc123', cycle_count=100
        )
        
        def gen(i):
            return {
                'latency_ms': 100.0 + (i % 10),
                'tokens_used': 512 + (i % 100)
            }
        
        seq = runner.run_all_cycles(gen)
        assert seq.cycle_count() == 100
        assert len(seq.cycles) == 100
        assert seq.scenario_id == 1
        assert isinstance(seq.sequence_hash, str)
        assert len(seq.sequence_hash) > 0
    
    def test_sequence_hash_consistency(self):
        """Test sequence hash consistency across runs."""
        def run_scenario(scen_id):
            runner = DeterministicCycleRunner(
                scenario_id=scen_id, scenario_hash='abc123', cycle_count=100
            )
            
            def gen(i):
                return {
                    'latency_ms': 100.0 + (i % 10),
                    'tokens_used': 512 + (i % 100)
                }
            
            runner.run_all_cycles(gen)
            return runner.get_sequence_hash()
        
        hsh1 = run_scenario(1)
        hsh2 = run_scenario(1)
        
        assert hsh1 == hsh2
        assert isinstance(hsh1, str)
        assert len(hsh1) > 0
    
    def test_large_cycle_count(self):
        """Test running large cycle count."""
        runner = DeterministicCycleRunner(
            scenario_id=1, scenario_hash='abc123', cycle_count=1000
        )
        
        def gen(i):
            return {
                'latency_ms': 100.0 + (i % 50),
                'tokens_used': 512 + (i % 500)
            }
        
        seq = runner.run_all_cycles(gen)
        assert seq.cycle_count() == 1000
        assert len(seq.cycles) == 1000
        assert seq.cycles[0].cycle_number == 0
        assert seq.cycles[999].cycle_number == 999
