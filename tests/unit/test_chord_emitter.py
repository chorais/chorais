from __future__ import annotations

import unittest

from chord.emitter import (
    EmitterFormattingError,
    EmitterUnsupportedIRTypeError,
    emit_canonical,
    emit_chorus,
    emit_chorus_developer,
    emit_developer,
)
from chord.ir.builder import IRBuilder
from chord.ir.types import (
    AssemblyRefIR,
    AssemblyIR,
    ChordFileIR,
    ChorusIR,
    ClusterEffectiveIR,
    DependencyIR,
    EdgeIR,
    AssemblyEffectiveIR,
    FilterCallIR,
    InterpolatedStringIR,
    InterpolationIR,
    ExpansionDependencyIR,
    ExpansionIR,
    GraphIR,
    HookIR,
    ListIR,
    MapIR,
    MemoryConfigIR,
    MetadataIR,
    NameVersionRef,
    NodeIR,
    NormalizedGraph,
    PersonaEffectiveIR,
    PersonaIR,
    ProviderConfigIR,
    ReferenceIR,
    RoutingIR,
    SafetyConfigIR,
    SignalIR,
    StringIR,
    UseIR,
    ExecutionFlagsIR,
)
from chord.parser.ast import parse_chord_text


class TestChordEmitter(unittest.TestCase):
    def test_canonical_persona_output_is_deterministic_and_sorted(self):
        ir = PersonaEffectiveIR(
            name="Analyst",
            version="1.0",
            fields={
                "tone": StringIR("balanced"),
                "provider": StringIR("openai"),
                "memory": MapIR(entries={"scope": StringIR("session")}),
            },
            profile="major",
        )

        rendered = emit_canonical(ir)

        self.assertEqual(rendered, emit_canonical(ir))
        self.assertLess(rendered.index('memory {'), rendered.index('provider: "openai"'))
        self.assertLess(rendered.index('provider: "openai"'), rendered.index('tone: "balanced"'))
        self.assertNotIn('//', rendered)

    def test_developer_persona_output_omits_scaffolding_comments(self):
        ir = PersonaEffectiveIR(
            name="Analyst",
            version="1.0",
            fields={"description": StringIR("structured")},
            profile="major",
        )

        rendered = emit_developer(ir)

        self.assertNotIn('// TODO: Add provider config', rendered)
        self.assertNotIn('// TODO: Add safety rules', rendered)

    def test_canonical_expansion_emits_uses_and_fields(self):
        ir = ExpansionIR(
            name="Defaults",
            version="1.0",
            category="general",
            fields={"provider": StringIR("openai")},
            uses=[ExpansionDependencyIR(category="general", name="Base", version="1.0", alias="base")],
            profile="major",
        )

        rendered = emit_canonical(ir)

        self.assertIn('expansion > general Defaults@1.0 {', rendered)
        self.assertIn('uses {', rendered)
        self.assertIn('general Base@1.0 as base', rendered)
        self.assertIn('provider: "openai"', rendered)

    def test_canonical_assembly_emits_nodes_uses_and_graph(self):
        node = NodeIR(
            id="n1",
            using=NameVersionRef(name="Worker", version="1.0"),
            args={"prompt": StringIR("Hello")},
            routing={},
            providers={},
            models={},
            execution={"timeout": StringIR("30s")},
            memory={},
            generic_blocks={"metadata": {"owner": StringIR("team")}},
            hooks={"on_start": HookIR(name="on_start", body={"command": StringIR("notify")})},
            signals={"ready": SignalIR(name="ready", description="Ready")},
        )
        ir = AssemblyEffectiveIR(
            name="Main",
            version="1.0",
            description="demo",
            metadata={"graph_metadata": MapIR(entries={"skip": StringIR("x")}), "owner": StringIR("team")},
            inputs={"query": StringIR("What happened?")},
            outputs={"result": ReferenceIR(path=["n1", "out"])},
            uses={"worker": NameVersionRef(name="Worker", version="1.0")},
            nodes={"n1": node},
            graph=NormalizedGraph(
                nodes=["n1"],
                edges=[EdgeIR(source="n1", target="n1")],
                event_routes=[],
                error_routes=[],
                adjacency={"n1": ["n1"]},
                reverse_adjacency={"n1": ["n1"]},
            ),
            memory={"scope": StringIR("session")},
            hooks={},
            signals={},
            profile="major",
        )

        rendered = emit_canonical(ir)

        self.assertIn('assembly Main@1.0 {', rendered)
        self.assertIn('uses {', rendered)
        self.assertIn('persona Worker@1.0 as worker', rendered)
        self.assertIn('nodes {', rendered)
        self.assertIn('node n1 using Worker@1.0 {', rendered)
        self.assertIn('graph {', rendered)
        self.assertIn('edges {', rendered)
        self.assertNotIn('graph_metadata', rendered)
        self.assertIn('execution {', rendered)

    def test_canonical_file_ir_supports_multiple_artifact_types(self):
        persona = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={"description": StringIR("d")},
            config={"temperature": StringIR("0.2")},
            profile="major",
        )
        expansion = ExpansionIR(
            name="Defaults",
            version="1.0",
            category="general",
            fields={"provider": StringIR("openai")},
            uses=[],
        )
        assembly = AssemblyIR(
            name="Main",
            version="1.0",
            description=None,
            inputs={},
            outputs={},
            uses=[UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")],
            graph=GraphIR(nodes={}, edges=[], directives=[], event_routes=[], error_routes=[]),
            nodes={},
            overrides=[],
            hooks={},
            signals={},
            memory={},
            metadata={},
            profile="major",
        )
        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona},
            clusters={},
            assemblies={"Main@1.0": assembly},
            expansions={"Defaults@1.0": expansion},
        )

        rendered = emit_canonical(file_ir)

        self.assertIn('persona > cognition Analyst@1.0 {', rendered)
        self.assertIn('persona > config Analyst@1.0 {', rendered)
        self.assertIn('assembly Main@1.0 {', rendered)
        self.assertIn('expansion > general Defaults@1.0 {', rendered)

    def test_canonical_chorus_output_is_deterministic_and_sorted(self):
        ir = ChorusIR(
            name="Suite",
            version="1.0",
            assemblies={
                "beta": AssemblyRefIR(alias="beta", name="BetaAssembly", version="2.0"),
                "alpha": AssemblyRefIR(alias="alpha", name="AlphaAssembly", version="1.0"),
            },
            routing=RoutingIR(values={"default": StringIR("alpha")}),
            providers=ProviderConfigIR(values={"llm": StringIR("openai")}),
            memory=MemoryConfigIR(values={"scope": StringIR("session")}),
            safety=SafetyConfigIR(values={"mode": StringIR("strict")}),
            execution=ExecutionFlagsIR(values={"timeout": StringIR("30s")}),
            uses=[
                DependencyIR(dependency_type="cluster", name="Reviewers", version="1.0", alias="reviewers"),
                DependencyIR(dependency_type="persona", name="Analyst", version="1.0", alias="analyst"),
            ],
            metadata=MetadataIR(values={"owner": StringIR("team")}),
        )

        rendered = emit_chorus(ir)

        self.assertEqual(rendered, emit_chorus(ir))
        self.assertLess(rendered.index("assemblies {"), rendered.index("routing {"))
        self.assertLess(rendered.index("routing {"), rendered.index("providers {"))
        self.assertLess(rendered.index("alpha AlphaAssembly@1.0"), rendered.index("beta BetaAssembly@2.0"))
        self.assertLess(rendered.index("cluster Reviewers@1.0 as reviewers"), rendered.index("persona Analyst@1.0 as analyst"))
        self.assertNotIn("//", rendered)

    def test_developer_chorus_output_omits_scaffolding_comments(self):
        ir = ChorusIR(
            name="Suite",
            version="1.0",
            assemblies={"alpha": AssemblyRefIR(alias="alpha", name="AlphaAssembly", version="1.0")},
        )

        rendered = emit_chorus_developer(ir)

        self.assertNotIn("// TODO: Add routing config", rendered)
        self.assertNotIn("// TODO: Add provider config", rendered)
        self.assertNotIn("// TODO: Add safety rules", rendered)

    def test_canonical_chorus_output_round_trips_through_parser(self):
        ir = ChorusIR(
            name="Suite",
            version="1.0",
            assemblies={"alpha": AssemblyRefIR(alias="alpha", name="Main", version="1.0")},
            routing=RoutingIR(values={"default": StringIR("alpha")}),
            metadata=MetadataIR(values={"owner": StringIR("team")}),
        )

        rendered = emit_chorus(ir)
        parsed = parse_chord_text(rendered)
        rebuilt = IRBuilder().build_file_ir(parsed)

        self.assertIn("Suite@1.0", rebuilt.choruses)

    def test_canonical_file_ir_emits_chorus_dispatch(self):
        chorus = ChorusIR(
            name="Suite",
            version="1.0",
            assemblies={"alpha": AssemblyRefIR(alias="alpha", name="Main", version="1.0")},
        )
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={},
            choruses={"Suite@1.0": chorus},
            expansions={},
        )

        rendered = emit_canonical(file_ir)

        self.assertIn('chorus > Suite@1.0 {', rendered)

    def test_unsupported_ir_type_raises_typed_error(self):
        with self.assertRaises(EmitterUnsupportedIRTypeError):
            emit_canonical(object())

    def test_invalid_value_shape_raises_formatting_error(self):
        ir = PersonaEffectiveIR(
            name="Analyst",
            version="1.0",
            fields={"broken": "raw"},  # type: ignore[dict-item]
            profile="major",
        )

        with self.assertRaises(EmitterFormattingError):
            emit_canonical(ir)

    def test_canonical_persona_output_round_trips_through_parser(self):
        ir = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={"description": StringIR("clear")},
            config={},
            profile="major",
        )

        rendered = emit_canonical(ir)
        parsed = parse_chord_text(rendered)
        rebuilt = IRBuilder().build_file_ir(parsed)

        self.assertIn("Analyst@1.0", rebuilt.personas)

    def test_canonical_interpolation_plain_renders_brace_form(self):
        ir = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={
                "description": InterpolatedStringIR(
                    parts=[
                        InterpolationIR(reference=ReferenceIR(path=["node", "output"])),
                    ]
                )
            },
            config={},
            profile="major",
        )

        rendered = emit_canonical(ir)

        self.assertIn("{{node.output}}", rendered)

    def test_canonical_interpolation_filters_render_pipe_syntax(self):
        ir = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={
                "description": InterpolatedStringIR(
                    parts=[
                        "prefix ",
                        InterpolationIR(
                            reference=ReferenceIR(path=["node", "output"]),
                            filters=[
                                FilterCallIR(name="replace", args=[StringIR("a"), StringIR("b")]),
                                FilterCallIR(name="upper"),
                            ],
                        ),
                    ]
                )
            },
            config={},
            profile="major",
        )

        rendered = emit_canonical(ir)

        # The interpolation is emitted inside a JSON-quoted string, so
        # argument quotes appear escaped; assert the unescaped fragments.
        self.assertIn("${node.output | replace(", rendered)
        self.assertIn(' | upper}', rendered)

    def test_canonical_interpolation_filters_round_trip_through_parser(self):
        ir = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={
                "description": InterpolatedStringIR(
                    parts=[
                        InterpolationIR(
                            reference=ReferenceIR(path=["node", "output"]),
                            filters=[
                                FilterCallIR(name="replace", args=[StringIR("a"), StringIR("b")]),
                                FilterCallIR(name="upper"),
                            ],
                        ),
                    ]
                )
            },
            config={},
            profile="major",
        )

        rendered = emit_canonical(ir)
        parsed = parse_chord_text(rendered)
        rebuilt = IRBuilder().build_file_ir(parsed)

        description = rebuilt.personas["Analyst@1.0"].cognition["description"]
        interp = next(p for p in description.parts if isinstance(p, InterpolationIR))
        self.assertEqual(interp.reference.path, ["node", "output"])
        self.assertIsNone(interp.format)
        self.assertEqual([f.name for f in interp.filters], ["replace", "upper"])
        self.assertEqual(
            [arg.value for arg in interp.filters[0].args if isinstance(arg, StringIR)],
            ["a", "b"],
        )

    def test_canonical_interpolation_format_renders_pipe_syntax(self):
        ir = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={
                "description": InterpolatedStringIR(
                    parts=[
                        InterpolationIR(
                            reference=ReferenceIR(path=["node", "output"]),
                            format="json",
                        ),
                    ]
                )
            },
            config={},
            profile="major",
        )

        rendered = emit_canonical(ir)

        self.assertIn("${node.output | json}", rendered)

    def test_canonical_expansion_output_round_trips_through_parser(self):
        ir = ExpansionIR(
            name="Defaults",
            version="1.0",
            category="general",
            fields={"provider": StringIR("openai")},
            uses=[ExpansionDependencyIR(category="general", name="Base", version="1.0", alias="base")],
            profile="major",
        )

        rendered = emit_canonical(ir)
        parsed = parse_chord_text(rendered)
        rebuilt = IRBuilder().build_file_ir(parsed)

        self.assertIn("general:Defaults@1.0", rebuilt.expansions)