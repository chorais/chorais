from chord.ir.types import (
    AssemblyIR,
    BooleanIR,
    ChordFileIR,
    ClusterIR,
    GraphDirectiveIR,
    GraphIR,
    ListIR,
    MapIR,
    NodeIR,
    PersonaIR,
    ReferenceIR,
    StringIR,
    UseIR,
)


def _empty_graph() -> GraphIR:
    return GraphIR(nodes={}, edges=[], directives=[], event_routes=[], error_routes=[])


def build_happy_path_fixture() -> tuple[ChordFileIR, AssemblyIR]:
    persona = PersonaIR(
        name="Analyst",
        version="1.0",
        cognition={
            "args": MapIR(entries={"tone": StringIR("formal"), "verbosity": StringIR("high")}),
            "metadata": MapIR(entries={"persona_tag": StringIR("p")}),
            "metadata_propagation": MapIR(
                entries={"include": ListIR(items=[StringIR("persona_tag")])}
            ),
        },
        config={
            "args": MapIR(entries={"tone": StringIR("concise")}),
            "memory": MapIR(entries={"retention": StringIR("long")}),
        },
    )

    cluster = ClusterIR(
        name="Debate",
        version="2.0",
        cognition={
            "providers": MapIR(entries={"strategy": StringIR("deliberative")}),
            "metadata": MapIR(entries={"cluster_tag": StringIR("c")}),
            "metadata_propagation": MapIR(entries={"enabled": BooleanIR(True)}),
        },
        config={},
    )

    n1 = NodeIR(
        id="n1",
        using="analyst",
        args={"prompt": ReferenceIR(path=["inputs", "query"])},
        routing={},
        providers={},
        models={},
        execution={},
        memory={"local": StringIR("x")},
        generic_blocks={"metadata": {"node_tag": StringIR("n1")}},
        hooks={},
        signals={},
    )

    n2 = NodeIR(
        id="n2",
        using="debate",
        args={},
        routing={},
        providers={"strategy_ref": ReferenceIR(path=["debate", "providers", "strategy"])},
        models={},
        execution={},
        memory={},
        generic_blocks={},
        hooks={},
        signals={},
    )

    graph = _empty_graph()
    graph.directives = [
        GraphDirectiveIR(
            name="bind",
            reference=ReferenceIR(path=["analyst", "metadata", "persona_tag"]),
            params={"q": ReferenceIR(path=["inputs", "query"])},
        )
    ]

    assembly = AssemblyIR(
        name="Main",
        version="1.0",
        description="e2e",
        inputs={"query": StringIR("what happened?")},
        outputs={"result": ReferenceIR(path=["n1", "out"])},
        uses=[
            UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst"),
            UseIR(kind="cluster", name="Debate", version="2.0", alias="debate"),
        ],
        graph=graph,
        nodes={"n1": n1, "n2": n2},
        overrides=[],
        hooks={},
        signals={},
        memory={},
        metadata={"owner": StringIR("assembly-owner")},
    )

    file_ir = ChordFileIR(
        personas={"Analyst@1.0": persona},
        clusters={"Debate@2.0": cluster},
        assemblies={"Main@1.0": assembly},
    )
    return file_ir, assembly


def build_metadata_conflict_fixture() -> tuple[ChordFileIR, AssemblyIR]:
    persona = PersonaIR(
        name="Analyst",
        version="1.0",
        cognition={
            "metadata": MapIR(entries={"owner": StringIR("persona")}),
            "metadata_propagation": MapIR(
                entries={
                    "include": ListIR(items=[StringIR("owner")]),
                    "exclude": ListIR(items=[StringIR("owner")]),
                }
            ),
        },
        config={},
    )

    node = NodeIR(
        id="n1",
        using="analyst",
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
        name="Main",
        version="1.0",
        description=None,
        inputs={},
        outputs={"result": ReferenceIR(path=["n1", "out"])},
        uses=[UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")],
        graph=_empty_graph(),
        nodes={"n1": node},
        overrides=[],
        hooks={},
        signals={},
        memory={},
        metadata={},
    )

    file_ir = ChordFileIR(
        personas={"Analyst@1.0": persona},
        clusters={},
        assemblies={"Main@1.0": assembly},
    )
    return file_ir, assembly
