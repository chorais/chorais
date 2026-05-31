"""
X.5.6.8 — Posture Model Specifications
Tests for ValidationRule, CompatibilityRule, extended PostureModel fields,
PostureModelBinding, EffectiveIRPostureResolution, and posture validation/resolution
pipeline.
"""

from chorais.runtime.orchestration.identity_governance import (
    BehavioralProfile,
    CompatibilityDeclaration,
    CompatibilityRule,
    EffectiveIRPostureResolution,
    EthicalProfile,
    ForensicsProfile,
    LifecycleGovernanceProfile,
    PostureModel,
    PostureModelBinding,
    ValidationRule,
    default_posture_models,
    resolve_effective_ir_posture_profile,
    validate_chord_load_posture_metadata,
    validate_effective_ir_posture_metadata,
)


class TestValidationRuleType:
    def test_basic_construction(self) -> None:
        vr = ValidationRule(
            rule_id="owner_required",
            description="Owner must be specified.",
        )
        assert vr.rule_id == "owner_required"
        assert vr.description == "Owner must be specified."
        assert vr.severity == "error"
        assert vr.applies_to_surfaces == ()

    def test_applies_to_surfaces_normalized(self) -> None:
        vr = ValidationRule(
            rule_id="r1",
            description="desc",
            applies_to_surfaces=("identity", "governance", "identity"),
        )
        assert vr.applies_to_surfaces == ("governance", "identity")

    def test_severity_warning(self) -> None:
        vr = ValidationRule(
            rule_id="r2",
            description="optional check",
            severity="warning",
        )
        assert vr.severity == "warning"

    def test_invalid_severity_raises(self) -> None:
        import pytest
        with pytest.raises(ValueError, match="severity"):
            ValidationRule(rule_id="r3", description="d", severity="critical")

    def test_empty_rule_id_raises(self) -> None:
        import pytest
        with pytest.raises(ValueError, match="rule_id"):
            ValidationRule(rule_id="", description="desc")

    def test_empty_description_raises(self) -> None:
        import pytest
        with pytest.raises(ValueError, match="description"):
            ValidationRule(rule_id="r4", description="")


class TestCompatibilityRuleType:
    def test_basic_construction(self) -> None:
        cr = CompatibilityRule(
            rule_id="posture_decl",
            description="Components must declare posture.",
            compatible_postures=("raise-aligned@1.0",),
        )
        assert cr.rule_id == "posture_decl"
        assert cr.compatible_postures == ("raise-aligned@1.0",)
        assert cr.required_provider_capabilities == ()
        assert cr.required_plugin_interfaces == ()

    def test_provider_capabilities_normalized(self) -> None:
        cr = CompatibilityRule(
            rule_id="prov",
            description="d",
            required_provider_capabilities=("explainability", "auditability", "explainability"),
        )
        assert cr.required_provider_capabilities == ("auditability", "explainability")

    def test_plugin_interfaces_normalized(self) -> None:
        cr = CompatibilityRule(
            rule_id="plug",
            description="d",
            required_plugin_interfaces=("audit", "trace", "audit"),
        )
        assert cr.required_plugin_interfaces == ("audit", "trace")

    def test_postures_normalized_sorted(self) -> None:
        cr = CompatibilityRule(
            rule_id="multi",
            description="d",
            compatible_postures=("raise-aligned@1.0", "chorais@1.0.0", "raise-aligned@1.0"),
        )
        assert cr.compatible_postures == ("chorais@1.0.0", "raise-aligned@1.0")

    def test_empty_rule_id_raises(self) -> None:
        import pytest
        with pytest.raises(ValueError, match="rule_id"):
            CompatibilityRule(rule_id="", description="d")


