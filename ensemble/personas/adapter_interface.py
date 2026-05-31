from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Protocol


@dataclass(frozen=True)
class PersonaInvocationContext:
    """Optional context passed to persona adapters."""

    request_id: str | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)


class PersonaExecutionAdapter(Protocol):
    """Optional X.10.2 persona adapter interface."""

    def invoke(
        self,
        prompt: str,
        context: PersonaInvocationContext | None = None,
    ) -> Mapping[str, Any]:
        ...

    def adapter_metadata(self) -> Mapping[str, Any]:
        ...
