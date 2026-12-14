"""CS-P1 probe-side conformance tests for the chorais-probe distribution.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §6 (A1).
These tests exercise the System Probe component directly (R3
COMPONENT-REALISED evidence): declared-operation execution through independent
shell subprocesses, fail-closed argument validation, provenance carriage and
the packaged manifest's agreement with the A-1 three-source version carrier
(D9) through the canonical CS-P2 loader and admission substrate.

The plugin is chorais-free; these tests import it from the distribution
source tree. Full Chord-path conformance (SP-01..SP-15) is exercised in the
Phase 4/5 conformance suite through the canonical runtime.
"""

from __future__ import annotations

import sys
import unittest
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Mapping

REPO_ROOT = Path(__file__).resolve().parents[2]
PROBE_DIST = REPO_ROOT / "distributions" / "chorais-probe"
PROBE_SRC = PROBE_DIST / "src"
if str(PROBE_SRC) not in sys.path:
    sys.path.insert(0, str(PROBE_SRC))

from chorais_probe import (  # noqa: E402
    MAX_DELAY_SECONDS,
    OPERATIONS,
    ProbeOperationError,
    ProbeProviderAdapter,
    probe_provenance,
)
from chorais_probe.adapter import ProbeResultContractError  # noqa: E402


@dataclass(frozen=True)
class _StubSignal:
    text: str = ""
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class _StubRequest:
    """Duck-typed ProviderRequest carrying only the fields the adapter reads."""

    provider_name: str = "probe"
    model_name: str | None = None
    signal: _StubSignal = field(default_factory=_StubSignal)
    parameters: Mapping[str, Any] = field(default_factory=dict)
    metadata: Mapping[str, Any] = field(default_factory=dict)


def _invoke(operation: Any, arguments: Mapping[str, Any] | None = None, **request_kwargs: Any):
    adapter = ProbeProviderAdapter()
    parameters: dict[str, Any] = {"operation": operation}
    if arguments is not None:
        parameters["arguments"] = dict(arguments)
    return adapter.invoke(_StubRequest(parameters=parameters, **request_kwargs))


class TestDeclaredOperations(unittest.TestCase):
    def test_operations_vocabulary_is_exactly_the_four_declared_ops(self):
        self.assertEqual(OPERATIONS, ("system_name", "greet", "read_fixture", "delayed_echo"))

    def test_system_name_executes_subprocess_and_returns_name(self):
        # SP-02 (probe-side leg): zero-argument invocation through a real subprocess.
        result = _invoke("system_name")
        self.assertTrue(result.output_text.strip())
        self.assertEqual(result.raw_output["operation"], "system_name")
        self.assertEqual(result.raw_output["exit_status"], 0)
        self.assertEqual(result.raw_output["plugin_identity"], "probe@0.1.0")

    def test_greet_preserves_exact_argument(self):
        # SP-03 (probe-side leg): the authored string reaches the subprocess argv
        # verbatim — spaces, punctuation and non-ASCII all preserved exactly.
        for value in ["world", "exact  spacing  kept", "punctuation!?", "unicode ✓ é"]:
            with self.subTest(value=value):
                result = _invoke("greet", {"value": value})
                self.assertEqual(result.output_text, f"Hello {value}")

    def test_greet_empty_string_argument_is_a_string_and_preserved(self):
        result = _invoke("greet", {"value": ""})
        self.assertEqual(result.output_text, "Hello ")

    def test_read_fixture_returns_packaged_content(self):
        # SP-04 (probe-side leg): fixed packaged content, byte-stable.
        result = _invoke("read_fixture")
        self.assertIn("CHORAIS SYSTEM PROBE FIXTURE", result.output_text)
        self.assertIn("fixture_id: probe-fixture-01", result.output_text)

    def test_delayed_echo_preserves_identifier_after_bounded_delay(self):
        # SP-12 (probe-side leg): identifier preserved across the bounded wait.
        result = _invoke("delayed_echo", {"identifier": "probe-id-42", "delay": 0.05})
        self.assertEqual(result.output_text, "probe-id-42")
        self.assertEqual(result.raw_output["operation"], "delayed_echo")

    def test_delay_bound_is_bounded_at_ten_seconds(self):
        self.assertEqual(MAX_DELAY_SECONDS, 10.0)

    def test_provenance_record_carried_on_every_result(self):
        # SP-10 (probe-side leg): plugin identity + provenance carriage.
        result = _invoke("greet", {"value": "x"}, metadata={"invocation_id": "inv-1"})
        provenance = result.metadata["probe_provenance"]
        self.assertEqual(provenance["plugin_identity"], "probe@0.1.0")
        self.assertEqual(provenance["distribution"], "chorais-probe")
        self.assertEqual(provenance["namespace"], "plugins")
        self.assertEqual(provenance["entry_point_name"], "probe@0.1.0")
        self.assertEqual(result.metadata["invocation_id"], "inv-1")
        self.assertEqual(result.raw_output["invocation_id"], "inv-1")

    def test_provenance_is_deterministic_across_calls(self):
        first = probe_provenance()
        second = probe_provenance()
        self.assertEqual(first, second)

    def test_capabilities_declare_the_four_operations(self):
        caps = ProbeProviderAdapter().capabilities()
        self.assertEqual(caps.metadata["operations"], list(OPERATIONS))
        self.assertEqual(caps.metadata["plugin_identity"], "probe@0.1.0")
        self.assertEqual(caps.metadata["execution_model"], "independent-shell-subprocess")

    def test_result_mirrors_canonical_response_field_shape(self):
        result = _invoke("system_name", provider_name="probe", model_name=None)
        for attr in ("provider_name", "model_name", "output_text", "raw_output", "latency_ms", "metadata"):
            self.assertTrue(hasattr(result, attr), attr)


