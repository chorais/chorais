"""
Cognition Engine Runtime

Authoritative contracts:
	- docs/design/chorais/cognition-engine-api.md
	- docs/design/chorais/persona-cognition-engine.md
"""

import hashlib
import json
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping, Sequence
from uuid import uuid4

from cognition.behaviour.engine import BehaviourEngine
from cognition.cluster.model import ClusterDefinition
from cognition.consensus.engine import ConsensusEngine
from cognition.engine.contracts import (
	ClusterExecutionResult,
	ClusterModel,
	CognitionExecutionResult,
	ExecutionContext,
	GovernanceContext,
	PersonaExecutionResult,
	PersonaModel,
)
from cognition.delegation.contracts import DelegationRequest, DelegationResponse
from cognition.engine.exceptions import GovernanceViolation, OrchestrationError
from cognition.engine.orchestrator import CognitionOrchestrator
from cognition.epistemic_ops.engine import EpistemicOpsEngine
from cognition.governance.arbiter import GovernanceAuthorityArbiter
from cognition.hooks.runtime import HookOrchestrationRuntime
from cognition.io.validator import IOValidator
from cognition.memory.manager import EphemeralMemoryManager
from cognition.metadata.engine import MetadataPropagationEngine
from cognition.persona.model import PersonaDefinition
from cognition.provider.render import render_text_prompt
from cognition.trace.engine import DeterministicTraceEngine
from cognition.weights.engine import WeightCompositionEngine


