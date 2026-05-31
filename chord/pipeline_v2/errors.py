from __future__ import annotations

from chord.pipeline_v2.types import ErrorEnvelopeV2


ERROR_CODE_FAMILY: dict[str, str] = {
    # IR v2 families.
    "E-IR-METADATA-MISSING-SCHEMA-VERSION": "E-IR-METADATA",
    "E-IR-METADATA-MISSING-DETERMINISM-PROFILE": "E-IR-METADATA",
    "E-IR-IDENTITY-UNKNOWN-ENTRY-STAGE": "E-IR-IDENTITY",
    "E-IR-IDENTITY-UNKNOWN-TRANSITION-TARGET": "E-IR-IDENTITY",
    # EffectiveIR v2 families.
    "E-EIR-METADATA-MISSING-SCHEMA-VERSION": "E-EIR-METADATA",
    "E-EIR-METADATA-INVALID-SCHEMA-VERSION": "E-EIR-METADATA",
    "E-EIR-PROJECTION-DUPLICATE-STAGE-ID": "E-EIR-PROJECTION",
    "E-EIR-PROJECTION-UNKNOWN-ENTRY-STAGE": "E-EIR-PROJECTION",
    "E-EIR-PROJECTION-UNKNOWN-TARGET-STAGE": "E-EIR-PROJECTION",
    "E-EIR-DETERMINISM-MISSING-PROFILE": "E-EIR-DETERMINISM",
    "E-EIR-DETERMINISM-MISSING-ORDERING-PROFILE": "E-EIR-DETERMINISM",
    "E-EIR-DISTRIBUTED-MISSING-KEYS": "E-EIR-DISTRIBUTED",
    "E-EIR-PERSONA-MISSING-PERSONA-ID": "E-EIR-PERSONA",
    "E-EIR-CAPABILITY-MISSING-CAPABILITY-ID": "E-EIR-CAPABILITY",
    "E-EIR-CAPABILITY-PROVIDERS-REQUIRED": "E-EIR-CAPABILITY",
    # Scena v2 semantic families used by compiler pipeline enforcement.
    "E-SCENA-SEMANTIC-MISSING-PERSONA": "E-SCENA-SEMANTIC",
    "E-SCENA-SEMANTIC-MISSING-CAPABILITY": "E-SCENA-SEMANTIC",
    "E-SCENA-SEMANTIC-CAPABILITY-PROVIDERS-REQUIRED": "E-SCENA-SEMANTIC",
}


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
