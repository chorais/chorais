from __future__ import annotations

import unittest
from pathlib import Path

from chord.expansion.engine import (
    ExpansionCategoryError,
    ExpansionCycleError,
    ExpansionMergeError,
    apply_expansions,
)
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import (
    AllowEffectiveIR,
    ArtifactPatternIR,
    ChordFileIR,
    DenyEffectiveIR,
    ExpansionDependencyIR,
    ExpansionIR,
    IngressEffectiveIR,
    IngressEntryEffectiveIR,
    ListIR,
    MapIR,
    MemoryConfigEffectiveIR,
    PersonaEffectiveIR,
    PersonaIR,
    ProviderConfigEffectiveIR,
    RegistryOverlayEffectiveIR,
    ResourceCategoryEffectiveIR,
    ResourcesEffectiveIR,
    RunChorusEffectiveIR,
    ScenaEffectiveIR,
    StringIR,
    NumberIR,
    SafetyEffectiveIR,
)
from chord.stdlib.loader import StdlibRegistry
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


def _persona_effective(fields: dict[str, object] | None = None) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="Analyst",
        version="1.0",
        fields=fields or {},
        profile="major",
    )


def _scena_effective() -> ScenaEffectiveIR:
    return ScenaEffectiveIR(
        name="HostContainer",
        version="1.0",
        resources=ResourcesEffectiveIR(
            categories={
                "compute": ResourceCategoryEffectiveIR(
                    name="compute",
                    entries={"cores": NumberIR(1)},
                )
            }
        ),
        providers=ProviderConfigEffectiveIR(values={"primary": StringIR("openai")}),
        memory=MemoryConfigEffectiveIR(values={"scope": StringIR("session")}),
        safety=SafetyEffectiveIR(values={"mode": StringIR("strict")}),
        ingress=IngressEffectiveIR(
            entries={
                "api": IngressEntryEffectiveIR(
                    name="api",
                    fields={"port": NumberIR(443)},
                )
            }
        ),
        allow=AllowEffectiveIR(
            patterns={
                "personas": [ArtifactPatternIR(kind="personas", pattern="core.*")],
            }
        ),
        deny=DenyEffectiveIR(patterns={}),
        registry=RegistryOverlayEffectiveIR(entries={"overlay_path": StringIR("overlays/base")}),
        run=RunChorusEffectiveIR(name="MainSuite", version="1.0"),
        metadata={"owner": StringIR("platform")},
    )


def _expansion(
    *,
    name: str,
    category: str,
    fields: dict[str, object],
    uses: list[ExpansionDependencyIR] | None = None,
) -> ExpansionIR:
    return ExpansionIR(
        name=name,
        version="1.0",
        category=category,
        fields=fields,
        uses=uses or [],
    )


def _register(
    registry: StdlibRegistry,
    *,
    key: str,
    expansion: ExpansionIR,
    source: str,
) -> None:
    registry.register_expansion(key, expansion, Path(source))


