"""HITL-3 Batch M — M.4.4 S6 unit validation: canonical query lineage.

Unit area of the S6 validation mandate (DR-S6). Covers, in isolation:

- DR-S6-1/2 (Option P, producer-side repair): ``PersonaPromptBuilder.build``
  emits the top-level ``query`` key sourced from ``context.user_intent``
  VERBATIM. ``input_payload["query"]`` is NOT the source — no carrier
  precedence exists; single canonical lineage.
- Renderer contract unchanged and now satisfied by the producer: the USER
  section renders the builder's ``query`` key; query-less prompts render an
  empty USER section (permissive render, DR-S6-3 — no raise).
- DR-S6-5: USER carries the query only — no memory/governance/persona
  carriers leak into the USER section.
- M-S8 / no-key-loss: the emitted prompt retains every pre-S6 key.
"""

from __future__ import annotations

from typing import Any

import pytest
from cognition.engine.contracts import (
    ExecutionContext as EngineExecutionContext,
)
from cognition.engine.contracts import (
    GovernanceContext as EngineGovernanceContext,
)
from cognition.engine.contracts import (
    PersonaModel as EnginePersonaModel,
)
from cognition.provider.render import render_text_prompt
from cognition.prompt_builder.persona import PersonaPromptBuilder

ACTOR = "LineageAnalyst@1.0.0"
QUERY = "Summarise the incident"


# ---------------------------------------------------------------------------
# Harness
# ---------------------------------------------------------------------------


def _engine_context(**overrides: Any) -> EngineExecutionContext:
    fields: dict[str, Any] = {
        "execution_id": "exec-s6-1",
        "request_id": "req-s6-1",
        "input_payload": {},
        "user_intent": QUERY,
        "risk_level": "medium",
        "cluster_type": "default",
        "governance": EngineGovernanceContext(
            profile_id="baseline",
            policy_version="1.0",
            rights={"execution_allowed": True},
        ),
        "determinism_seed": "seed-s6-1",
        "routing_metadata": {},
    }
    fields.update(overrides)
    return EngineExecutionContext(**fields)


def _model(**overrides: Any) -> EnginePersonaModel:
    fields: dict[str, Any] = {
        "persona_id": ACTOR,
        "version": "1.0.0",
        "cognition": {"role": "analyst"},
        "config": {"temperature": 0.2},
    }
    fields.update(overrides)
    return EnginePersonaModel(**fields)


def _build(context: EngineExecutionContext, **overrides: Any) -> dict[str, Any]:
    kwargs: dict[str, Any] = {
        "model": _model(),
        "context": context,
        "effective_weights": {"focus": 0.8},
        "behaviour_state": {"active_modes": ["default"]},
        "memory_snapshot": {},
    }
    kwargs.update(overrides)
    return dict(PersonaPromptBuilder().build(**kwargs))


def _user_section(rendered: str) -> str:
    """Extract the USER-section payload from the renderer's fixed format."""
    return rendered.split("USER:\n", 1)[1].split("\n\nASSISTANT:", 1)[0]


# ---------------------------------------------------------------------------
# DR-S6-1/2 — canonical query lineage (producer-side)
# ---------------------------------------------------------------------------


class TestCanonicalQueryLineage:
    def test_builder_emits_query_key_sourced_from_user_intent(self) -> None:
        prompt = _build(_engine_context())

        assert prompt["query"] == QUERY

    def test_input_payload_query_is_not_the_canonical_source(self) -> None:
        # DR-S6-2: input_payload["query"] is an ingress-specific placement,
        # not the cognition-wide abstraction. Divergent carriers pin the
        # single-lineage rule: no precedence, no fallback scraping.
        prompt = _build(
            _engine_context(
                user_intent=QUERY,
                input_payload={"query": "DECOY-FROM-INPUT-PAYLOAD"},
            )
        )

        assert prompt["query"] == QUERY

    def test_query_is_carried_verbatim_never_normalised(self) -> None:
        # M-S9 at the prompt layer: preserve verbatim; validation belongs to
        # the ingress contracts (DR-S6-3 reasoning), not to the builder.
        padded = "  padded query with spaces  "
        prompt = _build(_engine_context(user_intent=padded))

        assert prompt["query"] == padded


# ---------------------------------------------------------------------------
# Renderer contract satisfied (renderer unchanged)
# ---------------------------------------------------------------------------


class TestRendererContractSatisfied:
    def test_user_section_renders_builder_query(self) -> None:
        rendered = render_text_prompt(_build(_engine_context()))

        assert _user_section(rendered) == QUERY

    def test_queryless_prompt_renders_empty_user_section(self) -> None:
        # DR-S6-3 permissive render: existing query-less renderer use remains
        # valid (protects tests/verification determinism compatibility).
        rendered = render_text_prompt({"persona": {"persona_id": ACTOR}})

        assert _user_section(rendered) == ""

    def test_user_section_is_query_only(self) -> None:
        # DR-S6-5: adversarial carriers must not leak into USER. Memory and
        # governance values ride in their structured locations only.
        prompt = _build(
            _engine_context(
                input_payload={
                    "query": QUERY,
                    "memory_references": ["mem-secret-1"],
                    "memory_values": {"k": "SECRET-MEMORY-VALUE"},
                },
            )
        )
        prompt["cognition"] = dict(prompt["cognition"])
        prompt["cognition"]["governance"] = {"profile_id": "GOV-CARRIER"}

        rendered = render_text_prompt(prompt)

        user = _user_section(rendered)
        assert user == QUERY
        assert "SECRET-MEMORY-VALUE" not in user
        assert "GOV-CARRIER" not in user
        assert "mem-secret-1" not in user

    def test_renderer_determinism_unchanged(self) -> None:
        prompt = _build(_engine_context())

        assert render_text_prompt(prompt) == render_text_prompt(prompt)


# ---------------------------------------------------------------------------
# Prompt-shape preservation (M-S8: extend, never remove)
# ---------------------------------------------------------------------------


class TestPromptShapePreserved:
    def test_pre_s6_keys_retained_and_only_query_added(self) -> None:
        prompt = _build(_engine_context())

        # M.5.4.A-2 (authorised materialisation maturation): the builder's
        # declared-IO expression contract is an additive extension (M-S8:
        # extend, never remove) — key set grows from 11 to 12 with
        # "io_contract", derived from model.config by the builder itself.
        assert set(prompt) == {
            "prompt_type",
            "query",
            "system",
            "instructions",
            "input_payload",
            "weights",
            "behaviour_state",
            "memory_snapshot",
            "persona",
            "context",
            "cognition",
            "io_contract",
        }