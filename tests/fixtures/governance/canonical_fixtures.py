from __future__ import annotations

import copy

from chord.ir.types import (
    AssemblyIR,
    AssemblyRefIR,
    BooleanIR,
    ChordFileIR,
    ChorusIR,
    ClusterIR,
    GraphIR,
    MapIR,
    NumberIR,
    PersonaIR,
    PostureDefinitionIR,
    ProfileDefinitionIR,
    RunChorusIR,
    ScenaIR,
    StringIR,
    UseIR,
    ValueIR,
)


def _meta_block(prefix: str) -> dict[str, ValueIR]:
    return {
        "behavioral": MapIR(entries={f"{prefix}_reasoning": StringIR("disciplined")}),
        "lifecycle": MapIR(entries={f"{prefix}_review_days": NumberIR(30)}),
        "forensics": MapIR(entries={f"{prefix}_trace": StringIR("full")}),
        "ethics": MapIR(entries={f"{prefix}_safety": StringIR("strict")}),
        "metadata": MapIR(entries={f"{prefix}_tag": StringIR("canon")}),
    }


def canonical_profiles() -> dict[str, ProfileDefinitionIR]:
    return {
        "base@1.0": ProfileDefinitionIR(
            name="base",
            version="1.0",
            posture="standard@1.0",
            identity={"owner": StringIR("core")},
            governance={"risk_class": StringIR("medium"), "auditability": StringIR("standard")},
            compatibility={"provider_tier": StringIR("standard")},
            metadata=_meta_block("base"),
        ),
        "regulated@1.0": ProfileDefinitionIR(
            name="regulated",
            version="1.0",
            posture="strict@1.0",
            identity={"owner": StringIR("compliance")},
            governance={"risk_class": StringIR("high"), "auditability": StringIR("full")},
            compatibility={"provider_tier": StringIR("enterprise")},
            metadata=_meta_block("regulated"),
        ),
        "org-overrides@1.0": ProfileDefinitionIR(
            name="org-overrides",
            version="1.0",
            posture="standard@1.0",
            identity={"owner": StringIR("org")},
            governance={"auditability": StringIR("enhanced"), "safety_mode": StringIR("raise-aligned")},
            compatibility={"provider_tier": StringIR("standard")},
            metadata=_meta_block("org"),
        ),
        "chorais@1.0": ProfileDefinitionIR(
            name="chorais",
            version="1.0",
            posture="raise-aligned@1.0",
            identity={"owner": StringIR("chorais")},
            governance={"risk_class": StringIR("medium"), "auditability": StringIR("strict")},
            compatibility={"provider_tier": StringIR("standard")},
            metadata=_meta_block("chorais"),
        ),
        "broken-posture@1.0": ProfileDefinitionIR(
            name="broken-posture",
            version="1.0",
            posture="missing-posture@1.0",
            identity={"owner": StringIR("broken")},
            governance={"risk_class": StringIR("medium")},
            compatibility={"provider_tier": StringIR("standard")},
            metadata=_meta_block("broken"),
        ),
    }


def canonical_postures() -> dict[str, PostureDefinitionIR]:
    return {
        "raise-aligned@1.0": PostureDefinitionIR(
            name="raise-aligned",
            version="1.0",
            defaults={"governance": MapIR(entries={"auditability": StringIR("strict")})},
            requires={"governance": MapIR(entries={"risk_class": StringIR("medium")})},
            forbids={"governance": MapIR(entries={"allow_unsafe": StringIR("true")})},
            compatibility={"provider_tier": StringIR("standard")},
        ),
        "standard@1.0": PostureDefinitionIR(
            name="standard",
            version="1.0",
            defaults={"governance": MapIR(entries={"retention": StringIR("90d")})},
            requires={"governance": MapIR(entries={"risk_class": StringIR("medium")})},
            forbids={"governance": MapIR(entries={"allow_unsafe": StringIR("true")})},
            compatibility={"provider_tier": StringIR("standard")},
        ),
        "strict@1.0": PostureDefinitionIR(
            name="strict",
            version="1.0",
            defaults={"governance": MapIR(entries={"retention": StringIR("365d")})},
            requires={"governance": MapIR(entries={"risk_class": StringIR("high")})},
            forbids={"governance": MapIR(entries={"allow_unsafe": StringIR("true")})},
            compatibility={"provider_tier": StringIR("enterprise")},
        ),
    }


