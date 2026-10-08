"""Provider completion handoff derivation (HITL-3 Batch N, unit N6).

Implements the validated response handoff contract
(docs/design/cognition/m5s4e-response-handoff-contract.md, status VALIDATED
per docs/design/cognition/m5s4f-response-handoff-validation.md §6) — the
seven-field completion-metadata family carried from the provider bridge to
the Chorais-visible result surface:

- provider-verbatim (never rewritten by the host): ``done_reason``,
  ``completion_tokens`` (from ``eval_count``), ``prompt_eval_count``
  (F-3 ADOPT, m5s4f-response-handoff-validation.md §5 L80);
- host-known configuration: ``completion_budget`` (the resolved budget
  actually sent — F-3 §4 L62–66: "the *resolved* value");
- host-derived deterministic: ``truncated`` (``done_reason == "length"``),
  ``completion_status`` ("truncated" iff ``done_reason == "length"`` else
  "complete" — F-3 §3 field-source table; "failed" is RESERVED for
  loud-failure paths and is never emitted here: loud failures raise at the
  backend, no silent path is introduced, contract §6.3),
  ``container_type`` (F-2 structural classification of the output text).

Posture (validated design §5 behavioural neutrality): observational only.
No field feeds back into weight composition, behaviour modes, reasoning
paths, or output requirements; ``truncated=True`` authorises no retry,
continuation, or repair (contract §7 keeps those out of scope).

Ownership (contract §2 L47–50): provider-verbatim fields are never rewritten
by the host; host-derived fields are deterministic functions of
provider-verbatim plus host-known values; the LLM is the authority for none
of these fields.

Absence semantics (no fabrication): fields are emitted only when their
sources exist. ``done_reason``/``completion_tokens``/``prompt_eval_count``
are emitted only when present on the provider payload; ``truncated`` and
``completion_status`` only when ``done_reason`` is present;
``container_type`` only when output text is available.
``completion_budget`` is always emitted (the host knows what it sent).
Backends whose payloads carry no completion sources emit none of the
provider-verbatim/derived fields — the field family appears only where the
validated sources exist (this module is backend-agnostic; the Batch N
attachment is the Ollama-compatible generate backend, the only surface whose
validated sources were recorded in the F-3 corpus).

Boundary note: this module authors execution **metadata** only. It does not
carry ``raw_output`` across the delegated boundary (D-M5.3-4 remains
deferred; the cognition engine's ``_interpret_provider_response`` returns
``{output, provider}`` only — chorais/cognition/engine/runtime.py L310–318).

Methodology provenance (adopted, single source of truth):
- ``chorais.runtime.structured_consumption.classify_output`` — the F-2
  container taxonomy classifier (N3; ported from
  ``tests/results/HITL-3/Batch-M/m5s4d6-output-format-analysis.py``
  ``classify()`` L112-144). Reused per derivation-provenance discipline
  (FM-13) rather than re-implemented; the certified-path import direction
  this introduces is recorded in the N3 module posture note (N6 §8 D2) and
  session-log.md §6 N.10.
- Derivation pinning: F-3 §3 field-source table (L41–46) and §4 L62–66.

Determinism: every field is a pure function of
``(raw_output, output_text, budget_sent)``; no wall-clock, no randomness;
emission order follows ``COMPLETION_METADATA_FIELDS``.
"""

from __future__ import annotations

from typing import Any, Mapping

from chorais.runtime.structured_consumption import classify_output

# The validated field family, in contract order (six proposed fields —
# docs/design/cognition/m5s4e-response-handoff-contract.md §2 L36–50 — plus
# the F-3 zero-cost ADOPT ``prompt_eval_count``; ``budget_source`` is DEFERRED,
# m5s4f-response-handoff-validation.md §5 L81). Single source of truth for
# carriage and consumer-side validation.
COMPLETION_METADATA_FIELDS: tuple[str, ...] = (
    "completion_status",
    "done_reason",
    "truncated",
    "completion_tokens",
    "completion_budget",
    "prompt_eval_count",
    "container_type",
)


def derive_completion_metadata(
    *,
    raw_output: Mapping[str, Any] | None,
    output_text: str | None,
    budget_sent: int,
) -> dict[str, Any]:
    """Derive the validated completion-metadata family from bridge-known values.

    Pure and deterministic. Emits only the fields whose sources exist:

    - ``done_reason`` — provider payload ``done_reason`` (verbatim);
    - ``truncated`` / ``completion_status`` — derived from ``done_reason``
      (present only when ``done_reason`` is present); ``failed`` is never
      emitted (reserved for loud-failure paths, which raise — contract §6.3);
    - ``completion_tokens`` — provider payload ``eval_count``;
    - ``prompt_eval_count`` — provider payload ``prompt_eval_count``;
    - ``completion_budget`` — ``budget_sent`` (always emitted);
    - ``container_type`` — F-2 classification of ``output_text`` (present
      only when output text is a string).

    The derivation never raises on missing sources and never fabricates
    values: a payload without completion sources yields only
    ``completion_budget`` (plus ``container_type`` when text is given).
    """
    raw: Mapping[str, Any] = raw_output if isinstance(raw_output, Mapping) else {}
    done_reason = raw.get("done_reason")
    eval_count = raw.get("eval_count")
    prompt_eval_count = raw.get("prompt_eval_count")

    derived: dict[str, Any] = {}
    if done_reason is not None:
        derived["done_reason"] = done_reason
        truncated = done_reason == "length"
        derived["truncated"] = truncated
        derived["completion_status"] = "truncated" if truncated else "complete"
    if eval_count is not None:
        derived["completion_tokens"] = eval_count
    derived["completion_budget"] = budget_sent
    if prompt_eval_count is not None:
        derived["prompt_eval_count"] = prompt_eval_count
    if isinstance(output_text, str):
        derived["container_type"] = classify_output(
            output_text,
            done_reason if isinstance(done_reason, str) else None,
        )["container"]

    # Deterministic emission order: the validated contract family order.
    return {key: derived[key] for key in COMPLETION_METADATA_FIELDS if key in derived}


__all__ = ["COMPLETION_METADATA_FIELDS", "derive_completion_metadata"]