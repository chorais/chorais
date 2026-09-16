"""Test Suite for Natos System.

Comprehensive tests for:
- NatosEnvelope determinism and serialization
- Abyss storage and retrieval
- Execution identity stability
- Hydration and lazy-loading
- Envelope converters
- All envelope types
"""

import pytest
import tempfile
import json
from pathlib import Path
from datetime import datetime, timezone

from chorais.natos import (
    NatosEnvelope,
    NatosEnvelopeKind,
    NatosEnvelopeType,
    NatosFragment,
    HydrationMode,
    AbyssRef,
    AbyssObjectKind,
    FileAbyss,
    ExecutionIdentity,
    ExecutionIdentityResolver,
    Hydrator,
)
from chorais.natos.envelope_converters import EnvelopeConverters


@pytest.mark.slow
class TestNatosEnvelope:
    """Test NatosEnvelope basic functionality."""

    def test_envelope_creation_deterministic(self):
        """Test that envelope creation is deterministic."""
        fixed_time = "2026-09-08T12:00:00+00:00"
        
        env1 = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            envelope_id="test-123",
            trace_hash="abc123",
            metadata={"key": "value"},
            payload={"result": "ok"},
            created_at=fixed_time,
        )

        env2 = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            envelope_id="test-123",
            trace_hash="abc123",
            metadata={"key": "value"},
            payload={"result": "ok"},
            created_at=fixed_time,
        )

        # Same inputs should produce same JSON
        assert env1.to_json() == env2.to_json()

    def test_envelope_json_sorted_keys(self):
        """Test that envelope JSON has sorted keys."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            envelope_id="test-123",
            trace_hash="abc123",
            metadata={"z": 1, "a": 2, "m": 3},
            payload={"z": 1, "a": 2},
            created_at="2026-09-08T12:00:00+00:00",
        )

        json_str = env.to_json()
        data = json.loads(json_str)

        # Check that keys are sorted
        assert list(data.keys()) == sorted(data.keys())
        assert list(data["metadata"].keys()) == sorted(data["metadata"].keys())
        assert list(data["payload"].keys()) == sorted(data["payload"].keys())

    def test_envelope_canonical_hash(self):
        """Test that canonical hash is deterministic."""
        fixed_time = "2026-09-08T12:00:00+00:00"
        
        env1 = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            envelope_id="test-123",
            trace_hash="abc123",
            metadata={"key": "value"},
            payload={"result": "ok"},
            created_at=fixed_time,
        )

        env2 = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            envelope_id="test-123",
            trace_hash="abc123",
            metadata={"key": "value"},
            payload={"result": "ok"},
            created_at=fixed_time,
        )

        # Same envelopes should have same hash
        assert env1.to_canonical_hash() == env2.to_canonical_hash()

    def test_envelope_with_fragments(self):
        """Test envelope with fragments."""
        gov_fragment = NatosFragment(
            fragment_kind="governance",
            data={"policy": "strict", "level": 3},
        )

        prov_fragment = NatosFragment(
            fragment_kind="provenance",
            data={"origin": "cli", "user": "test"},
        )

        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            envelope_id="test-123",
            trace_hash="abc123",
            metadata={"key": "value"},
            payload={"result": "ok"},
            fragments={
                "governance": gov_fragment,
                "provenance": prov_fragment,
            },
        )

        env_dict = env.to_dict()
        assert "fragments" in env_dict
        assert "governance" in env_dict["fragments"]
        assert "provenance" in env_dict["fragments"]

    def test_envelope_abyss_ref(self):
        """Test envelope with Abyss reference."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            envelope_id="test-123",
            trace_hash="abc123",
            metadata={"key": "value"},
            payload={"result": "ok"},
            abyss_ref="abyss://exec-abc/obj-123",
        )

        assert env.has_abyss_ref()
        assert env.abyss_ref == "abyss://exec-abc/obj-123"
        assert env.extract_execution_id() == "exec-abc"


@pytest.mark.slow
class TestAbyssRef:
    """Test AbyssRef parsing and serialization."""

    def test_abyss_ref_uri_format(self):
        """Test AbyssRef URI format."""
        ref = AbyssRef(execution_id="exec-123", object_id="obj-456")
        assert ref.to_uri() == "abyss://exec-123/obj-456"

    def test_abyss_ref_from_uri(self):
        """Test parsing AbyssRef from URI."""
        uri = "abyss://exec-123/obj-456"
        ref = AbyssRef.from_uri(uri)
        assert ref.execution_id == "exec-123"
        assert ref.object_id == "obj-456"

    def test_abyss_ref_invalid_uri(self):
        """Test that invalid URIs raise error."""
        with pytest.raises(ValueError):
            AbyssRef.from_uri("invalid://uri")


