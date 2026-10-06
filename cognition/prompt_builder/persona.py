"""
Persona Prompt Builder Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from typing import Any, Mapping

from cognition.engine.contracts import (
    ExecutionContext,
    PersonaModel,
)
from cognition.engine.exceptions import PromptBuildError


class PersonaPromptBuilder:
    """
    PersonaPromptBuilder constructs the structured prompt object for a persona.

    This builder does NOT integrate with any LLM provider.
    It returns a pure structured prompt dictionary as defined in the design docs.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    # M.5.4.A-2 Area G: interpretation of declared io_schema field-type tokens
    # as cognition conformance declarations. Derived from the tokens the
    # existing chord grammar already carries (mapValue passthrough) — no new
    # language constructs. Unrecognised tokens are carried verbatim (advisory
    # only; C-2 ruling: conformance/annotation/acceptance, never deterministic
    # enforcement).
    _TYPE_INTERPRETATIONS: dict[str, str] = {
        "string": "text",
        "float": "number",
        "number": "number",
        "int": "integer",
        "integer": "integer",
        "boolean": "boolean flag (true/false)",
        "bool": "boolean flag (true/false)",
        "object": "structured object (named fields)",
        "null": "absent value",
        "list": "ordered list of items",
    }

    def build(
        self,
        model: PersonaModel,
        context: ExecutionContext,
        effective_weights: Mapping[str, float],
        behaviour_state: Mapping[str, Any],
        memory_snapshot: Mapping[str, Any],
        dynamic_rule_trace: Mapping[str, Any] | None = None,
        derived_context: Mapping[str, Any] | None = None,
        trigger_activation: Mapping[str, Any] | None = None,
    ) -> Mapping[str, Any]:
        """
        Build a structured prompt for a persona.

        Args:
            model: Loaded PersonaModel.
            context: ExecutionContext for this run.
            effective_weights: WeightCompositionEngine output.
            behaviour_state: BehaviourModeTriggerEngine output.
            memory_snapshot: EphemeralMemoryManager snapshot.
            dynamic_rule_trace: M.5.4.D-2 engine-evaluated dynamic-rule trace
                ("declared"/"executed"/"skipped"). Carried only when at
                least one declared rule executed (orchestrator-gated) so
                personas whose rules did not fire materialise byte-identical
                prompts to the pre-D-2 baseline (RG-3 rule isolation).
            derived_context: M.5.4.D-4 engine-derived context carriage view
                (echo of the derivation bundle — derivation version, input
                digest, full surface records). Carried only when at least
                one derived surface produced a classification/score
                (orchestrator-gated); the canonical query itself is never
                re-carried here (the USER section alone carries it, DR-S6-5).

        Returns:
            A structured prompt dictionary.

        Raises:
            PromptBuildError: If prompt construction fails.
        """
        try:
            if not model.persona_id:
                raise PromptBuildError("persona_id is required")

            # M.5.4.D-1 (P3, F-4/F-8 single-sourcing): the declared IO surfaces
            # are interpreted into the expression contract exactly once; the
            # persona specification no longer re-carries them verbatim —
            # duplicate carriage is removed, not compressed (tech-lead
            # sequencing ruling: dedup before any tier work). Non-IO config
            # keys are untouched.
            io_contract = self._derive_io_contract(model.config)
            config_view = self._single_source_config(model.config, io_contract)
            prompt = {
                "prompt_type": "persona",
                # Canonical task-input key (S6 query-lineage repair, DR-S6-1/2):
                # DelegationRequest.query -> ExecutionContext.user_intent -> this
                # key -> renderer USER section. Verbatim; the renderer reads this
                # key and nothing else for USER.
                "query": context.user_intent,
                "system": {
                    "persona_id": model.persona_id,
                    "version": model.version,
                    "governance_profile": context.governance.profile_id,
                },
                "instructions": {
                    "user_intent": context.user_intent,
                    "risk_level": context.risk_level,
                    "cluster_type": context.cluster_type,
                },
                "input_payload": dict(context.input_payload),
                "weights": {str(k): float(v) for k, v in sorted(effective_weights.items(), key=lambda x: x[0])},
                "behaviour_state": self._canonicalize(behaviour_state),
                "memory_snapshot": self._canonicalize(memory_snapshot),
                "persona": {
                    "persona_id": model.persona_id,
                    "version": model.version,
                    "cognition": dict(model.cognition),
                    "config": config_view,
                },
                # M.5.4.A-2 (Areas D/E/F/G), single-sourced per M.5.4.D-1:
                # the declared IO surfaces, interpreted into an expression
                # contract for prompt construction. Derived from existing
                # grammar only — omitted entirely when the persona declares
                # none of io_schema / io_multiplicity / metadata_requirements /
                # required_output_fields.
                "io_contract": io_contract,
                "context": {
                    "execution_id": context.execution_id,
                    "request_id": context.request_id,
                    "input_payload": dict(context.input_payload),
                    "user_intent": context.user_intent,
                    "risk_level": context.risk_level,
                    "cluster_type": context.cluster_type,
                    "routing_metadata": dict(context.routing_metadata),
                },
                "cognition": {
                    "effective_weights": {str(k): float(v) for k, v in sorted(effective_weights.items(), key=lambda x: x[0])},
                    "behaviour_state": self._canonicalize(behaviour_state),
                    "memory_snapshot": self._canonicalize(memory_snapshot),
                    "governance": {
                        "profile_id": context.governance.profile_id,
                        "policy_version": context.governance.policy_version,
                    },
                },
            }
            # M.5.4.D-2: realised dynamic-rule state (engine-evaluated),
            # surfaced only when rules fired — presence-gated by the caller.
            if dynamic_rule_trace is not None:
                prompt["dynamic_rule_trace"] = self._canonicalize(dynamic_rule_trace)
            # M.5.4.D-4: realised derived-context carriage (engine-evaluated),
            # surfaced only when a derived surface produced a result —
            # presence-gated by the caller.
            if derived_context is not None:
                prompt["derived_context"] = self._canonicalize(derived_context)
            # M.5.4.D-6: realised Family-A trigger-activation echo
            # (engine-evaluated, record-only per R-D6-0), surfaced only when
            # at least one trigger fired — presence-gated by the caller so
            # non-firing personas materialise byte-identical to the
            # pre-D-6 baseline (AC-VA-2 delta confinement).
            if trigger_activation is not None:
                prompt["trigger_activation"] = self._canonicalize(trigger_activation)
            return prompt
        except PromptBuildError:
            raise
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise PromptBuildError("Failed to build persona prompt") from exc

    def _canonicalize(self, value: Any) -> Any:
        if isinstance(value, Mapping):
            return {str(k): self._canonicalize(value[k]) for k in sorted(value.keys(), key=str)}
        if isinstance(value, list):
            return [self._canonicalize(v) for v in value]
        if isinstance(value, tuple):
            return [self._canonicalize(v) for v in value]
        return value

    # -----------------------------------------------------------------
    # M.5.4.A-2: declared IO surfaces -> expression contract (Areas D/E/F/G)
    # -----------------------------------------------------------------

    def _derive_io_contract(self, config: Mapping[str, Any]) -> dict[str, Any] | None:
        """Interpret the persona's declared IO surfaces into an expression contract.

        M.5.4.D-1 (P3): this derivation is the SINGLE authoritative
        interpretation of the declared IO surfaces — the persona
        specification no longer carries them verbatim, so the derivation is
        lossless: declarations outside the interpreted vocabulary are carried
        under ``extra_declarations`` instead of being dropped (accepted-corpus
        personas declare none, so contract shape is unchanged for them).

        Lenient by design (C-2: advisory materialisation, not enforcement):
        mapping-level declarations are loud when mistyped, but content the
        interpreter does not recognise is carried verbatim rather than
        rejected — admission-time shape validation (M.5.4.A-1 Option A) is a
        separate, unauthorised concern. Returns None when the persona
        declares none of io_schema / io_multiplicity / metadata_requirements /
        required_output_fields.
        """
        io_schema = config.get("io_schema")
        io_multiplicity = config.get("io_multiplicity")
        metadata_requirements = config.get("metadata_requirements")
        required_output_fields = config.get("required_output_fields")
        if (
            io_schema is None
            and io_multiplicity is None
            and metadata_requirements is None
            and required_output_fields is None
        ):
            return None

        for name, declared in (
            ("io_schema", io_schema),
            ("io_multiplicity", io_multiplicity),
            ("metadata_requirements", metadata_requirements),
        ):
            if declared is not None and not isinstance(declared, Mapping):
                raise PromptBuildError(f"config.{name} must be a mapping when declared")

        contract: dict[str, Any] = {}
        schema_metadata: Any = None
        output_contract_built = False

        if io_schema is not None:
            inputs = io_schema.get("inputs")
            if inputs is not None:
                if not isinstance(inputs, Mapping):
                    raise PromptBuildError("config.io_schema.inputs must be a mapping")
                contract["input_contract"] = {
                    "payload_kind": self._verbatim_text(inputs.get("type")),
                    "multiplicity": self._verbatim_text(inputs.get("multiplicity")),
                    "required_fields": self._declared_field_list(inputs.get("required_fields")),
                    "optional_fields": self._declared_field_list(inputs.get("optional_fields")),
                }
                self._carry_extra_declarations(
                    contract["input_contract"],
                    inputs,
                    ("type", "multiplicity", "required_fields", "optional_fields"),
                )
            outputs = io_schema.get("outputs")
            if outputs is not None:
                if not isinstance(outputs, Mapping):
                    raise PromptBuildError("config.io_schema.outputs must be a mapping")
                fields_decl = outputs.get("fields")
                if fields_decl is not None and not isinstance(fields_decl, Mapping):
                    raise PromptBuildError("config.io_schema.outputs.fields must be a mapping")
                schema_metadata = outputs.get("metadata")
                contract["output_contract"] = {
                    "payload_kind": self._verbatim_text(outputs.get("type")),
                    "multiplicity": self._verbatim_text(outputs.get("multiplicity")),
                    "fields": self._interpret_fields(fields_decl),
                    # D-1 (F-4 repair): ONE metadata expectation object.
                    # io_schema.outputs.metadata is the schema-level
                    # declaration and wins on shared keys;
                    # metadata_requirements contributes its additional
                    # declared keys. The A-2 primary/fallback derivation
                    # silently dropped metadata_requirements-only keys
                    # (corpus evidence: analyst include_argument_weights).
                    "metadata_expectations": self._canonicalize(
                        self._merge_metadata(schema_metadata, metadata_requirements)
                    ),
                }
                self._carry_extra_declarations(
                    contract["output_contract"],
                    outputs,
                    ("type", "multiplicity", "fields", "metadata"),
                )
                output_contract_built = True

            # D-1 losslessness: unknown io_schema-level declarations are
            # carried verbatim too — the specification config view drops the
            # whole io_schema key, so anything not projected above would
            # otherwise be silently lost by the single-sourcing (absent for
            # conforming declarations; accepted-corpus shape unchanged).
            self._carry_extra_declarations(contract, io_schema, ("inputs", "outputs"))

        if io_multiplicity is not None:
            constraints = io_multiplicity.get("constraints")
            if constraints is not None and not isinstance(constraints, Mapping):
                raise PromptBuildError("config.io_multiplicity.constraints must be a mapping")
            contract["declared_multiplicity"] = {
                "inputs": self._verbatim_text(io_multiplicity.get("inputs")),
                "outputs": self._verbatim_text(io_multiplicity.get("outputs")),
                "constraints": self._canonicalize(constraints) if constraints else {},
            }
            self._carry_extra_declarations(
                contract["declared_multiplicity"],
                io_multiplicity,
                ("inputs", "outputs", "constraints"),
            )

        if not output_contract_built and metadata_requirements is not None:
            # No schema-level outputs section to merge into: the declared
            # metadata requirements are still carried exactly once.
            contract["metadata_expectations"] = self._canonicalize(metadata_requirements)

        if required_output_fields is not None:
            # Distinct declared surface (envelope-level field expectations);
            # carried exactly once. It is NOT the io_schema.outputs.fields
            # vocabulary — the two vocabularies differ by design (F-4).
            contract["required_output_fields"] = self._declared_field_list(
                required_output_fields
            )

        return contract or None

    @staticmethod
    def _merge_metadata(schema_metadata: Any, metadata_requirements: Any) -> Any:
        """D-1 (F-4 repair): the single canonical metadata expectation object.

        ``io_schema.outputs.metadata`` is the schema-level declaration and
        wins on shared keys; ``metadata_requirements`` contributes its
        additional declared keys. Non-mapping declarations are carried
        verbatim (lenient, C-2).
        """
        if isinstance(schema_metadata, Mapping) and isinstance(metadata_requirements, Mapping):
            merged: dict[str, Any] = dict(metadata_requirements)
            merged.update(schema_metadata)
            return merged
        if isinstance(schema_metadata, Mapping):
            return dict(schema_metadata)
        if schema_metadata is not None:
            return schema_metadata
        return metadata_requirements

    # Declared IO surfaces represented exactly once by the derived contract
    # (M.5.4.D-1); the persona-specification config view drops their verbatim
    # duplicates.
    _IO_CONTRACT_SURFACES: tuple[str, ...] = (
        "io_schema",
        "io_multiplicity",
        "metadata_requirements",
        "required_output_fields",
    )

    def _single_source_config(
        self, config: Mapping[str, Any], io_contract: Mapping[str, Any] | None
    ) -> dict[str, Any]:
        """Persona-specification config view (M.5.4.D-1, F-8 dedup).

        The declared IO surfaces are carried exactly once — by the derived
        io_contract — so their verbatim duplicates are removed from the
        specification carriage: removal of duplicate data, not compression.
        Non-IO config keys are untouched; when no IO contract is derived the
        view is the declared config verbatim.
        """
        view = dict(config)
        if io_contract is None:
            return view
        for surface in self._IO_CONTRACT_SURFACES:
            view.pop(surface, None)
        return view

    def _carry_extra_declarations(
        self,
        target: dict[str, Any],
        declared: Mapping[str, Any],
        known: tuple[str, ...],
    ) -> None:
        """M.5.4.D-1 losslessness: declarations outside the interpreted
        vocabulary are carried verbatim so single-sourcing never drops
        declared content. Absent for conforming declarations (the accepted
        corpus shape), so the contract shape is unchanged for them."""
        extras = {key: declared[key] for key in declared if key not in known}
        if extras:
            target["extra_declarations"] = self._canonicalize(extras)

    @staticmethod
    def _verbatim_text(value: Any) -> str | None:
        """Carry a declared token verbatim; None when undeclared."""
        if value is None:
            return None
        return str(value)

    @staticmethod
    def _declared_field_list(value: Any) -> list[str] | Any:
        """Sort a declared field list for stable projection; carry non-list
        declarations verbatim (lenient interpretation)."""
        if isinstance(value, list):
            return sorted(str(field) for field in value)
        return value

    @classmethod
    def _interpret_fields(cls, fields_decl: Mapping[str, Any] | None) -> dict[str, Any]:
        """Project declared output fields with their conformance expectations."""
        if not fields_decl:
            return {}
        interpreted: dict[str, Any] = {}
        for name in sorted(fields_decl.keys(), key=str):
            token = fields_decl[name]
            declared_type = str(token)
            interpreted[str(name)] = {
                "declared_type": declared_type,
                "expectation": cls._interpret_type_token(declared_type),
            }
        return interpreted

    @classmethod
    def _interpret_type_token(cls, token: str) -> str:
        lowered = str(token).strip().lower()
        if lowered.startswith("list<") and lowered.endswith(">"):
            inner = cls._interpret_type_token(str(token).strip()[5:-1])
            return f"ordered list of items each conforming to: {inner}"
        return cls._TYPE_INTERPRETATIONS.get(lowered, f"declared type token '{token}' (advisory; no fixed interpretation)")
