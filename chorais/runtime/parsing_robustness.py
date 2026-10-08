"""N5 parsing robustness — consumer-side observational recovery layer.

Batch N work unit N5 (Parsing Robustness) under the HITL-3 programme, Fugue
governance framework (work unit: conversation_history/HITL-3/Batch-N/
N5-work-unit.md). Consumer-side, observational-only: this module composes the
N3 structured-consumption projection (classification, repair probe) and the
N4 conformance flags into a robustness report over production cognition
output text. Nothing on the Batch-M-certified execution path imports this
module; reporting never gates, blocks, rejects, or alters execution output
(ruling C-2 lineage — annotated, never enforced).

Posture (binding, work unit §2):

- **Consumer-side observational layer.** The N3 repair probe is an
  observational heuristic whose result is "reported, never used to extract or
  recover content (N5 owns recovery behaviour)" (structured_consumption.py
  L104-109; N3 contract §7; N4 contract §9 NG3). This module delivers that
  recovery behaviour consumer-side: the balance-aware closer-append
  construction is *applied* to consumer-held text and the outcome reported.
- **Recovery is syntactic viability only.** A successful closer-append parse
  proves the completed body parses as JSON; it makes NO claim that the
  recovered document equals producer intent. Mid-object cuts lose trailing
  content and Batch M recorded that "repairability of truncated JSON bodies
  is bounded" (tests/results/HITL-3/Batch-M/materialisations-d6/
  output-format-m54d6.md §5 L88-91). ``RecoveryOutcome.semantic_guarantee``
  is always ``False``; no recovered value is ever applied to execution.
- **Failure-mode governance is deterministic reporting.** Parse failures are
  classified by a precedence taxonomy derived from the same structural scan
  the probe performs; corpora are summarised deterministically. Enforcement
  remains the runtime's loud gates (m5s3 dark precedent; N4 contract §6).

Provenance:

- Classification/repair-probe origin: m5s4d6-output-format-analysis.py
  L47-144, ported verbatim into the N3 module (structured_consumption.py).
- Conformance flags: N4 ``conform_output`` (output_conformance.py L326-359).
- Recorded oracles: the accepted F corpus (672 rows — 9 malformed, 1
  repair-probe-ok; N3 contract §5 table) and the recorded D-6 analysis
  (output-format-m54d6.json ``container_d6`` / ``machine_readability``:
  39 truncated, 29 repair-probe-ok). Corpus replays must reproduce these
  exactly; deltas are contradictions to surface, never absorb (N-S6).
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Iterable, Mapping

from chorais.runtime.structured_consumption import (
    CONTAINER_CLASSES,
    StructuredProjection,
    strip_fences,
)
from chorais.runtime.output_conformance import conform_output

__all__ = [
    "FAILURE_CLASSES",
    "JSON_FAILURE_CONTAINERS",
    "ParseFailure",
    "RecoveryOutcome",
    "RobustnessReport",
    "FailureModeSummary",
    "classify_parse_failure",
    "recover_json",
    "robustness_report",
    "failure_mode_summary",
]

# Containers whose JSON body failed to parse (N4 malformed predicate,
# output-conformance-contract.md §4 L80 — parity asserted by the suite).
JSON_FAILURE_CONTAINERS = ("json-malformed", "json-truncated")

# Parse-failure taxonomy (work unit §7 Inference): deterministic classes
# computable from the same structural scan the N3 repair probe performs.
# Precedence: unterminated-string > unbalanced-delimiters > invalid-syntax.
# ``empty`` is an edge condition (edge_flags), not a failure class: an empty
# body never reaches the JSON-failure containers (it classifies prose).
FAILURE_CLASSES = (
    "unterminated-string",
    "unbalanced-delimiters",
    "invalid-syntax",
)


@dataclass(frozen=True, slots=True)
class ParseFailure:
    """Classification of why a JSON body failed to parse (observational)."""

    failure_class: str
    detail: str

    def to_dict(self) -> dict[str, str]:
        return {"failure_class": self.failure_class, "detail": self.detail}


@dataclass(frozen=True, slots=True)
class RecoveryOutcome:
    """Syntactic recovery viability of a failed JSON body (no semantic claim).

    ``probe_ok`` echoes the N3 repair-probe outcome
    (``StructuredProjection.json_repair_probe_ok``); ``recovered`` reports
    whether this module's closer-append construction parsed a document. The
    construction is the probe's own (m5s4d6-output-format-analysis.py
    L81-109), so the two agree by construction — the suite asserts parity.
    """

    probe_ok: bool
    recovered: bool
    doc: Any | None
    keys: tuple[str, ...]
    method: str
    semantic_guarantee: bool

    def to_dict(self) -> dict[str, Any]:
        return {
            "probe_ok": self.probe_ok,
            "recovered": self.recovered,
            "doc": self.doc,
            "keys": list(self.keys),
            "method": self.method,
            "semantic_guarantee": self.semantic_guarantee,
        }


def _delimiter_scan(body: str) -> tuple[list[str], bool]:
    """Structural scan (same automaton as the N3 repair probe,
    m5s4d6-output-format-analysis.py L83-101): returns (unclosed openers
    outermost-last, in_string)."""
    stack: list[str] = []
    in_str = False
    esc = False
    for ch in body:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        elif ch == '"':
            in_str = True
        elif ch in "{[":
            stack.append(ch)
        elif ch in "}]":
            if stack:
                stack.pop()
    return stack, in_str


def classify_parse_failure(text: str, container: str) -> ParseFailure | None:
    """Classify why the JSON body of ``text`` failed to parse (or None).

    Applies only to the JSON-failure containers (json-malformed /
    json-truncated); every other container is failure-free by definition and
    returns None. Deterministic precedence: unterminated-string (a string was
    still open at end of body) > unbalanced-delimiters (openers were never
    closed) > invalid-syntax (balanced and string-closed yet unparseable).
    """
    if container not in JSON_FAILURE_CONTAINERS:
        return None
    body = strip_fences(text).lstrip()
    stack, in_str = _delimiter_scan(body)
    if in_str:
        detail = "string open at end of body"
        if stack:
            detail += f"; {len(stack)} unclosed opener(s) also present"
        return ParseFailure("unterminated-string", detail)
    if stack:
        return ParseFailure(
            "unbalanced-delimiters",
            f"{len(stack)} unclosed opener(s): {''.join(reversed(stack))}",
        )
    return ParseFailure(
        "invalid-syntax",
        "delimiters balanced and strings closed; body still unparseable",
    )


def recover_json(text: str) -> tuple[bool, Any | None]:
    """Attempt syntactic recovery of a failed JSON body via closer-append.

    Applies the balance-aware closer-append construction (the N3 repair
    probe's own repair, m5s4d6-output-format-analysis.py L81-109) to the
    fence-stripped body and parses the candidate. Returns
    ``(recovered, document)``. Syntactic viability ONLY — success proves the
    completed body parses as JSON and nothing more (see module docstring).
    Non-JSON bodies (not starting with ``{``/``[``) are never recovered.
    """
    body = strip_fences(text).lstrip()
    if not body.startswith(("{", "[")):
        return False, None
    stack, in_str = _delimiter_scan(body)
    candidate = body + ('"' if in_str else "")
    closers = "".join("}" if c == "{" else "]" for c in reversed(stack))
    for tail in (closers, "\n" + closers):
        try:
            return True, json.loads(candidate + tail)
        except Exception:
            continue
    return False, None


@dataclass(frozen=True, slots=True)
class RobustnessReport:
    """Consumer-facing parsing-robustness report (observational — C-2).

    Composes the N4 conformance report (which embeds the N3 projection) with
    the N5 failure/recovery layer. Total: produced for any str input without
    raising on content. Deterministic: pure function of the inputs.
    """

    output: str
    normalised: str
    container: str
    projection: StructuredProjection
    parse_failure: ParseFailure | None
    recovery: RecoveryOutcome | None
    edge_flags: dict[str, bool] = field(default_factory=dict)

    @property
    def malformed(self) -> bool:
        return self.container in JSON_FAILURE_CONTAINERS

    @property
    def truncated(self) -> bool:
        return self.container == "json-truncated"

    def to_dict(self) -> dict[str, Any]:
        return {
            "output": self.output,
            "normalised": self.normalised,
            "normalised_equivalent": self.normalised == self.output,
            "container": self.container,
            "malformed": self.malformed,
            "truncated": self.truncated,
            "projection": self.projection.to_dict(),
            "parse_failure": self.parse_failure.to_dict() if self.parse_failure else None,
            "recovery": self.recovery.to_dict() if self.recovery else None,
            "edge_flags": dict(self.edge_flags),
        }


def robustness_report(
    output: str,
    *,
    declared_fields: Mapping[str, Any] | Iterable[str] | None = None,
    done_reason: str | None = None,
) -> RobustnessReport:
    """Compose the N4 conformance report with the N5 robustness layer.

    ``output`` is consumer-held provider output text (str — consumers holding
    non-str values normalise first via the N4 ``normalise_output``).
    ``declared_fields``/``done_reason`` pass through to the N3 extraction.
    Observational only: never raises on content, never gates, never alters
    the output. The failure/recovery layer applies exactly when the N3
    classifier placed the body in a JSON-failure container (the only case in
    which the N3 probe result is computed).
    """
    n4 = conform_output(output, declared_fields=declared_fields, done_reason=done_reason)
    projection = n4.projection
    parse_failure: ParseFailure | None = None
    recovery: RecoveryOutcome | None = None
    if projection.container in JSON_FAILURE_CONTAINERS:
        parse_failure = classify_parse_failure(output, projection.container)
        recovered, doc = recover_json(output)
        keys = tuple(sorted(doc.keys())) if isinstance(doc, dict) else ()
        recovery = RecoveryOutcome(
            probe_ok=projection.json_repair_probe_ok,
            recovered=recovered,
            doc=doc,
            keys=keys,
            method="balance-aware-closer-append",
            semantic_guarantee=False,
        )
    edge_flags = {
        "empty": output == "",
        "whitespace_only": output != "" and not output.strip(),
        "control_bytes": any(ord(ch) < 32 and ch not in "\n\t\r" for ch in output),
        "fenced": projection.fenced,
    }
    return RobustnessReport(
        output=output,
        normalised=n4.normalised,
        container=projection.container,
        projection=projection,
        parse_failure=parse_failure,
        recovery=recovery,
        edge_flags=edge_flags,
    )


@dataclass(frozen=True, slots=True)
class FailureModeSummary:
    """Deterministic failure-mode aggregation over robustness reports.

    Failure-mode governance deliverable (charter): counts by container, by
    parse-failure class, and recovery outcomes. Built only from well-formed
    reports; unknown container or failure classes raise loudly (taxonomy
    drift must surface, never pass silently).
    """

    reports: int
    containers: dict[str, int]
    malformed: int
    truncated: int
    failures: dict[str, int]
    recovery_probe_ok: int
    recovery_recovered: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "reports": self.reports,
            "containers": dict(self.containers),
            "malformed": self.malformed,
            "truncated": self.truncated,
            "failures": dict(self.failures),
            "recovery_probe_ok": self.recovery_probe_ok,
            "recovery_recovered": self.recovery_recovered,
        }


def failure_mode_summary(
    reports: Iterable[RobustnessReport | Mapping[str, Any]],
) -> FailureModeSummary:
    """Aggregate robustness reports (or their ``to_dict()`` mappings).

    Accepts either :class:`RobustnessReport` objects or JSON-ready mappings
    carrying at least ``container`` (as produced by ``to_dict()``); missing
    ``malformed``/``truncated``/``parse_failure``/``recovery`` keys are
    derived from ``container`` deterministically. Raises ValueError on any
    container outside ``CONTAINER_CLASSES`` or failure class outside
    ``FAILURE_CLASSES``.
    """
    containers: Counter[str] = Counter()
    failures: Counter[str] = Counter()
    malformed = truncated = probe_ok = recovered = 0
    total = 0
    for report in reports:
        data = report.to_dict() if isinstance(report, RobustnessReport) else dict(report)
        container = data["container"]
        if container not in CONTAINER_CLASSES:
            raise ValueError(f"unknown container class: {container!r}")
        total += 1
        containers[container] += 1
        malformed += bool(data.get("malformed", container in JSON_FAILURE_CONTAINERS))
        truncated += bool(data.get("truncated", container == "json-truncated"))
        parse_failure = data.get("parse_failure")
        if parse_failure:
            failure_class = (
                parse_failure["failure_class"]
                if isinstance(parse_failure, Mapping)
                else parse_failure.failure_class
            )
            if failure_class not in FAILURE_CLASSES:
                raise ValueError(f"unknown parse-failure class: {failure_class!r}")
            failures[failure_class] += 1
        recovery = data.get("recovery")
        if recovery:
            is_mapping = isinstance(recovery, Mapping)
            probe_ok += bool(recovery["probe_ok"] if is_mapping else recovery.probe_ok)
            recovered += bool(recovery["recovered"] if is_mapping else recovery.recovered)
    return FailureModeSummary(
        reports=total,
        containers=dict(sorted(containers.items())),
        malformed=malformed,
        truncated=truncated,
        failures=dict(sorted(failures.items())),
        recovery_probe_ok=probe_ok,
        recovery_recovered=recovered,
    )