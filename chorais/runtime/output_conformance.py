"""Output conformance (HITL-3 Batch N, unit N4): read-only conformance
reporting over production cognition outputs.

Posture (evidence-derived; work unit
.fugue/history/HITL-3/Batch-N/work-units/N4-work-unit.md):

- Consumer-side, observational-only (ruling C-2 — never enforced): nothing on
  the certified execution path imports this module; conformance reporting never
  gates, blocks, rejects, or alters execution output.
- Output normalisation is pinned AS-OBSERVED: ``normalise_output`` is the
  canonical consumer-side reference for the in-process normalisation semantics
  of ``PersonaExecutor._normalize_response`` (``chorais/runtime/persona_executor.py``
  L1226-1239 — str passthrough; dict first-str among output/text/result; else
  canonical JSON ``sort_keys=True``; list canonical JSON; None -> ""; else
  ``str()``). The provider-side normalisation gate
  (``provider_runtime._normalize_response``, ``chorais/runtime/provider_runtime.py``
  L192-220) raises ``ProviderMalformedResponseRuntimeError`` loudly and is
  documented, not reimplemented. Neither certified site is modified (work unit
  §8; any runtime change requires authority).
- Contract conformance: ``check_provider_response_contract`` reports the
  D-M5.3 output contract shape (``cognition/engine/runtime.py`` L279-318,
  loud validation M-S9) observationally — the runtime gate remains the single
  loud enforcement authority.
- Governance metadata conformance: ``check_governance_envelope`` reports
  carriage conformance against the canonical X.9 context envelope family
  (``chorais/governance_metadata_family.py`` ``ADMISSION_CONTEXT_ENVELOPE_FIELDS``
  L65-70): every present field non-legacy, and an authored envelope carries an
  authoritative ``governance_schema_version``. Legacy-field detection is
  delegated to the family module's own authority
  (``find_legacy_governance_fields``, L29-30).
- Declared-field conformance composes the N3 adoption surface
  (``chorais/runtime/structured_consumption.py``) with the Batch M derivation
  verbatim (per-(persona, scenario) D-6 IO contract -> declared fields ->
  M.5.4.B classification — ``m5s4f-natural-completion.py`` L1155-1169); the
  recorded oracle is
  ``tests/results/HITL-3/Batch-M/materialisations-f/conformance-m54f.json``
  (models counts; its ``d6_baseline`` block is a comparison reference point,
  not the replay target).
- Determinism: pure functions of inputs; sorted-key outputs; no wall-clock,
  no randomness. Totality: conformance reporting never raises on output text
  content (the normalisation reference mirrors its site verbatim, including
  the canonical-JSON fallback's behaviour on non-serialisable values).

Known asymmetry (recorded, not altered — work unit §9 R5/§8): the in-process
canonical-JSON fallback omits ``default=str`` (``persona_executor.py`` L1234)
while the delegation output convention includes it (L1021-1023).
"""

from __future__ import annotations

import json
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from typing import Any

from chorais.governance_metadata_family import (
    CANONICAL_GOVERNANCE_SCHEMA_VERSION,
    ADMISSION_CONTEXT_ENVELOPE_FIELDS,
    find_legacy_governance_fields,
)
from chorais.runtime.structured_consumption import (
    StructuredProjection,
    classify_field,
    extract_structured,
)

__all__ = [
    "CANONICAL_OUTPUT_KEYS",
    "DM53_CONTRACT_FIELDS",
    "DM53_PROVIDER_FIELDS",
    "GOVERNANCE_ENVELOPE_FIELDS",
    "ConformanceTotals",
    "ContractShapeReport",
    "EnvelopeReport",
    "OutputConformanceReport",
    "check_governance_envelope",
    "check_provider_response_contract",
    "classify_declared_fields",
    "conform_output",
    "normalise_output",
    "summarise_field_conformance",
]

# Canonical output keys of the in-process normalisation site
# (chorais/runtime/persona_executor.py L1230), in probe order.
CANONICAL_OUTPUT_KEYS = ("output", "text", "result")

# D-M5.3 output contract (cognition/engine/runtime.py L279-318):
# {"output": str, "provider": {"provider_name": non-empty str,
#                              "model_name": str|None, "metadata": dict}}.
DM53_CONTRACT_FIELDS = ("output", "provider")
DM53_PROVIDER_FIELDS = ("provider_name", "model_name", "metadata")

# Canonical X.9 context envelope family (alias of the family module's tuple —
# same object, no drift).
GOVERNANCE_ENVELOPE_FIELDS = ADMISSION_CONTEXT_ENVELOPE_FIELDS


