from __future__ import annotations

import dataclasses
import unittest

from chord.emitter import (
    emit_canonical,
    emit_developer,
    emit_file_canonical,
    emit_file_developer,
    emit_scena,
    emit_scena_developer,
)
from chord.ir.builder import IRBuilder
from chord.ir.types import (
    AllowIR,
    ArtifactPatternIR,
    BooleanIR,
    MapIR,
    ChordFileIR,
    DenyIR,
    DependencyIR,
    IngressEntryIR,
    IngressIR,
    MemoryConfigIR,
    MetadataIR,
    NumberIR,
    ProviderConfigIR,
    RegistryOverlayIR,
    ResourceCategoryIR,
    ResourcesIR,
    RunChorusIR,
    SafetyConfigIR,
    ScenaIR,
    StringIR,
)
from chord.parser.ast import parse_chord_text


def _minimal_scena(name: str = "Host", version: str = "1.0") -> ScenaIR:
    return ScenaIR(
        name=name,
        version=version,
        run=RunChorusIR(name="Suite", version="1.0"),
    )


def _full_scena() -> ScenaIR:
    return ScenaIR(
        name="HostContainer",
        version="2.0",
        resources=ResourcesIR(
            categories={
                "compute": ResourceCategoryIR(
                    name="compute",
                    entries={"cores": NumberIR(4), "threads": NumberIR(8)},
                ),
                "memory": ResourceCategoryIR(
                    name="memory",
                    entries={"limit": StringIR("8GB")},
                ),
                "gpu": ResourceCategoryIR(
                    name="gpu",
                    entries={"vram": StringIR("16GB")},
                ),
            }
        ),
        providers=ProviderConfigIR(
            values={
                "llm": MapIR(
                    entries={
                        "vendor": StringIR("openai"),
                        "model": StringIR("gpt-4"),
                    }
                )
            }
        ),
        memory=MemoryConfigIR(
            values={
                "backend": MapIR(
                    entries={
                        "kind": StringIR("redis"),
                        "ttl": StringIR("30m"),
                    }
                )
            }
        ),
        safety=SafetyConfigIR(
            values={
                "policy": MapIR(
                    entries={
                        "mode": StringIR("strict"),
                        "pii": BooleanIR(True),
                    }
                )
            }
        ),
        ingress=IngressIR(
            entries={
                "api": IngressEntryIR(
                    name="api",
                    fields={"entrypoint": StringIR("/api"), "exposure": StringIR("public")},
                ),
            }
        ),
        allow=AllowIR(
            patterns={
                "personas": [
                    ArtifactPatternIR(kind="personas", pattern="core.Researcher@1.0"),
                    ArtifactPatternIR(kind="personas", pattern="core.Analyst@1.0"),
                ],
            }
        ),
        deny=DenyIR(
            patterns={
                "personas": ArtifactPatternIR(kind="personas", pattern="secret.*"),
            }
        ),
        registry=RegistryOverlayIR(entries={"overlay_path": StringIR("overlays/team")}),
        run=RunChorusIR(name="MainSuite", version="1.0"),
        uses=[DependencyIR("persona", "Researcher", "1.0", "researcher")],
        metadata=MetadataIR(values={"owner": StringIR("platform")}),
    )


