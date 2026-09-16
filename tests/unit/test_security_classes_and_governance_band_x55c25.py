"""
Tests for X.5.5.C.25: Security Classes, Floors, Ceilings & Organizational Binding
"""

import pytest
from dataclasses import dataclass, field
from typing import Any, Mapping

from chorais.runtime.orchestration_surface_compatibility import (
    SecurityClassCanonical,
    SecurityClassBindingCanonical,
    PrincipalSecurityClassSatisfaction,
    SecurityClassFloorCeilingCanonical,
    SecurityClassValidationResult,
    SecurityClassSemantics,
    validate_chorus_security_class_semantics,
    build_chorus_security_class_semantics,
    detect_security_class_concerns,
    draft_security_class_dc_ticket,
)


@pytest.mark.slow
class TestSecurityClassCanonicalCreation:
    """Test SecurityClassCanonical creation and validation."""

    def test_create_valid_security_class(self):
        """Test creating a valid security class."""
        sc = SecurityClassCanonical(
            security_class="orchestration.admin",
            description="Administrative access",
            category="orchestration",
            level=10,
        )
        assert sc.security_class == "orchestration.admin"
        assert sc.description == "Administrative access"
        assert sc.category == "orchestration"
        assert sc.level == 10

    def test_create_security_class_with_defaults(self):
        """Test creating security class with default values."""
        sc = SecurityClassCanonical(security_class="orchestration.read")
        assert sc.security_class == "orchestration.read"
        assert sc.description == ""
        assert sc.category == "orchestration"
        assert sc.level == 0

    def test_security_class_must_be_non_empty(self):
        """Test that security_class must be non-empty string."""
        with pytest.raises(ValueError, match="security_class must be non-empty string"):
            SecurityClassCanonical(security_class="")

    def test_security_class_must_be_string(self):
        """Test that security_class must be string type."""
        with pytest.raises(ValueError, match="security_class must be non-empty string"):
            SecurityClassCanonical(security_class=None)  # type: ignore

    def test_security_class_is_frozen(self):
        """Test that SecurityClassCanonical is immutable."""
        sc = SecurityClassCanonical(security_class="orchestration.admin")
        with pytest.raises(AttributeError):
            sc.security_class = "orchestration.write"  # type: ignore


@pytest.mark.slow
class TestSecurityClassBindingCanonical:
    """Test SecurityClassBindingCanonical creation and validation."""

    def test_create_binding_with_roles(self):
        """Test creating binding satisfied by roles."""
        binding = SecurityClassBindingCanonical(
            security_class="orchestration.admin",
            satisfied_by_roles=("admin", "superuser"),
        )
        assert binding.security_class == "orchestration.admin"
        assert binding.satisfied_by_roles == ("admin", "superuser")
        assert binding.satisfied_by_capabilities == ()

    def test_create_binding_with_capabilities(self):
        """Test creating binding satisfied by capabilities."""
        binding = SecurityClassBindingCanonical(
            security_class="orchestration.sensitive",
            satisfied_by_capabilities=("sensitive_access", "privileged"),
        )
        assert binding.security_class == "orchestration.sensitive"
        assert binding.satisfied_by_capabilities == ("privileged", "sensitive_access")

    def test_create_binding_with_both_roles_and_capabilities(self):
        """Test creating binding with both roles and capabilities."""
        binding = SecurityClassBindingCanonical(
            security_class="orchestration.provider_invoke",
            satisfied_by_roles=("operator",),
            satisfied_by_capabilities=("invoke_provider",),
        )
        assert "operator" in binding.satisfied_by_roles
        assert "invoke_provider" in binding.satisfied_by_capabilities

    def test_binding_deduplicate_roles(self):
        """Test that roles are deduplicated and sorted."""
        binding = SecurityClassBindingCanonical(
            security_class="orchestration.test",
            satisfied_by_roles=("zebra", "apple", "apple", "beta"),
        )
        assert binding.satisfied_by_roles == ("apple", "beta", "zebra")

    def test_binding_must_have_at_least_one_satisfied_by(self):
        """Test that binding must have at least one satisfied_by field."""
        with pytest.raises(ValueError, match="binding must have at least one"):
            SecurityClassBindingCanonical(security_class="orchestration.test")

    def test_binding_must_have_valid_security_class(self):
        """Test that security_class must be non-empty."""
        with pytest.raises(ValueError, match="security_class must be non-empty string"):
            SecurityClassBindingCanonical(
                security_class="",
                satisfied_by_roles=("admin",),
            )


