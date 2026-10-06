import pytest
from chord.parser.ast import parse_chord_text
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.raising import raise_chord_file

TEST_CHORD_SCENA_INHERITANCE = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > BaseFlow@1.0 {
    run { chorus: Suite@1.0 }
    metadata {
        owner: "platform-team"
        default_timeout: 30
    }

    providers {
        llm: { provider: "openai-gpt4" }
    }

    stage Start {
        tool greet_user(text: "hello", provider_id: "llm")
        goto End
    }

    stage End {}
}

scena > ChildFlow@1.0 extends BaseFlow@1.0 {
    metadata {
        owner: "support-team"
    }

    providers {
        llm: { provider: "openai-gpt4o" }
        search: { provider: "google" }
    }

    stage Start {
        tool greet_user(text: "hi there", provider_id: "llm")
        goto End
    }

    stage Escalate {
        tool escalate_to_human(reason: "manual", provider_id: "internal")
        goto End
    }
}
"""

def test_h3_scena_inheritance_origins_and_traces():
    # 1. Parse
    ast = parse_chord_text(TEST_CHORD_SCENA_INHERITANCE)
    
    # 2. Build IR (includes ScenaMerger)
    builder = IRBuilder()
    file_ir = builder.build_file_ir(ast)
    
    # Verify ChildFlow extends BaseFlow
    assert "ChildFlow@1.0" in file_ir.scenas
    child_ir = file_ir.scenas["ChildFlow@1.0"]
    assert child_ir.extends == "BaseFlow@1.0"
    
    # 3. Build EffectiveIR
    effective_builder = EffectiveIRBuilder(file_ir)
    class MockRegistry:
        def __init__(self): self.choruses = {"Suite@1.0": {}}
        def get_chorus(self, key): return {} if key == "Suite@1.0" else None


    child_eff = effective_builder.build_scena_effective_ir(child_ir, MockRegistry())
    
    # Check origins propagation
    assert child_eff.origins["metadata.default_timeout"] == "extends:BaseFlow@1.0"
    assert child_eff.origins["metadata.owner"] == "fragment:0" # Fragment overridden
    assert child_eff.origins["providers.search"] == "fragment:0"
    assert child_eff.origins["providers.llm"] == "fragment:0"
    assert child_eff.origins["stages.End"] == "extends:BaseFlow@1.0"
    assert child_eff.origins["stages.Start"] == "fragment:0"
    
    # Check stage/transition origins
    end_stage = next(s for s in child_eff.stages.values() if s.name == "End")
    start_stage = next(s for s in child_eff.stages.values() if s.name == "Start")
    assert end_stage.origin == "extends:BaseFlow@1.0"
    assert start_stage.origin == "fragment:0"
    assert start_stage.transitions[0].origin == "fragment:0"

    # Check merge report
    assert child_eff.merge_report["parent_chain"] == ["BaseFlow@1.0"]
    assert "fragment:0" in child_eff.merge_report["fragment_order"]
    assert child_eff.merge_report["override_map"]["metadata.owner"] == "fragment:0"
    assert child_eff.merge_report["override_map"]["providers.llm"] == "fragment:0"
    assert child_eff.merge_report["override_map"]["stages.Start"] == "fragment:0"
    
    # Check traces
    traces = child_eff.inheritance_traces
    assert any(t["from_path"] == "extends:BaseFlow@1.0" and t["to_path"] == "fragment:0" and t["reason"] == "override" for t in traces)

def test_h3_scena_inheritance_round_trip():
    # Parse -> Build IR -> Raise -> string match
    ast = parse_chord_text(TEST_CHORD_SCENA_INHERITANCE)
    file_ir = IRBuilder().build_file_ir(ast)
    reconstructed = raise_chord_file(file_ir)
    
    assert "scena > ChildFlow@1.0 extends BaseFlow@1.0 {" in reconstructed
    assert "scena > BaseFlow@1.0 {" in reconstructed
    assert "owner: \"support-team\"" in reconstructed
    assert "owner: \"platform-team\"" in reconstructed


TEST_CHORD_SCENA_CONFLICT = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > BaseFlow@1.0 {
    run { chorus: Suite@1.0 }
    metadata {
        owner: "platform-team"
    }
}

scena > ChildFlow@1.0 extends BaseFlow@1.0 {
    metadata {
        owner: 42
    }
}
"""

def test_h3_scena_inheritance_conflict_visibility():
    ast = parse_chord_text(TEST_CHORD_SCENA_CONFLICT)
    builder = IRBuilder()
    file_ir = builder.build_file_ir(ast)
    
    child_ir = file_ir.scenas["ChildFlow@1.0"]
    
    assert len(child_ir.conflicts) == 1
    conflict = child_ir.conflicts[0]
    assert conflict["code"] == "SCENA_INHERITANCE_METADATA_TYPE_MISMATCH"
    assert conflict["key"] == "metadata.owner"
    
    # Effective IR should also carry this
    effective_builder = EffectiveIRBuilder(file_ir)
    class MockRegistry:
        def __init__(self): self.choruses = {"Suite@1.0": {}}
        def get_chorus(self, key): return {} if key == "Suite@1.0" else None


    child_eff = effective_builder.build_scena_effective_ir(child_ir, MockRegistry())
    
    assert len(child_eff.conflicts) == 1
    assert child_eff.conflicts[0]["code"] == "SCENA_INHERITANCE_METADATA_TYPE_MISMATCH"
