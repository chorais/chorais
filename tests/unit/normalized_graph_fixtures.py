from chord.ir.types import (
    EdgeIR,
    AssemblyEffectiveIR,
    ErrorRouteIR,
    EventRouteIR,
    GraphIR,
    NameVersionRef,
    NodeIR,
    StringIR,
)


def _node(node_id: str) -> NodeIR:
    return NodeIR(
        id=node_id,
        using=NameVersionRef(name="Analyst", version="1.0"),
        args={"prompt": StringIR("go")},
        routing={},
        providers={"strategy": StringIR("default")},
        models={"primary": StringIR("gpt")},
        execution={},
        memory={"scope": StringIR("session")},
        generic_blocks={},
        hooks={},
        signals={},
    )


def build_normalizer_happy_fixture() -> AssemblyEffectiveIR:
    nodes = {
        "n1": _node("n1"),
        "n2": _node("n2"),
        "n3": _node("n3"),
    }
    graph = GraphIR(
        nodes=nodes,
        edges=[EdgeIR(source="n1", target="n3"), EdgeIR(source="n2", target="n3")],
        directives=[],
        event_routes=[
            EventRouteIR(event="Start", target="n1"),
            EventRouteIR(event="start", target="n1"),
        ],
        error_routes=[
            ErrorRouteIR(source="any", target="n2"),
            ErrorRouteIR(source="any", target="n2"),
        ],
    )
    return AssemblyEffectiveIR(
        name="Main",
        version="1.0",
        description=None,
        metadata={},
        inputs={},
        outputs={},
        uses={"analyst": NameVersionRef(name="Analyst", version="1.0")},
        nodes=nodes,
        graph=graph,
        memory={},
        hooks={},
        signals={},
        overrides_applied=True,
    )


def build_unready_node_fixture() -> AssemblyEffectiveIR:
    effective = build_normalizer_happy_fixture()
    # Deliberately break readiness to ensure validation surfaces node issues.
    effective.nodes["n2"].providers = None  # type: ignore[assignment]
    return effective
