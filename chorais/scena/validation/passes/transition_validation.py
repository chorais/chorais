"""X.5.1.2 Transition Validation Pass.

Validates transition endpoints, legality, conditions, metadata, and produces
stable ValidatedTransition output for downstream semantic passes.
"""

from __future__ import annotations

import re
from typing import Any

from chorais.scena.ast import MetadataAST, StageAST, TransitionAST
from chorais.scena.errors import ScenaValidationError
from chorais.scena.validated import ValidatedMetadata, ValidatedTransition
from chorais.scena.validation.errors import error
from chorais.scena.validation.schemas import validate_metadata_schema
from chorais.scena.validation.utils import is_string, sort_transitions

from chorais.scena.validation.passes import ValidationPass

_ALLOWED_TRANSITION_KINDS = {"persona", "cluster", "custom", "memory"}


def _transition_path(transition: TransitionAST, *suffix: str) -> tuple[str, ...]:
    edge = f"{transition.from_}:{transition.to}"
    return ("scena", "transitions", edge, *suffix)


def _stage_kind(stage: StageAST) -> str:
    declared = str(stage.config.get("kind") or stage.config.get("category") or "").strip()
    if declared:
        return declared
    return stage.type


def validate_condition_syntax(condition: str) -> tuple[bool, str | None]:
    """Return (is_valid, message) for transition condition syntax checks."""
    text = condition.strip()
    if not text:
        return False, "Condition cannot be empty"

    # Keep syntax checks lightweight and deterministic in validation layer.
    if not re.match(r"^[A-Za-z0-9_\s\.\(\)\[\]'\"=!<>:&|+\-/*%,]+$", text):
        return False, "Condition contains unsupported characters"

    if text.count("(") != text.count(")"):
        return False, "Condition has unbalanced parentheses"

    if ";" in text:
        return False, "Condition must be a single expression"

    return True, None


def _to_transition_metadata_error(
    err: ScenaValidationError,
    *,
    transition: TransitionAST,
) -> ScenaValidationError:
    mapping = {
        "X5-VAL-002": "SCENA_TRANSITION_METADATA_TYPE_MISMATCH",
    }
    mapped_code = mapping.get(err.code, "SCENA_TRANSITION_METADATA_INVALID")
    ast_path = err.ast_path or _transition_path(transition, "metadata")
    return error(
        mapped_code,
        err.message,
        ast_path=ast_path,
        severity=err.severity,
        fix=err.suggested_fix,
    )


def _condition_unknown_stage_refs(condition: str, known_stages: set[str]) -> list[str]:
    refs = re.findall(r"\b(?:stage|stages)\.([A-Za-z_][A-Za-z0-9_]*)", condition)
    return sorted({ref for ref in refs if ref not in known_stages})


