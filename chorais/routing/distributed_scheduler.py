"""
Distributed Scheduler for CEIT-2.7.1 Distributed Routing.

Executes routing plans with retries, fallbacks, failure handling, and schema validation.
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import logging
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Callable, Optional, Coroutine
from enum import Enum

logger = logging.getLogger(__name__)

try:
    from chorais.distributed.schema.validator import (
        get_schema_validator,
        ValidationStatus,
    )
    SCHEMA_VALIDATION_AVAILABLE = True
except ImportError:
    SCHEMA_VALIDATION_AVAILABLE = False


class ExecutionStatus(str, Enum):
    """Status of plan execution."""
    
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    SUCCESS = "success"
    PARTIAL = "partial"  # Some nodes succeeded
    FAILED = "failed"
    FALLBACK = "fallback"  # Fallback plan activated
    DEGRADED = "degraded"  # Running in degraded mode
    CANCELLED = "cancelled"


@dataclass(frozen=True, slots=True)
class ExecutionResult:
    """Result of a single node execution."""
    
    partition_id: str
    """Partition ID."""
    
    node_index: int
    """Node index."""
    
    status: ExecutionStatus
    """Execution status."""
    
    result: Optional[Any] = None
    """Execution result."""
    
    error: Optional[str] = None
    """Error message if failed."""
    
    latency_ms: float = 0.0
    """Execution latency in milliseconds."""
    
    retries: int = 0
    """Number of retries attempted."""
    
    timestamp_utc: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    """Execution timestamp."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "partition_id": self.partition_id,
            "node_index": self.node_index,
            "status": self.status.value,
            "result": self.result,
            "error": self.error,
            "latency_ms": self.latency_ms,
            "retries": self.retries,
            "timestamp_utc": self.timestamp_utc,
        }


@dataclass
class SchedulerConfig:
    """Configuration for distributed scheduler."""
    
    max_retries: int = 3
    """Maximum retries per node."""
    
    retry_backoff_ms: int = 100
    """Backoff delay between retries in ms."""
    
    node_timeout_ms: int = 5000
    """Timeout per node in ms."""
    
    max_concurrent_nodes: int = 5
    """Maximum concurrent node executions."""
    
    enable_fallback: bool = True
    """Whether to use fallback plans."""
    
    degraded_mode_threshold: float = 0.5
    """Success rate threshold for degraded mode."""
    
    audit_enabled: bool = True
    """Whether to audit execution events."""