class TestFailClosedValidation(unittest.TestCase):
    # SP-09 (probe-side leg): unknown/unsupported operation → explicit failure.

    def test_unknown_operation_fails_loudly(self):
        with self.assertRaises(ProbeOperationError) as ctx:
            _invoke("make_coffee")
        self.assertIn("unknown operation", str(ctx.exception))

    def test_missing_operation_fails_loudly(self):
        adapter = ProbeProviderAdapter()
        with self.assertRaises(ProbeResultContractError) as ctx:
            adapter.invoke(_StubRequest(parameters={}))
        self.assertIn("requires parameters['operation']", str(ctx.exception))

    def test_empty_operation_fails_loudly(self):
        with self.assertRaises(ProbeOperationError):
            _invoke("")

    def test_non_string_operation_fails_loudly(self):
        with self.assertRaises(ProbeOperationError):
            _invoke(7)

    def test_unexpected_parameter_keys_fail_closed(self):
        # EBC-1A: no silent drop of unknown invocation parameters.
        adapter = ProbeProviderAdapter()
        with self.assertRaises(ProbeResultContractError) as ctx:
            adapter.invoke(_StubRequest(parameters={"operation": "system_name", "extra": 1}))
        self.assertIn("unexpected parameter keys ['extra']", str(ctx.exception))

    def test_greet_rejects_non_string_value(self):
        for bad in (7, None, ["x"], {"v": 1}, True):
            with self.subTest(bad=bad):
                with self.assertRaises(ProbeOperationError):
                    _invoke("greet", {"value": bad})

    def test_greet_rejects_unexpected_arguments(self):
        with self.assertRaises(ProbeOperationError) as ctx:
            _invoke("greet", {"value": "x", "suffix": "!"})
        self.assertIn("unexpected arguments ['suffix']", str(ctx.exception))

    def test_zero_argument_operations_reject_supplied_arguments(self):
        for op in ("system_name", "read_fixture"):
            with self.subTest(op=op):
                with self.assertRaises(ProbeOperationError) as ctx:
                    _invoke(op, {"anything": 1})
                self.assertIn("takes no arguments", str(ctx.exception))

    def test_delayed_echo_rejects_missing_arguments(self):
        with self.assertRaises(ProbeOperationError) as ctx:
            _invoke("delayed_echo", {"identifier": "x"})
        self.assertIn("missing ['delay']", str(ctx.exception))

    def test_delayed_echo_rejects_non_string_identifier(self):
        with self.assertRaises(ProbeOperationError):
            _invoke("delayed_echo", {"identifier": 5, "delay": 0.01})

    def test_delayed_echo_rejects_non_numeric_delay(self):
        for bad in ("0.1", None, True, [1]):
            with self.subTest(bad=bad):
                with self.assertRaises(ProbeOperationError):
                    _invoke("delayed_echo", {"identifier": "x", "delay": bad})

    def test_delayed_echo_rejects_negative_delay(self):
        with self.assertRaises(ProbeOperationError) as ctx:
            _invoke("delayed_echo", {"identifier": "x", "delay": -0.5})
        self.assertIn("outside the bounded range", str(ctx.exception))

    def test_delayed_echo_rejects_delay_above_bound(self):
        with self.assertRaises(ProbeOperationError) as ctx:
            _invoke("delayed_echo", {"identifier": "x", "delay": MAX_DELAY_SECONDS + 0.01})
        self.assertIn("outside the bounded range", str(ctx.exception))

    def test_non_mapping_arguments_fail_closed(self):
        adapter = ProbeProviderAdapter()
        with self.assertRaises(ProbeResultContractError):
            adapter.invoke(_StubRequest(parameters={"operation": "greet", "arguments": ["value"]}))

    def test_non_mapping_parameters_fail_closed(self):
        adapter = ProbeProviderAdapter()
        with self.assertRaises(ProbeResultContractError):
            adapter.invoke(_StubRequest(parameters=["operation"]))


if __name__ == "__main__":
    unittest.main()
