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
from chord.ir.types import (
    ClusterEffectiveIR,
    ClusterIR,
    PersonaEffectiveIR,
    PersonaIR,
    value_ir_to_primitive,
)
from chord.parser.ast import parse_chord_text


class ChordAdapterError(ValueError):
    """Raised when Chord/JSON materialization into cognition models fails."""


def _map_fields(values: Mapping[str, Any]) -> dict[str, Any]:
    """Materialise effective-IR fields as primitive mappings.

    Boundary contract (ratified Batch M R-G): the Cognition Engine consumes
    Chord semantics only as ``Mapping[str, Any]`` primitives produced by
    ``chord.ir.types.value_ir_to_primitive`` — never raw ``ValueIR``/IR
    instances.
    """
    return {str(key): value_ir_to_primitive(value) for key, value in sorted(values.items())}


# ---------------------------------------------------------------------------
# M.5.1 persona materialisation fidelity (M-S9 repair family)
#
# The four derivations below replace the previously fabricated constants
# (weights {"base": 1.0}, behaviour_config {"default"...}, hook name lists,
# fixed memory_spec). Each surface is derived from the declared cognition
# fields and omitted when undeclared; no default is fabricated.
# ---------------------------------------------------------------------------


def _derive_weights(cognition: Mapping[str, Any]) -> dict[str, float] | None:
    """Derive the engine-consumable flat weight mapping from declared weights.

    ``WeightCompositionEngine._compose_weights`` consumes a flat
    ``Mapping[str, float]`` and coerces every value with ``float()``
    (cognition/weights/engine.py). Declared weights carry a ``base``
    block of named numeric weights — exactly that shape. Base weights are
    carried verbatim; a declared non-numeric base entry is a semantic
    violation and fails loudly here rather than surfacing later as
    ``WeightCompositionError``.

    ``dynamic_rules`` remain cognition-carried verbatim (this mapping stays
    flat); since M.5.4.D-2 they are evaluated by the engine inside the
    weight-composition pipeline via
    ``WeightCompositionEngine._extract_dynamic_rules`` — the engine is the
    authority for rule application (G-1 Option A Engine-Composed); the LLM
    consumes only the realised effective weights and evaluation trace.
    """
    weights = cognition.get("weights")
    if weights is None:
        return None
    if not isinstance(weights, Mapping):
        raise ChordAdapterError("declared weights must be a mapping")
    base = weights.get("base")
    if base is None:
        return None
    if not isinstance(base, Mapping):
        raise ChordAdapterError("declared weights.base must be a mapping")
    derived: dict[str, float] = {}
    for key, value in base.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ChordAdapterError(f"declared weight '{key}' is not numeric")
        derived[str(key)] = float(value)
    return derived


def _derive_behaviour_config(cognition: Mapping[str, Any]) -> dict[str, Any] | None:
    """Carry declared behaviour modes without inventing trigger semantics.

    ``BehaviourEngine`` consumes ``{"active_modes": [names], "triggers":
    {mode: {user_intent|risk_level}}}`` and treats a mode rule with absent
    constraint keys as unconstrained-always-triggering
    (cognition/behaviour/engine.py:53-81). Declared triggers are typed objects
    (``{type, threshold}``) with no defined projection onto that string
    equality model, so only the mode names are carried: declared modes are
    active, and no trigger condition is fabricated. Declared mode
    configurations (triggers/actions/output_requirements) remain verbatim in
    ``cognition["behaviour_modes"]``.
    """
    modes = cognition.get("behaviour_modes")
    if modes is None:
        return None
    if not isinstance(modes, Mapping):
        raise ChordAdapterError("declared behaviour_modes must be a mapping")
    return {"active_modes": [str(mode) for mode in modes.keys()]}


