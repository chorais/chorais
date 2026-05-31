import copy
import unittest

from chord.ir.inheritance import (
    InheritanceRegistry,
    InvalidParentTypeError,
    LockedNamespaceInheritanceError,
    ParentNotFoundError,
    build_effective_persona_with_inheritance,
)
from chord.ir.types import (
    AssemblyIR,
    ClusterIR,
    EdgeIR,
    GraphIR,
    ListIR,
    MapIR,
    PersonaIR,
    StringIR,
)


def _s(value: str) -> StringIR:
    return StringIR(value=value)


def _list(values: list[str]) -> ListIR:
    return ListIR(items=[StringIR(value=v) for v in values])


def _empty_graph() -> GraphIR:
    return GraphIR(
        nodes={},
        edges=[],
        directives=[],
        event_routes=[],
        error_routes=[],
    )


def _minimal_assembly() -> AssemblyIR:
    return AssemblyIR(
        name="Main",
        version="1.0",
        description=None,
        inputs={},
        outputs={},
        uses=[],
        graph=_empty_graph(),
        nodes={},
        overrides=[],
        hooks={},
        signals={},
        memory={},
        metadata={},
    )


class TestPersonaInheritanceCompatibility(unittest.TestCase):
    def _make_parent_v1_0(self) -> PersonaIR:
        return PersonaIR(
            name="TestParent",
            version="1.0",
            cognition={
                "description": _s("Parent description"),
                "reasoning_modality": _s("deductive"),
                "capabilities": _list(["A", "B"]),
                "constraints": _list(["X"]),
                "safety": MapIR(
                    entries={
                        "allow": _list(["read"]),
                        "deny": _list(["delete"]),
                    }
                ),
            },
            config={
                "memory": MapIR(
                    entries={
                        "enabled": StringIR(value="true"),
                        "scope": _s("local"),
                    }
                ),
                "pipe_defaults": MapIR(entries={"trim": _s("on")}),
            },
        )

    def _make_parent_v1_1(self) -> PersonaIR:
        return PersonaIR(
            name="TestParent",
            version="1.1",
            cognition={
                "description": _s("Parent description 1.1"),
                "reasoning_modality": _s("structured_deductive"),
                "capabilities": _list(["A", "B", "B2"]),
                "constraints": _list(["X"]),
                "safety": MapIR(
                    entries={
                        "allow": _list(["read", "summarize"]),
                        "deny": _list(["delete"]),
                    }
                ),
            },
            config={
                "memory": MapIR(
                    entries={
                        "enabled": StringIR(value="true"),
                        "scope": _s("local"),
                    }
                ),
                "pipe_defaults": MapIR(entries={"trim": _s("on")}),
            },
        )

    def _make_child(self, parent_ref: str, version: str = "1.0") -> PersonaIR:
        return PersonaIR(
            name="TestChild",
            version=version,
            cognition={
                "inherits": _s(parent_ref),
                "reasoning_modality": _s("abductive"),
                "capabilities": _list(["C"]),
                "constraints": _list([]),
                "new_field": _s("child-only"),
            },
            config={
                "memory": MapIR(entries={"scope": _s("global")}),
                "pipe_defaults": MapIR(entries={"lower": _s("on")}),
            },
        )

    def _base_registry(self) -> InheritanceRegistry:
        registry = InheritanceRegistry()
        registry.add_persona("TestParent@1.0", self._make_parent_v1_0(), "workspace")
        registry.add_persona("TestParent@1.1", self._make_parent_v1_1(), "workspace")
        return registry

    def test_inheritance_override_fields(self):
        registry = self._base_registry()
        registry.add_persona(
            "TestChild@1.0",
            self._make_child("TestParent@1.0"),
            "workspace",
        )

        result = build_effective_persona_with_inheritance("TestChild@1.0", registry)

        self.assertEqual(result.effective.fields["reasoning_modality"].value, "abductive")
        self.assertEqual(result.effective.fields["memory"].entries["scope"].value, "global")

    def test_inheritance_extend_fields(self):
        registry = self._base_registry()
        registry.add_persona(
            "TestChild@1.0",
            self._make_child("TestParent@1.0"),
            "workspace",
        )

        result = build_effective_persona_with_inheritance("TestChild@1.0", registry)
        capabilities = [item.value for item in result.effective.fields["capabilities"].items]

        self.assertEqual(capabilities, ["A", "B", "C"])
        self.assertEqual(result.effective.fields["pipe_defaults"].entries["trim"].value, "on")
        self.assertEqual(result.effective.fields["pipe_defaults"].entries["lower"].value, "on")

    def test_inheritance_remove_fields(self):
        registry = self._base_registry()
        registry.add_persona(
            "TestChild@1.0",
            self._make_child("TestParent@1.0"),
            "workspace",
        )

        result = build_effective_persona_with_inheritance("TestChild@1.0", registry)

        self.assertNotIn("constraints", result.effective.fields)
        self.assertEqual(result.removed_fields, ["constraints"])
        removed = [item.value for item in result.effective.fields["_removed_fields"].items]
        self.assertEqual(removed, ["constraints"])

    def test_inheritance_preserves_inherited_fields(self):
        registry = self._base_registry()
        registry.add_persona(
            "TestChild@1.0",
            self._make_child("TestParent@1.0"),
            "workspace",
        )

        result = build_effective_persona_with_inheritance("TestChild@1.0", registry)

        self.assertEqual(result.effective.fields["description"].value, "Parent description")
        self.assertEqual(result.effective.fields["safety"].entries["deny"].items[0].value, "delete")
        self.assertEqual(result.effective.fields["new_field"].value, "child-only")

    def test_inheritance_version_bump_parent(self):
        registry = self._base_registry()
        registry.add_persona(
            "TestChild@1.0",
            self._make_child("TestParent@1.1"),
            "workspace",
        )

        result = build_effective_persona_with_inheritance("TestChild@1.0", registry)
        capabilities = [item.value for item in result.effective.fields["capabilities"].items]

        self.assertEqual(capabilities, ["A", "B", "B2", "C"])
        self.assertEqual(result.effective.fields["description"].value, "Parent description 1.1")

    def test_inheritance_version_bump_child(self):
        registry = self._base_registry()
        registry.add_persona(
            "TestChild@1.1",
            self._make_child("TestParent@1.0", version="1.1"),
            "workspace",
        )

        result = build_effective_persona_with_inheritance("TestChild@1.1", registry)
        self.assertEqual(result.effective.version, "1.1")
        self.assertEqual(result.lineage, ["TestParent@1.0", "TestChild@1.1"])

    def test_inheritance_effective_ir_stability(self):
        registry = self._base_registry()
        registry.add_persona(
            "TestChild@1.0",
            self._make_child("TestParent@1.0"),
            "workspace",
        )

        first = build_effective_persona_with_inheritance("TestChild@1.0", registry)
        second = build_effective_persona_with_inheritance("TestChild@1.0", registry)

        self.assertEqual(first.effective.fields, second.effective.fields)
        self.assertEqual(first.removed_fields, second.removed_fields)
        self.assertEqual(first.lineage, second.lineage)

    def test_inheritance_across_directories_std_plugin_workspace(self):
        registry = InheritanceRegistry()
        parent = self._make_parent_v1_0()
        child = self._make_child("workspace.TestParent@1.0")

        registry.add_persona("workspace.TestParent@1.0", parent, "workspace")
        registry.add_persona("plugin.TestChild@1.0", child, "plugin")

        plugin_result = build_effective_persona_with_inheritance(
            "plugin.TestChild@1.0",
            registry,
            allow_plugin_inherit_stdlib=True,
        )

        registry.add_persona("stdlib.TestChild@1.0", self._make_child("workspace.TestParent@1.0"), "stdlib")
        std_result = build_effective_persona_with_inheritance(
            "stdlib.TestChild@1.0",
            registry,
            allow_plugin_inherit_stdlib=True,
        )

        registry.add_persona("workspace.TestChild@1.0", self._make_child("workspace.TestParent@1.0"), "workspace")
        ws_result = build_effective_persona_with_inheritance(
            "workspace.TestChild@1.0",
            registry,
            allow_plugin_inherit_stdlib=True,
        )

        self.assertEqual(plugin_result.effective.fields, std_result.effective.fields)
        self.assertEqual(plugin_result.effective.fields, ws_result.effective.fields)

    def test_security_plugin_cannot_inherit_stdlib_without_allow(self):
        registry = InheritanceRegistry()
        registry.add_persona("core.TestParent@1.0", self._make_parent_v1_0(), "stdlib")
        registry.add_persona("plugin.TestChild@1.0", self._make_child("core.TestParent@1.0"), "plugin")

        with self.assertRaises(LockedNamespaceInheritanceError):
            build_effective_persona_with_inheritance("plugin.TestChild@1.0", registry)

    def test_security_plugin_cannot_inherit_locked_namespace(self):
        registry = InheritanceRegistry()
        registry.add_persona("core.TestParent@1.0", self._make_parent_v1_0(), "stdlib")
        registry.add_persona("plugin.TestChild@1.0", self._make_child("core.TestParent@1.0"), "plugin")

        with self.assertRaises(LockedNamespaceInheritanceError):
            build_effective_persona_with_inheritance(
                "plugin.TestChild@1.0",
                registry,
                allow_plugin_inherit_stdlib=True,
                locked_namespaces={"core"},
            )

    def test_inheritance_fails_for_missing_parent(self):
        registry = InheritanceRegistry()
        registry.add_persona("TestChild@1.0", self._make_child("MissingParent@1.0"), "workspace")

        with self.assertRaises(ParentNotFoundError):
            build_effective_persona_with_inheritance("TestChild@1.0", registry)

    def test_inheritance_fails_when_parent_is_cluster(self):
        registry = InheritanceRegistry()
        registry.add_cluster(
            "TestCluster@1.0",
            ClusterIR(name="TestCluster", version="1.0", cognition={}, config={}),
        )
        registry.add_persona("TestChild@1.0", self._make_child("TestCluster@1.0"), "workspace")

        with self.assertRaises(InvalidParentTypeError):
            build_effective_persona_with_inheritance("TestChild@1.0", registry)

    def test_inheritance_fails_when_parent_is_assembly(self):
        registry = InheritanceRegistry()
        registry.add_assembly("Main@1.0", _minimal_assembly())
        registry.add_persona("TestChild@1.0", self._make_child("Main@1.0"), "workspace")

        with self.assertRaises(InvalidParentTypeError):
            build_effective_persona_with_inheritance("TestChild@1.0", registry)

    def test_expected_fixture_comparison(self):
        registry = self._base_registry()
        registry.add_persona("TestChild@1.0", self._make_child("TestParent@1.0"), "workspace")

        result = build_effective_persona_with_inheritance("TestChild@1.0", registry)

        expected = {
            "description": _s("Parent description"),
            "reasoning_modality": _s("abductive"),
            "capabilities": _list(["A", "B", "C"]),
            "safety": MapIR(
                entries={
                    "allow": _list(["read"]),
                    "deny": _list(["delete"]),
                }
            ),
            "memory": MapIR(
                entries={
                    "enabled": _s("true"),
                    "scope": _s("global"),
                }
            ),
            "pipe_defaults": MapIR(entries={"trim": _s("on"), "lower": _s("on")}),
            "new_field": _s("child-only"),
            "_removed_fields": _list(["constraints"]),
        }

        self.assertEqual(result.effective.fields, expected)