@pytest.mark.slow
class TestPrincipalSecurityClassSatisfaction:
    """Test PrincipalSecurityClassSatisfaction and satisfaction checking."""

    def test_principal_satisfies_via_roles(self):
        """Test principal satisfaction via roles."""
        satisfaction = PrincipalSecurityClassSatisfaction(
            principal_id="principal-1",
            satisfies_security_classes=("orchestration.admin",),
            satisfies_via_roles={
                "orchestration.admin": ("admin_role",),
            },
        )
        assert satisfaction.principal_id == "principal-1"
        assert "orchestration.admin" in satisfaction.satisfies_security_classes
        assert satisfaction.satisfies_via_roles["orchestration.admin"] == ("admin_role",)

    def test_principal_satisfies_via_capabilities(self):
        """Test principal satisfaction via capabilities."""
        satisfaction = PrincipalSecurityClassSatisfaction(
            principal_id="principal-2",
            satisfies_security_classes=("orchestration.sensitive",),
            satisfies_via_capabilities={
                "orchestration.sensitive": ("sensitive_cap",),
            },
        )
        assert satisfaction.principal_id == "principal-2"
        assert "orchestration.sensitive" in satisfaction.satisfies_security_classes

    def test_satisfaction_hash_computed(self):
        """Test that satisfaction hash is deterministically computed."""
        sat1 = PrincipalSecurityClassSatisfaction(
            principal_id="principal-1",
            satisfies_security_classes=("orchestration.admin",),
        )
        sat2 = PrincipalSecurityClassSatisfaction(
            principal_id="principal-1",
            satisfies_security_classes=("orchestration.admin",),
        )
        assert sat1.satisfaction_hash == sat2.satisfaction_hash

    def test_satisfaction_hash_changes_with_classes(self):
        """Test that satisfaction hash changes when classes change."""
        sat1 = PrincipalSecurityClassSatisfaction(
            principal_id="principal-1",
            satisfies_security_classes=("orchestration.admin",),
        )
        sat2 = PrincipalSecurityClassSatisfaction(
            principal_id="principal-1",
            satisfies_security_classes=("orchestration.write",),
        )
        assert sat1.satisfaction_hash != sat2.satisfaction_hash


@pytest.mark.slow
class TestSecurityClassFloorCeilingLogic:
    """Test floor/ceiling enforcement logic."""

    def test_floor_satisfied_when_required_satisfied(self):
        """Test floor satisfaction when all required classes are satisfied."""
        fc = SecurityClassFloorCeilingCanonical(
            chorus_id="chorus-1",
            floor_security_classes=("orchestration.admin",),
            principal_satisfies_floor=True,
        )
        assert fc.principal_satisfies_floor is True

    def test_floor_not_satisfied_when_missing_required(self):
        """Test floor violation when required class is missing."""
        fc = SecurityClassFloorCeilingCanonical(
            chorus_id="chorus-1",
            floor_security_classes=("orchestration.admin", "orchestration.audit"),
            principal_satisfies_floor=False,
        )
        assert fc.principal_satisfies_floor is False

    def test_ceiling_satisfied_when_no_forbidden_satisfied(self):
        """Test ceiling satisfaction when no forbidden classes are met."""
        fc = SecurityClassFloorCeilingCanonical(
            chorus_id="chorus-1",
            ceiling_security_classes_forbidden=("orchestration.dangerous",),
            principal_satisfies_ceiling=True,
        )
        assert fc.principal_satisfies_ceiling is True

    def test_ceiling_violated_when_forbidden_satisfied(self):
        """Test ceiling violation when forbidden class is met."""
        fc = SecurityClassFloorCeilingCanonical(
            chorus_id="chorus-1",
            ceiling_security_classes_forbidden=("orchestration.dangerous",),
            principal_satisfies_ceiling=False,
        )
        assert fc.principal_satisfies_ceiling is False

    def test_floor_ceiling_classes_sorted(self):
        """Test that floor/ceiling classes are sorted."""
        fc = SecurityClassFloorCeilingCanonical(
            chorus_id="chorus-1",
            floor_security_classes=("z_class", "a_class", "m_class"),
        )
        assert fc.floor_security_classes == ("a_class", "m_class", "z_class")


