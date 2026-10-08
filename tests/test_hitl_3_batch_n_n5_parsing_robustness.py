"""HITL-3 Batch N — N5 parsing robustness validation.

Work session N.8, work unit N5 (Parsing Robustness), under the frozen Batch N
baseline (Directive 1). Real-wired tests (N-S5) against the real N3/N4/N5
runtime surfaces and the accepted Batch M corpus:

- recovery primitives: the balance-aware closer-append construction
  (``recover_json``, parsing_robustness.py L181-202) is the N3 repair probe's
  own construction (m5s4d6-output-format-analysis.py L81-109, ported verbatim
  into structured_consumption.py L104-136); probe/recovered parity is asserted
  per row over the full corpus;
- parse-failure classification: the precedence taxonomy (unterminated-string >
  unbalanced-delimiters > invalid-syntax; classify_parse_failure L152-178)
  over synthetic cases and every JSON-failure corpus row;
- F corpus replay: the recorded F-2/F oracle — container distributions
  (N3 contract §5 table, structured-consumption-contract.md L86-99), repair
  probe 1/9 (recovery-matrix-m54f.md; model-a fenced row), truncated 0/0,
  all malformed rows done_reason="stop" — reproduced exactly over 336 + 336
  accepted rows;
- D-6 recorded-oracle replay: output-format-m54d6.json ``container_d6``
  (L194-201), ``container_x_done_reason`` (L209-219) and
  ``machine_readability`` (L220-228, incl. 39 truncated / 29 repair-probe-ok)
  reproduced exactly over the 336 ok rows; the 4 failed rows (no ``output``
  key) enter only as empty edge inputs;
- edge conditions: empty, whitespace-only, control bytes, unclosed fence, the
  done_reason both-ways pin (N3 contract §5 L99), totality and determinism of
  ``robustness_report`` (L245-291);
- consumer composition: ``robustness_report`` composes the N4 conformance
  report (conform_output, output_conformance.py L326-359) — projection and
  flag passthrough; normalisation identity over the 1008 materialised per-cell
  ``response.txt`` files (user-directed test basis, N5 work unit §2), each
  verified byte-identical to its ledger ``output`` at point of use;
- failure-mode governance: deterministic aggregation (``failure_mode_summary``
  L324-372) over the full corpus and loud ValueError on any taxonomy drift
  (unknown container class / unknown failure class).

The Batch M corpus and its materialised cells are read-only evidence; no
Batch M artefact is modified.
"""

from __future__ import annotations

import json
from collections import Counter
from functools import lru_cache
from pathlib import Path
from typing import Any

import pytest

from chorais.runtime import parsing_robustness as pr
from chorais.runtime.output_conformance import conform_output, normalise_output
from chorais.runtime.structured_consumption import CONTAINER_CLASSES

RESULTS = Path(__file__).resolve().parent / "results"
BATCH_M = RESULTS / "HITL-3" / "Batch-M"
D6_DIR = BATCH_M / "materialisations-d6"
F_DIR = BATCH_M / "materialisations-f"
D6_LEDGER = D6_DIR / "corpus-m54d6.jsonl"
D6_ORACLE = D6_DIR / "output-format-m54d6.json"
F_LEDGERS = {
    "a": F_DIR / "model-a" / "corpus-m54f.jsonl",
    "b": F_DIR / "model-b" / "corpus-m54f.jsonl",
}
MATERIALISED_DIRS = {
    "d6": D6_DIR,
    "a": F_DIR / "model-a",
    "b": F_DIR / "model-b",
}

