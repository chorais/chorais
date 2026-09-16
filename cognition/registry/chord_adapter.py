from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from cognition.cluster.model import ClusterDefinition
from cognition.persona.model import PersonaDefinition
from chorais.scena.ast import ScenaAST
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.expansion.api import expand_scena
from chorais.scena.validation.api import validate_scena
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ClusterEffectiveIR, ClusterIR, PersonaEffectiveIR, PersonaIR
from chord.parser.ast import parse_chord_text
from chord.pipeline_v2.lowering import _value_ir_to_primitive


class ChordAdapterError(ValueError):
    """Raised when Chord/JSON materialization into cognition models fails."""


def _map_fields(values: Mapping[str, Any]) -> dict[str, Any]:
    return {str(key): _value_ir_to_primitive(value) for key, value in sorted(values.items())}


def _persona_model_payload(effective: PersonaEffectiveIR) -> dict[str, Any]:
    return {
        "persona_id": effective.name.lower().replace(" ", "_"),
        "version": effective.version,
        "cognition": _map_fields(effective.fields),
        "config": {
            "required_output_fields": ["persona_id", "prompt", "input_payload"],
            "source": "chord.effective_ir",
        },
        "weights": {"base": 1.0},
        "behaviour_config": {
            "active_modes": ["default"],
            "triggers": {"default": {"user_intent": "analysis"}},
        },
        "hooks_config": {
            "before_reasoning": ["pre_persona"],
            "after_reasoning": ["post_persona"],
        },
        "memory_spec": {
            "scope": "node",
            "retention": "ephemeral",
            "fields": ["working_set"],
        },
        "governance_spec": {
            "profile": effective.profile,
            "identity": effective.identity_metadata,
            "governance": effective.governance_metadata,
            "compatibility": effective.compatibility_metadata,
            "lifecycle": effective.lifecycle_metadata,
            "forensics": effective.forensics_metadata,
            "ethics": effective.ethical_metadata,
        },
        "metadata": {
            "source": "chord",
            "effective_profile": effective.profile,
        },
    }


def _cluster_model_payload(effective: ClusterEffectiveIR) -> dict[str, Any]:
    return {
        "cluster_id": effective.name.lower().replace(" ", "_"),
        "version": effective.version,
        "cognition": _map_fields(effective.fields),
        "config": {
            "output_type": "cluster_result",
            "source": "chord.effective_ir",
        },
        "persona_ids": [],
        "weights": {"base": 1.0},
        "hooks_config": {
            "before_cluster": ["pre_cluster"],
            "after_cluster": ["post_cluster"],
        },
        "memory_spec": {
            "scope": "cluster",
            "retention": "ephemeral",
            "fields": ["cluster_state"],
        },
        "governance_spec": {
            "profile": effective.profile,
            "identity": effective.identity_metadata,
            "governance": effective.governance_metadata,
            "compatibility": effective.compatibility_metadata,
            "lifecycle": effective.lifecycle_metadata,
            "forensics": effective.forensics_metadata,
            "ethics": effective.ethical_metadata,
        },
        "metadata": {
            "source": "chord",
            "effective_profile": effective.profile,
        },
    }


def _persona_model_payload_from_ir(persona_ir: PersonaIR) -> dict[str, Any]:
    cognition = _map_fields(persona_ir.cognition)
    config = _map_fields(persona_ir.config)
    if "required_output_fields" not in config:
        config["required_output_fields"] = ["persona_id", "prompt", "input_payload"]
    return {
        "persona_id": persona_ir.name.lower().replace(" ", "_"),
        "version": persona_ir.version,
        "cognition": cognition,
        "config": config,
        "weights": {"base": 1.0},
        "memory_spec": {"scope": "node", "retention": "ephemeral", "fields": ["working_set"]},
        "metadata": {"source": "stdlib.ir", "profile": persona_ir.profile},
    }


def _cluster_model_payload_from_ir(cluster_ir: ClusterIR) -> dict[str, Any]:
    cognition = _map_fields(cluster_ir.cognition)
    config = _map_fields(cluster_ir.config)
    if "output_type" not in config:
        config["output_type"] = "cluster_result"
    return {
        "cluster_id": cluster_ir.name.lower().replace(" ", "_"),
        "version": cluster_ir.version,
        "cognition": cognition,
        "config": config,
        "persona_ids": [],
        "weights": {"base": 1.0},
        "memory_spec": {"scope": "cluster", "retention": "ephemeral", "fields": ["cluster_state"]},
        "metadata": {"source": "stdlib.ir", "profile": cluster_ir.profile},
    }


def compile_chord_file(path: Path, *, kind: str) -> Any:
    source = path.read_text(encoding="utf-8")
    ast = parse_chord_text(source, filename=str(path))
    file_ir = IRBuilder().build_file_ir(ast)
    builder = EffectiveIRBuilder(file_ir)

    # Keep parity with the canonical scena pipeline for chord source processing.
    for scena_ir in file_ir.scenas.values():
        scena_effective = builder.build_scena_effective_ir(scena_ir, registry=None)
        scena_ast = ScenaAST.from_effective_ir(scena_effective)
        validated = validate_scena(scena_ast, registry=None)
        expanded = expand_scena(validated, registry=None)
        canonicalise(expanded)

    if kind == "persona":
        if not file_ir.personas:
            raise ChordAdapterError(f"No persona declaration found in chord file: {path}")
        persona_ir = next(iter(file_ir.personas.values()))
        effective = builder.build_effective_persona(persona_ir)
        return PersonaDefinition.load_from_dict(_persona_model_payload(effective))

    if kind == "cluster":
        if not file_ir.clusters:
            raise ChordAdapterError(f"No cluster declaration found in chord file: {path}")
        cluster_ir = next(iter(file_ir.clusters.values()))
        effective = builder.build_effective_cluster(cluster_ir)
        return ClusterDefinition.load_from_dict(_cluster_model_payload(effective))

    raise ChordAdapterError(f"Unsupported chord artifact kind: {kind}")


def load_json_manifest(path: Path, *, kind: str) -> Any:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, Mapping):
        raise ChordAdapterError(f"Expected JSON object for {kind} manifest: {path}")

    if kind == "persona":
        return PersonaDefinition.load_from_dict(payload)
    if kind == "cluster":
        return ClusterDefinition.load_from_dict(payload)
    raise ChordAdapterError(f"Unsupported manifest artifact kind: {kind}")


def materialize_persona_ir(persona_ir: PersonaIR):
    return PersonaDefinition.load_from_dict(_persona_model_payload_from_ir(persona_ir))


def materialize_cluster_ir(cluster_ir: ClusterIR):
    return ClusterDefinition.load_from_dict(_cluster_model_payload_from_ir(cluster_ir))
