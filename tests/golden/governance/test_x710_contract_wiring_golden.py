from __future__ import annotations

import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest


MODULE_PATH = Path(__file__).resolve().parents[1] / "x69_asset_generators.py"
SPEC = spec_from_file_location("x69_asset_generators", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load x69_asset_generators module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

render_x710_contract_wiring_snapshot = MODULE.render_x710_contract_wiring_snapshot
render_x710_contract_integration_summary = MODULE.render_x710_contract_integration_summary


EXPECTED_SNAPSHOT = """{
  "boundary_adapter": {
    "diagnostic_codes": [
      "federation.contract_shape"
    ],
    "metadata_extension_keys": [
      "federation_contract",
      "governance_contract",
      "precedence_contract",
      "provenance_contract",
      "security_contract",
      "shim_contract",
      "version_contract"
    ]
  },
  "discovery_ingestion": {
    "boundary_codes": [],
    "discovered_names": [
      "demo-provider"
    ],
    "federation_codes": [],
    "governance_codes": [],
    "shim_codes": [
      "X8701"
    ]
  },
  "effective_builder": {
    "boundary_codes": [
      "federation.contract_shape"
    ],
    "federation_keys": [
      "governor:legacy_shim_entry"
    ],
    "governance_keys": [],
    "shim_codes": [
      "X8701",
      "X8709"
    ]
  },
  "loader_boundary": {
    "boundary_codes": [
      "federation.contract_shape"
    ],
    "federation_keys": [
      "governor:legacy_overlay"
    ],
    "governance_keys": [
      "governor:legacy_overlay"
    ],
    "shim_codes": [
      "X8701",
      "X8709"
    ]
  },
  "runtime_hub": {
    "boundary_codes": [
      "X7CP90",
      "X7CP90",
      "X7F90",
      "X7F90",
      "X7G90",
      "X7G90",
      "X7P90",
      "X7P90",
      "X7R90",
      "X7R90",
      "X7S90",
      "X7S90"
    ],
    "categories": [
      "clusters",
      "memory",
      "personas",
      "pipe_chains",
      "pipes",
      "providers",
      "safety",
      "scenas",
      "tools",
      "workspace"
    ],
    "cluster_lookup_error": null,
    "cluster_personas": [
      "Analyst@1.0"
    ],
    "extra_category_present": true,
    "federation_keys": [
      "clusters:Review@1.0",
      "clusters:Review@1.0.0",
      "memory:vector",
      "personas:Analyst@1.0",
      "personas:Analyst@1.0.0",
      "providers:openai",
      "safety:content_filter",
      "tools:spellcheck"
    ],
    "governance_keys": [
      "clusters:Review@1.0",
      "clusters:Review@1.0.0",
      "memory:vector",
      "personas:Analyst@1.0",
      "personas:Analyst@1.0.0",
      "providers:openai",
      "safety:content_filter",
      "tools:spellcheck"
    ],
    "persona_lookup_error": null,
    "persona_lookup_keys": [
      "model",
      "provider"
    ]
  }
}
"""


class TestX710ContractWiringGolden(unittest.TestCase):
    def test_contract_wiring_snapshot_matches_expected(self) -> None:
        self.assertEqual(render_x710_contract_wiring_snapshot(), EXPECTED_SNAPSHOT)

    def test_contract_integration_summary_doc_matches_generator(self) -> None:
        target = (
            Path(__file__).resolve().parents[3]
            / "docs"
            / "governance"
            / "x6-x7-contract-integration-summary.md"
        )
        self.assertEqual(target.read_text(encoding="utf-8"), render_x710_contract_integration_summary())


if __name__ == "__main__":
    unittest.main()