def normalise_output(response: Any) -> str:
    """Reference implementation of the as-observed in-process normalisation
    semantics (``PersonaExecutor._normalize_response``,
    chorais/runtime/persona_executor.py L1226-1239).

    Mirrors the site verbatim — including the canonical-JSON fallback's
    behaviour on non-JSON-serialisable values (the recorded ``default=str``
    asymmetry, work unit §9 R5). The validation suite proves equivalence
    against the real runtime method; this module never replaces the site.
    """
    if isinstance(response, str):
        return response
    if isinstance(response, dict):
        for key in CANONICAL_OUTPUT_KEYS:
            value = response.get(key)
            if isinstance(value, str):
                return value
        return json.dumps(response, sort_keys=True)
    if isinstance(response, list):
        return json.dumps(response, sort_keys=True)
    if response is None:
        return ""
    return str(response)


@dataclass(frozen=True, slots=True)
class ContractShapeReport:
    """Observational D-M5.3 provider-response contract shape report."""

    ok: bool
    violations: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {"ok": self.ok, "violations": list(self.violations)}


def check_provider_response_contract(response: Any) -> ContractShapeReport:
    """Report the D-M5.3 output contract shape of a provider payload
    (cognition/engine/runtime.py L279-318).

    Contract: top-level mapping with ``output`` (str) and ``provider``
    (mapping with ``provider_name`` non-empty str, ``model_name`` str|None,
    ``metadata`` mapping). The runtime enforces this shape loudly (M-S9);
    this check is observational and never raises for shape issues — a
    non-mapping input is reported as a violation, not an exception.
    """
    violations: list[str] = []
    if not isinstance(response, Mapping):
        return ContractShapeReport(ok=False, violations=("response:not-a-mapping",))
    if not isinstance(response.get("output"), str):
        violations.append("output:expected-str")
    provider = response.get("provider")
    if not isinstance(provider, Mapping):
        violations.append("provider:expected-mapping")
    else:
        provider_name = provider.get("provider_name")
        if not isinstance(provider_name, str) or not provider_name:
            violations.append("provider.provider_name:expected-non-empty-str")
        model_name = provider.get("model_name")
        if model_name is not None and not isinstance(model_name, str):
            violations.append("provider.model_name:expected-str-or-none")
        if not isinstance(provider.get("metadata"), Mapping):
            violations.append("provider.metadata:expected-mapping")
    return ContractShapeReport(ok=not violations, violations=tuple(violations))


@dataclass(frozen=True, slots=True)
class EnvelopeReport:
    """Observational governance-envelope conformance report (canonical X.9
    context family)."""

    governed: bool
    fields_present: tuple[str, ...]
    legacy_fields: tuple[str, ...]
    schema_version_present: bool
    canonical_schema_version: bool
    ok: bool

    def to_dict(self) -> dict[str, Any]:
        return {
            "governed": self.governed,
            "fields_present": list(self.fields_present),
            "legacy_fields": list(self.legacy_fields),
            "schema_version_present": self.schema_version_present,
            "canonical_schema_version": self.canonical_schema_version,
            "ok": self.ok,
        }


def check_governance_envelope(metadata: Mapping[str, Any] | None) -> EnvelopeReport:
    """Report carriage conformance of a ``governanceMetadata`` envelope against
    the canonical X.9 context family (governance_metadata_family.py L65-70).

    Conformance semantics (evidence-derived):

    - an absent/empty envelope is reported as not governed — the CR-08 posture:
      ungoverned delegated execution refuses loudly
      (tests/test_hitl_3_batch_m_m5s3_provider_execution.py L744-759);
    - every present field must be non-legacy (family-module authority,
      ``find_legacy_governance_fields`` L29-30; LEGACY_GOVERNANCE_FIELDS L16-26);
    - an authored envelope carries an authoritative ``governance_schema_version``
      (``build_context_governance_envelope`` authors nothing without one —
      governance_metadata_family.py L87-106); fields are projected only when
      non-empty, so a conformant envelope may legitimately omit optional
      canonical fields (e.g. ``posture_ref``).
    """
    mapping = dict(metadata) if isinstance(metadata, Mapping) else {}
    governed = bool(mapping)
    present = tuple(f for f in ADMISSION_CONTEXT_ENVELOPE_FIELDS if mapping.get(f))
    legacy = tuple(find_legacy_governance_fields(mapping))
    schema_version = mapping.get("governance_schema_version")
    schema_present = isinstance(schema_version, str) and bool(schema_version.strip())
    canonical = schema_version == CANONICAL_GOVERNANCE_SCHEMA_VERSION
    ok = governed and not legacy and schema_present
    return EnvelopeReport(
        governed=governed,
        fields_present=present,
        legacy_fields=legacy,
        schema_version_present=schema_present,
        canonical_schema_version=canonical,
        ok=ok,
    )


