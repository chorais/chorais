from __future__ import annotations

import json
from typing import Any

from chorais.cli.exec_scena import (
    ChordValidationTransportError,
    ScenaIntegrationError,
    ScenaIntegrationNotFoundError,
    build_integration_hub,
    execute_scena_transport,
    validate_chord_transport,
)
from chorais.execution.hub import RuntimeRegistryHub


class ScenaLSPHandlers:
    """LSP-style deterministic transport handlers for scena execution surfaces."""

    def __init__(self, *, hub: RuntimeRegistryHub | None = None) -> None:
        self._hub = hub or build_integration_hub()

    def handle_request(self, method: str, params: dict[str, Any]) -> Any:
        method_map = {
            "scena/execute": self._handle_scena_execute,
            "scena/provenance": self._handle_scena_provenance,
            "scena/diagnostics": self._handle_scena_diagnostics,
            "scena/snapshot": self._handle_scena_snapshot,
            "chord/validatePersona": self._handle_validate_persona,
            "chord/validateCluster": self._handle_validate_cluster,
            "chord/validateAssembly": self._handle_validate_assembly,
            "chord/validateChorus": self._handle_validate_chorus,
            "chord/validateScena": self._handle_validate_scena,
            "chord/validateFile": self._handle_validate_file,
        }
        handler = method_map.get(method)
        if handler is None:
            raise ScenaIntegrationError(f"unsupported method: {method}")
        payload = handler(params)
        try:
            json.dumps(payload, sort_keys=True, separators=(",", ":"))
        except TypeError as exc:
            raise ScenaIntegrationError("LSP response payload is not JSON-serializable") from exc
        return payload

    def _handle_scena_execute(self, params: dict[str, Any]) -> dict[str, Any]:
        run_id = params.get("run_id")
        scena_spec = params.get("scena_spec")
        initial_context = params.get("initial_context", {})

        if isinstance(run_id, str) and run_id.strip():
            return execute_scena_transport(run_id.strip(), hub=self._hub, initial_context=initial_context)
        if isinstance(scena_spec, dict):
            return execute_scena_transport(scena_spec, hub=self._hub, initial_context=initial_context)
        raise ScenaIntegrationError("scena/execute requires run_id or scena_spec")

    def _handle_scena_provenance(self, params: dict[str, Any]) -> dict[str, Any]:
        run_id = str(params.get("run_id", "")).strip()
        if not run_id:
            raise ScenaIntegrationError("scena/provenance requires run_id")
        getter = getattr(self._hub, "get_scena_provenance_chain", None)
        if not callable(getter):
            raise ScenaIntegrationNotFoundError(f"provenance not available for run_id '{run_id}'")
        try:
            chain = getter(run_id)
        except Exception as exc:
            raise ScenaIntegrationNotFoundError(f"unknown run_id '{run_id}'") from exc
        if not isinstance(chain, dict):
            raise ScenaIntegrationError("malformed provenance chain")
        return {"run_id": run_id, "provenance_chain": chain}

    def _handle_scena_diagnostics(self, params: dict[str, Any]) -> dict[str, Any]:
        provenance = self._handle_scena_provenance(params)
        chain = provenance.get("provenance_chain", {})
        diagnostics = chain.get("diagnostics", {}) if isinstance(chain, dict) else {}
        return {
            "run_id": provenance.get("run_id", ""),
            "diagnostics": diagnostics,
            "node_diagnostics": chain.get("node_diagnostics", {}) if isinstance(chain, dict) else {},
        }

    def _handle_scena_snapshot(self, params: dict[str, Any]) -> dict[str, Any]:
        snapshot_id = str(params.get("snapshot_id", "")).strip()
        if not snapshot_id:
            raise ScenaIntegrationError("scena/snapshot requires snapshot_id")
        getter = getattr(self._hub, "get_snapshot", None)
        if not callable(getter):
            raise ScenaIntegrationNotFoundError(f"unknown snapshot_id '{snapshot_id}'")
        try:
            snapshot = getter(snapshot_id)
        except Exception as exc:
            raise ScenaIntegrationNotFoundError(f"unknown snapshot_id '{snapshot_id}'") from exc
        if not isinstance(snapshot, dict):
            raise ScenaIntegrationError("malformed snapshot payload")
        return {"snapshot_id": snapshot_id, "snapshot": snapshot}

    @staticmethod
    def _validation_kwargs(params: dict[str, Any]) -> dict[str, Any]:
        kwargs: dict[str, Any] = {}
        if "file_path" in params and params.get("file_path") is not None:
            kwargs["file_path"] = str(params.get("file_path"))
        if "uri" in params and params.get("uri") is not None:
            kwargs["uri"] = str(params.get("uri"))
        if "text" in params and params.get("text") is not None:
            kwargs["text"] = str(params.get("text"))
        return kwargs

    def _handle_validate_persona(self, params: dict[str, Any]) -> dict[str, Any]:
        return validate_chord_transport(surface="persona", **self._validation_kwargs(params))

    def _handle_validate_cluster(self, params: dict[str, Any]) -> dict[str, Any]:
        return validate_chord_transport(surface="cluster", **self._validation_kwargs(params))

    def _handle_validate_assembly(self, params: dict[str, Any]) -> dict[str, Any]:
        return validate_chord_transport(surface="assembly", **self._validation_kwargs(params))

    def _handle_validate_chorus(self, params: dict[str, Any]) -> dict[str, Any]:
        return validate_chord_transport(surface="chorus", **self._validation_kwargs(params))

    def _handle_validate_scena(self, params: dict[str, Any]) -> dict[str, Any]:
        return validate_chord_transport(surface="scena", **self._validation_kwargs(params))

    def _handle_validate_file(self, params: dict[str, Any]) -> dict[str, Any]:
        return validate_chord_transport(surface="file", **self._validation_kwargs(params))


__all__ = [
    "ChordValidationTransportError",
    "ScenaIntegrationError",
    "ScenaIntegrationNotFoundError",
    "ScenaLSPHandlers",
]
