from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import unittest

from chorais.core_identity import compute_identity_hash, protected_core_catalog, serialize_identity
from chorais.execution.evaluators.contract import EvaluatorContext, EvaluatorMetadata
from chorais.execution.evaluators.replay_sealing import ReplaySealingEvaluator
from chorais.pipes.adapter import PipeAdapter, PipeContext
from chorais.pipes.registry import PipeRegistry
from chorais.runtime.replay_contract import canonical_hash


class _PipeA(PipeAdapter):
    def __call__(self, input: object, *, context: PipeContext | None = None) -> object:
        del context
        return input


def _base_metadata() -> dict[str, object]:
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
            "source_id": "x13.fastlane",
            "source_uri": "runtime://x13/fastlane",
        },
    }


def _load_regeneration_module() -> object:
    repo_root = Path(__file__).resolve().parents[2]
    module_path = repo_root / "scripts" / "regenerate_core_hashes.py"
    spec = importlib.util.spec_from_file_location("regenerate_core_hashes", module_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Failed to load regenerate_core_hashes module")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestX13CoreFastlane(unittest.TestCase):
    def test_protected_core_registration_rejection(self) -> None:
        registry = PipeRegistry()

        with self.assertRaises(ValueError) as ctx:
            registry.register(
                "sanitize",
                _PipeA(),
                metadata_extensions={
                    **_base_metadata(),
                    "identity_contract": {"hash": "0" * 64},
                },
             identity_version="1.0")

        message = str(ctx.exception).lower()
        self.assertTrue(
            "protected_core" in message
            or "protected core" in message
            or "identity mismatch" in message
            or "hash mismatch" in message
        )

    def test_namespace_impersonation_rejection(self) -> None:
        registry = PipeRegistry()
        with self.assertRaises(ValueError) as ctx:
            registry.register(
                "workspace.pipe",
                _PipeA(),
                metadata_extensions=_base_metadata(),
                namespace="stdlib",
                source="runtime_registry",
             identity_version="1.0")

        self.assertIn("namespace impersonation", str(ctx.exception).lower())

    def test_version_gazumping_rejection(self) -> None:
        registry = PipeRegistry()
        registry.register("sanitize@1.0", _PipeA(), metadata_extensions=_base_metadata())

        with self.assertRaises(ValueError) as ctx:
            registry.register("sanitize@1.1", _PipeA(), metadata_extensions=_base_metadata())

        message = str(ctx.exception).lower()
        self.assertTrue("version gazumping" in message or "protected core" in message or "protected_core" in message)

    def test_identity_hash_determinism(self) -> None:
        identity = {
            "category": "providers",
            "name": "openai",
            "version": "1.0",
            "namespace": "workspace",
            "protection_contract": "protected_core",
        }

        serial_a = serialize_identity(identity)
        serial_b = serialize_identity(identity)
        hash_a = compute_identity_hash(identity)
        hash_b = compute_identity_hash(identity)

        self.assertEqual(serial_a, serial_b)
        self.assertEqual(hash_a, hash_b)

    def test_spec_file_integrity_tamper_detection(self) -> None:
        repo_root = Path(__file__).resolve().parents[2]
        spec_path = repo_root / "spec" / "core" / "core-artefact-hashes-v1.json"
        spec_payload = json.loads(spec_path.read_text(encoding="utf-8"))
        spec_artefacts = dict(spec_payload.get("artefacts") or {})

        regen = _load_regeneration_module()
        hub = regen._build_runtime_hub_from_core_catalog()
        expected_artefacts = regen._enumerate_protected_core_from_registries(hub)

        mismatches: list[str] = []
        for artefact_key, expected in sorted(expected_artefacts.items()):
            if artefact_key not in spec_artefacts:
                mismatches.append(f"missing:{artefact_key}")
                continue

            observed = spec_artefacts[artefact_key]
            observed_identity = observed.get("identity")
            observed_hash = observed.get("sha256")

            serialize_identity(observed_identity)
            recomputed_hash = compute_identity_hash(observed_identity)
            if observed_hash != recomputed_hash:
                mismatches.append(f"hash-mismatch:{artefact_key}")

        extra = sorted(set(spec_artefacts) - set(expected_artefacts))
        mismatches.extend([f"extra:{key}" for key in extra])

        if mismatches:
            self.fail(
                "CORE HASH DRIFT DETECTED — protected_core artefact identity mismatch\n"
                + "\n".join(mismatches)
            )

    def test_replay_sealing_hash_injection_lightweight(self) -> None:
        evaluator = ReplaySealingEvaluator()
        scena_payload = {"scena_id": "scena-1", "steps": ["a"], "version": "1.0.0"}
        registry_payload = {"providers": ["openai"], "version": "1.0.0"}
        envelope_payload = {"run_id": "run-1", "bindings": {"provider": "openai"}}

        scena_hash = canonical_hash(scena_payload)
        registry_hash = canonical_hash(registry_payload)
        envelope_hash = canonical_hash(envelope_payload)

        base_subject = {
            "id": "run-1",
            "name": "run-1",
            "category": "scenas",
            "operation": "scena_execution",
            "scena_payload": scena_payload,
            "registry_payload": registry_payload,
            "execution_envelope_payload": envelope_payload,
            "persisted_scena_hash": scena_hash,
            "retrieved_scena_hash": scena_hash,
            "execution_envelope_scena_hash": scena_hash,
            "persisted_registry_hash": registry_hash,
            "execution_envelope_registry_hash": registry_hash,
            "persisted_envelope_hash": envelope_hash,
            "replay_envelope_hash": envelope_hash,
            "is_federated": True,
        }

        metadata_bad = EvaluatorMetadata(
            metadata_extensions={
                "replay_sealing_contract": {
                    "scena_canonical_hash": scena_hash,
                    "registry_canonical_hash": registry_hash,
                    "execution_envelope_hash": envelope_hash,
                    "sealing_timestamp": "2026-05-30T00:00:00Z",
                    "sealing_posture": "production",
                    "sealing_provenance": {
                        "source_type": "workspace",
                        "source_id": "ws",
                        "workspace_id": "ws-1",
                    },
                    "sealing_version": "1.0.0",
                    "core_identity_hash": "a" * 64,
                    "federated_sealing_metadata": {
                        "scena_hash": scena_hash,
                        "registry_hash": registry_hash,
                        "envelope_hash": envelope_hash,
                        "core_identity_hash": "b" * 64,
                        "provenance": {"source_type": "workspace", "source_id": "ws"},
                    },
                }
            },
            provenance_metadata={
                "source_type": "workspace",
                "source_id": "ws",
                "workspace_id": "ws-1",
                "trust_level": "trusted",
            },
        )

        context = EvaluatorContext(workspace_id="ws-1", posture="production", security_level="trusted")
        bad_result = evaluator.evaluate(subject=base_subject, metadata=metadata_bad, context=context)
        self.assertFalse(bad_result.allowed)
        self.assertTrue(any(diag.code == "X7R64" for diag in bad_result.diagnostics))

        metadata_ok = EvaluatorMetadata(
            metadata_extensions={
                "replay_sealing_contract": {
                    **metadata_bad.metadata_extensions["replay_sealing_contract"],
                    "federated_sealing_metadata": {
                        **metadata_bad.metadata_extensions["replay_sealing_contract"]["federated_sealing_metadata"],
                        "core_identity_hash": "a" * 64,
                    },
                }
            },
            provenance_metadata=metadata_bad.provenance_metadata,
        )
        ok_result = evaluator.evaluate(subject=base_subject, metadata=metadata_ok, context=context)
        self.assertTrue(ok_result.allowed)


if __name__ == "__main__":
    unittest.main()
