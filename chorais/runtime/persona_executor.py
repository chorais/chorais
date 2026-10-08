from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping, Protocol
from chorais.execution.compat import coerce_runtime_registry_hub
from chorais.execution.hub import RuntimeRegistryHub
from chorais.natos.execution_identity import compute_delegation_identity
from chorais.governance_metadata_family import build_context_governance_envelope
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    construct_registry_entry,
    validate_registry_entry,
)
from chorais.compatibility_gate import (
    evaluate_compatibility_for_resolution,
    record_compatibility_diagnostics,
)
from chorais.provider.backend.interface import invoke_provider_backend
from chorais.runtime.provider_runtime import invoke_provider
from chorais.memory.runtime import (
    MemoryRetrievalError,
    MemoryWritebackError,
    memory_retrieve,
    memory_writeback,
)
from chorais.natos.natos_envelope import NatosEnvelope, NatosEnvelopeKind, NatosEnvelopeType
from chorais.providers.adapter import (
    ProviderError,
    ProviderNormalizationError,
    ProviderRequest,
    ProviderResponse,
)
from chorais.providers.completion_handoff import COMPLETION_METADATA_FIELDS
from chorais.providers.models import ProviderSignal
from chorais.execution.x9_enforcement_runtime import run_x9_gate_with_session_log
from chorais.runtime.errors import (
    PersonaExecutionError,
    PersonaMemoryError,
    PersonaProviderError,
    PersonaSafetyError,
    context_snapshot_from_context,
)
from chorais.safety.runtime import SafetyViolationError, safety_post_check, safety_pre_check
from chord.ir.types import (
    BooleanIR,
    HeredocIR,
    InterpolatedStringIR,
    ListIR,
    MapIR,
    NullIR,
    NumberIR,
    PersonaEffectiveIR,
    PersonaIR,
    ReferenceIR,
    StringIR,
    ValueIR,
)

# M.5.4.F (F-1 remediation, tech-lead ruling 2026-10-05): the host completion
# budget is configuration-driven. Resolution order lives in
# _resolve_completion_budget: persona expansion provider_config, then persona
# fields, then host provider configuration
# (provider_context.provider_config['max_tokens']), then this authorised
# last-resort default. The former scattered literal-512 execution default is
# retired; 1024 is the tech-lead-authorised unconfigured baseline.
DEFAULT_COMPLETION_BUDGET = 1024


@dataclass(slots=True)
class PersonaResult:
    output: str
    memory_written: list
    safety_violations: list
    provider_metadata: dict
    logs: list[str]


class SafetyRuntimeHook(Protocol):
    def pre_execute(self, persona_ir: PersonaIR | PersonaEffectiveIR, input_data: Any, context: Any) -> list[str]:
        ...

    def post_execute(self, persona_ir: PersonaIR | PersonaEffectiveIR, output: str, context: Any) -> list[str]:
        ...


class MemoryRuntimeHook(Protocol):
    def retrieve(self, persona_ir: PersonaIR | PersonaEffectiveIR, input_data: Any, context: Any) -> list[Any]:
        ...

    def writeback(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        output: str,
        context: Any,
    ) -> list[Any]:
        ...


