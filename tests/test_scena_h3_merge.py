import pytest

from chord.ir.types import ScenaIR, StageIR, ValueIR, MetadataIR
from chord.lowering.scena_merge import ScenaMerger, ScenaMergeError


def _make_scena(name: str, version: str = "1.0", extends: str | None = None, stages: dict[str, StageIR] = None, metadata: dict = None) -> ScenaIR:
    s = ScenaIR(name=name, version=version, extends=extends)
    if stages:
        s.stages = stages
    if metadata:
        s.metadata = MetadataIR(values=metadata)
    return s


def test_merge_fragments():
    merger = ScenaMerger()

    frag1 = _make_scena("Main", stages={"A": StageIR(id="A", name="A")})
    frag2 = _make_scena("Main", stages={"B": StageIR(id="B", name="B")})

    merged = merger.merge_scenas({"Main@1.0": [frag1, frag2]})
    assert "Main@1.0" in merged

    main = merged["Main@1.0"]
    assert len(main.stages) == 2
    assert main.stages["A"].name == "A"
    assert main.stages["B"].name == "B"
    assert main.origins["stages.A"] == "fragment:0"
    assert main.origins["stages.B"] == "fragment:1"


def test_inheritance():
    merger = ScenaMerger()

    parent = _make_scena("Parent", stages={"A": StageIR(id="A", name="A")})
    child = _make_scena("Child", extends="Parent@1.0", stages={
        "A": StageIR(id="A", name="A", source_order=1),
        "B": StageIR(id="B", name="B", source_order=2)
    })

    merged = merger.merge_scenas({
        "Parent@1.0": [parent],
        "Child@1.0": [child]
    })

    c = merged["Child@1.0"]
    assert len(c.stages) == 2
    assert c.stages["A"].name == "A"
    assert c.stages["A"].source_order == 1 # Overridden
    assert c.stages["B"].name == "B"

    assert c.origins["stages.A"] == "fragment:0"
    assert c.origins["stages.B"] == "fragment:0"


def test_circular_inheritance():
    merger = ScenaMerger()

    a = _make_scena("A", extends="B@1.0")
    b = _make_scena("B", extends="A@1.0")

    with pytest.raises(ScenaMergeError, match="SCENA_INHERITANCE_CYCLE"):
        merger.merge_scenas({"A@1.0": [a], "B@1.0": [b]})


def test_missing_parent():
    merger = ScenaMerger()

    child = _make_scena("Child", extends="MissingParent")

    with pytest.raises(ScenaMergeError, match="SCENA_INHERITANCE_SCENA_UNKNOWN"):
        merger.merge_scenas({"Child@1.0": [child]})


def test_metadata_merge():
    merger = ScenaMerger()

    parent = _make_scena("Parent", metadata={"timeout_ms": 5000, "owner": "platform"})
    child = _make_scena("Child", extends="Parent@1.0", metadata={"timeout_ms": 1000})

    merged = merger.merge_scenas({"Parent@1.0": [parent], "Child@1.0": [child]})
    c = merged["Child@1.0"]
    assert c.metadata.values["timeout_ms"] == 1000
    assert c.metadata.values["owner"] == "platform"
    assert c.origins["metadata.timeout_ms"] == "fragment:0"
    assert c.origins["metadata.owner"] == "extends:Parent@1.0"


def test_metadata_type_conflict():
    merger = ScenaMerger()

    parent = _make_scena("Parent", metadata={"timeout_ms": 5000})
    child = _make_scena("Child", extends="Parent@1.0", metadata={"timeout_ms": "fast"})

    # H.3.3: metadata type conflicts are recorded on the merged scena's `conflicts`
    # list for downstream reporting; only cycles/missing parents raise ScenaMergeError.
    merged = merger.merge_scenas({"Parent@1.0": [parent], "Child@1.0": [child]})
    c = merged["Child@1.0"]
    assert "SCENA_INHERITANCE_METADATA_TYPE_MISMATCH" in [conflict["code"] for conflict in c.conflicts]