def classify_declared_fields(
    text: str,
    fields_meta: Mapping[str, Any],
) -> list[dict[str, Any]]:
    """Declared-field classification over an IO-contract ``fields`` mapping —
    the Batch M derivation step transposed verbatim
    (m5s4f-natural-completion.py L1155-1169): per declared field, classify with
    ``declared_type`` from the contract and ``labels`` bound to the declared
    field-name list (observational — ruling C-2, never enforced).
    """
    names = list(fields_meta)
    return [
        classify_field(
            text,
            name,
            declared_type=(fields_meta.get(name) or {}).get("declared_type", ""),
            labels=names,
        )
        for name in names
    ]


@dataclass(frozen=True, slots=True)
class ConformanceTotals:
    """Rollup of declared-field classifications (M.5.4.B present/partial/absent)."""

    present: int = 0
    partial: int = 0
    absent: int = 0

    @property
    def observations(self) -> int:
        return self.present + self.partial + self.absent

    def to_dict(self) -> dict[str, Any]:
        return {
            "present": self.present,
            "partial": self.partial,
            "absent": self.absent,
            "observations": self.observations,
        }


def summarise_field_conformance(
    records: Iterable[Mapping[str, Any]],
) -> ConformanceTotals:
    """Roll up declared-field classification records (as produced by
    ``classify_field`` / ``classify_declared_fields``). An unrecognised
    classification raises loudly — the rollup accepts classifier output only.
    """
    counts = {"present": 0, "partial": 0, "absent": 0}
    for record in records:
        classification = record["classification"]
        if classification not in counts:
            raise ValueError(f"unknown classification: {classification!r}")
        counts[classification] += 1
    return ConformanceTotals(
        present=counts["present"],
        partial=counts["partial"],
        absent=counts["absent"],
    )


@dataclass(frozen=True, slots=True)
class OutputConformanceReport:
    """Consumer-facing output-conformance report (observational — ruling C-2).

    Composes the N3 structured projection with the N4 conformance checks.
    Total: produced for any output text without raising on content.
    """

    output: str
    normalised: str
    projection: StructuredProjection
    contract_shape: ContractShapeReport | None = None
    envelope: EnvelopeReport | None = None

    @property
    def malformed(self) -> bool:
        return self.projection.container in ("json-malformed", "json-truncated")

    @property
    def truncated(self) -> bool:
        return self.projection.container == "json-truncated"

    @property
    def field_counts(self) -> dict[str, int]:
        return dict(self.projection.field_counts)

    def to_dict(self) -> dict[str, Any]:
        return {
            "output": self.output,
            "normalised": self.normalised,
            "normalised_equivalent": self.normalised == self.output,
            "projection": self.projection.to_dict(),
            "contract_shape": (
                self.contract_shape.to_dict() if self.contract_shape else None
            ),
            "envelope": self.envelope.to_dict() if self.envelope else None,
            "malformed": self.malformed,
        }


def conform_output(
    output: str,
    *,
    declared_fields: Mapping[str, Any] | Sequence[str] | None = None,
    done_reason: str | None = None,
    provider_payload: Any = None,
    governance_metadata: Mapping[str, Any] | None = None,
) -> OutputConformanceReport:
    """Compose the N3 structured projection with the N4 conformance checks.

    Observational only: never raises on output content, never gates, never
    alters the output. ``declared_fields``/``done_reason`` pass through to the
    N3 extraction (declared-field classification runs only when supplied).
    ``provider_payload`` (when the consumer holds the provider payload dict) is
    checked against the D-M5.3 contract shape; ``governance_metadata`` (when
    the consumer holds the carriage envelope) is checked against the canonical
    X.9 context family.
    """
    projection = extract_structured(output, declared_fields, done_reason)
    return OutputConformanceReport(
        output=output,
        normalised=normalise_output(output),
        projection=projection,
        contract_shape=(
            check_provider_response_contract(provider_payload)
            if provider_payload is not None
            else None
        ),
        envelope=(
            check_governance_envelope(governance_metadata)
            if governance_metadata is not None
            else None
        ),
    )