class DistributedScheduler:
    """Executes distributed routing plans."""
    
    def __init__(
        self,
        config: Optional[SchedulerConfig] = None,
        execution_handler: Optional[Callable[[str, int], Coroutine]] = None,
        schema_validator: Optional[Any] = None,
    ):
        """
        Initialize scheduler.
        
        Args:
            config: Scheduler configuration
            execution_handler: Async function to execute node (partition_id, node_index)
            schema_validator: Schema validator (optional)
        """
        self.config = config or SchedulerConfig()
        self.execution_handler = execution_handler
        self.schema_validator = schema_validator or (
            get_schema_validator() if SCHEMA_VALIDATION_AVAILABLE else None
        )
        self.execution_history: list[ExecutionResult] = []
    
    async def schedule(self, plan: Any) -> list[ExecutionResult]:
        """
        Execute a routing plan.
        
        Args:
            plan: RoutePlan to execute
            
        Returns:
            List of ExecutionResult for each node
        """
        logger.info(f"Scheduling plan {plan.route_id} with {len(plan.nodes)} nodes")
        
        # Validate plan schema if available
        if self.schema_validator and SCHEMA_VALIDATION_AVAILABLE:
            try:
                plan_dict = {
                    "route_id": plan.route_id,
                    "node_count": len(plan.nodes),
                    "has_fallback": hasattr(plan, "fallback_plan") and plan.fallback_plan is not None,
                }
                validation_result = self.schema_validator.validate(
                    schema_type="registry",
                    schema_data=plan_dict,
                    version_str="1.0.0",
                )
                if not validation_result.is_valid():
                    logger.warning(
                        f"Plan {plan.route_id} failed schema validation: "
                        f"{validation_result.error_count()} errors"
                    )
            except Exception as e:
                logger.warning(f"Plan schema validation error: {e}")
        
        results: list[ExecutionResult] = []
        semaphore = asyncio.Semaphore(self.config.max_concurrent_nodes)
        
        async def execute_with_semaphore(node: Any) -> ExecutionResult:
            async with semaphore:
                return await self._execute_node(node)
        
        # Execute all nodes concurrently with semaphore
        tasks = [execute_with_semaphore(node) for node in plan.nodes]
        results = await asyncio.gather(*tasks, return_exceptions=False)
        
        # Track results
        for result in results:
            self.execution_history.append(result)
        
        # Check for fallback
        success_count = sum(1 for r in results if r.status == ExecutionStatus.SUCCESS)
        success_rate = success_count / len(results) if results else 0.0
        
        if (
            self.config.enable_fallback
            and success_rate < self.config.degraded_mode_threshold
            and hasattr(plan, "fallback_plan") and plan.fallback_plan
        ):
            logger.warning(f"Activating fallback plan due to {success_rate:.1%} success rate")
            fallback_results = await self.schedule(plan.fallback_plan)
            return results + fallback_results
        
        return results
    
    async def schedule_batch(self, plans: list[Any]) -> dict[str, list[ExecutionResult]]:
        """
        Execute multiple plans.
        
        Args:
            plans: List of RoutePlan objects
            
        Returns:
            Dict mapping plan ID to execution results
        """
        results = {}
        
        for plan in plans:
            results[plan.route_id] = await self.schedule(plan)
        
        return results
    
    async def _execute_node(
        self,
        node: Any,
        retry_count: int = 0,
    ) -> ExecutionResult:
        """
        Execute a single node with retries.
        
        Args:
            node: RouteNode to execute
            retry_count: Current retry count
            
        Returns:
            ExecutionResult
        """
        start_time = datetime.utcnow()
        
        if self.execution_handler is None:
            # No handler - just return success (for testing)
            elapsed_ms = (datetime.utcnow() - start_time).total_seconds() * 1000
            return ExecutionResult(
                partition_id=node.partition_id,
                node_index=node.node_index,
                status=ExecutionStatus.SUCCESS,
                latency_ms=elapsed_ms,
            )
        
        try:
            # Try to execute node with timeout
            result = await asyncio.wait_for(
                self.execution_handler(node.partition_id, node.node_index),
                timeout=self.config.node_timeout_ms / 1000.0,
            )
            
            elapsed_ms = (datetime.utcnow() - start_time).total_seconds() * 1000
            
            return ExecutionResult(
                partition_id=node.partition_id,
                node_index=node.node_index,
                status=ExecutionStatus.SUCCESS,
                result=result,
                latency_ms=elapsed_ms,
                retries=retry_count,
            )
        except asyncio.TimeoutError:
            elapsed_ms = (datetime.utcnow() - start_time).total_seconds() * 1000
            
            if retry_count < self.config.max_retries:
                # Backoff and retry
                await asyncio.sleep(self.config.retry_backoff_ms / 1000.0)
                return await self._execute_node(node, retry_count + 1)
            
            return ExecutionResult(
                partition_id=node.partition_id,
                node_index=node.node_index,
                status=ExecutionStatus.FAILED,
                error=f"Timeout after {self.config.max_retries} retries",
                latency_ms=elapsed_ms,
                retries=retry_count,
            )
        except Exception as e:
            elapsed_ms = (datetime.utcnow() - start_time).total_seconds() * 1000
            
            if retry_count < self.config.max_retries:
                # Backoff and retry
                await asyncio.sleep(self.config.retry_backoff_ms / 1000.0)
                return await self._execute_node(node, retry_count + 1)
            
            return ExecutionResult(
                partition_id=node.partition_id,
                node_index=node.node_index,
                status=ExecutionStatus.FAILED,
                error=str(e),
                latency_ms=elapsed_ms,
                retries=retry_count,
            )
    
    def get_execution_status(self) -> dict[str, Any]:
        """Get execution statistics."""
        if not self.execution_history:
            return {
                "total_executions": 0,
                "success_count": 0,
                "failure_count": 0,
                "success_rate": 0.0,
            }
        
        success_count = sum(1 for r in self.execution_history if r.status == ExecutionStatus.SUCCESS)
        failure_count = sum(1 for r in self.execution_history if r.status == ExecutionStatus.FAILED)
        total = len(self.execution_history)
        success_rate = success_count / total if total > 0 else 0.0
        
        return {
            "total_executions": total,
            "success_count": success_count,
            "failure_count": failure_count,
            "success_rate": success_rate,
            "avg_latency_ms": sum(r.latency_ms for r in self.execution_history) / total if total > 0 else 0.0,
            "total_retries": sum(r.retries for r in self.execution_history),
        }
    
    def clear_history(self) -> None:
        """Clear execution history."""
        self.execution_history = []


# Global scheduler instance
_scheduler: Optional[DistributedScheduler] = None


def get_distributed_scheduler(config: Optional[SchedulerConfig] = None) -> DistributedScheduler:
    """Get or create global distributed scheduler."""
    global _scheduler
    if _scheduler is None:
        _scheduler = DistributedScheduler(config)
    return _scheduler


def reset_distributed_scheduler() -> None:
    """Reset global distributed scheduler."""
    global _scheduler
    _scheduler = None
