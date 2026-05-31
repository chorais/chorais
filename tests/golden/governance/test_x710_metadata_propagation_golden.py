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

render_x710_metadata_propagation_snapshot = MODULE.render_x710_metadata_propagation_snapshot


EXPECTED_SNAPSHOT = """{
  "effective_builder": {
    "federation": {
      "conflict_policy": "local-default",
      "extension_points": [],
      "federation_boundary": "local",
      "governance_schema_version": "chorais-governance:1.0.0",
      "precedence_policy": "local-default",
      "source_id": "effective_ir:governor:registry_overlay",
      "source_lineage": [
        "effective_ir:governor:registry_overlay"
      ],
      "source_type": "scena",
      "source_uri": "effective_ir://effective_ir_scena_registry_merge/registry_overlay",
      "trust_level": "trusted"
    },
    "governance_extensions": {
      "governance_schema_version": "chorais-governance:1.0.0",
      "layer": "scena_overlay",
      "overlay_depth": 0,
      "precedence_layer": null,
      "source_type": "scena"
    },
    "shim_codes": []
  },
  "federation_merge": {
    "merge_points": [
      "overlay_merge:workspace"
    ],
    "source_id": "workspace:core.Analyst@1.0",
    "source_lineage": [
      "stdlib:core.Analyst@1.0",
      "workspace:core.Analyst@1.0"
    ],
    "source_type": "workspace"
  },
  "loader_persona": {
    "federation": {
      "source_id": "stdlib:core.Analyst@1.0",
      "source_lineage": [
        "stdlib:core.Analyst@1.0"
      ],
      "source_type": "stdlib",
      "trust_level": "local"
    },
    "governance_extensions": {
      "governance_schema_version": "chorais-governance:1.0.0",
      "layer": "stdlib",
      "overlay_depth": 0,
      "precedence_layer": null,
      "source_type": "stdlib"
    },
    "provenance": {
      "import_chain": [
        "stdlib:standard_library/personas/core/analyst/1.0.0/analyst.chord"
      ],
      "source": "stdlib",
      "source_type": "loader"
    }
  }
}
"""


class TestX710MetadataPropagationGolden(unittest.TestCase):
    def test_metadata_propagation_snapshot_matches_expected(self) -> None:
        self.assertEqual(render_x710_metadata_propagation_snapshot(), EXPECTED_SNAPSHOT)


if __name__ == "__main__":
    unittest.main()