from __future__ import annotations

from chord.pipeline_v2.types import ErrorEnvelopeV2
from chorais.runtime.error_registry import ERROR_CODE_FAMILY


class CompilerPipelineV2Error(Exception):
    def __init__(self, envelope: ErrorEnvelopeV2) -> None:
        super().__init__(f"{envelope.code}: {envelope.message}")
        self.envelope = envelope


def make_error_envelope(
    *,
    code: str,
    family: str,
    message: str,
    semantic_boundary: str,
    determinism_profile_id: str,
    metadata: dict[str, object] | None = None,
) -> ErrorEnvelopeV2:
    return ErrorEnvelopeV2(
        code=code,
        family=family,
        message=message,
        semantic_boundary=semantic_boundary,
        determinism_profile_id=determinism_profile_id,
        metadata=dict(sorted((metadata or {}).items())),
    )


def make_canonical_error_envelope(
    *,
    code: str,
    message: str,
    semantic_boundary: str,
    determinism_profile_id: str,
    metadata: dict[str, object] | None = None,
) -> ErrorEnvelopeV2:
    family = ERROR_CODE_FAMILY.get(code)
    if family is None:
        raise ValueError(f"Unknown canonical error code: {code}")
    return make_error_envelope(
        code=code,
        family=family,
        message=message,
        semantic_boundary=semantic_boundary,
        determinism_profile_id=determinism_profile_id,
        metadata=metadata,
    )