def canonical_entities() -> dict[str, object]:
    persona_default = PersonaIR(name="PersonaDefault", version="1.0", cognition={}, config={})
    persona_single = PersonaIR(
        name="PersonaSingle",
        version="1.0",
        cognition={},
        config={},
        profile_refs=["base@1.0"],
    )
    persona_multi = PersonaIR(
        name="PersonaMulti",
        version="1.0",
        cognition={},
        config={},
        profile_refs=["base@1.0", "org-overrides@1.0"],
        governance={"auditability": StringIR("entity-override")},
    )

    cluster_default = ClusterIR(name="ClusterDefault", version="1.0", cognition={}, config={})
    cluster_multi = ClusterIR(
        name="ClusterMulti",
        version="1.0",
        cognition={},
        config={},
        profile_refs=["base@1.0", "org-overrides@1.0"],
    )

    assembly = AssemblyIR(
        name="AssemblyMain",
        version="1.0",
        description="canonical assembly",
        inputs={},
        outputs={},
        uses=[
            UseIR(kind="persona", name="PersonaMulti", version="1.0", alias="persona_main"),
            UseIR(kind="cluster", name="ClusterMulti", version="1.0", alias="cluster_main"),
        ],
        graph=GraphIR(nodes={}, edges=[], directives=[], event_routes=[], error_routes=[]),
        nodes={},
        overrides=[],
        hooks={},
        signals={},
        memory={},
        metadata={},
        profile_refs=["base@1.0"],
    )

    chorus = ChorusIR(
        name="ChorusMain",
        version="1.0",
        assemblies={
            "main": AssemblyRefIR(alias="main", name="AssemblyMain", version="1.0"),
        },
        profile_refs=["base@1.0"],
    )

    scena = ScenaIR(
        name="ScenaMain",
        version="1.0",
        run=RunChorusIR(name="ChorusMain", version="1.0"),
        profile_refs=["base@1.0"],
    )

    return {
        "persona_default": persona_default,
        "persona_single": persona_single,
        "persona_multi": persona_multi,
        "cluster_default": cluster_default,
        "cluster_multi": cluster_multi,
        "assembly": assembly,
        "chorus": chorus,
        "scena": scena,
    }


def build_success_file_ir() -> ChordFileIR:
    profiles = canonical_profiles()
    postures = canonical_postures()
    entities = canonical_entities()

    return ChordFileIR(
        personas={
            "PersonaDefault@1.0": copy.deepcopy(entities["persona_default"]),
            "PersonaSingle@1.0": copy.deepcopy(entities["persona_single"]),
            "PersonaMulti@1.0": copy.deepcopy(entities["persona_multi"]),
        },
        clusters={
            "ClusterDefault@1.0": copy.deepcopy(entities["cluster_default"]),
            "ClusterMulti@1.0": copy.deepcopy(entities["cluster_multi"]),
        },
        assemblies={
            "AssemblyMain@1.0": copy.deepcopy(entities["assembly"]),
        },
        profiles={
            key: copy.deepcopy(value)
            for key, value in profiles.items()
            if key != "broken-posture@1.0"
        },
        postures=copy.deepcopy(postures),
        choruses={
            "ChorusMain@1.0": copy.deepcopy(entities["chorus"]),
        },
        scenas={
            "ScenaMain@1.0": copy.deepcopy(entities["scena"]),
        },
        expansions={},
    )


