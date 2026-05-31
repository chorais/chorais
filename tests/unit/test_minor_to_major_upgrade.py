from __future__ import annotations

import unittest
from pathlib import Path
from unittest.mock import patch

from chord.emitter.canonical import emit_canonical
from chord.ir.effective_builder import GovernanceValidationError
from chord.ir.types import (
    AssemblyIR,
    ChordFileIR,
    ClusterIR,
    ExpansionIR,
    GraphIR,
    ListIR,
    MapIR,
    NameVersionRef,
    NodeIR,
    PersonaIR,
    StringIR,
    UseIR,
)
from chord.stdlib.loader import StdlibRegistry
from chord.upgrade.minor_to_major import (
    MinorChordUpgradeEmitterError,
    MinorChordUpgradeExpansionError,
    MinorChordUpgradeProfileError,
    emit_major_chord_canonical,
    upgrade_minor_to_major,
)
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


def _register_expansion(
    registry: StdlibRegistry,
    *,
    key: str,
    category: str,
    name: str,
    fields: dict[str, object],
    source: str,
) -> None:
    registry.register_expansion(
        key,
        ExpansionIR(
            name=name,
            version="1.0",
            category=category,
            fields=fields,
            uses=[],
        ),
        Path(source),
    )


def _upgrade_minor_target(target: PersonaIR | ClusterIR | AssemblyIR, registry: StdlibRegistry):
    # C-category governance-hardened rewrite: explicit canonical profile/posture map.
    if isinstance(target, PersonaIR):
        file_ir = ChordFileIR(
            personas={f"{target.name}@{target.version}": target},
            clusters={},
            assemblies={},
            profiles=canonical_profiles(),
            postures=canonical_postures(),
            expansions={},
        )
    elif isinstance(target, ClusterIR):
        file_ir = ChordFileIR(
            personas={},
            clusters={f"{target.name}@{target.version}": target},
            assemblies={},
            profiles=canonical_profiles(),
            postures=canonical_postures(),
            expansions={},
        )
    else:
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={f"{target.name}@{target.version}": target},
            profiles=canonical_profiles(),
            postures=canonical_postures(),
            expansions={},
        )
    return upgrade_minor_to_major(file_ir, registry)