def _derive_hooks_config(cognition: Mapping[str, Any]) -> dict[str, Any] | None:
    """Carry declared hooks verbatim in the hook-runtime stage-key shape.

    ``HookOrchestrationRuntime._run_stage_hooks`` reads ``hooks_config`` as a
    mapping of stage key to a list of string/mapping descriptors
    (cognition/hooks/runtime.py:124-151), which is exactly the declared
    ``hooks`` grammar. Carried verbatim; a non-list stage value fails loudly
    at materialisation instead of surfacing later as
    ``HookExecutionError``.
    """
    hooks = cognition.get("hooks")
    if hooks is None:
        return None
    if not isinstance(hooks, Mapping):
        raise ChordAdapterError("declared hooks must be a mapping")
    derived: dict[str, Any] = {}
    for stage, entries in hooks.items():
        if not isinstance(entries, list):
            raise ChordAdapterError(f"declared hooks.{stage} must be a list")
        derived[str(stage)] = list(entries)
    return derived


def _derive_memory_spec(cognition: Mapping[str, Any]) -> dict[str, Any] | None:
    """Project declared memory into the EphemeralMemoryManager spec shape.

    ``EphemeralMemoryManager._build_snapshot`` consumes ``{scope, retention,
    fields}`` where ``fields`` is a list of strings or ``{name, default}``
    mappings (cognition/memory/manager.py:119-143). Declared memory fields
    are a name-to-type mapping; the declared field names are carried as
    ``{name}`` entries (the declared type annotations are not defaults and
    remain verbatim in ``cognition["memory"]``).
    """
    memory = cognition.get("memory")
    if memory is None:
        return None
    if not isinstance(memory, Mapping):
        raise ChordAdapterError("declared memory must be a mapping")
    spec: dict[str, Any] = {}
    if memory.get("scope") is not None:
        spec["scope"] = memory.get("scope")
    if memory.get("retention") is not None:
        spec["retention"] = memory.get("retention")
    fields = memory.get("fields")
    if fields is not None:
        if isinstance(fields, Mapping):
            spec["fields"] = [{"name": str(name)} for name in fields.keys()]
        elif isinstance(fields, list):
            spec["fields"] = list(fields)
        else:
            raise ChordAdapterError(
                "declared memory.fields must be a mapping or list"
            )
    return spec


def _persona_model_payload(effective: PersonaEffectiveIR) -> dict[str, Any]:
    cognition = _map_fields(effective.fields)
    payload: dict[str, Any] = {
        "persona_id": effective.name.lower().replace(" ", "_"),
        "version": effective.version,
        "cognition": cognition,
        "config": {
            "required_output_fields": ["persona_id", "prompt", "input_payload"],
            "source": "chord.effective_ir",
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
    # M.5.1 fidelity: derive engine-consumable surfaces from the declared
    # cognition fields; omit whatever the persona does not declare.
    derived_weights = _derive_weights(cognition)
    if derived_weights is not None:
        payload["weights"] = derived_weights
    derived_behaviour = _derive_behaviour_config(cognition)
    if derived_behaviour is not None:
        payload["behaviour_config"] = derived_behaviour
    derived_hooks = _derive_hooks_config(cognition)
    if derived_hooks is not None:
        payload["hooks_config"] = derived_hooks
    derived_memory = _derive_memory_spec(cognition)
    if derived_memory is not None:
        payload["memory_spec"] = derived_memory
    return payload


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
    payload: dict[str, Any] = {
        "persona_id": persona_ir.name.lower().replace(" ", "_"),
        "version": persona_ir.version,
        "cognition": cognition,
        "config": config,
        "metadata": {"source": "stdlib.ir", "profile": persona_ir.profile},
    }
    # M.5.1 fidelity (M-S9 repair family, R11 #5): the stdlib-IR path previously
    # hardcoded weights/memory_spec and carried no behaviour_config/hooks_config
    # at all, making authored persona surfaces inert. Derive from the declared
    # cognition fields; omit whatever the persona does not declare.
    derived_weights = _derive_weights(cognition)
    if derived_weights is not None:
        payload["weights"] = derived_weights
    derived_behaviour = _derive_behaviour_config(cognition)
    if derived_behaviour is not None:
        payload["behaviour_config"] = derived_behaviour
    derived_hooks = _derive_hooks_config(cognition)
    if derived_hooks is not None:
        payload["hooks_config"] = derived_hooks
    derived_memory = _derive_memory_spec(cognition)
    if derived_memory is not None:
        payload["memory_spec"] = derived_memory
    return payload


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