class PersonaExecutor:
    """Backend-agnostic persona execution contract implementation."""

    def __init__(
        self,
        registry_hub: RuntimeRegistryHub | Any,
        *,
        safety_hook: SafetyRuntimeHook | None = None,
        memory_hook: MemoryRuntimeHook | None = None,
        trigger_activation: bool = False,
    ) -> None:
        self._registry_hub = coerce_runtime_registry_hub(registry_hub)
        self._safety_hook = safety_hook
        self._memory_hook = memory_hook
        # M.5.4.D-6 (DP-D6-a): config-gated Family-A trigger activation,
        # threaded to the cognition runtime across the delegated crossing.
        # Default OFF — the delegated path is byte-identical to the pre-D-6
        # behaviour unless the authorised validation run explicitly enables
        # the gate. Host-authored configuration only; never an environment
        # read (no env reads in cognition; deterministic replay).
        self._trigger_activation = trigger_activation
        self.compatibility_diagnostics: list[dict[str, Any]] = []

    @property
    def registry_hub(self) -> RuntimeRegistryHub:
        return self._registry_hub

    def execute(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        context: Any,
    ) -> PersonaResult:
        logs: list[str] = []
        safety_violations: list[str] = []

        provider_name, model_name = self._initialize_context(persona_ir, context, logs)

        self._emit_log(context, logs, "persona.pre_safety.start")
        pre_violations = self._run_pre_safety(persona_ir, input_data, context)
        if pre_violations:
            safety_violations.extend(pre_violations)
            self._emit_log(context, logs, "persona.pre_safety.rejected")
            raise PersonaSafetyError(
                stage="pre_execution",
                violations=pre_violations,
                context_snapshot=context_snapshot_from_context(context),
            )
        self._emit_log(context, logs, "persona.pre_safety.ok")

        self._emit_log(context, logs, "persona.memory.retrieve.start")
        memory_entries = self._retrieve_memory(persona_ir, input_data, context)
        self._emit_log(context, logs, f"persona.memory.retrieve.ok count={len(memory_entries)}")

        request_payload = self._normalize_request(persona_ir, input_data, memory_entries, context)
        budget_cfg = request_payload.get("provider_config")
        budget_cfg = budget_cfg if isinstance(budget_cfg, dict) else {}
        self._emit_log(
            context,
            logs,
            "persona.provider.budget "
            f"max_tokens={budget_cfg.get('max_tokens')} "
            f"source={budget_cfg.get('max_tokens_source')}",
        )
        self._emit_log(context, logs, "persona.provider.invoke.start")
        response = self._invoke_provider(
            provider_name, model_name, request_payload, context, persona_ir=persona_ir
        )
        output_text = response.output
        provider_metadata = {
            "provider": provider_name,
            "model": model_name,
            **dict(response.metadata),
        }
        if provider_metadata.get("delegated"):
            self._emit_log(
                context,
                logs,
                "persona.provider.delegated.ok "
                f"actor={provider_metadata.get('actor_reference')} "
                f"delegation_execution_id={provider_metadata.get('delegation_execution_id')}",
            )
        else:
            self._emit_log(context, logs, "persona.provider.invoke.ok")

        self._emit_log(context, logs, "persona.post_safety.start")
        post_violations = self._run_post_safety(persona_ir, output_text, context)
        if post_violations:
            safety_violations.extend(post_violations)
            self._emit_log(context, logs, "persona.post_safety.rejected")
            raise PersonaSafetyError(
                stage="post_execution",
                violations=post_violations,
                context_snapshot=context_snapshot_from_context(context),
            )
        self._emit_log(context, logs, "persona.post_safety.ok")

        self._emit_log(context, logs, "persona.memory.writeback.start")
        memory_written = self._write_memory(persona_ir, input_data, output_text, context)
        self._emit_log(context, logs, f"persona.memory.writeback.ok count={len(memory_written)}")

        return PersonaResult(
            output=output_text,
            memory_written=memory_written,
            safety_violations=safety_violations,
            provider_metadata=provider_metadata,
            logs=logs,
        )

    def _initialize_context(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        context: Any,
        logs: list[str],
    ) -> tuple[str, str]:
        provider_name = self._resolve_provider(persona_ir, context)
        model_name = self._resolve_model(persona_ir, context)

        metadata = self._ensure_metadata(context)
        if hasattr(context, "registry"):
            context.registry = self._registry_hub
        if hasattr(context, "registry_hub"):
            context.registry_hub = self._registry_hub
        provider_context = getattr(context, "provider_context", None)
        if provider_context is not None:
            provider_context.registry_hub = self._registry_hub

        metadata["persona"] = {
            "name": persona_ir.name,
            "version": persona_ir.version,
            "profile": getattr(persona_ir, "profile", None),
        }
        metadata["runtime"] = {
            "provider": provider_name,
            "model": model_name,
            "expansions": metadata.get("expansions", []),
        }
        self._emit_log(context, logs, "persona.context.initialized")
        return provider_name, model_name

    def _run_pre_safety(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        context: Any,
    ) -> list[str]:
        violations: list[str] = []
        try:
            safety_pre_check(input_data, persona_ir, context)
        except SafetyViolationError as exc:
            violations.extend(exc.violations)

        if self._safety_hook is not None:
            violations.extend(list(self._safety_hook.pre_execute(persona_ir, input_data, context) or []))

        return violations

    def _run_post_safety(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        output_text: str,
        context: Any,
    ) -> list[str]:
        violations: list[str] = []
        try:
            safety_post_check(output_text, persona_ir, context)
        except SafetyViolationError as exc:
            violations.extend(exc.violations)

        if self._safety_hook is not None:
            violations.extend(list(self._safety_hook.post_execute(persona_ir, output_text, context) or []))

        return violations

    def _retrieve_memory(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        context: Any,
    ) -> list[Any]:
        entries: list[Any] = []
        metadata = self._ensure_metadata(context)
        runtime = metadata.setdefault("runtime", {})
        if isinstance(runtime, dict):
            runtime["memory_query"] = self._request_prompt(input_data)

        try:
            entries.extend(list(memory_retrieve(persona_ir, context) or []))
        except MemoryRetrievalError as exc:
            raise PersonaMemoryError(
                operation="retrieve",
                reason=str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

        if self._memory_hook is None:
            return entries

        try:
            entries.extend(list(self._memory_hook.retrieve(persona_ir, input_data, context) or []))
            return entries
        except Exception as exc:
            raise PersonaMemoryError(
                operation="retrieve",
                reason=str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

    def _write_memory(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        output_text: str,
        context: Any,
    ) -> list[Any]:
        memory_written: list[Any] = []
        try:
            memory_writeback(output_text, persona_ir, context)
            latest = self._latest_memory_entry(context)
            if latest is not None:
                memory_written.append(latest)
        except MemoryWritebackError as exc:
            raise PersonaMemoryError(
                operation="writeback",
                reason=str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

        if self._memory_hook is None:
            return memory_written

        try:
            memory_written.extend(list(self._memory_hook.writeback(persona_ir, input_data, output_text, context) or []))
            return memory_written
        except Exception as exc:
            raise PersonaMemoryError(
                operation="writeback",
                reason=str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

    def _latest_memory_entry(self, context: Any) -> dict[str, Any] | None:
        if isinstance(context, dict):
            state = context.get("memory_state")
            if not isinstance(state, dict):
                return None
            entries = state.get("entries")
            if isinstance(entries, list) and entries:
                latest = entries[-1]
                if isinstance(latest, dict):
                    return latest
            return None

        state = getattr(context, "memory_state", None)
        if not isinstance(state, dict):
            return None
        entries = state.get("entries")
        if isinstance(entries, list) and entries:
            latest = entries[-1]
            if isinstance(latest, dict):
                return latest
        return None

    def _invoke_provider(
        self,
        provider_name: str,
        model_name: str,
        request_payload: dict[str, Any],
        context: Any,
        *,
        persona_ir: PersonaIR | PersonaEffectiveIR | None = None,
    ) -> ProviderResponse:
        x9_result = run_x9_gate_with_session_log(
            call_site="persona",
            category="providers",
            entry_name=provider_name,
            metadata=self._build_x9_persona_provider_metadata(context),
            extra_context={
                "persona_id": str(getattr(context, "persona_id", "") or ""),
                "requested_provider": provider_name,
            },
        )
        if not x9_result.allowed:
            self.compatibility_diagnostics.extend(list(x9_result.diagnostics))
            raise PersonaProviderError(
                provider_name,
                model_name,
                f"X.9 enforcement blocked provider invocation: {x9_result.reason}",
                context_snapshot=context_snapshot_from_context(context),
            )

        # ADR-0092 delegation seam (M.4.4 S3; DR-S3). Order is binding:
        # X.9 gate (above) -> DelegationProfile consult -> authorised?
        # No authorised policy (or profile denies) => existing in-process
        # provider path below, unchanged.
        if persona_ir is not None:
            delegated = self._execute_via_delegation(
                persona_ir=persona_ir,
                provider_name=provider_name,
                model_name=model_name,
                request_payload=request_payload,
                context=context,
            )
            if delegated is not None:
                return delegated

        diagnostics = validate_registry_entry(
            construct_registry_entry(
                {"name": provider_name, "version": "1.0.0", "model": model_name},
                BoundaryContext(
                    boundary="persona_provider_resolution",
                    category="provider",
                    namespace="workspace",
                    entry_id=provider_name,
                    source="persona_executor",
                ),
            )
        )
        if diagnostics:
            self._emit_log(context, [], f"persona.provider.shadow_diagnostics count={len(diagnostics)}")
        
        # X.7.3: Compatibility gate evaluation (shadow mode)
        compat_diagnostics = evaluate_compatibility_for_resolution(
            provider_name,
            "1.0.0",  # Default version
            "provider",
        )
        if compat_diagnostics:
            record_compatibility_diagnostics(self, compat_diagnostics)
            self._emit_log(context, [], f"persona.provider.compatibility_diagnostics count={len(compat_diagnostics)}")

        try:
            adapter = self._registry_hub.get_provider(provider_name)
        except Exception as exc:
            raise PersonaProviderError(
                provider_name,
                model_name,
                f"adapter lookup failed: {exc}",
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

        provider_request = self._to_provider_request(
            provider_name,
            model_name,
            request_payload,
        )
        try:
            response = invoke_provider_backend(
                adapter,
                provider_request,
                context=context,
                strict_response=False,
            )
        except ProviderError as exc:
            raise PersonaProviderError(
                provider_name,
                model_name,
                str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc
        except Exception as exc:
            raise PersonaProviderError(
                provider_name,
                model_name,
                f"adapter invocation failed: {exc}",
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

        try:
            return self._normalize_provider_response(response)
        except ProviderNormalizationError as exc:
            raise PersonaProviderError(
                provider_name,
                model_name,
                str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

    # ------------------------------------------------------------------
    # ADR-0092 delegation seam (M.4.4 S3; rulings DR-S3, D-1..D-5, R4, R5)
    #
    # Chorais orchestrates; Cognition executes cognition. This seam is
    # persona-gated (D-1): the X.9 gate runs first (order preserved), then
    # the DelegationProfile decides whether the bridge crossing is
    # authorised. Default profile (no authored delegation rules) stays on
    # the in-process provider path — delegation engages only when
    # policy-authorised (DR-S3 binding clarification).
    # ------------------------------------------------------------------

    def _execute_via_delegation(
        self,
        *,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        provider_name: str,
        model_name: str,
        request_payload: dict[str, Any],
        context: Any,
    ) -> ProviderResponse | None:
        """Attempt bridge delegation; None means "stay on the in-process path"."""
        profile = self._delegation_policy(persona_ir)
        if profile is None:
            return None

        actor_reference = f"{persona_ir.name}@{persona_ir.version}"
        if not self._delegation_authorised(profile, actor_reference, context):
            return None

        # N2 production governance ingress writer (Batch N, ruling
        # 2026-10-06: opt-in at the production-decorated seam). The delegated
        # execution path already requires governance carriage (CR-08), so a
        # delegation-authorised persona whose authored governance decoration
        # carries an authoritative schema authors the execution-context
        # governance envelope here — and only here. Pre-existing context
        # governanceMetadata is preserved untouched (governance metadata
        # preservation); decorations without an authoritative schema author
        # nothing and the CR-08 refusal below stays loud.
        metadata = self._ensure_metadata(context)
        if "governanceMetadata" not in metadata:
            envelope = build_context_governance_envelope(
                self._authored_governance_decoration(persona_ir)
            )
            if envelope is not None:
                metadata["governanceMetadata"] = envelope
                self._emit_log(
                    context,
                    [],
                    "persona.governance_ingress.authored "
                    f"fields={','.join(sorted(envelope))}",
                )

        try:
            request = self._build_delegation_request(
                persona_ir=persona_ir,
                actor_reference=actor_reference,
                provider_name=provider_name,
                model_name=model_name,
                request_payload=request_payload,
                context=context,
            )
            envelope = self._materialise_delegation_request(request)
            # M.5.3 (D-M5.3-1): one behaviour — the authorised delegated path
            # always carries the host-owned provider transport. Provider
            # execution authority remains ``invoke_provider`` (DP-1); the
            # engine constructs requests and interprets responses only.
            transport = self._build_delegation_provider_transport(
                provider_name=provider_name,
                model_name=model_name,
                request=request,
                context=context,
            )
            response_envelope = self._invoke_cognition_delegation(
                envelope, provider_transport=transport
            )
            response = self._dematerialise_delegation_response(response_envelope, request)
        except Exception as exc:
            raise PersonaExecutionError(
                f"Cognition delegation failed: {exc}",
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

        return self._delegation_provider_response(response, provider_name, model_name)

    @staticmethod
    def _delegation_policy(persona_ir: PersonaIR | PersonaEffectiveIR) -> Any | None:
        """Resolve the authoritative DelegationProfile for this persona (R4).

        Sourced from the authored ``governance_metadata['delegation']`` rules
        map and derived through the authoritative GovernanceProfile coercion
        — no second policy system. None means "no authored policy" which the
        authorisation predicate treats as in-process (default-green).
        """
        governance_metadata = getattr(persona_ir, "governance_metadata", None)
        if not isinstance(governance_metadata, dict):
            return None
        raw_rules = governance_metadata.get("delegation")
        if raw_rules is None:
            return None

        rules = value_ir_to_python(raw_rules) if isinstance(raw_rules, ValueIR) else raw_rules
        if not isinstance(rules, dict):
            raise ValueError(
                "authored governance metadata 'delegation' must be a mapping of delegation rules"
            )

        from chorais.runtime.orchestration import GovernanceProfile

        return GovernanceProfile(delegation_rules=rules).delegation

    @staticmethod
    def _delegation_explicit(context: Any) -> bool:
        """Explicit execution request carrier (DR-S3 sub-ruling 3).

        Single carrier: a truthy ``delegation`` entry in the runtime context's
        ``execution_flags`` state container.
        """
        flags = getattr(context, "execution_flags", None)
        if not isinstance(flags, dict):
            return False
        return bool(flags.get("delegation"))

    @staticmethod
    def _delegation_authorised(profile: Any, actor_reference: str, context: Any) -> bool:
        """DR-S3 authorisation predicate (sub-rulings 1-4)."""
        if profile.max_depth < 1:
            # max_depth counts bridge crossings; 0 prohibits delegation.
            return False
        if actor_reference in profile.forbidden_targets:
            # Forbidden wins always.
            return False
        if profile.allowed_targets and actor_reference not in profile.allowed_targets:
            # Exact string match; empty allowed_targets = unrestricted.
            return False
        if profile.require_explicit and not PersonaExecutor._delegation_explicit(context):
            return False
        return True

    @staticmethod
    def _authored_governance_decoration(persona_ir: Any) -> dict[str, Any]:
        """Authored persona governance decoration, value-coerced (N2).

        Same authored surface ``_delegation_policy`` reads
        (``persona_ir.governance_metadata``); top-level values are coerced
        from ValueIR to Python primitives so the ingress builder receives
        plain mappings/lists (the runtime coercion precedent:
        ``value_ir_to_python``).
        """
        raw = getattr(persona_ir, "governance_metadata", None)
        if not isinstance(raw, dict):
            return {}
        coerced: dict[str, Any] = {}
        for key, value in raw.items():
            coerced[str(key)] = (
                value_ir_to_python(value) if isinstance(value, ValueIR) else value
            )
        return coerced

    def _build_delegation_request(
        self,
        *,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        actor_reference: str,
        provider_name: str,
        model_name: str,
        request_payload: dict[str, Any],
        context: Any,
    ) -> Any:
        from cognition.delegation import ActorType, DelegationRequest

        execution_id = str(
            getattr(context, "execution_id", None) or getattr(context, "request_id", None) or ""
        ).strip()
        if not execution_id:
            raise ValueError(
                "Delegation requires a non-empty execution identity "
                "(context.execution_id or context.request_id)"
            )

        stage_id = str(
            getattr(context, "cluster_id", None)
            or getattr(context, "assembly_id", None)
            or getattr(context, "persona_id", None)
            or "persona"
        )

        # D-4 (values-in-context): memory values travel in the request
        # context; stores remain Chorais-owned. memory_references carry only
        # entries with an explicit stable identity (``id``/``ref``).
        memory_entries = request_payload.get("memory")
        memory_entries = memory_entries if isinstance(memory_entries, list) else []
        memory_references = []
        for entry in memory_entries:
            if isinstance(entry, dict):
                ref = entry.get("id") or entry.get("ref")
                if isinstance(ref, str) and ref.strip():
                    memory_references.append(ref)

        provider_cfg = request_payload.get("provider_config")
        provider_cfg = provider_cfg if isinstance(provider_cfg, dict) else {}

        context_values = {
            "execution_id": execution_id,
            "trace_id": getattr(context, "trace_id", None),
            "memory_values": [
                entry for entry in memory_entries if isinstance(entry, (dict, str))
            ],
        }
        execution_parameters = {
            "temperature": provider_cfg.get("temperature", 0.0),
            "max_tokens": provider_cfg.get("max_tokens", DEFAULT_COMPLETION_BUDGET),
            "requested_provider": provider_name,
            "requested_model": model_name,
        }

        # D-8 (readiness §9, RATIFIED as DR-1): Chorais assigns the
        # per-execution delegation counter at delegation time — scope is per
        # scena execution (DR-1) — and computes the delegation identity over
        # the §9.1 stable-field list. The counter is incremented only on the
        # authorised delegation path, so the default in-process path remains
        # untouched (DR-S3 default-green).
        counter = self._next_delegation_counter(context)
        identity = compute_delegation_identity(
            execution_id=execution_id,
            stage_id=stage_id,
            actor_reference=actor_reference,
            actor_type=ActorType.PERSONA.value,
            context_values=context_values,
            execution_parameters=execution_parameters,
            delegation_counter=counter,
        )

        return DelegationRequest(
            execution_id=execution_id,
            stage_id=stage_id,
            actor_reference=actor_reference,
            actor_type=ActorType.PERSONA,
            # Verbatim prompt source (shared with the in-process path);
            # memory injection stays cognition-side via values-in-context.
            query=self._request_prompt(request_payload.get("input")),
            context=context_values,
            # D-8: stable fields plus the counter/identity pair; wall-clock
            # state is excluded from the identity inputs (readiness §9.2).
            runtime_metadata={
                "provider": provider_name,
                "model": model_name,
                "delegation_counter": counter,
                "delegation_identity": identity,
            },
            # D-5: read-only governance envelope, same derivation the X.9
            # gate consumes (single governance derivation, two consumers).
            governance_metadata=self._build_x9_persona_provider_metadata(context),
            memory_references=memory_references,
            execution_parameters=execution_parameters,
        )

    def _next_delegation_counter(self, context: Any) -> int:
        """Assign the per-execution delegation counter (readiness §9.3; DR-1).

        Lives at the execution context's metadata TOP LEVEL. Placement note
        (S4 sourcing decision, recorded for ratification): ``metadata
        ['runtime']`` is a per-persona-execution snapshot — wholesale
        replaced by ``_initialize_context`` on every execution — so per-scena
        state cannot live there. The metadata top level persists across all
        persona executions sharing one execution context, which is exactly
        the DR-1 scope: one counter per scena execution, fresh contexts start
        at zero, the first delegated crossing is 1 — the
        ``tool_invocation_counter`` analog. Corrupt state fails loudly
        (§9.6 / M-S9). The counter never leaks into governance metadata or
        in-process provider payloads (verified at S4: X.9 reads only
        ``metadata['governanceMetadata']``; the executor and cluster
        executor use keyed metadata access only).
        """
        metadata = self._ensure_metadata(context)
        raw = metadata.get("delegation_counter", 0)
        if isinstance(raw, bool) or not isinstance(raw, int):
            raise TypeError(
                "context metadata delegation_counter must be an int, "
                f"got {type(raw).__name__}"
            )
        counter = raw + 1
        metadata["delegation_counter"] = counter
        return counter

    @staticmethod
    def _materialise_delegation_request(request: Any) -> NatosEnvelope:
        """D-2/Q-M4-1: NATOS begins at delegation materialisation."""
        identity = request.runtime_metadata.get("delegation_identity")
        if not isinstance(identity, str) or not identity.strip():
            # D-8 §9.6: no silent fallback, no default identity — a delegation
            # envelope without a computed identity is a contract violation.
            raise ValueError(
                "delegation request must carry a computed delegation identity "
                "(runtime_metadata['delegation_identity']) before materialisation"
            )
        payload = request.to_dict()
        trace_hash = hashlib.sha256(
            json.dumps(payload, sort_keys=True, default=str).encode()
        ).hexdigest()
        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.DELEGATION,
            envelope_type=NatosEnvelopeType.DELEGATION_REQUEST,
            # D-8 stable identity lifecycle (§9.3): the envelope id derives
            # from the delegation identity — replay-stable, not wall-clock
            # (closes the S3 uuid-envelope-id observation, S3 report §5.5).
            envelope_id=f"delegation-request-{identity}",
            trace_hash=trace_hash,
            metadata={
                "execution_id": request.execution_id,
                "stage_id": request.stage_id,
                "actor_reference": request.actor_reference,
            },
            payload=payload,
        )

    def _invoke_cognition_delegation(
        self, envelope: NatosEnvelope, *, provider_transport: Any = None
    ) -> dict[str, Any]:
        """Cross the bridge: hand the request envelope to the Cognition facade.

        R5: the runtime-hub resolution path is activated by passing the hub;
        no parallel registry-resolution path exists. M.5.3 (DP-1): the
        host-owned provider transport is injected across the boundary —
        cognition never imports chorais (S1 freeze) and the transport keeps
        provider execution on the single ``invoke_provider`` authority.
        """
        from cognition.engine.runtime import CognitionEngineRuntime

        runtime = CognitionEngineRuntime(trigger_activation=self._trigger_activation)
        return runtime.execute_delegation(
            envelope.to_dict(),
            repo_root=Path(__file__).resolve().parents[2],
            runtime_hub=self._registry_hub,
            provider_transport=provider_transport,
        )

    def _build_delegation_provider_transport(
        self,
        *,
        provider_name: str,
        model_name: str,
        request: Any,
        context: Any,
    ) -> Any:
        """Build the host-side provider transport injected across the bridge.

        M.5.3 (DP-1, D-M5.3-1/2/3): the delegated path consumes the existing
        runtime execution environment — ``invoke_provider`` remains the single
        provider execution authority (no second pipeline, no second provider
        protocol, no shadow path, no engine-managed transport). The transport
        is a plain callable over the cognition artefact (runtime-hub injection
        precedent, R5) and returns a dict mirroring the canonical
        ProviderResponse fields (D-M5.3-3).

        Transport gates fire loudly BEFORE execution (D-M5.3-5): governance
        carriage (CR-08), routing drift, and identity/replay echo drift.
        """

        def transport(artefact: Any) -> dict[str, Any]:
            return self._delegated_provider_execution(
                artefact,
                provider_name=provider_name,
                model_name=model_name,
                request=request,
                context=context,
            )

        return transport

    def _delegated_provider_execution(
        self,
        artefact: Any,
        *,
        provider_name: str,
        model_name: str,
        request: Any,
        context: Any,
    ) -> dict[str, Any]:
        """Execute one delegated provider request under host authority."""
        if not isinstance(artefact, Mapping):
            raise TypeError("delegated provider artefact must be a mapping")
        artefact_metadata = artefact.get("metadata")
        if not isinstance(artefact_metadata, Mapping):
            raise TypeError("delegated provider artefact must carry mapping metadata")

        # CR-08 (tranche-critical): governance carriage is required. The
        # ungoverned-default path must never become the operational execution
        # path — a delegated artefact without an authored governance contract
        # fails loudly instead of executing.
        governance = artefact_metadata.get("governance")
        governance_contract = (
            governance.get("governance_contract") if isinstance(governance, Mapping) else None
        )
        if not isinstance(governance_contract, Mapping) or not str(
            governance_contract.get("governance_schema_version") or ""
        ).strip():
            raise ValueError(
                "delegated provider execution requires governance carriage "
                "(artefact metadata governance_contract with governance_schema_version); "
                "refusing to execute ungoverned (CR-08)"
            )

        # Routing drift (DP-7): the artefact's routing must match the provider
        # the host authorised for this delegation. Routing stays host-owned.
        artefact_provider = artefact.get("provider_name")
        if artefact_provider != provider_name:
            raise ValueError(
                "delegation routing drift: artefact provider_name "
                f"{artefact_provider!r} != requested provider {provider_name!r}"
            )

        # D-M5.3-5: identity/replay echo drift check BEFORE execution. The
        # artefact must echo the counter/identity Chorais assigned at
        # delegation time (D-8); drift fails loudly before any provider call.
        replay = artefact_metadata.get("replay_metadata")
        counter = request.runtime_metadata.get("delegation_counter")
        identity = request.runtime_metadata.get("delegation_identity")
        if counter is not None or identity is not None:
            if (
                not isinstance(replay, Mapping)
                or replay.get("delegation_counter") != counter
                or replay.get("delegation_identity") != identity
            ):
                raise ValueError(
                    "delegation artefact replay drift: replay_metadata does not "
                    "echo request delegation_counter/delegation_identity"
                )

        signal = artefact.get("signal")
        if not isinstance(signal, Mapping) or not isinstance(signal.get("text"), str):
            raise TypeError("delegated provider artefact signal must carry a string text")

        parameters = artefact.get("parameters")
        parameters = parameters if isinstance(parameters, Mapping) else {}
        artefact_model = artefact.get("model_name")
        resolved_model = (
            artefact_model if isinstance(artefact_model, str) and artefact_model else model_name
        )

        provider_request = {
            "prompt": signal["text"],
            "model": resolved_model,
            "provider_config": {
                "temperature": parameters.get("temperature", 0.0),
                "max_tokens": parameters.get("max_tokens", DEFAULT_COMPLETION_BUDGET),
            },
            # Delegation carriage into the provider runtime (AC-5/AC-6/AC-8
            # evidence): governance, identity and query lineage travel with
            # the request. No provider_allowlist override is set — the
            # context governance gate remains authoritative.
            "metadata": {
                "delegation_execution_id": request.execution_id,
                "delegation_stage_id": request.stage_id,
                "actor_reference": request.actor_reference,
                "actor_type": request.actor_type.value,
                "delegation_counter": counter,
                "delegation_identity": identity,
                "query": artefact_metadata.get("query"),
                "governance_contract": dict(governance_contract),
            },
        }
        response = invoke_provider(context, provider_name, provider_request)
        return {
            "provider_name": response.provider_name,
            "model_name": response.model_name,
            "output_text": response.output_text,
            "raw_output": deepcopy(dict(response.raw_output)),
            "metadata": deepcopy(dict(response.metadata)),
        }

    @staticmethod
    def _dematerialise_delegation_response(envelope_dict: Any, request: Any) -> Any:
        """Cognition boundary returns a NATOS envelope; validate loudly."""
        from cognition.delegation import DelegationResponse

        if not isinstance(envelope_dict, dict):
            raise TypeError("delegation response must be a NATOS envelope dict")
        if envelope_dict.get("envelope_kind") != "delegation":
            raise ValueError(
                "delegation response envelope_kind must be 'delegation', "
                f"got {envelope_dict.get('envelope_kind')!r}"
            )
        if envelope_dict.get("envelope_type") != "delegation.response":
            raise ValueError(
                "delegation response envelope_type must be 'delegation.response', "
                f"got {envelope_dict.get('envelope_type')!r}"
            )
        payload = envelope_dict.get("payload")
        if not isinstance(payload, Mapping):
            raise TypeError("delegation response envelope payload must be a mapping")
        response = DelegationResponse.from_dict(payload)
        if not response.echoes(request):
            raise ValueError(
                "delegation response identity drift: response does not echo "
                "request execution_id/actor_reference"
            )
        # D-8 (§9.3/§9.4): the response replay_metadata must echo the counter
        # and identity Chorais assigned at delegation time. Cognition echoes
        # and never re-derives (S1 crossing freeze) — drift fails loudly.
        counter = request.runtime_metadata.get("delegation_counter")
        identity = request.runtime_metadata.get("delegation_identity")
        if counter is not None or identity is not None:
            replay = response.replay_metadata
            if (
                replay.get("delegation_counter") != counter
                or replay.get("delegation_identity") != identity
            ):
                raise ValueError(
                    "delegation response replay drift: replay_metadata does not "
                    "echo request delegation_counter/delegation_identity"
                )
        return response

    @staticmethod
    def _delegation_provider_response(
        response: Any,
        provider_name: str,
        model_name: str,
    ) -> ProviderResponse:
        """Wrap the DelegationResponse for the executor's post-provider flow.

        Output convention (pinned in S3 tests): ``outputs['output']`` string
        when present, else canonical JSON of the outputs mapping. M.5.3 (AC-1):
        on the provider-backed delegated path ``outputs['output']`` is the
        provider-mediated response text interpreted by the cognition engine;
        the transport-less stub path is retained for Mode B.

        N6 response handoff (validated contract; charter N6 + A1 N6-scope +
        A3): completion-metadata fields authored at the bridge arrive in the
        envelope provider block (``outputs['provider']['metadata']``, mirrored
        wholesale by the cognition engine) and are copied into the executor-
        facing metadata so they reach ``PersonaResult.provider_metadata``
        (attachment point 3). Fields are copied only when present (absence
        semantics — a source-less bridge authors none); Chorais-assigned
        identity fields win on collision. Observational carriage only:
        ``raw_output`` carriage remains deferred (D-M5.3-4).
        """
        outputs = response.outputs
        rendered = outputs.get("output")
        if not isinstance(rendered, str):
            rendered = json.dumps(
                _delegation_jsonable(dict(outputs)), sort_keys=True, default=str
            )
        provider_block = outputs.get("provider")
        bridge_metadata = (
            provider_block.get("metadata")
            if isinstance(provider_block, Mapping)
            else None
        )
        completion_carriage = {
            key: bridge_metadata[key]
            for key in COMPLETION_METADATA_FIELDS
            if isinstance(bridge_metadata, Mapping) and key in bridge_metadata
        }
        return ProviderResponse(
            provider_name=provider_name,
            model_name=model_name,
            output_text=rendered,
            raw_output={"delegation_response": response.to_dict()},
            metadata={
                **completion_carriage,
                "delegated": True,
                "delegation_execution_id": response.execution_id,
                "actor_reference": response.actor_reference,
                "requested_provider": provider_name,
                "requested_model": model_name,
            },
        )

    def _to_provider_request(
        self,
        provider_name: str,
        model_name: str,
        request_payload: dict[str, Any],
    ) -> ProviderRequest:
        provider_cfg = request_payload.get("provider_config")
        if not isinstance(provider_cfg, dict):
            provider_cfg = {}

        temperature = provider_cfg.get("temperature", 0.0)
        max_tokens = provider_cfg.get("max_tokens", DEFAULT_COMPLETION_BUDGET)

        try:
            temperature_float = float(temperature)
        except (TypeError, ValueError):
            raise ProviderNormalizationError("Invalid temperature in provider config")

        try:
            max_tokens_int = int(max_tokens)
        except (TypeError, ValueError):
            raise ProviderNormalizationError("Invalid max_tokens in provider config")

        prompt = self._request_prompt(request_payload.get("input"))
        memory_entries = request_payload.get("memory")
        prompt_with_memory = self._inject_memory_into_prompt(prompt, memory_entries)
        metadata = {
            "persona": request_payload.get("persona", {}),
            "memory": request_payload.get("memory", []),
            "context": request_payload.get("context", {}),
            "input": request_payload.get("input"),
        }

        signal = ProviderSignal(
            text=prompt_with_memory,
            metadata=metadata,
            source="user",
            timestamp=datetime.now(timezone.utc),
        )

        return ProviderRequest(
            provider_name=provider_name,
            model_name=model_name,
            signal=signal,
            parameters={
                "temperature": temperature_float,
                "max_tokens": max_tokens_int,
            },
            metadata=metadata,
        )

    @staticmethod
    def _build_x9_persona_provider_metadata(context: Any) -> dict[str, Any]:
        if not isinstance(getattr(context, "metadata", None), dict):
            return {}
        context_metadata = dict(getattr(context, "metadata", {}))
        governance_metadata = context_metadata.get("governanceMetadata")
        if not isinstance(governance_metadata, dict):
            return {}
        governance_contract: dict[str, Any] = {}
        for field in ("governance_schema_version", "governanceId", "governance_profile_id", "posture_ref"):
            value = governance_metadata.get(field)
            if value is not None and str(value).strip():
                governance_contract[field] = str(value).strip()
        allowlist = governance_metadata.get("provider_allowlist")
        if isinstance(allowlist, (list, tuple, set, frozenset)):
            governance_contract["provider_allowlist"] = [
                str(item).strip() for item in allowlist if str(item).strip()
            ]
        elif isinstance(allowlist, str) and allowlist.strip():
            governance_contract["provider_allowlist"] = [allowlist.strip()]
        if not governance_contract:
            return {}
        return {"governance_contract": governance_contract}

    def _inject_memory_into_prompt(self, prompt: str, memory_entries: Any) -> str:
        if not isinstance(memory_entries, list) or not memory_entries:
            return prompt

        rendered: list[str] = []
        for entry in memory_entries:
            if isinstance(entry, dict):
                value = entry.get("value")
                if isinstance(value, str):
                    rendered.append(value)
                else:
                    rendered.append(json.dumps(entry, sort_keys=True))
            elif isinstance(entry, str):
                rendered.append(entry)

        if not rendered:
            return prompt

        memory_prefix = "\n".join(rendered)
        if not prompt:
            return f"[Memory]\n{memory_prefix}"
        return f"[Memory]\n{memory_prefix}\n\n[Input]\n{prompt}"

    def _normalize_provider_response(self, response: Any) -> ProviderResponse:
        if isinstance(response, ProviderResponse):
            return response

        if isinstance(response, dict):
            output = response.get("output")
            if not isinstance(output, str):
                text = response.get("text")
                if isinstance(text, str):
                    output = text
            if not isinstance(output, str):
                raise ProviderNormalizationError("Provider dict response missing string output/text")

            raw = response.get("raw")
            if not isinstance(raw, dict):
                raw = dict(response)

            provider_metadata = response.get("provider_metadata")
            if not isinstance(provider_metadata, dict):
                provider_metadata = {}

            provider_name = provider_metadata.get("provider")
            model_name = provider_metadata.get("model")
            return ProviderResponse(
                provider_name=provider_name if isinstance(provider_name, str) else "unknown",
                model_name=model_name if isinstance(model_name, str) else None,
                output_text=output,
                raw_output=raw,
                metadata=provider_metadata,
            )

        raise ProviderNormalizationError("Unsupported provider response type")

    def _request_prompt(self, input_data: Any) -> str:
        if isinstance(input_data, str):
            return input_data
        if isinstance(input_data, dict):
            for key in ("prompt", "input", "query", "text"):
                value = input_data.get(key)
                if isinstance(value, str):
                    return value
        if input_data is None:
            return ""
        if isinstance(input_data, (list, dict)):
            return json.dumps(input_data, sort_keys=True)
        return str(input_data)

    def _normalize_request(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        memory_entries: list[Any],
        context: Any,
    ) -> dict[str, Any]:
        fields = self._persona_fields(persona_ir)
        expansion_config = self._expansion_provider_config(context)
        # M.5.4.F (F-1): the completion budget is configuration-driven —
        # persona expansion config, persona fields, host provider
        # configuration, then the authorised last-resort default. The
        # resolved value and its source travel with the request payload for
        # explainability; the source key is executor-internal and never
        # enters the delegated contract (execution_parameters carry the
        # resolved integer only).
        budget, budget_source = self._resolve_completion_budget(
            fields, expansion_config, context
        )
        provider_config = {
            "temperature": expansion_config.get(
                "temperature",
                self._extract_numeric_value(fields, "temperature", default=0.0),
            ),
            "max_tokens": budget,
            "max_tokens_source": budget_source,
        }

        return {
            "persona": {
                "name": persona_ir.name,
                "version": persona_ir.version,
                "profile": getattr(persona_ir, "profile", None),
            },
            "input": input_data,
            "memory": memory_entries,
            "provider_config": provider_config,
            "context": {
                "execution_id": getattr(context, "execution_id", None),
                "trace_id": getattr(context, "trace_id", None),
            },
        }

    def _normalize_response(self, response: Any) -> str:
        if isinstance(response, str):
            return response
        if isinstance(response, dict):
            for key in ("output", "text", "result"):
                value = response.get(key)
                if isinstance(value, str):
                    return value
            return json.dumps(response, sort_keys=True)
        if isinstance(response, list):
            return json.dumps(response, sort_keys=True)
        if response is None:
            return ""
        return str(response)

    def _resolve_provider(self, persona_ir: PersonaIR | PersonaEffectiveIR, context: Any) -> str:
        override = self._context_override(context, "provider")
        if override:
            validate_registry_entry(
                construct_registry_entry(
                    {"name": override, "version": "1.0.0"},
                    BoundaryContext(
                        boundary="persona_provider_resolution",
                        category="provider",
                        namespace="workspace",
                        entry_id=override,
                        source="persona_executor",
                    ),
                )
            )
            return override

        expansion_provider = self._expansion_string(context, "provider")
        if expansion_provider:
            return expansion_provider

        fields = self._persona_fields(persona_ir)
        provider = self._extract_named_string(fields, "provider")
        if provider:
            validate_registry_entry(
                construct_registry_entry(
                    {"name": provider, "version": "1.0.0"},
                    BoundaryContext(
                        boundary="persona_provider_resolution",
                        category="provider",
                        namespace="workspace",
                        entry_id=provider,
                        source="persona_executor",
                    ),
                )
            )
            return provider
        raise PersonaExecutionError(
            "Persona provider binding is missing",
            context_snapshot=context_snapshot_from_context(context),
        )

    def _resolve_model(self, persona_ir: PersonaIR | PersonaEffectiveIR, context: Any) -> str:
        override = self._context_override(context, "model")
        if override:
            return override

        expansion_model = self._expansion_string(context, "model")
        if expansion_model:
            return expansion_model

        fields = self._persona_fields(persona_ir)
        model = self._extract_named_string(fields, "model")
        if model:
            return model
        return "default"

    def _resolve_completion_budget(
        self,
        fields: dict[str, ValueIR],
        expansion_config: dict[str, Any],
        context: Any,
    ) -> tuple[int, str]:
        """Resolve the host completion budget deterministically (M.5.4.F F-1).

        Resolution order: persona expansion provider_config, persona fields,
        host provider configuration
        (``provider_context.provider_config['max_tokens']``), then the
        authorised last-resort ``DEFAULT_COMPLETION_BUDGET``. No environment
        reads and no LLM involvement. A present-but-invalid budget fails
        loudly (M-S9) instead of silently degrading.
        """
        raw: Any = expansion_config.get("max_tokens")
        source = "persona_expansion_config"
        if raw is None:
            direct = fields.get("max_tokens")
            if isinstance(direct, NumberIR):
                raw = direct.value
                source = "persona_field"
            elif isinstance(direct, StringIR):
                raw = direct.value
                source = "persona_field"
        if raw is None:
            provider_context = getattr(context, "provider_context", None)
            provider_cfg = (
                getattr(provider_context, "provider_config", None)
                if provider_context is not None
                else None
            )
            if isinstance(provider_cfg, Mapping) and "max_tokens" in provider_cfg:
                raw = provider_cfg.get("max_tokens")
                source = "provider_context_config"
        if raw is None:
            return DEFAULT_COMPLETION_BUDGET, "default"
        try:
            budget = int(raw)
        except (TypeError, ValueError):
            raise ValueError(
                "invalid completion budget "
                f"{raw!r} (source: {source}); max_tokens must be an integer"
            )
        if budget <= 0:
            raise ValueError(
                f"invalid completion budget {budget} (source: {source}); "
                "max_tokens must be a positive integer"
            )
        return budget, source

    def _extract_numeric_value(self, fields: dict[str, ValueIR], name: str, default: float) -> float:
        direct = fields.get(name)
        if isinstance(direct, NumberIR):
            return float(direct.value)
        if isinstance(direct, StringIR):
            try:
                return float(direct.value)
            except ValueError:
                return default
        return default

    def _expansion_provider_config(self, context: Any) -> dict[str, Any]:
        metadata = self._ensure_metadata(context)
        expansions = metadata.get("expansions")
        if not isinstance(expansions, list):
            return {}

        for item in expansions:
            if not isinstance(item, dict):
                continue

            provider_config = item.get("provider_config")
            if isinstance(provider_config, dict):
                return provider_config

            extracted = {
                key: item[key]
                for key in ("provider", "model", "temperature", "max_tokens")
                if key in item
            }
            if extracted:
                return extracted

        return {}

    def _expansion_string(self, context: Any, key: str) -> str | None:
        config = self._expansion_provider_config(context)
        value = config.get(key)
        if isinstance(value, str):
            return value
        return None

    def _persona_fields(self, persona_ir: PersonaIR | PersonaEffectiveIR) -> dict[str, ValueIR]:
        if isinstance(persona_ir, PersonaEffectiveIR):
            return persona_ir.fields

        combined: dict[str, ValueIR] = {}
        combined.update(persona_ir.cognition)
        combined.update(persona_ir.config)
        return combined

    def _extract_named_string(self, fields: dict[str, ValueIR], name: str) -> str | None:
        direct = fields.get(name)
        if isinstance(direct, StringIR):
            return direct.value

        entry_key = fields.get("key")
        entry_value = fields.get("value")
        if isinstance(entry_key, StringIR) and entry_key.value == name and isinstance(entry_value, StringIR):
            return entry_value.value

        return None

    def _context_override(self, context: Any, key: str) -> str | None:
        if isinstance(context, dict):
            value = context.get(key)
            if isinstance(value, str):
                return value

            overrides = context.get("overrides")
            if isinstance(overrides, dict):
                override_value = overrides.get(key)
                if isinstance(override_value, str):
                    return override_value

        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            value = metadata.get(key)
            if isinstance(value, str):
                return value

            overrides = metadata.get("overrides")
            if isinstance(overrides, dict):
                override_value = overrides.get(key)
                if isinstance(override_value, str):
                    return override_value

        return None

    def _ensure_metadata(self, context: Any) -> dict[str, Any]:
        if isinstance(context, dict):
            metadata = context.setdefault("metadata", {})
            if isinstance(metadata, dict):
                return metadata
            raise PersonaExecutionError(
                "Execution context metadata must be a dictionary",
                context_snapshot=context_snapshot_from_context(context),
            )

        metadata = getattr(context, "metadata", None)
        if metadata is None:
            setattr(context, "metadata", {})
            metadata = getattr(context, "metadata")

        if not isinstance(metadata, dict):
            raise PersonaExecutionError(
                "Execution context metadata must be a dictionary",
                context_snapshot=context_snapshot_from_context(context),
            )
        return metadata

    def _emit_log(self, context: Any, logs: list[str], message: str) -> None:
        logs.append(message)
        log_func = getattr(context, "log", None)
        if callable(log_func):
            log_func(level="INFO", message=message, source="PersonaExecutor", category="persona")


def _delegation_jsonable(value: Any) -> Any:
    """JSON-safe projection for delegated output rendering.

    The frozen DelegationResponse contract holds MappingProxyType values;
    rendering them through ``json.dumps(default=str)`` would leak repr
    strings. Project back to plain JSON structures first (M-S9: preserve,
    canonicalise, or fail — this is canonicalisation, not mutation).
    """
    if isinstance(value, Mapping):
        return {str(key): _delegation_jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_delegation_jsonable(item) for item in value]
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return str(value)


def value_ir_to_python(value: ValueIR) -> Any:
    """Convert ValueIR to Python primitives for runtime payloads."""
    if isinstance(value, StringIR):
        return value.value
    if isinstance(value, NumberIR):
        return value.value
    if isinstance(value, BooleanIR):
        return value.value
    if isinstance(value, NullIR):
        return None
    if isinstance(value, ListIR):
        return [value_ir_to_python(item) for item in value.items]
    if isinstance(value, MapIR):
        return {k: value_ir_to_python(v) for k, v in value.entries.items()}
    if isinstance(value, ReferenceIR):
        return ".".join(value.path)
    if isinstance(value, InterpolatedStringIR):
        return "".join(part if isinstance(part, str) else "" for part in value.parts)
    if isinstance(value, HeredocIR):
        return value.content
    return str(value)


__all__ = [
    "MemoryRuntimeHook",
    "PersonaExecutionError",
    "PersonaExecutor",
    "PersonaMemoryError",
    "PersonaProviderError",
    "PersonaResult",
    "PersonaSafetyError",
    "SafetyRuntimeHook",
    "value_ir_to_python",
]