class TestPostureModelExtendedFields:
    def test_chorais_has_empty_required_fields(self) -> None:
        models = default_posture_models()
        m = models["chorais@1.0.0"]
        assert m.required_behavioral_fields == ()
        assert m.required_lifecycle_fields == ()
        assert m.required_forensics_fields == ()
        assert m.required_ethics_fields == ()
        assert m.compatibility_rules == ()

    def test_raise_aligned_has_required_behavioral_fields(self) -> None:
        models = default_posture_models()
        m = models["raise-aligned@1.0"]
        assert "drift_detection" in m.required_behavioral_fields
        assert "confidence_thresholds" in m.required_behavioral_fields
        assert "tool_constraints" in m.required_behavioral_fields
        assert "circuit_breakers" in m.required_behavioral_fields
        assert "human_override" in m.required_behavioral_fields
        assert "risk_score" in m.required_behavioral_fields

    def test_raise_aligned_has_required_lifecycle_fields(self) -> None:
        models = default_posture_models()
        m = models["raise-aligned@1.0"]
        assert "provision" in m.required_lifecycle_fields
        assert "recertification" in m.required_lifecycle_fields
        assert "expiry" in m.required_lifecycle_fields
        assert "ownership" in m.required_lifecycle_fields
        assert "purpose_drift" in m.required_lifecycle_fields

    def test_raise_aligned_has_required_forensics_fields(self) -> None:
        models = default_posture_models()
        m = models["raise-aligned@1.0"]
        assert "snapshot" in m.required_forensics_fields
        assert "chain_of_custody" in m.required_forensics_fields
        assert "trace_retention" in m.required_forensics_fields
        assert "audit_trail" in m.required_forensics_fields
        assert "incident_response" in m.required_forensics_fields

    def test_raise_aligned_has_required_ethics_fields(self) -> None:
        models = default_posture_models()
        m = models["raise-aligned@1.0"]
        assert "ethical_posture" in m.required_ethics_fields
        assert "bias_audit" in m.required_ethics_fields
        assert "transparency" in m.required_ethics_fields
        assert "human_in_loop" in m.required_ethics_fields
        assert "governance_committee" in m.required_ethics_fields
        assert "kpi" in m.required_ethics_fields

    def test_raise_aligned_has_compatibility_rules(self) -> None:
        models = default_posture_models()
        m = models["raise-aligned@1.0"]
        assert len(m.compatibility_rules) == 2
        rule_ids = {r.rule_id for r in m.compatibility_rules}
        assert "raise_aligned_posture_declaration" in rule_ids
        assert "raise_aligned_provider_explainability" in rule_ids

    def test_raise_aligned_posture_decl_rule(self) -> None:
        models = default_posture_models()
        m = models["raise-aligned@1.0"]
        decl_rule = next(
            r for r in m.compatibility_rules if r.rule_id == "raise_aligned_posture_declaration"
        )
        assert "raise-aligned@1.0" in decl_rule.compatible_postures

    def test_raise_aligned_provider_explainability_rule(self) -> None:
        models = default_posture_models()
        m = models["raise-aligned@1.0"]
        prov_rule = next(
            r for r in m.compatibility_rules if r.rule_id == "raise_aligned_provider_explainability"
        )
        assert "explainability" in prov_rule.required_provider_capabilities

    def test_posture_model_custom_required_fields_normalized(self) -> None:
        m = PostureModel(
            name="custom",
            version="1.0",
            required_behavioral_fields=("drift_detection", "risk_score", "drift_detection"),
            required_lifecycle_fields=("expiry", "provision"),
        )
        assert m.required_behavioral_fields == ("drift_detection", "risk_score")
        assert m.required_lifecycle_fields == ("expiry", "provision")


