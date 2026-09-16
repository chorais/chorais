"""
Cluster Prompt Builder Skeleton

Authoritative contracts:
	- docs/design/chorais/cognition-engine-api.md
	- docs/design/chorais/persona-cognition-engine.md
"""

from typing import Any, Mapping, Sequence

from cognition.engine.contracts import (
	ClusterModel,
	ExecutionContext,
	PersonaExecutionResult,
)
from cognition.engine.exceptions import PromptBuildError


class ClusterPromptBuilder:
	"""
	ClusterPromptBuilder constructs the structured prompt object for a cluster.
	"""

	def build(
		self,
		model: ClusterModel,
		context: ExecutionContext,
		candidates: Sequence[PersonaExecutionResult],
		propagated_metadata: Mapping[str, Any],
	) -> Mapping[str, Any]:
		try:
			sorted_candidates = sorted(
				candidates,
				key=lambda r: (
					-(r.score if r.score is not None else (r.confidence if r.confidence is not None else 0.0)),
					bool(r.dissent),
					r.persona_id,
				),
			)
			return {
				"prompt_type": "cluster",
				"cluster": {
					"cluster_id": model.cluster_id,
					"version": model.version,
					"cognition": dict(model.cognition),
					"config": dict(model.config),
				},
				"context": {
					"execution_id": context.execution_id,
					"request_id": context.request_id,
					"input_payload": dict(context.input_payload),
					"user_intent": context.user_intent,
					"risk_level": context.risk_level,
					"cluster_type": context.cluster_type,
					"routing_metadata": dict(context.routing_metadata),
				},
				"candidates": [
					{
						"persona_id": candidate.persona_id,
						"output_payload": self._canonicalize(candidate.output_payload),
						"confidence": candidate.confidence,
						"dissent": candidate.dissent,
						"score": candidate.score,
						"metadata": self._canonicalize(candidate.metadata),
					}
					for candidate in sorted_candidates
				],
				"propagated_metadata": self._canonicalize(propagated_metadata),
			}
		except Exception as exc:  # pragma: no cover - defensive boundary
			raise PromptBuildError("Failed to build cluster prompt") from exc

	def _canonicalize(self, value: Any) -> Any:
		if isinstance(value, Mapping):
			return {str(k): self._canonicalize(value[k]) for k in sorted(value.keys(), key=str)}
		if isinstance(value, list):
			return [self._canonicalize(v) for v in value]
		if isinstance(value, tuple):
			return [self._canonicalize(v) for v in value]
		return value