@pytest.mark.slow
class TestFileAbyss:
    """Test FileAbyss filesystem backend."""

    def test_file_abyss_put_get(self):
        """Test storing and retrieving objects."""
        with tempfile.TemporaryDirectory() as tmpdir:
            abyss = FileAbyss(tmpdir)

            # Store object
            data = b"test data content"
            ref = abyss.put(
                execution_id="exec-123",
                object_id="obj-456",
                data=data,
                kind=AbyssObjectKind.TEXT,
                metadata={"provenance": {"source": "test"}},
            )

            assert ref.execution_id == "exec-123"
            assert ref.object_id == "obj-456"

            # Retrieve object
            obj = abyss.get(ref, mode="full")
            assert obj.data == data
            assert obj.metadata.kind == AbyssObjectKind.TEXT

    def test_file_abyss_integrity(self):
        """Test integrity verification."""
        with tempfile.TemporaryDirectory() as tmpdir:
            abyss = FileAbyss(tmpdir)

            data = b"test data"
            ref = abyss.put(
                execution_id="exec-123",
                object_id="obj-456",
                data=data,
                kind=AbyssObjectKind.BINARY,
            )

            # Retrieve and verify
            obj = abyss.get(ref, mode="full")
            assert abyss.verify_integrity(ref, obj.data, obj.metadata.hash)

    def test_file_abyss_exists(self):
        """Test existence check."""
        with tempfile.TemporaryDirectory() as tmpdir:
            abyss = FileAbyss(tmpdir)

            ref = abyss.put(
                execution_id="exec-123",
                object_id="obj-456",
                data=b"test",
                kind=AbyssObjectKind.TEXT,
            )

            assert abyss.exists(ref)

            # Non-existent object
            fake_ref = AbyssRef(execution_id="fake", object_id="fake")
            assert not abyss.exists(fake_ref)

    def test_file_abyss_list(self):
        """Test listing objects."""
        with tempfile.TemporaryDirectory() as tmpdir:
            abyss = FileAbyss(tmpdir)

            # Store multiple objects
            refs = []
            for i in range(3):
                ref = abyss.put(
                    execution_id="exec-123",
                    object_id=f"obj-{i}",
                    data=f"data-{i}".encode(),
                    kind=AbyssObjectKind.TEXT,
                )
                refs.append(ref)

            # List all
            all_refs = abyss.list()
            assert len(all_refs) == 3

            # List by execution_id
            exec_refs = abyss.list(execution_id="exec-123")
            assert len(exec_refs) == 3

    def test_file_abyss_delete(self):
        """Test deletion."""
        with tempfile.TemporaryDirectory() as tmpdir:
            abyss = FileAbyss(tmpdir)

            ref = abyss.put(
                execution_id="exec-123",
                object_id="obj-456",
                data=b"test",
                kind=AbyssObjectKind.TEXT,
            )

            assert abyss.exists(ref)
            abyss.delete(ref)
            assert not abyss.exists(ref)


@pytest.mark.slow
class TestExecutionIdentity:
    """Test execution identity generation and stability."""

    def test_execution_id_deterministic(self):
        """Test that execution_id is deterministic."""
        exec_id_1 = ExecutionIdentity.create(
            scena_id="scena-1",
            persona_id="persona-1",
            registry_hash="reg-hash-1",
            input_hash="input-hash-1",
        )

        exec_id_2 = ExecutionIdentity.create(
            scena_id="scena-1",
            persona_id="persona-1",
            registry_hash="reg-hash-1",
            input_hash="input-hash-1",
        )

        # Same inputs should produce same execution_id
        assert exec_id_1.execution_id == exec_id_2.execution_id

    def test_execution_id_run_id_unique(self):
        """Test that run_id is unique per execution."""
        exec_id_1 = ExecutionIdentity.create(
            scena_id="scena-1",
            persona_id="persona-1",
            registry_hash="reg-hash-1",
            input_hash="input-hash-1",
        )

        exec_id_2 = ExecutionIdentity.create(
            scena_id="scena-1",
            persona_id="persona-1",
            registry_hash="reg-hash-1",
            input_hash="input-hash-1",
        )

        # Same execution_id but different run_id
        assert exec_id_1.execution_id == exec_id_2.execution_id
        assert exec_id_1.run_id != exec_id_2.run_id

    def test_execution_id_replay_flag(self):
        """Test replay flag."""
        exec_id_normal = ExecutionIdentity.create(
            scena_id="scena-1",
            persona_id="persona-1",
            registry_hash="reg-hash-1",
            input_hash="input-hash-1",
            is_replay=False,
        )

        exec_id_replay = ExecutionIdentity.create(
            scena_id="scena-1",
            persona_id="persona-1",
            registry_hash="reg-hash-1",
            input_hash="input-hash-1",
            is_replay=True,
        )

        assert not exec_id_normal.is_replay
        assert exec_id_replay.is_replay
        assert exec_id_replay.play_id is not None

    def test_execution_identity_resolver(self):
        """Test ExecutionIdentityResolver."""
        resolver = ExecutionIdentityResolver()

        exec_id_1 = resolver.resolve(
            scena_id="scena-1",
            persona_id="persona-1",
            registry_hash="reg-hash-1",
            input_hash="input-hash-1",
        )

        # Same input should return same execution_id
        exec_id_2 = resolver.resolve(
            scena_id="scena-1",
            persona_id="persona-1",
            registry_hash="reg-hash-1",
            input_hash="input-hash-1",
        )

        assert exec_id_1.execution_id == exec_id_2.execution_id


