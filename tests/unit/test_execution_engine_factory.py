"""Unit tests for Ticket 6.15: ExecutionEngineFactory."""

from __future__ import annotations

import unittest

from chorais.execution.factory import ExecutionEngineFactory
from chorais.execution.mock_engine import MockExecutionEngine, MockProviderRegistry
from chorais.execution.registry import ProviderRegistry
from chorais.execution.sync_engine import SyncExecutionEngine


class _MinimalRegistry(ProviderRegistry):
    def get_backend(self, provider: str):
        raise NotImplementedError()

    def get_persona_payload(self, name: str, version: str) -> dict:
        return {}

    def get_cluster_payload(self, name: str, version: str) -> dict:
        return {}


class TestExecutionEngineFactory(unittest.TestCase):
    def test_create_sync_requires_registry(self):
        with self.assertRaises(ValueError):
            ExecutionEngineFactory.create(mode="sync")

    def test_create_sync_returns_sync_engine(self):
        engine = ExecutionEngineFactory.create(mode="sync", registry=_MinimalRegistry())
        self.assertIsInstance(engine, SyncExecutionEngine)

    def test_create_mock_without_registry(self):
        engine = ExecutionEngineFactory.create(mode="mock")
        self.assertIsInstance(engine, MockExecutionEngine)

    def test_create_mock_with_mock_registry(self):
        registry = MockProviderRegistry()
        engine = ExecutionEngineFactory.create(mode="mock", registry=registry)
        self.assertIsInstance(engine, MockExecutionEngine)
        self.assertIs(engine.mock_registry, registry)

    def test_create_mock_with_non_mock_registry_raises(self):
        with self.assertRaises(TypeError):
            ExecutionEngineFactory.create(mode="mock", registry=_MinimalRegistry())

    def test_create_async_not_implemented(self):
        with self.assertRaises(NotImplementedError):
            ExecutionEngineFactory.create(mode="async")

    def test_create_distributed_not_implemented(self):
        with self.assertRaises(NotImplementedError):
            ExecutionEngineFactory.create(mode="distributed")

    def test_create_unknown_mode_raises(self):
        with self.assertRaises(ValueError):
            ExecutionEngineFactory.create(mode="debug")


if __name__ == "__main__":
    unittest.main()
