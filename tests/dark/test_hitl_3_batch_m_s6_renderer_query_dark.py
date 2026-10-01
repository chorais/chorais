"""HITL-3 Batch M — M.4.4 S6 dark validation: query-lineage failure modes.

Dark area of the S6 validation mandate (dark = failure modes, bad inputs,
errors — actively tested). DR-S6-3 rules permissive rendering: a missing or
empty query renders an empty USER section and must NOT raise; S6 is not
authorised to redefine what constitutes a valid cognition request. These
tests pin the permissive contract, the single-canonical-lineage rule under
adversarial carriers (no fallback precedence), M-S9 verbatim carriage (no
silent normalisation), and the builder's unchanged defensive error paths.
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
from cognition.engine.exceptions import PromptBuildError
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
# Permissive render (DR-S6-3): empty/missing query must not raise
# ---------------------------------------------------------------------------


class TestPermissiveRender:
    def test_empty_user_intent_renders_empty_user_section(self) -> None:
        prompt = _build(_engine_context(user_intent=""))

        assert prompt["query"] == ""
        rendered = render_text_prompt(prompt)
        assert _user_section(rendered) == ""

    def test_whitespace_only_user_intent_is_carried_verbatim(self) -> None:
        # Permissive + M-S9: no strip, no normalisation at the prompt layer.
        prompt = _build(_engine_context(user_intent="   "))

        assert prompt["query"] == "   "
        assert _user_section(render_text_prompt(prompt)) == "   "

    def test_queryless_prompt_renders_empty_user_section_no_raise(self) -> None:
        # Protects existing query-less renderer use (verification determinism
        # surface untouched per DR-S6-3).
        rendered = render_text_prompt({"persona": {"persona_id": ACTOR}})

        assert _user_section(rendered) == ""

    def test_non_string_user_intent_carried_verbatim_no_raise(self) -> None:
        # Bad input: the builder neither validates nor normalises; the value
        # is preserved verbatim (M-S9) and the renderer interpolates
        # permissively. Ingress contracts own validation (DR-S6-3 reasoning).
        prompt = _build(_engine_context(user_intent=123))

        assert prompt["query"] == 123
        assert _user_section(render_text_prompt(prompt)) == "123"


# ---------------------------------------------------------------------------
# Single canonical lineage under adversarial carriers (DR-S6-1/2)
# ---------------------------------------------------------------------------


class TestNoCarrierPrecedence:
    def test_colliding_input_payload_query_never_reaches_user(self) -> None:
        prompt = _build(
            _engine_context(
                user_intent=QUERY,
                input_payload={"query": "DECOY-FROM-INPUT-PAYLOAD"},
            )
        )

        rendered = render_text_prompt(prompt)

        user = _user_section(rendered)
        assert user == QUERY
        # The decoy MAY appear in the SYSTEM JSON (the prompt's structured
        # `context` block embeds input_payload — pre-existing renderer
        # contract); it must never reach the USER section.
        assert "DECOY-FROM-INPUT-PAYLOAD" not in user

    def test_query_key_absent_means_fallbacks_are_not_scraped(self) -> None:
        # A prompt dict without a `query` key renders empty USER even when
        # other carriers exist — the renderer was NOT taught fallbacks.
        rendered = render_text_prompt(
            {
                "persona": {"persona_id": ACTOR},
                "input_payload": {"query": "DECOY"},
                "instructions": {"user_intent": "DECOY-INTENT"},
            }
        )

        assert _user_section(rendered) == ""


# ---------------------------------------------------------------------------
# Builder defensive error paths (unchanged by the repair)
# ---------------------------------------------------------------------------


class TestBuilderErrorPaths:
    def test_missing_persona_id_raises_prompt_build_error(self) -> None:
        with pytest.raises(PromptBuildError, match="persona_id is required"):
            _build(_engine_context(), model=_model(persona_id=""))

    def test_malformed_context_wrapped_as_prompt_build_error(self) -> None:
        class _BrokenContext:
            pass

        with pytest.raises(PromptBuildError, match="Failed to build persona prompt"):
            PersonaPromptBuilder().build(
                model=_model(),
                context=_BrokenContext(),  # type: ignore[arg-type]
                effective_weights={},
                behaviour_state={},
                memory_snapshot={},
            )