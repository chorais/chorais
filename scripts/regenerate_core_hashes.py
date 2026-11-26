"""
Regenerate the core artefact hash specification.

Usage:
    python scripts/regenerate_core_hashes.py

This script should be run whenever protected core artefacts change.
"""

from __future__ import annotations

from dataclasses import asdict, fields, is_dataclass
import json
from pathlib import Path
import sys
from typing import Any, Mapping

from chorais.cluster.registry import ClusterRegistry
from chorais.core_identity import (
    build_identity_contract,
    compute_identity_hash,
    normalize_protection_contract,
    protection_class_for_entry,
    protected_core_catalog,
    split_name_and_version,
)
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.backends.faiss_vector_memory import FaissVectorMemoryBackend
from chorais.memory.backends.in_memory import InMemoryMemoryBackend
from chorais.memory.backends.sqlite_memory import SQLiteMemoryBackend
from chorais.memory.registry import MemoryRegistry
from chorais.persona.registry import PersonaRegistry
from chorais.pipes.adapter import PipeAdapter, PipeContext
from chorais.pipes.registry import PipeRegistry
from chorais.provider.backend.interface import ProviderBackend
from chorais.providers.models import ProviderBackendCapabilities, ProviderRequest, ProviderResponse
from chorais.providers.registry import ProviderRegistry

from chorais.safety.registry import SafetyRegistry
from chorais.scena.registry import ScenaRegistry
from chorais.workspace.registry import WorkspaceRegistry


class _SpecProviderBackend(ProviderBackend):
    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name or "model.spec",
            output_text="spec",
            raw_output={"ok": True},
            latency_ms=0.0,
            metadata={"source": "core-hash-spec"},
        )

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(metadata={"vendor": "openai", "backend_kind": "llm"})


class _SpecPipe(PipeAdapter):
    def __call__(self, input: Any, *, context: PipeContext | None = None) -> Any:
        del context
        return input


_EPHEMERAL_KEYS = {
    "created_at",
    "updated_at",
    "creation_timestamp",
    "update_timestamp",
    "sealing_timestamp",
    "runtime_context",
    "runtime_metadata",
    "identity_contract",
    "replay_sealing_contract",
}


def _canonicalize(value: Any) -> Any:
    if is_dataclass(value):
        try:
            return _canonicalize(asdict(value))
        except TypeError:
            return {
                f.name: _canonicalize(getattr(value, f.name))
                for f in fields(value)
            }
    if hasattr(value, "canonical_payload"):
        try:
            return _canonicalize(value.canonical_payload())
        except Exception:
            return str(value)
    if isinstance(value, Mapping):
        return {
            str(key): _canonicalize(val)
            for key, val in sorted(value.items(), key=lambda item: str(item[0]))
        }
    if isinstance(value, tuple):
        return [_canonicalize(item) for item in value]
    if isinstance(value, list):
        return [_canonicalize(item) for item in value]
    if isinstance(value, set):
        return sorted(_canonicalize(item) for item in value)
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)


def _strip_ephemeral(value: Any) -> Any:
    canonical = _canonicalize(value)
    if isinstance(canonical, dict):
        return {
            key: _strip_ephemeral(val)
            for key, val in canonical.items()
            if key not in _EPHEMERAL_KEYS
        }
    if isinstance(canonical, list):
        return [_strip_ephemeral(item) for item in canonical]
    return canonical


def _stable_identity_payload(entry: Any, *, category: str, base_name: str, version: str) -> dict[str, Any]:
    metadata_extensions = dict(getattr(entry, "metadata_extensions", {}) or {})
    protection_contract = normalize_protection_contract(metadata_extensions.get("protection_contract"))
    protection_class = str(protection_contract.get("class") or "").strip().lower()
    if not protection_class:
        protection_class = protection_class_for_entry(
            category=category,
            name=f"{base_name}@{version}",
            metadata_extensions=metadata_extensions,
        )
    metadata_extensions["protection_contract"] = {"class": protection_class}

    runtime_identity = build_identity_contract(
        category=category,
        name=f"{base_name}@{version}",
        namespace=str(getattr(entry, "namespace", "workspace")),
        adapter=(getattr(entry, "adapter_config", {}) or {}).get("adapter"),
        metadata_extensions=metadata_extensions,
    )

    governance = _strip_ephemeral(metadata_extensions.get("governance_contract") or {})
    security = _strip_ephemeral(metadata_extensions.get("security_contract") or {})
    federation = _strip_ephemeral(metadata_extensions.get("federation_contract") or {})
    capabilities = _strip_ephemeral(metadata_extensions.get("capabilities_contract"))

    excluded = {
        "identity_contract",
        "runtime_context",
        "runtime_metadata",
        "replay_sealing_contract",
        "governance_contract",
        "security_contract",
        "federation_contract",
        "capabilities_contract",
    }
    metadata = {
        key: _strip_ephemeral(value)
        for key, value in sorted(metadata_extensions.items(), key=lambda item: str(item[0]))
        if key not in excluded
    }

    adapter_type = str(runtime_identity.get("payload", {}).get("adapter_fingerprint", {}).get("type") or "")

    return {
        "adapter_identity": {
            "type": adapter_type,
        },
        "capability_contract": capabilities,
        "category": category,
        "governance_metadata": governance,
        "metadata": metadata,
        "name": base_name,
        "namespace": str(getattr(entry, "namespace", "workspace")),
        "protection_contract": protection_class,
        "schema_version": "1.0",
        "security_metadata": security,
        "federation_metadata": federation,
        "version": version,
    }


