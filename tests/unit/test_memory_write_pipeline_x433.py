"""
Unit tests for X.4.3.3 — Memory Write Pipeline with Write Policies.

Covers all pipeline stages and policy modes using a controllable mock backend:
    - ALLOW_ALL policy: write proceeds unconditionally.
    - DENY_ALL policy: write always raises MemoryWritePolicyError.
    - CONDITIONAL policy - matching source: write proceeds.
    - CONDITIONAL policy - non-matching source: raises MemoryWritePolicyError.
    - CONDITIONAL policy - empty allowed_sources: write proceeds (no guard).
    - Backend capability check: supports_write=False raises MemoryWriteCapabilityError.
    - Backend capability check: supports_write missing entirely defaults to allowed.
    - Max entry size: entry within limit passes.
    - Max entry size: entry over limit raises MemoryWritePolicyError.
    - Max entry size = None: no limit enforced.
    - Stages run in order: DENY_ALL raises before capability check.
    - Stages run in order: capability check raises before size check.
    - backend.write() is called with the exact MemoryEntry.
    - Conformance check: non-conformant object raises MemoryBackendConformanceError.
    - MemoryWriteConfig defaults: policy=ALLOW_ALL, backend_name="default".
    - MemoryWriteConfig coerces list allowed_sources to tuple.
    - MemoryWriteConfig raises on empty backend_name.
    - MemoryWriteConfig raises on max_entry_size <= 0.
    - MemoryWritePipeline.config property returns the config.
    - Backend write errors propagate through the pipeline.
    - Public surface accessible via chorais.memory.
    - Error hierarchy: MemoryWritePolicyError inherits MemoryRegistryError.
    - Error hierarchy: MemoryWriteCapabilityError inherits MemoryRegistryError.
    - MemoryWritePolicy enum string values.
    - Repeated writes are allowed under ALLOW_ALL.
    - CONDITIONAL with single source: only matching entries pass.
    - Policy check uses entry.source (not metadata).
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from typing import Any, Mapping

from chorais.execution.registry_errors import MemoryRegistryError
from chorais.memory.backend import MemoryBackend, MemoryBackendConformanceError
from chorais.memory.models import EmbeddingVector, MemoryEntry, ScoredEntry
from chorais.memory.write_pipeline import (
    MemoryWriteCapabilityError,
    MemoryWriteConfig,
    MemoryWritePolicy,
    MemoryWritePipeline,
    MemoryWritePolicyError,
)


# ── Helpers ──────────────────────────────────────────────────────────────────


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


def _vec(*vals: float) -> EmbeddingVector:
    return EmbeddingVector(tuple(vals))


def _entry(
    eid: str = "e1",
    text: str = "sample memory text",
    source: str = "test_source",
) -> MemoryEntry:
    return MemoryEntry(id=eid, text=text, source=source, timestamp=_utc())


# ── Mock backend ──────────────────────────────────────────────────────────────


class _MockBackend:
    """Minimal MemoryBackend conformant mock."""

    def __init__(
        self,
        supports_write: bool | None = True,
        raise_on_write: bool = False,
    ) -> None:
        self.written: list[MemoryEntry] = []
        self._supports_write = supports_write
        self.raise_on_write = raise_on_write

    def embed(self, text: str) -> EmbeddingVector:
        return _vec(1.0)

    def retrieve(
        self,
        query: str,
        *,
        top_k: int = 10,
        filters: Mapping[str, Any] | None = None,
    ) -> list[MemoryEntry]:
        return []

    def score(
        self,
        query_embedding: EmbeddingVector,
        entries: list[MemoryEntry],
    ) -> list[ScoredEntry]:
        return []

    def write(self, entry: MemoryEntry) -> None:
        if self.raise_on_write:
            raise MemoryRegistryError("controlled write failure")
        self.written.append(entry)

    def capabilities(self) -> Mapping[str, Any]:
        caps: dict[str, Any] = {"model": "mock"}
        if self._supports_write is not None:
            caps["supports_write"] = self._supports_write
        return caps


class _NoWriteMethod:
    """Object missing write(), retrieve(), score(), etc. — not conformant."""

    def embed(self, text: str) -> EmbeddingVector:
        return _vec(1.0)

    def capabilities(self) -> Mapping[str, Any]:
        return {}


# ── Test: MemoryWritePolicy enum ─────────────────────────────────────────────


class TestMemoryWritePolicy(unittest.TestCase):
    def test_allow_all_value(self) -> None:
        self.assertEqual(MemoryWritePolicy.ALLOW_ALL, "allow_all")

    def test_deny_all_value(self) -> None:
        self.assertEqual(MemoryWritePolicy.DENY_ALL, "deny_all")

    def test_conditional_value(self) -> None:
        self.assertEqual(MemoryWritePolicy.CONDITIONAL, "conditional")

    def test_all_members_present(self) -> None:
        members = {p.value for p in MemoryWritePolicy}
        self.assertIn("allow_all", members)
        self.assertIn("deny_all", members)
        self.assertIn("conditional", members)


# ── Test: MemoryWriteConfig defaults and validation ───────────────────────────


class TestMemoryWriteConfig(unittest.TestCase):
    def test_defaults(self) -> None:
        cfg = MemoryWriteConfig()
        self.assertEqual(cfg.policy, MemoryWritePolicy.ALLOW_ALL)
        self.assertEqual(cfg.backend_name, "default")
        self.assertEqual(cfg.allowed_sources, ())
        self.assertIsNone(cfg.max_entry_size)

    def test_explicit_fields(self) -> None:
        cfg = MemoryWriteConfig(
            policy=MemoryWritePolicy.CONDITIONAL,
            backend_name="my_store",
            allowed_sources=("src_a", "src_b"),
            max_entry_size=512,
        )
        self.assertEqual(cfg.policy, MemoryWritePolicy.CONDITIONAL)
        self.assertEqual(cfg.backend_name, "my_store")
        self.assertEqual(cfg.allowed_sources, ("src_a", "src_b"))
        self.assertEqual(cfg.max_entry_size, 512)

    def test_coerces_list_sources_to_tuple(self) -> None:
        cfg = MemoryWriteConfig(allowed_sources=["src_a", "src_b"])  # type: ignore[arg-type]
        self.assertIsInstance(cfg.allowed_sources, tuple)
        self.assertEqual(cfg.allowed_sources, ("src_a", "src_b"))

    def test_raises_on_empty_backend_name(self) -> None:
        with self.assertRaises(MemoryWritePolicyError):
            MemoryWriteConfig(backend_name="")

    def test_raises_on_max_entry_size_zero(self) -> None:
        with self.assertRaises(MemoryWritePolicyError):
            MemoryWriteConfig(max_entry_size=0)

    def test_raises_on_max_entry_size_negative(self) -> None:
        with self.assertRaises(MemoryWritePolicyError):
            MemoryWriteConfig(max_entry_size=-1)

    def test_frozen(self) -> None:
        cfg = MemoryWriteConfig()
        with self.assertRaises(Exception):
            cfg.policy = MemoryWritePolicy.DENY_ALL  # type: ignore[misc]

    def test_invalid_policy_type_raises(self) -> None:
        with self.assertRaises(MemoryWritePolicyError):
            MemoryWriteConfig(policy="allow_all")  # type: ignore[arg-type]


# ── Test: MemoryWritePipeline construction ────────────────────────────────────


class TestMemoryWritePipelineConstruction(unittest.TestCase):
    def test_constructs_with_conformant_backend(self) -> None:
        backend = _MockBackend()
        pipeline = MemoryWritePipeline(backend=backend)
        self.assertIsInstance(pipeline, MemoryWritePipeline)

    def test_conformance_checked_at_construction(self) -> None:
        with self.assertRaises(MemoryBackendConformanceError):
            MemoryWritePipeline(backend=_NoWriteMethod())  # type: ignore[arg-type]

    def test_config_property_returns_config(self) -> None:
        cfg = MemoryWriteConfig(backend_name="my_store")
        backend = _MockBackend()
        pipeline = MemoryWritePipeline(backend=backend, config=cfg)
        self.assertIs(pipeline.config, cfg)

    def test_default_config_used_when_none(self) -> None:
        backend = _MockBackend()
        pipeline = MemoryWritePipeline(backend=backend)
        self.assertEqual(pipeline.config.policy, MemoryWritePolicy.ALLOW_ALL)


# ── Test: ALLOW_ALL policy ────────────────────────────────────────────────────


class TestAllowAllPolicy(unittest.TestCase):
    def _make_pipeline(self) -> tuple[MemoryWritePipeline, _MockBackend]:
        backend = _MockBackend()
        pipeline = MemoryWritePipeline(
            backend=backend,
            config=MemoryWriteConfig(policy=MemoryWritePolicy.ALLOW_ALL),
        )
        return pipeline, backend

    def test_write_proceeds(self) -> None:
        pipeline, backend = self._make_pipeline()
        entry = _entry()
        pipeline.write(entry)
        self.assertEqual(backend.written, [entry])

    def test_write_with_any_source(self) -> None:
        pipeline, backend = self._make_pipeline()
        entry = _entry(source="anything_at_all")
        pipeline.write(entry)
        self.assertEqual(len(backend.written), 1)

    def test_repeated_writes_allowed(self) -> None:
        pipeline, backend = self._make_pipeline()
        e1 = _entry("e1")
        e2 = _entry("e2")
        pipeline.write(e1)
        pipeline.write(e2)
        self.assertEqual(backend.written, [e1, e2])

    def test_backend_write_receives_exact_entry(self) -> None:
        pipeline, backend = self._make_pipeline()
        entry = _entry("exact_id", text="exact text", source="exact_src")
        pipeline.write(entry)
        self.assertIs(backend.written[0], entry)


# ── Test: DENY_ALL policy ─────────────────────────────────────────────────────


class TestDenyAllPolicy(unittest.TestCase):
    def _make_pipeline(self) -> tuple[MemoryWritePipeline, _MockBackend]:
        backend = _MockBackend()
        pipeline = MemoryWritePipeline(
            backend=backend,
            config=MemoryWriteConfig(policy=MemoryWritePolicy.DENY_ALL),
        )
        return pipeline, backend

    def test_raises_write_policy_error(self) -> None:
        pipeline, _ = self._make_pipeline()
        with self.assertRaises(MemoryWritePolicyError):
            pipeline.write(_entry())

    def test_backend_write_never_called(self) -> None:
        pipeline, backend = self._make_pipeline()
        with self.assertRaises(MemoryWritePolicyError):
            pipeline.write(_entry())
        self.assertEqual(backend.written, [])

    def test_error_message_mentions_deny_all(self) -> None:
        pipeline, _ = self._make_pipeline()
        with self.assertRaises(MemoryWritePolicyError) as ctx:
            pipeline.write(_entry())
        self.assertIn("DENY_ALL", str(ctx.exception))


# ── Test: CONDITIONAL policy ──────────────────────────────────────────────────


class TestConditionalPolicy(unittest.TestCase):
    def _make_pipeline(
        self, allowed: tuple[str, ...]
    ) -> tuple[MemoryWritePipeline, _MockBackend]:
        backend = _MockBackend()
        pipeline = MemoryWritePipeline(
            backend=backend,
            config=MemoryWriteConfig(
                policy=MemoryWritePolicy.CONDITIONAL,
                allowed_sources=allowed,
            ),
        )
        return pipeline, backend

    def test_matching_source_passes(self) -> None:
        pipeline, backend = self._make_pipeline(("trusted",))
        entry = _entry(source="trusted")
        pipeline.write(entry)
        self.assertEqual(backend.written, [entry])

    def test_non_matching_source_raises(self) -> None:
        pipeline, _ = self._make_pipeline(("trusted",))
        with self.assertRaises(MemoryWritePolicyError):
            pipeline.write(_entry(source="untrusted"))

    def test_error_message_mentions_source(self) -> None:
        pipeline, _ = self._make_pipeline(("trusted",))
        with self.assertRaises(MemoryWritePolicyError) as ctx:
            pipeline.write(_entry(source="badguy"))
        self.assertIn("badguy", str(ctx.exception))

    def test_empty_allowed_sources_passes_all(self) -> None:
        """Empty allowed_sources tuple means no source restriction."""
        pipeline, backend = self._make_pipeline(())
        entry = _entry(source="anything")
        pipeline.write(entry)
        self.assertEqual(backend.written, [entry])

    def test_multiple_allowed_sources(self) -> None:
        pipeline, backend = self._make_pipeline(("src_a", "src_b"))
        pipeline.write(_entry("e1", source="src_a"))
        pipeline.write(_entry("e2", source="src_b"))
        self.assertEqual(len(backend.written), 2)

    def test_only_matching_passes_multiple_sources(self) -> None:
        pipeline, backend = self._make_pipeline(("src_a", "src_b"))
        with self.assertRaises(MemoryWritePolicyError):
            pipeline.write(_entry(source="src_c"))
        self.assertEqual(backend.written, [])


# ── Test: Backend capability check ───────────────────────────────────────────


class TestCapabilityCheck(unittest.TestCase):
    def test_supports_write_false_raises(self) -> None:
        backend = _MockBackend(supports_write=False)
        pipeline = MemoryWritePipeline(backend=backend)
        with self.assertRaises(MemoryWriteCapabilityError):
            pipeline.write(_entry())

    def test_supports_write_true_passes(self) -> None:
        backend = _MockBackend(supports_write=True)
        pipeline = MemoryWritePipeline(backend=backend)
        pipeline.write(_entry())
        self.assertEqual(len(backend.written), 1)

    def test_supports_write_absent_defaults_allowed(self) -> None:
        """Missing supports_write key means write is allowed."""
        backend = _MockBackend(supports_write=None)
        pipeline = MemoryWritePipeline(backend=backend)
        pipeline.write(_entry())
        self.assertEqual(len(backend.written), 1)

    def test_capability_error_is_memory_registry_error(self) -> None:
        backend = _MockBackend(supports_write=False)
        pipeline = MemoryWritePipeline(backend=backend)
        with self.assertRaises(MemoryRegistryError):
            pipeline.write(_entry())

    def test_backend_write_not_called_on_capability_error(self) -> None:
        backend = _MockBackend(supports_write=False)
        pipeline = MemoryWritePipeline(backend=backend)
        with self.assertRaises(MemoryWriteCapabilityError):
            pipeline.write(_entry())
        self.assertEqual(backend.written, [])


# ── Test: Max entry size ──────────────────────────────────────────────────────


class TestMaxEntrySize(unittest.TestCase):
    def test_entry_within_limit_passes(self) -> None:
        backend = _MockBackend()
        cfg = MemoryWriteConfig(max_entry_size=100)
        pipeline = MemoryWritePipeline(backend=backend, config=cfg)
        entry = _entry(text="short")
        pipeline.write(entry)
        self.assertEqual(len(backend.written), 1)

    def test_entry_exactly_at_limit_passes(self) -> None:
        backend = _MockBackend()
        text = "x" * 50
        cfg = MemoryWriteConfig(max_entry_size=50)
        pipeline = MemoryWritePipeline(backend=backend, config=cfg)
        pipeline.write(_entry(text=text))
        self.assertEqual(len(backend.written), 1)

    def test_entry_over_limit_raises(self) -> None:
        backend = _MockBackend()
        text = "x" * 101
        cfg = MemoryWriteConfig(max_entry_size=100)
        pipeline = MemoryWritePipeline(backend=backend, config=cfg)
        with self.assertRaises(MemoryWritePolicyError):
            pipeline.write(_entry(text=text))

    def test_no_size_limit_when_none(self) -> None:
        backend = _MockBackend()
        cfg = MemoryWriteConfig(max_entry_size=None)
        pipeline = MemoryWritePipeline(backend=backend, config=cfg)
        pipeline.write(_entry(text="x" * 1_000_000))
        self.assertEqual(len(backend.written), 1)

    def test_size_error_is_write_policy_error(self) -> None:
        backend = _MockBackend()
        cfg = MemoryWriteConfig(max_entry_size=1)
        pipeline = MemoryWritePipeline(backend=backend, config=cfg)
        with self.assertRaises(MemoryWritePolicyError):
            pipeline.write(_entry(text="toolong"))

    def test_backend_write_not_called_on_size_error(self) -> None:
        backend = _MockBackend()
        cfg = MemoryWriteConfig(max_entry_size=1)
        pipeline = MemoryWritePipeline(backend=backend, config=cfg)
        with self.assertRaises(MemoryWritePolicyError):
            pipeline.write(_entry(text="toolong"))
        self.assertEqual(backend.written, [])


# ── Test: Stage ordering ──────────────────────────────────────────────────────


class TestStageOrdering(unittest.TestCase):
    def test_deny_all_raises_before_capability_check(self) -> None:
        """DENY_ALL should fire before the capability check stage."""
        # If capability were checked first for a deny backend, we'd get
        # MemoryWriteCapabilityError.  DENY_ALL must win.
        backend = _MockBackend(supports_write=False)
        pipeline = MemoryWritePipeline(
            backend=backend,
            config=MemoryWriteConfig(policy=MemoryWritePolicy.DENY_ALL),
        )
        with self.assertRaises(MemoryWritePolicyError):
            pipeline.write(_entry())

    def test_capability_raises_before_size_check(self) -> None:
        """Capability check must fire before the size check stage."""
        # Entry text = 0 would fail size check if limit was 1 and order were
        # reversed.  Here we ensure capability fires first.
        backend = _MockBackend(supports_write=False)
        cfg = MemoryWriteConfig(max_entry_size=1)
        pipeline = MemoryWritePipeline(backend=backend, config=cfg)
        with self.assertRaises(MemoryWriteCapabilityError):
            pipeline.write(_entry(text="toolong"))


# ── Test: Backend write error propagation ─────────────────────────────────────


class TestBackendWriteErrorPropagation(unittest.TestCase):
    def test_backend_error_propagates(self) -> None:
        backend = _MockBackend(raise_on_write=True)
        pipeline = MemoryWritePipeline(backend=backend)
        with self.assertRaises(MemoryRegistryError):
            pipeline.write(_entry())


# ── Test: Error hierarchy ─────────────────────────────────────────────────────


class TestErrorHierarchy(unittest.TestCase):
    def test_write_policy_error_is_memory_registry_error(self) -> None:
        self.assertTrue(issubclass(MemoryWritePolicyError, MemoryRegistryError))

    def test_write_capability_error_is_memory_registry_error(self) -> None:
        self.assertTrue(issubclass(MemoryWriteCapabilityError, MemoryRegistryError))

    def test_write_policy_error_instantiates(self) -> None:
        err = MemoryWritePolicyError("test message")
        self.assertIn("test message", str(err))

    def test_write_capability_error_instantiates(self) -> None:
        err = MemoryWriteCapabilityError("test message")
        self.assertIn("test message", str(err))


# ── Test: Public surface ──────────────────────────────────────────────────────


class TestPublicSurface(unittest.TestCase):
    def test_all_public_names_importable_from_chorais_memory(self) -> None:
        import chorais.memory as m

        for name in (
            "MemoryWriteCapabilityError",
            "MemoryWriteConfig",
            "MemoryWritePolicy",
            "MemoryWritePipeline",
            "MemoryWritePolicyError",
        ):
            self.assertTrue(hasattr(m, name), f"chorais.memory missing {name!r}")

    def test_write_pipeline_importable_from_module(self) -> None:
        from chorais.memory.write_pipeline import MemoryWritePipeline  # noqa: F401


if __name__ == "__main__":
    unittest.main()