class TestPostureModelBinding:
    def test_builds_from_chorais_model(self) -> None:
        models = default_posture_models()
        m = models["chorais@1.0.0"]
        from chorais.runtime.orchestration.identity_governance import _build_posture_model_binding
        b = _build_posture_model_binding(m)
        assert b.model_id == "chorais@1.0.0"
        assert b.required_behavioral_fields == ()
        assert b.required_lifecycle_fields == ()
        assert b.compatibility_rules_count == 0
        assert b.declarative_only is True
        assert b.binding_hash != ""

    def test_builds_from_raise_aligned_model(self) -> None:
        models = default_posture_models()
        m = models["raise-aligned@1.0"]
        from chorais.runtime.orchestration.identity_governance import _build_posture_model_binding
        b = _build_posture_model_binding(m)
        assert b.model_id == "raise-aligned@1.0"
        assert len(b.required_behavioral_fields) == 6
        assert len(b.required_lifecycle_fields) == 5
        assert len(b.required_forensics_fields) == 5
        assert len(b.required_ethics_fields) == 6
        assert b.compatibility_rules_count == 2
        assert b.declarative_only is True

    def test_binding_hash_deterministic(self) -> None:
        models = default_posture_models()
        m = models["raise-aligned@1.0"]
        from chorais.runtime.orchestration.identity_governance import _build_posture_model_binding
        b1 = _build_posture_model_binding(m)
        b2 = _build_posture_model_binding(m)
        assert b1.binding_hash == b2.binding_hash


class TestValidateChordLoadPostureMetadata:
    def test_chorais_permissive_no_profiles_passes(self) -> None:
        result = validate_chord_load_posture_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="config",
        )
        assert result.is_valid
        assert result.stage == "chord_load_posture"

    def test_placement_not_config_fails(self) -> None:
        result = validate_chord_load_posture_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="directive",
        )
        assert not result.is_valid
        assert "posture_metadata_must_be_in_config_block" in result.errors

    def test_unknown_posture_model_fails(self) -> None:
        result = validate_chord_load_posture_metadata(
            selected_posture_model="unknown@9.9.9",
            placement_surface="config",
        )
        assert not result.is_valid
        assert any("unknown_posture_model" in e for e in result.errors)

    def test_raise_aligned_missing_behavioral_profile_fails(self) -> None:
        result = validate_chord_load_posture_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="config",
            # behavioral_profile=None (default)
        )
        assert not result.is_valid
        assert any("required_behavioral_field_missing" in e for e in result.errors)

    def test_raise_aligned_all_surfaces_passes(self) -> None:
        compat = CompatibilityDeclaration(compatible_postures=("raise-aligned@1.0",))
        result = validate_chord_load_posture_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="config",
            behavioral_profile=BehavioralProfile(),
            lifecycle_governance_profile=LifecycleGovernanceProfile(),
            forensics_profile=ForensicsProfile(),
            ethical_profile=EthicalProfile(),
            compatibility=compat,
        )
        assert result.is_valid

    def test_raise_aligned_compat_rule_no_declaration_fails(self) -> None:
        result = validate_chord_load_posture_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="config",
            behavioral_profile=BehavioralProfile(),
            lifecycle_governance_profile=LifecycleGovernanceProfile(),
            forensics_profile=ForensicsProfile(),
            ethical_profile=EthicalProfile(),
            compatibility=None,
        )
        assert not result.is_valid
        assert any("compatibility_declaration_required_for_rule" in e for e in result.errors)

    def test_raise_aligned_compat_rule_wrong_posture_fails(self) -> None:
        compat = CompatibilityDeclaration(compatible_postures=("chorais@1.0.0",))
        result = validate_chord_load_posture_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="config",
            behavioral_profile=BehavioralProfile(),
            lifecycle_governance_profile=LifecycleGovernanceProfile(),
            forensics_profile=ForensicsProfile(),
            ethical_profile=EthicalProfile(),
            compatibility=compat,
        )
        assert not result.is_valid
        assert any("compatibility_rule_posture_declaration_missing" in e for e in result.errors)


