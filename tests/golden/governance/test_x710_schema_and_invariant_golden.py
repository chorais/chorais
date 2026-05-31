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

render_x710_schema_and_invariant_snapshot = MODULE.render_x710_schema_and_invariant_snapshot
render_x710_updated_architecture_diagrams = MODULE.render_x710_updated_architecture_diagrams


EXPECTED_SNAPSHOT = """{
  "federation_schema": {
    "conflict_policy": "local-default",
    "extension_points": [],
    "federation_boundary": "local",
    "precedence_policy": "local-default",
    "source_id": "workspace:openai",
    "source_lineage": [
      "workspace:openai"
    ],
    "source_type": "workspace",
    "source_uri": "workspace://providers/openai.py",
    "trust_level": "local"
  },
  "governance_schema": {
    "extension_keys": [
      "governance_schema_version",
      "layer",
      "overlay_depth",
      "precedence_layer",
      "source_type"
    ],
    "pillar_names": [
      "behavioral",
      "capability",
      "compatibility",
      "envelope",
      "ethics",
      "forensics",
      "identity",
      "lifecycle"
    ]
  },
  "precedence_schema": {
    "layer": "workspace_overlay",
    "overlay_depth": 1,
    "override_flags": {
      "manual": true
    },
    "precedence_policy": "authoritative",
    "source_type": "workspace"
  },
  "registry_entry": {
    "field_names": [
      "adapter_config",
      "category",
      "created_at",
      "id",
      "metadata_extensions",
      "namespace",
      "updated_at",
      "version"
    ],
    "valid": true,
    "violations": []
  },
  "runtime_registry_protocol": {
    "method_names": [
      "capabilities",
      "get",
      "list"
    ]
  },
  "shim_schema": {
    "shim_deprecation_level": "info",
    "shim_lifecycle_stage": "active",
    "shim_override_flags": {
      "legacy": true
    },
    "shim_path": "execution.compat.provider_registry_shim",
    "shim_reason": "compatibility",
    "shim_source": "compat_shim",
    "shim_version": "1.0.0"
  }
}
"""


class TestX710SchemaAndInvariantGolden(unittest.TestCase):
    def test_schema_and_invariant_snapshot_matches_expected(self) -> None:
        self.assertEqual(render_x710_schema_and_invariant_snapshot(), EXPECTED_SNAPSHOT)

    def test_updated_architecture_doc_matches_generator(self) -> None:
        target = (
            Path(__file__).resolve().parents[3]
            / "docs"
            / "architecture"
            / "x6-x7-updated-governance-diagrams.md"
        )
        self.assertEqual(target.read_text(encoding="utf-8"), render_x710_updated_architecture_diagrams())


if __name__ == "__main__":
    unittest.main()