class TestExpansionEngine(unittest.TestCase):
    def test_scalar_merge_child_overrides_parent(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.std_defaults@1.0",
            expansion=_expansion(
                name="StdDefaults",
                category="general",
                fields={"style": StringIR("stdlib")},
            ),
            source="/repo/standard_library/expansions/general/std_defaults/1.0/std_defaults.chord",
        )
        _register(
            registry,
            key="expansions.general.workspace_defaults@1.0",
            expansion=_expansion(
                name="WorkspaceDefaults",
                category="general",
                fields={"style": StringIR("workspace")},
            ),
            source="/repo/workspace/expansions/general/workspace_defaults/1.0/workspace_defaults.chord",
        )

        result = apply_expansions(_persona_effective({"style": StringIR("base")}), registry)
        self.assertEqual(result.fields["style"], StringIR("workspace"))

    def test_map_merge_deep_and_child_overrides(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.defaults@1.0",
            expansion=_expansion(
                name="Defaults",
                category="general",
                fields={
                    "memory": MapIR(
                        entries={
                            "scope": StringIR("team"),
                            "cache": MapIR(entries={"enabled": StringIR("true")}),
                        }
                    )
                },
            ),
            source="/repo/standard_library/expansions/general/defaults/1.0/defaults.chord",
        )

        base = _persona_effective(
            {
                "memory": MapIR(
                    entries={
                        "scope": StringIR("session"),
                        "cache": MapIR(entries={"enabled": StringIR("false"), "ttl": StringIR("5m")}),
                    }
                )
            }
        )
        result = apply_expansions(base, registry)
        merged_memory = result.fields["memory"]
        self.assertIsInstance(merged_memory, MapIR)
        self.assertEqual(merged_memory.entries["scope"], StringIR("team"))
        self.assertEqual(merged_memory.entries["cache"].entries["enabled"], StringIR("true"))
        self.assertEqual(merged_memory.entries["cache"].entries["ttl"], StringIR("5m"))

    def test_list_merge_extend_and_deduplicate(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.list_defaults@1.0",
            expansion=_expansion(
                name="ListDefaults",
                category="general",
                fields={
                    "tags": ListIR([StringIR("beta"), StringIR("stable")]),
                },
            ),
            source="/repo/standard_library/expansions/general/list_defaults/1.0/list_defaults.chord",
        )

        result = apply_expansions(
            _persona_effective({"tags": ListIR([StringIR("stable"), StringIR("alpha")])}),
            registry,
        )
        self.assertEqual(
            result.fields["tags"],
            ListIR([StringIR("stable"), StringIR("alpha"), StringIR("beta")]),
        )

    def test_list_remove_semantics(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.list_remove@1.0",
            expansion=_expansion(
                name="ListRemove",
                category="general",
                fields={
                    "tags": MapIR(
                        entries={
                            "_remove": ListIR([StringIR("beta")]),
                            "_extend": ListIR([StringIR("gamma")]),
                        }
                    ),
                },
            ),
            source="/repo/plugins/expansions/general/list_remove/1.0/list_remove.chord",
        )

        result = apply_expansions(
            _persona_effective({"tags": ListIR([StringIR("alpha"), StringIR("beta")])}),
            registry,
        )
        self.assertEqual(result.fields["tags"], ListIR([StringIR("alpha"), StringIR("gamma")]))

    def test_map_remove_semantics(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.map_remove@1.0",
            expansion=_expansion(
                name="MapRemove",
                category="general",
                fields={
                    "memory": MapIR(
                        entries={
                            "_remove": ListIR([StringIR("legacy")]),
                            "scope": StringIR("session"),
                        }
                    )
                },
            ),
            source="/repo/plugins/expansions/general/map_remove/1.0/map_remove.chord",
        )

        result = apply_expansions(
            _persona_effective(
                {
                    "memory": MapIR(
                        entries={"legacy": StringIR("x"), "scope": StringIR("team")}
                    )
                }
            ),
            registry,
        )
        memory = result.fields["memory"]
        self.assertIsInstance(memory, MapIR)
        self.assertNotIn("legacy", memory.entries)
        self.assertEqual(memory.entries["scope"], StringIR("session"))

    def test_precedence_workspace_over_plugin_over_stdlib(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.std_defaults@1.0",
            expansion=_expansion(
                name="StdDefaults",
                category="general",
                fields={"tone": StringIR("stdlib")},
            ),
            source="/repo/standard_library/expansions/general/std_defaults/1.0/std_defaults.chord",
        )
        _register(
            registry,
            key="expansions.general.plugin_defaults@1.0",
            expansion=_expansion(
                name="PluginDefaults",
                category="general",
                fields={"tone": StringIR("plugin")},
            ),
            source="/repo/plugins/expansions/general/plugin_defaults/1.0/plugin_defaults.chord",
        )
        _register(
            registry,
            key="expansions.general.workspace_defaults@1.0",
            expansion=_expansion(
                name="WorkspaceDefaults",
                category="general",
                fields={"tone": StringIR("workspace")},
            ),
            source="/repo/workspace/expansions/general/workspace_defaults/1.0/workspace_defaults.chord",
        )

        result = apply_expansions(_persona_effective({"tone": StringIR("base")}), registry)
        self.assertEqual(result.fields["tone"], StringIR("workspace"))

    def test_composition_via_uses_merges_dependency_order(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.base_defaults@1.0",
            expansion=_expansion(
                name="BaseDefaults",
                category="general",
                fields={"style": StringIR("base"), "tone": StringIR("neutral")},
            ),
            source="/repo/standard_library/expansions/general/base_defaults/1.0/base_defaults.chord",
        )
        _register(
            registry,
            key="expansions.general.research_defaults@1.0",
            expansion=_expansion(
                name="ResearchDefaults",
                category="general",
                fields={"style": StringIR("research")},
                uses=[
                    ExpansionDependencyIR(category="general", name="BaseDefaults", version="1.0"),
                ],
            ),
            source="/repo/plugins/expansions/general/research_defaults/1.0/research_defaults.chord",
        )

        result = apply_expansions(_persona_effective(), registry)
        self.assertEqual(result.fields["style"], StringIR("research"))
        self.assertEqual(result.fields["tone"], StringIR("neutral"))

    def test_cycles_are_detected(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.a@1.0",
            expansion=_expansion(
                name="A",
                category="general",
                fields={"style": StringIR("a")},
                uses=[ExpansionDependencyIR(category="general", name="B", version="1.0")],
            ),
            source="/repo/plugins/expansions/general/a/1.0/a.chord",
        )
        _register(
            registry,
            key="expansions.general.b@1.0",
            expansion=_expansion(
                name="B",
                category="general",
                fields={"style": StringIR("b")},
                uses=[ExpansionDependencyIR(category="general", name="A", version="1.0")],
            ),
            source="/repo/plugins/expansions/general/b/1.0/b.chord",
        )

        with self.assertRaises(ExpansionCycleError):
            apply_expansions(_persona_effective(), registry)

    def test_invalid_categories_raise_typed_error(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.unknown.bad@1.0",
            expansion=_expansion(
                name="Bad",
                category="unknown",
                fields={"style": StringIR("x")},
            ),
            source="/repo/plugins/expansions/unknown/bad/1.0/bad.chord",
        )

        with self.assertRaises(ExpansionCategoryError):
            apply_expansions(_persona_effective(), registry)

    def test_invalid_merge_shape_raises_typed_error(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.bad_remove@1.0",
            expansion=_expansion(
                name="BadRemove",
                category="general",
                fields={"memory": MapIR(entries={"_remove": MapIR(entries={"bad": StringIR("x")})})},
            ),
            source="/repo/plugins/expansions/general/bad_remove/1.0/bad_remove.chord",
        )

        with self.assertRaises(ExpansionMergeError):
            apply_expansions(
                _persona_effective({"memory": MapIR(entries={"scope": StringIR("x")})}),
                registry,
            )

    def test_repeated_merges_are_deterministic(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.defaults@1.0",
            expansion=_expansion(
                name="Defaults",
                category="general",
                fields={
                    "memory": MapIR(
                        entries={
                            "scope": StringIR("team"),
                            "tags": ListIR([StringIR("a"), StringIR("b")]),
                        }
                    )
                },
            ),
            source="/repo/standard_library/expansions/general/defaults/1.0/defaults.chord",
        )

        base = _persona_effective(
            {
                "memory": MapIR(entries={"scope": StringIR("session"), "tags": ListIR([StringIR("b")])}),
            }
        )
        first = apply_expansions(base, registry)
        second = apply_expansions(base, registry)
        self.assertEqual(first, second)

    def test_effective_ir_integration_usage(self):
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(
                    name="Analyst",
                    version="1.0",
                    cognition={"style": StringIR("base")},
                    config={},
                    profile="base@1.0",
                    profile_refs=["base@1.0"],
                )
            },
            clusters={},
            assemblies={},
            profiles=canonical_profiles(),
            postures=canonical_postures(),
            expansions={},
        )
        effective = EffectiveIRBuilder(file_ir).build_effective_persona(file_ir.personas["Analyst@1.0"])

        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.defaults@1.0",
            expansion=_expansion(
                name="Defaults",
                category="general",
                fields={"style": StringIR("expanded")},
            ),
            source="/repo/standard_library/expansions/general/defaults/1.0/defaults.chord",
        )

        expanded = apply_expansions(effective, registry)
        self.assertEqual(expanded.fields["style"], StringIR("expanded"))

    def test_scena_effective_merges_typed_blocks(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.scena_defaults@1.0",
            expansion=_expansion(
                name="ScenaDefaults",
                category="general",
                fields={
                    "providers": MapIR(entries={"primary": StringIR("anthropic")}),
                    "memory": MapIR(entries={"scope": StringIR("team")}),
                    "safety": MapIR(entries={"mode": StringIR("balanced")}),
                    "resources": MapIR(
                        entries={
                            "compute": MapIR(entries={"cores": NumberIR(2)}),
                            "storage": MapIR(entries={"gb": NumberIR(50)}),
                        }
                    ),
                    "ingress": MapIR(entries={"api": MapIR(entries={"protocol": StringIR("https")})}),
                    "allow": MapIR(
                        entries={
                            "personas": ListIR([StringIR("core.*"), StringIR("specialists.*")])
                        }
                    ),
                    "registry": MapIR(entries={"overlay_path": StringIR("overlays/team")}),
                    "run": MapIR(entries={"chorus": StringIR("MainSuite@2.0")}),
                    "metadata": MapIR(entries={"environment": StringIR("prod")}),
                },
            ),
            source="/repo/standard_library/expansions/general/scena_defaults/1.0/scena_defaults.chord",
        )

        result = apply_expansions(_scena_effective(), registry)

        self.assertEqual(result.providers.values["primary"], StringIR("anthropic"))
        self.assertEqual(result.memory.values["scope"], StringIR("team"))
        self.assertEqual(result.safety.values["mode"], StringIR("balanced"))
        self.assertEqual(result.resources.categories["compute"].entries["cores"], NumberIR(2))
        self.assertEqual(result.resources.categories["storage"].entries["gb"], NumberIR(50))
        self.assertEqual(result.ingress.entries["api"].fields["protocol"], StringIR("https"))
        self.assertEqual(
            result.allow.patterns["personas"],
            [
                ArtifactPatternIR(kind="personas", pattern="core.*"),
                ArtifactPatternIR(kind="personas", pattern="specialists.*"),
            ],
        )
        # Registry overlay from scena IR is applied after expansions.
        self.assertEqual(result.registry.entries["overlay_path"], StringIR("overlays/base"))
        self.assertEqual((result.run.name, result.run.version), ("MainSuite", "2.0"))
        self.assertEqual(result.metadata["environment"], StringIR("prod"))

    def test_scena_effective_precedence_includes_scena_local_layer(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.std_defaults@1.0",
            expansion=_expansion(
                name="StdDefaults",
                category="general",
                fields={"providers": MapIR(entries={"primary": StringIR("stdlib")})},
            ),
            source="/repo/standard_library/expansions/general/std_defaults/1.0/std_defaults.chord",
        )
        _register(
            registry,
            key="expansions.general.plugin_defaults@1.0",
            expansion=_expansion(
                name="PluginDefaults",
                category="general",
                fields={"providers": MapIR(entries={"primary": StringIR("plugin")})},
            ),
            source="/repo/plugins/expansions/general/plugin_defaults/1.0/plugin_defaults.chord",
        )
        _register(
            registry,
            key="expansions.general.workspace_defaults@1.0",
            expansion=_expansion(
                name="WorkspaceDefaults",
                category="general",
                fields={"providers": MapIR(entries={"primary": StringIR("workspace")})},
            ),
            source="/repo/workspace/expansions/general/workspace_defaults/1.0/workspace_defaults.chord",
        )
        _register(
            registry,
            key="expansions.general.scena_local@1.0",
            expansion=_expansion(
                name="ScenaLocal",
                category="general",
                fields={"providers": MapIR(entries={"primary": StringIR("scena-local")})},
            ),
            source="/repo/scena/HostContainer/expansions/general/scena_local/1.0/scena_local.chord",
        )

        result = apply_expansions(_scena_effective(), registry)

        self.assertEqual(result.providers.values["primary"], StringIR("scena-local"))

    def test_scena_effective_registry_overlay_applied_after_expansions(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.registry_defaults@1.0",
            expansion=_expansion(
                name="RegistryDefaults",
                category="general",
                fields={
                    "registry": MapIR(
                        entries={
                            "overlay_path": StringIR("overlays/from-expansion"),
                            "cache_root": StringIR("cache/default"),
                        }
                    )
                },
            ),
            source="/repo/workspace/expansions/general/registry_defaults/1.0/registry_defaults.chord",
        )

        result = apply_expansions(_scena_effective(), registry)

        self.assertEqual(result.registry.entries["overlay_path"], StringIR("overlays/base"))
        self.assertEqual(result.registry.entries["cache_root"], StringIR("cache/default"))

    def test_scena_effective_unknown_field_raises_typed_error(self):
        registry = StdlibRegistry()
        _register(
            registry,
            key="expansions.general.bad_scena@1.0",
            expansion=_expansion(
                name="BadScena",
                category="general",
                fields={"unsupported": StringIR("x")},
            ),
            source="/repo/plugins/expansions/general/bad_scena/1.0/bad_scena.chord",
        )

        with self.assertRaises(ExpansionMergeError):
            apply_expansions(_scena_effective(), registry)


if __name__ == "__main__":
    unittest.main()