class TestValidateEffectiveIRPostureMetadata:
    def test_chorais_no_profiles_passes(self) -> None:
        result = validate_effective_ir_posture_metadata(
            selected_posture_model="chorais@1.0.0",
        )
        assert result.is_valid
        assert result.stage == "effective_ir_posture"

    def test_raise_aligned_all_surfaces_passes(self) -> None:
        compat = CompatibilityDeclaration(compatible_postures=("raise-aligned@1.0",))
        result = validate_effective_ir_posture_metadata(
            selected_posture_model="raise-aligned@1.0",
            behavioral_profile=BehavioralProfile(),
            lifecycle_governance_profile=LifecycleGovernanceProfile(),
            forensics_profile=ForensicsProfile(),
            ethical_profile=EthicalProfile(),
            compatibility=compat,
        )
        assert result.is_valid

    def test_raise_aligned_missing_forensics_fails(self) -> None:
        compat = CompatibilityDeclaration(compatible_postures=("raise-aligned@1.0",))
        result = validate_effective_ir_posture_metadata(
            selected_posture_model="raise-aligned@1.0",
            behavioral_profile=BehavioralProfile(),
            lifecycle_governance_profile=LifecycleGovernanceProfile(),
            forensics_profile=None,
            ethical_profile=EthicalProfile(),
            compatibility=compat,
        )
        assert not result.is_valid
        assert any("required_forensics_field_missing" in e for e in result.errors)
        # Also chain completeness check
        assert "forensics_profile_required_for_raise_aligned_posture" in result.errors

    def test_raise_aligned_missing_ethics_fails(self) -> None:
        compat = CompatibilityDeclaration(compatible_postures=("raise-aligned@1.0",))
        result = validate_effective_ir_posture_metadata(
            selected_posture_model="raise-aligned@1.0",
            behavioral_profile=BehavioralProfile(),
            lifecycle_governance_profile=LifecycleGovernanceProfile(),
            forensics_profile=ForensicsProfile(),
            ethical_profile=None,
            compatibility=compat,
        )
        assert not result.is_valid
        assert "ethical_profile_required_for_raise_aligned_posture" in result.errors

    def test_unknown_posture_model_fails(self) -> None:
        result = validate_effective_ir_posture_metadata(
            selected_posture_model="mystery@99",
        )
        assert not result.is_valid
        assert any("unknown_posture_model" in e for e in result.errors)


