from typing import Any, Mapping, Sequence


class MetadataPropagationEngine:
    def propagate(
        self,
        inputs: Sequence[object],
        cluster_model: object,
    ) -> Mapping[str, Any]:
        merged = {}
        for r in inputs:
            merged.update(r.metadata)
        return merged