class CognitionEngineRuntime:
	"""
	Runtime facade for the Cognition Engine orchestrator.
	"""

	def __init__(
		self,
		hooks: HookOrchestrationRuntime | None = None,
		memory: EphemeralMemoryManager | None = None,
		behaviour: BehaviourEngine | None = None,
		epistemic_ops: EpistemicOpsEngine | None = None,
		weights: WeightCompositionEngine | None = None,
		consensus: ConsensusEngine | None = None,
		metadata: MetadataPropagationEngine | None = None,
		validator: IOValidator | None = None,
		trace: DeterministicTraceEngine | None = None,
		governance: GovernanceAuthorityArbiter | None = None,
		trigger_activation: bool = False,
	) -> None:
		self.hooks = hooks or HookOrchestrationRuntime()
		self.memory = memory or EphemeralMemoryManager()
		self.behaviour = behaviour or BehaviourEngine()
		self.epistemic_ops = epistemic_ops or EpistemicOpsEngine()
		self.weights = weights or WeightCompositionEngine()
		self.consensus = consensus or ConsensusEngine()
		self.metadata = metadata or MetadataPropagationEngine()
		self.validator = validator or IOValidator()
		self.trace = trace or DeterministicTraceEngine()
		self.governance = governance or GovernanceAuthorityArbiter()
		# M.5.4.D-6 (DP-D6-a): the gate is surfaced on the facade for
		# auditability; it is never read from the environment.
		self.trigger_activation = trigger_activation

		self.orchestrator = CognitionOrchestrator(
			hooks=self.hooks,
			memory=self.memory,
			behaviour=self.behaviour,
			epistemic_ops=self.epistemic_ops,
			weights=self.weights,
			consensus=self.consensus,
			metadata=self.metadata,
			validator=self.validator,
			trace=self.trace,
			# M.5.4.D-6 (DP-D6-a): config-gated Family-A trigger activation
			# (default OFF); enabled only for the authorised validation run.
			trigger_activation=trigger_activation,
		)

	def execute(
		self,
		cluster_model: ClusterModel,
		persona_models: Sequence[PersonaModel],
		context: ExecutionContext,
	) -> CognitionExecutionResult:
		try:
			result = self.orchestrator.execute(cluster_model, persona_models, context)
			governed_payload = self.governance.evaluate_final_output(result.output_payload, context)
			metadata = dict(result.metadata)
			metadata["governance"] = {
				"profile_id": context.governance.profile_id,
				"policy_version": context.governance.policy_version,
				"evaluated": True,
			}
			return replace(result, output_payload=governed_payload, metadata=metadata)
		except GovernanceViolation:
			raise
		except Exception as exc:
			raise OrchestrationError("Cognition runtime execute failed") from exc

	def execute_persona_only(
		self,
		persona_model: PersonaModel,
		context: ExecutionContext,
	) -> PersonaExecutionResult:
		pseudo_cluster = ClusterModel(
			cluster_id="persona-only",
			version="1.0.0",
			cognition={},
			config={"output_type": "persona_result"},
			persona_ids=[persona_model.persona_id],
		)
		result = self.execute(pseudo_cluster, [persona_model], context)
		return PersonaExecutionResult(
			persona_id=persona_model.persona_id,
			output_payload=result.output_payload,
			metadata=result.metadata,
			confidence=1.0,
			dissent=False,
			trace_event_ids=[],
			behaviour_state=None,
			effective_weights=None,
			propagated_metadata=None,
			model_version=persona_model.version,
			score=1.0,
		)

	def execute_cluster_only(
		self,
		cluster_model: ClusterModel,
		candidates: Sequence[PersonaExecutionResult],
		context: ExecutionContext,
	) -> ClusterExecutionResult:
		if not candidates:
			raise OrchestrationError("Cluster-only execution requires at least one candidate")

		ranked = sorted(
			candidates,
			key=lambda candidate: (
				-(candidate.score if candidate.score is not None else 0.0),
				bool(candidate.dissent),
				candidate.persona_id,
			),
		)
		selected = ranked[0]
		payload = {
			"selected_persona_id": selected.persona_id,
			"selected_output": selected.output_payload,
			"ranked_persona_ids": [candidate.persona_id for candidate in ranked],
		}
		governed_payload = self.governance.evaluate_final_output(payload, context)
		return ClusterExecutionResult(
			cluster_id=cluster_model.cluster_id,
			output_type=str(cluster_model.config.get("output_type", "cluster_result")),
			output_payload=governed_payload,
			metadata={"candidate_count": len(candidates)},
			trace_event_ids=[],
		)

	@staticmethod
	def load_persona(data: dict) -> PersonaModel:
		return PersonaDefinition.load_from_dict(data)

	@staticmethod
	def load_cluster(data: dict) -> ClusterModel:
		return ClusterDefinition.load_from_dict(data)

	# ------------------------------------------------------------------
	# ADR-0092 delegation ingress (M.4.4 S3; rulings D-3, Q-M4-1, R5)
	#
	# Boundary contract, physically resident in Cognition (D-3 caveat).
	# NATOS begins at delegation materialisation (Chorais side) and ends at
	# cognition boundary handling (here). This facade works on plain NATOS
	# envelope dicts and never imports chorais — the cognition->chorais
	# crossing set frozen by the S1 import-direction guard must not grow.
	# ------------------------------------------------------------------

	def execute_delegation(
		self,
		envelope: Mapping[str, Any],
		*,
		repo_root: Path | str,
		runtime_hub: Any = None,
		provider_transport: Any = None,
	) -> dict[str, Any]:
		"""Receive one delegation request envelope; return one response envelope.

		Contract shape is validated loudly (unknown/missing fields fail per the
		S1 contract family). Actor resolution uses the existing resolver with
		the runtime hub passed through (R5 activation) — no parallel
		resolution path. Engine execution uses the authoritative orchestrator
		via ``execute_persona_only``; the response echoes request identity.

		M.5.3 (DP-1, D-M5.3-1): when the host passes ``provider_transport``,
		the delegated path is provider-backed — the engine assembles the M.5.2
		provider request artefact, hands it to the host-owned transport
		(provider execution authority remains ``invoke_provider``), and
		interprets the provider-mediated response (D-M5.3-2/3/4). Without the
		transport the prompt-producing delegated path is unchanged (Mode B).
		"""
		if not isinstance(envelope, Mapping):
			raise TypeError("delegation envelope must be a mapping")
		request = self._delegation_ingress(envelope)
		resolved = self._resolve_delegation_actor(
			request, repo_root=repo_root, runtime_hub=runtime_hub
		)

		context = self._delegation_execution_context(request)

		if provider_transport is not None:
			# Provider-backed delegated execution (AC-4 separation): the
			# artefact is the engine's capability construction (persona
			# materialisation -> prompt build -> projection); the host
			# transport performs provider execution under its own authority;
			# the engine interprets the response. Consensus and governance
			# evaluation remain M.5.4 scope (DP-2): the outputs carry the
			# provider-mediated response only, with no engine traces.
			artefact = self._assemble_provider_request_artefact(request, resolved, context)
			provider_response = provider_transport(artefact)
			outputs = self._interpret_provider_response(provider_response)
			# D-8 (readiness §9.3/§9.4): echo the Chorais-assigned delegation
			# counter and identity verbatim from the request. The facade never
			# re-derives identity (S1 crossing freeze: no chorais imports).
			replay_metadata = {
				key: request.runtime_metadata[key]
				for key in ("delegation_counter", "delegation_identity")
				if key in request.runtime_metadata
			}
			return self._delegation_response_envelope(
				DelegationResponse(
					execution_id=request.execution_id,
					actor_reference=request.actor_reference,
					outputs=outputs,
					traces=(),
					governance_outcomes={},
					adjudication_outcomes={},
					memory_outputs=(),
					replay_metadata=replay_metadata,
				)
			)

		result = self.execute_persona_only(resolved, context)

		# D-8 (readiness §9.3/§9.4): echo the Chorais-assigned delegation
		# counter and identity verbatim from the request. The facade never
		# re-derives identity (S1 crossing freeze: no chorais imports).
		replay_metadata = {
			key: request.runtime_metadata[key]
			for key in ("delegation_counter", "delegation_identity")
			if key in request.runtime_metadata
		}
		response = DelegationResponse(
			execution_id=request.execution_id,
			actor_reference=request.actor_reference,
			# Prompt-level persona output (output_payload verbatim) — the
			# recorded M.5 boundary: fabricated execution / absent provider
			# execution are engine deficiencies, not bridge concerns.
			outputs=dict(result.output_payload),
			traces=tuple(result.trace_event_ids),
			governance_outcomes=dict(result.metadata.get("governance", {})),
			adjudication_outcomes={},
			memory_outputs=(),
			replay_metadata=replay_metadata,
		)
		return self._delegation_response_envelope(response)

	@staticmethod
	def _interpret_provider_response(response: Any) -> dict[str, Any]:
		"""Interpret the host transport's provider response into response outputs.

		D-M5.3-2/3/4: the host transport returns a dict mirroring the canonical
		ProviderResponse fields; the engine interprets it into the response
		contract's outputs — ``output`` (provider-mediated text) plus a
		``provider`` block (provider_name / model_name / metadata). Raw output
		carriage is deferred (no contract expansion, D-M5.3-4). Shape validation
		is loud (M-S9): malformed provider responses are contract violations,
		not silent degradations.
		"""
		if not isinstance(response, Mapping):
			raise TypeError("provider response must be a mapping")
		provider_name = response.get("provider_name")
		if not isinstance(provider_name, str) or not provider_name.strip():
			raise ValueError(
				"provider response must carry a non-empty string provider_name"
			)
		output_text = response.get("output_text")
		if not isinstance(output_text, str):
			raise ValueError(
				"provider response must carry a string output_text "
				f"(got {type(output_text).__name__})"
			)
		model_name = response.get("model_name")
		if model_name is not None and not isinstance(model_name, str):
			raise ValueError(
				"provider response model_name must be a string or None "
				f"(got {type(model_name).__name__})"
			)
		metadata = response.get("metadata")
		return {
			"output": output_text,
			"provider": {
				"provider_name": provider_name,
				"model_name": model_name,
				"metadata": dict(metadata) if isinstance(metadata, Mapping) else {},
			},
		}

	@staticmethod
	def _delegation_ingress(envelope: Mapping[str, Any]) -> DelegationRequest:
		"""Validate the NATOS delegation envelope and materialise the request.

		Single implementation of the S1 contract-shape validation shared by
		delegated execution and M.5.2 provider-request assembly: contract shape
		is validated loudly (unknown/missing fields fail per the S1 contract
		family).
		"""
		if envelope.get("envelope_kind") != "delegation":
			raise ValueError(
				f"delegation envelope_kind must be 'delegation', got {envelope.get('envelope_kind')!r}"
			)
		if envelope.get("envelope_type") != "delegation.request":
			raise ValueError(
				f"delegation envelope_type must be 'delegation.request', "
				f"got {envelope.get('envelope_type')!r}"
			)
		payload = envelope.get("payload")
		if not isinstance(payload, Mapping):
			raise TypeError("delegation envelope payload must be a mapping")
		return DelegationRequest.from_dict(payload)

	@staticmethod
	def _resolve_delegation_actor(
		request: DelegationRequest,
		*,
		repo_root: Path | str,
		runtime_hub: Any = None,
	) -> PersonaModel:
		"""Resolve the delegated actor through the single resolver path (R5).

		Shared by delegated execution and M.5.2 provider-request assembly —
		no parallel resolution path. Non-persona actors fail loudly (S7:
		cluster/arbiter actors are deferred or separately ruled).
		"""
		from cognition.registry.resolve import resolve_reference

		resolved = resolve_reference(
			kind=request.actor_type.value,
			reference=request.actor_reference,
			repo_root=Path(repo_root),
			runtime_hub=runtime_hub,
		)
		if not isinstance(resolved, PersonaModel):
			raise ValueError(
				f"delegated actor '{request.actor_reference}' did not resolve to a PersonaModel"
			)
		return resolved

	def assemble_provider_request(
		self,
		envelope: Mapping[str, Any],
		*,
		repo_root: Path | str,
		runtime_hub: Any = None,
	) -> dict[str, Any]:
		"""Assemble the provider-ready execution request for one delegation.

		M.5.2 (prompt projection and provider request assembly): transform the
		materialised cognition representation into a complete provider-ready
		request artefact through the existing chain — persona materialisation
		(resolver), prompt build (shared orchestrator prelude), prompt
		projection (``render_text_prompt``) — without executing anything. DP-1
		assigns provider-request construction to the engine while provider
		execution authority remains with the host (``invoke_provider``).

		Constructs requests only: no provider invocation, no transport, no
		retries, no fallback, no consensus, no governance evaluation, no
		response, no trace events (projection is not execution).

		The artefact mirrors the canonical ``ProviderRequest`` field names
		(provider_name / model_name / signal / parameters / metadata) as a
		plain dict — the S1 crossing freeze means cognition emits plain-dict
		contracts and never imports chorais. The host converts it to the typed
		``ProviderRequest`` at the M.5.3 execution seam, where the wall-clock
		signal timestamp is assigned; the artefact carries ``signal.timestamp
		= None`` so identical inputs yield byte-identical artefacts regardless
		of execution time (D-8 wall-clock exclusion).

		Routing comes from the delegation contract's ``runtime_metadata``
		(DP-7: routing remains host-owned execution metadata — cognition
		neither selects nor defaults providers). A request without provider
		routing is not provider-ready and fails loudly (M-S9).
		"""
		if not isinstance(envelope, Mapping):
			raise TypeError("delegation envelope must be a mapping")
		request = self._delegation_ingress(envelope)
		resolved = self._resolve_delegation_actor(
			request, repo_root=repo_root, runtime_hub=runtime_hub
		)
		context = self._delegation_execution_context(request)
		return self._assemble_provider_request_artefact(request, resolved, context)

	def _assemble_provider_request_artefact(
		self,
		request: DelegationRequest,
		resolved: PersonaModel,
		context: ExecutionContext,
	) -> dict[str, Any]:
		"""Build the provider-ready artefact for one materialised delegation.

		Shared by ``assemble_provider_request`` (M.5.2 seam) and the M.5.3
		provider-backed delegated path in ``execute_delegation`` — one assembly
		implementation, no parallel artefact construction. Inputs are the
		already-ingressed request, the resolved actor and the engine-native
		execution context.
		"""
		provider = request.runtime_metadata.get("provider")
		if not isinstance(provider, str) or not provider.strip():
			raise ValueError(
				"delegated request carries no provider routing; provider-ready "
				"request assembly requires runtime_metadata['provider']"
			)
		model = request.runtime_metadata.get("model")
		model_name = model if isinstance(model, str) and model.strip() else None

		stage = self.orchestrator.prepare_persona_prompt(resolved, context)
		rendered = render_text_prompt(stage.prompt)

		# D-8 (readiness §9.3/§9.4): echo the Chorais-assigned delegation
		# counter and identity verbatim from the request. Never re-derived
		# here (S1 crossing freeze: no chorais imports); empty for the
		# identity-less non-seam callers, mirroring the response contract.
		replay_metadata = {
			key: request.runtime_metadata[key]
			for key in ("delegation_counter", "delegation_identity")
			if key in request.runtime_metadata
		}
		governance_contract = request.governance_metadata.get("governance_contract")
		governance_contract = (
			governance_contract if isinstance(governance_contract, Mapping) else {}
		)

		metadata: dict[str, Any] = {
			"execution_id": request.execution_id,
			"stage_id": request.stage_id,
			"actor_reference": request.actor_reference,
			"actor_type": request.actor_type.value,
			# Canonical task input, verbatim (DR-S6-2 lineage surface).
			"query": request.query,
			# D-7/D-8 replay carriage: echo-only, same keys as the response
			# contract's replay_metadata.
			"replay_metadata": replay_metadata,
			"governance": {
				"profile_id": context.governance.profile_id,
				"policy_version": context.governance.policy_version,
				"risk_level": context.risk_level,
				"governance_contract": dict(governance_contract),
			},
			"routing": dict(context.routing_metadata),
			# Behaviour-state carriage (D-2 position: active_modes carried,
			# triggered_modes stay engine-derived).
			"behaviour_state": dict(stage.behaviour_state),
			"memory_references": list(request.memory_references),
			# Structured projection source, verbatim — keeps the builder ->
			# projection chain auditable (the rendered text is its USER/SYSTEM
			# projection; DR-S6-5: the query alone is the USER section).
			"prompt": stage.prompt,
		}
		return {
			"provider_name": provider,
			"model_name": model_name,
			"signal": {
				"text": rendered,
				"metadata": {
					"persona_id": resolved.persona_id,
					"version": resolved.version,
					"projection": {
						"builder": "PersonaPromptBuilder",
						"renderer": "render_text_prompt",
					},
				},
				# Engine-composed signal from a persona specification; the
				# host assigns the wall-clock timestamp at materialisation.
				"source": "system",
				"timestamp": None,
			},
			# Host-supplied execution parameters, propagated verbatim —
			# cognition neither defaults nor interprets provider parameters.
			"parameters": dict(request.execution_parameters),
			"metadata": metadata,
		}

	@staticmethod
	def _delegation_execution_context(request: DelegationRequest) -> ExecutionContext:
		"""Translate the DelegationRequest into the engine-native ExecutionContext.

		F2: no third ExecutionContext — the engine-native contract is reused;
		the translation is one-way at the boundary.
		"""
		governance_contract = request.governance_metadata.get("governance_contract")
		governance_contract = governance_contract if isinstance(governance_contract, Mapping) else {}
		risk_level = request.governance_metadata.get("risk_level")
		if not isinstance(risk_level, str) or not risk_level.strip():
			risk_level = "low"

		routing: dict[str, str] = {}
		provider = request.runtime_metadata.get("provider")
		model = request.runtime_metadata.get("model")
		if isinstance(provider, str) and provider:
			routing["provider"] = provider
		if isinstance(model, str) and model:
			routing["model"] = model

		determinism_seed = request.runtime_metadata.get("determinism_seed")
		if not isinstance(determinism_seed, str) or not determinism_seed:
			determinism_seed = request.execution_id

		return ExecutionContext(
			execution_id=request.execution_id,
			request_id=request.stage_id,
			input_payload={
				"query": request.query,
				"memory_references": list(request.memory_references),
			},
			user_intent=request.query,
			risk_level=risk_level,
			cluster_type=None,
			governance=GovernanceContext(
				profile_id=str(governance_contract.get("governance_profile_id") or "default"),
				policy_version=str(governance_contract.get("governance_schema_version") or "1.0.0"),
				rights=dict(governance_contract),
			),
			determinism_seed=determinism_seed,
			routing_metadata=routing,
			metadata=dict(request.context),
		)

	@staticmethod
	def _delegation_response_envelope(response: DelegationResponse) -> dict[str, Any]:
		"""Wrap the response contract in a NATOS delegation envelope dict.

		Shape mirrors ``NatosEnvelope.to_dict()`` (V1) exactly without
		importing chorais; fidelity is proven by SDK hydrator round-trips in
		the S3 tests.
		"""
		payload = response.to_dict()
		trace_hash = hashlib.sha256(json.dumps(payload, sort_keys=True, default=str).encode()).hexdigest()
		identity = response.replay_metadata.get("delegation_identity")
		if isinstance(identity, str) and identity.strip():
			# D-8 (readiness §9.3): the response envelope id derives from the
			# echoed delegation identity. Identity-less responses (non-seam
			# callers) keep an operational unique id.
			envelope_id = f"delegation-response-{identity}"
		else:
			envelope_id = f"delegation-response-{uuid4()}"
		return {
			"natos_version": "1.0.0",
			"envelope_kind": "delegation",
			"envelope_type": "delegation.response",
			"envelope_version": 1,
			"id": envelope_id,
			"trace_hash": trace_hash,
			"created_at": datetime.now(timezone.utc).isoformat(),
			"metadata": {"execution_id": response.execution_id},
			"payload": payload,
		}


def main() -> int:
	from cognition.cli.main import main as cli_main

	return cli_main()


if __name__ == "__main__":
	raise SystemExit(main())