class TestScenaCanonicalEmitter(unittest.TestCase):
    def test_emit_scena_produces_valid_header(self):
        ir = _minimal_scena()
        rendered = emit_scena(ir)
        self.assertTrue(rendered.startswith("scena > Host@1.0 {"))

    def test_emit_scena_is_deterministic(self):
        ir = _full_scena()
        self.assertEqual(emit_scena(ir), emit_scena(ir))

    def test_emit_scena_no_comments_in_canonical(self):
        ir = _full_scena()
        rendered = emit_scena(ir)
        self.assertNotIn("//", rendered)

    def test_emit_scena_full_blocks_present(self):
        ir = _full_scena()
        rendered = emit_scena(ir)
        self.assertIn("resources {", rendered)
        self.assertIn("providers {", rendered)
        self.assertIn("memory {", rendered)
        self.assertIn("safety {", rendered)
        self.assertIn("ingress {", rendered)
        self.assertIn("allow {", rendered)
        self.assertIn("deny {", rendered)
        self.assertIn("registry {", rendered)
        self.assertIn("run {", rendered)
        self.assertIn("uses {", rendered)
        self.assertIn("metadata {", rendered)

    def test_emit_scena_block_order_is_canonical(self):
        ir = _full_scena()
        rendered = emit_scena(ir)
        idx_resources = rendered.index("resources {")
        idx_providers = rendered.index("providers {")
        idx_memory = rendered.index("memory {", idx_providers)
        idx_safety = rendered.index("safety {")
        idx_ingress = rendered.index("ingress {")
        idx_allow = rendered.index("allow {")
        idx_deny = rendered.index("deny {")
        idx_registry = rendered.index("registry {")
        idx_run = rendered.index("run {")
        idx_uses = rendered.index("uses {")
        idx_metadata = rendered.index("metadata {")
        self.assertLess(idx_resources, idx_providers)
        self.assertLess(idx_providers, idx_memory)
        self.assertLess(idx_memory, idx_safety)
        self.assertLess(idx_safety, idx_ingress)
        self.assertLess(idx_ingress, idx_allow)
        self.assertLess(idx_allow, idx_deny)
        self.assertLess(idx_deny, idx_registry)
        self.assertLess(idx_registry, idx_run)
        self.assertLess(idx_run, idx_uses)
        self.assertLess(idx_uses, idx_metadata)

    def test_emit_scena_resource_category_canonical_order(self):
        ir = ScenaIR(
            name="R",
            version="1.0",
            resources=ResourcesIR(
                categories={
                    "tokens": ResourceCategoryIR(name="tokens", entries={"max": NumberIR(1000)}),
                    "gpu": ResourceCategoryIR(name="gpu", entries={"count": NumberIR(1)}),
                    "compute": ResourceCategoryIR(name="compute", entries={"cores": NumberIR(2)}),
                }
            ),
        )
        rendered = emit_scena(ir)
        idx_compute = rendered.index("compute {")
        idx_gpu = rendered.index("gpu {")
        idx_tokens = rendered.index("tokens {")
        self.assertLess(idx_compute, idx_gpu)
        self.assertLess(idx_gpu, idx_tokens)

    def test_emit_scena_custom_categories_after_standard(self):
        ir = ScenaIR(
            name="R",
            version="1.0",
            resources=ResourcesIR(
                categories={
                    "custom.vpu": ResourceCategoryIR(name="custom.vpu", entries={"units": NumberIR(2)}),
                    "compute": ResourceCategoryIR(name="compute", entries={"cores": NumberIR(4)}),
                }
            ),
        )
        rendered = emit_scena(ir)
        idx_compute = rendered.index("compute {")
        idx_custom = rendered.index("custom.vpu {")
        self.assertLess(idx_compute, idx_custom)

    def test_emit_scena_artifact_pattern_single_is_string(self):
        ir = ScenaIR(
            name="A",
            version="1.0",
            deny=DenyIR(
                patterns={"personas": ArtifactPatternIR(kind="personas", pattern="secret.*")}
            ),
        )
        rendered = emit_scena(ir)
        self.assertIn('personas: "secret.*"', rendered)

    def test_emit_scena_artifact_pattern_list_is_array(self):
        ir = ScenaIR(
            name="A",
            version="1.0",
            allow=AllowIR(
                patterns={
                    "personas": [
                        ArtifactPatternIR(kind="personas", pattern="core.Researcher@1.0"),
                        ArtifactPatternIR(kind="personas", pattern="core.Analyst@1.0"),
                    ]
                }
            ),
        )
        rendered = emit_scena(ir)
        self.assertIn('personas: ["core.Researcher@1.0", "core.Analyst@1.0"]', rendered)

    def test_emit_scena_run_block_format(self):
        ir = _minimal_scena()
        rendered = emit_scena(ir)
        self.assertIn("run {", rendered)
        self.assertIn("chorus: Suite@1.0", rendered)

    def test_emit_scena_skips_empty_blocks(self):
        ir = _minimal_scena()
        rendered = emit_scena(ir)
        self.assertNotIn("resources {", rendered)
        self.assertNotIn("providers {", rendered)
        self.assertNotIn("ingress {", rendered)
        self.assertNotIn("allow {", rendered)
        self.assertNotIn("deny {", rendered)
        self.assertNotIn("registry {", rendered)
        self.assertNotIn("uses {", rendered)
        self.assertNotIn("metadata {", rendered)

    def test_emit_scena_uses_block_content(self):
        ir = _full_scena()
        rendered = emit_scena(ir)
        self.assertIn("persona Researcher@1.0 as researcher", rendered)

    def test_emit_scena_registry_entries_sorted(self):
        ir = ScenaIR(
            name="R",
            version="1.0",
            registry=RegistryOverlayIR(
                entries={
                    "z_path": StringIR("z"),
                    "a_path": StringIR("a"),
                }
            ),
        )
        rendered = emit_scena(ir)
        self.assertLess(rendered.index("a_path"), rendered.index("z_path"))