@pytest.mark.slow
class TestSecurityClassValidation:
    """Test pre-execution and runtime validation."""

    def test_validation_floor_satisfied(self):
        """Test validation result when floor is satisfied."""
        result = SecurityClassValidationResult(
            chorus_id="chorus-1",
            floor_satisfied=True,
            ceiling_satisfied=True,
        )
        assert result.floor_satisfied is True
        assert len(result.errors) == 0

    def test_validation_floor_not_satisfied(self):
        """Test validation result when floor is not satisfied."""
        result = SecurityClassValidationResult(
            chorus_id="chorus-1",
            floor_satisfied=False,
            ceiling_satisfied=True,
            errors=("missing required security class",),
        )
        assert result.floor_satisfied is False
        assert len(result.errors) > 0

    def test_validation_ceiling_violated(self):
        """Test validation result when ceiling is violated."""
        result = SecurityClassValidationResult(
            chorus_id="chorus-1",
            floor_satisfied=True,
            ceiling_satisfied=False,
            errors=("exceeds ceiling: forbidden_class",),
        )
        assert result.ceiling_satisfied is False
        assert "exceeds ceiling" in result.errors[0]


@pytest.mark.slow
class TestSecurityClassSemantics:
    """Test full SecurityClassSemantics bundle."""

    def test_semantics_full_bundle(self):
        """Test creating full semantics bundle."""
        bindings = {
            "orchestration.admin": SecurityClassBindingCanonical(
                security_class="orchestration.admin",
                satisfied_by_roles=("admin_role",),
            ),
        }
        satisfaction = PrincipalSecurityClassSatisfaction(
            principal_id="principal-1",
            satisfies_security_classes=("orchestration.admin",),
        )
        fc = SecurityClassFloorCeilingCanonical(
            chorus_id="chorus-1",
            floor_security_classes=("orchestration.admin",),
            principal_satisfies_floor=True,
            principal_satisfies_ceiling=True,
        )
        validation = SecurityClassValidationResult(
            chorus_id="chorus-1",
            floor_satisfied=True,
            ceiling_satisfied=True,
        )

        semantics = SecurityClassSemantics(
            chorus_id="chorus-1",
            bindings_registry=bindings,
            principal_satisfaction=satisfaction,
            floor_ceiling=fc,
            pre_execution_validation=validation,
        )
        assert semantics.chorus_id == "chorus-1"
        assert len(semantics.bindings_registry) == 1
        assert semantics.floor_ceiling.principal_satisfies_floor is True

    def test_semantics_hash_deterministic(self):
        """Test that semantics hash is deterministic."""
        sem1 = SecurityClassSemantics(
            chorus_id="chorus-1",
            principal_satisfaction=PrincipalSecurityClassSatisfaction("p-1"),
        )
        sem2 = SecurityClassSemantics(
            chorus_id="chorus-1",
            principal_satisfaction=PrincipalSecurityClassSatisfaction("p-1"),
        )
        assert sem1.semantics_hash == sem2.semantics_hash


@pytest.mark.slow
class TestPrincipalSatisfactionResolution:
    """Test deterministic principal security class satisfaction checking."""

    def test_resolve_satisfaction_via_roles(self):
        """Test resolving principal satisfaction via roles."""
        from chorais.runtime.orchestration_surface_compatibility import (
            _resolve_principal_security_class_satisfaction,
        )

        bindings = {
            "orchestration.admin": SecurityClassBindingCanonical(
                security_class="orchestration.admin",
                satisfied_by_roles=("admin_role",),
            ),
            "orchestration.user": SecurityClassBindingCanonical(
                security_class="orchestration.user",
                satisfied_by_roles=("user_role",),
            ),
        }

        satisfaction = _resolve_principal_security_class_satisfaction(
            principal_id="principal-1",
            principal_roles=("admin_role", "user_role"),
            principal_capabilities=(),
            bindings_registry=bindings,
        )

        assert "orchestration.admin" in satisfaction.satisfies_security_classes
        assert "orchestration.user" in satisfaction.satisfies_security_classes
        assert len(satisfaction.satisfies_security_classes) == 2

    def test_resolve_satisfaction_via_capabilities(self):
        """Test resolving principal satisfaction via capabilities."""
        from chorais.runtime.orchestration_surface_compatibility import (
            _resolve_principal_security_class_satisfaction,
        )

        bindings = {
            "orchestration.sensitive": SecurityClassBindingCanonical(
                security_class="orchestration.sensitive",
                satisfied_by_capabilities=("sensitive_cap",),
            ),
        }

        satisfaction = _resolve_principal_security_class_satisfaction(
            principal_id="principal-2",
            principal_roles=(),
            principal_capabilities=("sensitive_cap",),
            bindings_registry=bindings,
        )

        assert "orchestration.sensitive" in satisfaction.satisfies_security_classes

    def test_resolve_no_satisfaction(self):
        """Test principal with no matching roles or capabilities."""
        from chorais.runtime.orchestration_surface_compatibility import (
            _resolve_principal_security_class_satisfaction,
        )

        bindings = {
            "orchestration.admin": SecurityClassBindingCanonical(
                security_class="orchestration.admin",
                satisfied_by_roles=("admin_role",),
            ),
        }

        satisfaction = _resolve_principal_security_class_satisfaction(
            principal_id="principal-guest",
            principal_roles=("guest_role",),
            principal_capabilities=(),
            bindings_registry=bindings,
        )

        assert len(satisfaction.satisfies_security_classes) == 0


