from __future__ import annotations

import json
from pathlib import Path
import unittest

from chord.ir.effective_builder import EffectiveIRBuilder, GovernanceValidationError
from tests.fixtures.governance import (
    build_failure_file_ir,
    build_success_file_ir,
    diagnostics_payload,
    envelope_payload,
)


class _RegistryStub:
    def __init__(self, choruses: dict[str, object]) -> None:
        self.choruses = choruses

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, object]:
        return {}


class TestGovernanceGoldenExamplesX577(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.base = Path(__file__).resolve().parents[1] / "fixtures" / "governance" / "golden"

    def _load_json(self, rel_path: str) -> object:
        return json.loads((self.base / rel_path).read_text(encoding="utf-8"))

    def _load_lines(self, rel_path: str) -> list[str]:
        return (self.base / rel_path).read_text(encoding="utf-8").splitlines()

    def test_effective_ir_governance_envelope_golden_files(self) -> None:
        file_ir = build_success_file_ir()
        builder = EffectiveIRBuilder(file_ir)

        persona = builder.build_effective_persona(file_ir.personas["PersonaMulti@1.0"])
        cluster = builder.build_effective_cluster(file_ir.clusters["ClusterMulti@1.0"])
        assembly = builder.build_effective_assembly(file_ir.assemblies["AssemblyMain@1.0"])
        chorus = builder.build_chorus_effective_ir(file_ir.choruses["ChorusMain@1.0"])
        scena = builder.build_scena_effective_ir(
            file_ir.scenas["ScenaMain@1.0"],
            _RegistryStub({"ChorusMain@1.0": object()}),
        )

        self.assertEqual(
            envelope_payload(persona.governance_envelope),
            self._load_json("effective/persona_multi.json"),
        )
        self.assertEqual(
            envelope_payload(cluster.governance_envelope),
            self._load_json("effective/cluster_multi.json"),
        )
        self.assertEqual(
            envelope_payload(assembly.governance_envelope),
            self._load_json("effective/assembly_main.json"),
        )
        self.assertEqual(
            envelope_payload(chorus.governance_envelope),
            self._load_json("effective/chorus_main.json"),
        )
        self.assertEqual(
            envelope_payload(scena.governance_envelope),
            self._load_json("effective/scena_main.json"),
        )

    def test_diagnostics_golden_files(self) -> None:
        scenarios = {
            "unknown_profile": "diagnostics/unknown_profile.json",
            "conflicting_posture": "diagnostics/conflicting_posture.json",
            "requires_violation": "diagnostics/requires_violation.json",
            "forbids_violation": "diagnostics/forbids_violation.json",
            "unknown_posture": "diagnostics/unknown_posture.json",
        }

        for scenario, golden in scenarios.items():
            with self.subTest(scenario=scenario):
                file_ir = build_failure_file_ir(scenario)
                builder = EffectiveIRBuilder(file_ir)
                persona = file_ir.personas["PersonaFail@1.0"]
                with self.assertRaises(GovernanceValidationError) as ctx:
                    builder.build_effective_persona(persona)
                self.assertEqual(diagnostics_payload(ctx.exception), self._load_json(golden))

    def test_governance_merge_trace_golden(self) -> None:
        file_ir = build_success_file_ir()
        trace = EffectiveIRBuilder(file_ir).trace_governance_merge(file_ir.personas["PersonaMulti@1.0"])
        self.assertEqual(trace, self._load_lines("traces/merge_persona_multi.txt"))

    def test_posture_validation_trace_golden(self) -> None:
        file_ir = build_success_file_ir()
        trace = EffectiveIRBuilder(file_ir).trace_posture_validation(file_ir.personas["PersonaMulti@1.0"])
        self.assertEqual(trace, self._load_lines("traces/posture_persona_multi.txt"))


if __name__ == "__main__":
    unittest.main()
