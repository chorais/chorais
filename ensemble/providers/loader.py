from __future__ import annotations

from dataclasses import dataclass
import importlib
import json
from pathlib import Path
from typing import Any

from chorais.providers.models import ProviderRequest, ProviderResponse
from ensemble.providers.adapter_interface import (
    AdapterInvocationContext,
    ProviderExecutionAdapter,
)
from ensemble.providers.schema import ProviderBundleValidationError, ProviderMetadata


@dataclass(frozen=True)
class ProviderBundleRecord:
    """Loaded provider bundle and metadata path."""

    metadata_path: Path
    metadata: ProviderMetadata


class ProviderBundleLoader:
    """Deterministic provider bundle loader for ecosystem bundles."""

    def __init__(self, bundle_roots: list[Path] | None = None) -> None:
        default_root = Path(__file__).resolve().parent / "bundles"
        roots = bundle_roots or [default_root]
        self._bundle_roots: tuple[Path, ...] = tuple(Path(item) for item in roots)
        self._records_by_id: dict[str, ProviderBundleRecord] = {}
        self._provider_ids: tuple[str, ...] = ()

    def discover_metadata_files(self) -> list[Path]:
        discovered: list[Path] = []
        for root in self._bundle_roots:
            if not root.exists():
                continue
            for candidate in root.glob("*/provider.json"):
                if candidate.is_file():
                    discovered.append(candidate)
        return sorted(discovered, key=lambda item: item.as_posix())

    def load(self) -> None:
        records: dict[str, ProviderBundleRecord] = {}
        for path in self.discover_metadata_files():
            payload = json.loads(path.read_text(encoding="utf-8"))
            metadata = ProviderMetadata.from_dict(payload)
            if metadata.provider_id in records:
                raise ProviderBundleValidationError(
                    f"duplicate provider_id discovered: {metadata.provider_id}"
                )
            records[metadata.provider_id] = ProviderBundleRecord(metadata_path=path, metadata=metadata)

        self._records_by_id = dict(sorted(records.items(), key=lambda item: item[0]))
        self._provider_ids = tuple(self._records_by_id.keys())

    def list_provider_ids(self) -> tuple[str, ...]:
        return self._provider_ids

    def get_provider(self, provider_id: str) -> ProviderBundleRecord:
        if provider_id not in self._records_by_id:
            raise ProviderBundleValidationError(f"unknown provider_id: {provider_id}")
        return self._records_by_id[provider_id]

    def resolve_capabilities(self, provider_id: str) -> dict[str, Any]:
        record = self.get_provider(provider_id)
        caps = record.metadata.capabilities
        return {
            "supports_streaming": caps.supports_streaming,
            "supports_batch": caps.supports_batch,
            "supports_tools": caps.supports_tools,
            "supports_vision": caps.supports_vision,
            "supported_models": list(caps.supported_models),
            "metadata": dict(caps.metadata),
        }

    def validate_persona_compatibility(self, provider_id: str, persona_id: str) -> bool:
        record = self.get_provider(provider_id)
        return persona_id in record.metadata.persona_compatibility.allowed_personas

    def validate_governance_compatibility(
        self,
        provider_id: str,
        envelope_id: str,
    ) -> bool:
        record = self.get_provider(provider_id)
        return envelope_id in record.metadata.governance_compatibility.supported_envelopes

    def select_provider(
        self,
        *,
        required_model: str | None = None,
        require_streaming: bool = False,
        require_batch: bool = False,
        persona_id: str | None = None,
        governance_envelope: str | None = None,
    ) -> str:
        if not self._provider_ids:
            raise ProviderBundleValidationError("registry is empty; call load() first")

        candidates: list[str] = []
        for provider_id in self._provider_ids:
            record = self._records_by_id[provider_id]
            caps = record.metadata.capabilities
            if required_model and required_model not in caps.supported_models:
                continue
            if require_streaming and not caps.supports_streaming:
                continue
            if require_batch and not caps.supports_batch:
                continue
            if persona_id and persona_id not in record.metadata.persona_compatibility.allowed_personas:
                continue
            if governance_envelope and governance_envelope not in record.metadata.governance_compatibility.supported_envelopes:
                continue
            candidates.append(provider_id)

        if not candidates:
            raise ProviderBundleValidationError("no provider satisfies requested constraints")
        return sorted(candidates)[0]

    def load_adapter(self, provider_id: str) -> ProviderExecutionAdapter:
        record = self.get_provider(provider_id)
        module_name, attribute = record.metadata.adapter.entrypoint.split(":", 1)
        try:
            module = importlib.import_module(module_name)
        except Exception as exc:
            raise ProviderBundleValidationError(
                f"failed to import adapter module '{module_name}'"
            ) from exc

        try:
            factory = getattr(module, attribute)
        except Exception as exc:
            raise ProviderBundleValidationError(
                f"failed to resolve adapter attribute '{attribute}'"
            ) from exc

        try:
            adapter = factory()
        except Exception as exc:
            raise ProviderBundleValidationError(
                f"failed to instantiate adapter '{record.metadata.adapter.entrypoint}'"
            ) from exc

        if not hasattr(adapter, "invoke") or not callable(adapter.invoke):
            raise ProviderBundleValidationError(
                f"adapter '{record.metadata.adapter.entrypoint}' does not define invoke"
            )
        if not hasattr(adapter, "adapter_metadata") or not callable(adapter.adapter_metadata):
            raise ProviderBundleValidationError(
                f"adapter '{record.metadata.adapter.entrypoint}' does not define adapter_metadata"
            )
        if not hasattr(adapter, "capability_mapping") or not callable(adapter.capability_mapping):
            raise ProviderBundleValidationError(
                f"adapter '{record.metadata.adapter.entrypoint}' does not define capability_mapping"
            )

        return adapter

    def invoke(
        self,
        provider_id: str,
        request: ProviderRequest,
        *,
        context: AdapterInvocationContext | None = None,
    ) -> ProviderResponse:
        adapter = self.load_adapter(provider_id)
        return adapter.invoke(request, context=context)


__all__ = ["ProviderBundleRecord", "ProviderBundleLoader"]