class TransitionValidationPass(ValidationPass):
    """Validate all transitions and build deterministic validated transitions."""

    name = "transition_validation"

    def run(self, ctx: Any) -> None:
        known_stages = {stage.name for stage in ctx.ast.stages}
        metadata_schema = (
            ctx.resolve_schema("transition.metadata")
            or ctx.resolve_schema("transitions.metadata")
        )
        allow_self = bool(
            (ctx.resolve_schema("transition") or {}).get("allow_self_transition", False)
        )

        validated_transitions: list[ValidatedTransition] = []

        for transition in ctx.ast.transitions:
            transition_errors: list[ScenaValidationError] = []
            metadata_errors: list[ScenaValidationError] = []

            from_stage = ctx.resolve_stage(transition.from_)
            to_stage = ctx.resolve_stage(transition.to)

            # 1) Endpoint checks
            if from_stage is None:
                transition_errors.append(
                    error(
                        "SCENA_TRANSITION_UNKNOWN_FROM_STAGE",
                        f"Unknown transition source stage '{transition.from_}'",
                        ast_path=_transition_path(transition, "from"),
                    )
                )
            if to_stage is None:
                transition_errors.append(
                    error(
                        "SCENA_TRANSITION_UNKNOWN_TO_STAGE",
                        f"Unknown transition target stage '{transition.to}'",
                        ast_path=_transition_path(transition, "to"),
                    )
                )

            from_kind = _stage_kind(from_stage) if from_stage is not None else ""
            to_kind = _stage_kind(to_stage) if to_stage is not None else ""

            if from_stage is not None and to_stage is not None:
                if from_kind != to_kind:
                    transition_errors.append(
                        error(
                            "SCENA_TRANSITION_TYPE_MISMATCH",
                            (
                                f"Transition kind mismatch: '{transition.from_}' is {from_kind}, "
                                f"'{transition.to}' is {to_kind}"
                            ),
                            ast_path=_transition_path(transition),
                        )
                    )
                    transition_errors.append(
                        error(
                            "SCENA_TRANSITION_INVALID_DIRECTION",
                            (
                                f"Invalid transition direction {from_kind} -> {to_kind} "
                                f"for '{transition.from_}:{transition.to}'"
                            ),
                            ast_path=_transition_path(transition),
                        )
                    )
                elif from_kind not in _ALLOWED_TRANSITION_KINDS:
                    transition_errors.append(
                        error(
                            "SCENA_TRANSITION_ILLEGAL",
                            (
                                f"Illegal transition kind '{from_kind}' for "
                                f"'{transition.from_}:{transition.to}'"
                            ),
                            ast_path=_transition_path(transition),
                        )
                    )

            if transition.from_ == transition.to and not allow_self:
                transition_errors.append(
                    error(
                        "SCENA_TRANSITION_ILLEGAL",
                        f"Self-transition '{transition.from_}:{transition.to}' is not allowed",
                        ast_path=_transition_path(transition),
                    )
                )

            # 2) Condition checks
            if transition.condition is not None:
                if not is_string(transition.condition):
                    transition_errors.append(
                        error(
                            "SCENA_TRANSITION_INVALID_CONDITION",
                            "Transition condition must be a string",
                            ast_path=_transition_path(transition, "condition"),
                        )
                    )
                else:
                    cond = transition.condition
                    ok, message = validate_condition_syntax(cond)
                    if not ok:
                        code = (
                            "SCENA_TRANSITION_INVALID_CONDITION"
                            if message == "Condition cannot be empty"
                            else "SCENA_TRANSITION_CONDITION_SYNTAX_ERROR"
                        )
                        transition_errors.append(
                            error(
                                code,
                                message or "Invalid transition condition",
                                ast_path=_transition_path(transition, "condition"),
                            )
                        )
                    else:
                        unknown_refs = _condition_unknown_stage_refs(cond, known_stages)
                        for ref in unknown_refs:
                            transition_errors.append(
                                error(
                                    "SCENA_TRANSITION_CONDITION_UNKNOWN_REFERENCE",
                                    f"Condition references unknown stage '{ref}'",
                                    ast_path=_transition_path(transition, "condition"),
                                )
                            )

            # 3) Metadata checks
            metadata_obj = transition.metadata or MetadataAST()
            if metadata_schema is not None:
                for err in validate_metadata_schema(
                    metadata_obj,
                    metadata_schema,
                    path_prefix=_transition_path(transition, "metadata"),
                ):
                    mapped = _to_transition_metadata_error(err, transition=transition)
                    metadata_errors.append(mapped)
                    transition_errors.append(mapped)

            for err in transition_errors:
                ctx.add_error(err)

            hard_errors = [e for e in transition_errors if e.severity == "error"]
            validated_transitions.append(
                ValidatedTransition(
                    from_=transition.from_,
                    to=transition.to,
                    condition=transition.condition,
                    metadata=ValidatedMetadata(
                        values=dict(metadata_obj.values),
                        schema=metadata_schema,
                        errors=tuple(metadata_errors),
                    ),
                    is_valid=len(hard_errors) == 0,
                    error=hard_errors[0] if hard_errors else None,
                )
            )

        sorted_transitions = sort_transitions(validated_transitions)
        ctx.validated_transitions = tuple(sorted_transitions)
        ctx.transition_index = {
            f"{transition.from_}:{transition.to}": idx
            for idx, transition in enumerate(sorted_transitions)
        }


__all__ = ["TransitionValidationPass", "validate_condition_syntax"]