@pytest.mark.slow
class TestFloorCeilingBuilding:
    """Test floor/ceiling band building from constraints."""

    def test_build_floor_from_requirements(self):
        """Test building floor band from governance requirements."""
        from chorais.runtime.orchestration_surface_compatibility import (
            _build_security_class_floor_ceiling,
        )

        satisfaction = PrincipalSecurityClassSatisfaction(
            principal_id="principal-1",
            satisfies_security_classes=("orchestration.admin",),
        )

        floor_req = {
            "requires_security_class": "orchestration.admin",
        }
        ceiling_const = {}

        fc = _build_security_class_floor_ceiling(
            floor_requirements=floor_req,
            ceiling_constraints=ceiling_const,
            principal_satisfaction=satisfaction,
        )

        assert "orchestration.admin" in fc.floor_security_classes
        assert fc.principal_satisfies_floor is True

    def test_build_ceiling_from_constraints(self):
        """Test building ceiling band from safety posture constraints."""
        from chorais.runtime.orchestration_surface_compatibility import (
            _build_security_class_floor_ceiling,
        )

        satisfaction = PrincipalSecurityClassSatisfaction(
            principal_id="principal-1",
            satisfies_security_classes=("orchestration.admin",),
        )

        floor_req = {}
        ceiling_const = {
            "forbidden_security_classes": {
                "orchestration.dangerous": True,
            },
        }

        fc = _build_security_class_floor_ceiling(
            floor_requirements=floor_req,
            ceiling_constraints=ceiling_const,
            principal_satisfaction=satisfaction,
        )

        assert len(fc.ceiling_security_classes_forbidden) > 0
        assert fc.principal_satisfies_ceiling is True


@pytest.mark.slow
class TestConcernDetection:
    """Test security class concern detection for DC escalation."""

    def test_detect_ceiling_without_floor(self):
        """Test detection of ceiling constraints without floor."""
        fc = SecurityClassFloorCeilingCanonical(
            chorus_id="chorus-1",
            floor_security_classes=(),
            ceiling_security_classes_forbidden=("orchestration.dangerous",),
        )

        concerns = detect_security_class_concerns("chorus-1", fc)
        assert any("ceiling constraints without floor" in c for c in concerns)

    def test_detect_large_ceiling_list(self):
        """Test detection of large forbidden ceiling list."""
        fc = SecurityClassFloorCeilingCanonical(
            chorus_id="chorus-1",
            ceiling_security_classes_forbidden=(
                "class1", "class2", "class3", "class4", "class5", "class6"
            ),
        )

        concerns = detect_security_class_concerns("chorus-1", fc)
        assert any("ceiling forbidden list > 5" in c for c in concerns)

    def test_detect_no_constraints(self):
        """Test detection when no constraints are defined."""
        fc = SecurityClassFloorCeilingCanonical(
            chorus_id="chorus-1",
            floor_security_classes=(),
            ceiling_security_classes_forbidden=(),
        )

        concerns = detect_security_class_concerns("chorus-1", fc)
        assert any("no security class constraints defined" in c for c in concerns)

    def test_detect_no_concerns(self):
        """Test when no concerns are detected."""
        fc = SecurityClassFloorCeilingCanonical(
            chorus_id="chorus-1",
            floor_security_classes=("orchestration.admin",),
            ceiling_security_classes_forbidden=("orchestration.dangerous",),
        )

        concerns = detect_security_class_concerns("chorus-1", fc)
        assert len(concerns) == 0


