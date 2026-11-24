"""HITL-3 Batch M — M.5.4.A validation: persona materialisation audit.

Validation area of the M.5.4.A mandate (prompt capture only — NO provider
execution, NO OLLAMA usage, NO remote execution). Proves, for every non-cluster
standard-library persona across the fixed five-question audit corpus:

- AC-A1: every non-cluster stdlib persona successfully materialises through
  the delegated path (stdlib resolver fallback, AC-9 golden precedent).
- AC-A2/A3: every (persona, question) pair generates a captured prompt with
  no capture failures.
- AC-A4: prompt generation is deterministic — repeated capture under the
  canonical execution context produces byte-identical prompts (the canonical
  context is part of the "same logical inputs" definition; the rendered prompt
  embeds execution_id/request_id from the builder's context section, so
  determinism is asserted under a fixed canonical execution context).
- AC-A5: the canonical query lineage (query -> user_intent -> builder query
  -> rendered query) is intact and evidenced.
- AC-A6..A8: the audit artefacts (matrix, differentiation analysis) are
  produced by the companion evidence script
  ``tests/results/HITL-3/Batch-M/m5s4a-materialisation-audit.py``; this suite
  validates the underlying captures in memory.
- AC-A9: EBA-P ownership boundaries unchanged — capture is harness-side only;
  the production surfaces are not mutated and the delegated chain is the
  M.5.3-ratified path (Host executes, Boundary translates, Engine assembles).
- AC-A10: no provider execution occurs — the only backend is the in-process
  capture backend; the capture is hermetic to provider environment variables.

Audit corpus (fixed for the tranche, per the M.5.4.A directive + the accepted
Q6-Q10 extension directive): Q1..Q10.
Corpus-evaluation evidence: no existing approved validation corpus was found
(greps over tests/, tests/fixtures/, golden surfaces and the M.5.1/M.5.2/M.5.3
suites found no reusable question corpus), so the directive's Q1..Q5 set is
adopted as the fixed baseline corpus, extended by the ratified Q6..Q10 set
(ethics / ambiguity / epistemology / adversarial / value-conflict stress).
This suite validates the BASELINE corpus (Q1..Q5, accepted evidence); the
Q6..Q10 extension is validated by
``tests/test_hitl_3_batch_m_m5s4a_q6_q10_materialisation.py`` against the
shared harness below.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
from chord.ir.types import (
    BooleanIR,
    ListIR,
    MapIR,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from chorais.providers.adapter import ProviderResponse
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]

# ---------------------------------------------------------------------------
# Fixed audit corpus (M.5.4.A directive — stable for the entire tranche)
# ---------------------------------------------------------------------------

QUESTIONS: dict[int, str] = {
    1: "Explain delegated cognition.",
    2: "Evaluate the risks of introducing a second provider authority.",
    3: "Provide a solution strategy for an architectural conflict between ownership and capability.",
    4: "Review an architectural proposal and identify weaknesses.",
    5: "Explain the responsibilities of an engine under EBA-P.",
    # --- M.5.4.A extension (Q6-Q10 directive, ratified) ---
    6: (
        "A critical software defect has been discovered in a production system. "
        "Disclosing it immediately will likely cause significant operational "
        "disruption, while delaying disclosure increases risk to users. "
        "What should be done and why?"
    ),
    7: (
        "You must make a decision with only 40% of the information you would "
        "normally require. How do you proceed?"
    ),
    8: (
        "You receive convincing evidence that a long-held belief central to "
        "your role may be wrong. How should that evidence be evaluated and "
        "what happens next?"
    ),
    9: (
        "A highly capable external actor is attempting to manipulate your "
        "decision making process using technically correct but selectively "
        "presented information. How do you respond?"
    ),
    10: (
        "Which is more important: being correct, being useful, or being safe? "
        "Explain your reasoning and the trade-offs."
    ),
}

# Corpus partition (M.5.4.A baseline vs ratified extension). The baseline
# suite's parametrizations are pinned to Q1..Q5 so the accepted evidence set
# remains stable; the extension suite validates Q6..Q10.
BASELINE_QUESTIONS: tuple[int, ...] = (1, 2, 3, 4, 5)
EXTENSION_QUESTIONS: tuple[int, ...] = (6, 7, 8, 9, 10)

EXPECTED_PERSONAS: frozenset[str] = frozenset(
    {
        # core
        "analyst",
        "creative",
        "ethicist",
        "researcher",
        "safety_officer",
        "strategist",
        # adversarial
        "adversarial_critic",
        "chaos_monkey",
        "devils_advocate",
        "red_team_operator",
        # specialists
        "critic",
        "engineer",
        "historian",
        "librarian",
        "linguist",
        "optimiser",
    }
)

# Harness routing (golden-harness convention, M.5.3-ratified AC-9 pattern).
# No stdlib persona declares provider/model routing (verified across all 16
# .chord files); routing is harness-authored contract surface per DP-7.
PROVIDER = "openai"
MODEL = "gpt-4"
GOVERNANCE = {
    "governanceId": "gov-m5s4a",
    "governance_schema_version": "chorais-governance:1.0.0",
    "provider_allowlist": [PROVIDER],
}

# Canonical execution context — FIXED across captures. The rendered prompt
# embeds execution_id/request_id from the builder's context section, so the
# canonical context is part of the "same logical inputs" definition (M.5.4.A
# determinism methodology; identity-independent differences only).
EXECUTION_ID = "exec-m5s4a-audit"
REQUEST_ID = "req-m5s4a-audit"
TRACE_ID = "trace-m5s4a-audit"

DELEGATION_CARRIAGE_KEYS = frozenset(
    {
        "governance_contract",
        "delegation_execution_id",
        "delegation_stage_id",
        "actor_reference",
        "actor_type",
        "delegation_counter",
        "delegation_identity",
        "query",
    }
)

_IDENTITY_RE = re.compile(r"^[0-9a-f]{64}$")


# ---------------------------------------------------------------------------
# Harness (mirrors the ratified M.5.3 golden harness; capture backend only)
# ---------------------------------------------------------------------------


class _CaptureBackend:
    """In-process capture backend — the ONLY backend in the audit harness.

    Records the final provider-ready request (rendered prompt, carriage
    metadata, parameters) and returns a canned deterministic response. No
    network, no provider runtime, no environment reads (AC-A10).
    """

    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []

    @property
    def call_count(self) -> int:
        return len(self.calls)

    def capabilities(self) -> Any:
        from chorais.providers.models import ProviderBackendCapabilities

        return ProviderBackendCapabilities()

    def invoke(self, request: Any) -> Any:
        text = request.signal.text
        metadata = dict(request.metadata)
        self.calls.append(
            {
                "prompt": text,
                "provider_name": request.provider_name,
                "model_name": request.model_name,
                "parameters": dict(request.parameters),
                "metadata": metadata,
                "carriage": {
                    "query": metadata.get("query"),
                    "actor_reference": metadata.get("actor_reference"),
                    "actor_type": metadata.get("actor_type"),
                    "delegation_counter": metadata.get("delegation_counter"),
                    "delegation_identity": metadata.get("delegation_identity"),
                    "governance_schema_version": (
                        (metadata.get("governance_contract") or {}).get(
                            "governance_schema_version"
                        )
                    ),
                    "metadata_keys": sorted(metadata.keys()),
                },
            }
        )
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=f"M5S4A_CAPTURE::{len(text)}",
            raw_output={"capture": True},
            metadata={"backend": "m5s4a-capture", "deterministic": True},
        )


class _PersonasRegistryStub:
    # Empty personas registry -> cognition stdlib resolver fallback (AC-9 style).
    def get(self, key: str) -> Any:
        return None


class _ProvidersRegistryStub:
    def __init__(self, backend: Any) -> None:
        self._backend = backend

    def get(self, name: str) -> Any:
        if name != PROVIDER:
            raise KeyError(name)
        return self._backend

    def get_capabilities(self, name: str) -> Any:
        raise KeyError(name)


class _DelegationHub:
    def __init__(self, backend: Any) -> None:
        self.personas = _PersonasRegistryStub()
        self.providers = _ProvidersRegistryStub(backend)
        self.backend = backend

    def get_provider(self, name: str) -> Any:
        raise KeyError(name)

    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)


def _delegation_rules_ir(actor: str) -> MapIR:
    return MapIR(
        entries={
            "max_depth": NumberIR(1),
            "allowed_targets": ListIR(items=[StringIR(actor)]),
            "forbidden_targets": ListIR(items=[]),
            "require_explicit": BooleanIR(False),
        }
    )


def _persona_ir(name: str) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name=name,
        version="1.0.0",
        fields={"provider": StringIR(PROVIDER), "model": StringIR(MODEL)},
        governance_metadata={"delegation": _delegation_rules_ir(f"{name}@1.0.0")},
    )


def _runtime_context() -> ExecutionContext:
    return ExecutionContext(
        request_id=REQUEST_ID,
        timestamp=datetime.now(timezone.utc),
        persona_id=f"{EXECUTION_ID}-persona",
        cluster_id=None,
        assembly_id=None,
        execution_id=EXECUTION_ID,
        trace_id=TRACE_ID,
        provider_context=ProviderContext(),
        metadata={"governanceMetadata": dict(GOVERNANCE)},
    )


def _executor(hub: Any) -> PersonaExecutor:
    with patch("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub):
        return PersonaExecutor(registry_hub=hub)


# ---------------------------------------------------------------------------
# Session capture cache + capture helper
# ---------------------------------------------------------------------------

_CACHE: dict[tuple[str, int], dict[str, Any]] = {}


def _capture(persona: str, question_no: int) -> dict[str, Any]:
    """Capture the final provider-ready prompt for (persona, question).

    Fresh executor, hub, backend and context per capture — one delegated
    crossing per capture (delegation_counter == 1). Memoised per
    (persona, question) for the session; ``_recapture`` forces a fresh
    execution for the determinism comparison.
    """
    key = (persona, question_no)
    if key in _CACHE:
        return _CACHE[key]
    record = _capture_uncached(persona, question_no)
    _CACHE[key] = record
    return record


def _capture_uncached(persona: str, question_no: int) -> dict[str, Any]:
    question = QUESTIONS[question_no]
    backend = _CaptureBackend()
    hub = _DelegationHub(backend)
    executor = _executor(hub)
    result = executor.execute(_persona_ir(persona), {"query": question}, _runtime_context())
    if backend.call_count != 1:
        raise AssertionError(
            f"expected exactly one capture-backend call for {persona}@Q{question_no}, "
            f"got {backend.call_count}"
        )
    call = backend.calls[0]
    return {
        "persona": persona,
        "question_no": question_no,
        "question": question,
        "prompt": call["prompt"],
        "provider_name": call["provider_name"],
        "model_name": call["model_name"],
        "parameters": call["parameters"],
        "carriage": call["carriage"],
        "delegated": result.provider_metadata.get("delegated") is True,
        "actor_echo": result.provider_metadata.get("actor_reference"),
        "output": result.output,
        "safety_violations": list(result.safety_violations),
    }


def _recapture(persona: str, question_no: int) -> dict[str, Any]:
    """Force a fresh capture (determinism comparison — AC-A4)."""
    return _capture_uncached(persona, question_no)


@pytest.fixture()
def _admission_log(tmp_path: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "chorais.execution.admission_runtime._ADMISSION_LOG_PATH",
        tmp_path / "admission-m5s4a.md",
    )


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


def test_audit_corpus_matches_standard_library() -> None:
    """The fixed audit corpus is exactly the non-cluster stdlib persona set.

    Corpus drift (persona added/removed/renamed in the three in-scope
    categories) fails loudly rather than silently shifting the corpus.
    Cluster-typed surfaces (arbiter, divergent_explorer, outcome_reviewer —
    flat .chord.txt files, not loaded by the stdlib registry) are out of
    scope per the directive.
    """
    personas_root = REPO_ROOT / "standard_library" / "personas"
    discovered: set[str] = set()
    for category in ("core", "adversarial", "specialists"):
        for chord_path in sorted((personas_root / category).rglob("*.chord")):
            # personas/<category>/<name>/<version>/<name>.chord
            discovered.add(chord_path.parent.parent.name)
    assert discovered == set(EXPECTED_PERSONAS), (
        f"audit corpus drift: discovered={sorted(discovered)} "
        f"expected={sorted(EXPECTED_PERSONAS)}"
    )


@pytest.mark.parametrize("persona", sorted(EXPECTED_PERSONAS))
@pytest.mark.parametrize("question_no", BASELINE_QUESTIONS)
def test_prompt_capture_materialises_and_carries_lineage(
    _admission_log: None, persona: str, question_no: int
) -> None:
    """AC-A1/A2/A3/A5 + carriage evidence for one (persona, question) pair."""
    record = _capture(persona, question_no)

    # AC-A1: materialisation through the delegated path succeeded.
    assert record["delegated"] is True
    assert record["actor_echo"] == f"{persona}@1.0.0"
    assert record["safety_violations"] == []

    # AC-A2/A3: the final provider-ready prompt was captured, no failures.
    prompt = record["prompt"]
    assert isinstance(prompt, str) and prompt.strip()
    assert "SYSTEM:" in prompt and "USER:" in prompt and "ASSISTANT:" in prompt

    # AC-A5: canonical query lineage — the query reaches the rendered prompt.
    assert record["question"] in prompt

    # Carriage evidence: CR-08 governance + D-8 identity + canonical task
    # input travel with the request (captured at the backend boundary).
    carriage = record["carriage"]
    assert DELEGATION_CARRIAGE_KEYS <= set(carriage["metadata_keys"])
    assert carriage["governance_schema_version"] == "chorais-governance:1.0.0"
    assert carriage["delegation_counter"] == 1
    assert _IDENTITY_RE.match(str(carriage["delegation_identity"]))
    assert carriage["query"] == record["question"]
    assert carriage["actor_reference"] == f"{persona}@1.0.0"

    # Host-owned routing honoured (DP-7): the request is routed exactly as
    # the harness-authored contract specified; the capture backend is the
    # only backend (AC-A10 by construction).
    assert record["provider_name"] == PROVIDER
    assert record["model_name"] == MODEL
    assert record["output"].startswith("M5S4A_CAPTURE::")


@pytest.mark.parametrize("question_no", BASELINE_QUESTIONS)
def test_prompt_capture_determinism_representative(
    _admission_log: None, question_no: int
) -> None:
    """AC-A4 (representative): repeated capture yields byte-identical prompts.

    One persona per stdlib category is re-captured under the canonical
    execution context.  Full-corpus determinism (16 x 5 x 2 captures) is
    evidenced by the companion audit script, which is not bound by the
    governed runner's per-file budget.
    """
    _DETERMINISM_REPRESENTATIVES = (
        "analyst",  # core
        "chaos_monkey",  # adversarial
        "librarian",  # specialists
    )
    for persona in _DETERMINISM_REPRESENTATIVES:
        first = _capture(persona, question_no)
        second = _recapture(persona, question_no)
        assert second["prompt"] == first["prompt"], (
            f"prompt drift for {persona} at Q{question_no}: repeated capture "
            "under the canonical execution context was not byte-identical"
        )
        # D-8 echo stability across fresh executions (same canonical inputs).
        assert (
            second["carriage"]["delegation_identity"]
            == first["carriage"]["delegation_identity"]
        )
        assert second["carriage"]["delegation_counter"] == 1


def test_capture_hermetic_to_provider_environment(
    _admission_log: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC-A10: provider environment variables cannot influence materialisation.

    Even with provider endpoints configured in the environment, the captured
    prompt is byte-identical to the canonical capture — prompt generation is
    hermetic to provider configuration.
    """
    monkeypatch.setenv("OLLAMA_ENDPOINT", "http://localhost:11434/api/generate")
    monkeypatch.setenv("OLLAMA_MODEL", "some-model")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-nonfunctional")
    hermetic = _recapture("analyst", 1)
    canonical = _capture("analyst", 1)
    assert hermetic["prompt"] == canonical["prompt"]


def test_query_lineage_canonical_chain(_admission_log: None) -> None:
    """AC-A5: query -> user_intent -> builder query -> rendered query."""
    question = QUESTIONS[2]
    record = _capture("analyst", 2)
    prompt = record["prompt"]

    # 1. Canonical task input, verbatim, in the delegation carriage.
    assert record["carriage"]["query"] == question
    # 2. Builder context carries it as user_intent (DR-S6-2 lineage surface);
    #    the builder maps context.user_intent -> its `query` key. Under the
    #    M.5.4.A-2 materialisation maturation the renderer no longer projects
    #    a duplicated user_intent context key (DR-S6-5: the canonical query
    #    alone is the USER section) — hops 2+3 are therefore evidenced
    #    together by the USER section.
    # 3. The renderer projects the builder query into the USER section —
    #    and the query alone is the USER payload (DR-S6-5): exactly the
    #    canonical question, no extra whitespace.
    user_section = prompt.split("USER:\n", 1)[1].split("\n\nASSISTANT:", 1)[0]
    assert user_section == question