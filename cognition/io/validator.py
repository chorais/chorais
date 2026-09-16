"""
IO Validator Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from typing import Mapping

from cognition.engine.contracts import (
    ClusterExecutionResult,
    ClusterModel,
    ExecutionContext,
    PersonaExecutionResult,
    PersonaModel,
)
from cognition.engine.exceptions import (
    IOConstraintViolation,
    MultiplicityViolation,
    SchemaViolation,
)


class IOValidator:
    """
    IOValidator enforces persona and cluster IO schemas, multiplicity rules,
    and structural constraints.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def validate_persona_output(
        self,
        model: PersonaModel,
        output: PersonaExecutionResult,
        context: ExecutionContext,
    ) -> None:
        """
        Validate persona output against its IO schema.

        Raises:
            SchemaViolation
            IOConstraintViolation
            MultiplicityViolation
        """
        if output.persona_id != model.persona_id:
            raise IOConstraintViolation("Persona output persona_id does not match model persona_id")
        self._validate_payload_mapping(output.output_payload, "persona.output_payload")
        self._validate_required_fields(
            output.output_payload,
            model.config.get("required_output_fields", []),
            "persona.required_output_fields",
        )
        self._validate_io_schema(output.output_payload, model.config.get("io_schema"), "persona.io_schema")
        self._validate_multiplicity(
            output.output_payload,
            model.config.get("io_multiplicity"),
            "persona.io_multiplicity",
        )

    def validate_cluster_output(
        self,
        model: ClusterModel,
        output: ClusterExecutionResult,
        context: ExecutionContext,
    ) -> None:
        """
        Validate cluster output against its IO schema.

        Raises:
            SchemaViolation
            IOConstraintViolation
            MultiplicityViolation
        """
        if output.cluster_id != model.cluster_id:
            raise IOConstraintViolation("Cluster output cluster_id does not match model cluster_id")
        self._validate_payload_mapping(output.output_payload, "cluster.output_payload")
        self._validate_required_fields(
            output.output_payload,
            model.config.get("required_output_fields", []),
            "cluster.required_output_fields",
        )
        self._validate_io_schema(output.output_payload, model.config.get("io_schema"), "cluster.io_schema")
        self._validate_multiplicity(
            output.output_payload,
            model.config.get("io_multiplicity"),
            "cluster.io_multiplicity",
        )

    def validate_input_payload(
        self,
        model: ClusterModel,
        payload: Mapping[str, any],
        context: ExecutionContext,
    ) -> None:
        """
        Validate the input payload before persona execution.

        Raises:
            SchemaViolation
            IOConstraintViolation
        """
        self._validate_payload_mapping(payload, "input_payload")
        self._validate_required_fields(
            payload,
            model.config.get("required_input_fields", []),
            "cluster.required_input_fields",
        )
        self._validate_io_schema(payload, model.config.get("input_schema"), "cluster.input_schema")

    def _validate_payload_mapping(self, payload: Mapping[str, any], path: str) -> None:
        if not isinstance(payload, Mapping):
            raise SchemaViolation(f"{path} must be a mapping")

    def _validate_required_fields(self, payload: Mapping[str, any], fields: object, path: str) -> None:
        if fields is None:
            return
        if not isinstance(fields, list):
            raise SchemaViolation(f"{path} must be a list")
        for field in sorted(str(name) for name in fields):
            if field not in payload:
                raise IOConstraintViolation(f"Missing required field '{field}'")

    def _validate_io_schema(self, payload: Mapping[str, any], schema: object, path: str) -> None:
        if schema is None:
            return
        if not isinstance(schema, Mapping):
            raise SchemaViolation(f"{path} must be a mapping")

        for field in sorted(schema.keys()):
            rule = schema[field]
            if not isinstance(rule, Mapping):
                raise SchemaViolation(f"{path}.{field} must be a mapping")
            if field not in payload:
                if bool(rule.get("required", False)):
                    raise IOConstraintViolation(f"Missing required schema field '{field}'")
                continue

            expected_type = rule.get("type")
            if expected_type is None:
                continue
            if not isinstance(expected_type, str):
                raise SchemaViolation(f"{path}.{field}.type must be a string")
            if not self._matches_type(payload[field], expected_type):
                raise SchemaViolation(
                    f"Field '{field}' expected type '{expected_type}' got '{type(payload[field]).__name__}'"
                )

    def _validate_multiplicity(self, payload: Mapping[str, any], multiplicity: object, path: str) -> None:
        if multiplicity is None:
            return
        if not isinstance(multiplicity, Mapping):
            raise SchemaViolation(f"{path} must be a mapping")

        target_field = multiplicity.get("field", "items")
        if not isinstance(target_field, str):
            raise SchemaViolation(f"{path}.field must be a string")
        if target_field not in payload:
            return

        value = payload[target_field]
        if not isinstance(value, list):
            raise MultiplicityViolation(f"Multiplicity target '{target_field}' must be a list")

        minimum = multiplicity.get("min")
        maximum = multiplicity.get("max")
        if minimum is not None and (not isinstance(minimum, int) or minimum < 0):
            raise SchemaViolation(f"{path}.min must be a non-negative integer")
        if maximum is not None and (not isinstance(maximum, int) or maximum < 0):
            raise SchemaViolation(f"{path}.max must be a non-negative integer")
        if minimum is not None and len(value) < minimum:
            raise MultiplicityViolation(f"Multiplicity underflow for '{target_field}'")
        if maximum is not None and len(value) > maximum:
            raise MultiplicityViolation(f"Multiplicity overflow for '{target_field}'")

    def _matches_type(self, value: object, expected: str) -> bool:
        checks = {
            "string": lambda x: isinstance(x, str),
            "number": lambda x: isinstance(x, (int, float)) and not isinstance(x, bool),
            "integer": lambda x: isinstance(x, int) and not isinstance(x, bool),
            "boolean": lambda x: isinstance(x, bool),
            "object": lambda x: isinstance(x, Mapping),
            "array": lambda x: isinstance(x, list),
            "null": lambda x: x is None,
        }
        checker = checks.get(expected.lower())
        if checker is None:
            raise SchemaViolation(f"Unsupported schema type '{expected}'")
        return bool(checker(value))
