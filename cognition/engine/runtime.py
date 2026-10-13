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
from typing import Any, Callable, Mapping, Sequence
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
from cognition.delegation.contracts import (
	ActorType,
	DelegationRequest,
	DelegationResponse,
)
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
		*,
		persona_execution: Callable[
			[Sequence[PersonaModel], ExecutionContext], Sequence[PersonaExecutionResult]
		]
		| None = None,
	) -> CognitionExecutionResult:
		"""Execute the authoritative pipeline; the fan-out stage is injectable.

		Batch P P2 pass-through (authority: P-R3 commencement + P-R4 D1/D2;
		P-S2/A3.2; DECOR-X.9.1; charter §6.2): default ``None`` keeps the
		deterministic fan-out byte-identical; a provided stage provider-
		mediates ONLY the fan-out inside the same centralised pipeline (P-R4
		D1: governance, admissibility, consensus, cluster coordination and
		trace flow remain authoritative and centralised).
		"""
		try:
			result = self.orchestrator.execute(
				cluster_model, persona_models, context, persona_execution=persona_execution
			)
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
		resolution path. Engine execution uses the authoritative orchestrator:
		persona actors via ``execute_persona_only``; cluster actors (Batch O
		O1 route materialisation; Batch P P2 provider-backed variant) via
		``_execute_cluster_delegation`` / ``_execute_cluster_delegation_provider``
		— member resolution through the single resolver path, the full
		orchestrator pipeline (fan-out, epistemic scoring, cluster weights,
		consensus aggregation, cluster execution, governance evaluation), and
		response mapping. The response echoes request identity.

		Batch O O4/O1: cluster actors are accepted at the entry through the
		single resolver path and execute through the materialised cluster
		route; the M.5.2 provider-request assembly path remains persona-only.

		M.5.3 (DP-1, D-M5.3-1): when the host passes ``provider_transport``,
		the delegated persona path is provider-backed — the engine assembles
		the M.5.2 provider request artefact, hands it to the host-owned
		transport (provider execution authority remains ``invoke_provider``),
		and interprets the provider-mediated response (D-M5.3-2/3/4).

		Batch P P2 (authority: P-R3 commencement + P-R4 D1/D2; P-S2/A3.2;
		DECOR-X.9.1; charter §6.2): a cluster actor arriving WITH a host
		transport and provider routing takes the provider-backed governed
		cluster route (``_execute_cluster_delegation_provider``) — the same
		authoritative pipeline with a provider-mediated fan-out stage (D1:
		the existing authoritative pipeline is extended, never replaced;
		governance, admissibility, consensus, cluster coordination and trace
		flow remain authoritative and centralised). Provider routing is still
		required: a cluster actor with a transport but no
		``runtime_metadata['provider']`` fails loudly before any execution
		(the M-S9 routing message, shared with the M.5.2 assembly path).
		Without the transport the prompt-producing delegated path is unchanged
		(Mode B; the deterministic cluster route is unchanged byte-for-byte).
		"""
		if not isinstance(envelope, Mapping):
			raise TypeError("delegation envelope must be a mapping")
		request = self._delegation_ingress(envelope)
		resolved = self._resolve_delegation_actor(
			request, repo_root=repo_root, runtime_hub=runtime_hub, accept_cluster=True
		)
		if isinstance(resolved, ClusterModel):
			# Batch O O1 (route materialisation): cluster actors — accepted at
			# the delegation entry by O4 (A1 cluster-authorisation lift +
			# O-R11; supersedes the S7 §16.25.2 deferral for cluster actors) —
			# never enter the persona machinery (the certified MVP surface is
			# single-persona; a cluster executed through the persona path would
			# be fabricated execution).
			#
			# Batch P P2 (authority: P-R3 commencement + P-R4 D1/D2; P-S2/A3.2;
			# DECOR-X.9.1; charter §6.2): with a host transport the route is
			# provider-backed — the same authoritative pipeline with a
			# provider-mediated fan-out stage (D1: the existing authoritative
			# pipeline is extended, never replaced; governance, admissibility,
			# consensus, cluster coordination and trace flow remain
			# authoritative and centralised). Provider routing is still
			# required: a cluster actor with a transport but no
			# runtime_metadata['provider'] fails loudly BEFORE any execution
			# (the M-S9 routing message, shared with the M.5.2 assembly path).
			# Without the transport the prompt-level deterministic route of O1
			# is unchanged byte-for-byte.
			if provider_transport is not None:
				return self._execute_cluster_delegation_provider(
					request,
					resolved,
					repo_root=repo_root,
					runtime_hub=runtime_hub,
					provider_transport=provider_transport,
				)
			return self._execute_cluster_delegation(
				request, resolved, repo_root=repo_root, runtime_hub=runtime_hub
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

	def _execute_cluster_delegation(
		self,
		request: DelegationRequest,
		cluster_model: ClusterModel,
		*,
		repo_root: Path | str,
		runtime_hub: Any = None,
	) -> dict[str, Any]:
		"""Execute one delegated cluster actor through the orchestrator pipeline.

		Batch O O1 (executor materialisation): resolve the cluster's member
		personas through the single resolver path (R5), execute the
		authoritative orchestrator pipeline via ``execute`` (fan-out, epistemic
		scoring, cluster weights, consensus aggregation, cluster execution,
		governance evaluation — O-R10: consensus precedes arbitration, which
		stays inert), and map the result into the response contract. The route
		is prompt-level deterministic: no provider execution occurs on any
		cluster path.
		"""
		members = self._resolve_cluster_members(
			cluster_model, repo_root=repo_root, runtime_hub=runtime_hub
		)
		context = self._delegation_execution_context(request)
		# Batch O O5 (governance carriage): author governance from the cluster
		# contract's governance_spec when the path carries no envelope-borne
		# contract (N2 posture — envelope-borne carriage always wins).
		context = self._apply_authored_governance_carriage(
			cluster_model, request, context
		)
		result = self.execute(cluster_model, members, context)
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
			# Prompt-level cluster output (output_payload verbatim) — the
			# recorded M.5 boundary applies to the cluster route: fabricated
			# execution / absent provider execution are engine deficiencies,
			# not bridge concerns.
			outputs=dict(result.output_payload),
			# The cluster route finalises a real deterministic trace; its
			# canonical hash is carried as a string trace reference (permissive
			# trace ruling, tech lead 2026-09-29 — delegation contracts).
			traces=(result.trace_hash,),
			governance_outcomes=dict(result.metadata.get("governance", {})),
			# No arbitration occurred (O-R10: consensus precedes arbitration;
			# the arbiter evaluation path stays inert in O1).
			adjudication_outcomes={},
			memory_outputs=(),
			replay_metadata=replay_metadata,
		)
		return self._delegation_response_envelope(response)

	def _execute_cluster_delegation_provider(
		self,
		request: DelegationRequest,
		cluster_model: ClusterModel,
		*,
		repo_root: Path | str,
		runtime_hub: Any = None,
		provider_transport: Any,
	) -> dict[str, Any]:
		"""Execute one delegated cluster actor through the provider-backed route.

		Batch P P2 (authority: P-R3 commencement + P-R4 D1/D2; P-S2/A3.2;
		DECOR-X.9.1; charter §6.2). The SAME authoritative pipeline as the
		deterministic cluster route (``_execute_cluster_delegation``): member
		resolution through the single resolver path (R5), the O5 authored
		governance carriage, the orchestrator pipeline (fan-out, epistemic
		scoring, cluster weights, consensus aggregation, cluster execution,
		governance evaluation — O-R10: consensus precedes arbitration), and
		response mapping with D-8 identity echo. The fan-out stage alone is
		provider-mediated: each member's M.5.2 provider request artefact is
		assembled by the engine and handed to the host-owned transport
		(provider execution authority remains with the host, DP-1), the
		response is interpreted (D-M5.3-2/3/4), and the member's output
		payload carries the provider-mediated output with its provider block.

		P-R4 D1: the existing authoritative pipeline is extended, never
		replaced — governance, admissibility (ceilings-before-fan-out,
		enforced inside ``execute`` BEFORE fan-out), consensus, cluster
		coordination and trace flow remain authoritative and centralised; no
		alternative execution pipeline is created.
		"""
		self._require_provider_routing(request)
		members = self._resolve_cluster_members(
			cluster_model, repo_root=repo_root, runtime_hub=runtime_hub
		)
		context = self._delegation_execution_context(request)
		# Batch O O5 (governance carriage): author governance from the cluster
		# contract's governance_spec when the path carries no envelope-borne
		# contract (N2 posture — envelope-borne carriage always wins).
		context = self._apply_authored_governance_carriage(
			cluster_model, request, context
		)

		def persona_execution(
			persona_models: Sequence[PersonaModel],
			execution_context: ExecutionContext,
		) -> Sequence[PersonaExecutionResult]:
			def invoke_member(model: PersonaModel, stage: Any) -> dict[str, Any]:
				artefact = self._assemble_provider_request_artefact(
					request, model, execution_context, stage=stage
				)
				provider_response = provider_transport(artefact)
				outputs = self._interpret_provider_response(provider_response)
				return {
					"output": outputs["output"],
					"provider": outputs["provider"],
				}

			return self.orchestrator.execute_personas_via_provider(
				persona_models, execution_context, invoke_member
			)

		result = self.execute(
			cluster_model, members, context, persona_execution=persona_execution
		)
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
			outputs=dict(result.output_payload),
			# The provider-backed route finalises a real deterministic trace;
			# its canonical hash is carried as a string trace reference
			# (permissive trace ruling, tech lead 2026-09-29 — delegation
			# contracts).
			traces=(result.trace_hash,),
			governance_outcomes=dict(result.metadata.get("governance", {})),
			# No arbitration occurred (O-R10: consensus precedes arbitration;
			# the arbiter evaluation path stays inert on the cluster route).
			adjudication_outcomes={},
			memory_outputs=(),
			replay_metadata=replay_metadata,
		)
		return self._delegation_response_envelope(response)

	@staticmethod
	def _resolve_cluster_members(
		cluster_model: ClusterModel,
		*,
		repo_root: Path | str,
		runtime_hub: Any = None,
	) -> list[PersonaModel]:
		"""Resolve a cluster's member personas through the single resolver path (R5).

		Membership is the cluster contract's ``persona_ids``, consumed in
		declared order (the orchestrator sorts deterministically per stage).
		Stdlib clusters declare no membership (the chord adapter materialises
		an empty list — the chord sources declare none), so an empty
		membership fails loudly here: fan-out over an undeclared membership
		would be fabricated execution. Each member resolves through
		``resolve_reference`` — the same single resolver path as actor
		resolution; a member that does not resolve to a PersonaModel fails
		loudly naming the cluster and the member.
		"""
		member_references = [str(reference) for reference in (cluster_model.persona_ids or [])]
		if not member_references:
			raise ValueError(
				f"cluster actor '{cluster_model.cluster_id}@{cluster_model.version}' "
				"declares no member personas: cluster fan-out requires declared "
				"membership (cluster.persona_ids); stdlib clusters currently "
				"materialise with empty membership"
			)
		from cognition.registry.resolve import resolve_reference

		members: list[PersonaModel] = []
		for reference in member_references:
			try:
				resolved = resolve_reference(
					kind="persona",
					reference=reference,
					repo_root=Path(repo_root),
					runtime_hub=runtime_hub,
				)
			except ValueError as exc:
				raise ValueError(
					f"cluster '{cluster_model.cluster_id}@{cluster_model.version}' "
					f"member '{reference}' could not be resolved: {exc}"
				) from exc
			if not isinstance(resolved, PersonaModel):
				raise ValueError(
					f"cluster '{cluster_model.cluster_id}@{cluster_model.version}' "
					f"member '{reference}' did not resolve to a PersonaModel"
				)
			members.append(resolved)
		return members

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
		accept_cluster: bool = False,
	) -> "PersonaModel | ClusterModel":
		"""Resolve the delegated actor through the single resolver path (R5).

		Shared by delegated execution and M.5.2 provider-request assembly —
		no parallel resolution path. Persona actors resolve to PersonaModel.
		Cluster actors resolve to ClusterModel only when ``accept_cluster`` is
		set (Batch O O4 entry wiring: cluster actors are authorised for Batch O
		by the A1 lift and O-R11 — supersedes the S7 §16.25.2 deferral for
		cluster actors); the M.5.2 assembly path stays persona-only. All other
		non-persona actors still fail loudly (S7: arbiter actors remain
		deferred or separately ruled).
		"""
		from cognition.registry.resolve import resolve_reference

		resolved = resolve_reference(
			kind=request.actor_type.value,
			reference=request.actor_reference,
			repo_root=Path(repo_root),
			runtime_hub=runtime_hub,
		)
		if isinstance(resolved, PersonaModel):
			return resolved
		if (
			accept_cluster
			and request.actor_type is ActorType.CLUSTER
			and isinstance(resolved, ClusterModel)
		):
			return resolved
		if request.actor_type is ActorType.CLUSTER and accept_cluster:
			raise ValueError(
				f"cluster actor '{request.actor_reference}' did not resolve to a ClusterModel"
			)
		raise ValueError(
			f"delegated actor '{request.actor_reference}' did not resolve to a PersonaModel"
		)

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

	@staticmethod
	def _require_provider_routing(request: DelegationRequest) -> str:
		"""Fail loudly when a delegated request carries no provider routing (M-S9).

		Single source of the routing refusal message, shared by the M.5.2
		request-assembly path and the Batch P P2 provider-backed cluster
		route (P-R3/P-R4; P-S2/A3.2): a provider-backed path requires
		``runtime_metadata['provider']`` (DP-7: routing remains host-owned
		execution metadata — cognition neither selects nor defaults
		providers).
		"""
		provider = request.runtime_metadata.get("provider")
		if not isinstance(provider, str) or not provider.strip():
			raise ValueError(
				"delegated request carries no provider routing; provider-ready "
				"request assembly requires runtime_metadata['provider']"
			)
		return provider

	def _assemble_provider_request_artefact(
		self,
		request: DelegationRequest,
		resolved: PersonaModel,
		context: ExecutionContext,
		*,
		stage: Any = None,
	) -> dict[str, Any]:
		"""Build the provider-ready artefact for one materialised delegation.

		Shared by ``assemble_provider_request`` (M.5.2 seam), the M.5.3
		provider-backed delegated path in ``execute_delegation``, and the
		Batch P P2 provider-backed cluster fan-out (per-member; the stage
		prepared by the shared orchestrator prompt stage is passed through so
		each member is prepared exactly once). One assembly implementation, no
		parallel artefact construction. Inputs are the already-ingressed
		request, the resolved actor and the engine-native execution context.
		"""
		provider = self._require_provider_routing(request)
		model = request.runtime_metadata.get("model")
		model_name = model if isinstance(model, str) and model.strip() else None

		if stage is None:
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
		# Latent defect (declared and fixed, O1): the NATOS envelope freezes
		# mappings recursively (sequences become tuples), but the engine-native
		# governance consumers require list sequences (orchestrator
		# ``_evaluate_governance``: forbidden_output_fields; arbiter
		# ``_apply_policy``: redacted/required/granted output rights). The F2
		# translation converts top-level frozen sequences to lists so
		# envelope-borne governance rights are engine-consumable. Persona-path
		# behaviour is unchanged: no pinned test carries list-bearing rights.
		rights = {
			str(key): list(value) if isinstance(value, tuple) else value
			for key, value in governance_contract.items()
		}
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
				rights=rights,
			),
				determinism_seed=determinism_seed,
				routing_metadata=routing,
				metadata=dict(request.context),
			)

	@staticmethod
	def _apply_authored_governance_carriage(
		cluster_model: ClusterModel,
		request: DelegationRequest,
		context: ExecutionContext,
	) -> ExecutionContext:
		"""Author governance carriage from the cluster contract (Batch O O5).

		Charter-evaluation item 15 / closure criterion C4 (ADOPT): cluster paths
		are ungoverned today — the N2 ingress pattern exists at the persona seam
		only. This applies the N2 posture (Batch N session-log §N.2) to the
		cluster execution path, engine-side:

		- governance is authored ONLY where the delegated execution path carries
		  no governance carriage and the cluster declares an authored
		  ``governance_spec`` — there is no universal all-context authoring and
		  the Activation Default OFF posture is preserved (a spec-less cluster
		  keeps today's ``default`` profile); an envelope-borne
		  ``governance_contract`` always wins: pre-existing governance is
		  preserved untouched, mirroring the persona governance-metadata writer
		  (chorais/runtime/persona_executor.py — cited, never imported);
		- translation shapes (both engine-consumable, loud on violations — an
		  unknown shape never silently degrades):
		  * chord-nested (cognition/registry/chord_adapter.py): the spec carries
		    a ``governance`` family mapping — ``profile`` names the profile and
		    the nested ``governance`` mapping carries the rights; the other
		    chord families (identity/compatibility/lifecycle/forensics/ethics)
		    are out of governance-carriage scope;
		  * flat (JSON manifests): ``governance_profile_id`` /
		    ``governance_schema_version`` name the profile and policy version,
		    and every remaining entry is a governance right;
		- the same top-level tuple→list translation as the envelope path (O1 F2
		  fix) keeps frozen-sequence rights engine-consumable;
		- ``max_cluster_fanout`` is admissibility configuration, not an output
		  right: it is NOT copied into the governance rights (which would
		  mislabel its resolved source). The orchestrator's fan-out ceiling
		  stage resolves an envelope-borne ceiling from the rights and an
		  authored ceiling from the cluster contract itself.

		S1 crossing freeze: engine-native only — no chorais imports.
		"""
		contract = request.governance_metadata.get("governance_contract")
		if isinstance(contract, Mapping) and contract:
			# Pre-existing (envelope-borne) carriage wins — preserved untouched.
			return context
		spec = cluster_model.governance_spec
		if spec is None:
			return context
		if not isinstance(spec, Mapping):
			raise ValueError(
				f"cluster '{cluster_model.cluster_id}@{cluster_model.version}' "
				f"declares governance_spec of type {type(spec).__name__}: "
				"governance_spec must be a mapping when provided"
			)
		if not spec:
			return context
		if "governance" in spec:
			# Chord-nested shape (chord_adapter materialisation).
			if "governance_profile_id" in spec or "governance_schema_version" in spec:
				raise ValueError(
					f"cluster '{cluster_model.cluster_id}@{cluster_model.version}' "
					"declares both chord-nested and flat governance keys in its "
					"governance_spec: the shape is ambiguous and is refused loudly"
				)
			nested = spec["governance"]
			if nested is not None and not isinstance(nested, Mapping):
				raise ValueError(
					f"cluster '{cluster_model.cluster_id}@{cluster_model.version}' "
					"declares a non-mapping governance_spec.governance family: "
					"the chord-nested governance family must be a mapping"
				)
			profile = spec.get("profile")
			if profile is not None and not isinstance(profile, str):
				raise ValueError(
					f"cluster '{cluster_model.cluster_id}@{cluster_model.version}' "
					"declares a non-string governance_spec.profile: profile names "
					"must be strings"
				)
			policy_version = "1.0.0"
			right_entries: Mapping[str, Any] = (
				nested if isinstance(nested, Mapping) else {}
			)
		else:
			profile = spec.get("governance_profile_id")
			if profile is not None and not isinstance(profile, str):
				raise ValueError(
					f"cluster '{cluster_model.cluster_id}@{cluster_model.version}' "
					"declares a non-string governance_spec.governance_profile_id: "
					"profile names must be strings"
				)
			policy_version = spec.get("governance_schema_version")
			if policy_version is not None and not isinstance(policy_version, str):
				raise ValueError(
					f"cluster '{cluster_model.cluster_id}@{cluster_model.version}' "
					"declares a non-string governance_spec.governance_schema_version: "
					"policy versions must be strings"
				)
			right_entries = {
				key: value
				for key, value in spec.items()
				if key not in ("governance_profile_id", "governance_schema_version")
			}
		rights = {
			str(key): list(value) if isinstance(value, tuple) else value
			for key, value in right_entries.items()
			if key != "max_cluster_fanout"
		}
		governance = GovernanceContext(
			profile_id=str(profile) if profile else "default",
			policy_version=str(policy_version) if policy_version else "1.0.0",
			rights=rights,
		)
		return replace(context, governance=governance)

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
