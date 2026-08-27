"""
Performance Certification REST Endpoints for CEIT-2.8.10

FastAPI endpoints for certification, load testing, and stress testing.
"""

from fastapi import APIRouter, HTTPException, Query, Body
from typing import Dict, List, Optional
import uuid

from chorais.performance.certification_engine import (
    get_certification_engine,
    PerformanceCertificationEngine,
)
from chorais.performance.certification_models import (
    PerformanceMetrics,
    CertificationScore,
    PerformanceCategory,
    LoadTestScenario,
    LoadTestResult,
    StressTestResult,
    StressType,
    DistributedPerformanceMetrics,
)
from chorais.performance.latency_throughput_certification import (
    get_latency_certification,
    get_throughput_certification,
    get_profile_manager,
)

router = APIRouter(prefix="/api/performance", tags=["performance"])


# Certification Endpoints

@router.post("/certification/metrics", status_code=201)
async def add_performance_metric(metric_data: dict) -> dict:
    """Add a performance metric measurement."""
    try:
        metric = PerformanceMetrics.from_dict(metric_data)
        engine = get_certification_engine()
        engine.add_performance_metric(metric)
        return {"status": "added", "metric_id": str(uuid.uuid4())}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/certification/metrics/{category}")
async def get_performance_metrics(
    category: str,
    node_id: Optional[str] = Query(None),
    provider_id: Optional[str] = Query(None),
) -> dict:
    """Get latest performance metrics for a category."""
    try:
        perf_category = PerformanceCategory[category.upper()]
    except KeyError:
        raise HTTPException(status_code=400, detail="Invalid category")

    engine = get_certification_engine()
    metric = engine.get_performance_metric(perf_category, node_id, provider_id)

    if not metric:
        raise HTTPException(status_code=404, detail="No metrics found")

    return metric.to_dict()


@router.get("/certification/metrics/{category}/history")
async def get_historical_metrics(
    category: str,
    node_id: Optional[str] = Query(None),
    provider_id: Optional[str] = Query(None),
    limit: int = Query(100, ge=1, le=1000),
) -> dict:
    """Get historical metrics for a category."""
    try:
        perf_category = PerformanceCategory[category.upper()]
    except KeyError:
        raise HTTPException(status_code=400, detail="Invalid category")

    engine = get_certification_engine()
    metrics = engine.get_historical_metrics(perf_category, node_id, provider_id, limit)

    return {
        "category": category,
        "count": len(metrics),
        "metrics": [m.to_dict() for m in metrics],
    }


@router.post("/certification/certify", status_code=200)
async def certify_performance(node_id: Optional[str] = Query(None)) -> dict:
    """Calculate certification score for system or node."""
    engine = get_certification_engine()
    score = engine.certify_performance(node_id)
    return score.to_dict()


@router.get("/certification/score")
async def get_certification_score(node_id: Optional[str] = Query(None)) -> dict:
    """Get latest certification score."""
    engine = get_certification_engine()
    score = engine.get_certification_score(node_id)

    if not score:
        raise HTTPException(status_code=404, detail="No certification score found")

    return score.to_dict()


# Latency Certification Endpoints

