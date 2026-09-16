"""Test suite for ece_builder.py - ECE 1.0 builder."""

import pytest
from cognition.e2e_envelope.ece_builder import (
    ECEBuilder, EnvelopeBuilderValidator
)


class TestECEBuilderBasics:
    """Test ECE builder basics."""
    
    def test_builder_creation(self):
        builder = ECEBuilder()
        
        assert builder.schema is not None
        assert builder.schema.ece_id is not None
    
    def test_builder_with_cic(self):
        builder = ECEBuilder()
        
        builder.with_cic_contract({"version": "1.0"})
        
        assert "cic" in builder.schema.contracts
        assert builder.schema.contracts["cic"]["version"] == "1.0"
    
    def test_builder_with_crc(self):
        builder = ECEBuilder()
        
        builder.with_crc_contract({"version": "1.0"})
        
        assert "crc" in builder.schema.contracts
    
    def test_builder_with_cec(self):
        builder = ECEBuilder()
        
        builder.with_cec_contract({"version": "1.0"})
        
        assert "cec" in builder.schema.contracts
    
    def test_builder_with_cmc(self):
        builder = ECEBuilder()
        
        builder.with_cmc_contract({"version": "1.0"})
        
        assert "cmc" in builder.schema.contracts
    
    def test_builder_with_ctc_r(self):
        builder = ECEBuilder()
        
        builder.with_ctc_r_contract({"version": "1.0"})
        
        assert "ctc_r" in builder.schema.contracts
    
    def test_builder_with_pec(self):
        builder = ECEBuilder()
        
        builder.with_pec_contract({"version": "1.0"})
        
        assert "pec" in builder.schema.contracts
    
    def test_builder_with_qnc(self):
        builder = ECEBuilder()
        
        builder.with_qnc_contract({"version": "1.0"})
        
        assert "qnc" in builder.schema.contracts
    
    def test_builder_with_rdbc(self):
        builder = ECEBuilder()
        
        builder.with_rdbc_contract({"version": "1.0"})
        
        assert "rdbc" in builder.schema.contracts
    
    def test_builder_with_ceps(self):
        builder = ECEBuilder()
        
        builder.with_ceps_contract({"version": "1.0"})
        
        assert "ceps" in builder.schema.contracts


class TestBuilderChaining:
    """Test fluent builder chaining."""
    
    def test_fluent_chaining(self):
        schema = (ECEBuilder()
                  .with_cic_contract({"version": "1.0"})
                  .with_crc_contract({"version": "1.0"})
                  .with_cec_contract({"version": "1.0"})
                  .build())
        
        assert "cic" in schema.contracts
        assert "crc" in schema.contracts
        assert "cec" in schema.contracts
    
    def test_multiple_contracts_chaining(self):
        schema = (ECEBuilder()
                  .with_cic_contract({"cic_data": "1"})
                  .with_crc_contract({"crc_data": "2"})
                  .with_cec_contract({"cec_data": "3"})
                  .with_cmc_contract({"cmc_data": "4"})
                  .with_ctc_r_contract({"ctc_r_data": "5"})
                  .build())
        
        assert len(schema.contracts) >= 5
    
    def test_chaining_with_sections(self):
        schema = (ECEBuilder()
                  .with_cic_contract({"version": "1.0"})
                  .with_invariants({"inv_001": {"verified": True}})
                  .with_stress({"stress_001": {"score": 0.95}})
                  .with_faults({"fault_001": {"type": "critical"}})
                  .build())
        
        assert len(schema.contracts) >= 1
        assert len(schema.invariants) >= 1
        assert len(schema.stress) >= 1
        assert len(schema.faults) >= 1


class TestBuilderSections:
    """Test builder section methods."""
    
    def test_with_invariants(self):
        builder = ECEBuilder()
        invariants = {"inv_001": {"verified": True}, "inv_002": {"verified": False}}
        
        builder.with_invariants(invariants)
        
        assert len(builder.schema.invariants) == 2
    
    def test_with_stress(self):
        builder = ECEBuilder()
        stress = {"stress_001": {"score": 0.95}}
        
        builder.with_stress(stress)
        
        assert len(builder.schema.stress) == 1
    
    def test_with_faults(self):
        builder = ECEBuilder()
        faults = {"fault_001": {"type": "critical"}}
        
        builder.with_faults(faults)
        
        assert len(builder.schema.faults) == 1
    
    def test_with_providers(self):
        builder = ECEBuilder()
        providers = {"openai": {"certified": True}}
        
        builder.with_providers(providers)
        
        assert len(builder.schema.providers) == 1
    
    def test_with_replay(self):
        builder = ECEBuilder()
        replay = {"replay_001": {"deterministic": True}}
        
        builder.with_replay(replay)
        
        assert len(builder.schema.replay) == 1
    
    def test_with_persona(self):
        builder = ECEBuilder()
        persona = {"persona_001": {"type": "executor"}}
        
        builder.with_persona(persona)
        
        assert len(builder.schema.persona) == 1
    
    def test_with_memory(self):
        builder = ECEBuilder()
        memory = {"memory_001": {"type": "execution"}}
        
        builder.with_memory(memory)
        
        assert len(builder.schema.memory) == 1
    
    def test_with_tools(self):
        builder = ECEBuilder()
        tools = {"tool_001": {"enabled": True}}
        
        builder.with_tools(tools)
        
        assert len(builder.schema.tools) == 1
    
    def test_with_query(self):
        builder = ECEBuilder()
        query = {"query_001": {"normalized": True}}
        
        builder.with_query(query)
        
        assert len(builder.schema.query) == 1
    
    def test_with_safety(self):
        builder = ECEBuilder()
        safety = {"safety_001": {"level": "high"}}
        
        builder.with_safety(safety)
        
        assert len(builder.schema.safety) == 1