# Recorded F-2/F oracle — container distributions per accepted model
# (N3 contract §5 table, structured-consumption-contract.md L86-99; the
# label-style caveat L97 explains the md-light asymmetry between models).
F_CONTAINER_ORACLE = {
    "a": {
        "json": 147,
        "json-malformed": 7,
        "markdown-labelled": 146,
        "markdown-light": 10,
        "prose": 26,
    },
    "b": {
        "json": 165,
        "json-malformed": 2,
        "markdown-labelled": 131,
        "markdown-light": 1,
        "prose": 37,
    },
}
# Recorded repair-probe outcome over the F corpus (recovery-matrix-m54f.md:
# json-malformed partially_recoverable 6 a / 2 b, recoverable 1 a — probe
# total 1 of 9; model-b 0 of 2).
F_PROBE_ORACLE = {"a": 1, "b": 0}
# Failure-class distributions over corpus JSON-failure rows (N5 parse-failure
# taxonomy, work unit §7 Inference). First derived in session N.8; recorded
# here as suite constants and cross-checked in
# tests/results/HITL-3/Batch-N/n5-parsing-robustness-evidence.json.
F_FAILURE_CLASSES = {
    "a": {"unterminated-string": 4, "unbalanced-delimiters": 1, "invalid-syntax": 2},
    "b": {"invalid-syntax": 2},
}
D6_FAILURE_CLASSES = {
    "unterminated-string": 27,
    "unbalanced-delimiters": 15,
    "invalid-syntax": 1,
}
# D-6 done_reason distribution over ALL 340 ledger rows (failed rows carry
# raw_summary=None). Parity with output-format-m54d6.json "truncated"/
# "complete" counts (122/214).
D6_DONE_REASON_ALL: dict[str | None, int] = {"length": 122, "stop": 214, None: 4}
# The 4 failed rows (status="failed", no "output" key, block=None); each
# duplicates a (scenario, persona) combo that also has an ok row, so the 336
# materialised cells map 1:1 onto the 336 ok rows.
D6_FAILED_COMBOS = {
    ("Q3", "strategist"),
    ("Q4", "adversarial_critic"),
    ("Q4", "analyst"),
    ("Q4", "chaos_monkey"),
}


# ---------------------------------------------------------------------------
# Corpus helpers (read-only; cached)
# ---------------------------------------------------------------------------


def _done_reason(row: dict[str, Any]) -> str | None:
    """Corpus done_reason path: ``raw_summary.done_reason`` (failed: None)."""
    raw = row.get("raw_summary") or {}
    return raw.get("done_reason") if isinstance(raw, dict) else None


@lru_cache(maxsize=None)
def _ledger(path: Path) -> tuple[dict[str, Any], ...]:
    return tuple(
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    )


def _ok_rows(path: Path) -> list[dict[str, Any]]:
    return [row for row in _ledger(path) if row.get("status") == "ok"]


@lru_cache(maxsize=None)
def _d6_reports() -> tuple[tuple[dict[str, Any], Any], ...]:
    """(row, robustness_report) over the 336 D-6 ok rows."""
    return tuple(
        (row, pr.robustness_report(row["output"], done_reason=_done_reason(row)))
        for row in _ok_rows(D6_LEDGER)
    )


@lru_cache(maxsize=None)
def _d6_all_reports() -> tuple[tuple[dict[str, Any], Any], ...]:
    """(row, robustness_report) over ALL 340 D-6 rows (failed = edge inputs)."""
    return tuple(
        (row, pr.robustness_report(row.get("output", ""), done_reason=_done_reason(row)))
        for row in _ledger(D6_LEDGER)
    )


@lru_cache(maxsize=None)
def _f_reports(tag: str) -> tuple[tuple[dict[str, Any], Any], ...]:
    """(row, robustness_report) over the 336 accepted rows of model-a/b."""
    return tuple(
        (row, pr.robustness_report(row["output"], done_reason=_done_reason(row)))
        for row in _ok_rows(F_LEDGERS[tag])
    )


@lru_cache(maxsize=None)
def _materialised_cells(corpus_dir: Path) -> dict[tuple[str, str], str]:
    """(scenario, persona) -> response.txt text from the materialised cells."""
    cells: dict[tuple[str, str], str] = {}
    for cell in sorted(corpus_dir.glob("outputs.*/*/response.txt")):
        scenario = cell.parent.parent.name[len("outputs."):]
        cells[(scenario, cell.parent.name)] = cell.read_text(encoding="utf-8")
    return cells


