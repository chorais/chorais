"""
Cognition Engine Orchestrator Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from dataclasses import replace
from typing import Sequence

from cognition.behaviour.engine import BehaviourEngine
from cognition.consensus.engine import ConsensusEngine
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

    # ---------------------------------------------------------
    # Top-level entrypoint
    # ---------------------------------------------------------

    def execute(
        self,
        cluster_model: ClusterModel,
        persona_models: Sequence[PersonaModel],
        context: ExecutionContext,
    ) -> CognitionExecutionResult:
        """
        Execute the full cognition pipeline.

        Args:
            cluster_model: ClusterModel for this run.
            persona_models: Sequence of PersonaModel.
            context: ExecutionContext for this run.

        Returns:
            CognitionExecutionResult

        Raises:
            OrchestrationError: If any stage of orchestration fails.
        """
        try:
            self._validate_input(cluster_model, context)
            self._run_pre_hooks(cluster_model, context)
            self._initialise_memory(cluster_model, context)
            self._evaluate_pre_behaviour(persona_models, context)

            persona_results = self._execute_personas(persona_models, context)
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

    def _validate_input(self, cluster_model: ClusterModel, context: ExecutionContext) -> None:
        self.validator.validate_input_payload(cluster_model, context.input_payload, context)
        self.trace.record(
            stage="validate_input",
            subsystem="io_validator",
            event_type="validated",
            payload={"execution_id": context.execution_id, "cluster_id": cluster_model.cluster_id},
        )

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
        builder = PersonaPromptBuilder()
        results: list[PersonaExecutionResult] = []
        for model in sorted(persona_models, key=lambda m: m.persona_id):
            memory_snapshot = self.memory.allocate_persona_scope(
                execution_id=context.execution_id,
                persona_id=model.persona_id,
                spec=model.memory_spec or {},
            )
            before_hooks = self.hooks.run_persona_before(model, context)
            behaviour_state = self.behaviour.evaluate_pre_execution_behaviour(model, context)
            effective_weights = self.weights.compose_persona_weights(model, context)
            prompt = builder.build(
                model=model,
                context=context,
                effective_weights=effective_weights,
                behaviour_state=behaviour_state,
                memory_snapshot=memory_snapshot,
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
            metadata={
                "consensus": {
                    "ranked_persona_ids": list(consensus.ranked_persona_ids),
                    "dissent_ratio": consensus.dissent_ratio,
                    "veto_triggered": consensus.veto_triggered,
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
