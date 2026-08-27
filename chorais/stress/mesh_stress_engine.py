"""
Mesh Stress Testing Engine — CEIT-2.8.5.4

Orchestrates execution of stress scenarios with:
- Load simulation across subsystems
- Latency injection and spiking
- Resource exhaustion modeling
- Real-time telemetry integration
- Performance degradation tracking
"""

import asyncio
import random
from datetime import datetime
from typing import Dict, List, Optional

from chorais.stress.stress_models import (
    StressScenario, StressStatus, StressSeverity, StressMetric
)
from chorais.stress.stress_adapter import (
    add_stress_scenario, update_stress_scenario, record_stress_metric,
    compute_stress_result, get_stress_metrics
)


class MeshStressEngine:
    """Orchestrates stress testing across mesh subsystems."""
    
    def __init__(self):
        """Initialize the stress engine."""
        self.active_scenarios: Dict[str, StressScenario] = {}
        self.metrics_history: List[StressMetric] = []
        
    async def run_scenario(self, scenario: StressScenario) -> StressScenario:
        """Execute a stress scenario and return completed scenario with results."""
        add_stress_scenario(scenario)
        
        # Mark as running
        running_scenario = scenario.__class__(
            **{**scenario.__dict__, 'status': StressStatus.RUNNING, 'started_at_utc': datetime.utcnow()}
        )
        update_stress_scenario(running_scenario)
        
        try:
            if scenario.load_config:
                completed = await self._run_load_stress(running_scenario)
            elif scenario.latency_config:
                completed = await self._run_latency_stress(running_scenario)
            elif scenario.resource_config:
                completed = await self._run_resource_stress(running_scenario)
            else:
                raise ValueError("Scenario must have load, latency, or resource config")
            
            return completed
        except Exception as e:
            failed_scenario = scenario.__class__(
                **{**running_scenario.__dict__, 'status': StressStatus.FAILED}
            )
            update_stress_scenario(failed_scenario)
            raise
    
    async def _run_load_stress(self, scenario: StressScenario) -> StressScenario:
        """Execute load stress test."""
        config = scenario.load_config
        duration = config.duration_seconds
        rps = config.requests_per_second
        
        successful = 0
        failed = 0
        latencies = []
        
        start_time = datetime.utcnow()
        end_time = start_time + __import__('datetime').timedelta(seconds=duration)
        
        iteration = 0
        while datetime.utcnow() < end_time:
            # Simulate load: concurrent requests
            tasks = []
            for _ in range(min(config.concurrent_connections, max(1, int(rps / 10)))):
                tasks.append(self._simulate_request(config.target_subsystem))
            
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            for result in results:
                iteration += 1
                if isinstance(result, Exception):
                    failed += 1
                else:
                    successful += 1
                    latencies.append(result)
                
                # Record metric every 10 iterations
                if iteration % 10 == 0:
                    await record_stress_metric(StressMetric(
                        metric_name=f"load_stress_{config.target_subsystem}",
                        value=float(successful) / (successful + failed) if (successful + failed) > 0 else 0.0,
                        unit="success_rate",
                        subsystem=config.target_subsystem,
                    ))
            
            await asyncio.sleep(0.1)  # Yield to event loop
        
        # Compute result
        error_rate = (failed / (successful + failed) * 100) if (successful + failed) > 0 else 0.0
        throughput = (successful + failed) / duration if duration > 0 else 0.0
        
        result = compute_stress_result(
            scenario,
            successful_iterations=successful,
            failed_iterations=failed,
            latencies_ms=latencies,
            throughput_ops_per_sec=throughput,
            error_rate_percent=error_rate,
            resource_saturation_percent=0.0,
        )
        
        # Complete scenario
        completed_scenario = scenario.__class__(
            **{
                **scenario.__dict__,
                'status': StressStatus.COMPLETED,
                'completed_at_utc': datetime.utcnow(),
                'iteration_count': iteration,
            }
        )
        update_stress_scenario(completed_scenario)
        
        from chorais.stress.stress_adapter import add_stress_result
        add_stress_result(result)
        
        return completed_scenario
    
    async def _run_latency_stress(self, scenario: StressScenario) -> StressScenario:
        """Execute latency stress test."""
        config = scenario.latency_config
        duration = config.spike_duration_seconds
        spike_freq = config.spike_frequency_hz
        
        successful = 0
        failed = 0
        latencies = []
        
        start_time = datetime.utcnow()
        end_time = start_time + __import__('datetime').timedelta(seconds=duration)
        
        spike_interval = 1.0 / spike_freq if spike_freq > 0 else 1.0
        last_spike = start_time
        iteration = 0
        
        while datetime.utcnow() < end_time:
            now = datetime.utcnow()
            time_since_spike = (now - last_spike).total_seconds()
            
            # Determine if we're in a spike
            in_spike = time_since_spike % spike_interval < (config.spike_duration_seconds / 10)
            target_latency = config.spike_latency_ms if in_spike else config.baseline_latency_ms
            
            # Simulate request with latency
            try:
                latency = await self._simulate_latency_request(
                    config.affected_subsystem,
                    target_latency,
                    config.affected_nodes
                )
                successful += 1
                latencies.append(latency)
            except Exception:
                failed += 1
            
            iteration += 1
            if iteration % 10 == 0:
                await record_stress_metric(StressMetric(
                    metric_name=f"latency_stress_{config.affected_subsystem}",
                    value=target_latency,
                    unit="ms",
                    subsystem=config.affected_subsystem,
                ))
            
            await asyncio.sleep(0.1)
        
        # Compute result
        error_rate = (failed / (successful + failed) * 100) if (successful + failed) > 0 else 0.0
        throughput = (successful + failed) / duration if duration > 0 else 0.0
        
        result = compute_stress_result(
            scenario,
            successful_iterations=successful,
            failed_iterations=failed,
            latencies_ms=latencies,
            throughput_ops_per_sec=throughput,
            error_rate_percent=error_rate,
            affected_nodes=config.affected_nodes,
        )
        
        completed_scenario = scenario.__class__(
            **{
                **scenario.__dict__,
                'status': StressStatus.COMPLETED,
                'completed_at_utc': datetime.utcnow(),
                'iteration_count': iteration,
            }
        )
        update_stress_scenario(completed_scenario)
        
        from chorais.stress.stress_adapter import add_stress_result
        add_stress_result(result)
        
        return completed_scenario
    
    async def _run_resource_stress(self, scenario: StressScenario) -> StressScenario:
        """Execute resource stress test."""
        config = scenario.resource_config
        duration = config.duration_seconds
        target_saturation = config.saturation_percent
        ramp_up = config.ramp_up_seconds
        
        successful = 0
        failed = 0
        latencies = []
        
        start_time = datetime.utcnow()
        end_time = start_time + __import__('datetime').timedelta(seconds=duration)
        
        iteration = 0
        max_iterations = int(duration * 10)  # 10 ops/sec baseline
        
        while datetime.utcnow() < end_time and iteration < max_iterations:
            now = datetime.utcnow()
            elapsed = (now - start_time).total_seconds()
            
            # Ramp up saturation
            if elapsed < ramp_up:
                current_saturation = (elapsed / ramp_up) * target_saturation
            else:
                current_saturation = target_saturation
            
            # Simulate resource-constrained request
            try:
                latency = await self._simulate_resource_constrained_request(
                    config.target_resource,
                    current_saturation,
                    config.affected_subsystem
                )
                successful += 1
                latencies.append(latency)
            except Exception:
                failed += 1
            
            iteration += 1
            if iteration % 10 == 0:
                await record_stress_metric(StressMetric(
                    metric_name=f"resource_stress_{config.target_resource}",
                    value=current_saturation,
                    unit="percent",
                    subsystem=config.affected_subsystem,
                ))
            
            await asyncio.sleep(0.1)
        
        # Compute result
        error_rate = (failed / (successful + failed) * 100) if (successful + failed) > 0 else 0.0
        throughput = (successful + failed) / duration if duration > 0 else 0.0
        
        result = compute_stress_result(
            scenario,
            successful_iterations=successful,
            failed_iterations=failed,
            latencies_ms=latencies,
            throughput_ops_per_sec=throughput,
            error_rate_percent=error_rate,
            resource_saturation_percent=target_saturation,
        )
        
        completed_scenario = scenario.__class__(
            **{
                **scenario.__dict__,
                'status': StressStatus.COMPLETED,
                'completed_at_utc': datetime.utcnow(),
                'iteration_count': iteration,
            }
        )
        update_stress_scenario(completed_scenario)
        
        from chorais.stress.stress_adapter import add_stress_result
        add_stress_result(result)
        
        return completed_scenario
    
    async def _simulate_request(self, subsystem: str) -> float:
        """Simulate a subsystem request and return latency (ms)."""
        # Simulate baseline latency with random jitter
        base_latency = {
            "routing": 5.0,
            "schema": 3.0,
            "certification": 10.0,
            "fastlane": 1.0,
            "provenance": 8.0,
        }.get(subsystem, 5.0)
        
        latency = base_latency + random.gauss(0, base_latency * 0.1)
        await asyncio.sleep(latency / 1000.0)  # Convert to seconds
        return max(latency, 0.1)
    
    async def _simulate_latency_request(
        self,
        subsystem: str,
        target_latency_ms: float,
        affected_nodes: List[str]
    ) -> float:
        """Simulate a request with injected latency."""
        # Add jitter to target latency
        actual_latency = target_latency_ms + random.gauss(0, target_latency_ms * 0.05)
        actual_latency = max(actual_latency, 0.1)
        
        await asyncio.sleep(actual_latency / 1000.0)
        return actual_latency
    
    async def _simulate_resource_constrained_request(
        self,
        resource_type: str,
        saturation_percent: float,
        subsystem: str
    ) -> float:
        """Simulate a request under resource constraints."""
        # Latency increases with saturation
        base_latency = 5.0
        latency_multiplier = 1.0 + (saturation_percent / 100.0) * 10.0
        actual_latency = base_latency * latency_multiplier
        
        # Random chance of failure at high saturation
        if saturation_percent > 80 and random.random() < saturation_percent / 100.0:
            raise RuntimeError(f"Resource exhaustion: {resource_type} at {saturation_percent}%")
        
        await asyncio.sleep(actual_latency / 1000.0)
        return actual_latency


# Global singleton
_stress_engine: Optional[MeshStressEngine] = None


def get_stress_engine() -> MeshStressEngine:
    """Get or create the global stress engine."""
    global _stress_engine
    if _stress_engine is None:
        _stress_engine = MeshStressEngine()
    return _stress_engine
