from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .errors import SchedulingDeterminismError


@dataclass(slots=True)
class ExecutionScheduler:
    max_concurrency: int = 1

    def order(self, steps: list[Any]) -> list[dict[str, Any]]:
        normalized = [self._normalize_step(item) for item in steps]
        if self.max_concurrency <= 0:
            raise SchedulingDeterminismError(
                code="E-SUT-EXEC-SCHED-CONCURRENCY",
                message="max_concurrency must be greater than zero",
            )

        by_id = {step["step_id"]: step for step in normalized}
        indegree: dict[str, int] = {step_id: 0 for step_id in by_id}
        dependents: dict[str, list[str]] = {step_id: [] for step_id in by_id}
        for step in normalized:
            for parent in step["depends_on"]:
                if parent not in by_id:
                    raise SchedulingDeterminismError(
                        code="E-SUT-EXEC-SCHED-DEPENDENCY",
                        message="dependency refers to unknown step",
                        details={"step_id": step["step_id"], "depends_on": parent},
                    )
                indegree[step["step_id"]] += 1
                dependents[parent].append(step["step_id"])

        ready = [step_id for step_id, value in indegree.items() if value == 0]
        ordered: list[dict[str, Any]] = []
        while ready:
            ready.sort(key=lambda step_id: self._sort_key(by_id[step_id]))
            head = ready.pop(0)
            ordered.append(by_id[head])
            for child in sorted(dependents[head]):
                indegree[child] -= 1
                if indegree[child] == 0:
                    ready.append(child)

        if len(ordered) != len(normalized):
            raise SchedulingDeterminismError(
                code="E-SUT-EXEC-SCHED-DEPENDENCY",
                message="dependency graph contains a cycle",
            )
        return ordered

    def plan(self, ordered_steps: list[dict[str, Any]]) -> list[dict[str, Any]]:
        batches: list[dict[str, Any]] = []
        done: set[str] = set()
        remaining = [dict(step) for step in ordered_steps]
        batch_index = 0
        while remaining:
            ready = [
                step
                for step in remaining
                if set(step.get("depends_on", [])).issubset(done)
            ]
            if not ready:
                raise SchedulingDeterminismError(
                    code="E-SUT-EXEC-SCHED-DEPENDENCY",
                    message="unable to progress schedule due to dependency deadlock",
                )
            ready.sort(key=self._sort_key)
            batch_steps = ready[: self.max_concurrency]
            if any(step.get("concurrency_mode") == "nondeterministic" for step in batch_steps):
                raise SchedulingDeterminismError(
                    code="E-SUT-EXEC-SCHED-CONCURRENCY",
                    message="nondeterministic concurrency mode is rejected",
                )

            batches.append(
                {
                    "batch_index": batch_index,
                    "step_ids": [step["step_id"] for step in batch_steps],
                    "logical_concurrency": len(batch_steps),
                }
            )
            batch_index += 1

            executed = {step["step_id"] for step in batch_steps}
            done.update(executed)
            remaining = [step for step in remaining if step["step_id"] not in executed]
        return batches

    def _normalize_step(self, step: Any) -> dict[str, Any]:
        if not isinstance(step, dict):
            raise SchedulingDeterminismError(
                code="E-SUT-EXEC-SCHED-IDENTITY",
                message="step must be a mapping",
            )
        step_id = str(step.get("step_id", "")).strip()
        if not step_id:
            raise SchedulingDeterminismError(
                code="E-SUT-EXEC-SCHED-IDENTITY",
                message="step_id is required",
            )
        step_version = str(step.get("step_version", "1.0.0"))
        depends_on_raw = step.get("depends_on", [])
        if not isinstance(depends_on_raw, list):
            raise SchedulingDeterminismError(
                code="E-SUT-EXEC-SCHED-DEPENDENCY",
                message="depends_on must be a list",
                details={"step_id": step_id},
            )
        depends_on = sorted(str(item) for item in depends_on_raw)
        if step.get("nondeterministic", False):
            raise SchedulingDeterminismError(
                code="E-SUT-EXEC-SCHED-NONDETERMINISTIC",
                message="step explicitly marks nondeterministic scheduling",
                details={"step_id": step_id},
            )
        priority = int(step.get("priority", 0))
        normalized = dict(step)
        normalized["step_id"] = step_id
        normalized["step_version"] = step_version
        normalized["depends_on"] = depends_on
        normalized["priority"] = priority
        return normalized

    def _sort_key(self, step: dict[str, Any]) -> tuple[int, str, str]:
        return (-int(step.get("priority", 0)), str(step.get("step_id", "")), str(step.get("step_version", "")))


__all__ = ["ExecutionScheduler"]
