"""HITL-3 Batch N — N4 output conformance validation.

Work session N.7, work unit N4 (Output Conformance), under the frozen Batch N
baseline (Directive 1). Real-wired tests (N-S5) against the real runtime
surfaces and the accepted Batch M corpus:

- normalisation: the consumer-side reference (``normalise_output``) is proven
  equivalent to the REAL runtime site (``PersonaExecutor._normalize_response``,
  chorais/runtime/persona_executor.py L1226-1239) across a semantics matrix,
  including the recorded ``default=str`` asymmetry behaviour (work unit §9 R5);
- contract conformance: the D-M5.3 provider-response shape
  (cognition/engine/runtime.py L279-318) — valid payloads and every violation
  class reported observationally;
- governance metadata conformance: delegated-harness carriage conforms to the
  canonical X.9 context envelope family (authoring context envelope and
  backend ``governance_contract``); unit-level reports for ungoverned,
  schemaless and legacy shapes;
- malformed-response handling: the Batch M loud-failure precedent (m5s3
  TestDarkProviderExecution L722-742) holds on the current production path —
  a dict backend violating the typed contract fails loudly;
- declared-field conformance replay: the F-2/F oracle
  (tests/results/HITL-3/Batch-M/materialisations-f/conformance-m54f.json,
  ``models`` counts) is reproduced over the full accepted Batch M corpus
  (336 + 336 rows) using the verbatim Batch M derivation (D-6 IO contract ->
  declared fields -> M.5.4.B classification — m5s4f-natural-completion.py
  L1155-1169); corpus governance carriage conforms on every row;
- consumer-side composition, determinism and totality of the N4 module.

The Batch M corpus script is imported read-only via importlib for the
``_d6_io_contract`` derivation; no Batch M artefact is modified.
"""

from __future__ import annotations

import importlib.util
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
from chord.ir.types import BooleanIR, ListIR, MapIR, NumberIR, PersonaEffectiveIR, StringIR
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.governance_metadata_family import CANONICAL_GOVERNANCE_SCHEMA_VERSION
from chorais.runtime import output_conformance
from chorais.runtime.structured_consumption import CONTAINER_CLASSES
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.errors import PersonaExecutionError
from chorais.runtime.persona_executor import PersonaExecutor

ACTOR = "IngressAnalyst@1.0.0"
QUERY = "Summarise the incident"
GOV_ID = "gov-n4-conformance"

RESULTS = Path(__file__).resolve().parent / "results"
BATCH_M_F = RESULTS / "HITL-3" / "Batch-M" / "materialisations-f"
D6_SCRIPT = RESULTS / "HITL-3" / "Batch-M" / "m5s4d6-provider-corpus.py"
ORACLE_PATH = BATCH_M_F / "conformance-m54f.json"
LEDGER_PATHS = {
    "a": BATCH_M_F / "model-a" / "corpus-m54f.jsonl",
    "b": BATCH_M_F / "model-b" / "corpus-m54f.jsonl",
}


# ---------------------------------------------------------------------------
# Harness — mirrors tests/test_hitl_3_batch_n_n2_governance_ingress.py
# (Batch M S3 golden harness precedent)
# ---------------------------------------------------------------------------


class _PersonaEntry:
    def __init__(self, adapter: Any) -> None:
        self.adapter = adapter


class _PersonasRegistryStub:
    def __init__(self) -> None:
        self._entries: dict[str, Any] = {}

    def register(self, key: str, adapter: Any) -> None:
        self._entries[key] = _PersonaEntry(adapter)

    def get(self, key: str) -> Any:
        return self._entries.get(key)


