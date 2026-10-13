from __future__ import annotations

import unittest

from chorais.execution.discovery import RuntimeRegistryHubBuilder
from chorais.execution.factory import ExecutionEngineFactory
from chorais.runtime.surface_fence import UnsupportedRuntimeSurfaceError


class TestRuntimeSurfaceFencingXM4(unittest.TestCase):
    def test_factory_async_mode_is_structurally_fenced(self) -> None:
        with self.assertRaises(UnsupportedRuntimeSurfaceError) as ctx:
            ExecutionEngineFactory.create(mode="async")

        self.assertEqual(ctx.exception.code, "runtime.execution.unsupported_mode")
        self.assertEqual(ctx.exception.surface, "ExecutionEngineFactory")
        self.assertEqual(ctx.exception.details["requested_mode"], "async")

    def test_factory_distributed_mode_is_structurally_fenced(self) -> None:
        with self.assertRaises(UnsupportedRuntimeSurfaceError) as ctx:
            ExecutionEngineFactory.create(mode="distributed")

        self.assertEqual(ctx.exception.code, "runtime.execution.unsupported_mode")
        self.assertEqual(ctx.exception.surface, "ExecutionEngineFactory")
        self.assertEqual(ctx.exception.details["requested_mode"], "distributed")

    # Batch P P1 (C1 unfencing act, P-S1/A3.1): the ChorusExecutor surface
    # fence was removed under its own recorded authority confirmation; the
    # unfenced surface is pinned by tests/test_hitl_3_batch_p_p1_unfencing_act.py.
    # The remaining runtime-surface fences below are intact and untouched.

    def test_distributed_scena_manifest_ingestion_is_structurally_fenced(self) -> None:
        builder = RuntimeRegistryHubBuilder()

        with self.assertRaises(UnsupportedRuntimeSurfaceError) as ctx:
            builder.with_distributed_scena_manifest({}, node_id="node-1")

        self.assertEqual(ctx.exception.surface, "RuntimeRegistryHubBuilder")
        self.assertEqual(ctx.exception.code, "runtime.discovery.unsupported_mode")
        self.assertEqual(ctx.exception.details["node_id"], "node-1")
