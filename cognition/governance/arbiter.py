"""
Governance Authority Arbiter Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from typing import Any, Mapping

from cognition.engine.contracts import (
    ExecutionContext,
    PersonaModel,
)
from cognition.engine.exceptions import AuthorityViolation, GovernanceViolation


class GovernanceAuthorityArbiter:
    """
    GovernanceAuthorityArbiter enforces governance rules on persona and cluster outputs.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def evaluate_persona_output(
        self,
        model: PersonaModel,
        output_payload: Mapping[str, Any],
        context: ExecutionContext,
    ) -> Mapping[str, Any]:
        """
        Evaluate persona output for governance compliance.

        Args:
            model: Loaded PersonaModel.
            output_payload: Persona output payload.
            context: ExecutionContext for this run.

        Returns:
            A validated and possibly modified output payload.

        Raises:
            GovernanceViolation: If governance rules are violated.
            AuthorityViolation: If persona authority boundaries are exceeded.
        """
        self._require_governance_rights(context)
        self._enforce_model_authority(model.governance_spec, output_payload)
        return self._apply_policy(context.governance.rights, output_payload)

    def evaluate_final_output(
        self,
        output_payload: Mapping[str, Any],
        context: ExecutionContext,
    ) -> Mapping[str, Any]:
        """
        Evaluate the final cluster output for governance compliance.

        Args:
            output_payload: Final output payload.
            context: ExecutionContext for this run.

        Returns:
            A validated and possibly modified output payload.

        Raises:
            GovernanceViolation: If governance rules are violated.
            AuthorityViolation: If authority boundaries are exceeded.
        """
        self._require_governance_rights(context)
        return self._apply_policy(context.governance.rights, output_payload)

    def _require_governance_rights(self, context: ExecutionContext) -> None:
        rights = context.governance.rights
        if not isinstance(rights, Mapping):
            raise GovernanceViolation("governance.rights must be a mapping")
        if rights.get("execution_allowed") is False:
            raise GovernanceViolation("execution denied by governance rights")

    def _enforce_model_authority(
        self,
        governance_spec: Mapping[str, Any] | None,
        output_payload: Mapping[str, Any],
    ) -> None:
        spec = governance_spec or {}
        forbidden_fields = spec.get("forbidden_fields", [])
        if forbidden_fields is None:
            forbidden_fields = []
        if not isinstance(forbidden_fields, list):
            raise GovernanceViolation("governance_spec.forbidden_fields must be a list")

        for field in sorted(str(name) for name in forbidden_fields):
            if field in output_payload:
                raise AuthorityViolation(f"output field '{field}' is forbidden by authority model")

    def _apply_policy(
        self,
        rights: Mapping[str, Any],
        output_payload: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        redacted_fields = rights.get("redacted_fields", [])
        if redacted_fields is None:
            redacted_fields = []
        if not isinstance(redacted_fields, list):
            raise GovernanceViolation("governance rights redacted_fields must be a list")

        result: dict[str, Any] = dict(output_payload)
        for field in sorted(str(name) for name in redacted_fields):
            if field in result:
                result[field] = "[REDACTED]"

        required_rights = rights.get("required_output_rights", [])
        if required_rights is None:
            required_rights = []
        if not isinstance(required_rights, list):
            raise GovernanceViolation("governance rights required_output_rights must be a list")

        granted_rights = rights.get("granted_output_rights", [])
        if granted_rights is None:
            granted_rights = []
        if not isinstance(granted_rights, list):
            raise GovernanceViolation("governance rights granted_output_rights must be a list")

        missing = sorted(set(str(r) for r in required_rights) - set(str(r) for r in granted_rights))
        if missing:
            raise AuthorityViolation(f"missing required output rights: {', '.join(missing)}")
        return result
