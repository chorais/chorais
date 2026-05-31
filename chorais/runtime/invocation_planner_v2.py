from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from .persona_gate_v2 import PersonaGateDecisionV2
from .routing_v2 import RoutePlanV2


@dataclass(frozen=True, slots=True)
class InvocationPlanningErrorV2(Exception):
    code: str
    message: str
    metadata: Mapping[str, Any]

    def __str__(self) -> str:
        return f"{self.code}: {self.message}"


@dataclass(frozen=True, slots=True)
class InvocationPlanEntryV2:
    invocation_id: str
    sequence_index: int
    batch_id: int
    capability_id: str
    provider_id: str
    input_payload: Mapping[str, Any]
    dependencies: tuple[str, ...]
    attestation: Mapping[str, Any]


@dataclass(frozen=True, slots=True)
class InvocationPlanV2:
    entries: tuple[InvocationPlanEntryV2, ...]


class InvocationPlannerV2:
    """Deterministic planner with stable sequence indexes and micro-batch assignment."""

    def build(
        self,
        *,
        effective_ir: Mapping[str, Any],
        route_plan: RoutePlanV2,
        persona_decision: PersonaGateDecisionV2,
    ) -> InvocationPlanV2:
        invocations = effective_ir.get("invocations")
        if not isinstance(invocations, list) or not invocations:
            raise InvocationPlanningErrorV2(
                code="E-RUNTIME-PLAN-INVOCATIONS",
                message="effective_ir.invocations must be non-empty",
                metadata={},
            )

        by_id: dict[str, Mapping[str, Any]] = {}
        dependencies: dict[str, tuple[str, ...]] = {}
        for item in invocations:
            invocation_id = str(item.get("id") or "").strip()
            if not invocation_id:
                raise InvocationPlanningErrorV2(
                    code="E-RUNTIME-PLAN-ID",
                    message="invocation id is required",
                    metadata={"invocation": item},
                )
            if invocation_id in by_id:
                raise InvocationPlanningErrorV2(
                    code="E-RUNTIME-PLAN-DUPLICATE-ID",
                    message="duplicate invocation id",
                    metadata={"invocation_id": invocation_id},
                )
            by_id[invocation_id] = item
            after = item.get("after")
            if not isinstance(after, list):
                after = []
            dependencies[invocation_id] = tuple(sorted(str(dep).strip() for dep in after if str(dep).strip()))

        for invocation_id, deps in dependencies.items():
            for dep in deps:
                if dep not in by_id:
                    raise InvocationPlanningErrorV2(
                        code="E-RUNTIME-PLAN-DEPENDENCY",
                        message="dependency invocation is missing",
                        metadata={"invocation_id": invocation_id, "dependency": dep},
                    )

        batch_by_id = self._compute_batches(dependencies)
        ordered_ids = sorted(batch_by_id.keys(), key=lambda iid: (batch_by_id[iid], iid))

        entries: list[InvocationPlanEntryV2] = []
        for sequence_index, invocation_id in enumerate(ordered_ids):
            item = by_id[invocation_id]
            route = route_plan.for_invocation(invocation_id)
            input_payload = item.get("input")
            if not isinstance(input_payload, Mapping):
                input_payload = {}
            attestation = {
                "persona_id": persona_decision.persona_id,
                "policy_version": persona_decision.policy_version,
                "capability_id": route.capability_id,
                "provider_id": route.provider_id,
                "route_key": route.route_key,
            }
            entries.append(
                InvocationPlanEntryV2(
                    invocation_id=invocation_id,
                    sequence_index=sequence_index,
                    batch_id=batch_by_id[invocation_id],
                    capability_id=route.capability_id,
                    provider_id=route.provider_id,
                    input_payload=dict(input_payload),
                    dependencies=dependencies[invocation_id],
                    attestation=attestation,
                )
            )

        return InvocationPlanV2(entries=tuple(entries))

    def _compute_batches(self, dependencies: Mapping[str, tuple[str, ...]]) -> dict[str, int]:
        batch_by_id: dict[str, int] = {}
        unresolved = set(dependencies.keys())
        while unresolved:
            progress = False
            for invocation_id in sorted(unresolved):
                deps = dependencies[invocation_id]
                if all(dep in batch_by_id for dep in deps):
                    batch_by_id[invocation_id] = max((batch_by_id[dep] for dep in deps), default=-1) + 1
                    progress = True
            if not progress:
                raise InvocationPlanningErrorV2(
                    code="E-RUNTIME-PLAN-CYCLE",
                    message="cyclic dependencies are not allowed",
                    metadata={"unresolved": sorted(unresolved)},
                )
            unresolved = {inv_id for inv_id in unresolved if inv_id not in batch_by_id}
        return batch_by_id
