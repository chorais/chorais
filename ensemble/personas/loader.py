from __future__ import annotations

from dataclasses import dataclass
import importlib
import json
from pathlib import Path
from typing import Any

from ensemble.personas.adapter_interface import (
    PersonaExecutionAdapter,
    PersonaInvocationContext,
)
from ensemble.personas.schema import PersonaBundleValidationError, PersonaMetadata


@dataclass(frozen=True)
class PersonaBundleRecord:
    """Loaded persona bundle and metadata path."""

    metadata_path: Path
    metadata: PersonaMetadata


class PersonaBundleLoader:
    """Deterministic persona bundle loader for ecosystem bundles."""

    def __init__(self, bundle_roots: list[Path] | None = None) -> None:
        default_root = Path(__file__).resolve().parent / "bundles"
        roots = bundle_roots or [default_root]
        self._bundle_roots: tuple[Path, ...] = tuple(Path(item) for item in roots)
        self._records_by_id: dict[str, PersonaBundleRecord] = {}
        self._persona_ids: tuple[str, ...] = ()

    def discover_metadata_files(self) -> list[Path]:
        discovered: list[Path] = []
        for root in self._bundle_roots:
            if not root.exists():
                continue
            for candidate in root.glob("*/persona.json"):
                if candidate.is_file():
                    discovered.append(candidate)
        return sorted(discovered, key=lambda item: item.as_posix())

    def load(self) -> None:
        records: dict[str, PersonaBundleRecord] = {}
        for path in self.discover_metadata_files():
            payload = json.loads(path.read_text(encoding="utf-8"))
            metadata = PersonaMetadata.from_dict(payload)
            if metadata.persona_id in records:
                raise PersonaBundleValidationError(
                    f"duplicate persona_id discovered: {metadata.persona_id}"
                )
            records[metadata.persona_id] = PersonaBundleRecord(metadata_path=path, metadata=metadata)

        self._records_by_id = dict(sorted(records.items(), key=lambda item: item[0]))
        self._persona_ids = tuple(self._records_by_id.keys())

    def list_persona_ids(self) -> tuple[str, ...]:
        return self._persona_ids

    def get_persona(self, persona_id: str) -> PersonaBundleRecord:
        if persona_id not in self._records_by_id:
            raise PersonaBundleValidationError(f"unknown persona_id: {persona_id}")
        return self._records_by_id[persona_id]

    def resolve_capabilities(self, persona_id: str) -> dict[str, Any]:
        record = self.get_persona(persona_id)
        caps = record.metadata.capabilities
        return {
            "decision_styles": list(caps.decision_styles),
            "tool_affinities": list(caps.tool_affinities),
            "interaction_modes": list(caps.interaction_modes),
            "metadata": dict(caps.metadata),
        }

    def validate_governance_compatibility(self, persona_id: str, envelope_id: str) -> bool:
        record = self.get_persona(persona_id)
        return envelope_id in record.metadata.governance_compatibility.supported_envelopes

    def validate_provider_compatibility(self, persona_id: str, provider_id: str) -> bool:
        record = self.get_persona(persona_id)
        return provider_id in record.metadata.provider_compatibility.supported_providers

    def select_persona(
        self,
        *,
        required_decision_style: str | None = None,
        required_tool_affinity: str | None = None,
        governance_envelope: str | None = None,
        provider_id: str | None = None,
    ) -> str:
        if not self._persona_ids:
            raise PersonaBundleValidationError("registry is empty; call load() first")

        candidates: list[str] = []
        for persona_id in self._persona_ids:
            record = self._records_by_id[persona_id]
            caps = record.metadata.capabilities
            if required_decision_style and required_decision_style not in caps.decision_styles:
                continue
            if required_tool_affinity and required_tool_affinity not in caps.tool_affinities:
                continue
            if governance_envelope and governance_envelope not in record.metadata.governance_compatibility.supported_envelopes:
                continue
            if provider_id and provider_id not in record.metadata.provider_compatibility.supported_providers:
                continue
            candidates.append(persona_id)

        if not candidates:
            raise PersonaBundleValidationError("no persona satisfies requested constraints")
        return sorted(candidates)[0]

    def load_adapter(self, persona_id: str) -> PersonaExecutionAdapter:
        record = self.get_persona(persona_id)
        adapter_ref = record.metadata.adapter
        if adapter_ref is None:
            raise PersonaBundleValidationError(f"persona '{persona_id}' does not declare an adapter")

        module_name, attribute = adapter_ref.entrypoint.split(":", 1)
        try:
            module = importlib.import_module(module_name)
        except Exception as exc:
            raise PersonaBundleValidationError(
                f"failed to import adapter module '{module_name}'"
            ) from exc

        try:
            factory = getattr(module, attribute)
        except Exception as exc:
            raise PersonaBundleValidationError(
                f"failed to resolve adapter attribute '{attribute}'"
            ) from exc

        try:
            adapter = factory()
        except Exception as exc:
            raise PersonaBundleValidationError(
                f"failed to instantiate adapter '{adapter_ref.entrypoint}'"
            ) from exc

        if not hasattr(adapter, "invoke") or not callable(adapter.invoke):
            raise PersonaBundleValidationError(
                f"adapter '{adapter_ref.entrypoint}' does not define invoke"
            )
        if not hasattr(adapter, "adapter_metadata") or not callable(adapter.adapter_metadata):
            raise PersonaBundleValidationError(
                f"adapter '{adapter_ref.entrypoint}' does not define adapter_metadata"
            )
        return adapter

    def invoke(
        self,
        persona_id: str,
        prompt: str,
        *,
        context: PersonaInvocationContext | None = None,
    ) -> dict[str, Any]:
        adapter = self.load_adapter(persona_id)
        response = adapter.invoke(prompt, context=context)
        if not isinstance(response, dict):
            return dict(response)
        return response


__all__ = ["PersonaBundleRecord", "PersonaBundleLoader"]