def _base_entry_metadata() -> dict[str, Any]:
    return {
        "security_contract": {"trust_level": "authorized"},
        "precedence_contract": {
            "layer": "runtime_registry_hub",
            "source_type": "runtime",
            "overlay_depth": 0,
            "precedence_policy": "authoritative",
        },
        "provenance_contract": {
            "source_type": "runtime",
            "source_id": "x13.core.hash-spec",
            "source_uri": "runtime://x13/core/hash-spec",
        },
    }


def _build_runtime_hub_from_core_catalog() -> RuntimeRegistryHub:
    providers = ProviderRegistry()
    memory = MemoryRegistry()
    personas = PersonaRegistry()
    clusters = ClusterRegistry()
    pipes = PipeRegistry()

    for canonical_id in protected_core_catalog():
        category, name_version = canonical_id.split(":", 1)
        base_name, version = split_name_and_version(name_version)
        registry_name = f"{base_name}@{version}"
        metadata = _base_entry_metadata()

        if category == "providers":
            providers.register_backend(registry_name, _SpecProviderBackend(), metadata_extensions=metadata)
        elif category == "memory":
            lowered = base_name.lower()
            if lowered == "in_memory":
                memory.register_ephemeral_backend(registry_name, InMemoryMemoryBackend(), metadata_extensions=metadata)
            elif lowered == "sqlite":
                memory.register_durable_backend(registry_name, SQLiteMemoryBackend(":memory:"), metadata_extensions=metadata)
            elif lowered == "faiss_vector":
                memory.register_vector_backend(registry_name, FaissVectorMemoryBackend(), metadata_extensions=metadata)
            else:
                memory.register(registry_name, InMemoryMemoryBackend(), metadata_extensions=metadata)
        elif category == "personas":
            personas.register(registry_name, {"name": base_name, "version": version}, metadata_extensions=metadata)
        elif category == "clusters":
            clusters.register(registry_name, {"name": base_name, "version": version, "personas": []}, metadata_extensions=metadata)
        elif category == "pipes":
            pipes.register(registry_name, _SpecPipe(), metadata_extensions=metadata)

    return RuntimeRegistryHub(
        providers=providers,
        memory=memory,
        safety=SafetyRegistry(),
        personas=personas,
        clusters=clusters,
        pipes=pipes,
        scenas=ScenaRegistry(),
        workspace=WorkspaceRegistry(),
    )


def _enumerate_protected_core_from_registries(hub: RuntimeRegistryHub) -> dict[str, dict[str, Any]]:
    artefacts: dict[str, dict[str, Any]] = {}
    categories = ("providers", "memory", "personas", "clusters", "pipes")

    for category in categories:
        registry = hub.get_registry(category)
        for entry in registry.iter_entries():
            metadata_extensions = dict(getattr(entry, "metadata_extensions", {}) or {})
            protection = normalize_protection_contract(metadata_extensions.get("protection_contract"))
            protection_class = str(protection.get("class") or "").strip().lower()
            if not protection_class:
                protection_class = protection_class_for_entry(
                    category=category,
                    name=str(getattr(entry, "id", "")),
                    metadata_extensions=metadata_extensions,
                )
                metadata_extensions["protection_contract"] = {"class": protection_class}

            if protection_class != "protected_core":
                continue

            base_name, version = split_name_and_version(str(getattr(entry, "id", "")))
            identity = _stable_identity_payload(
                entry,
                category=category,
                base_name=base_name,
                version=version,
            )
            artefact_key = f"{category}/{base_name}@{version}"
            # The core hash spec is enforced via compute_identity_hash
            # (serialize_identity) across the wrapper script, tamper-detection
            # and spec-drift tests; canonical_hash is a different replay-facing
            # function and must not be mixed into this spec.
            artefacts[artefact_key] = {
                "identity": identity,
                "sha256": compute_identity_hash(identity),
            }

    return dict(sorted(artefacts.items(), key=lambda item: item[0]))