class _RuntimeProviderBackend:
    """Deterministic new-protocol backend (Batch M S3 golden precedent)."""

    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []

    @property
    def call_count(self) -> int:
        return len(self.calls)

    def capabilities(self) -> Any:
        from chorais.providers.models import ProviderBackendCapabilities

        return ProviderBackendCapabilities()

    def invoke(self, request: Any) -> Any:
        from chorais.providers.models import ProviderResponse

        text = request.signal.text
        self.calls.append(
            {
                "prompt": text,
                "provider_name": request.provider_name,
                "model_name": request.model_name,
                "parameters": dict(request.parameters),
                "metadata": dict(request.metadata),
            }
        )
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=(
                f"PROVIDER_EXECUTED::{request.model_name}::{len(text)}::{text[:24]}"
            ),
            raw_output={"usage": {"prompt_tokens": len(text), "completion_tokens": 13}},
            metadata={"deterministic": True},
        )


class _DictReturningBackend:
    """Backend violating the typed contract (m5s3 L725-734 precedent)."""

    def __init__(self) -> None:
        self.calls = 0

    def capabilities(self) -> Any:
        from chorais.providers.models import ProviderBackendCapabilities

        return ProviderBackendCapabilities()

    def invoke(self, request: Any) -> Any:
        self.calls += 1
        return {"output": "not-a-ProviderResponse"}


class _ProvidersRegistryStub:
    def __init__(self, backend: Any) -> None:
        self._backend = backend

    def get(self, name: str) -> Any:
        if name != "openai":
            raise KeyError(name)
        return self._backend

    def get_capabilities(self, name: str) -> Any:
        raise KeyError(name)


class _DelegationHub:
    def __init__(self, providers_backend: Any | None = None) -> None:
        self.personas = _PersonasRegistryStub()
        self.runtime_backend = providers_backend or _RuntimeProviderBackend()
        self.providers = _ProvidersRegistryStub(self.runtime_backend)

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


def _governed_persona_ir() -> PersonaEffectiveIR:
    """Delegation-authorised persona whose decoration carries the envelope."""
    return PersonaEffectiveIR(
        name="IngressAnalyst",
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
        governance_metadata={
            "delegation": _delegation_rules_ir(ACTOR),
            "governanceId": StringIR(GOV_ID),
            "governance_schema_version": StringIR(CANONICAL_GOVERNANCE_SCHEMA_VERSION),
            "provider_allowlist": ListIR(items=[StringIR("openai")]),
        },
    )


def _engine_persona_model(persona_id: str = ACTOR) -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id=persona_id,
        version="1.0.0",
        cognition={"role": "analyst"},
        config={"temperature": 0.2},
    )


def _runtime_context(**overrides: Any) -> ExecutionContext:
    """Production-gap context: no governance metadata authored."""
    fields: dict[str, Any] = {
        "request_id": "req-n4",
        "timestamp": datetime.now(timezone.utc),
        "persona_id": ACTOR,
        "cluster_id": None,
        "assembly_id": None,
        "execution_id": "exec-n4-1",
        "trace_id": "trace-n4-1",
        "provider_context": ProviderContext(),
        "metadata": {},
    }
    fields.update(overrides)
    return ExecutionContext(**fields)


