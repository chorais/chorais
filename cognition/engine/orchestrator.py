"""
Cognition Engine Orchestrator Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from dataclasses import replace
from typing import Any, Callable, Mapping, NamedTuple, Sequence

from cognition.behaviour.engine import BehaviourEngine
from cognition.consensus.engine import ConsensusEngine
from cognition.context import (
    activation_echo_view,
    derive_context,
    echo_view,
    evaluate_persona_triggers,
    has_surfaced_result,
)
from cognition.engine.contracts import (
    ClusterExecutionResult,
    ClusterModel,
    CognitionExecutionResult,
    ConsensusResult,
    ExecutionContext,
    PersonaExecutionResult,
    PersonaModel,
)
from cognition.engine.exceptions import OrchestrationError
from cognition.epistemic_ops.engine import EpistemicOpsEngine
from cognition.hooks.runtime import HookRuntime
from cognition.io.validator import IOValidator
from cognition.memory.manager import MemoryManager
from cognition.metadata.engine import MetadataPropagationEngine
from cognition.trace.engine import TraceEngine
from cognition.weights.engine import WeightCompositionEngine
from cognition.prompt_builder.cluster import ClusterPromptBuilder
from cognition.prompt_builder.persona import PersonaPromptBuilder


class PersonaPromptStage(NamedTuple):
    """Deterministic pre-execution prompt stage for one persona.

    Single shared implementation of the memory-scope -> before-hooks ->
    context-derivation -> behaviour -> weights -> prompt-build sequence,
    consumed by persona execution (``_execute_personas``) and provider-request
    assembly (``CognitionEngineRuntime.assemble_provider_request``, M.5.2) so
    the two paths cannot drift. Recording trace events stays with the execution
    caller: prompt projection is not execution and records no traces.
    """

    memory_snapshot: Mapping[str, Any]
    before_hooks: Mapping[str, Any]
    behaviour_state: Mapping[str, Any]
    effective_weights: Mapping[str, float]
    prompt: Mapping[str, Any]
    # M.5.4.D-4: full engine-derived context bundle (additive, deterministic,
    # fail-closed). None when no derived surface produced a classification/
    # score (D-2 gating precedent). The prompt carries the echo_view reduction;
    # the execution caller records this full bundle as the derivation trace.
    derived_context: Mapping[str, Any] | None = None
    # M.5.4.D-6 (DP-D6-a): full Family-A trigger-evaluation record, present
    # only when the activation gate is enabled AND a derived bundle surfaced
    # (D-2 gating precedent). The prompt carries the activation_echo_view
    # reduction (present iff >= 1 firing, AC-VA-2/AC-VA-3 delta confinement);
    # the execution caller records this full record as the evaluate_triggers
    # trace. None when the gate is off — stage shape unchanged, prompts
    # byte-identical to the pre-D-6 baseline (R-D6-0 observational scope).
    trigger_activation: Mapping[str, Any] | None = None


class CognitionOrchestrator:
    """
    CognitionOrchestrator coordinates the full cognition pipeline:

        1. Validate input payload
        2. Pre-execution hooks
        3. Memory initialisation
        4. Pre-execution behaviour evaluation
        5. Persona execution
        6. Epistemic operations
        7. Weight composition
        8. Consensus aggregation
        9. Metadata propagation
        10. Cluster-level execution
        11. Governance evaluation
        12. Trace finalisation

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def __init__(
        self,
        hooks: HookRuntime,
        memory: MemoryManager,
        behaviour: BehaviourEngine,
        epistemic_ops: EpistemicOpsEngine,
        weights: WeightCompositionEngine,
        consensus: ConsensusEngine,
        metadata: MetadataPropagationEngine,
        validator: IOValidator,
        trace: TraceEngine,
        trigger_activation: bool = False,
    ) -> None:
        self.hooks = hooks
        self.memory = memory
        self.behaviour = behaviour
        self.epistemic_ops = epistemic_ops
        self.weights = weights
        self.consensus = consensus
        self.metadata = metadata
        self.validator = validator
        self.trace = trace
        # M.5.4.D-6 (DP-D6-a): Family-A trigger activation gate. Default OFF;
        # enabled only for the authorised validation run. A constructor flag —
        # never an environment read — keeps evaluation deterministic and
        # provider-independent (R-D3-5, RG-D6-9).
        self.trigger_activation = trigger_activation

    # ---------------------------------------------------------
    # Top-level entrypoint
    # ---------------------------------------------------------

    def execute(
        self,
        cluster_model: ClusterModel,
        persona_models: Sequence[PersonaModel],
        context: ExecutionContext,
        *,
        persona_execution: Callable[
            [Sequence[PersonaModel], ExecutionContext],
            Sequence[PersonaExecutionResult],
        ]
        | None = None,
    ) -> CognitionExecutionResult:
        """
        Execute the full cognition pipeline.

        Args:
            cluster_model: ClusterModel for this run.
            persona_models: Sequence of PersonaModel.
            context: ExecutionContext for this run.
            persona_execution: Optional fan-out stage override (Batch P P2:
                provider-backed governed cluster path; authority P-R3
                commencement + P-R4 D1/D2; P-S2/A3.2; DECOR-X.9.1; charter
                §6.2). When provided, ONLY the persona fan-out stage is
                delegated to this callable (provider-mediated member
                execution); every other stage — input validation, the
                admissibility ceiling BEFORE fan-out (ceilings-before-fan-out,
                O5), pre hooks, memory initialisation, pre-execution
                behaviour, epistemic ops, weights, consensus, metadata
                propagation, cluster execution, governance evaluation and
                trace finalisation — runs unchanged and centralised (P-R4 D1:
                the existing authoritative pipeline is extended, never
                replaced; governance, admissibility, consensus, cluster
                coordination and trace flow remain authoritative and
                centralised). Default None keeps the deterministic fan-out
                (``_execute_personas``) byte-identical.

        Returns:
            CognitionExecutionResult

        Raises:
            OrchestrationError: If any stage of orchestration fails.
        """
        try:
            self._validate_input(cluster_model, context)
            self._evaluate_cluster_admissibility(cluster_model, persona_models, context)
            self._run_pre_hooks(cluster_model, context)
            self._initialise_memory(cluster_model, context)
            self._evaluate_pre_behaviour(persona_models, context)

            persona_results = (persona_execution or self._execute_personas)(
                persona_models, context
            )
            epistemic_results = self._apply_epistemic_ops(persona_results, context)
            weighted_results = self._apply_weights(epistemic_results, cluster_model, context)
            consensus_result = self._aggregate_consensus(weighted_results, persona_models, context)
            enriched_results = self._propagate_metadata(weighted_results, context)
            cluster_output = self._execute_cluster(cluster_model, consensus_result, enriched_results, context)
            self._evaluate_governance(cluster_output, context)
            return self._finalise_trace(cluster_output, context)
        except OrchestrationError:
            raise
        except Exception as exc:
            raise OrchestrationError("Cognition orchestration failed") from exc

    # ---------------------------------------------------------
    # Pipeline Stages
    # ---------------------------------------------------------

    def prepare_persona_prompt(
        self,
        model: PersonaModel,
        context: ExecutionContext,
    ) -> PersonaPromptStage:
        """Run the deterministic pre-execution prompt stage for one persona.

        Allocates the persona memory scope, runs the before hooks, evaluates
        pre-execution behaviour, composes effective weights, and builds the
        structured prompt — exactly the prelude persona execution performs,
        shared so provider-request assembly (M.5.2) builds byte-identical
        prompts without executing anything.
        """
        memory_snapshot = self.memory.allocate_persona_scope(
            execution_id=context.execution_id,
            persona_id=model.persona_id,
            spec=model.memory_spec or {},
        )
        before_hooks = self.hooks.run_persona_before(model, context)
        # M.5.4.D-4 (DP-D4-1 Option A): engine-owned deterministic context
        # derivation. Additive only — the canonical query -> user_intent
        # ingress is read, never mutated (RG-2). Fail-closed: derivation
        # never raises past this boundary; unexpected failure leaves
        # derived_context unset and the prompt byte-identical to the pre-D-4
        # baseline. The bundle is threaded to the builder (as its prompt
        # carriage view) only when at least one derived surface produced a
        # classification/score — context yielding no surfaced result
        # materialises unchanged (D-2 gating precedent, RG-3 isolation).
        derived_context: Mapping[str, Any] | None = None
        try:
            bundle = derive_context(context.user_intent)
            if has_surfaced_result(bundle):
                derived_context = bundle
        except Exception:  # pragma: no cover - defensive boundary
            derived_context = None
        # M.5.4.D-6 (DP-D6-a): config-gated Family-A trigger activation.
        # G-2 sequence position: context analysis -> trigger evaluation ->
        # weight composition. Additive + record-only (R-D6-0): consumes the
        # accepted D-4 derived surfaces and emits realised-state activation
        # records; it never mutates weights, behaviour state, modes, output
        # requirements or execution paths. Fail-closed (G-2): evaluation
        # errors leave the stage unset and the prompt byte-identical to the
        # non-activated baseline. The prompt carries the echo view only when
        # at least one trigger fired (AC-VA-2 delta confinement); the full
        # record is threaded to the stage for the gated evaluate_triggers
        # trace. Skipped entirely when the gate is off or no derived bundle
        # surfaced (no surfaced values -> no Family-A trigger can fire).
        trigger_activation: Mapping[str, Any] | None = None
        if self.trigger_activation and derived_context is not None:
            try:
                trigger_activation = evaluate_persona_triggers(
                    model.cognition, derived_context
                )
            except Exception:  # pragma: no cover - fail-closed boundary
                trigger_activation = None
        behaviour_state = self.behaviour.evaluate_pre_execution_behaviour(model, context)
        # M.5.4.D-2: rule-aware composition with the evaluation trace. The
        # trace is materialised only when at least one declared dynamic rule
        # actually executed — personas whose rules are absent, empty or
        # non-matching build byte-identical prompts to the pre-D-2 baseline
        # (RG-3 rule isolation).
        effective_weights, dynamic_rule_trace = self.weights.compose_persona_weights_with_trace(
            model, context
        )
        if not dynamic_rule_trace.get("executed"):
            dynamic_rule_trace = None
        prompt = PersonaPromptBuilder().build(
            model=model,
            context=context,
            effective_weights=effective_weights,
            behaviour_state=behaviour_state,
            memory_snapshot=memory_snapshot,
            dynamic_rule_trace=dynamic_rule_trace,
            derived_context=echo_view(derived_context) if derived_context is not None else None,
            trigger_activation=(
                activation_echo_view(trigger_activation)
                if trigger_activation is not None
                else None
            ),
        )
        return PersonaPromptStage(
            memory_snapshot=memory_snapshot,
            before_hooks=before_hooks,
            behaviour_state=behaviour_state,
            effective_weights=effective_weights,
            prompt=prompt,
            derived_context=derived_context,
            trigger_activation=trigger_activation,
        )

    def _validate_input(self, cluster_model: ClusterModel, context: ExecutionContext) -> None:
        self.validator.validate_input_payload(cluster_model, context.input_payload, context)
        self.trace.record(
            stage="validate_input",
            subsystem="io_validator",
            event_type="validated",
            payload={"execution_id": context.execution_id, "cluster_id": cluster_model.cluster_id},
        )

    def _evaluate_cluster_admissibility(
        self,
        cluster_model: ClusterModel,
        persona_models: Sequence[PersonaModel],
        context: ExecutionContext,
    ) -> None:
        """Cluster fan-out admissibility ceiling (Batch O O5; closure criterion C4).

        The cluster execution path enforces an admissibility ceiling on the
        intended fan-out (foundations D6-C; the ``RuntimeCeilings.
        max_cluster_fanout`` precedent — chorais/runtime/admissibility.py,
        engine-native literal under the S1 crossing freeze: no chorais
        imports). This stage is the single enforcement point for every route
        into the authoritative cluster pipeline (delegation route and CLI
        route alike) and runs BEFORE any fan-out: a ceiling is an
        admissibility gate, not a post-hoc observation.

        Ceiling source precedence: governance rights
        (``max_cluster_fanout`` in ``context.governance.rights`` — whether
        envelope-borne or authored into the context by the O5 carriage) >
        the cluster contract's authored ``governance_spec`` (flat or
        chord-nested) > the engine default (50). A fan-out above the ceiling
        fails loudly naming the cluster, the fan-out, the ceiling and its
        source.
        """
        ceiling, ceiling_source = self._resolve_cluster_fanout_ceiling(
            cluster_model, context
        )
        fan_out = len(persona_models)
        if fan_out > ceiling:
            raise OrchestrationError(
                f"cluster '{cluster_model.cluster_id}@{cluster_model.version}' "
                f"fan-out {fan_out} exceeds the admissibility ceiling {ceiling} "
                f"(source: {ceiling_source}); reduce the declared membership "
                "or raise the ceiling under recorded authority"
            )
        self.trace.record(
            stage="evaluate_cluster_admissibility",
            subsystem="governance",
            event_type="cluster_admissibility_validated",
            payload={
                "execution_id": context.execution_id,
                "cluster_id": cluster_model.cluster_id,
                "fan_out": fan_out,
                "ceiling": ceiling,
                "ceiling_source": ceiling_source,
            },
        )

    @staticmethod
    def _resolve_cluster_fanout_ceiling(
        cluster_model: ClusterModel,
        context: ExecutionContext,
    ) -> tuple[int, str]:
        """Resolve the fan-out ceiling and its source (precedence: rights > spec > default)."""
        rights = context.governance.rights
        if isinstance(rights, Mapping) and rights.get("max_cluster_fanout") is not None:
            return CognitionOrchestrator._validated_fanout_ceiling(
                rights["max_cluster_fanout"], "context.governance.rights"
            )
        spec = cluster_model.governance_spec
        if isinstance(spec, Mapping) and spec:
            spec_ceiling = spec.get("max_cluster_fanout")
            if spec_ceiling is None:
                nested = spec.get("governance")
                if isinstance(nested, Mapping):
                    spec_ceiling = nested.get("max_cluster_fanout")
            if spec_ceiling is not None:
                return CognitionOrchestrator._validated_fanout_ceiling(
                    spec_ceiling, "cluster.governance_spec"
                )
        return 50, "engine default"

    @staticmethod
    def _validated_fanout_ceiling(value: Any, source: str) -> tuple[int, str]:
        """Validate one declared fan-out ceiling loudly (type and positivity)."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise OrchestrationError(
                "cluster fan-out ceiling must be an integer, got "
                f"{type(value).__name__} (source: {source})"
            )
        if value <= 0:
            raise OrchestrationError(
                f"cluster fan-out ceiling must be positive, got {value} "
                f"(source: {source})"
            )
        return value, source

    def _run_pre_hooks(self, cluster_model: ClusterModel, context: ExecutionContext) -> None:
        hook_result = self.hooks.run_cluster_before(cluster_model, context)
        self.trace.record(
            stage="run_pre_hooks",
            subsystem="hooks",
            event_type="cluster_before",
            payload={"execution_id": context.execution_id, "hooks": dict(hook_result)},
        )

    def _initialise_memory(self, cluster_model: ClusterModel, context: ExecutionContext) -> None:
        snapshot = self.memory.allocate_cluster_scope(
            execution_id=context.execution_id,
            cluster_id=cluster_model.cluster_id,
            spec=cluster_model.memory_spec or {},
        )
        self.trace.record(
            stage="initialise_memory",
            subsystem="memory",
            event_type="cluster_scope_allocated",
            payload={"execution_id": context.execution_id, "snapshot": dict(snapshot)},
        )

    def _evaluate_pre_behaviour(
        self,
        persona_models: Sequence[PersonaModel],
        context: ExecutionContext,
    ) -> None:
        for model in sorted(persona_models, key=lambda m: m.persona_id):
            behaviour_state = self.behaviour.evaluate_pre_execution_behaviour(model, context)
            self.trace.record(
                stage="evaluate_pre_behaviour",
                subsystem="behaviour",
                event_type="persona_pre_behaviour",
                payload={
                    "execution_id": context.execution_id,
                    "persona_id": model.persona_id,
                    "state": dict(behaviour_state),
                },
            )

    def _execute_personas(
        self,
        persona_models: Sequence[PersonaModel],
        context: ExecutionContext,
    ) -> Sequence[PersonaExecutionResult]:
        results: list[PersonaExecutionResult] = []
        for model in sorted(persona_models, key=lambda m: m.persona_id):
            stage = self.prepare_persona_prompt(model, context)
            prompt = stage.prompt
            before_hooks = stage.before_hooks
            behaviour_state = stage.behaviour_state
            effective_weights = stage.effective_weights

            # M.5.4.D-4 (D4-4 explainability): the execution caller records
            # the derivation trace — prompt projection (M.5.2 seam) records
            # none. Gated on surfaced results (D-2 precedent); the event is
            # streamed, not attached to result.trace_event_ids (result
            # contract unchanged).
            if stage.derived_context is not None:
                self.trace.record(
                    stage="derive_context",
                    subsystem="context_derivation",
                    event_type="derived",
                    payload={
                        "execution_id": context.execution_id,
                        "persona_id": model.persona_id,
                        "derived_context": stage.derived_context,
                    },
                )

            # M.5.4.D-6 (DP-D6-a): gated Family-A activation trace — recorded
            # only when the activation gate ran (enabled + surfaced bundle);
            # the full record carries every per-instance decision with its
            # machine-readable reason (AC-VA-13). Like derive_context, the
            # event is streamed, not attached to result.trace_event_ids.
            if stage.trigger_activation is not None:
                self.trace.record(
                    stage="evaluate_triggers",
                    subsystem="trigger_activation",
                    event_type="evaluated",
                    payload={
                        "execution_id": context.execution_id,
                        "persona_id": model.persona_id,
                        "trigger_activation": stage.trigger_activation,
                    },
                )

            output_payload = {
                "persona_id": model.persona_id,
                "prompt": prompt,
                "input_payload": dict(context.input_payload),
            }
            after_hooks = self.hooks.run_persona_after(model, context, output_payload)

            trace_event_ids = [
                self.trace.record(
                    stage="execute_personas",
                    subsystem="persona",
                    event_type="persona_executed",
                    payload={
                        "execution_id": context.execution_id,
                        "persona_id": model.persona_id,
                        "before_hooks": dict(before_hooks),
                        "after_hooks": dict(after_hooks),
                    },
                )
            ]

            result = PersonaExecutionResult(
                persona_id=model.persona_id,
                output_payload=output_payload,
                metadata={
                    "model_version": model.version,
                    "before_hooks": dict(before_hooks),
                    "after_hooks": dict(after_hooks),
                    "prompt": prompt,
                },
                confidence=0.5,
                dissent=False,
                trace_event_ids=trace_event_ids,
                behaviour_state=behaviour_state,
                effective_weights=effective_weights,
                propagated_metadata=None,
                model_version=model.version,
                score=None,
            )
            post_behaviour = self.behaviour.evaluate_post_execution_behaviour(model, result, context)
            result = replace(result, behaviour_state=post_behaviour)
            self.validator.validate_persona_output(model, result, context)
            results.append(result)
        return results

    def execute_personas_via_provider(
        self,
        persona_models: Sequence[PersonaModel],
        context: ExecutionContext,
        provider_invocation: Callable[
            [PersonaModel, PersonaPromptStage], Mapping[str, Any]
        ],
    ) -> Sequence[PersonaExecutionResult]:
        """Execute the persona fan-out stage through provider-mediated invocation.

        Batch P P2 (authority: P-R3 commencement + P-R4 D1/D2; P-S2/A3.2;
        DECOR-X.9.1; charter §6.2). Mirrors ``_execute_personas`` stage-for-
        stage so the two fan-outs cannot drift: the shared deterministic
        pre-execution prompt stage (``prepare_persona_prompt`` — memory-scope
        allocation, before hooks, context derivation, trigger evaluation,
        behaviour, weights, prompt build) is reused verbatim, the per-member
        provider invocation is injected by the delegation route (the engine
        assembles the member's M.5.2 provider request artefact; the host-owned
        transport performs provider execution under its own authority, DP-1;
        member identity rides ``signal.metadata.persona_id`` via artefact
        reuse — no artefact contract expansion), and every post-execution
        stage (after hooks, ``persona_executed`` trace event, result
        construction, post-execution behaviour evaluation, IO validation) is
        identical. The invocation returns the member's provider-mediated
        output extension (output text plus provider block); it is merged onto
        the deterministic payload base (persona_id / prompt / input_payload)
        so the persona IO contract (required_output_fields) holds identically
        on both fan-outs, and the provider block is echoed into the result
        metadata for downstream auditability.

        Admissibility is NOT re-checked here: the fan-out ceiling is enforced
        in ``execute`` BEFORE this stage runs (ceilings-before-fan-out, O5).
        Governance, consensus, cluster coordination and trace flow remain the
        authoritative centralised stages (P-R4 D1: no alternative execution
        pipeline).
        """
        results: list[PersonaExecutionResult] = []
        for model in sorted(persona_models, key=lambda m: m.persona_id):
            stage = self.prepare_persona_prompt(model, context)
            prompt = stage.prompt
            before_hooks = stage.before_hooks
            behaviour_state = stage.behaviour_state
            effective_weights = stage.effective_weights

            # M.5.4.D-4 (D4-4 explainability) and M.5.4.D-6 (DP-D6-a):
            # identical conditional derivation/activation traces to the
            # deterministic fan-out — streamed, not attached to
            # result.trace_event_ids (result contract unchanged).
            if stage.derived_context is not None:
                self.trace.record(
                    stage="derive_context",
                    subsystem="context_derivation",
                    event_type="derived",
                    payload={
                        "execution_id": context.execution_id,
                        "persona_id": model.persona_id,
                        "derived_context": stage.derived_context,
                    },
                )

            if stage.trigger_activation is not None:
                self.trace.record(
                    stage="evaluate_triggers",
                    subsystem="trigger_activation",
                    event_type="evaluated",
                    payload={
                        "execution_id": context.execution_id,
                        "persona_id": model.persona_id,
                        "trigger_activation": stage.trigger_activation,
                    },
                )

            # The invocation returns the member's provider-mediated output
            # extension; it is merged onto the deterministic payload base
            # (persona_id / prompt / input_payload) so the persona IO contract
            # (required_output_fields) holds identically on both fan-outs.
            output_payload = {
                "persona_id": model.persona_id,
                "prompt": prompt,
                "input_payload": dict(context.input_payload),
                **dict(provider_invocation(model, stage)),
            }
            after_hooks = self.hooks.run_persona_after(model, context, output_payload)

            trace_event_ids = [
                self.trace.record(
                    stage="execute_personas",
                    subsystem="persona",
                    event_type="persona_executed",
                    payload={
                        "execution_id": context.execution_id,
                        "persona_id": model.persona_id,
                        "before_hooks": dict(before_hooks),
                        "after_hooks": dict(after_hooks),
                    },
                )
            ]

            result = PersonaExecutionResult(
                persona_id=model.persona_id,
                output_payload=output_payload,
                metadata={
                    "model_version": model.version,
                    "before_hooks": dict(before_hooks),
                    "after_hooks": dict(after_hooks),
                    "prompt": prompt,
                    "provider": dict(output_payload.get("provider") or {}),
                },
                confidence=0.5,
                dissent=False,
                trace_event_ids=trace_event_ids,
                behaviour_state=behaviour_state,
                effective_weights=effective_weights,
                propagated_metadata=None,
                model_version=model.version,
                score=None,
            )
            post_behaviour = self.behaviour.evaluate_post_execution_behaviour(model, result, context)
            result = replace(result, behaviour_state=post_behaviour)
            self.validator.validate_persona_output(model, result, context)
            results.append(result)
        return results

    def _apply_epistemic_ops(
        self,
        results: Sequence[PersonaExecutionResult],
        context: ExecutionContext,
    ) -> Sequence[PersonaExecutionResult]:
        with_uncertainty = self.epistemic_ops.propagate_uncertainty(results, context)
        maintained = self.epistemic_ops.apply_truth_maintenance(with_uncertainty, context)
        scores = self.epistemic_ops.compute_epistemic_scores(maintained, context)

        scored_results = []
        for result in maintained:
            score = scores.get(result.persona_id, 0.0)
            scored_results.append(replace(result, score=score))

        self.trace.record(
            stage="apply_epistemic_ops",
            subsystem="epistemic",
            event_type="epistemic_applied",
            payload={"execution_id": context.execution_id, "scores": scores},
        )
        return scored_results

    def _apply_weights(
        self,
        results: Sequence[PersonaExecutionResult],
        cluster_model: ClusterModel,
        context: ExecutionContext,
    ) -> Sequence[PersonaExecutionResult]:
        cluster_weights = self.weights.compose_cluster_weights(cluster_model, context)
        weighted = self.weights.apply_effective_weights_to_results(results, cluster_weights, context)
        self.trace.record(
            stage="apply_weights",
            subsystem="weights",
            event_type="weights_applied",
            payload={
                "execution_id": context.execution_id,
                "cluster_id": cluster_model.cluster_id,
                "cluster_weights": dict(cluster_weights),
            },
        )
        return weighted

    def _aggregate_consensus(
        self,
        results: Sequence[PersonaExecutionResult],
        persona_models: Sequence[PersonaModel],
        context: ExecutionContext,
    ) -> ConsensusResult:
        model_map = {model.persona_id: model for model in persona_models}
        consensus = self.consensus.aggregate(results, model_map, context)
        self.trace.record(
            stage="aggregate_consensus",
            subsystem="consensus",
            event_type="consensus_aggregated",
            payload={
                "execution_id": context.execution_id,
                "ranked_persona_ids": list(consensus.ranked_persona_ids),
                "selected_persona_id": consensus.selected_persona_id,
                "veto_triggered": consensus.veto_triggered,
                "dissent_ratio": consensus.dissent_ratio,
            },
        )
        return consensus

    def _propagate_metadata(
        self,
        results: Sequence[PersonaExecutionResult],
        context: ExecutionContext,
    ) -> Sequence[PersonaExecutionResult]:
        propagated = self.metadata.propagate_persona_metadata(results, context)
        self.trace.record(
            stage="propagate_metadata",
            subsystem="metadata",
            event_type="metadata_propagated",
            payload={"execution_id": context.execution_id, "persona_count": len(propagated)},
        )
        return propagated

    def _execute_cluster(
        self,
        cluster_model: ClusterModel,
        consensus: ConsensusResult,
        results: Sequence[PersonaExecutionResult],
        context: ExecutionContext,
    ) -> ClusterExecutionResult:
        cluster_builder = ClusterPromptBuilder()
        aggregated_metadata = self.metadata.aggregate_cluster_metadata(results, context)
        selected_ids = set(consensus.ranked_persona_ids)
        selected_results = [result for result in results if result.persona_id in selected_ids]
        prompt = cluster_builder.build(cluster_model, context, selected_results, aggregated_metadata)

        selected_output = None
        if consensus.selected_persona_id:
            for result in results:
                if result.persona_id == consensus.selected_persona_id:
                    selected_output = result.output_payload
                    break

        output_payload = {
            "cluster_prompt": prompt,
            "selected_persona_id": consensus.selected_persona_id,
            "selected_output": selected_output,
            "ranked_persona_ids": list(consensus.ranked_persona_ids),
        }
        trace_event_ids = [
            self.trace.record(
                stage="execute_cluster",
                subsystem="cluster",
                event_type="cluster_executed",
                payload={
                    "execution_id": context.execution_id,
                    "cluster_id": cluster_model.cluster_id,
                    "selected_persona_id": consensus.selected_persona_id,
                },
            )
        ]
        cluster_output = ClusterExecutionResult(
            cluster_id=cluster_model.cluster_id,
            output_type=str(cluster_model.config.get("output_type", "cluster_result")),
            output_payload=output_payload,
            # Batch O O3 (consensus surface): the first-class deterministic
            # consensus record — every field derives from the ConsensusResult
            # (single source, no re-derivation); the delegation response
            # contract (eight-field model, delegation-implementation-readiness.md
            # §3.3) is not expanded by Batch O.
            metadata={
                "consensus": {
                    "ranked_persona_ids": list(consensus.ranked_persona_ids),
                    "selected_persona_id": consensus.selected_persona_id,
                    "dissent_ratio": consensus.dissent_ratio,
                    "veto_triggered": consensus.veto_triggered,
                    "aggregation_mode": consensus.aggregation_mode,
                    "risk_level": consensus.rationale.get("risk_level"),
                },
                "propagated": aggregated_metadata,
            },
            trace_event_ids=trace_event_ids,
        )
        self.hooks.run_cluster_after(cluster_model, context, cluster_output.output_payload)
        self.validator.validate_cluster_output(cluster_model, cluster_output, context)
        return cluster_output

    def _evaluate_governance(
        self,
        cluster_output: ClusterExecutionResult,
        context: ExecutionContext,
    ) -> None:
        rights = context.governance.rights
        if rights.get("execution_allowed") is False:
            raise OrchestrationError("Governance denied execution")
        forbidden_fields = rights.get("forbidden_output_fields", [])
        if forbidden_fields is None:
            forbidden_fields = []
        if not isinstance(forbidden_fields, list):
            raise OrchestrationError("governance.forbidden_output_fields must be a list")
        for field in forbidden_fields:
            if str(field) in cluster_output.output_payload:
                raise OrchestrationError(f"Governance violation on output field '{field}'")
        self.trace.record(
            stage="evaluate_governance",
            subsystem="governance",
            event_type="governance_passed",
            payload={"execution_id": context.execution_id, "cluster_id": cluster_output.cluster_id},
        )

    def _finalise_trace(
        self,
        cluster_output: ClusterExecutionResult,
        context: ExecutionContext,
    ) -> CognitionExecutionResult:
        trace = self.trace.finalize(context.execution_id)
        self.memory.clear_execution_scopes(context.execution_id)
        return CognitionExecutionResult(
            output_payload=cluster_output.output_payload,
            output_type=cluster_output.output_type,
            metadata={
                **dict(cluster_output.metadata),
                "trace_ref": trace.canonical_hash,
            },
            trace_hash=trace.canonical_hash,
            trace=trace,
        )