def _render_spec(artefacts: dict[str, dict[str, Any]], *, generated_at: str) -> dict[str, Any]:
    return {
        "version": "1.0",
        "generated_at": generated_at,
        "artefacts": artefacts,
    }


def _validate_spec(spec: Mapping[str, Any], expected_artefacts: dict[str, dict[str, Any]]) -> tuple[bool, list[str]]:
    errors: list[str] = []

    artefacts_obj = spec.get("artefacts")
    if not isinstance(artefacts_obj, Mapping):
        return False, ["spec.artefacts must be a mapping"]

    artefacts = dict(artefacts_obj)

    expected_keys = set(expected_artefacts)
    actual_keys = set(artefacts)

    missing = sorted(expected_keys - actual_keys)
    extra = sorted(actual_keys - expected_keys)

    if missing:
        errors.append(f"missing protected_core artefacts: {missing}")
    if extra:
        errors.append(f"non-core artefacts present: {extra}")

    for key in sorted(expected_keys & actual_keys):
        node = artefacts.get(key)
        if not isinstance(node, Mapping):
            errors.append(f"artefact '{key}' must be a mapping")
            continue
        identity = node.get("identity")
        declared = str(node.get("sha256") or "")
        recomputed = compute_identity_hash(identity)
        if declared != recomputed:
            errors.append(f"hash mismatch for '{key}'")

    canonical_once = json.dumps(spec, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    canonical_twice = json.dumps(json.loads(canonical_once), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    if canonical_once != canonical_twice:
        errors.append("spec canonical serialization is not deterministic")

    return (len(errors) == 0, errors)


def _change_summary(
    old_spec: Mapping[str, Any] | None,
    new_spec: Mapping[str, Any],
) -> tuple[list[str], list[str], list[str]]:
    old_art = {}
    if isinstance(old_spec, Mapping) and isinstance(old_spec.get("artefacts"), Mapping):
        old_art = dict(old_spec.get("artefacts") or {})
    new_art = dict(new_spec.get("artefacts") or {})

    old_keys = set(old_art)
    new_keys = set(new_art)

    added = sorted(new_keys - old_keys)
    removed = sorted(old_keys - new_keys)

    modified: list[str] = []
    for key in sorted(old_keys & new_keys):
        old_hash = str((old_art.get(key) or {}).get("sha256") or "")
        new_hash = str((new_art.get(key) or {}).get("sha256") or "")
        if old_hash != new_hash:
            modified.append(key)

    return added, removed, modified


def _read_json(path: Path) -> Mapping[str, Any] | None:
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    spec_dir = repo_root / "spec" / "core"
    spec_dir.mkdir(parents=True, exist_ok=True)
    spec_path = spec_dir / "core-artefact-hashes-v1.json"

    old_spec = _read_json(spec_path)
    previous_generated_at = ""
    if isinstance(old_spec, Mapping):
        previous_generated_at = str(old_spec.get("generated_at") or "").strip()
    generated_at = previous_generated_at or "1970-01-01T00:00:00Z"

    hub = _build_runtime_hub_from_core_catalog()
    artefacts = _enumerate_protected_core_from_registries(hub)

    spec_payload = _render_spec(artefacts, generated_at=generated_at)
    spec_path.write_text(json.dumps(spec_payload, indent=2, sort_keys=True, ensure_ascii=True) + "\n", encoding="utf-8")

    loaded = _read_json(spec_path)
    ok, errors = _validate_spec(loaded or {}, artefacts)

    added, removed, modified = _change_summary(old_spec, spec_payload)
    print(f"core hash spec regenerated: {spec_path}")
    print(f"generated_at: {generated_at}")
    print(f"artefacts: {len(artefacts)}")
    print(f"added: {len(added)}")
    for key in added:
        print(f"  + {key}")
    print(f"removed: {len(removed)}")
    for key in removed:
        print(f"  - {key}")
    print(f"modified: {len(modified)}")
    for key in modified:
        print(f"  * {key}")

    if not ok:
        for err in errors:
            print(f"validation_error: {err}", file=sys.stderr)
        return 1

    print("validation: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