def _executor(hub: Any) -> PersonaExecutor:
    with patch("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub):
        return PersonaExecutor(registry_hub=hub)


@pytest.fixture()
def _admission_log(tmp_path: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "chorais.execution.admission_runtime._ADMISSION_LOG_PATH",
        tmp_path / "admission-n4-conformance.md",
    )


def _real_normalise(value: Any) -> str:
    """Call the REAL runtime normalisation site (self is unused there)."""
    bare = PersonaExecutor.__new__(PersonaExecutor)
    return bare._normalize_response(value)


# ---------------------------------------------------------------------------
# Normalisation reference equivalence (charter: output normalisation)
# ---------------------------------------------------------------------------


class TestNormalisationReference:
    CASES: list[tuple[str, Any]] = [
        ("plain-str", "plain text"),
        ("empty-str", ""),
        ("dict-output", {"output": "o"}),
        ("dict-text", {"text": "t"}),
        ("dict-result", {"result": "r"}),
        ("dict-output-non-str-falls-to-text", {"output": 1, "text": "t"}),
        ("dict-probe-order", {"output": "o", "text": "t"}),
        ("dict-json-fallback", {"a": 1, "b": 2}),
        ("dict-nested-json-fallback", {"nested": {"b": 2, "a": 1}}),
        ("list-json-fallback", [1, "x"]),
        ("empty-list", []),
        ("none-empty", None),
        ("int-str-coerce", 42),
        ("float-str-coerce", 3.14),
        ("bool-str-coerce", True),
    ]

    @pytest.mark.parametrize(("label", "value"), CASES, ids=[c[0] for c in CASES])
    def test_reference_matches_real_site(self, label: str, value: Any) -> None:
        assert output_conformance.normalise_output(value) == _real_normalise(value)

    def test_non_serialisable_value_behaviour_matches_site(self) -> None:
        # The recorded asymmetry (work unit §9 R5): the in-process fallback has
        # no default=str, so a non-JSON-serialisable dict value raises —
        # the reference mirrors the site verbatim (no silent alignment).
        value = {"a": datetime.now(timezone.utc)}
        with pytest.raises(TypeError):
            output_conformance.normalise_output(value)
        with pytest.raises(TypeError):
            _real_normalise(value)

    def test_corpus_style_labelled_output_is_passthrough(self) -> None:
        text = "**answer**: 0.82\n**confidence**: high\n**reasoning_summary**: brief"
        assert output_conformance.normalise_output(text) == text

    def test_canonical_keys_match_recorded_probe_order(self) -> None:
        assert output_conformance.CANONICAL_OUTPUT_KEYS == ("output", "text", "result")


# ---------------------------------------------------------------------------
# Contract conformance (charter: contract conformance — D-M5.3 shape)
# ---------------------------------------------------------------------------


class TestProviderResponseContract:
    def test_valid_payload_conforms(self) -> None:
        report = output_conformance.check_provider_response_contract(
            {
                "output": "model text",
                "provider": {
                    "provider_name": "ollama",
                    "model_name": "gemma4:12b",
                    "metadata": {"latency_ms": 12.5},
                },
            }
        )
        assert report.ok is True
        assert report.violations == ()

    def test_model_name_none_conforms(self) -> None:
        report = output_conformance.check_provider_response_contract(
            {"output": "t", "provider": {"provider_name": "p", "model_name": None, "metadata": {}}}
        )
        assert report.ok is True

    @pytest.mark.parametrize(
        ("label", "payload", "violation"),
        [
            ("missing-output", {"provider": {"provider_name": "p", "model_name": None, "metadata": {}}}, "output:expected-str"),
            ("non-str-output", {"output": 5, "provider": {"provider_name": "p", "model_name": None, "metadata": {}}}, "output:expected-str"),
            ("provider-not-mapping", {"output": "t", "provider": "p"}, "provider:expected-mapping"),
            ("missing-provider", {"output": "t"}, "provider:expected-mapping"),
            ("empty-provider-name", {"output": "t", "provider": {"provider_name": "", "model_name": None, "metadata": {}}}, "provider.provider_name:expected-non-empty-str"),
            ("non-str-provider-name", {"output": "t", "provider": {"provider_name": 7, "model_name": None, "metadata": {}}}, "provider.provider_name:expected-non-empty-str"),
            ("non-str-model-name", {"output": "t", "provider": {"provider_name": "p", "model_name": 3, "metadata": {}}}, "provider.model_name:expected-str-or-none"),
            ("metadata-not-mapping", {"output": "t", "provider": {"provider_name": "p", "model_name": None, "metadata": []}}, "provider.metadata:expected-mapping"),
        ],
    )
    def test_violations_reported(
        self, label: str, payload: Any, violation: str
    ) -> None:
        report = output_conformance.check_provider_response_contract(payload)
        assert report.ok is False
        assert violation in report.violations

    @pytest.mark.parametrize("payload", ["text", ["list"], None, 42], ids=["str", "list", "none", "int"])
    def test_non_mapping_inputs_reported_not_raised(self, payload: Any) -> None:
        report = output_conformance.check_provider_response_contract(payload)
        assert report.ok is False
        assert report.violations == ("response:not-a-mapping",)

    def test_malformed_backend_payload_reports_contract_violations(self) -> None:
        # The m5s3 dark payload (L734) — observationally reported here while
        # the runtime gate rejects it loudly (TestDarkMalformedResponseHandling).
        report = output_conformance.check_provider_response_contract(
            {"output": "not-a-ProviderResponse"}
        )
        assert report.ok is False
        assert "provider:expected-mapping" in report.violations


# ---------------------------------------------------------------------------
# Governance metadata conformance (charter: governance metadata conformance)
# ---------------------------------------------------------------------------


class TestGovernanceEnvelopeUnit:
    def test_absent_envelope_reported_not_governed(self) -> None:
        for empty in ({}, None):
            report = output_conformance.check_governance_envelope(empty)
            assert report.governed is False
            assert report.ok is False
            assert report.fields_present == ()

    def test_authored_shape_conforms_without_optional_fields(self) -> None:
        # The N2-authored envelope shape (governanceId + schema version +
        # provider_allowlist): conformant — optional canonical fields (e.g.
        # posture_ref) may be legitimately absent (projection is non-empty
        # only, governance_metadata_family.py L87-91).
        report = output_conformance.check_governance_envelope(
            {
                "governanceId": GOV_ID,
                "governance_schema_version": CANONICAL_GOVERNANCE_SCHEMA_VERSION,
                "provider_allowlist": ["openai"],
            }
        )
        assert report.governed is True
        assert report.ok is True
        assert report.legacy_fields == ()
        assert report.schema_version_present is True
        assert report.canonical_schema_version is True
        assert set(report.fields_present) == {"governanceId", "governance_schema_version"}

    def test_optional_canonical_field_present_is_reported(self) -> None:
        report = output_conformance.check_governance_envelope(
            {
                "governanceId": GOV_ID,
                "governance_schema_version": CANONICAL_GOVERNANCE_SCHEMA_VERSION,
                "governance_profile_id": "gp-1",
                "posture_ref": "posture:default",
            }
        )
        assert report.ok is True
        assert set(report.fields_present) == {
            "governanceId",
            "governance_schema_version",
            "governance_profile_id",
            "posture_ref",
        }

    def test_schemaless_envelope_is_not_conformant(self) -> None:
        report = output_conformance.check_governance_envelope({"governanceId": "g"})
        assert report.governed is True
        assert report.schema_version_present is False
        assert report.ok is False

    def test_legacy_field_is_reported(self) -> None:
        report = output_conformance.check_governance_envelope(
            {
                "governanceId": "g",
                "governance_schema_version": CANONICAL_GOVERNANCE_SCHEMA_VERSION,
                "governance_profile": "old-style",
            }
        )
        assert report.governed is True
        assert report.legacy_fields == ("governance_profile",)
        assert report.ok is False

    def test_non_canonical_schema_version_reported(self) -> None:
        # Presence of an authoritative schema is the conformance requirement;
        # non-canonical values are reported separately (not silently accepted
        # as canonical, not silently rejected as ungoverned).
        report = output_conformance.check_governance_envelope(
            {"governanceId": "g", "governance_schema_version": "chorais-governance:0.9.0"}
        )
        assert report.schema_version_present is True
        assert report.canonical_schema_version is False


class TestGovernanceCarriageConformance:
    def test_delegated_carriage_conforms_end_to_end(self, _admission_log: None) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        context = _runtime_context()

        result = executor.execute(_governed_persona_ir(), {"query": QUERY}, context)

        assert result.provider_metadata["delegated"] is True

        # Authoring-context envelope conforms to the canonical family.
        authored_report = output_conformance.check_governance_envelope(
            context.metadata["governanceMetadata"]
        )
        assert authored_report.ok is True
        assert authored_report.canonical_schema_version is True
        assert authored_report.legacy_fields == ()

        # Backend-received governance_contract conforms (carriage round-trip).
        call = hub.runtime_backend.calls[0]
        contract_report = output_conformance.check_governance_envelope(
            call["metadata"]["governance_contract"]
        )
        assert contract_report.ok is True
        assert contract_report.canonical_schema_version is True
        assert contract_report.legacy_fields == ()
        assert call["metadata"]["governance_contract"]["governanceId"] == GOV_ID


# ---------------------------------------------------------------------------
# Malformed-response handling (charter: loud semantics hold on the current path)
# ---------------------------------------------------------------------------


class TestDarkMalformedResponseHandling:
    def test_malformed_provider_backend_fails_loudly(self, _admission_log: None) -> None:
        # m5s3 TestDarkProviderExecution precedent (L722-742), replayed on the
        # current (post-N1/N2) production path: a backend violating the typed
        # contract fails loudly through the delegated seam.
        backend = _DictReturningBackend()
        hub = _DelegationHub(providers_backend=backend)
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed") as excinfo:
            executor.execute(_governed_persona_ir(), {"query": QUERY}, _runtime_context())

        assert excinfo.value.__cause__ is not None
        assert backend.calls == 1


# ---------------------------------------------------------------------------
# Consumer-side composition, determinism, totality
# ---------------------------------------------------------------------------


class TestConformOutput:
    def test_composed_report_markdown_labelled_with_declared_fields(self) -> None:
        text = "**answer**: 0.82\n**confidence**: high\n**reasoning_summary**: brief\n**metadata**: none"
        report = output_conformance.conform_output(
            text,
            declared_fields={
                "answer": {"declared_type": "string"},
                "confidence": {"declared_type": "string"},
                "reasoning_summary": {"declared_type": "string"},
                "metadata": {"declared_type": "map"},
            },
        )
        assert report.projection.container == "markdown-labelled"
        assert report.malformed is False
        assert report.field_counts == {"present": 4, "partial": 0, "absent": 0}
        assert report.normalised == text
        assert report.normalised == output_conformance.normalise_output(text)

    def test_malformed_and_truncated_flags(self) -> None:
        body = '{"answer": 0.82, "confidence":'
        plain = output_conformance.conform_output(body)
        assert plain.projection.container == "json-malformed"
        assert plain.malformed is True
        truncated = output_conformance.conform_output(body, done_reason="length")
        assert truncated.projection.container == "json-truncated"
        assert truncated.truncated is True
        assert truncated.malformed is True

    def test_optional_checks_embedded_when_supplied(self) -> None:
        report = output_conformance.conform_output(
            "plain prose",
            provider_payload={"output": "plain prose", "provider": {"provider_name": "ollama", "model_name": None, "metadata": {}}},
            governance_metadata={"governanceId": "g", "governance_schema_version": CANONICAL_GOVERNANCE_SCHEMA_VERSION},
        )
        assert report.contract_shape is not None and report.contract_shape.ok is True
        assert report.envelope is not None and report.envelope.ok is True
        as_dict = report.to_dict()
        assert as_dict["contract_shape"]["ok"] is True
        assert as_dict["envelope"]["ok"] is True

    def test_determinism(self) -> None:
        text = '{"answer": "x", "confidence": 0.9}'
        fields = {"answer": {"declared_type": "string"}, "confidence": {"declared_type": "number"}}
        first = output_conformance.conform_output(text, declared_fields=fields, done_reason="stop")
        second = output_conformance.conform_output(text, declared_fields=fields, done_reason="stop")
        assert first.to_dict() == second.to_dict()
        assert output_conformance.classify_declared_fields(text, fields) == (
            output_conformance.classify_declared_fields(text, fields)
        )

    @pytest.mark.parametrize(
        "garbage",
        ["", "}}}", "\x00\x01", "```json\n{\n", "**only**: one", "no structure at all", '{"a": }', "[1, 2", "~~~~"],
        ids=["empty", "closers", "nul-bytes", "unclosed-fence", "single-label", "prose", "broken-json", "unclosed-list", "tildes"],
    )
    def test_totality_over_garbage_inputs(self, garbage: str) -> None:
        report = output_conformance.conform_output(garbage)
        assert report.output == garbage
        assert report.projection.container in CONTAINER_CLASSES

    def test_classify_declared_fields_transposes_batch_m_derivation(self) -> None:
        # m5s4f-natural-completion.py L1155-1169 transposed: declared_type from
        # the contract meta, labels bound to the declared field-name list.
        text = "**answer**: 0.9\nconfidence mentioned but unbound"
        fields_meta = {
            "answer": {"declared_type": "string"},
            "confidence": {"declared_type": "number"},
        }
        records = output_conformance.classify_declared_fields(text, fields_meta)
        assert [r["field"] for r in records] == ["answer", "confidence"]
        assert [r["classification"] for r in records] == ["present", "partial"]
        assert records[0]["declared_type"] == "string"

    def test_summarise_rejects_unknown_classification(self) -> None:
        with pytest.raises(ValueError, match="unknown classification"):
            output_conformance.summarise_field_conformance([{"classification": "other"}])


# ---------------------------------------------------------------------------
# F-2/F oracle replay (charter: conformance testing over the accepted corpus)
# ---------------------------------------------------------------------------


def _load_d6() -> Any:
    """Import the Batch M corpus script read-only for the ``_d6_io_contract``
    derivation (the verbatim declared-field source, m5s4d6-provider-corpus.py
    L856-866)."""
    spec = importlib.util.spec_from_file_location("m5s4d6_provider_corpus_n4", D6_SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _ledger_rows(tag: str) -> list[dict[str, Any]]:
    rows = [
        json.loads(line)
        for line in LEDGER_PATHS[tag].read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    return [row for row in rows if row.get("status") == "ok"]


class TestF2FieldConformanceReplay:
    @pytest.mark.parametrize("tag", ["a", "b"])
    def test_field_conformance_matches_recorded_oracle(self, tag: str) -> None:
        d6 = _load_d6()
        oracle = json.loads(ORACLE_PATH.read_text(encoding="utf-8"))
        rows = _ledger_rows(tag)
        assert len(rows) == 336

        records: list[dict[str, Any]] = []
        for row in rows:
            io = d6._d6_io_contract(row["persona"], row["scenario"])
            fields_meta = io.get("fields") or {}
            records.extend(output_conformance.classify_declared_fields(row["output"], fields_meta))

        totals = output_conformance.summarise_field_conformance(records)
        expected = oracle["models"][tag]
        assert totals.to_dict() == {
            "present": expected["counts"]["present"],
            "partial": expected["counts"]["partial"],
            "absent": expected["counts"]["absent"],
            "observations": expected["observations"],
        }

    @pytest.mark.parametrize("tag", ["a", "b"])
    def test_corpus_governance_carriage_conforms_on_every_row(self, tag: str) -> None:
        rows = _ledger_rows(tag)
        assert len(rows) == 336
        for row in rows:
            report = output_conformance.check_governance_envelope(row.get("carriage"))
            assert report.ok is True, (tag, row.get("scenario"), row.get("persona"), report.to_dict())
            assert report.canonical_schema_version is True
            assert report.legacy_fields == ()

    def test_ledger_output_normalisation_identity(self) -> None:
        # Provider output text is consumed as opaque str: the normalisation
        # reference is the identity over the full corpus (passthrough branch).
        for tag in ("a", "b"):
            for row in _ledger_rows(tag):
                assert output_conformance.normalise_output(row["output"]) == row["output"]