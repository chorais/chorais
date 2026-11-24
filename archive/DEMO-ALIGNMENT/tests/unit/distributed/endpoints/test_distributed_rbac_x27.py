"""Tests for distributed RBAC enforcement.

Covers:
- Role hierarchy (viewer < operator < admin)
- require_role dependency
- check_routing_rbac
- check_registry_rbac
- check_governance_rbac
- check_safety_rbac
- check_provenance_rbac
- RBAC denial scenarios
"""

import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

from chorais.distributed.endpoints.rbac import (
    require_role,
    check_routing_rbac,
    check_registry_rbac,
    check_governance_rbac,
    check_safety_rbac,
    check_provenance_rbac,
    ROLE_HIERARCHY,
)
from chorais.distributed.endpoints.base import (
    DistributedError,
    DistributedRequestEnvelope,
    OperationType,
)


class TestRoleHierarchy:
    """Test role hierarchy definitions."""

    def test_role_hierarchy_order(self):
        """Test role hierarchy ordering."""
        assert ROLE_HIERARCHY["viewer"] < ROLE_HIERARCHY["operator"]
        assert ROLE_HIERARCHY["operator"] < ROLE_HIERARCHY["admin"]


class TestCheckRoutingRbac:
    """Test check_routing_rbac."""

    def test_routing_rbac_operator_allowed(self):
        """Test operator can access routing."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["operator"],
            operation_type=OperationType.ROUTING,
        )
        assert check_routing_rbac(envelope) is True

    def test_routing_rbac_admin_allowed(self):
        """Test admin can access routing."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["admin"],
            operation_type=OperationType.ROUTING,
        )
        assert check_routing_rbac(envelope) is True

    def test_routing_rbac_viewer_denied(self):
        """Test viewer cannot access routing."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["viewer"],
            operation_type=OperationType.ROUTING,
        )
        with pytest.raises(DistributedError) as exc_info:
            check_routing_rbac(envelope)

        assert exc_info.value.code == "RBAC_DENIED"

    def test_routing_rbac_no_roles_denied(self):
        """Test no roles denied routing access."""
        envelope = DistributedRequestEnvelope(
            caller_roles=[],
            operation_type=OperationType.ROUTING,
        )
        with pytest.raises(DistributedError):
            check_routing_rbac(envelope)


class TestCheckRegistryRbac:
    """Test check_registry_rbac."""

    def test_registry_query_viewer_allowed(self):
        """Test viewer can query registry."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["viewer"],
            operation_type=OperationType.REGISTRY,
        )
        assert check_registry_rbac(envelope, "query_nodes") is True

    def test_registry_query_operator_allowed(self):
        """Test operator can query registry."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["operator"],
            operation_type=OperationType.REGISTRY,
        )
        assert check_registry_rbac(envelope, "query_entries") is True

    def test_registry_mutate_operator_allowed(self):
        """Test operator can mutate registry."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["operator"],
            operation_type=OperationType.REGISTRY,
        )
        assert check_registry_rbac(envelope, "mutate") is True

    def test_registry_mutate_viewer_denied(self):
        """Test viewer cannot mutate registry."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["viewer"],
            operation_type=OperationType.REGISTRY,
        )
        with pytest.raises(DistributedError) as exc_info:
            check_registry_rbac(envelope, "mutate")

        assert exc_info.value.code == "RBAC_DENIED"


class TestCheckGovernanceRbac:
    """Test check_governance_rbac."""

    def test_governance_operator_allowed(self):
        """Test operator can evaluate governance."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["operator"],
            operation_type=OperationType.GOVERNANCE,
        )
        assert check_governance_rbac(envelope) is True

    def test_governance_admin_allowed(self):
        """Test admin can evaluate governance."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["admin"],
            operation_type=OperationType.GOVERNANCE,
        )
        assert check_governance_rbac(envelope) is True

    def test_governance_viewer_denied(self):
        """Test viewer cannot evaluate governance."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["viewer"],
            operation_type=OperationType.GOVERNANCE,
        )
        with pytest.raises(DistributedError):
            check_governance_rbac(envelope)


class TestCheckSafetyRbac:
    """Test check_safety_rbac."""

    def test_safety_viewer_allowed(self):
        """Test viewer can evaluate safety."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["viewer"],
            operation_type=OperationType.SAFETY,
        )
        assert check_safety_rbac(envelope) is True

    def test_safety_operator_allowed(self):
        """Test operator can evaluate safety."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["operator"],
            operation_type=OperationType.SAFETY,
        )
        assert check_safety_rbac(envelope) is True

    def test_safety_no_roles_denied(self):
        """Test no roles cannot evaluate safety."""
        envelope = DistributedRequestEnvelope(
            caller_roles=[],
            operation_type=OperationType.SAFETY,
        )
        with pytest.raises(DistributedError):
            check_safety_rbac(envelope)


class TestCheckProvenanceRbac:
    """Test check_provenance_rbac."""

    def test_provenance_viewer_allowed(self):
        """Test viewer can access provenance."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["viewer"],
            operation_type=OperationType.PROVENANCE,
        )
        assert check_provenance_rbac(envelope) is True

    def test_provenance_operator_allowed(self):
        """Test operator can access provenance."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["operator"],
            operation_type=OperationType.PROVENANCE,
        )
        assert check_provenance_rbac(envelope) is True

    def test_provenance_no_roles_denied(self):
        """Test no roles cannot access provenance."""
        envelope = DistributedRequestEnvelope(
            caller_roles=[],
            operation_type=OperationType.PROVENANCE,
        )
        with pytest.raises(DistributedError):
            check_provenance_rbac(envelope)


class TestRoleEscalation:
    """Test role escalation scenarios."""

    def test_multiple_roles_highest_used(self):
        """Test highest role is used when multiple roles present."""
        envelope = DistributedRequestEnvelope(
            caller_roles=["viewer", "operator", "admin"],
            operation_type=OperationType.GOVERNANCE,
        )
        # Should pass because admin role is present
        assert check_governance_rbac(envelope) is True

    def test_admin_can_do_everything(self):
        """Test admin role can access all operations."""
        admin_envelope = DistributedRequestEnvelope(
            caller_roles=["admin"],
            operation_type=OperationType.EXECUTION,
        )

        assert check_routing_rbac(admin_envelope) is True
        assert check_governance_rbac(admin_envelope) is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
