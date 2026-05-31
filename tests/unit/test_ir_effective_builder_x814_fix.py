"""
Patch script to fix test_ir_effective_builder.py for X.8.8.14 governance enforcement.

This file shows the required pattern for fixing tests after X.8.8.14 changes:
- All PersonaIR instances must have explicit profile_refs
- All ClusterIR instances must have explicit profile_refs  
- All ChordFileIR instances must include profiles= and postures= dicts
"""

from chord.ir.types import ChordFileIR, PersonaIR, ProfileDefinitionIR, StringIR

# Helper to create properly configured test personas
def create_test_persona(name: str = "Analyst", version: str = "1.0", **kwargs) -> PersonaIR:
    """Create a test persona with explicit governance profile."""
    return PersonaIR(
        name=name,
        version=version,
        cognition=kwargs.get("cognition", {}),
        config=kwargs.get("config", {}),
        profile_refs=["chorais@1.0"],  # X.8.8.14: Explicit governance required
    )

# Helper to create properly configured test file IR
def create_test_file_ir(
    personas: dict | None = None,
    clusters: dict | None = None,
    **kwargs
) -> ChordFileIR:
    """Create a test ChordFileIR with proper governance setup."""
    return ChordFileIR(
        personas=personas or {},
        clusters=clusters or {},
        assemblies=kwargs.get("assemblies", {}),
        profiles={
            "chorais@1.0": ProfileDefinitionIR(
                name="chorais",
                version="1.0",
                posture="raise-aligned@1.0",
            ),
            **kwargs.get("extra_profiles", {}),
        },
        postures={
            "raise-aligned@1.0": kwargs.get("posture_def", {}),
            **kwargs.get("extra_postures", {}),
        },
        expansions=kwargs.get("expansions", {}),
        choruses=kwargs.get("choruses", {}),
        scenas=kwargs.get("scenas", {}),
    )

# Example test case showing the pattern:
if __name__ == "__main__":
    # OLD PATTERN (broken with X.8.8.14):
    # persona_ir = PersonaIR(name="Analyst", version="1.0", cognition={}, config={})
    # file_ir = ChordFileIR(personas={"Analyst@1.0": persona_ir}, clusters={}, assemblies={})
    
    # NEW PATTERN (X.8.8.14):
    persona_ir = create_test_persona("Analyst")
    file_ir = create_test_file_ir(personas={"Analyst@1.0": persona_ir})
    
    print("✓ Test persona and file IR created successfully with X.8.8.14 governance enforcement")