class TestScenaRoundTrip(unittest.TestCase):
    def _round_trip(self, ir: ScenaIR) -> ScenaIR:
        rendered = emit_scena(ir)
        text = f"assembly Stub@1.0 {{}}\nchorus > Stub@1.0 {{ assemblies {{ main Stub@1.0 }} }}\n{rendered}"
        file_ir = IRBuilder().build_file_ir(parse_chord_text(text))
        key = f"{ir.name}@{ir.version}"
        return file_ir.scenas[key]

    def test_round_trip_name_version(self):
        ir = _minimal_scena()
        rebuilt = self._round_trip(ir)
        self.assertEqual(rebuilt.name, "Host")
        self.assertEqual(rebuilt.version, "1.0")

    def test_round_trip_run_block(self):
        ir = _minimal_scena()
        rebuilt = self._round_trip(ir)
        self.assertEqual(rebuilt.run.name, "Suite")
        self.assertEqual(rebuilt.run.version, "1.0")

    def test_round_trip_resources(self):
        ir = ScenaIR(
            name="R",
            version="1.0",
            resources=ResourcesIR(
                categories={
                    "compute": ResourceCategoryIR(
                        name="compute", entries={"cores": NumberIR(4)}
                    )
                }
            ),
            run=RunChorusIR(name="S", version="1.0"),
        )
        rebuilt = self._round_trip(ir)
        self.assertIn("compute", rebuilt.resources.categories)
        self.assertEqual(rebuilt.resources.categories["compute"].entries["cores"], NumberIR(4))

    def test_round_trip_ingress(self):
        ir = ScenaIR(
            name="I",
            version="1.0",
            ingress=IngressIR(
                entries={
                    "api": IngressEntryIR(
                        name="api",
                        fields={"entrypoint": StringIR("/api"), "exposure": StringIR("public")},
                    )
                }
            ),
            run=RunChorusIR(name="S", version="1.0"),
        )
        rebuilt = self._round_trip(ir)
        self.assertIn("api", rebuilt.ingress.entries)
        self.assertEqual(rebuilt.ingress.entries["api"].fields["entrypoint"], StringIR("/api"))

    def test_round_trip_allow_deny_patterns(self):
        ir = ScenaIR(
            name="AD",
            version="1.0",
            allow=AllowIR(
                patterns={
                    "personas": [
                        ArtifactPatternIR(kind="personas", pattern="core.Researcher@1.0"),
                    ]
                }
            ),
            deny=DenyIR(
                patterns={"personas": ArtifactPatternIR(kind="personas", pattern="secret.*")}
            ),
            run=RunChorusIR(name="S", version="1.0"),
        )
        rebuilt = self._round_trip(ir)
        self.assertIn("personas", rebuilt.allow.patterns)
        self.assertIn("personas", rebuilt.deny.patterns)

    def test_round_trip_full(self):
        ir = _full_scena()
        rendered = emit_scena(ir)
        # Re-embed in file context and parse
        stub = "assembly Stub@1.0 {}\nchorus > Stub@1.0 { assemblies { main Stub@1.0 } }\n"
        file_ir = IRBuilder().build_file_ir(parse_chord_text(stub + rendered))
        self.assertIn("HostContainer@2.0", file_ir.scenas)
        rebuilt = file_ir.scenas["HostContainer@2.0"]
        self.assertEqual(rebuilt.run.name, "MainSuite")
        self.assertEqual(rebuilt.run.version, "1.0")
        self.assertEqual(rebuilt.metadata.values["owner"], StringIR("platform"))
        self.assertEqual(emit_scena(rebuilt), rendered)

    def test_round_trip_ir_equality(self):
        ir = _full_scena()
        rebuilt = self._round_trip(ir)
        # The rebuild path goes through build_file_ir + ScenaMerger, which annotates
        # pipeline-derived provenance on the rebuilt scena (H.3.3/Batch K norm):
        # fragment origins, merge report, and builder block presence. Compare the
        # structural fields exactly; pin the provenance annotations separately.
        pipeline_derived_fields = {"origins", "merge_report", "block_presence"}
        for field in dataclasses.fields(ScenaIR):
            if field.name in pipeline_derived_fields:
                continue
            self.assertEqual(
                getattr(rebuilt, field.name),
                getattr(ir, field.name),
                msg=f"round-trip mismatch on field {field.name}",
            )
        self.assertEqual(
            rebuilt.origins,
            {
                "metadata.owner": "fragment:0",
                "providers.llm": "fragment:0",
                "memory.backend": "fragment:0",
                "safety.policy": "fragment:0",
            },
        )
        self.assertEqual(rebuilt.merge_report["fragment_order"], ["fragment:0"])
        self.assertEqual(rebuilt.merge_report["parent_chain"], [])
        self.assertEqual(rebuilt.block_presence.get("metadata"), "explicit")


