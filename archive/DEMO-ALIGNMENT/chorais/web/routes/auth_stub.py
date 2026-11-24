"""
Authentication endpoints stub.

Placeholder for auth implementation in CEIT-2.8.4.2 and 2.8.4.3.
"""

from __future__ import annotations

from fastapi import APIRouter
from typing import Any

router = APIRouter()


@router.get("/login")
async def login_stub() -> dict[str, Any]:
    """
    Auth login stub.
    
    Will be fully implemented in CEIT-2.8.4.2 (Basic Auth) and 2.8.4.3 (OAuth).
    """
    return {
        "status": "not_implemented",
        "message": "Authentication will be available in CEIT-2.8.4.2+",
    }


@router.get("/logout")
async def logout_stub() -> dict[str, Any]:
    """
    Auth logout stub.
    
    Will be fully implemented in CEIT-2.8.4.2 (Basic Auth) and 2.8.4.3 (OAuth).
    """
    return {
        "status": "not_implemented",
        "message": "Authentication will be available in CEIT-2.8.4.2+",
    }


@router.get("/status")
async def auth_status_stub() -> dict[str, Any]:
    """
    Auth status stub.
    
    Returns auth configuration status.
    """
    return {
        "authenticated": False,
        "methods": ["basic_auth", "oauth"],
        "status": "not_implemented_yet",
    }