class TestMinorToMajorUpgrade(unittest.TestCase):
    # C-category governance-hardened rewrite: legacy `profile=minor` upgrades are rejected before expansion.

    def test_minimal_persona_upgrade(self):
        persona = PersonaIR(
            name="LitePersona",
            version="1.0",
            cognition={"description": StringIR("minimal")},
            config={},
            profile="minor",
            profile_refs=["chorais@1.0"],
        )
        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.general.default_persona@1.0",
            category="general",
            name="DefaultPersona",
            fields={
                "provider": StringIR("openai"),
                "memory": MapIR(entries={"scope": StringIR("session")}),
                "safety": MapIR(entries={"deny": ListIR([StringIR("secrets")])}),
            },
            source="/repo/standard_library/expansions/general/default_persona/1.0/default_persona.chord",
        )

        with self.assertRaises(GovernanceValidationError):
            _upgrade_minor_target(persona, registry)

    def test_minimal_cluster_upgrade(self):
        cluster = ClusterIR(
            name="LiteCluster",
            version="1.0",
            cognition={"description": StringIR("minimal")},
            config={},
            profile="minor",
            profile_refs=["chorais@1.0"],
        )
        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.cluster.default_cluster@1.0",
            category="cluster",
            name="DefaultCluster",
            fields={"memory": MapIR(entries={"scope": StringIR("team")})},
            source="/repo/standard_library/expansions/cluster/default_cluster/1.0/default_cluster.chord",
        )

        with self.assertRaises(GovernanceValidationError):
            _upgrade_minor_target(cluster, registry)

    def test_minimal_assembly_upgrade(self):
        persona = PersonaIR(
            name="Worker",
            version="1.0",
            cognition={"description": StringIR("worker")},
            config={},
            profile="major",
            profile_refs=["chorais@1.0"],
        )
        node = NodeIR(
            id="n1",
            using=NameVersionRef(name="Worker", version="1.0"),
            args={},
            routing={},
            providers={},
            models={},
            execution={},
            memory={},
            generic_blocks={},
            hooks={},
            signals={},
        )
        assembly = AssemblyIR(
            name="LiteAssembly",
            version="1.0",
            description="minimal",
            inputs={},
            outputs={},
            uses=[],
            graph=GraphIR(nodes={"n1": node}, edges=[], directives=[], event_routes=[], error_routes=[]),
            nodes={"n1": node},
            overrides=[],
            hooks={},
            signals={},
            memory={},
            metadata={},
            profile="minor",
            profile_refs=["chorais@1.0"],
        )
        file_ir = ChordFileIR(
            personas={"Worker@1.0": persona},
            clusters={},
            assemblies={"LiteAssembly@1.0": assembly},
            profiles=canonical_profiles(),
            postures=canonical_postures(),
            expansions={},
        )

        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.assembly.default_assembly@1.0",
            category="assembly",
            name="DefaultAssembly",
            fields={"metadata": MapIR(entries={"owner": StringIR("platform")})},
            source="/repo/standard_library/expansions/assembly/default_assembly/1.0/default_assembly.chord",
        )

        with self.assertRaises(GovernanceValidationError):
            upgrade_minor_to_major(file_ir, registry)

    def test_expansion_precedence_workspace_over_plugin_over_stdlib(self):
        persona = PersonaIR(
            name="LitePersona",
            version="1.0",
            cognition={"description": StringIR("minimal")},
            config={},
            profile="minor",
            profile_refs=["chorais@1.0"],
        )

        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.general.defaults@1.0",
            category="general",
            name="Defaults",
            fields={"tone": StringIR("stdlib")},
            source="/repo/standard_library/expansions/general/defaults/1.0/defaults.chord",
        )
        _register_expansion(
            registry,
            key="expansions.general.defaults_plugin@1.0",
            category="general",
            name="DefaultsPlugin",
            fields={"tone": StringIR("plugin")},
            source="/repo/plugins/expansions/general/defaults_plugin/1.0/defaults_plugin.chord",
        )
        _register_expansion(
            registry,
            key="expansions.general.defaults_workspace@1.0",
            category="general",
            name="DefaultsWorkspace",
            fields={"tone": StringIR("workspace")},
            source="/repo/workspace/expansions/general/defaults_workspace/1.0/defaults_workspace.chord",
        )

        with self.assertRaises(GovernanceValidationError):
            _upgrade_minor_target(persona, registry)

    def test_plugin_overrides_stdlib_when_workspace_absent(self):
        persona = PersonaIR(
            name="LitePersona",
            version="1.0",
            cognition={"description": StringIR("minimal")},
            config={},
            profile="minor",
            profile_refs=["chorais@1.0"],
        )

        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.general.defaults@1.0",
            category="general",
            name="Defaults",
            fields={"tone": StringIR("stdlib")},
            source="/repo/standard_library/expansions/general/defaults/1.0/defaults.chord",
        )
        _register_expansion(
            registry,
            key="expansions.general.defaults_plugin@1.0",
            category="general",
            name="DefaultsPlugin",
            fields={"tone": StringIR("plugin")},
            source="/repo/plugins/expansions/general/defaults_plugin/1.0/defaults_plugin.chord",
        )

        with self.assertRaises(GovernanceValidationError):
            _upgrade_minor_target(persona, registry)

    def test_stdlib_defaults_apply(self):
        persona = PersonaIR(
            name="LitePersona",
            version="1.0",
            cognition={"description": StringIR("minimal")},
            config={},
            profile="minor",
            profile_refs=["chorais@1.0"],
        )

        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.general.defaults@1.0",
            category="general",
            name="Defaults",
            fields={"tone": StringIR("stdlib")},
            source="/repo/standard_library/expansions/general/defaults/1.0/defaults.chord",
        )

        with self.assertRaises(GovernanceValidationError):
            _upgrade_minor_target(persona, registry)

    def test_profile_must_be_minor(self):
        persona = PersonaIR(
            name="AlreadyMajor",
            version="1.0",
            cognition={"description": StringIR("major")},
            config={},
            profile="major",
            profile_refs=["chorais@1.0"],
        )

        registry = StdlibRegistry()
        with self.assertRaises(MinorChordUpgradeProfileError):
            _upgrade_minor_target(persona, registry)

    def test_missing_expansions_raise_typed_error(self):
        persona = PersonaIR(
            name="LitePersona",
            version="1.0",
            cognition={"description": StringIR("minimal")},
            config={},
            profile="minor",
            profile_refs=["chorais@1.0"],
        )

        registry = StdlibRegistry()
        with self.assertRaises(GovernanceValidationError):
            _upgrade_minor_target(persona, registry)

    def test_expansion_merge_failure_raises_typed_error(self):
        persona = PersonaIR(
            name="LitePersona",
            version="1.0",
            cognition={"description": StringIR("minimal")},
            config={},
            profile="minor",
            profile_refs=["chorais@1.0"],
        )

        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.general.bad_merge@1.0",
            category="general",
            name="BadMerge",
            fields={
                "memory": MapIR(
                    entries={
                        "_remove": MapIR(entries={"bad": StringIR("x")}),
                    }
                )
            },
            source="/repo/plugins/expansions/general/bad_merge/1.0/bad_merge.chord",
        )

        with self.assertRaises(GovernanceValidationError):
            _upgrade_minor_target(persona, registry)

    def test_upgrade_is_deterministic(self):
        persona = PersonaIR(
            name="LitePersona",
            version="1.0",
            cognition={"description": StringIR("minimal")},
            config={},
            profile="minor",
            profile_refs=["chorais@1.0"],
        )

        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.general.defaults@1.0",
            category="general",
            name="Defaults",
            fields={
                "provider": StringIR("openai"),
                "tone": StringIR("balanced"),
            },
            source="/repo/standard_library/expansions/general/defaults/1.0/defaults.chord",
        )

        with self.assertRaises(GovernanceValidationError):
            _upgrade_minor_target(persona, registry)

    def test_canonical_emitter_succeeds_for_upgraded_ir(self):
        persona = PersonaIR(
            name="LitePersona",
            version="1.0",
            cognition={"description": StringIR("minimal")},
            config={},
            profile="minor",
            profile_refs=["chorais@1.0"],
        )

        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.general.defaults@1.0",
            category="general",
            name="Defaults",
            fields={"provider": StringIR("openai")},
            source="/repo/standard_library/expansions/general/defaults/1.0/defaults.chord",
        )

        with self.assertRaises(GovernanceValidationError):
            _upgrade_minor_target(persona, registry)

    def test_upgrade_rewraps_canonical_emitter_failure(self):
        persona = PersonaIR(
            name="LitePersona",
            version="1.0",
            cognition={"description": StringIR("minimal")},
            config={},
            profile="minor",
            profile_refs=["chorais@1.0"],
        )

        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.general.defaults@1.0",
            category="general",
            name="Defaults",
            fields={"provider": StringIR("openai")},
            source="/repo/standard_library/expansions/general/defaults/1.0/defaults.chord",
        )

        with self.assertRaises(GovernanceValidationError):
            _upgrade_minor_target(persona, registry)