class TestScenaDeveloperEmitter(unittest.TestCase):
    def test_developer_emit_omits_scaffold_comments_for_missing_resources(self):
        ir = _minimal_scena()
        rendered = emit_scena_developer(ir)
        self.assertNotIn("# Resource requirements", rendered)

    def test_developer_emit_omits_scaffold_for_missing_providers(self):
        ir = _minimal_scena()
        rendered = emit_scena_developer(ir)
        self.assertNotIn("# Provider configuration", rendered)

    def test_developer_emit_omits_scaffold_for_missing_ingress(self):
        ir = _minimal_scena()
        rendered = emit_scena_developer(ir)
        self.assertNotIn("# Ingress definitions", rendered)

    def test_developer_emit_no_scaffold_when_blocks_present(self):
        ir = _full_scena()
        rendered = emit_scena_developer(ir)
        self.assertNotIn("# Resource requirements", rendered)
        self.assertNotIn("# Provider configuration", rendered)
        self.assertNotIn("# Ingress definitions", rendered)
        self.assertNotIn("# Run target", rendered)

    def test_developer_emit_has_section_spacing(self):
        ir = _full_scena()
        rendered = emit_scena_developer(ir)
        # Developer mode inserts blank lines between sections
        self.assertIn("\n\n", rendered)

    def test_developer_emit_scena_header(self):
        ir = _minimal_scena()
        rendered = emit_scena_developer(ir)
        self.assertTrue(rendered.startswith("scena > Host@1.0 {"))

    def test_developer_emit_via_emit_developer_dispatch(self):
        ir = _minimal_scena()
        rendered = emit_developer(ir)
        self.assertIn("scena > Host@1.0 {", rendered)
        self.assertNotIn("# Resource requirements", rendered)


class TestScenaFileLevelDispatch(unittest.TestCase):
    def _file_ir_with_scena(self) -> ChordFileIR:
        text = """
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}
scena > HostEnv@1.0 {
  resources {
    compute {
      cores: 2
    }
  }
  run {
    chorus: Suite@1.0
  }
}
"""
        return IRBuilder().build_file_ir(parse_chord_text(text))

    def test_file_canonical_includes_scena(self):
        file_ir = self._file_ir_with_scena()
        rendered = emit_canonical(file_ir)
        self.assertIn("scena > HostEnv@1.0 {", rendered)
        self.assertIn("resources {", rendered)
        self.assertIn("run {", rendered)
        self.assertIn("chorus: Suite@1.0", rendered)

    def test_file_developer_includes_scena(self):
        file_ir = self._file_ir_with_scena()
        rendered = emit_developer(file_ir)
        self.assertIn("scena > HostEnv@1.0 {", rendered)

    def test_file_canonical_scena_round_trips(self):
        file_ir = self._file_ir_with_scena()
        rendered = emit_canonical(file_ir)
        rebuilt = IRBuilder().build_file_ir(parse_chord_text(rendered))
        self.assertIn("HostEnv@1.0", rebuilt.scenas)
        self.assertEqual(rebuilt.scenas["HostEnv@1.0"].run.name, "Suite")

    def test_emit_file_canonical_dispatch_includes_scena(self):
        file_ir = self._file_ir_with_scena()
        rendered = emit_file_canonical(file_ir)
        self.assertIn("scena > HostEnv@1.0 {", rendered)

    def test_emit_file_developer_dispatch_includes_scena(self):
        file_ir = self._file_ir_with_scena()
        rendered = emit_file_developer(file_ir)
        self.assertIn("scena > HostEnv@1.0 {", rendered)

    def test_file_level_canonical_artifact_order_places_scena_after_expansion(self):
        text = """
persona > cognition Analyst@1.0 {
    description: "a"
}

cluster > cognition Team@1.0 {
    description: "t"
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
    assemblies { main Main@1.0 }
}

expansion > general Base@1.0 {
    description: "base"
}

scena > HostEnv@1.0 {
    run {
        chorus: Suite@1.0
    }
}
"""
        file_ir = IRBuilder().build_file_ir(parse_chord_text(text))
        rendered = emit_file_canonical(file_ir)

        idx_persona = rendered.index("persona > cognition Analyst@1.0 {")
        idx_cluster = rendered.index("cluster > cognition Team@1.0 {")
        idx_assembly = rendered.index("assembly Main@1.0 {")
        idx_chorus = rendered.index("chorus > Suite@1.0 {")
        idx_expansion = rendered.index("expansion > general Base@1.0 {")
        idx_scena = rendered.index("scena > HostEnv@1.0 {")

        self.assertLess(idx_persona, idx_cluster)
        self.assertLess(idx_cluster, idx_assembly)
        self.assertLess(idx_assembly, idx_chorus)
        self.assertLess(idx_chorus, idx_expansion)
        self.assertLess(idx_expansion, idx_scena)


if __name__ == "__main__":
    unittest.main()
