from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .errors import ClusterExecutionError


@dataclass(slots=True)
class ClusterSchedulingRules:
    default_strategy: str = "phase_order"

    def schedule(self, *, request: dict[str, Any], strategy: str | None = None) -> dict[str, Any]:
        resolved = str(strategy or self.default_strategy)
        if resolved not in {"phase_order", "single_pass"}:
            raise ClusterExecutionError(
                code="E-SUT-CLUSTER-SCHED",
                message="scheduling strategy is not deterministic",
                details={"scheduling_strategy": resolved},
            )
        persona_id = str(request.get("persona_id", "")).strip()
        scena_id = str(request.get("scena_id", "")).strip()
        ir_id = str(request.get("ir_id", "")).strip()
        route_kind = str(request.get("route_kind", "mixed") or "mixed")

        phases: list[str] = []
        if route_kind == "persona":
            phases = ["persona"]
        elif route_kind == "scena":
            phases = ["scena"]
        elif route_kind == "ir":
            phases = ["ir"]
        else:
            if persona_id:
                phases.append("persona")
            if scena_id:
                phases.append("scena")
            if ir_id:
                phases.append("ir")
        if not phases:
            phases = ["execution"]
        if resolved == "single_pass":
            phases = ["execution"]
        return {
            "scheduling_strategy": resolved,
            "execution_order": phases,
        }


__all__ = ["ClusterSchedulingRules"]
