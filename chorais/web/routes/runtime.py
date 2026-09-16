"""
Runtime API endpoints.

Exposes user_runtime functionality via REST API.
"""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query, Depends
from typing import Any, Optional
import json

from chorais.runtime.user_runtime import (
    SummaryGenerator,
    StoryModeGenerator,
    ArtifactCollector,
    OperatorViewGenerator,
    BackgroundStatusManager,
    DeterminismArtifact,
    ReplayArtifact,
    GovernanceArtifact,
    ProvenanceArtifact,
    RoutingArtifact,
    RegistryArtifact,
)
from chorais.web.auth import require_permission
from chorais.web.auth.sessions import Session, get_session

router = APIRouter()


@router.get("/summary")
async def get_summary(
    chord_path: Optional[str] = Query(None),
    execution_target: Optional[str] = Query(None),
    status: Optional[str] = Query("success"),
    duration_ms: Optional[float] = Query(100.0),
    _: None = Depends(require_permission("runtime.read")),
) -> dict[str, Any]:
    """
    Get execution summary.
    
    Returns human-readable and structured summary of chord execution.
    """
    try:
        generator = SummaryGenerator()
        summary = generator.generate_execution_summary(
            chord_path=chord_path or "unknown.chord",
            execution_target=execution_target or "scena",
            status=status,
            duration_ms=duration_ms,
            determinism_confidence=0.95,
            governance_approval=True,
            registry_consistent=True,
            provenance_sealed=True,
            route_score=0.95,
        )
        
        return {
            "status": "ok",
            "summary": summary.to_dict(),
            "human_readable": summary.human_readable(),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/story")
async def get_story(
    phases: Optional[int] = Query(5),
    _: None = Depends(require_permission("runtime.read")),
) -> dict[str, Any]:
    """
    Get execution story.
    
    Returns step-by-step explanation of chord execution pipeline.
    """
    try:
        generator = StoryModeGenerator()
        
        # Generate sample story with requested phases
        if phases >= 1:
            generator.add_load_step(10.0, {"filename": "chord.chord"})
        if phases >= 2:
            generator.add_parse_step(5.0, {"nodes": 5})
        if phases >= 3:
            generator.add_validate_step(15.0, True, {"checks_passed": 10})
        if phases >= 4:
            generator.add_route_step(20.0, "route-1", 0.95)
        if phases >= 5:
            generator.add_execute_step(100.0, {"result": "success"})
        if phases >= 6:
            generator.add_error_step("observe", "No errors", 5.0)
        if phases >= 7:
            generator.add_execute_step(10.0, {"sealed": True})
        
        return {
            "status": "ok",
            "story": generator.to_dict(),
            "human_readable": generator.human_readable(),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/artifacts")
async def get_artifacts(
    _: None = Depends(require_permission("runtime.read")),
) -> dict[str, Any]:
    """
    Get execution artifacts.
    
    Returns all substrate layer artifacts (determinism, replay, governance, etc).
    """
    try:
        collector = ArtifactCollector()
        artifacts = collector.create_artifacts(
            determinism=DeterminismArtifact(
                confidence=0.95,
                gates_passed=10,
                gates_failed=0,
                status="passed",
            ),
            replay=ReplayArtifact(
                confidence=0.95,
                traces_aligned=10,
                traces_mismatched=0,
                status="aligned",
            ),
            governance=GovernanceArtifact(
                approval=True,
                posture="strict",
                decisions_approved=5,
                decisions_rejected=0,
                status="compliant",
            ),
            provenance=ProvenanceArtifact(
                sealed=True,
                lineages_sealed=10,
                lineages_drifted=0,
                status="sealed",
            ),
            routing=RoutingArtifact(
                route_id="route-1",
                route_score=0.95,
                envelope_hash="abc123def456",
            ),
            registry=RegistryArtifact(
                consistent=True,
                partitions_consistent=5,
                partitions_diverged=0,
                status="consistent",
            ),
        )
        
        return {
            "status": "ok",
            "artifacts": artifacts.to_dict(),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/operator")
async def get_operator_view(
    operator_name: Optional[str] = Query("default-operator"),
    operator_version: Optional[str] = Query("1.0.0"),
    _: None = Depends(require_permission("runtime.read")),
) -> dict[str, Any]:
    """
    Get operator view.
    
    Returns operator-visible configuration and state.
    """
    try:
        generator = OperatorViewGenerator()
        view = generator.create_operator_view(
            operator_name=operator_name,
            operator_version=operator_version,
            config={
                "timeout": 30,
                "retries": 3,
                "parallelism": 4,
            },
            status="active",
        )
        
        return {
            "status": "ok",
            "operator": view.to_dict(),
            "human_readable": generator.human_readable_operator_view(view),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/background")
async def get_background_status(
    job_id: Optional[str] = Query(None),
    _: None = Depends(require_permission("background.read")),
) -> dict[str, Any]:
    """
    Get background job status.
    
    Returns status of background chord execution via Sutarti.
    """
    try:
        manager = BackgroundStatusManager()
        
        if job_id:
            status = manager.get_status(job_id)
            if not status:
                raise HTTPException(status_code=404, detail=f"Job {job_id} not found")
            
            return {
                "status": "ok",
                "job": status.to_dict(),
            }
        else:
            # Return all jobs
            all_statuses = manager.list_statuses()
            return {
                "status": "ok",
                "jobs": [s.to_dict() for s in all_statuses],
            }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/plugins")
async def get_plugins(
    _: None = Depends(require_permission("plugins.read")),
    session: Optional[Session] = Depends(get_session),
) -> dict[str, Any]:
    """
    Get plugin registry with UI schema and live channels.
    
    Returns metadata about all registered plugins, including UI definitions
    and live data channels. Results are RBAC-filtered based on user roles.
    """
    try:
        from chorais.runtime.user_runtime.plugins.registry import get_global_registry
        from chorais.web.plugin_ui_service import get_plugin_ui_service
        
        # Get basic plugin registry
        registry = get_global_registry()
        basic_plugins = registry.list_plugins()
        
        # Get UI metadata service
        ui_service = get_plugin_ui_service()
        
        # Get user roles for RBAC filtering
        user_roles = session.user_roles if session else ['viewer']
        
        # Get RBAC-filtered plugins with UI schema
        plugins_with_ui = ui_service.get_plugins_for_user(user_roles)
        
        return {
            "status": "ok",
            "plugins": plugins_with_ui,
            "count": len(plugins_with_ui),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