@pytest.mark.slow
class TestDCTicketDrafting:
    """Test design-change ticket drafting."""

    def test_draft_dc_ticket_with_concerns(self):
        """Test drafting DC ticket with detected concerns."""
        concerns = (
            "ceiling constraints without floor requirements",
            "no security class constraints defined",
        )
        dc_ticket = draft_security_class_dc_ticket("chorus-1", concerns)

        assert "X.5.5.C.25.DC" in dc_ticket
        assert "Chorus: chorus-1" in dc_ticket
        assert "Concerns:" in dc_ticket
        assert "ceiling constraints without floor" in dc_ticket

    def test_draft_dc_ticket_no_concerns(self):
        """Test drafting DC ticket with no concerns."""
        dc_ticket = draft_security_class_dc_ticket("chorus-1", ())
        assert dc_ticket == ""


@pytest.mark.slow
class TestValidationIntegration:
    """Test full validation pipeline integration."""

    def test_validate_principal_satisfies_floor(self):
        """Test that validation passes when principal satisfies floor."""
        bindings = {
            "orchestration.admin": SecurityClassBindingCanonical(
                security_class="orchestration.admin",
                satisfied_by_roles=("admin_role",),
            ),
        }

        result = validate_chorus_security_class_semantics(
            chorus_id="chorus-1",
            principal_id="principal-1",
            principal_roles=("admin_role",),
            principal_capabilities=(),
            floor_requirements={"requires_security_class": "orchestration.admin"},
            ceiling_constraints={},
            bindings_registry=bindings,
        )

        assert result.floor_satisfied is True
        assert result.ceiling_satisfied is True
        assert len(result.errors) == 0

    def test_validate_principal_missing_floor(self):
        """Test that validation fails when principal doesn't satisfy floor."""
        bindings = {
            "orchestration.admin": SecurityClassBindingCanonical(
                security_class="orchestration.admin",
                satisfied_by_roles=("admin_role",),
            ),
        }

        result = validate_chorus_security_class_semantics(
            chorus_id="chorus-1",
            principal_id="principal-guest",
            principal_roles=("guest_role",),
            principal_capabilities=(),
            floor_requirements={"requires_security_class": "orchestration.admin"},
            ceiling_constraints={},
            bindings_registry=bindings,
        )

        assert result.floor_satisfied is False or len(result.errors) > 0


@pytest.mark.slow
class TestSemanticsBuildingIntegration:
    """Test full semantics building pipeline."""

    def test_build_full_semantics_bundle(self):
        """Test building full C.25 semantics bundle."""
        bindings = {
            "orchestration.admin": SecurityClassBindingCanonical(
                security_class="orchestration.admin",
                satisfied_by_roles=("admin_role",),
            ),
            "orchestration.user": SecurityClassBindingCanonical(
                security_class="orchestration.user",
                satisfied_by_roles=("user_role",),
            ),
        }

        semantics = build_chorus_security_class_semantics(
            chorus_id="chorus-1",
            principal_id="principal-1",
            principal_roles=("admin_role", "user_role"),
            principal_capabilities=("read_cap",),
            floor_requirements={"requires_security_class": "orchestration.admin"},
            ceiling_constraints={"forbidden_security_classes": {"orchestration.dangerous": True}},
            bindings_registry=bindings,
        )

        assert semantics.chorus_id == "chorus-1"
        assert len(semantics.bindings_registry) == 2
        assert semantics.principal_satisfaction.principal_id == "principal-1"
        assert "orchestration.admin" in semantics.principal_satisfaction.satisfies_security_classes
        assert semantics.pre_execution_validation.floor_satisfied is True
        assert semantics.pre_execution_validation.ceiling_satisfied is True
        assert len(semantics.trace_security_classes) > 0
        assert semantics.replay_security_reevaluation["new_principal_resolved"] is True
        assert "pre_execution_validation" in semantics.runtime_enforcement["enforcement_points"]

    def test_semantics_determinism_across_runs(self):
        """Test that semantics bundle is deterministic across runs."""
        bindings = {
            "orchestration.admin": SecurityClassBindingCanonical(
                security_class="orchestration.admin",
                satisfied_by_roles=("admin_role",),
            ),
        }

        sem1 = build_chorus_security_class_semantics(
            chorus_id="chorus-1",
            principal_id="principal-1",
            principal_roles=("admin_role",),
            principal_capabilities=(),
            floor_requirements={},
            ceiling_constraints={},
            bindings_registry=bindings,
        )

        sem2 = build_chorus_security_class_semantics(
            chorus_id="chorus-1",
            principal_id="principal-1",
            principal_roles=("admin_role",),
            principal_capabilities=(),
            floor_requirements={},
            ceiling_constraints={},
            bindings_registry=bindings,
        )

        assert sem1.semantics_hash == sem2.semantics_hash