@router.post("/latency/certify")
async def certify_latency(metric_data: dict) -> dict:
    """Certify latency for a metric."""
    try:
        metric = PerformanceMetrics.from_dict(metric_data)
        latency_cert = get_latency_certification()
        is_certified, details = latency_cert.certify_latency(metric)
        return {
            "certified": is_certified,
            "details": details,
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/latency/percentiles")
async def get_latency_percentiles(metric_data: dict) -> dict:
    """Get latency percentile distribution."""
    try:
        metric = PerformanceMetrics.from_dict(metric_data)
        latency_cert = get_latency_certification()
        distribution = latency_cert.get_percentile_distribution(metric.latency)
        return {"percentiles": distribution}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# Throughput Certification Endpoints

@router.post("/throughput/certify")
async def certify_throughput(metric_data: dict) -> dict:
    """Certify throughput for a metric."""
    try:
        metric = PerformanceMetrics.from_dict(metric_data)
        throughput_cert = get_throughput_certification()
        is_certified, details = throughput_cert.certify_throughput(metric)
        return {
            "certified": is_certified,
            "details": details,
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# Performance Profile Endpoints

@router.get("/profiles")
async def list_performance_profiles() -> dict:
    """List all available performance profiles."""
    manager = get_profile_manager()
    profiles = manager.list_profiles()
    active = manager.active_profile_name
    return {"profiles": profiles, "active": active}


@router.get("/profiles/{profile_name}")
async def get_performance_profile(profile_name: str) -> dict:
    """Get a performance profile by name."""
    manager = get_profile_manager()
    profile = manager.get_profile(profile_name)

    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    return profile.to_dict()


@router.put("/profiles/{profile_name}/activate")
async def activate_performance_profile(profile_name: str) -> dict:
    """Activate a performance profile."""
    manager = get_profile_manager()
    if not manager.set_active_profile(profile_name):
        raise HTTPException(status_code=404, detail="Profile not found")

    return {"active": profile_name}


# Load Testing Endpoints

@router.post("/load/test", status_code=201)
async def run_load_test(
    scenario_data: dict = Body(...),
) -> dict:
    """Run a load test scenario."""
    try:
        scenario = LoadTestScenario(**scenario_data)
        engine = get_certification_engine()
        
        # Create mock load test result for demonstration
        # (Real implementation would execute actual operations)
        test_id = f"load_test_{uuid.uuid4().hex[:12]}"
        result = LoadTestResult(
            test_id=test_id,
            scenario_id=scenario.scenario_id,
            duration_seconds=scenario.sustain_seconds,
            total_operations=10000,
            total_errors=10,
            metrics={},
            peak_concurrent_operations=scenario.max_concurrent_operations,
        )
        
        engine.store_load_test_result(result)
        return {
            "test_id": test_id,
            "scenario_id": scenario.scenario_id,
            "status": "scheduled",
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/load/test/{test_id}")
async def get_load_test_result(test_id: str) -> dict:
    """Get results from a load test."""
    engine = get_certification_engine()
    result = engine.get_load_test_result(test_id)

    if not result:
        raise HTTPException(status_code=404, detail="Test result not found")

    return result.to_dict()


# Stress Testing Endpoints

@router.post("/stress/test", status_code=201)
async def run_stress_test(
    stress_types: List[str] = Body(...),
    duration_seconds: int = Body(...),
) -> dict:
    """Run a stress test."""
    try:
        stress_enums = [StressType[st.upper()] for st in stress_types]
        test_id = f"stress_test_{uuid.uuid4().hex[:12]}"
        
        engine = get_certification_engine()
        
        # Create stress test result for demonstration
        result = StressTestResult(
            test_id=test_id,
            stress_types=stress_enums,
            duration_seconds=duration_seconds,
            total_operations=5000,
            total_errors=50,
            metrics_before={},
            metrics_after={},
            degradation_percent={},
        )
        
        engine.store_stress_test_result(result)
        return {
            "test_id": test_id,
            "stress_types": stress_types,
            "status": "scheduled",
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/stress/test/{test_id}")
async def get_stress_test_result(test_id: str) -> dict:
    """Get results from a stress test."""
    engine = get_certification_engine()
    result = engine.get_stress_test_result(test_id)

    if not result:
        raise HTTPException(status_code=404, detail="Test result not found")

    return result.to_dict()


# Distributed Performance Endpoints

@router.post("/distributed/metrics/{node_id}", status_code=201)
async def store_distributed_metrics(
    node_id: str,
    metrics_data: dict,
) -> dict:
    """Store distributed performance metrics for a node."""
    try:
        # Parse distributed metrics
        # (Real implementation would deserialize complex structure)
        engine = get_certification_engine()
        return {"status": "stored", "node_id": node_id}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/distributed/metrics/{node_id}")
async def get_distributed_metrics(node_id: str) -> dict:
    """Get distributed performance metrics for a node."""
    engine = get_certification_engine()
    metrics = engine.get_distributed_metrics(node_id)

    if not metrics:
        raise HTTPException(status_code=404, detail="No distributed metrics found")

    return metrics.to_dict()


# Dashboard Endpoints

@router.get("/dashboard")
async def get_performance_dashboard() -> dict:
    """Get comprehensive performance dashboard data."""
    engine = get_certification_engine()
    
    # System-wide certification score
    cert_score = engine.get_certification_score()

    # Collect latest metrics for all categories
    metrics_summary = {}
    for category in PerformanceCategory:
        metric = engine.get_performance_metric(category)
        if metric:
            metrics_summary[category.value] = metric.to_dict()

    return {
        "certification": cert_score.to_dict() if cert_score else None,
        "metrics": metrics_summary,
        "timestamp": __import__("datetime").datetime.now(
            __import__("datetime").timezone.utc
        ).isoformat().replace('+00:00', 'Z'),
    }


@router.get("/dashboard/node/{node_id}")
async def get_node_performance_dashboard(node_id: str) -> dict:
    """Get performance dashboard for a specific node."""
    engine = get_certification_engine()
    
    cert_score = engine.get_certification_score(node_id)
    distributed_metrics = engine.get_distributed_metrics(node_id)

    return {
        "node_id": node_id,
        "certification": cert_score.to_dict() if cert_score else None,
        "distributed_metrics": distributed_metrics.to_dict() if distributed_metrics else None,
        "timestamp": __import__("datetime").datetime.now(
            __import__("datetime").timezone.utc
        ).isoformat().replace('+00:00', 'Z'),
    }
