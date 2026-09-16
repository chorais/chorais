"""
Hook Orchestration Runtime Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from typing import Any, Mapping

from cognition.engine.contracts import (
    ClusterModel,
    ExecutionContext,
    PersonaModel,
)
from cognition.engine.exceptions import HookExecutionError


class HookOrchestrationRuntime:
    """
    HookOrchestrationRuntime executes persona and cluster hooks before and after
    their respective execution stages.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def run_persona_before(
        self,
        model: PersonaModel,
        context: ExecutionContext,
    ) -> Mapping[str, Any]:
        """
        Execute persona 'before' hooks.

        Args:
            model: Loaded PersonaModel.
            context: ExecutionContext for this run.

        Returns:
            A mapping of hook outputs.

        Raises:
            HookExecutionError: If hook execution fails.
        """
        return self._run_stage_hooks(model.hooks_config, "before_reasoning", context)

    def run_persona_after(
        self,
        model: PersonaModel,
        context: ExecutionContext,
        persona_output: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        """
        Execute persona 'after' hooks.

        Args:
            model: Loaded PersonaModel.
            context: ExecutionContext for this run.
            persona_output: Output payload from persona execution.

        Returns:
            A mapping of hook outputs.

        Raises:
            HookExecutionError: If hook execution fails.
        """
        return self._run_stage_hooks(
            model.hooks_config,
            "after_reasoning",
            context,
            {"persona_output": dict(persona_output)},
        )

    def run_cluster_before(
        self,
        model: ClusterModel,
        context: ExecutionContext,
    ) -> Mapping[str, Any]:
        """
        Execute cluster 'before' hooks.

        Args:
            model: Loaded ClusterModel.
            context: ExecutionContext for this run.

        Returns:
            A mapping of hook outputs.

        Raises:
            HookExecutionError: If hook execution fails.
        """
        return self._run_stage_hooks(model.hooks_config, "before_cluster", context)

    def run_cluster_after(
        self,
        model: ClusterModel,
        context: ExecutionContext,
        cluster_output: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        """
        Execute cluster 'after' hooks.

        Args:
            model: Loaded ClusterModel.
            context: ExecutionContext for this run.
            cluster_output: Output payload from cluster execution.

        Returns:
            A mapping of hook outputs.

        Raises:
            HookExecutionError: If hook execution fails.
        """
        return self._run_stage_hooks(
            model.hooks_config,
            "after_cluster",
            context,
            {"cluster_output": dict(cluster_output)},
        )

    def _run_stage_hooks(
        self,
        hooks_config: Mapping[str, Any] | None,
        stage_key: str,
        context: ExecutionContext,
        extra: Mapping[str, Any] | None = None,
    ) -> Mapping[str, Any]:
        try:
            config = hooks_config or {}
            raw_hooks = config.get(stage_key, [])
            if raw_hooks is None:
                raw_hooks = []
            if not isinstance(raw_hooks, list):
                raise HookExecutionError(f"hooks.{stage_key} must be a list")

            executed = []
            for idx, hook in enumerate(raw_hooks):
                if isinstance(hook, str):
                    hook_name = hook
                    hook_enabled = True
                elif isinstance(hook, Mapping):
                    hook_name = str(hook.get("name", f"hook_{idx}"))
                    hook_enabled = bool(hook.get("enabled", True))
                else:
                    raise HookExecutionError(f"Invalid hook descriptor at hooks.{stage_key}[{idx}]")

                if hook_enabled:
                    executed.append(hook_name)

            payload: dict[str, Any] = {
                "stage": stage_key,
                "execution_id": context.execution_id,
                "request_id": context.request_id,
                "executed_hooks": executed,
            }
            if extra:
                payload.update(extra)
            return payload
        except HookExecutionError:
            raise
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise HookExecutionError(f"Failed to execute hooks for stage '{stage_key}'") from exc


HookRuntime = HookOrchestrationRuntime
