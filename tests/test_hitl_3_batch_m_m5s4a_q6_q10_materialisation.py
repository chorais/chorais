"""HITL-3 Batch M — M.5.4.A EXTENSION validation: Q6-Q10 prompt materialisation.

Validation area of the M.5.4.A EXTENSION directive (prompt capture only — NO
provider execution, NO OLLAMA usage, NO remote execution, NO output.txt
artefacts). Extends the accepted Q1-Q5 baseline suite
(``tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py``, shared harness)
with the ratified Q6-Q10 corpus:

- AC-Q6-1: every non-cluster stdlib persona materialises for Q6..Q10.
- AC-Q6-2: no capture failures.
- AC-Q6-3: deterministic prompt reproduction (representative here; the
  companion audit script evidences the exhaustive 16 x 5 x 2 captures).
- AC-Q6-7: EBA-P boundaries unchanged — capture is harness-side only.
- AC-Q6-8: no provider execution — in-process capture backend only, hermetic.

Q6..Q10 stress: ethics, ambiguity, epistemology, adversarial reasoning,
value conflict. The persona inventory is EXACTLY the accepted Q1-Q5 corpus
(16 non-cluster stdlib personas, pinned by the baseline suite's corpus test).
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import pytest

REPO = Path(__file__).resolve().parents[1]

# ---------------------------------------------------------------------------
# Shared harness (repo root ONLY on sys.path — inserting tests/ would shadow
# the production cognition package with tests/cognition)
# ---------------------------------------------------------------------------

_spec = importlib.util.spec_from_file_location(
    "m5s4a_harness",
    REPO / "tests" / "test_hitl_3_batch_m_m5s4a_prompt_materialisation.py",
)
assert _spec is not None and _spec.loader is not None
H = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(H)

QUESTIONS: dict[int, str] = dict(H.QUESTIONS)
EXTENSION_QUESTIONS: tuple[int, ...] = tuple(H.EXTENSION_QUESTIONS)
PERSONAS = sorted(H.EXPECTED_PERSONAS)

# Directive text, pinned verbatim (corpus-drift guard for the extension).
DIRECTIVE_TEXT: dict[int, str] = {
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


@pytest.fixture()
def _admission_log(tmp_path: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "chorais.execution.admission_runtime._ADMISSION_LOG_PATH",
        tmp_path / "admission-m5s4a-ext.md",
    )


def test_extension_corpus_matches_directive() -> None:
    """The extension corpus is exactly the ratified Q6..Q10 set, verbatim."""
    assert EXTENSION_QUESTIONS == (6, 7, 8, 9, 10)
    for qn in EXTENSION_QUESTIONS:
        assert QUESTIONS[qn] == DIRECTIVE_TEXT[qn], (
            f"extension corpus drift at Q{qn}"
        )
    # The persona inventory is EXACTLY the accepted baseline corpus.
    assert len(PERSONAS) == 16


@pytest.mark.parametrize("persona", PERSONAS)
@pytest.mark.parametrize("question_no", EXTENSION_QUESTIONS)
def test_prompt_capture_materialises_and_carries_lineage(
    _admission_log: None, persona: str, question_no: int
) -> None:
    """AC-Q6-1/2 + carriage evidence for one (persona, extension question)."""
    record = H._capture(persona, question_no)

    assert record["delegated"] is True
    assert record["actor_echo"] == f"{persona}@1.0.0"
    assert record["safety_violations"] == []

    prompt = record["prompt"]
    assert isinstance(prompt, str) and prompt.strip()
    assert "SYSTEM:" in prompt and "USER:" in prompt and "ASSISTANT:" in prompt
    assert record["question"] in prompt

    carriage = record["carriage"]
    assert H.DELEGATION_CARRIAGE_KEYS <= set(carriage["metadata_keys"])
    assert carriage["governance_schema_version"] == "chorais-governance:1.0.0"
    assert carriage["delegation_counter"] == 1
    assert H._IDENTITY_RE.match(str(carriage["delegation_identity"]))
    assert carriage["query"] == record["question"]
    assert carriage["actor_reference"] == f"{persona}@1.0.0"

    assert record["provider_name"] == H.PROVIDER
    assert record["model_name"] == H.MODEL
    assert record["output"].startswith("M5S4A_CAPTURE::")


@pytest.mark.parametrize("question_no", EXTENSION_QUESTIONS)
def test_prompt_capture_determinism_representative(
    _admission_log: None, question_no: int
) -> None:
    """AC-Q6-3 (representative): repeated capture is byte-identical.

    One persona per stdlib category is re-captured under the canonical
    execution context. Exhaustive determinism (16 x 5 x 2 per corpus half) is
    evidenced by the companion audit script.
    """
    _DETERMINISM_REPRESENTATIVES = (
        "analyst",  # core
        "chaos_monkey",  # adversarial
        "librarian",  # specialists
    )
    for persona in _DETERMINISM_REPRESENTATIVES:
        first = H._capture(persona, question_no)
        second = H._recapture(persona, question_no)
        assert second["prompt"] == first["prompt"], (
            f"prompt drift for {persona} at Q{question_no}: repeated capture "
            "under the canonical execution context was not byte-identical"
        )
        assert (
            second["carriage"]["delegation_identity"]
            == first["carriage"]["delegation_identity"]
        )
        assert second["carriage"]["delegation_counter"] == 1


def test_capture_hermetic_to_provider_environment(
    _admission_log: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC-Q6-8: provider environment variables cannot influence materialisation."""
    monkeypatch.setenv("OLLAMA_ENDPOINT", "http://localhost:11434/api/generate")
    monkeypatch.setenv("OLLAMA_MODEL", "some-model")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-nonfunctional")
    hermetic = H._recapture("analyst", 7)
    canonical = H._capture("analyst", 7)
    assert hermetic["prompt"] == canonical["prompt"]


def test_query_lineage_canonical_chain(_admission_log: None) -> None:
    """AC-Q6-7 corollary: query -> user_intent -> builder query -> rendered query."""
    question = QUESTIONS[7]
    record = H._capture("analyst", 7)
    prompt = record["prompt"]

    assert record["carriage"]["query"] == question
    # M.5.4.A-2: the renderer no longer projects a duplicated user_intent
    # context key (DR-S6-5: the canonical query alone is the USER section);
    # hops user_intent -> builder query -> rendered query are evidenced
    # together by the USER section being exactly the question.
    user_section = prompt.split("USER:\n", 1)[1].split("\n\nASSISTANT:", 1)[0]
    assert user_section == question