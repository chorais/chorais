"""
Cognition Engine Runtime

Authoritative contracts:
	- docs/design/chorais/cognition-engine-api.md
	- docs/design/chorais/persona-cognition-engine.md
"""

from dataclasses import replace
from typing import Sequence

from cognition.behaviour.engine import BehaviourEngine
from cognition.cluster.model import ClusterDefinition
from cognition.consensus.engine import ConsensusEngine
from cognition.engine.contracts import (
	ClusterExecutionResult,
	ClusterModel,
	CognitionExecutionResult,
	ExecutionContext,
	PersonaExecutionResult,
	PersonaModel,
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


def main() -> int:
	from cognition.cli.main import main as cli_main

	return cli_main()


if __name__ == "__main__":
	raise SystemExit(main())
