from __future__ import annotations

import unittest

from chorais.execution.discovery import RuntimeRegistryHubBuilder
from chorais.execution.factory import ExecutionEngineFactory
from chorais.runtime.chorus_executor import ChorusExecutor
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

    def test_chorus_executor_execute_is_structurally_fenced(self) -> None:
        with self.assertRaises(UnsupportedRuntimeSurfaceError) as ctx:
            ChorusExecutor().execute()

        self.assertEqual(ctx.exception.surface, "ChorusExecutor")
        self.assertEqual(ctx.exception.code, "runtime.surface.unsupported")

    def test_distributed_scena_manifest_ingestion_is_structurally_fenced(self) -> None:
        builder = RuntimeRegistryHubBuilder()

        with self.assertRaises(UnsupportedRuntimeSurfaceError) as ctx:
            builder.with_distributed_scena_manifest({}, node_id="node-1")

        self.assertEqual(ctx.exception.surface, "RuntimeRegistryHubBuilder")
        self.assertEqual(ctx.exception.code, "runtime.discovery.unsupported_mode")
        self.assertEqual(ctx.exception.details["node_id"], "node-1")