class TestResolveEffectiveIRPostureProfile:
    def test_chorais_minimal_resolution(self) -> None:
        result = resolve_effective_ir_posture_profile(
            selected_posture_model="chorais@1.0.0",
            merged_layers=("persona",),
        )
        assert isinstance(result, EffectiveIRPostureResolution)
        assert result.selected_posture_model == "chorais@1.0.0"
        assert result.validation.is_valid
        assert result.required_fields_satisfied == ()
        assert result.required_fields_missing == ()
        assert result.compatibility_rules_checked == 0
        assert result.merged_layers == ("persona",)

    def test_raise_aligned_all_surfaces_satisfied(self) -> None:
        compat = CompatibilityDeclaration(compatible_postures=("raise-aligned@1.0",))
        result = resolve_effective_ir_posture_profile(
            selected_posture_model="raise-aligned@1.0",
            behavioral_profile=BehavioralProfile(),
            lifecycle_governance_profile=LifecycleGovernanceProfile(),
            forensics_profile=ForensicsProfile(),
            ethical_profile=EthicalProfile(),
            compatibility=compat,
            merged_layers=("persona", "cluster"),
        )
        assert result.validation.is_valid
        assert len(result.required_fields_satisfied) == 22  # 6+5+5+6
        assert result.required_fields_missing == ()
        assert result.compatibility_rules_checked == 2
        assert "persona" in result.merged_layers
        assert "cluster" in result.merged_layers

    def test_raise_aligned_no_surfaces_has_missing_fields(self) -> None:
        result = resolve_effective_ir_posture_profile(
            selected_posture_model="raise-aligned@1.0",
        )
        assert not result.validation.is_valid
        # All 22 fields (6 behavioral + 5 lifecycle + 5 forensics + 6 ethics) should be missing
        assert len(result.required_fields_missing) == 22
        assert result.required_fields_satisfied == ()

    def test_raise_aligned_partial_surfaces_tracks_satisfaction(self) -> None:
        compat = CompatibilityDeclaration(compatible_postures=("raise-aligned@1.0",))
        result = resolve_effective_ir_posture_profile(
            selected_posture_model="raise-aligned@1.0",
            behavioral_profile=BehavioralProfile(),
            lifecycle_governance_profile=LifecycleGovernanceProfile(),
            # forensics and ethics absent
            compatibility=compat,
        )
        # 6 behavioral + 5 lifecycle satisfied, 5 forensics + 6 ethics missing
        assert len(result.required_fields_satisfied) == 11
        assert len(result.required_fields_missing) == 11
        assert not result.validation.is_valid

    def test_resolution_field_names_prefixed(self) -> None:
        result = resolve_effective_ir_posture_profile(
            selected_posture_model="raise-aligned@1.0",
            behavioral_profile=BehavioralProfile(),
        )
        behavioral_satisfied = [f for f in result.required_fields_satisfied if f.startswith("behavioral.")]
        assert len(behavioral_satisfied) == 6
        lifecycle_missing = [f for f in result.required_fields_missing if f.startswith("lifecycle.")]
        assert len(lifecycle_missing) == 5

    def test_unknown_posture_model_returns_invalid_resolution(self) -> None:
        result = resolve_effective_ir_posture_profile(
            selected_posture_model="nosuchposture@0.0.1",
        )
        assert not result.validation.is_valid
        assert any("unknown_posture_model" in e for e in result.validation.errors)

    def test_posture_model_binding_in_resolution(self) -> None:
        result = resolve_effective_ir_posture_profile(
            selected_posture_model="raise-aligned@1.0",
            behavioral_profile=BehavioralProfile(),
            lifecycle_governance_profile=LifecycleGovernanceProfile(),
            forensics_profile=ForensicsProfile(),
            ethical_profile=EthicalProfile(),
            compatibility=CompatibilityDeclaration(compatible_postures=("raise-aligned@1.0",)),
        )
        assert result.posture_model_binding.model_id == "raise-aligned@1.0"
        assert result.posture_model_binding.declarative_only is True
        assert result.posture_model_binding.binding_hash != ""

    def test_resolution_hash_is_deterministic(self) -> None:
        compat = CompatibilityDeclaration(compatible_postures=("raise-aligned@1.0",))
        r1 = resolve_effective_ir_posture_profile(
            selected_posture_model="raise-aligned@1.0",
            behavioral_profile=BehavioralProfile(),
            lifecycle_governance_profile=LifecycleGovernanceProfile(),
            forensics_profile=ForensicsProfile(),
            ethical_profile=EthicalProfile(),
            compatibility=compat,
        )
        r2 = resolve_effective_ir_posture_profile(
            selected_posture_model="raise-aligned@1.0",
            behavioral_profile=BehavioralProfile(),
            lifecycle_governance_profile=LifecycleGovernanceProfile(),
            forensics_profile=ForensicsProfile(),
            ethical_profile=EthicalProfile(),
            compatibility=compat,
        )
        assert r1.resolution_hash == r2.resolution_hash


class TestPostureModelDefaultValues:
    def test_chorais_default_values_preserved(self) -> None:
        models = default_posture_models()
        m = models["chorais@1.0.0"]
        assert m.default_values["identity"]["kind"] == "agent"
        assert m.default_values["governance"]["risk_class"] == "low"
        assert m.default_values["behavioral"]["risk_score"] == 0

    def test_raise_aligned_default_values_preserved(self) -> None:
        models = default_posture_models()
        m = models["raise-aligned@1.0"]
        assert m.default_values["governance"]["risk_class"] == "medium"
        assert m.default_values["governance"]["impact_class"] == "medium"
        assert m.default_values["governance"]["explainability"] == "basic"
        assert m.default_values["governance"]["auditability"] == "partial"
        assert m.default_values["behavioral"]["risk_score"] == 2

    def test_raise_aligned_validation_rules_all_present(self) -> None:
        models = default_posture_models()
        m = models["raise-aligned@1.0"]
        expected_rules = {
            "owner_required",
            "purpose_required",
            "lifecycle_required",
            "scopes_explicit_required",
            "governance_profile_required",
            "behavioral_profile_required",
            "forensics_profile_required",
            "ethical_profile_required",
            "compatibility_profile_required",
        }
        for rule in expected_rules:
            assert rule in m.validation_rules, f"Missing rule: {rule}"