def _d6_oracle() -> dict[str, Any]:
    return json.loads(D6_ORACLE.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# Recovery primitives
# ---------------------------------------------------------------------------


class TestRecoveryPrimitives:
    def test_unterminated_string_recovers_syntactically(self) -> None:
        # Closer-append completes the open string then the object: the
        # recovered document parses, with NO claim of producer intent
        # (semantic_guarantee is False at the report layer; module docstring).
        assert pr.recover_json('{"a": "b') == (True, {"a": "b"})

    def test_unbalanced_delimiters_recovers(self) -> None:
        assert pr.recover_json('{"a": [1, 2') == (True, {"a": [1, 2]})

    def test_invalid_syntax_never_recovers(self) -> None:
        assert pr.recover_json('{"a": }') == (False, None)

    def test_non_json_bodies_guarded(self) -> None:
        assert pr.recover_json("plain prose") == (False, None)
        assert pr.recover_json("") == (False, None)
        assert pr.recover_json("   \n ") == (False, None)
        assert pr.recover_json('{"a": 1}\ntrailing prose') == (False, None)

    def test_fenced_valid_body_recovers_by_parse(self) -> None:
        assert pr.recover_json('```json\n{"a": 1}\n```') == (True, {"a": 1})

    def test_unclosed_fence_not_recovered(self) -> None:
        assert pr.recover_json('```json\n{"x": 1\n``') == (False, None)

    def test_recover_json_deterministic(self) -> None:
        samples = ['{"a": "b', '{"a": [1, 2', '{"a": }', "prose", '```json\n{"x": 1\n``']
        for text in samples:
            assert pr.recover_json(text) == pr.recover_json(text)


# ---------------------------------------------------------------------------
# Parse-failure classification
# ---------------------------------------------------------------------------


class TestParseFailureClassification:
    def test_precedence_unterminated_string(self) -> None:
        # String still open AND opener unclosed: unterminated-string wins and
        # the detail discloses the additional unclosed opener(s).
        failure = pr.classify_parse_failure('{"a": "b', "json-malformed")
        assert failure is not None
        assert failure.failure_class == "unterminated-string"
        assert "string open at end of body" in failure.detail
        assert "1 unclosed opener(s) also present" in failure.detail

    def test_unbalanced_delimiters(self) -> None:
        failure = pr.classify_parse_failure('{"a": [1, 2', "json-malformed")
        assert failure is not None
        assert failure.failure_class == "unbalanced-delimiters"
        # Both the array AND its enclosing object are unclosed; innermost first.
        assert failure.detail == "2 unclosed opener(s): [{"

    def test_unbalanced_delimiters_single_opener(self) -> None:
        failure = pr.classify_parse_failure('{"a": 1', "json-malformed")
        assert failure is not None
        assert failure.failure_class == "unbalanced-delimiters"
        assert failure.detail == "1 unclosed opener(s): {"

    def test_invalid_syntax(self) -> None:
        failure = pr.classify_parse_failure('{"a": }', "json-malformed")
        assert failure is not None
        assert failure.failure_class == "invalid-syntax"
        assert failure.detail == (
            "delimiters balanced and strings closed; body still unparseable"
        )

    def test_only_failure_containers_classified(self) -> None:
        for container in ("json", "markdown-labelled", "markdown-light", "prose"):
            assert pr.classify_parse_failure('{"a": }', container) is None

    def test_truncated_container_classified(self) -> None:
        failure = pr.classify_parse_failure('{"a": 1, "b": "x', "json-truncated")
        assert failure is not None
        assert failure.failure_class == "unterminated-string"

    def test_to_dict_shape(self) -> None:
        failure = pr.classify_parse_failure('{"a": }', "json-malformed")
        assert failure is not None
        assert failure.to_dict()["failure_class"] == "invalid-syntax"
        assert set(failure.to_dict()) == {"failure_class", "detail"}


# ---------------------------------------------------------------------------
# F corpus replay (recorded oracle: N3 contract §5; recovery-matrix-m54f)
# ---------------------------------------------------------------------------


class TestFCorpusReplay:
    @pytest.mark.parametrize("tag", ["a", "b"])
    def test_container_distribution_matches_recorded_oracle(self, tag: str) -> None:
        reports = _f_reports(tag)
        assert len(reports) == 336
        dist = dict(sorted(Counter(rep.container for _, rep in reports).items()))
        assert dist == F_CONTAINER_ORACLE[tag]

    @pytest.mark.parametrize("tag", ["a", "b"])
    def test_no_truncated_rows_in_f_corpus(self, tag: str) -> None:
        # Recorded: json-truncated 0/0 in the F corpus (N3 contract §5 L86-99;
        # the F-2 truncation population is the separate natural-completion
        # corpus, excluded from the accepted 672).
        for _, rep in _f_reports(tag):
            assert rep.container != "json-truncated"

    @pytest.mark.parametrize("tag", ["a", "b"])
    def test_repair_probe_outcome_matches_recorded(self, tag: str) -> None:
        reports = _f_reports(tag)
        probe_ok = sum(1 for _, rep in reports if rep.recovery and rep.recovery.probe_ok)
        assert probe_ok == F_PROBE_ORACLE[tag]

    @pytest.mark.parametrize("tag", ["a", "b"])
    def test_all_malformed_rows_done_reason_stop(self, tag: str) -> None:
        for row, rep in _f_reports(tag):
            if rep.container == "json-malformed":
                assert _done_reason(row) == "stop"

    @pytest.mark.parametrize("tag", ["a", "b"])
    def test_failure_class_distribution(self, tag: str) -> None:
        reports = _f_reports(tag)
        dist = dict(
            sorted(
                Counter(
                    rep.parse_failure.failure_class
                    for _, rep in reports
                    if rep.parse_failure
                ).items()
            )
        )
        assert dist == F_FAILURE_CLASSES[tag]
        assert sum(dist.values()) == F_CONTAINER_ORACLE[tag]["json-malformed"]

    @pytest.mark.parametrize("tag", ["a", "b"])
    def test_probe_recovery_parity_on_every_row(self, tag: str) -> None:
        for row, rep in _f_reports(tag):
            if rep.recovery is not None:
                assert rep.container in pr.JSON_FAILURE_CONTAINERS
                assert rep.recovery.probe_ok == rep.projection.json_repair_probe_ok
                assert rep.recovery.recovered == rep.recovery.probe_ok
                assert rep.recovery.semantic_guarantee is False
                assert pr.recover_json(row["output"])[0] == rep.recovery.recovered
            else:
                assert rep.container not in pr.JSON_FAILURE_CONTAINERS


# ---------------------------------------------------------------------------
# D-6 recorded-oracle replay (output-format-m54d6.json)
# ---------------------------------------------------------------------------


class TestD6RecordedOracleReplay:
    def test_container_distribution_matches_recorded_oracle(self) -> None:
        reports = _d6_reports()
        assert len(reports) == 336
        dist = dict(sorted(Counter(rep.container for _, rep in reports).items()))
        assert dist == _d6_oracle()["container_d6"]

    def test_machine_readability_matches_recorded_oracle(self) -> None:
        oracle = _d6_oracle()["machine_readability"]
        pairs = _d6_reports()
        derived = {
            "strict_whole_body": sum(
                1 for _, rep in pairs if rep.projection.json_strict_parse_ok
            ),
            "prefix_parseable": sum(
                1 for _, rep in pairs if rep.projection.json_prefix_parse_ok
            ),
            "prefix_with_trailing_prose": sum(
                1 for _, rep in pairs if rep.projection.json_trailing_prose
            ),
            "prefix_parseable_complete": sum(
                1
                for row, rep in pairs
                if rep.projection.json_prefix_parse_ok and _done_reason(row) == "stop"
            ),
            "prefix_parseable_truncated": sum(
                1
                for row, rep in pairs
                if rep.projection.json_prefix_parse_ok and _done_reason(row) == "length"
            ),
            "json_truncated": sum(1 for _, rep in pairs if rep.container == "json-truncated"),
            "json_truncated_repair_probe_ok": sum(
                1 for _, rep in pairs if rep.recovery and rep.recovery.probe_ok
            ),
        }
        assert derived == oracle

    def test_container_x_done_reason_matches_recorded_oracle(self) -> None:
        oracle = _d6_oracle()["container_x_done_reason"]
        derived = dict(
            sorted(
                Counter(
                    f"{rep.container}|{_done_reason(row)}" for row, rep in _d6_reports()
                ).items()
            )
        )
        assert derived == oracle

    def test_done_reason_distribution_over_all_rows(self) -> None:
        dist = dict(Counter(_done_reason(row) for row in _ledger(D6_LEDGER)))
        assert dist == D6_DONE_REASON_ALL

    def test_failed_rows_are_empty_edge_inputs(self) -> None:
        failed = [row for row in _ledger(D6_LEDGER) if row.get("status") != "ok"]
        assert len(failed) == 4
        assert {(row["scenario"], row["persona"]) for row in failed} == D6_FAILED_COMBOS
        for row in failed:
            assert "output" not in row
            report = pr.robustness_report(row.get("output", ""), done_reason=_done_reason(row))
            assert report.container == "prose"
            assert report.edge_flags["empty"] is True
            assert report.parse_failure is None
            assert report.recovery is None

    def test_failure_class_distribution(self) -> None:
        dist = dict(
            sorted(
                Counter(
                    rep.parse_failure.failure_class
                    for _, rep in _d6_reports()
                    if rep.parse_failure
                ).items()
            )
        )
        assert dist == D6_FAILURE_CLASSES
        container_oracle = _d6_oracle()["container_d6"]
        assert sum(dist.values()) == (
            container_oracle["json-malformed"] + container_oracle["json-truncated"]
        )


# ---------------------------------------------------------------------------
# Edge conditions
# ---------------------------------------------------------------------------


class TestEdgeConditions:
    def test_empty_body(self) -> None:
        report = pr.robustness_report("")
        assert report.container == "prose"
        assert report.edge_flags["empty"] is True
        assert report.parse_failure is None
        assert report.recovery is None

    def test_whitespace_only_body(self) -> None:
        report = pr.robustness_report("  \n\t ")
        assert report.container == "prose"
        assert report.edge_flags["whitespace_only"] is True
        assert report.edge_flags["empty"] is False

    def test_control_bytes_flagged(self) -> None:
        report = pr.robustness_report("analysis\x07complete")
        assert report.container == "prose"
        assert report.edge_flags["control_bytes"] is True

    def test_newline_and_tab_are_not_control_bytes(self) -> None:
        report = pr.robustness_report("line one\nline two\tend")
        assert report.edge_flags["control_bytes"] is False

    def test_done_reason_both_ways_pin(self) -> None:
        # N3 contract §5 L99: without done_reason an unparseable JSON body
        # classifies json-malformed; with done_reason="length" the same body
        # classifies json-truncated. The failure class is identical both ways.
        body = '{"a": 1, "b": "x'
        with_dr = pr.robustness_report(body, done_reason="length")
        without = pr.robustness_report(body)
        assert with_dr.container == "json-truncated"
        assert with_dr.truncated is True
        assert without.container == "json-malformed"
        assert without.malformed is True
        assert with_dr.parse_failure is not None
        assert without.parse_failure is not None
        assert with_dr.parse_failure.failure_class == "unterminated-string"
        assert without.parse_failure.failure_class == "unterminated-string"

    def test_json_with_trailing_prose_has_no_failure_layer(self) -> None:
        report = pr.robustness_report('{"a": 1}\ntrailing prose')
        assert report.container == "json"
        assert report.parse_failure is None
        assert report.recovery is None

    def test_fenced_flag_from_projection(self) -> None:
        report = pr.robustness_report('```json\n{"x": 1}\n```')
        assert report.container == "json"
        assert report.edge_flags["fenced"] is True

    def test_unclosed_fence_classifies_and_flags(self) -> None:
        # An unclosed fence (two trailing backticks) leaves the body
        # unparseable: json-malformed, fenced flag set, no recovery.
        report = pr.robustness_report('```json\n{"x": 1\n``')
        assert report.container == "json-malformed"
        assert report.edge_flags["fenced"] is True
        assert report.parse_failure is not None
        assert report.parse_failure.failure_class == "unbalanced-delimiters"
        assert report.recovery is not None
        assert report.recovery.recovered is False

    def test_totality_and_determinism(self) -> None:
        samples = [
            "",
            "  \n ",
            '{"a": "b',
            '{"a": [1, 2',
            '{"a": }',
            '```json\n{"x": 1\n```',
            '{"a": 1}\ntrailing prose',
            "plain prose",
            "ctrl\x07char",
            "```json\n{\"a\": 1}\n```",
        ]
        for text in samples:
            first = pr.robustness_report(text, done_reason="length").to_dict()
            second = pr.robustness_report(text, done_reason="length").to_dict()
            assert first == second


# ---------------------------------------------------------------------------
# Consumer composition (N3 -> N4 -> N5 pipeline)
# ---------------------------------------------------------------------------


class TestConsumerComposition:
    def test_projection_passthrough_on_d6_corpus(self) -> None:
        for row, rep in _d6_reports():
            n4 = conform_output(row["output"], done_reason=_done_reason(row))
            assert rep.projection.to_dict() == n4.projection.to_dict()
            assert rep.normalised == n4.normalised
            assert rep.malformed == n4.malformed

    def test_failure_layer_applies_exactly_on_failure_containers(self) -> None:
        for row, rep in _d6_reports():
            if rep.container in pr.JSON_FAILURE_CONTAINERS:
                assert rep.parse_failure is not None
                assert rep.recovery is not None
                assert rep.recovery.probe_ok == rep.projection.json_repair_probe_ok
            else:
                assert rep.parse_failure is None
                assert rep.recovery is None

    def test_normalisation_identity_over_materialised_cells(self) -> None:
        # User-directed test basis (N5 work unit §2, session N.8): the Batch M
        # materialised per-cell response.txt files. Each cell is verified
        # byte-identical (utf-8 decode equality) to its ledger output, then
        # the N4 normalisation reference is proven the identity over it.
        total = 0
        for corpus, ledger in (
            ("d6", D6_LEDGER),
            ("a", F_LEDGERS["a"]),
            ("b", F_LEDGERS["b"]),
        ):
            cells = _materialised_cells(MATERIALISED_DIRS[corpus])
            ok_by_key = {
                (row["scenario"], row["persona"]): row for row in _ok_rows(ledger)
            }
            assert len(cells) == 336
            assert len(ok_by_key) == 336
            assert set(cells) == set(ok_by_key)
            for key, text in cells.items():
                row = ok_by_key[key]
                assert text == row["output"]
                assert normalise_output(text) == text
                report = pr.robustness_report(text, done_reason=_done_reason(row))
                assert report.normalised == text
                assert report.to_dict()["normalised_equivalent"] is True
                total += 1
        assert total == 1008

    def test_declared_fields_passthrough(self) -> None:
        text = '{"persona_id": "critic@1.0.0", "verdict": "approve"}'
        fields: dict[str, Any] = {"persona_id": {}, "verdict": {}}
        report = pr.robustness_report(text, declared_fields=fields)
        n4 = conform_output(text, declared_fields=fields)
        assert report.projection.to_dict() == n4.projection.to_dict()
        assert report.projection.declared_fields != ()
        assert report.container == "json"
        assert report.parse_failure is None

    def test_declared_fields_on_failure_row(self) -> None:
        body = '{"persona_id": "critic@1.0.0", "verdict": "appr'
        report = pr.robustness_report(body, declared_fields={"persona_id": {}}, done_reason="length")
        assert report.container == "json-truncated"
        assert report.recovery is not None
        assert report.recovery.semantic_guarantee is False


# ---------------------------------------------------------------------------
# Failure-mode governance
# ---------------------------------------------------------------------------


class TestFailureModeGovernance:
    def _full_corpus_reports(self) -> list[Any]:
        reports = [rep for _, rep in _d6_all_reports()]
        for tag in ("a", "b"):
            reports.extend(rep for _, rep in _f_reports(tag))
        return reports

    def test_full_corpus_summary(self) -> None:
        summary = pr.failure_mode_summary(self._full_corpus_reports())
        assert summary.reports == 1012
        assert summary.containers == {
            "json": 423,
            "json-malformed": 13,
            "json-truncated": 39,
            "markdown-labelled": 420,
            "markdown-light": 20,
            "prose": 97,
        }
        assert summary.malformed == 52
        assert summary.truncated == 39
        assert summary.failures == {
            "invalid-syntax": 5,
            "unbalanced-delimiters": 16,
            "unterminated-string": 31,
        }
        assert sum(summary.failures.values()) == summary.malformed
        assert summary.recovery_probe_ok == 30
        assert summary.recovery_recovered == 30
        assert set(summary.containers) <= set(CONTAINER_CLASSES)

    def test_summary_accepts_mapping_input(self) -> None:
        reports = [rep for _, rep in _d6_reports()[:50]]
        from_objects = pr.failure_mode_summary(reports)
        from_mappings = pr.failure_mode_summary([rep.to_dict() for rep in reports])
        assert from_objects.to_dict() == from_mappings.to_dict()

    def test_unknown_container_raises_loudly(self) -> None:
        with pytest.raises(ValueError, match="unknown container class"):
            pr.failure_mode_summary([{"container": "bogus"}])

    def test_unknown_failure_class_raises_loudly(self) -> None:
        with pytest.raises(ValueError, match="unknown parse-failure class"):
            pr.failure_mode_summary(
                [
                    {
                        "container": "json-malformed",
                        "parse_failure": {"failure_class": "weird", "detail": "x"},
                    }
                ]
            )

    def test_summary_deterministic(self) -> None:
        first = pr.failure_mode_summary(self._full_corpus_reports()).to_dict()
        second = pr.failure_mode_summary(self._full_corpus_reports()).to_dict()
        assert first == second