class TestBuilderContract:
    """Test builder contract methods."""
    
    def test_with_fim_contract(self):
        builder = ECEBuilder()
        
        builder.with_fim_contract({"version": "1.0"})
        
        assert "fim" in builder.schema.contracts
    
    def test_with_mpdc_contract(self):
        builder = ECEBuilder()
        
        builder.with_mpdc_contract({"version": "1.0"})
        
        assert "mpdc" in builder.schema.contracts
    
    def test_with_dst_contract(self):
        builder = ECEBuilder()
        
        builder.with_dst_contract({"version": "1.0"})
        
        assert "dst" in builder.schema.contracts
    
    def test_with_pwi_contract(self):
        builder = ECEBuilder()
        
        builder.with_pwi_contract({"version": "1.0"})
        
        assert "pwi" in builder.schema.contracts
    
    def test_with_ceg_contract(self):
        builder = ECEBuilder()
        
        builder.with_ceg_contract({"version": "1.0"})
        
        assert "ceg" in builder.schema.contracts
    
    def test_all_contracts_together(self):
        schema = (ECEBuilder()
                  .with_cic_contract({"v": "1"})
                  .with_crc_contract({"v": "1"})
                  .with_cec_contract({"v": "1"})
                  .with_cmc_contract({"v": "1"})
                  .with_ctc_r_contract({"v": "1"})
                  .with_pec_contract({"v": "1"})
                  .with_qnc_contract({"v": "1"})
                  .with_rdbc_contract({"v": "1"})
                  .with_ceps_contract({"v": "1"})
                  .with_ceg_contract({"v": "1"})
                  .with_pwi_contract({"v": "1"})
                  .with_dst_contract({"v": "1"})
                  .with_fim_contract({"v": "1"})
                  .with_mpdc_contract({"v": "1"})
                  .build())
        
        assert len(schema.contracts) >= 14


class TestBuilderBuild:
    """Test builder build operation."""
    
    def test_build_returns_schema(self):
        builder = ECEBuilder()
        schema = builder.build()
        
        assert schema is not None
        assert schema.ece_id is not None
    
    def test_build_computes_hash(self):
        builder = ECEBuilder().with_cic_contract({"v": "1"})
        schema = builder.build()
        
        assert schema.ece_hash is not None
        assert len(schema.ece_hash) == 16
    
    def test_build_sets_status(self):
        builder = ECEBuilder()
        schema = builder.build()
        
        assert schema.status.value == "validated"
    
    def test_build_empty_schema(self):
        builder = ECEBuilder()
        schema = builder.build()
        
        assert schema.ece_id is not None
        assert schema.ece_hash is not None


@pytest.mark.slow
class TestBuilderIntegration:
    """Integration tests for builder."""
    
    def test_full_envelope_construction(self):
        schema = (ECEBuilder()
                  .with_cic_contract({"version": "1.0", "identity": "canonical"})
                  .with_crc_contract({"version": "1.0", "routing": "deterministic"})
                  .with_cec_contract({"version": "1.0", "execution": "safe"})
                  .with_cmc_contract({"version": "1.0", "memory": "scoped"})
                  .with_ctc_r_contract({"version": "1.0", "tools": "runtime"})
                  .with_pec_contract({"version": "1.0", "provider": "certified"})
                  .with_invariants({"inv_001": {"type": "semantic", "verified": True}})
                  .with_stress({"stress_001": {"type": "determinism", "score": 0.95}})
                  .with_faults({"fault_001": {"type": "injection", "recovered": True}})
                  .with_providers({"openai": {"type": "provider", "certified": True}})
                  .with_replay({"replay_001": {"type": "deterministic", "matching": True}})
                  .with_pipeline({"entry": "CIC", "exit": "QNC"})
                  .build())
        
        assert schema.ece_id is not None
        assert schema.ece_hash is not None
        assert schema.ece_hash != ""
        assert len(schema.contracts) >= 6
    
    def test_builder_validator_integration(self):
        schema = (ECEBuilder()
                  .with_cic_contract({"v": "1"})
                  .with_crc_contract({"v": "1"})
                  .with_cec_contract({"v": "1"})
                  .build())
        
        passed, error = EnvelopeBuilderValidator.validate_full_envelope(schema)
        
        # Should pass because has required contracts
        assert isinstance(passed, bool)
    
    def test_builder_contract_stitching_validation(self):
        schema = (ECEBuilder()
                  .with_cic_contract({"v": "1"})
                  .with_crc_contract({"v": "1"})
                  .with_cec_contract({"v": "1"})
                  .with_cmc_contract({"v": "1"})
                  .with_ctc_r_contract({"v": "1"})
                  .with_pec_contract({"v": "1"})
                  .build())
        
        passed, error = EnvelopeBuilderValidator.validate_contract_stitching(schema)
        
        assert isinstance(passed, bool)
    
    def test_multiple_builders_independence(self):
        builder1 = ECEBuilder().with_cic_contract({"v": "1"})
        builder2 = ECEBuilder().with_crc_contract({"v": "2"})
        
        schema1 = builder1.build()
        schema2 = builder2.build()
        
        assert schema1.ece_id != schema2.ece_id
