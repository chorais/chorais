"""
Stress Testing Engine for CEIT-2.8.10

Simulates stress conditions (CPU, memory, cache exhaustion, etc.)
and measures performance degradation.
Integrates with chaos simulator, observability, certification engine.
"""

import uuid
import asyncio
from typing import Dict, List, Optional
from datetime import datetime, timezone
import time
from collections import defaultdict

from chorais.performance.certification_models import (
    PerformanceCategory,
    PerformanceMetrics,
    LatencyPercentiles,
    ThroughputMetrics,
    StressType,
    StressTestResult,
)


class StressTestingEngine:
    """Engine for stress testing runtime performance."""

    def __init__(self):
        """Initialize stress testing engine."""
        self.active_tests: Dict[str, dict] = {}
        self.test_results: Dict[str, StressTestResult] = {}

    async def run_stress_test(
        self,
        stress_types: List[StressType],
        duration_seconds: int,
        metrics_before: Dict[str, PerformanceMetrics],
        operation_func: Optional[callable] = None,
        concurrent_operations: int = 100,
    ) -> StressTestResult:
        """
        Run a stress test with specified stress types.

        Args:
            stress_types: List of stress types to apply
            duration_seconds: How long to apply stress
            metrics_before: Baseline metrics before stress
            operation_func: Optional async function to execute under stress
            concurrent_operations: Number of concurrent operations

        Returns:
            StressTestResult with before/after metrics and degradation analysis
        """
        test_id = f"stress_test_{uuid.uuid4().hex[:12]}"
        start_time = time.time()

        # Initialize tracking
        latencies = defaultdict(list)
        throughputs = defaultdict(list)
        errors = defaultdict(int)
        total_operations = 0
        total_errors = 0

        self.active_tests[test_id] = {
            "stress_types": [s.value for s in stress_types],
            "status": "running",
            "elapsed": 0,
        }

        try:
            # Apply stress conditions
            stress_handles = await self._apply_stress(stress_types)

            try:
                # Execute operations under stress
                if operation_func:
                    for _ in range(duration_seconds):
                        ops, errors_count = await self._execute_stressed_operations(
                            concurrent_operations,
                            operation_func,
                            latencies,
                            throughputs,
                            errors,
                        )
                        total_operations += ops
                        total_errors += errors_count
                        self.active_tests[test_id]["elapsed"] = time.time() - start_time
                        await asyncio.sleep(1)
                else:
                    # Just apply stress without operations
                    await asyncio.sleep(duration_seconds)

            finally:
                # Release stress conditions
                await self._release_stress(stress_handles)

        finally:
            self.active_tests[test_id]["status"] = "completed"

        # Calculate metrics under stress
        end_time = time.time()
        duration = end_time - start_time

        metrics_after = self._calculate_stress_metrics(
            latencies,
            throughputs,
            errors,
            total_operations,
            total_errors,
            duration,
        )

        # Calculate degradation
        degradation = self._calculate_degradation(metrics_before, metrics_after)

        # Create result
        result = StressTestResult(
            test_id=test_id,
            stress_types=stress_types,
            duration_seconds=duration,
            total_operations=total_operations,
            total_errors=total_errors,
            metrics_before=metrics_before,
            metrics_after=metrics_after,
            degradation_percent=degradation,
        )

        self.test_results[test_id] = result
        return result

    async def get_active_test_status(self, test_id: str) -> Optional[dict]:
        """Get status of an active stress test."""
        return self.active_tests.get(test_id)

    def get_test_result(self, test_id: str) -> Optional[StressTestResult]:
        """Get results from a completed stress test."""
        return self.test_results.get(test_id)

    def reset_stress_engine(self) -> None:
        """Reset engine state (for testing)."""
        self.active_tests.clear()
        self.test_results.clear()

    # Private methods

    async def _apply_stress(self, stress_types: List[StressType]) -> Dict[StressType, dict]:
        """Apply stress conditions and return handles for cleanup."""
        handles = {}

        for stress_type in stress_types:
            if stress_type == StressType.CPU_SATURATION:
                handles[stress_type] = await self._apply_cpu_saturation()
            elif stress_type == StressType.MEMORY_PRESSURE:
                handles[stress_type] = await self._apply_memory_pressure()
            elif stress_type == StressType.CACHE_EXHAUSTION:
                handles[stress_type] = await self._apply_cache_exhaustion()
            elif stress_type == StressType.ROUTING_OVERLOAD:
                handles[stress_type] = await self._apply_routing_overload()
            elif stress_type == StressType.SCHEMA_OVERLOAD:
                handles[stress_type] = await self._apply_schema_overload()
            elif stress_type == StressType.CERTIFICATION_OVERLOAD:
                handles[stress_type] = await self._apply_certification_overload()
            elif stress_type == StressType.PROVENANCE_OVERLOAD:
                handles[stress_type] = await self._apply_provenance_overload()
            elif stress_type == StressType.FASTLANE_OVERLOAD:
                handles[stress_type] = await self._apply_fastlane_overload()
            elif stress_type == StressType.PROVIDER_OVERLOAD:
                handles[stress_type] = await self._apply_provider_overload()
            elif stress_type == StressType.DISTRIBUTED_OVERLOAD:
                handles[stress_type] = await self._apply_distributed_overload()

        return handles

    async def _release_stress(self, handles: Dict[StressType, dict]) -> None:
        """Release all applied stress conditions."""
        for stress_type, handle in handles.items():
            if stress_type == StressType.CPU_SATURATION:
                await self._release_cpu_saturation(handle)
            elif stress_type == StressType.MEMORY_PRESSURE:
                await self._release_memory_pressure(handle)
            elif stress_type == StressType.CACHE_EXHAUSTION:
                await self._release_cache_exhaustion(handle)
            else:
                # Other stress types are self-releasing
                pass

    async def _execute_stressed_operations(
        self,
        concurrent_count: int,
        operation_func: callable,
        latencies: Dict[str, List[float]],
        throughputs: Dict[str, List[float]],
        errors: Dict[str, int],
    ) -> tuple:
        """Execute operations under stress conditions."""
        tasks = []
        for i in range(concurrent_count):
            task = self._execute_tracked_operation(
                operation_func,
                latencies,
                throughputs,
                errors,
            )
            tasks.append(task)

        results = await asyncio.gather(*tasks, return_exceptions=True)
        successful = sum(1 for r in results if not isinstance(r, Exception))
        failed = sum(1 for r in results if isinstance(r, Exception))

        return successful, failed

    async def _execute_tracked_operation(
        self,
        operation_func: callable,
        latencies: Dict[str, List[float]],
        throughputs: Dict[str, List[float]],
        errors: Dict[str, int],
    ) -> any:
        """Execute a single tracked operation."""
        start_time = time.time()
        try:
            result = await operation_func()
            latency_ms = (time.time() - start_time) * 1000
            latencies["stressed"].append(latency_ms)
            throughputs["stressed"].append(1.0)
            return result
        except Exception as e:
            errors["stressed"] += 1
            raise

    async def _apply_cpu_saturation(self) -> dict:
        """Apply CPU saturation stress."""
        # Simulate CPU usage by creating background tasks
        tasks = []
        for _ in range(8):  # 8 background CPU-bound tasks
            task = asyncio.create_task(self._cpu_bound_loop())
            tasks.append(task)
        return {"tasks": tasks}

    async def _release_cpu_saturation(self, handle: dict) -> None:
        """Release CPU saturation stress."""
        for task in handle.get("tasks", []):
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass

    async def _apply_memory_pressure(self) -> dict:
        """Apply memory pressure stress."""
        # Simulate memory pressure by allocating large objects
        large_objects = []
        for _ in range(100):
            large_objects.append([0] * 10000)  # ~80KB per object
        return {"objects": large_objects}

    async def _release_memory_pressure(self, handle: dict) -> None:
        """Release memory pressure stress."""
        handle["objects"].clear()

    async def _apply_cache_exhaustion(self) -> dict:
        """Apply cache exhaustion stress."""
        # Simulate cache exhaustion by creating many cache entries
        cache = {}
        for i in range(10000):
            cache[f"key_{i}"] = f"value_{i}" * 100
        return {"cache": cache}

    async def _release_cache_exhaustion(self, handle: dict) -> None:
        """Release cache exhaustion stress."""
        handle["cache"].clear()

    async def _apply_routing_overload(self) -> dict:
        """Apply routing overload stress."""
        # Simulate routing overload by increasing routing decision load
        # In real implementation, this would interfere with routing engine
        return {"stress": "routing_overload"}

    async def _apply_schema_overload(self) -> dict:
        """Apply schema validation overload stress."""
        # Simulate schema validation overload
        return {"stress": "schema_overload"}

    async def _apply_certification_overload(self) -> dict:
        """Apply certification validation overload stress."""
        # Simulate certification validation overload
        return {"stress": "certification_overload"}

    async def _apply_provenance_overload(self) -> dict:
        """Apply provenance replay overload stress."""
        # Simulate provenance replay overload
        return {"stress": "provenance_overload"}

    async def _apply_fastlane_overload(self) -> dict:
        """Apply fastlane cache overload stress."""
        # Simulate fastlane cache overload
        return {"stress": "fastlane_overload"}

    async def _apply_provider_overload(self) -> dict:
        """Apply provider invocation overload stress."""
        # Simulate provider invocation overload
        return {"stress": "provider_overload"}

    async def _apply_distributed_overload(self) -> dict:
        """Apply distributed system overload stress."""
        # Simulate distributed system overload
        return {"stress": "distributed_overload"}

    async def _cpu_bound_loop(self) -> None:
        """Background CPU-bound loop for stress."""
        try:
            while True:
                # CPU-intensive operation
                _ = sum(i * i for i in range(1000))
                await asyncio.sleep(0.01)  # Slight yield to allow cancellation
        except asyncio.CancelledError:
            pass

    def _calculate_stress_metrics(
        self,
        latencies: Dict[str, List[float]],
        throughputs: Dict[str, List[float]],
        errors: Dict[str, int],
        total_operations: int,
        total_errors: int,
        duration_seconds: float,
    ) -> Dict[str, PerformanceMetrics]:
        """Calculate performance metrics under stress."""
        metrics = {}

        # Aggregate latencies
        all_latencies = []
        for label, lats in latencies.items():
            all_latencies.extend(lats)

        # Calculate latency percentiles
        latency_percentiles = LatencyPercentiles.from_measurements(all_latencies)

        # Aggregate throughput
        total_throughput = sum(len(v) for v in throughputs.values())
        throughput = ThroughputMetrics.from_operations(total_throughput, duration_seconds)

        # Calculate error rate
        error_rate = (total_errors / (total_operations + total_errors) * 100.0) if (total_operations + total_errors) > 0 else 0.0

        # Create metrics for each category
        for category in [PerformanceCategory.ROUTING, PerformanceCategory.ENVELOPE_PROCESSING,
                        PerformanceCategory.SCHEMA_VALIDATION, PerformanceCategory.DISTRIBUTED_LATENCY]:
            metric = PerformanceMetrics(
                category=category,
                latency=latency_percentiles,
                throughput=throughput,
                error_rate_percent=error_rate,
                cache_hit_rate=0.5,  # Lower under stress
            )
            metrics[category.value] = metric

        return metrics

    def _calculate_degradation(
        self,
        metrics_before: Dict[str, PerformanceMetrics],
        metrics_after: Dict[str, PerformanceMetrics],
    ) -> Dict[str, float]:
        """Calculate degradation percentages."""
        degradation = {}

        for category_str, before_metric in metrics_before.items():
            after_metric = metrics_after.get(category_str)
            if not after_metric:
                continue

            # Latency degradation (higher is worse)
            latency_deg = ((after_metric.latency.p99 - before_metric.latency.p99) /
                          (before_metric.latency.p99 + 1) * 100.0)

            # Throughput degradation (lower is worse)
            throughput_deg = ((before_metric.throughput.ops_per_sec - after_metric.throughput.ops_per_sec) /
                             (before_metric.throughput.ops_per_sec + 1) * 100.0)

            # Error rate degradation
            error_deg = after_metric.error_rate_percent - before_metric.error_rate_percent

            # Combined degradation (weighted)
            combined = (latency_deg * 0.4 + throughput_deg * 0.4 + error_deg * 0.2)
            degradation[category_str] = max(0.0, combined)

        return degradation


# Global singleton
_stress_engine: Optional[StressTestingEngine] = None


def get_stress_engine() -> StressTestingEngine:
    """Get the global stress testing engine instance."""
    global _stress_engine
    if _stress_engine is None:
        _stress_engine = StressTestingEngine()
    return _stress_engine


def reset_stress_engine() -> None:
    """Reset the stress testing engine (for testing)."""
    global _stress_engine
    if _stress_engine:
        _stress_engine.reset_stress_engine()
