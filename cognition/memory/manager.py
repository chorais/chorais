"""
Ephemeral Memory Manager Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from typing import Any, Mapping

from cognition.engine.exceptions import MemoryScopeError


class EphemeralMemoryManager:
    """
    EphemeralMemoryManager allocates and manages temporary memory scopes
    for persona and cluster execution.

    Memory scopes exist only for the duration of a single cognition execution.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def allocate_persona_scope(
        self,
        execution_id: str,
        persona_id: str,
        spec: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        """
        Allocate a persona-specific ephemeral memory scope.

        Args:
            execution_id: Unique ID for this cognition execution.
            persona_id: The persona being executed.
            spec: Memory specification from the persona contract.

        Returns:
            A memory snapshot mapping.

        Raises:
            MemoryScopeError: If memory allocation fails.
        """
        return self._allocate_scope(execution_id, f"persona:{persona_id}", spec)

    def allocate_cluster_scope(
        self,
        execution_id: str,
        cluster_id: str,
        spec: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        """
        Allocate a cluster-specific ephemeral memory scope.

        Args:
            execution_id: Unique ID for this cognition execution.
            cluster_id: The cluster being executed.
            spec: Memory specification from the cluster contract.

        Returns:
            A memory snapshot mapping.

        Raises:
            MemoryScopeError: If memory allocation fails.
        """
        return self._allocate_scope(execution_id, f"cluster:{cluster_id}", spec)

    def clear_execution_scopes(
        self,
        execution_id: str,
    ) -> None:
        """
        Clear all ephemeral memory scopes associated with an execution.

        Args:
            execution_id: Unique ID for this cognition execution.

        Raises:
            MemoryScopeError: If memory cleanup fails.
        """
        try:
            scopes = self._scopes.setdefault(execution_id, {})
            scopes.clear()
            self._scopes.pop(execution_id, None)
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise MemoryScopeError(f"Failed clearing scopes for execution '{execution_id}'") from exc

    def __init__(self) -> None:
        self._scopes: dict[str, dict[str, dict[str, Any]]] = {}

    def _allocate_scope(
        self,
        execution_id: str,
        scope_key: str,
        spec: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        try:
            if not execution_id:
                raise MemoryScopeError("execution_id is required")
            if not scope_key:
                raise MemoryScopeError("scope_key is required")
            if spec is None:
                spec = {}
            if not isinstance(spec, Mapping):
                raise MemoryScopeError("spec must be a mapping")

            snapshot = self._build_snapshot(spec)
            by_execution = self._scopes.setdefault(execution_id, {})
            by_execution[scope_key] = snapshot
            return dict(snapshot)
        except MemoryScopeError:
            raise
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise MemoryScopeError(f"Failed to allocate scope '{scope_key}'") from exc

    def _build_snapshot(self, spec: Mapping[str, Any]) -> dict[str, Any]:
        fields = spec.get("fields", [])
        if fields is None:
            fields = []
        if not isinstance(fields, list):
            raise MemoryScopeError("memory spec fields must be a list")

        snapshot: dict[str, Any] = {
            "retention": spec.get("retention", "ephemeral"),
            "scope": spec.get("scope", "execution"),
            "state": {},
        }
        state = snapshot["state"]
        for field in fields:
            if isinstance(field, str):
                state[field] = None
            elif isinstance(field, Mapping):
                name = field.get("name")
                if isinstance(name, str) and name:
                    state[name] = field.get("default")
                else:
                    raise MemoryScopeError("memory field entries must include a non-empty 'name'")
            else:
                raise MemoryScopeError("memory field entries must be strings or mappings")

        return snapshot


MemoryManager = EphemeralMemoryManager
