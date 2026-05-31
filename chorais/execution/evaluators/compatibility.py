"""X.8.2.G — Compatibility Evaluator canonicalization.

Defines the canonical compatibility evaluator as the fifth evaluator in the
X.8.2.B pipeline ordering.

Responsibilities:
- capability compatibility checks
- scena step compatibility checks
- parameter compatibility checks
- metadata compatibility checks
- version compatibility checks
- federated compatibility checks
- lifecycle compatibility checks
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Mapping

from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
    EvaluatorSubject,
)


@dataclass(frozen=True, slots=True)
class CompatibilityPolicy:
    """Static compatibility defaults used by CompatibilityEvaluator."""

    blocked_lifecycle_states_for_execution: frozenset[str] = field(
        default_factory=lambda: frozenset({"ARCHIVED", "PURGED"})
    )
    conditionally_blocked_lifecycle_states_for_execution: frozenset[str] = field(
        default_factory=lambda: frozenset({"FAILED"})
    )


class CompatibilityEvaluator(BaseEvaluator):
    """Canonical compatibility evaluator (X.8.2.G)."""

    evaluator_name: ClassVar[str] = "compatibility"

    def __init__(self, *, policy: CompatibilityPolicy | None = None) -> None:
        self._policy = policy or CompatibilityPolicy()

    def evaluate(
        self,
        *,
        subject: EvaluatorSubject,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        diagnostics: list[EvaluatorDiagnostic] = []

        compatibility = self._as_map(metadata.metadata_extensions.get("compatibility_contract"))
        if not compatibility:
            diagnostics.append(
                self._diag(
                    code="X7CP01",
                    severity=EvaluatorSeverity.ERROR,
                    message="Missing compatibility_contract metadata",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        malformed = self._validate_contract_shape(compatibility, subject)
        diagnostics.extend(malformed)
        if malformed:
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if not isinstance(subject, Mapping):
            diagnostics.append(
                self._diag(
                    code="X7CP02",
                    severity=EvaluatorSeverity.ERROR,
                    message="Compatibility subject must be a mapping",
                    subject=subject,
                    details={"subject_type": type(subject).__name__},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        operation = str(subject.get("operation", compatibility.get("operation", "registry_resolution"))).strip()
        operation = operation or "registry_resolution"

        # 1) Capability compatibility.
        required_caps = self._as_str_set(compatibility.get("required_capabilities"))
        provided_caps = self._resolve_provided_capabilities(subject, metadata, compatibility)
        missing_caps = sorted(cap for cap in required_caps if cap not in provided_caps)
        if missing_caps:
            diagnostics.append(
                self._diag(
                    code="X7CP10",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Required capabilities are missing",
                    subject=subject,
                    details={"missing_capabilities": missing_caps},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        cap_version_rules = self._as_map(compatibility.get("capability_version_rules"))
        if cap_version_rules:
            capability_versions = self._resolve_capability_versions(subject, metadata, compatibility)
            for capability, minimum_version in cap_version_rules.items():
                cap = str(capability).strip()
                min_v = str(minimum_version).strip()
                cur_v = capability_versions.get(cap, "")
                if cap and min_v and (not cur_v or self._compare_versions(cur_v, min_v) < 0):
                    diagnostics.append(
                        self._diag(
                            code="X7CP11",
                            severity=EvaluatorSeverity.BLOCK,
                            message="Capability version is incompatible with required minimum",
                            subject=subject,
                            details={"capability": cap, "required": min_v, "found": cur_v},
                        )
                    )
                    return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        deprecated_capabilities = self._as_str_set(compatibility.get("deprecation_rules", {}).get("deprecated_capabilities"))
        allow_deprecated_capabilities = bool(
            self._as_map(compatibility.get("deprecation_rules")).get("allow_deprecated_capabilities", False)
        )
        intersect_deprecated = sorted(cap for cap in provided_caps if cap in deprecated_capabilities)
        if intersect_deprecated and not allow_deprecated_capabilities:
            diagnostics.append(
                self._diag(
                    code="X7CP12",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Deprecated capabilities are disallowed",
                    subject=subject,
                    details={"deprecated_capabilities": intersect_deprecated},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))
        if intersect_deprecated and allow_deprecated_capabilities:
            diagnostics.append(
                self._diag(
                    code="X7CP70",
                    severity=EvaluatorSeverity.WARN,
                    message="Deprecated capabilities were used under explicit allow rule",
                    subject=subject,
                    details={"deprecated_capabilities": intersect_deprecated},
                )
            )

        # 2) Scena step compatibility.
        step_rules = self._as_map(compatibility.get("scena_step_compatibility_rules"))
        steps = subject.get("scena_steps", [])
        if steps is None:
            steps = []
        if not isinstance(steps, (list, tuple)):
            diagnostics.append(
                self._diag(
                    code="X7CP20",
                    severity=EvaluatorSeverity.ERROR,
                    message="scena_steps must be a sequence",
                    subject=subject,
                    details={"scena_steps_type": type(steps).__name__},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        provider_caps = self._as_str_set(subject.get("provider_capabilities"))
        persona_caps = self._as_str_set(subject.get("persona_capabilities"))
        pipe_caps = self._as_str_set(subject.get("pipe_capabilities"))
        execution_env = self._as_map(subject.get("execution_environment"))

        for idx, step_any in enumerate(steps):
            if not isinstance(step_any, Mapping):
                diagnostics.append(
                    self._diag(
                        code="X7CP21",
                        severity=EvaluatorSeverity.ERROR,
                        message="Each scena step must be a mapping",
                        subject=subject,
                        details={"step_index": idx, "step_type": type(step_any).__name__},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))
            step = step_any

            if bool(step.get("requires_streaming", False)) and "streaming" not in provider_caps:
                diagnostics.append(
                    self._diag(
                        code="X7CP22",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Step requires streaming but provider does not support it",
                        subject=subject,
                        details={"step_index": idx},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if bool(step.get("requires_multi_turn_memory", False)) and "multi_turn_memory" not in persona_caps:
                diagnostics.append(
                    self._diag(
                        code="X7CP23",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Step requires multi-turn memory but persona does not support it",
                        subject=subject,
                        details={"step_index": idx},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            required_pipe_type = str(step.get("required_pipe_data_type", "")).strip().lower()
            if required_pipe_type and required_pipe_type not in pipe_caps:
                diagnostics.append(
                    self._diag(
                        code="X7CP24",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Step requires unsupported pipe data type",
                        subject=subject,
                        details={"step_index": idx, "required_pipe_data_type": required_pipe_type},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if bool(step.get("requires_gpu", False)) and not bool(execution_env.get("gpu_available", False)):
                diagnostics.append(
                    self._diag(
                        code="X7CP25",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Step requires GPU but execution context is not GPU-capable",
                        subject=subject,
                        details={"step_index": idx},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            required_context_caps = self._as_str_set(step.get("required_execution_context_capabilities"))
            context_caps = self._as_str_set(execution_env.get("capabilities"))
            missing_context_caps = sorted(cap for cap in required_context_caps if cap not in context_caps)
            if missing_context_caps:
                diagnostics.append(
                    self._diag(
                        code="X7CP26",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Step requires execution context capabilities that are unavailable",
                        subject=subject,
                        details={"step_index": idx, "missing_context_capabilities": missing_context_caps},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            # Optional category-level step compatibility gating from contract.
            required_step_caps = self._as_str_set(step_rules.get("required_step_capabilities"))
            if required_step_caps:
                missing_step_caps = sorted(cap for cap in required_step_caps if cap not in self._as_str_set(step.get("capabilities")))
                if missing_step_caps:
                    diagnostics.append(
                        self._diag(
                            code="X7CP27",
                            severity=EvaluatorSeverity.BLOCK,
                            message="Step capabilities do not satisfy compatibility contract",
                            subject=subject,
                            details={"step_index": idx, "missing_step_capabilities": missing_step_caps},
                        )
                    )
                    return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 3) Parameter compatibility.
        parameters = self._as_map(subject.get("scena_parameters"))
        parameter_rules = self._as_map(compatibility.get("scena_parameter_compatibility_rules"))

        required_params = self._as_map(parameter_rules.get("required_parameters"))
        for name, expected_type in required_params.items():
            param_name = str(name).strip()
            if param_name and param_name not in parameters:
                diagnostics.append(
                    self._diag(
                        code="X7CP30",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Missing required scena parameter",
                        subject=subject,
                        details={"parameter": param_name},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if param_name and not self._is_type_compatible(parameters.get(param_name), str(expected_type)):
                diagnostics.append(
                    self._diag(
                        code="X7CP31",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Scena parameter type is incompatible",
                        subject=subject,
                        details={"parameter": param_name, "expected_type": str(expected_type)},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        disallowed_params = self._as_str_set(parameter_rules.get("disallowed_parameters"))
        for name in sorted(disallowed_params):
            if name in parameters:
                diagnostics.append(
                    self._diag(
                        code="X7CP32",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Scena parameter is explicitly disallowed",
                        subject=subject,
                        details={"parameter": name},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 4) Metadata compatibility.
        metadata_rules = self._as_map(compatibility.get("metadata_compatibility_rules"))
        scena_meta = self._as_map(subject.get("scena_metadata"))
        provider_meta = self._as_map(subject.get("provider_metadata"))
        persona_meta = self._as_map(subject.get("persona_metadata"))
        pipe_meta = self._as_map(subject.get("pipe_metadata"))
        federated_meta = self._as_map(subject.get("federated_metadata"))

        must_match_fields = self._as_str_set(metadata_rules.get("must_match_fields"))
        for field_name in sorted(must_match_fields):
            s_val = scena_meta.get(field_name)
            p_val = provider_meta.get(field_name)
            if s_val is not None and p_val is not None and s_val != p_val:
                diagnostics.append(
                    self._diag(
                        code="X7CP40",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Scena metadata contradicts provider metadata",
                        subject=subject,
                        details={"field": field_name, "scena": s_val, "provider": p_val},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        contradiction_pairs = metadata_rules.get("contradiction_pairs")
        if contradiction_pairs is not None and not isinstance(contradiction_pairs, (list, tuple)):
            diagnostics.append(
                self._diag(
                    code="X7CP41",
                    severity=EvaluatorSeverity.ERROR,
                    message="contradiction_pairs must be a sequence",
                    subject=subject,
                    details={"contradiction_pairs_type": type(contradiction_pairs).__name__},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))
        for pair in contradiction_pairs or []:
            if not isinstance(pair, Mapping):
                diagnostics.append(
                    self._diag(
                        code="X7CP42",
                        severity=EvaluatorSeverity.ERROR,
                        message="Each contradiction pair must be a mapping",
                        subject=subject,
                        details={"pair_type": type(pair).__name__},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))
            field_name = str(pair.get("field", "")).strip()
            left_scope = str(pair.get("left_scope", "")).strip().lower()
            right_scope = str(pair.get("right_scope", "")).strip().lower()
            if not field_name or not left_scope or not right_scope:
                continue
            left_val = self._scope_meta(left_scope, scena_meta, provider_meta, persona_meta, pipe_meta, federated_meta).get(field_name)
            right_val = self._scope_meta(right_scope, scena_meta, provider_meta, persona_meta, pipe_meta, federated_meta).get(field_name)
            if left_val is not None and right_val is not None and left_val != right_val:
                diagnostics.append(
                    self._diag(
                        code="X7CP43",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Metadata contradiction detected",
                        subject=subject,
                        details={"field": field_name, "left_scope": left_scope, "right_scope": right_scope},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 5) Version compatibility.
        version_rules = self._as_map(compatibility.get("version_compatibility_rules"))
        provider_version = str(subject.get("provider_version", "")).strip()
        persona_version = str(subject.get("persona_version", "")).strip()
        pipe_version = str(subject.get("pipe_version", "")).strip()
        scena_version = str(subject.get("scena_version", "")).strip()
        federated_version = str(subject.get("federated_version", "")).strip()

        min_provider = str(version_rules.get("min_provider_version", "")).strip()
        if min_provider and provider_version and self._compare_versions(provider_version, min_provider) < 0:
            diagnostics.append(
                self._diag(
                    code="X7CP50",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Provider version is below compatibility minimum",
                    subject=subject,
                    details={"provider_version": provider_version, "min_provider_version": min_provider},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        min_persona = str(version_rules.get("min_persona_version", "")).strip()
        if min_persona and persona_version and self._compare_versions(persona_version, min_persona) < 0:
            diagnostics.append(
                self._diag(
                    code="X7CP51",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Persona version is below compatibility minimum",
                    subject=subject,
                    details={"persona_version": persona_version, "min_persona_version": min_persona},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        min_pipe = str(version_rules.get("min_pipe_version", "")).strip()
        if min_pipe and pipe_version and self._compare_versions(pipe_version, min_pipe) < 0:
            diagnostics.append(
                self._diag(
                    code="X7CP52",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Pipe version is below compatibility minimum",
                    subject=subject,
                    details={"pipe_version": pipe_version, "min_pipe_version": min_pipe},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        require_scena_provider_major_match = bool(version_rules.get("require_scena_provider_major_match", False))
        if require_scena_provider_major_match and scena_version and provider_version:
            if self._major_version(scena_version) != self._major_version(provider_version):
                diagnostics.append(
                    self._diag(
                        code="X7CP53",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Scena and provider major versions are incompatible",
                        subject=subject,
                        details={"scena_version": scena_version, "provider_version": provider_version},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        deprecated_versions = self._as_map(self._as_map(compatibility.get("deprecation_rules")).get("deprecated_versions"))
        allow_deprecated_versions = bool(self._as_map(compatibility.get("deprecation_rules")).get("allow_deprecated_versions", False))
        if provider_version and provider_version == str(deprecated_versions.get("provider", "")).strip() and not allow_deprecated_versions:
            diagnostics.append(
                self._diag(
                    code="X7CP54",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Deprecated provider version is disallowed",
                    subject=subject,
                    details={"provider_version": provider_version},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 6) Federated compatibility.
        federated_rules = self._as_map(compatibility.get("federated_compatibility_rules"))
        is_federated = bool(subject.get("is_federated", False))
        if is_federated and not bool(federated_rules.get("allow_federated_assets", False)):
            diagnostics.append(
                self._diag(
                    code="X7CP60",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Federated assets are disallowed by compatibility policy",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        required_federated_caps = self._as_str_set(federated_rules.get("required_federated_capabilities"))
        federated_caps = self._as_str_set(subject.get("federated_capabilities"))
        missing_fed_caps = sorted(cap for cap in required_federated_caps if cap not in federated_caps)
        if missing_fed_caps:
            diagnostics.append(
                self._diag(
                    code="X7CP61",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Federated capabilities are incompatible",
                    subject=subject,
                    details={"missing_federated_capabilities": missing_fed_caps},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        require_version_prefix_match = bool(federated_rules.get("require_version_prefix_match", False))
        if require_version_prefix_match and provider_version and federated_version:
            if self._major_version(provider_version) != self._major_version(federated_version):
                diagnostics.append(
                    self._diag(
                        code="X7CP62",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Federated version is incompatible with local provider version",
                        subject=subject,
                        details={"provider_version": provider_version, "federated_version": federated_version},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 7) Lifecycle compatibility.
        lifecycle = self._as_map(metadata.lifecycle_metadata)
        state = str(lifecycle.get("state", "")).strip().upper()

        if operation == "scena_execution" and state in self._policy.blocked_lifecycle_states_for_execution:
            diagnostics.append(
                self._diag(
                    code="X7CP63",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Lifecycle state is incompatible with execution",
                    subject=subject,
                    details={"state": state},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        allow_failed_execution = bool(compatibility.get("allow_failed_execution", False))
        if (
            operation == "scena_execution"
            and state in self._policy.conditionally_blocked_lifecycle_states_for_execution
            and not allow_failed_execution
        ):
            diagnostics.append(
                self._diag(
                    code="X7CP64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="FAILED lifecycle state cannot execute without explicit override",
                    subject=subject,
                    details={"state": state},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if bool(subject.get("compatibility_ambiguous", False)):
            diagnostics.append(
                self._diag(
                    code="X7CP65",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Ambiguous compatibility state detected",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        env_rules = self._as_map(compatibility.get("environment_compatibility_rules"))
        required_env = self._as_str_set(env_rules.get("required_execution_capabilities"))
        env_caps = self._as_str_set(execution_env.get("capabilities"))
        missing_env = sorted(cap for cap in required_env if cap not in env_caps)
        if missing_env:
            diagnostics.append(
                self._diag(
                    code="X7CP66",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Execution environment is incompatible",
                    subject=subject,
                    details={"missing_execution_capabilities": missing_env},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        diagnostics.append(
            self._diag(
                code="X7CP90",
                severity=EvaluatorSeverity.INFO,
                message="Compatibility evaluation passed",
                subject=subject,
                details={"operation": operation, "posture": context.posture.strip().lower()},
            )
        )

        return EvaluatorResult(allowed=True, diagnostics=tuple(diagnostics))

    def _validate_contract_shape(
        self,
        compatibility: Mapping[str, Any],
        subject: EvaluatorSubject,
    ) -> list[EvaluatorDiagnostic]:
        diagnostics: list[EvaluatorDiagnostic] = []
        required_fields = (
            "required_capabilities",
            "provided_capabilities",
            "scena_step_compatibility_rules",
            "persona_provider_compatibility_rules",
            "pipe_provider_compatibility_rules",
            "persona_pipe_compatibility_rules",
            "scena_parameter_compatibility_rules",
            "federated_compatibility_rules",
            "version_compatibility_rules",
            "deprecation_rules",
            "environment_compatibility_rules",
        )
        missing = [field for field in required_fields if field not in compatibility]
        if missing:
            diagnostics.append(
                self._diag(
                    code="X7CP03",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed compatibility metadata: missing required fields",
                    subject=subject,
                    details={"missing_fields": missing},
                )
            )

        map_fields = (
            "scena_step_compatibility_rules",
            "persona_provider_compatibility_rules",
            "pipe_provider_compatibility_rules",
            "persona_pipe_compatibility_rules",
            "scena_parameter_compatibility_rules",
            "federated_compatibility_rules",
            "version_compatibility_rules",
            "deprecation_rules",
            "environment_compatibility_rules",
        )
        for field_name in map_fields:
            if field_name in compatibility and not isinstance(compatibility.get(field_name), Mapping):
                diagnostics.append(
                    self._diag(
                        code="X7CP04",
                        severity=EvaluatorSeverity.ERROR,
                        message="Malformed compatibility metadata: field must be a mapping",
                        subject=subject,
                        details={"field": field_name, "field_type": type(compatibility.get(field_name)).__name__},
                    )
                )

        list_fields = ("required_capabilities", "provided_capabilities")
        for field_name in list_fields:
            if field_name in compatibility and not isinstance(compatibility.get(field_name), (list, tuple, set, frozenset)):
                diagnostics.append(
                    self._diag(
                        code="X7CP05",
                        severity=EvaluatorSeverity.ERROR,
                        message="Malformed compatibility metadata: capabilities fields must be sequences",
                        subject=subject,
                        details={"field": field_name, "field_type": type(compatibility.get(field_name)).__name__},
                    )
                )

        return diagnostics

    @staticmethod
    def _as_map(value: Any) -> Mapping[str, Any]:
        return value if isinstance(value, Mapping) else {}

    @staticmethod
    def _as_str_set(value: Any) -> frozenset[str]:
        if not isinstance(value, (list, tuple, set, frozenset)):
            return frozenset()
        return frozenset(str(v).strip().lower() for v in value if str(v).strip())

    @staticmethod
    def _is_type_compatible(value: Any, expected_type: str) -> bool:
        expected = expected_type.strip().lower()
        if not expected:
            return True
        type_map: dict[str, tuple[type, ...]] = {
            "str": (str,),
            "string": (str,),
            "int": (int,),
            "integer": (int,),
            "float": (float, int),
            "bool": (bool,),
            "boolean": (bool,),
            "dict": (dict,),
            "mapping": (dict,),
            "list": (list, tuple),
            "sequence": (list, tuple),
        }
        allowed = type_map.get(expected)
        if allowed is None:
            return True
        return isinstance(value, allowed)

    @staticmethod
    def _scope_meta(
        scope: str,
        scena_meta: Mapping[str, Any],
        provider_meta: Mapping[str, Any],
        persona_meta: Mapping[str, Any],
        pipe_meta: Mapping[str, Any],
        federated_meta: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        if scope == "scena":
            return scena_meta
        if scope == "provider":
            return provider_meta
        if scope == "persona":
            return persona_meta
        if scope == "pipe":
            return pipe_meta
        if scope == "federated":
            return federated_meta
        return {}

    def _resolve_provided_capabilities(
        self,
        subject: Mapping[str, Any],
        metadata: EvaluatorMetadata,
        compatibility: Mapping[str, Any],
    ) -> frozenset[str]:
        from_subject = self._as_str_set(subject.get("provided_capabilities"))
        if from_subject:
            return from_subject
        by_contract = self._as_str_set(compatibility.get("provided_capabilities"))
        from_metadata = self._as_str_set(metadata.capability_contracts.get("provided_capabilities"))
        return frozenset(set(by_contract) | set(from_subject) | set(from_metadata))

    def _resolve_capability_versions(
        self,
        subject: Mapping[str, Any],
        metadata: EvaluatorMetadata,
        compatibility: Mapping[str, Any],
    ) -> dict[str, str]:
        versions: dict[str, str] = {}
        for source in (
            self._as_map(compatibility.get("capability_versions")),
            self._as_map(subject.get("capability_versions")),
            self._as_map(metadata.capability_contracts.get("capability_versions")),
        ):
            for key, value in source.items():
                versions[str(key).strip()] = str(value).strip()
        return versions

    @staticmethod
    def _major_version(version: str) -> int:
        cleaned = version.strip().lstrip("vV")
        if not cleaned:
            return 0
        head = cleaned.split(".", 1)[0]
        digits = "".join(ch for ch in head if ch.isdigit())
        return int(digits) if digits else 0

    @staticmethod
    def _compare_versions(left: str, right: str) -> int:
        def normalize(v: str) -> tuple[int, int, int, int]:
            cleaned = v.strip().lstrip("vV")
            parts = cleaned.split(".") if cleaned else []
            out: list[int] = []
            for part in parts[:4]:
                digits = "".join(ch for ch in part if ch.isdigit())
                out.append(int(digits) if digits else 0)
            while len(out) < 4:
                out.append(0)
            return tuple(out)  # type: ignore[return-value]

        a = normalize(left)
        b = normalize(right)
        if a < b:
            return -1
        if a > b:
            return 1
        return 0

    def _diag(
        self,
        *,
        code: str,
        severity: EvaluatorSeverity,
        message: str,
        subject: EvaluatorSubject,
        details: Mapping[str, Any],
    ) -> EvaluatorDiagnostic:
        entry_id = "*"
        category = "scenas"
        if isinstance(subject, Mapping):
            entry_id = str(subject.get("id") or subject.get("run_id") or subject.get("name") or "*")
            category = str(subject.get("category") or "scenas")
        return EvaluatorDiagnostic(
            code=code,
            severity=severity,
            evaluator_name=self.evaluator_name,
            message=message,
            boundary="x82g_compatibility_evaluator",
            category=category,
            entry_id=entry_id,
            details=dict(details),
        )


__all__ = [
    "CompatibilityEvaluator",
    "CompatibilityPolicy",
]
