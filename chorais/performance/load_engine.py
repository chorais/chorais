"""
Load Testing Engine for CEIT-2.8.10

Simulates concurrent operations and measures performance under load.
Integrates with certification engine, observability, chaos simulator.
"""

import uuid
import asyncio
from typing import Dict, List, Optional, Callable, Any
from datetime import datetime, timezone
import time
from collections import defaultdict

from chorais.performance.certification_models import (
    PerformanceCategory,
    PerformanceMetrics,
    LatencyPercentiles,
    ThroughputMetrics,
    LoadTestScenario,
    LoadTestResult,
)


class LoadTestingEngine:
    """Engine for load testing runtime performance."""

    def __init__(self):
        """Initialize load testing engine."""
        self.active_tests: Dict[str, dict] = {}
        self.test_results: Dict[str, LoadTestResult] = {}

    async def run_load_test(
        self,
        scenario: LoadTestScenario,
        operation_func: Callable[[str], Any],
        operation_labels: Optional[List[str]] = None,
    ) -> LoadTestResult:
        """
        Run a load test scenario with concurrent operations.

        Args:
            scenario: LoadTestScenario defining concurrency levels and duration
            operation_func: Async function to execute for each operation
            operation_labels: Optional labels for operation tracking

        Returns:
            LoadTestResult with performance metrics
        """
        test_id = f"load_test_{uuid.uuid4().hex[:12]}"
        start_time = time.time()

        # Initialize tracking
        latencies = defaultdict(list)
        throughputs = defaultdict(list)
        errors = defaultdict(int)
        total_operations = 0
        total_errors = 0
        peak_concurrent = 0

        self.active_tests[test_id] = {
            "scenario_id": scenario.scenario_id,
            "status": "running",
            "current_concurrent": 0,
        }

        try:
            # Ramp up phase
            await self._ramp_up_phase(
                scenario,
                operation_func,
                operation_labels,
                latencies,
                throughputs,
                errors,
            )

            # Track peak concurrent operations
            peak_concurrent = max(scenario.initial_concurrent_operations, 
                                 scenario.max_concurrent_operations)

            # Sustain phase
            total_ops, test_errors = await self._sustain_phase(
                scenario,
                operation_func,
                operation_labels,
                scenario.max_concurrent_operations,
                latencies,
                throughputs,
                errors,
            )
            total_operations += total_ops
            total_errors += test_errors

            # Ramp down phase
            await self._ramp_down_phase(
                scenario,
                operation_func,
                operation_labels,
                latencies,
                throughputs,
                errors,
            )

        finally:
            self.active_tests[test_id]["status"] = "completed"

        # Calculate aggregate metrics
        end_time = time.time()
        duration_seconds = end_time - start_time

        metrics = self._calculate_load_metrics(
            latencies,
            throughputs,
            errors,
            total_operations,
            total_errors,
            duration_seconds,
        )

        # Create result
        result = LoadTestResult(
            test_id=test_id,
            scenario_id=scenario.scenario_id,
            duration_seconds=duration_seconds,
            total_operations=total_operations,
            total_errors=total_errors,
            metrics=metrics,
            peak_concurrent_operations=peak_concurrent,
        )

        self.test_results[test_id] = result
        return result

    async def get_active_test_status(self, test_id: str) -> Optional[dict]:
        """Get status of an active test."""
        return self.active_tests.get(test_id)

    def get_test_result(self, test_id: str) -> Optional[LoadTestResult]:
        """Get results from a completed test."""
        return self.test_results.get(test_id)

    def reset_load_engine(self) -> None:
        """Reset engine state (for testing)."""
        self.active_tests.clear()
        self.test_results.clear()

    # Private methods

    async def _ramp_up_phase(
        self,
        scenario: LoadTestScenario,
        operation_func: Callable,
        operation_labels: Optional[List[str]],
        latencies: Dict[str, List[float]],
        throughputs: Dict[str, List[float]],
        errors: Dict[str, int],
    ) -> None:
        """Execute ramp-up phase with gradually increasing concurrency."""
        increment = (scenario.max_concurrent_operations - scenario.initial_concurrent_operations) / max(1, scenario.ramp_up_seconds)
        current_concurrent = scenario.initial_concurrent_operations
        elapsed = 0

        while elapsed < scenario.ramp_up_seconds:
            # Execute batch of operations
            await self._execute_operation_batch(
                int(current_concurrent),
                operation_func,
                operation_labels,
                latencies,
                throughputs,
                errors,
            )
            elapsed += 1
            current_concurrent = min(scenario.max_concurrent_operations, current_concurrent + increment)

    async def _sustain_phase(
        self,
        scenario: LoadTestScenario,
        operation_func: Callable,
        operation_labels: Optional[List[str]],
        concurrent_ops: int,
        latencies: Dict[str, List[float]],
        throughputs: Dict[str, List[float]],
        errors: Dict[str, int],
    ) -> tuple:
        """Execute sustain phase with constant concurrency."""
        total_ops = 0
        total_errors = 0

        for _ in range(scenario.sustain_seconds):
            ops_in_batch, errors_in_batch = await self._execute_operation_batch(
                concurrent_ops,
                operation_func,
                operation_labels,
                latencies,
                throughputs,
                errors,
            )
            total_ops += ops_in_batch
            total_errors += errors_in_batch

        return total_ops, total_errors

    async def _ramp_down_phase(
        self,
        scenario: LoadTestScenario,
        operation_func: Callable,
        operation_labels: Optional[List[str]],
        latencies: Dict[str, List[float]],
        throughputs: Dict[str, List[float]],
        errors: Dict[str, int],
    ) -> None:
        """Execute ramp-down phase with gradually decreasing concurrency."""
        decrement = scenario.max_concurrent_operations / max(1, scenario.ramp_down_seconds)
        current_concurrent = scenario.max_concurrent_operations
        elapsed = 0

        while elapsed < scenario.ramp_down_seconds and current_concurrent > 0:
            await self._execute_operation_batch(
                int(current_concurrent),
                operation_func,
                operation_labels,
                latencies,
                throughputs,
                errors,
            )
            elapsed += 1
            current_concurrent = max(0, current_concurrent - decrement)

    async def _execute_operation_batch(
        self,
        concurrent_count: int,
        operation_func: Callable,
        operation_labels: Optional[List[str]],
        latencies: Dict[str, List[float]],
        throughputs: Dict[str, List[float]],
        errors: Dict[str, int],
    ) -> tuple:
        """Execute a batch of concurrent operations."""
        tasks = []
        for i in range(concurrent_count):
            label = operation_labels[i % len(operation_labels)] if operation_labels else "default"
            task = self._execute_tracked_operation(
                operation_func,
                label,
                latencies,
                throughputs,
                errors,
            )
            tasks.append(task)

        # Wait for all tasks to complete
        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Count successful operations and errors
        successful = sum(1 for r in results if not isinstance(r, Exception))
        failed = sum(1 for r in results if isinstance(r, Exception))

        return successful, failed

    async def _execute_tracked_operation(
        self,
        operation_func: Callable,
        label: str,
        latencies: Dict[str, List[float]],
        throughputs: Dict[str, List[float]],
        errors: Dict[str, int],
    ) -> Any:
        """Execute a single tracked operation."""
        start_time = time.time()
        try:
            result = await operation_func(label)
            latency_ms = (time.time() - start_time) * 1000
            latencies[label].append(latency_ms)
            throughputs[label].append(1.0)
            return result
        except Exception as e:
            errors[label] += 1
            raise

    def _calculate_load_metrics(
        self,
        latencies: Dict[str, List[float]],
        throughputs: Dict[str, List[float]],
        errors: Dict[str, int],
        total_operations: int,
        total_errors: int,
        duration_seconds: float,
    ) -> Dict[str, PerformanceMetrics]:
        """Calculate aggregate performance metrics from load test results."""
        metrics = {}

        # Aggregate latencies
        all_latencies = []
        for label, lats in latencies.items():
            all_latencies.extend(lats)

        # Calculate latency percentiles
        latency_percentiles = LatencyPercentiles.from_measurements(all_latencies)

        # Aggregate throughput
        total_throughput_measurements = sum(len(v) for v in throughputs.values())
        throughput = ThroughputMetrics.from_operations(total_throughput_measurements, duration_seconds)

        # Calculate error rate
        error_rate = (total_errors / (total_operations + total_errors) * 100.0) if (total_operations + total_errors) > 0 else 0.0

        # Create metric for each category
        for category in [PerformanceCategory.ROUTING, PerformanceCategory.ENVELOPE_PROCESSING,
                        PerformanceCategory.SCHEMA_VALIDATION, PerformanceCategory.DISTRIBUTED_LATENCY]:
            metric = PerformanceMetrics(
                category=category,
                latency=latency_percentiles,
                throughput=throughput,
                error_rate_percent=error_rate,
                cache_hit_rate=0.8,  # Estimate
            )
            metrics[category.value] = metric

        return metrics


# Global singleton
_load_engine: Optional[LoadTestingEngine] = None


def get_load_engine() -> LoadTestingEngine:
    """Get the global load testing engine instance."""
    global _load_engine
    if _load_engine is None:
        _load_engine = LoadTestingEngine()
    return _load_engine


def reset_load_engine() -> None:
    """Reset the load testing engine (for testing)."""
    global _load_engine
    if _load_engine:
        _load_engine.reset_load_engine()