def build_failure_file_ir(scenario: str) -> ChordFileIR:
    profiles = canonical_profiles()
    postures = canonical_postures()
    entities = canonical_entities()

    if scenario == "unknown_profile":
        persona = PersonaIR(
            name="PersonaFail",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["missing@1.0"],
        )
        return ChordFileIR(
            personas={"PersonaFail@1.0": persona},
            clusters={},
            assemblies={},
            profiles={},
            postures=copy.deepcopy(postures),
            choruses={},
            scenas={},
            expansions={},
        )

    if scenario == "unknown_posture":
        persona = PersonaIR(
            name="PersonaFail",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["broken-posture@1.0"],
        )
        return ChordFileIR(
            personas={"PersonaFail@1.0": persona},
            clusters={},
            assemblies={},
            profiles={"broken-posture@1.0": copy.deepcopy(profiles["broken-posture@1.0"])},
            postures=copy.deepcopy(postures),
            choruses={},
            scenas={},
            expansions={},
        )

    if scenario == "conflicting_posture":
        persona = PersonaIR(
            name="PersonaFail",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["base@1.0", "regulated@1.0"],
        )
        return ChordFileIR(
            personas={"PersonaFail@1.0": persona},
            clusters={},
            assemblies={},
            profiles={
                "base@1.0": copy.deepcopy(profiles["base@1.0"]),
                "regulated@1.0": copy.deepcopy(profiles["regulated@1.0"]),
            },
            postures=copy.deepcopy(postures),
            choruses={},
            scenas={},
            expansions={},
        )

    if scenario == "requires_violation":
        persona = PersonaIR(
            name="PersonaFail",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["base@1.0"],
            governance={"risk_class": StringIR("low")},
        )
        return ChordFileIR(
            personas={"PersonaFail@1.0": persona},
            clusters={},
            assemblies={},
            profiles={"base@1.0": copy.deepcopy(profiles["base@1.0"])},
            postures=copy.deepcopy(postures),
            choruses={},
            scenas={},
            expansions={},
        )

    if scenario == "forbids_violation":
        persona = PersonaIR(
            name="PersonaFail",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["base@1.0"],
            governance={"allow_unsafe": StringIR("true")},
        )
        return ChordFileIR(
            personas={"PersonaFail@1.0": persona},
            clusters={},
            assemblies={},
            profiles={"base@1.0": copy.deepcopy(profiles["base@1.0"])},
            postures=copy.deepcopy(postures),
            choruses={},
            scenas={},
            expansions={},
        )

    if scenario == "persona_chain_failure":
        persona = PersonaIR(
            name="PersonaMulti",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["missing@1.0"],
        )
        return ChordFileIR(
            personas={"PersonaMulti@1.0": persona},
            clusters={"ClusterMulti@1.0": copy.deepcopy(entities["cluster_multi"])},
            assemblies={"AssemblyMain@1.0": copy.deepcopy(entities["assembly"])},
            profiles={"base@1.0": copy.deepcopy(profiles["base@1.0"])},
            postures=copy.deepcopy(postures),
            choruses={"ChorusMain@1.0": copy.deepcopy(entities["chorus"])},
            scenas={"ScenaMain@1.0": copy.deepcopy(entities["scena"])},
            expansions={},
        )

    if scenario == "cluster_chain_failure":
        cluster = ClusterIR(
            name="ClusterMulti",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["missing@1.0"],
        )
        return ChordFileIR(
            personas={"PersonaMulti@1.0": copy.deepcopy(entities["persona_multi"])},
            clusters={"ClusterMulti@1.0": cluster},
            assemblies={"AssemblyMain@1.0": copy.deepcopy(entities["assembly"])},
            profiles={"base@1.0": copy.deepcopy(profiles["base@1.0"])},
            postures=copy.deepcopy(postures),
            choruses={"ChorusMain@1.0": copy.deepcopy(entities["chorus"])},
            scenas={"ScenaMain@1.0": copy.deepcopy(entities["scena"])},
            expansions={},
        )

    if scenario == "assembly_chain_failure":
        assembly = copy.deepcopy(entities["assembly"])
        assembly.profile_refs = ["missing@1.0"]
        return ChordFileIR(
            personas={"PersonaMulti@1.0": copy.deepcopy(entities["persona_multi"])},
            clusters={"ClusterMulti@1.0": copy.deepcopy(entities["cluster_multi"])},
            assemblies={"AssemblyMain@1.0": assembly},
            profiles={"base@1.0": copy.deepcopy(profiles["base@1.0"])},
            postures=copy.deepcopy(postures),
            choruses={"ChorusMain@1.0": copy.deepcopy(entities["chorus"])},
            scenas={"ScenaMain@1.0": copy.deepcopy(entities["scena"])},
            expansions={},
        )

    raise ValueError(f"Unknown governance failure fixture scenario: {scenario}")


def _value_payload(value: ValueIR | object) -> object:
    if isinstance(value, StringIR):
        return {"type": "string", "value": value.value}
    if isinstance(value, NumberIR):
        return {"type": "number", "value": value.value}
    if isinstance(value, BooleanIR):
        return {"type": "boolean", "value": value.value}
    if isinstance(value, MapIR):
        return {
            "type": "map",
            "entries": {
                key: _value_payload(value.entries[key])
                for key in sorted(value.entries)
            },
        }
    return repr(value)


def envelope_payload(envelope: object) -> dict[str, object]:
    data = {
        "posture_ref": envelope.posture_ref,
        "profiles": list(envelope.profiles),
    }
    for block in (
        "identity",
        "governance",
        "behavioral",
        "lifecycle",
        "forensics",
        "ethics",
        "compatibility",
        "metadata",
    ):
        raw = getattr(envelope, block)
        data[block] = {
            key: _value_payload(raw[key])
            for key in sorted(raw)
        }
    return data


def diagnostics_payload(exc: object) -> list[dict[str, object]]:
    rows = list(exc.diagnostics_as_dicts())
    normalized: list[dict[str, object]] = []
    for row in rows:
        normalized.append(
            {
                "code": row["code"],
                "message": row["message"],
                "stage": row["stage"],
                "entity": row["entity"],
                "governance": row["governance"],
                "details": row["details"],
                "source": row["source"],
            }
        )
    return normalized


def retroactive_x58_alignment_payload() -> dict[str, object]:
    """Compatibility payload documenting X.5.7 fixture alignment for X.5.8 runtime semantics."""
    return {
        "diagnostics_include_stage": True,
        "source_provenance_populated": True,
        "gate1_scope": ["persona", "cluster"],
        "effective_ir_contract": "X.5.7.3",
        "posture_validation_contract": "X.5.7.3",
        "failure_semantics_contract": "X.5.7.7a",
        "reserved_non_deterministic_merge_code": "governance.merge.non_deterministic",
        "supported_failure_scenarios": [
            "unknown_profile",
            "unknown_posture",
            "conflicting_posture",
            "requires_violation",
            "forbids_violation",
            "persona_chain_failure",
            "cluster_chain_failure",
            "assembly_chain_failure",
        ],
    }
