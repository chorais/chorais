from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping


@dataclass(frozen=True, slots=True)
class PersonaGateErrorV2(Exception):
    code: str
    message: str
    metadata: Mapping[str, Any]

    def __str__(self) -> str:
        return f"{self.code}: {self.message}"


@dataclass(frozen=True, slots=True)
class PersonaGateDecisionV2:
    persona_id: str
    policy_version: str
    allowed_capabilities: tuple[str, ...]
    allowed_providers: tuple[str, ...]
    allow_degraded_routes: bool
    allow_recovery: bool
    allowed_compensating_actions: tuple[str, ...]
    attestation: Mapping[str, Any]


def _as_str_tuple(value: Any) -> tuple[str, ...]:
    if isinstance(value, (list, tuple)):
        normalized = sorted({str(item).strip() for item in value if str(item).strip()})
        return tuple(normalized)
    return ()


class PersonaGateV2:
    """Fail-closed persona validation and policy enforcement for Runtime Loop v2."""

    def evaluate(self, persona_context: Mapping[str, Any]) -> PersonaGateDecisionV2:
        persona_id = str(persona_context.get("persona_id") or "").strip()
        if not persona_id:
            raise PersonaGateErrorV2(
                code="E-PERSONA-MISSING-ID",
                message="persona_id is required",
                metadata={"field": "persona_id"},
            )

        status = str(persona_context.get("status") or "").strip().lower()
        if status != "active":
            raise PersonaGateErrorV2(
                code="E-PERSONA-INACTIVE",
                message="persona status must be active",
                metadata={"persona_id": persona_id, "status": status},
            )

        policy = persona_context.get("policy")
        if not isinstance(policy, Mapping):
            raise PersonaGateErrorV2(
                code="E-PERSONA-MISSING-POLICY",
                message="persona policy is required",
                metadata={"persona_id": persona_id},
            )

        policy_version = str(policy.get("version") or "").strip()
        if not policy_version:
            raise PersonaGateErrorV2(
                code="E-PERSONA-MISSING-POLICY-VERSION",
                message="persona policy version is required",
                metadata={"persona_id": persona_id},
            )

        allowed_capabilities = _as_str_tuple(policy.get("allowed_capabilities"))
        allowed_providers = _as_str_tuple(policy.get("allowed_providers"))
        allowed_compensating_actions = _as_str_tuple(policy.get("allowed_compensating_actions"))
        if not allowed_capabilities or not allowed_providers:
            raise PersonaGateErrorV2(
                code="E-PERSONA-EMPTY-ALLOWLIST",
                message="persona policy must include allowed capabilities and providers",
                metadata={"persona_id": persona_id},
            )

        attestation = {
            "persona_id": persona_id,
            "policy_version": policy_version,
            "allowed_capabilities": allowed_capabilities,
            "allowed_providers": allowed_providers,
            "allow_degraded_routes": bool(policy.get("allow_degraded_routes", False)),
            "allow_recovery": bool(policy.get("allow_recovery", True)),
            "allowed_compensating_actions": allowed_compensating_actions,
        }
        return PersonaGateDecisionV2(
            persona_id=persona_id,
            policy_version=policy_version,
            allowed_capabilities=allowed_capabilities,
            allowed_providers=allowed_providers,
            allow_degraded_routes=bool(policy.get("allow_degraded_routes", False)),
            allow_recovery=bool(policy.get("allow_recovery", True)),
            allowed_compensating_actions=allowed_compensating_actions,
            attestation=attestation,
        )
