"""HITL-3 Batch M — M.4.4 S6 golden validation: query-lineage happy paths.

Golden area of the S6 validation mandate (golden = happy paths). Proves the
ratified canonical lineage (DR-S6-2) at the prompt-projection boundary for
every ingress shape that routes through the authoritative producer:

    <ingress task input> → ExecutionContext.user_intent
        → PersonaPromptBuilder `query` key
        → renderer USER section (verbatim)

- Delegation-shaped context — mirrors the S3 facade translation
  (`user_intent=request.query`, `input_payload={"query": …,
  "memory_references": […]}`) — USER section carries the delegation query.
- CLI-harness-shaped and simulation-shaped contexts project the canonical
  task input those ingress paths declare (`user_intent`).
- The real provider wire format (LocalClient, offline) carries the query in
  its rendered prompt.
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
from cognition.provider.local import LocalClient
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


def _model() -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id=ACTOR,
        version="1.0.0",
        cognition={"role": "analyst"},
        config={"temperature": 0.2},
    )


def _build(context: EngineExecutionContext) -> dict[str, Any]:
    return dict(
        PersonaPromptBuilder().build(
            model=_model(),
            context=context,
            effective_weights={"focus": 0.8},
            behaviour_state={"active_modes": ["default"]},
            memory_snapshot={},
        )
    )


def _user_section(rendered: str) -> str:
    """Extract the USER-section payload from the renderer's fixed format."""
    return rendered.split("USER:\n", 1)[1].split("\n\nASSISTANT:", 1)[0]


# ---------------------------------------------------------------------------
# Delegation-shaped ingress (the S6 repair target)
# ---------------------------------------------------------------------------


class TestDelegationShapedProjection:
    def test_delegation_query_projects_to_user_section(self) -> None:
        # Mirrors `_delegation_execution_context` (S3 facade translation):
        # user_intent = DelegationRequest.query; input_payload carries the
        # query plus memory references (D-4) — only user_intent is the source.
        context = _engine_context(
            input_payload={"query": QUERY, "memory_references": ["mem-1"]},
        )

        rendered = render_text_prompt(_build(context))

        assert _user_section(rendered) == QUERY

    def test_projected_prompt_is_deterministic(self) -> None:
        context = _engine_context(
            input_payload={"query": QUERY, "memory_references": ["mem-1"]},
        )

        first = render_text_prompt(_build(context))
        second = render_text_prompt(_build(context))

        assert first == second

    def test_persona_configuration_remains_in_system_section(self) -> None:
        context = _engine_context()

        rendered = render_text_prompt(_build(context))

        system = rendered.split("\n\nUSER:", 1)[0]
        assert '"persona_id"' in system
        assert f'"{ACTOR}"' in system
        assert rendered.endswith("ASSISTANT:\n")


# ---------------------------------------------------------------------------
# Other ingress shapes converge on the same lineage (engine-wide repair)
# ---------------------------------------------------------------------------


class TestIngressShapeConvergence:
    def test_cli_harness_shape_projects_declared_user_intent(self) -> None:
        # Mirrors cognition/cli/main.py `_build_context` (user_intent is the
        # declared canonical task input of that ingress). The lineage projects
        # whatever the ingress declares; the CLI's current "analysis" literal
        # is a recorded S6 observation, not an S6 mutation.
        context = _engine_context(
            user_intent="analysis",
            input_payload={"query": "actual cli query"},
        )

        rendered = render_text_prompt(_build(context))

        assert _user_section(rendered) == "analysis"

    def test_simulation_shape_projects_declared_user_intent(self) -> None:
        # Mirrors cognition/simulation/cli.py `_build_context`.
        context = _engine_context(
            user_intent="analysis",
            input_payload={"query": "actual simulation query"},
        )

        rendered = render_text_prompt(_build(context))

        assert _user_section(rendered) == "analysis"


# ---------------------------------------------------------------------------
# Real provider wire format (offline LocalClient)
# ---------------------------------------------------------------------------


class TestProviderWireFormat:
    def test_local_client_rendered_prompt_carries_query(self) -> None:
        prompt = _build(_engine_context())

        result = LocalClient(model_name="local-text", offline=True).generate_json(prompt)

        assert _user_section(str(result["rendered_prompt"])) == QUERY

    def test_local_client_text_mode_prefix_documents_truncation(self) -> None:
        # Text mode truncates the rendered prompt to 400 chars (pre-existing
        # LocalClient behaviour, not an S6 surface); the USER section sits
        # beyond the truncation point. Query carriage is proven via
        # generate_json's untruncated `rendered_prompt` above.
        prompt = _build(_engine_context())

        output = LocalClient(model_name="local-text", offline=True).generate(prompt)

        assert str(output).startswith("[local-text:offline] SYSTEM:\n")