@pytest.mark.slow
class TestHydrator:
    """Test hydration and lazy-loading."""

    def test_hydrator_without_abyss_ref(self):
        """Test hydration of envelope without Abyss ref."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            envelope_id="test-123",
            trace_hash="abc123",
            metadata={"key": "value"},
            payload={"result": "ok"},
        )

        hydrator = Hydrator()
        result = hydrator.hydrate(env, mode=HydrationMode.METADATA_ONLY)

        assert result.envelope == env
        assert not result.hydrated

    def test_hydrator_with_abyss(self):
        """Test hydration with Abyss."""
        with tempfile.TemporaryDirectory() as tmpdir:
            abyss = FileAbyss(tmpdir)

            # Store object
            ref = abyss.put(
                execution_id="exec-123",
                object_id="obj-456",
                data=b"large payload",
                kind=AbyssObjectKind.LARGE_PAYLOAD,
                metadata={"provenance": {"source": "runtime"}},
            )

            # Create envelope with Abyss ref
            env = NatosEnvelope.create(
                envelope_kind=NatosEnvelopeKind.RUNTIME,
                envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
                envelope_id="test-123",
                trace_hash="abc123",
                metadata={"key": "value"},
                payload={"result": "ok"},
                abyss_ref=ref.to_uri(),
            )

            hydrator = Hydrator(abyss)
            result = hydrator.hydrate(env, mode=HydrationMode.METADATA_ONLY)

            assert result.hydrated
            assert "abyss_metadata" in result.envelope.metadata


@pytest.mark.slow
class TestEnvelopeConverters:
    """Test envelope converters."""

    def test_convert_runtime_success(self):
        """Test converting to runtime.success."""
        env = EnvelopeConverters.runtime_success(
            execution_id="exec-123",
            payload={"result": "success"},
        )

        assert env.envelope_kind == NatosEnvelopeKind.RUNTIME
        assert env.envelope_type == NatosEnvelopeType.RUNTIME_SUCCESS
        assert env.metadata["execution_id"] == "exec-123"

    def test_convert_runtime_error(self):
        """Test converting to runtime.error."""
        env = EnvelopeConverters.runtime_error(
            execution_id="exec-123",
            error_type="ValueError",
            error_message="Invalid input",
        )

        assert env.envelope_kind == NatosEnvelopeKind.RUNTIME
        assert env.envelope_type == NatosEnvelopeType.RUNTIME_ERROR
        assert env.payload["error_message"] == "Invalid input"

    def test_convert_language_explain(self):
        """Test converting to language.explain."""
        env = EnvelopeConverters.language_explain(
            execution_id="exec-123",
            target="SkyBlue",
            explanation="A language concept",
        )

        assert env.envelope_kind == NatosEnvelopeKind.LANGUAGE
        assert env.envelope_type == NatosEnvelopeType.LANGUAGE_EXPLAIN
        assert env.payload["explanation"] == "A language concept"

    def test_convert_output_json(self):
        """Test converting to output.json."""
        output_data = {"name": "result", "value": 42}
        env = EnvelopeConverters.output_json(
            execution_id="exec-123",
            output_data=output_data,
        )

        assert env.envelope_kind == NatosEnvelopeKind.OUTPUT
        assert env.envelope_type == NatosEnvelopeType.OUTPUT_JSON
        assert env.payload == output_data

    def test_convert_output_text(self):
        """Test converting to output.text."""
        env = EnvelopeConverters.output_text(
            execution_id="exec-123",
            text="Hello, world!",
        )

        assert env.envelope_kind == NatosEnvelopeKind.OUTPUT
        assert env.envelope_type == NatosEnvelopeType.OUTPUT_TEXT
        assert env.payload["text"] == "Hello, world!"
