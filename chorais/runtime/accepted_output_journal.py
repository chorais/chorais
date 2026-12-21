"""EMR-I accepted-output journal (S-1 execution-scoped in-memory storage).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-CERTIFIED-SURFACE-AND-STORAGE-
DETERMINATION-01 (§3, §5.2 surface 2, §9, §10). Predecessor assessment:
AUTHORITY-CHORAIS-MVP-ER-01-EXECUTION-MEMORY-REPLAY-GAP-ASSESSMENT-01.

Scope of this module — and nothing more:

* An execution-scoped, in-memory record of ACCEPTED persona outputs, written
  additively at the existing accepted-result boundary in
  ``stage_executor.py`` (S-1 storage determination).
* Each record preserves the accepted typed value (opaque text or the parsed
  structured document), the stable identity of the originating execution,
  stage, invocation, persona, inputs and schema, integrity information
  (canonical-JSON digest) and governance/provenance attribution.
* Journal lifetime is the process lifetime until an explicit
  ``release_execution`` call. No durable side effect is performed: this is
  not a persistence backend (S-2 durable file-backed storage remains
  RESERVED, separately commissionable) and not a recovery or checkpoint
  facility (ADR-0162 recovery remains separately governed).

Explicit exclusions (determination §5.2):

* No second stage executor, no second WS-3 binding resolver, no replay
  engine, no checkpoint facility, no recovery mechanism.

EMR-II boundary: the ``lookup`` API exists so the write-side acceptance
tests (EMJ-R01-style retrieval verification and the mutation-isolation
contract) can be evidenced. It is deliberately NOT wired into
``replay_harness.py`` or ``replay_contract.py`` — read-side replay
consumption is EMR-II and is NOT authorised to commence under the EMR-I
determination. Replay remains unchanged.

Duplicate contract (determination §3.2, explicitly specified):

* An identical record — the same identity tuple AND the same output digest —
  is an idempotent no-op returning the existing record.
* A conflicting record — the same identity tuple with a different output
  digest — raises ``JournalConflictError`` (fail-explicit; no silent
  overwrite, ever).

Execution isolation (EMJ-S01): journals are held in a module-level registry
keyed by ``(execution_id, owner_instance)``. The execution_id is the
canonical ``context.trace_id`` derivation (the accepted P-D7 precedent used
at ``stage_executor.py`` :1202); the owner instance is the executing
``DefaultStageExecutor``. This two-part anchor is required because the
canonical execution identity is DETERMINISTICALLY derived (``trace:{scena_id}``,
``run_chord.py`` :541) and therefore legitimately repeats when the same
authored scena is executed more than once within one process — keying the
facility by ``trace_id`` alone would silently conflate those executions
(EMR determination §9: cross-execution collision SHALL be prevented). The
owner instance disambiguates execution instances: the canonical runtime
constructs exactly one stage executor per execution
(``run_chord.py`` :833; the test mirrors construct one per run likewise),
so each execution — and each fork's parallel participants, which share the
same executor — records into its own journal. The registry holds the owner
STRONGLY: while a journal is registered its owner cannot be collected, so
the owner's ``id()`` can never be reused by an unrelated object and no
scope can alias a different execution. Where a host reuses one executor
across executions, the duplicate/conflict contract still holds within the
shared scope and conflicting accepted outputs fail explicitly.

WS6-C extension (Milestone M5, commission AUTHORITY-CHORAIS-MVP-ER-01-WS6C-
CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01, authorised
surfaces Group C): per-document member identity and collective-result
journalling are added additively.

* ``AcceptedOutputRecord.record_version`` 1 denotes the legacy EMR-I record
  shape (no member/output identity dimensions); ``record_version`` 2 denotes
  the WS6-C per-document shape carrying ``member_id`` and ``output_index``.
  ``authored_alias`` is PROVENANCE ONLY and never part of identity.
* The accepted-output journal contract version is
  ``accepted-output-journal:2`` (legacy shape = ``accepted-output-journal:1``).
* ``CollectiveResultRecord`` journals one accepted collective decision
  (selected outcome, member identities, accepted-output references,
  governance eligibility evidence and collective provenance) keyed by
  ``(execution_id, stage_id, decision_procedure)`` under the same integrity,
  idempotency and conflict contract as accepted-output records.
* ``lookup`` gains keyword-only ``member_id``/``output_index`` identity
  dimensions; legacy lookups (both ``None``) continue to match legacy
  records unchanged (no silent reinterpretation of historical shape).

WS6-D D4b extension (commission AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4B-CCE-
INTEGRATION-AND-THREE-MODE-ACCEPTANCE-COMMISSION-01, additive only):

* ``CollectiveOutcomeRecord`` journals one typed collective OUTCOME (the
  ``ws6d-collective-outcome`` evidence payload, reached or non-converged)
  keyed by ``(execution_id, stage_id, decision_mode)`` under the same
  integrity, idempotency and conflict contract. Existing record shapes,
  class layouts and method signatures are unchanged.

WS-7 W7-M1 extension (commission AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-CANONICAL-
GOVERNANCE-AND-EXECUTION-EVIDENCE-IMPLEMENTATION-COMMISSION-01, additive only):

* ``GovernanceEvidenceRecord`` journals one attributed governance decision
  (decision identity, policy identity/version attribution, enforcement point,
  decision, execution disposition and evidence digest) keyed by
  ``(execution_id, stage_id, invocation_id, subject_id, enforcement_point,
  decision_sequence)`` under the same integrity, idempotency and conflict
  contract. Evidence-only: recording governance evidence changes no
  admission/refusal decision, no eligibility and no journal identity of any
  pre-existing record shape. Absent identity dimensions are represented by
  the empty string in the tuple and omitted from the evidence payload.
"""

from __future__ import annotations

import copy
import json
import threading
from dataclasses import dataclass, field, replace
from typing import Any, Mapping

from chorais.natos.execution_identity import compute_input_hash

__all__ = [
    "ACCEPTED_OUTPUT_JOURNAL_SCHEMA_VERSION",
    "AcceptedOutputJournal",
    "AcceptedOutputRecord",
    "CollectiveOutcomeRecord",
    "CollectiveResultRecord",
    "JournalConflictError",
    "build_accepted_output_record",
    "journal_for_execution",
    "journal_record_count",
    "journals_for_execution_id",
    "output_digest",
    "release_execution",
]
# WS-7 M1 (commission §9): the GovernanceEvidenceRecord journalling
# dataclass is importable (stage_executor imports it directly) but is
# deliberately NOT re-declared in ``__all__`` — the frozen EMJ-W12 public-
# API declaration is preserved; governance evidence is an additive
# namespace, not a new public journal record class.

# WS6-C M5: accepted-output journal contract version. Version 1 is the
# legacy EMR-I record shape (no member/output identity dimensions);
# version 2 is the WS6-C per-document shape (``record_version`` 2 records
# carrying ``member_id``/``output_index``).
ACCEPTED_OUTPUT_JOURNAL_SCHEMA_VERSION = "accepted-output-journal:2"

# WS-7 W7-M3 (commission AUTHORITY-CHORAIS-MVP-ER-01-WS7-M3-ERROR-
# PROPAGATION-TERMINATION-AND-EVIDENCE-INTEGRITY-IMPLEMENTATION-COMMISSION-01
# §6/§7): error-termination evidence schema. Additive namespace only — the
# four pre-existing record namespaces (accepted outputs, collective results,
# collective outcomes, governance evidence) keep their identity tuples,
# digest algorithms and record shapes byte-identical.
WS7_ERROR_TERMINATION_SCHEMA_VERSION = "ws7-error-termination:1.0"

# Closed event-kind vocabulary (commission §7 identity dimensions). New kinds
# require separate Authority direction; unknown values fail typed validation.
WS7_ERROR_TERMINATION_EVENT_KINDS: tuple[str, ...] = (
    "error_raised",
    "error_classified",
    "transition_selected",
    "termination",
)

# Handled/unhandled/refused classification (commission §4). ``unavailable``
# is the explicit-absence value: missing classification evidence is recorded
# as absence, never fabricated.
WS7_ERROR_TERMINATION_HANDLING_DISPOSITIONS: tuple[str, ...] = (
    "handled",
    "unhandled",
    "refused",
    "unavailable",
)

# Governance disposition vocabulary (commission §3.1 logical fields).
WS7_ERROR_TERMINATION_GOVERNANCE_DISPOSITIONS: tuple[str, ...] = (
    "admitted",
    "refused",
    "unavailable",
)

# Termination kinds reuse the accepted ``NextStepKind`` values (runtime_classes
# L102) — the only closed termination enum. NO new termination kind is
# authorised (commission §6.1); the tuple is duplicated here rather than
# imported to keep this module free of runtime_classes import cycles.
WS7_ERROR_TERMINATION_KINDS: tuple[str, ...] = (
    "next_stage",
    "terminate_success",
    "terminate_error",
)

# Accepted V5 execution severity vocabulary (W7-M2 severity contract).
WS7_ERROR_TERMINATION_SEVERITIES: tuple[str, ...] = (
    "info",
    "warning",
    "error",
    "critical",
)


class JournalConflictError(Exception):
    """A second accepted-output record contradicts an existing record.

    Raised when an accepted output is recorded twice for the same identity
    tuple with a DIFFERENT output digest. This is never a silent overwrite:
    the conflicting record is rejected and the caller fails loudly.
    """


def _canonical_json(value: Any) -> str:
    """Canonical JSON representation used for digests.

    Sort keys, compact separators, non-ASCII preserved. The same convention
    underlies ``compute_input_hash``; here it is exposed so the digest of the
    STORED value can be recomputed independently for integrity verification
    (EMJ-S06).
    """
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _digest(value: Any) -> str:
    import hashlib

    return hashlib.sha256(_canonical_json(value).encode("utf-8")).hexdigest()


def _provenance_chain_digest(value: Any) -> str:
    """Digest a provenance chain payload (WS6-D D6 convention).

    The institutional provenance chain carries a self-describing
    ``integrity`` block; its digest covers the chain payload WITHOUT that
    block — the same payload convention as ``chain_digest`` in
    ``institutional_provenance`` — so record-level verification and
    chain-level verification recompute one identical digest. Values without
    an ``integrity`` mapping digest whole (generic mapping convention).
    """
    if isinstance(value, Mapping) and "integrity" in value:
        payload = {k: v for k, v in value.items() if k != "integrity"}
        return _digest(payload)
    return _digest(value)


@dataclass(frozen=True, slots=True)
class CollectiveResultRecord:
    """One accepted collective decision, journalled at the collective boundary
    (WS6-C M5).

    Identity: ``(execution_id, stage_id, decision_procedure)`` — one journalled
    collective result per authored decision procedure per stage per execution
    (no invocation index: the collective decision is a stage-level outcome,
    not a per-member output).

    Integrity: ``result_digest`` — canonical-JSON digest of ``result``
    (same convention as accepted-output records), verified at write time and
    recomputable for tamper detection.

    Payload: ``result`` carries the accepted collective decision evidence —
    selected outcome, member identities, accepted-output references, decision
    procedure, governance eligibility evidence and collective provenance. It
    is deep-copied on store and on retrieval (EMJ-S05 isolation contract).

    ``record_version`` is ``1`` for the initial WS6-C collective-record shape.
    """

    # Identity
    execution_id: str
    stage_id: str
    decision_procedure: str
    # Integrity
    result_digest: str
    # Payload (deep-copied by the journal on store and on retrieval)
    result: Mapping[str, Any]
    record_version: int = 1


@dataclass(frozen=True, slots=True)
class CollectiveOutcomeRecord:
    """One typed collective OUTCOME, journalled at the WS6-D collective
    boundary (WS6-D D4b; additive).

    Identity: ``(execution_id, stage_id, decision_mode)`` — one journalled
    collective outcome per authored decision mode per stage per execution.
    Unlike ``CollectiveResultRecord`` (which is written only for an accepted
    DECIDED collective result), this record carries the complete
    ``ws6d-collective-outcome`` evidence payload INCLUDING valid
    non-convergence (``NO_AGREEMENT``, ``DEADLOCK``, ``VETOED``,
    ``MODEL_CONFLICT``), so recorded replay can reconstruct the outcome with
    zero provider calls (commission §9).

    Integrity: ``outcome_digest`` — canonical-JSON digest of ``outcome``
    (same convention as every record in this journal), verified at write
    time and recomputable for tamper detection.

    Payload: ``outcome`` is the serialised collective-outcome evidence;
    ``round_provenance`` is the round/evaluation attribution carried
    additively alongside the outcome (both-mode writes both evaluations).
    Both are deep-copied on store and on retrieval (EMJ-S05 isolation
    contract).

    ``record_version`` is ``1`` for the initial WS6-D collective-outcome
    record shape.

    WS6-D D6 additive provenance carriage (defaulted; every existing
    construction remains valid and byte-identical in shape):

    * ``provenance`` — the institutional source-of-origin provenance chain
      (``ws6d-institutional-provenance`` schema) carried alongside the
      outcome. ``None`` on records journalled before D6; absent provenance
      is classified explicitly, never fabricated.
    * ``provenance_digest`` — canonical-JSON digest of the chain payload
      (the chain WITHOUT its self-describing ``integrity`` block — the
      ``chain_digest`` convention). Mandatory whenever
      ``provenance`` is carried; verified at write time and recomputable
      for tamper detection. The write-time conflict rule extends to it:
      two records with the same identity but different provenance digests
      CONFLICT exactly as differing outcome digests do.
    """

    # Identity
    execution_id: str
    stage_id: str
    decision_mode: str
    # Integrity
    outcome_digest: str
    # Payload (deep-copied by the journal on store and on retrieval)
    outcome: Mapping[str, Any]
    round_provenance: Mapping[str, Any]
    record_version: int = 1
    # WS6-D D6 additive provenance carriage (defaulted so legacy
    # constructions remain byte-identical in shape)
    provenance: Mapping[str, Any] | None = None
    provenance_digest: str | None = None


@dataclass(frozen=True, slots=True)
class GovernanceEvidenceRecord:
    """One attributed governance decision, journalled at the governance-evidence
    boundary (WS-7 W7-M1; additive evidence-only).

    Identity: ``(execution_id, stage_id, invocation_id, subject_id,
    enforcement_point, decision_sequence)`` — the minimum accepted identity
    tuple per commission §5.1. Absent identity dimensions are the empty
    string (explicit absence; never fabricated). ``decision_sequence`` is a
    deterministic within-execution ordinal (no process-global counter, no
    randomness).

    Integrity: ``evidence_digest`` — canonical-JSON digest of ``evidence``
    (same convention as every record in this journal), verified at write
    time and recomputable for tamper detection.

    Payload: ``evidence`` is the canonical governance-evidence mapping
    (schema ``ws7-governance-evidence:1.0``; see ``runtime_classes.py``).
    It is deep-copied on store and on retrieval (EMJ-S05 isolation
    contract).

    ``record_version`` is ``1`` for the initial W7-M1 record shape.
    """

    # Identity
    execution_id: str
    stage_id: str
    invocation_id: str
    subject_id: str
    enforcement_point: str
    decision_sequence: int
    # Integrity
    evidence_digest: str
    # Payload (deep-copied by the journal on store and on retrieval)
    evidence: Mapping[str, Any]
    record_version: int = 1


@dataclass(frozen=True, slots=True)
class ErrorTerminationRecord:
    """One attributable error/termination evidence record (WS-7 W7-M3).

    Identity: ``(execution_id, stage_id, invocation_index, event_kind,
    event_sequence)`` — the minimum stable tuple per commission §7.
    ``event_sequence`` is a deterministic within-scope ordinal (count of
    existing records with the same ``(stage_id, invocation_index,
    event_kind)`` at write time) that distinguishes multiple errors within
    one invocation; no process-global counter and no randomness is involved.

    Integrity: ``record_digest`` — canonical-JSON SHA-256 digest of
    ``payload`` (same convention as every record in this journal), verified
    at write time and recomputable for tamper detection.

    Payload: the canonical error-termination evidence mapping (schema
    ``ws7-error-termination:1.0``; built by ``error_termination_record``
    below). Deep-copied on store and on retrieval (EMJ-S05 isolation).

    ``record_version`` is ``1`` for the initial W7-M3 record shape.
    """

    # Identity
    execution_id: str
    stage_id: str
    invocation_index: int
    event_kind: str
    event_sequence: int
    # Integrity
    record_digest: str
    # Payload (deep-copied by the journal on store and on retrieval)
    payload: Mapping[str, Any]
    record_version: int = 1


def _require_error_termination_string(field_name: str, value: Any) -> str:
    """Require a non-empty string field; fail typed, never fabricate."""

    if not isinstance(value, str) or not value.strip():
        raise ValueError(
            f"error-termination record field {field_name!r} must be a "
            f"non-empty string, got {value!r}"
        )
    return value.strip()


def error_termination_record(
    *,
    execution_id: str,
    stage_id: str,
    invocation_index: int,
    event_kind: str,
    event_sequence: int,
    canonical_error_code: str,
    severity: str,
    origin_subsystem: str,
    origin_execution_scope: str,
    causal_chain_reference: str,
    handling_disposition: str = "unavailable",
    governance_disposition: str = "unavailable",
    original_error_code: str | None = None,
    original_code_absent_reason: str | None = None,
    termination_kind: str | None = None,
    termination_reason: str | None = None,
    transition_reference: str | None = None,
    effective_priority: int | None = None,
    selection_reason: str | None = None,
) -> dict[str, Any]:
    """Authoritative error-termination evidence record builder (W7-M3).

    W7-M4 additive routing evidence (commission §9): ``effective_priority``
    and ``selection_reason`` are optional, transition-selected-only fields
    preserving the authored-order precedence contract. They are omitted when
    absent (mandatory absence semantics) so every pre-M4 record remains
    byte-identical.

    Keyword-only, additive evidence-only builder mirroring the W7-M1
    ``governance_evidence_record`` style. Enforces the closed event-kind,
    disposition, severity and termination-kind vocabularies at construction
    time (unknown values fail typed validation) and omits absent optional
    values rather than fabricating them (commission §2.1 mandatory absence
    semantics).

    Evidence-only (commission §2.2): the returned mapping records evidence
    about an error or termination; it retries nothing, invokes no handler,
    changes no transition, no governance admission and no execution ceiling.
    """

    execution_id = _require_error_termination_string("execution_id", execution_id)
    stage_id = _require_error_termination_string("stage_id", stage_id)
    if not isinstance(invocation_index, int) or isinstance(invocation_index, bool):
        raise TypeError("invocation_index must be an int")
    if not isinstance(event_sequence, int) or isinstance(event_sequence, bool):
        raise TypeError("event_sequence must be an int")
    if invocation_index < 0 or event_sequence < 0:
        raise ValueError(
            "invocation_index and event_sequence must be non-negative, got "
            f"invocation_index={invocation_index!r}, event_sequence={event_sequence!r}"
        )
    if event_kind not in WS7_ERROR_TERMINATION_EVENT_KINDS:
        raise ValueError(
            "error-termination event_kind must be one of "
            f"{WS7_ERROR_TERMINATION_EVENT_KINDS}, got {event_kind!r}"
        )
    if handling_disposition not in WS7_ERROR_TERMINATION_HANDLING_DISPOSITIONS:
        raise ValueError(
            "error-termination handling_disposition must be one of "
            f"{WS7_ERROR_TERMINATION_HANDLING_DISPOSITIONS}, got "
            f"{handling_disposition!r}"
        )
    if governance_disposition not in WS7_ERROR_TERMINATION_GOVERNANCE_DISPOSITIONS:
        raise ValueError(
            "error-termination governance_disposition must be one of "
            f"{WS7_ERROR_TERMINATION_GOVERNANCE_DISPOSITIONS}, got "
            f"{governance_disposition!r}"
        )
    canonical_error_code = _require_error_termination_string(
        "canonical_error_code", canonical_error_code
    )
    # Canonical execution identity belongs to the runtime.* vocabulary
    # (W7-M2 D-2). Unknown codes are classified explicitly by the W7-M2
    # taxonomy; the record builder rejects values outside the vocabulary so
    # a non-canonical identity can never masquerade as canonical evidence.
    # Diagnostic identities from other vocabularies (X5, binding.*, E-* …)
    # are carried as original_error_code, never as canonical_error_code.
    if not canonical_error_code.startswith("runtime."):
        raise ValueError(
            "error-termination canonical_error_code must use the runtime.* "
            f"canonical vocabulary, got {canonical_error_code!r}"
        )
    if severity not in WS7_ERROR_TERMINATION_SEVERITIES:
        raise ValueError(
            "error-termination severity must be one of "
            f"{WS7_ERROR_TERMINATION_SEVERITIES}, got {severity!r}"
        )
    origin_subsystem = _require_error_termination_string(
        "origin_subsystem", origin_subsystem
    )
    origin_execution_scope = _require_error_termination_string(
        "origin_execution_scope", origin_execution_scope
    )
    causal_chain_reference = _require_error_termination_string(
        "causal_chain_reference", causal_chain_reference
    )

    # Original diagnostic identity: exactly one of the explicit value or the
    # explicit absence reason (NEG01) — never both, never neither.
    has_original = bool(original_error_code and str(original_error_code).strip())
    has_absence = bool(
        original_code_absent_reason and str(original_code_absent_reason).strip()
    )
    if has_original and has_absence:
        raise ValueError(
            "error-termination record must carry original_error_code XOR "
            "original_code_absent_reason, not both"
        )
    if not has_original and not has_absence:
        raise ValueError(
            "error-termination record requires original_error_code or an "
            "explicit original_code_absent_reason (missing original error "
            "identity is never silently accepted)"
        )

    record: dict[str, Any] = {
        "schema_version": WS7_ERROR_TERMINATION_SCHEMA_VERSION,
        "event_reference": (
            f"error-termination:{execution_id}:{stage_id}:"
            f"{invocation_index}:{event_kind}:{event_sequence}"
        ),
        "execution_id": execution_id,
        "stage_id": stage_id,
        "invocation_index": invocation_index,
        "event_kind": event_kind,
        "event_sequence": event_sequence,
        "canonical_error_code": canonical_error_code,
        "severity": severity,
        "origin_subsystem": origin_subsystem,
        "origin_execution_scope": origin_execution_scope,
        "causal_chain_reference": causal_chain_reference,
        "handling_disposition": handling_disposition,
        "governance_disposition": governance_disposition,
    }
    if has_original:
        record["original_error_code"] = str(original_error_code).strip()
    else:
        record["original_code_absent_reason"] = str(original_code_absent_reason).strip()

    # Termination-kind/reason attribution only on termination events
    # (NEG08: a termination without a reason is rejected, never defaulted);
    # transition-reference attribution only on transition-selected events.
    if event_kind == "termination":
        if termination_kind not in WS7_ERROR_TERMINATION_KINDS:
            raise ValueError(
                "error-termination termination_kind must be one of "
                f"{WS7_ERROR_TERMINATION_KINDS}, got {termination_kind!r}"
            )
        termination_reason = _require_error_termination_string(
            "termination_reason", termination_reason
        )
        record["termination_kind"] = termination_kind
        record["termination_reason"] = termination_reason
    else:
        if termination_kind is not None or (
            termination_reason and str(termination_reason).strip()
        ):
            raise ValueError(
                "termination_kind/termination_reason are only valid on "
                f"event_kind 'termination', got event_kind {event_kind!r}"
            )
    if event_kind == "transition_selected":
        record["transition_reference"] = _require_error_termination_string(
            "transition_reference", transition_reference
        )
    elif transition_reference is not None and str(transition_reference).strip():
        raise ValueError(
            "transition_reference is only valid on event_kind "
            f"'transition_selected', got event_kind {event_kind!r}"
        )
    # W7-M4 additive routing evidence (commission §9): effective priority and
    # selection reason are attributed only on transition-selected records.
    if effective_priority is not None or (
        selection_reason and str(selection_reason).strip()
    ):
        if event_kind != "transition_selected":
            raise ValueError(
                "effective_priority/selection_reason are only valid on "
                f"event_kind 'transition_selected', got event_kind {event_kind!r}"
            )
    if effective_priority is not None:
        if isinstance(effective_priority, bool) or not isinstance(effective_priority, int):
            raise TypeError(
                "error-termination effective_priority must be an int, got "
                f"{effective_priority!r}"
            )
        record["effective_priority"] = int(effective_priority)
    if selection_reason is not None and str(selection_reason).strip():
        record["selection_reason"] = _require_error_termination_string(
            "selection_reason", selection_reason
        )
    return record


# ---------------------------------------------------------------------------
# WS-LE LE-M2: publication evidence (ADDITIVE schema, commission §6).
#
# The journal event-kind vocabulary is closed (commission §6): this section
# adds ONE explicitly documented additive record namespace —
# ``wsle-publication:1.0`` with the single event kind ``definition_published``
# — mirroring the W7-M3 error-termination record contract exactly (identity
# tuple, write-time digest verification, idempotent identical duplicates,
# loud conflict on digest mismatch, deep-copy isolation). No pre-existing
# record kind, identity tuple, digest algorithm or schema is changed.
# ---------------------------------------------------------------------------

WSLE_PUBLICATION_SCHEMA_VERSION = "wsle-publication:1.0"

# Closed event-kind vocabulary for publication records (additive extension,
# documented per commission §6). New kinds require separate Authority
# direction; unknown values fail typed validation.
WSLE_PUBLICATION_EVENT_KINDS: tuple[str, ...] = (
    "definition_published",
)

# Closed publication disposition vocabulary. A publication record exists only
# for a committed publication (evaluate → validate → publish is atomic at
# the publication boundary); refused/duplicate attempts are NOT publication
# records — they ride the existing binding_refused event kind with their
# canonical code in metadata.
WSLE_PUBLICATION_DISPOSITIONS: tuple[str, ...] = (
    "published",
)


def _require_publication_string(field_name: str, value: Any) -> str:
    """Require a non-empty string field; fail typed, never fabricate."""

    if not isinstance(value, str) or not value.strip():
        raise ValueError(
            f"publication record field {field_name!r} must be a "
            f"non-empty string, got {value!r}"
        )
    return value.strip()


def publication_record(
    *,
    execution_id: str,
    stage_id: str,
    name: str,
    source_order: int,
    value_type: str,
    value_digest: str,
    provenance_reference: str,
    disposition: str = "published",
    event_kind: str = "definition_published",
) -> dict[str, Any]:
    """Authoritative publication evidence record builder (WS-LE LE-M2).

    Keyword-only, additive evidence-only builder mirroring the W7-M3
    ``error_termination_record`` style. Enforces the closed event-kind and
    disposition vocabularies at construction time (unknown values fail typed
    validation). The published VALUE itself is deliberately not carried in
    the record payload — ``value_digest`` (canonical-JSON SHA-256 of the
    published value) and ``value_type`` carry the typed value identity; the
    materialised value lives in the execution-scoped publication namespace.

    Evidence-only: the returned mapping records evidence about a publication;
    it publishes nothing, mutates no namespace and alters no pre-existing
    record's identity or digest.
    """

    execution_id = _require_publication_string("execution_id", execution_id)
    stage_id = _require_publication_string("stage_id", stage_id)
    name = _require_publication_string("name", name)
    value_type = _require_publication_string("value_type", value_type)
    value_digest = _require_publication_string("value_digest", value_digest)
    provenance_reference = _require_publication_string(
        "provenance_reference", provenance_reference
    )
    if not isinstance(source_order, int) or isinstance(source_order, bool):
        raise TypeError("source_order must be an int")
    if source_order < 0:
        raise ValueError(
            f"source_order must be non-negative, got {source_order!r}"
        )
    if event_kind not in WSLE_PUBLICATION_EVENT_KINDS:
        raise ValueError(
            "publication event_kind must be one of "
            f"{WSLE_PUBLICATION_EVENT_KINDS}, got {event_kind!r}"
        )
    if disposition not in WSLE_PUBLICATION_DISPOSITIONS:
        raise ValueError(
            "publication disposition must be one of "
            f"{WSLE_PUBLICATION_DISPOSITIONS}, got {disposition!r}"
        )

    record: dict[str, Any] = {
        "schema_version": WSLE_PUBLICATION_SCHEMA_VERSION,
        "event_reference": (
            f"publication:{execution_id}:{stage_id}:"
            f"{name}:{source_order}"
        ),
        "execution_id": execution_id,
        "stage_id": stage_id,
        "name": name,
        "source_order": source_order,
        "event_kind": event_kind,
        "value_type": value_type,
        "value_digest": value_digest,
        "provenance_reference": provenance_reference,
        "disposition": disposition,
    }
    return record


@dataclass(frozen=True, slots=True)
class PublicationRecord:
    """One immutable publication evidence record (WS-LE LE-M2).

    Identity: ``(execution_id, stage_id, name, source_order)`` — the
    publication identity dimensions per commission §4 (execution identity,
    originating stage, publication name, source-order position). The typed
    value identity (``value_type`` + ``value_digest``) and provenance live in
    the payload, not in the identity tuple.

    Integrity: ``record_digest`` — canonical-JSON SHA-256 digest of
    ``payload`` (same convention as every record in this journal), verified
    at write time and recomputable for tamper detection.

    Payload: the publication evidence mapping (schema
    ``wsle-publication:1.0``; built by ``publication_record`` above).
    Deep-copied on store and on retrieval (EMJ-S05 isolation).

    ``record_version`` is ``1`` for the initial LE-M2 record shape.
    """

    # Identity
    execution_id: str
    stage_id: str
    name: str
    source_order: int
    # Integrity
    record_digest: str
    # Payload (deep-copied by the journal on store and on retrieval)
    payload: Mapping[str, Any]
    record_version: int = 1


# ---------------------------------------------------------------------------
# WS-LE LE-M3: bounded-iteration and with fan-out invocation evidence
# (ADDITIVE schema, commission §17).
#
# This section adds ONE further explicitly documented additive record
# namespace — ``wsle-iteration:1.0`` with the closed event kinds
# ``foreach_invocation`` / ``with_invocation`` — mirroring the LE-M2
# publication record contract exactly (identity tuple, write-time digest
# verification, idempotent identical duplicates, loud conflict on digest
# mismatch, deep-copy isolation). One record is journalled per governed
# invocation executed under a for-each iteration or a persona-scoped with
# fan-out, at the tool-invocation seam in stage_executor.py. No pre-existing
# record kind, identity tuple, digest algorithm or schema is changed.
# ---------------------------------------------------------------------------

WSLE_ITERATION_SCHEMA_VERSION = "wsle-iteration:1.0"

# Closed event-kind vocabulary for iteration/fan-out invocation records
# (additive extension, documented per LE-M3 commission §17). New kinds
# require separate Authority direction; unknown values fail typed validation.
WSLE_ITERATION_EVENT_KINDS: tuple[str, ...] = (
    "foreach_invocation",
    "with_invocation",
)

# Closed construct vocabulary; each construct maps deterministically to one
# event kind ("foreach" → "foreach_invocation", "with" → "with_invocation").
WSLE_ITERATION_CONSTRUCTS: tuple[str, ...] = (
    "foreach",
    "with",
)

# Closed invocation disposition vocabulary. ``executed`` records carry the
# typed result identity (result_type + result_digest); ``refused``
# (governance refusal, canonical code in the runtime.policy.* vocabulary)
# and ``failed`` (invocation error) records carry the canonical error code
# and NO result identity — absent evidence is never fabricated.
WSLE_ITERATION_DISPOSITIONS: tuple[str, ...] = (
    "executed",
    "refused",
    "failed",
)


def _require_iteration_string(field_name: str, value: Any) -> str:
    """Require a non-empty string field; fail typed, never fabricate."""

    if not isinstance(value, str) or not value.strip():
        raise ValueError(
            f"iteration record field {field_name!r} must be a "
            f"non-empty string, got {value!r}"
        )
    return value.strip()


def iteration_record(
    *,
    execution_id: str,
    stage_id: str,
    construct: str,
    path: str,
    ordinal: int,
    invocation_index: int,
    tool_id: str,
    target_identity: str,
    disposition: str,
    result_type: str | None = None,
    result_digest: str | None = None,
    error_code: str | None = None,
) -> dict[str, Any]:
    """Authoritative iteration/fan-out invocation evidence builder (LE-M3).

    Keyword-only, additive evidence-only builder mirroring the LE-M2
    ``publication_record`` style. Enforces the closed construct, event-kind
    and disposition vocabularies at construction time and applies mandatory
    absence semantics: an ``executed`` invocation carries result_type and
    result_digest and NO error code; a ``refused`` or ``failed`` invocation
    carries the canonical error code and NO result identity.

    Evidence-only: the returned mapping records evidence about one governed
    invocation; it invokes nothing, retries nothing and alters no pre-existing
    record's identity or digest.
    """

    execution_id = _require_iteration_string("execution_id", execution_id)
    stage_id = _require_iteration_string("stage_id", stage_id)
    construct = _require_iteration_string("construct", construct)
    path = _require_iteration_string("path", path)
    tool_id = _require_iteration_string("tool_id", tool_id)
    target_identity = _require_iteration_string("target_identity", target_identity)
    if construct not in WSLE_ITERATION_CONSTRUCTS:
        raise ValueError(
            "iteration construct must be one of "
            f"{WSLE_ITERATION_CONSTRUCTS}, got {construct!r}"
        )
    if not isinstance(ordinal, int) or isinstance(ordinal, bool):
        raise TypeError("ordinal must be an int")
    if not isinstance(invocation_index, int) or isinstance(invocation_index, bool):
        raise TypeError("invocation_index must be an int")
    if ordinal < 0 or invocation_index < 0:
        raise ValueError(
            "ordinal and invocation_index must be non-negative, got "
            f"ordinal={ordinal!r}, invocation_index={invocation_index!r}"
        )
    if disposition not in WSLE_ITERATION_DISPOSITIONS:
        raise ValueError(
            "iteration disposition must be one of "
            f"{WSLE_ITERATION_DISPOSITIONS}, got {disposition!r}"
        )
    event_kind = (
        "foreach_invocation" if construct == "foreach" else "with_invocation"
    )
    has_result = result_type is not None or result_digest is not None
    has_error = bool(error_code and str(error_code).strip())
    if disposition == "executed":
        if result_type is None or result_digest is None:
            raise ValueError(
                "executed iteration record requires result_type and "
                "result_digest (missing result identity is never silently "
                "accepted)"
            )
        if has_error:
            raise ValueError(
                "executed iteration record must not carry error_code"
            )
    else:
        if has_result:
            raise ValueError(
                f"{disposition} iteration record must not carry a result "
                "identity"
            )
        if not has_error:
            raise ValueError(
                f"{disposition} iteration record requires error_code"
            )

    record: dict[str, Any] = {
        "schema_version": WSLE_ITERATION_SCHEMA_VERSION,
        "event_reference": (
            f"iteration:{execution_id}:{stage_id}:"
            f"{construct}:{path}:{ordinal}:{invocation_index}"
        ),
        "execution_id": execution_id,
        "stage_id": stage_id,
        "construct": construct,
        "path": path,
        "ordinal": ordinal,
        "invocation_index": invocation_index,
        "event_kind": event_kind,
        "tool_id": tool_id,
        "target_identity": target_identity,
        "disposition": disposition,
    }
    if disposition == "executed":
        record["result_type"] = _require_iteration_string(
            "result_type", result_type
        )
        record["result_digest"] = _require_iteration_string(
            "result_digest", result_digest
        )
    else:
        record["error_code"] = str(error_code).strip()
    return record


@dataclass(frozen=True, slots=True)
class IterationRecord:
    """One governed iteration/fan-out invocation evidence record (LE-M3).

    Identity: ``(execution_id, stage_id, construct, path, ordinal,
    invocation_index)`` — the per-invocation identity dimensions per LE-M3
    commission §17 (execution identity, originating stage, construct,
    iteration/persona path, iteration or target ordinal, invocation index).
    The current-item or persona identity rides the payload
    (``target_identity``), not the identity tuple.

    Integrity: ``record_digest`` — canonical-JSON SHA-256 digest of
    ``payload`` (same convention as every record in this journal), verified
    at write time and recomputable for tamper detection.

    Payload: the iteration evidence mapping (schema ``wsle-iteration:1.0``;
    built by ``iteration_record`` above). Deep-copied on store and on
    retrieval (EMJ-S05 isolation).

    ``record_version`` is ``1`` for the initial LE-M3 record shape.
    """

    # Identity
    execution_id: str
    stage_id: str
    construct: str
    path: str
    ordinal: int
    invocation_index: int
    # Integrity
    record_digest: str
    # Payload (deep-copied by the journal on store and on retrieval)
    payload: Mapping[str, Any]
    record_version: int = 1


@dataclass(frozen=True, slots=True)
class AcceptedOutputRecord:
    """One accepted persona output, recorded at the acceptance boundary.

    Field groups (determination §9):

    * Identity (lookup): ``execution_id``, ``stage_id``, ``invocation_index``,
      ``persona_name``, ``persona_version``, ``input_hash``,
      ``schema_identity``.
    * Integrity: ``output_digest``, ``materialisation``.
    * Provenance: ``provider``, ``model``, ``governance``,
      ``governance_schema_version``, ``acceptance``.
    * Value: ``value`` — the accepted typed value, deep-copied at the
      boundary. ``materialisation == "opaque_text"`` carries the raw output
      string; ``materialisation == "structured"`` carries the parsed JSON
      document (``materialised["content"]``) with its types preserved.

    ``schema_identity`` is ``None`` for opaque-text outputs (no authored
    io_schema was declared); for structured outputs it is the digest of the
    normalised schema plan (rules + type tokens) so a future replay consumer
    can detect schema incompatibility explicitly (EMR-II obligation, not
    implemented here).

    WS6-C M5 additive fields (defaulted; legacy constructions remain valid):

    * ``member_id`` / ``output_index`` — the WS6-C per-document identity
      dimensions (``{member_id, output_index}`` output identity). ``None``
      on legacy (``record_version == 1``) records; an aliased single-mode
      structured output carries ``output_index == 0``.
    * ``authored_alias`` — PROVENANCE ONLY (the authored member alias where
      carried from the runtime); never part of identity, never a binding key.
    * ``record_version`` — ``1`` for the legacy EMR-I shape, ``2`` when any
      WS6-C identity dimension is present (see
      ``build_accepted_output_record``).
    """

    # Identity
    execution_id: str
    stage_id: str
    invocation_index: int
    persona_name: str
    persona_version: str
    input_hash: str
    schema_identity: str | None
    # Integrity
    output_digest: str
    materialisation: str
    # Provenance
    provider: str
    model: str | None
    governance: str
    governance_schema_version: str | None
    acceptance: str
    # Value (deep-copied by the journal on store and on retrieval)
    value: Any = field(compare=False)
    # WS6-C M5 additive identity dimensions and provenance (defaulted so
    # every legacy construction remains valid and byte-identical in shape)
    member_id: str | None = None
    output_index: int | None = None
    authored_alias: str | None = None
    record_version: int = 1
    # WS-7 W7-M5 additive model-attribution carriage (defaulted so legacy
    # constructions remain valid and byte-identical in shape). Provenance
    # only: never part of identity, never a binding key. Carries the
    # authored/request-resolved/effective-wire/provider-reported model
    # identities recorded by the persona executor at the acceptance
    # boundary; absent (None) on legacy records.
    model_attribution: Mapping[str, Any] | None = None


def _identity_tuple(record: AcceptedOutputRecord) -> tuple:
    """The stable identity tuple used for duplicate/conflict detection.

    Identity is deliberately value-independent: two records with the same
    identity tuple but different digests CONFLICT (determination §3.2) —
    they can never silently coexist or overwrite one another.

    WS6-C M5: the WS6-C per-document identity dimensions
    ``(member_id, output_index)`` extend the tuple. Legacy records carry
    ``(None, None)`` and therefore remain distinguishable from, and
    non-colliding with, per-document records of the same legacy partial key.
    """
    return (
        record.execution_id,
        record.stage_id,
        record.invocation_index,
        record.persona_name,
        record.persona_version,
        record.input_hash,
        record.schema_identity,
        record.member_id,
        record.output_index,
    )


class AcceptedOutputJournal:
    """Execution-private, in-memory accepted-output journal (S-1).

    One journal instance belongs to exactly one execution. All mutating and
    reading operations are guarded by an internal lock because Level-I
    parallel persona participants record concurrently through the SAME
    dispatch boundary (WS5-B); identical-duplicate recording from concurrent
    participants must remain race-free.

    The journal never mutates the value handed to it (deep copy on store)
    and never hands a caller a reference into its own storage (deep copy on
    retrieval) — the authoritative recorded value cannot be changed by
    downstream mutation (EMJ-S05).
    """

    def __init__(self, execution_id: str) -> None:
        self._execution_id = execution_id
        self._lock = threading.Lock()
        self._records: dict[tuple, AcceptedOutputRecord] = {}
        # WS6-C M5: collective-result records keyed by
        # (execution_id, stage_id, decision_procedure), same scope/integrity
        # contract as accepted-output records.
        self._collective_results: dict[tuple, CollectiveResultRecord] = {}
        # WS6-D D4b: collective-outcome records keyed by
        # (execution_id, stage_id, decision_mode), same scope/integrity
        # contract as accepted-output records.
        self._collective_outcomes: dict[tuple, CollectiveOutcomeRecord] = {}
        # WS-7 W7-M1: governance-evidence records keyed by
        # (execution_id, stage_id, invocation_id, subject_id,
        # enforcement_point, decision_sequence), same scope/integrity
        # contract as accepted-output records.
        self._governance_evidence: dict[tuple, GovernanceEvidenceRecord] = {}
        # WS-7 W7-M3: error-termination evidence records keyed by
        # (execution_id, stage_id, invocation_index, event_kind,
        # event_sequence), same scope/integrity contract as accepted-output
        # records. Separate namespace: no pre-existing identity tuple,
        # digest algorithm or record shape is changed.
        self._error_terminations: dict[tuple, ErrorTerminationRecord] = {}
        # WS-LE LE-M2: publication evidence records keyed by
        # (execution_id, stage_id, name, source_order), same scope/integrity
        # contract as error-termination records. Separate namespace: no
        # pre-existing identity tuple, digest algorithm or record shape is
        # changed.
        self._publications: dict[tuple, PublicationRecord] = {}
        # WS-LE LE-M3: iteration/fan-out invocation evidence records keyed by
        # (execution_id, stage_id, construct, path, ordinal, invocation_index),
        # same scope/integrity contract as publication records. Separate
        # namespace: no pre-existing identity tuple, digest algorithm or
        # record shape is changed.
        self._iterations: dict[tuple, IterationRecord] = {}

    @property
    def execution_id(self) -> str:
        return self._execution_id

    def record(self, record: AcceptedOutputRecord) -> AcceptedOutputRecord:
        """Record an accepted output; enforce the explicit duplicate contract.

        Returns the authoritative stored record. A record carrying a
        different execution identity than this journal's scope is rejected
        (``ValueError``; execution-private facility, determination §3.1).
        An identical duplicate (same identity tuple, same digest) is an
        idempotent no-op. A conflicting duplicate (same identity tuple,
        different digest) raises ``JournalConflictError``.

        Write-time integrity verification (EMJ-W09): the recorded digest is
        checked against the record's value before storage. On the canonical
        path ``build_accepted_output_record`` derives the digest from the
        value itself, so a mismatch is defensively unreachable there; a
        hand-built inconsistent record is rejected loudly rather than stored.
        """
        # Deep-copy the accepted value away from the caller's object graph so
        # the authoritative record cannot be mutated through the caller's
        # references; ``replace`` rebuilds a frozen instance (no ``__dict__``
        # exists on this slots dataclass, so reconstruction is the only
        # mutation-free way to swap the value).
        frozen = replace(record, value=copy.deepcopy(record.value))
        if frozen.execution_id != self._execution_id:
            # Execution-private scope guard (determination §3.1): a journal
            # belongs to exactly one execution, so a record carrying another
            # execution identity is never silently admitted under this scope.
            raise ValueError(
                "accepted-output record execution identity mismatch: record "
                f"execution_id {frozen.execution_id!r} does not match this "
                f"journal's execution scope {self._execution_id!r}"
            )
        if _digest(frozen.value) != frozen.output_digest:
            raise ValueError(
                "accepted-output record integrity mismatch: recorded "
                "output_digest does not match the record's value"
            )
        key = _identity_tuple(frozen)
        with self._lock:
            existing = self._records.get(key)
            if existing is not None:
                if existing.output_digest != frozen.output_digest:
                    raise JournalConflictError(
                        "conflicting accepted-output record for identity "
                        f"tuple {key[1:]}: existing digest "
                        f"{existing.output_digest} != incoming digest "
                        f"{frozen.output_digest}"
                    )
                return existing
            self._records[key] = frozen
        return frozen

    def lookup(
        self,
        stage_id: str,
        invocation_index: int,
        persona_name: str,
        persona_version: str,
        input_hash: str,
        schema_identity: str | None,
        *,
        member_id: str | None = None,
        output_index: int | None = None,
    ) -> AcceptedOutputRecord | None:
        """Retrieve an accepted-output record by its identity tuple.

        TEST- AND EVIDENCE-ONLY under EMR-I: read-side replay consumption is
        EMR-II and is NOT wired into any replay surface. Returns None when no
        record exists for the identity (explicit-absence semantics; the
        EMR-II fail-explicit contract is implemented downstream, not here).

        WS6-C M5: ``member_id``/``output_index`` are keyword-only identity
        dimensions appended to the lookup key. Legacy lookups (both omitted,
        i.e. ``None``) continue to match legacy records exactly — no silent
        reinterpretation of historical shape.
        """
        key = (
            self._execution_id,
            stage_id,
            int(invocation_index),
            persona_name,
            persona_version,
            input_hash,
            schema_identity,
            member_id,
            output_index,
        )
        with self._lock:
            found = self._records.get(key)
        if found is None:
            return None
        return self._isolated(found)

    def records(self) -> list[AcceptedOutputRecord]:
        """All stored records (evidence helper; isolated copies)."""
        with self._lock:
            found = list(self._records.values())
        return [self._isolated(record) for record in found]

    def verify_integrity(self, record: AcceptedOutputRecord) -> bool:
        """Recompute the digest of the stored value and compare (EMJ-S06)."""
        with self._lock:
            found = self._records.get(_identity_tuple(record))
        if found is None:
            return False
        return _digest(found.value) == found.output_digest

    def _isolated(self, record: AcceptedOutputRecord) -> AcceptedOutputRecord:
        """Hand out a mutation-isolated copy of a stored record (EMJ-S05)."""
        value = copy.deepcopy(record.value)
        return AcceptedOutputRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            invocation_index=record.invocation_index,
            persona_name=record.persona_name,
            persona_version=record.persona_version,
            input_hash=record.input_hash,
            schema_identity=record.schema_identity,
            output_digest=record.output_digest,
            materialisation=record.materialisation,
            provider=record.provider,
            model=record.model,
            governance=record.governance,
            governance_schema_version=record.governance_schema_version,
            acceptance=record.acceptance,
            value=value,
            member_id=record.member_id,
            output_index=record.output_index,
            authored_alias=record.authored_alias,
            record_version=record.record_version,
            model_attribution=(
                copy.deepcopy(dict(record.model_attribution))
                if record.model_attribution is not None
                else None
            ),
        )

    # ------------------------------------------------------------------
    # WS6-C M5: collective-result journalling (additive).

    def record_collective_result(
        self, record: CollectiveResultRecord
    ) -> CollectiveResultRecord:
        """Record one accepted collective decision; explicit duplicate contract.

        Mirrors the accepted-output ``record`` contract exactly: execution
        scope guard, write-time digest verification, idempotent identical
        duplicates and loud ``JournalConflictError`` on digest conflict (no
        silent overwrite, ever).
        """
        frozen = self._frozen_collective(record)
        if frozen.execution_id != self._execution_id:
            raise ValueError(
                "collective-result record execution identity mismatch: record "
                f"execution_id {frozen.execution_id!r} does not match this "
                f"journal's execution scope {self._execution_id!r}"
            )
        if _digest(frozen.result) != frozen.result_digest:
            raise ValueError(
                "collective-result record integrity mismatch: recorded "
                "result_digest does not match the record's result"
            )
        key = (frozen.execution_id, frozen.stage_id, frozen.decision_procedure)
        with self._lock:
            existing = self._collective_results.get(key)
            if existing is not None:
                if existing.result_digest != frozen.result_digest:
                    raise JournalConflictError(
                        "conflicting collective-result record for identity "
                        f"tuple {key[1:]}: existing digest "
                        f"{existing.result_digest} != incoming digest "
                        f"{frozen.result_digest}"
                    )
                return existing
            self._collective_results[key] = frozen
        return frozen

    def lookup_collective_result(
        self, stage_id: str, decision_procedure: str
    ) -> CollectiveResultRecord | None:
        """Retrieve a collective-result record by stage and decision procedure.

        Write-side evidence API (mirrors the EMR-I/EMR-II boundary): read-side
        REPLAY consumption of collective results is not wired into the replay
        harness under this commission. Returns None on explicit absence.
        """
        key = (self._execution_id, stage_id, decision_procedure)
        with self._lock:
            found = self._collective_results.get(key)
        if found is None:
            return None
        return self._isolated_collective(found)

    def collective_results(self) -> list[CollectiveResultRecord]:
        """All stored collective-result records (evidence helper; isolated)."""
        with self._lock:
            found = list(self._collective_results.values())
        return [self._isolated_collective(record) for record in found]

    # ------------------------------------------------------------------
    # WS6-D D4b: collective-outcome journalling (additive).

    def record_collective_outcome(
        self, record: CollectiveOutcomeRecord
    ) -> CollectiveOutcomeRecord:
        """Record one typed collective outcome; explicit duplicate contract.

        Mirrors the collective-result ``record_collective_result`` contract
        exactly: execution scope guard, write-time digest verification,
        idempotent identical duplicates and loud ``JournalConflictError`` on
        digest conflict (no silent overwrite, ever).

        WS6-D D6: when the record carries an institutional provenance chain,
        the chain's digest is verified at write time under the same
        canonical-JSON convention; the duplicate-conflict rule extends to
        the provenance digest (same identity + differing provenance =
        conflict, never a silent overwrite).
        """
        frozen = self._frozen_outcome(record)
        if frozen.execution_id != self._execution_id:
            raise ValueError(
                "collective-outcome record execution identity mismatch: record "
                f"execution_id {frozen.execution_id!r} does not match this "
                f"journal's execution scope {self._execution_id!r}"
            )
        if _digest(frozen.outcome) != frozen.outcome_digest:
            raise ValueError(
                "collective-outcome record integrity mismatch: recorded "
                "outcome_digest does not match the record's outcome"
            )
        if frozen.provenance is not None:
            if frozen.provenance_digest is None:
                raise ValueError(
                    "collective-outcome record integrity mismatch: "
                    "provenance_digest is mandatory when provenance is carried"
                )
            if _provenance_chain_digest(frozen.provenance) != frozen.provenance_digest:
                raise ValueError(
                    "collective-outcome record integrity mismatch: recorded "
                    "provenance_digest does not match the record's provenance"
                )
        key = (frozen.execution_id, frozen.stage_id, frozen.decision_mode)
        with self._lock:
            existing = self._collective_outcomes.get(key)
            if existing is not None:
                if (
                    existing.outcome_digest != frozen.outcome_digest
                    or existing.provenance_digest != frozen.provenance_digest
                ):
                    raise JournalConflictError(
                        "conflicting collective-outcome record for identity "
                        f"tuple {key[1:]}: existing outcome digest "
                        f"{existing.outcome_digest} / provenance digest "
                        f"{existing.provenance_digest} != incoming outcome "
                        f"digest {frozen.outcome_digest} / provenance digest "
                        f"{frozen.provenance_digest}"
                    )
                return self._isolated_outcome(existing)
            self._collective_outcomes[key] = frozen
        # EMJ-S05 deep-copy isolation: the write boundary hands out a
        # mutation-isolated copy, never the stored record itself.
        return self._isolated_outcome(frozen)

    def lookup_collective_outcome(
        self, stage_id: str, decision_mode: str
    ) -> CollectiveOutcomeRecord | None:
        """Retrieve a collective-outcome record by stage and decision mode.

        Returns None on explicit absence. Since WS6-D D6 (Q-D5-7 resolution,
        gate D6-09) read-side replay consumption of collective outcomes IS
        wired into the replay harness via ``CollectiveOutcomeSelection`` /
        ``ReplayOrchestrator._run_collective_outcome_replay``; this lookup
        remains the write-side evidence API and is not itself a replay path.
        """
        key = (self._execution_id, stage_id, decision_mode)
        with self._lock:
            found = self._collective_outcomes.get(key)
        if found is None:
            return None
        return self._isolated_outcome(found)

    def collective_outcomes(self) -> list[CollectiveOutcomeRecord]:
        """All stored collective-outcome records (evidence helper; isolated)."""
        with self._lock:
            found = list(self._collective_outcomes.values())
        return [self._isolated_outcome(record) for record in found]

    def verify_collective_outcome_integrity(
        self, record: CollectiveOutcomeRecord
    ) -> bool:
        """Recompute the stored outcome digest — and the provenance digest
        when the record carries an institutional provenance chain — and
        compare (EMJ-S06 convention; WS6-D D6 additive).

        Mirrors ``verify_integrity``: the record's identity tuple locates the
        AUTHORITATIVE stored record; missing records fail (``False``), never
        fabricate an acceptance.
        """
        with self._lock:
            found = self._collective_outcomes.get(
                (record.execution_id, record.stage_id, record.decision_mode)
            )
        if found is None:
            return False
        if _digest(found.outcome) != found.outcome_digest:
            return False
        if found.provenance is not None:
            if found.provenance_digest is None:
                return False
            if _provenance_chain_digest(found.provenance) != found.provenance_digest:
                return False
        return True

    def _frozen_outcome(self, record: CollectiveOutcomeRecord) -> CollectiveOutcomeRecord:
        """Deep-copy the collective outcome away from the caller's graph."""
        return CollectiveOutcomeRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            decision_mode=record.decision_mode,
            outcome_digest=record.outcome_digest,
            outcome=copy.deepcopy(dict(record.outcome)),
            round_provenance=copy.deepcopy(dict(record.round_provenance)),
            record_version=record.record_version,
            provenance=(
                copy.deepcopy(dict(record.provenance))
                if record.provenance is not None
                else None
            ),
            provenance_digest=record.provenance_digest,
        )

    def _isolated_outcome(
        self, record: CollectiveOutcomeRecord
    ) -> CollectiveOutcomeRecord:
        """Hand out a mutation-isolated copy of a stored outcome record."""
        return CollectiveOutcomeRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            decision_mode=record.decision_mode,
            outcome_digest=record.outcome_digest,
            outcome=copy.deepcopy(record.outcome),
            round_provenance=copy.deepcopy(record.round_provenance),
            record_version=record.record_version,
            provenance=(
                copy.deepcopy(record.provenance)
                if record.provenance is not None
                else None
            ),
            provenance_digest=record.provenance_digest,
        )

    # ------------------------------------------------------------------
    # WS-7 W7-M1: governance-evidence journalling (additive, evidence-only).

    def record_governance_evidence(
        self, record: GovernanceEvidenceRecord
    ) -> GovernanceEvidenceRecord:
        """Record one attributed governance decision; explicit duplicate contract.

        Mirrors the accepted-output ``record`` contract exactly: execution
        scope guard, write-time digest verification, idempotent identical
        duplicates and loud ``JournalConflictError`` on digest conflict (no
        silent overwrite, ever).

        Evidence-only (commission §2.2): recording evidence admits no
        previously refused invocation, changes no policy decision, confers
        no retry eligibility and alters no pre-existing record's identity or
        digest.
        """
        frozen = self._frozen_governance_evidence(record)
        if frozen.execution_id != self._execution_id:
            raise ValueError(
                "governance-evidence record execution identity mismatch: record "
                f"execution_id {frozen.execution_id!r} does not match this "
                f"journal's execution scope {self._execution_id!r}"
            )
        if _digest(frozen.evidence) != frozen.evidence_digest:
            raise ValueError(
                "governance-evidence record integrity mismatch: recorded "
                "evidence_digest does not match the record's evidence"
            )
        key = (
            frozen.execution_id,
            frozen.stage_id,
            frozen.invocation_id,
            frozen.subject_id,
            frozen.enforcement_point,
            int(frozen.decision_sequence),
        )
        with self._lock:
            existing = self._governance_evidence.get(key)
            if existing is not None:
                if existing.evidence_digest != frozen.evidence_digest:
                    raise JournalConflictError(
                        "conflicting governance-evidence record for identity "
                        f"tuple {key[1:]}: existing digest "
                        f"{existing.evidence_digest} != incoming digest "
                        f"{frozen.evidence_digest}"
                    )
                return self._isolated_governance_evidence(existing)
            self._governance_evidence[key] = frozen
        # EMJ-S05 deep-copy isolation: the write boundary hands out a
        # mutation-isolated copy, never the stored record itself.
        return self._isolated_governance_evidence(frozen)

    def lookup_governance_evidence(
        self,
        stage_id: str,
        invocation_id: str,
        subject_id: str,
        enforcement_point: str,
        decision_sequence: int,
    ) -> GovernanceEvidenceRecord | None:
        """Retrieve a governance-evidence record by its identity tuple.

        Write-side evidence API (mirrors the EMR-I/EMR-II boundary): returns
        None on explicit absence.
        """
        key = (
            self._execution_id,
            stage_id,
            invocation_id,
            subject_id,
            enforcement_point,
            int(decision_sequence),
        )
        with self._lock:
            found = self._governance_evidence.get(key)
        if found is None:
            return None
        return self._isolated_governance_evidence(found)

    def governance_evidence_records(self) -> list[GovernanceEvidenceRecord]:
        """All stored governance-evidence records (evidence helper; isolated)."""
        with self._lock:
            found = list(self._governance_evidence.values())
        return [self._isolated_governance_evidence(record) for record in found]

    def verify_governance_evidence_integrity(
        self, record: GovernanceEvidenceRecord
    ) -> bool:
        """Recompute the stored evidence digest and compare (EMJ-S06 convention).

        Mirrors ``verify_integrity``: the record's identity tuple locates the
        AUTHORITATIVE stored record; missing records fail (``False``), never
        fabricate an acceptance.
        """
        with self._lock:
            found = self._governance_evidence.get(
                (
                    record.execution_id,
                    record.stage_id,
                    record.invocation_id,
                    record.subject_id,
                    record.enforcement_point,
                    int(record.decision_sequence),
                )
            )
        if found is None:
            return False
        return _digest(found.evidence) == found.evidence_digest

    def _frozen_governance_evidence(
        self, record: GovernanceEvidenceRecord
    ) -> GovernanceEvidenceRecord:
        """Deep-copy the governance evidence away from the caller's graph."""
        return GovernanceEvidenceRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            invocation_id=record.invocation_id,
            subject_id=record.subject_id,
            enforcement_point=record.enforcement_point,
            decision_sequence=record.decision_sequence,
            evidence_digest=record.evidence_digest,
            evidence=copy.deepcopy(dict(record.evidence)),
            record_version=record.record_version,
        )

    def _isolated_governance_evidence(
        self, record: GovernanceEvidenceRecord
    ) -> GovernanceEvidenceRecord:
        """Hand out a mutation-isolated copy of a stored governance record."""
        return GovernanceEvidenceRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            invocation_id=record.invocation_id,
            subject_id=record.subject_id,
            enforcement_point=record.enforcement_point,
            decision_sequence=record.decision_sequence,
            evidence_digest=record.evidence_digest,
            evidence=copy.deepcopy(record.evidence),
            record_version=record.record_version,
        )

    # ------------------------------------------------------------------
    # WS-7 W7-M3: error-termination journalling (additive, evidence-only).

    def record_error_termination(
        self, record: ErrorTerminationRecord
    ) -> ErrorTerminationRecord:
        """Record one error/termination evidence record; explicit duplicates.

        Mirrors the accepted-output ``record`` contract exactly: execution
        scope guard, schema-version validation, write-time digest
        verification, idempotent identical duplicates and loud
        ``JournalConflictError`` on digest conflict (no silent overwrite,
        ever).

        Evidence-only (commission §2.2): recording evidence retries no
        operation, invokes no handler, changes no transition and alters no
        pre-existing record's identity or digest.
        """

        frozen = self._frozen_error_termination(record)
        if frozen.execution_id != self._execution_id:
            raise ValueError(
                "error-termination record execution identity mismatch: record "
                f"execution_id {frozen.execution_id!r} does not match this "
                f"journal's execution scope {self._execution_id!r}"
            )
        payload_schema = frozen.payload.get("schema_version")
        if payload_schema != WS7_ERROR_TERMINATION_SCHEMA_VERSION:
            raise ValueError(
                "error-termination record schema_version mismatch: expected "
                f"{WS7_ERROR_TERMINATION_SCHEMA_VERSION!r}, got {payload_schema!r}"
            )
        if _digest(frozen.payload) != frozen.record_digest:
            raise ValueError(
                "error-termination record integrity mismatch: recorded "
                "record_digest does not match the record's payload"
            )
        key = (
            frozen.execution_id,
            frozen.stage_id,
            int(frozen.invocation_index),
            frozen.event_kind,
            int(frozen.event_sequence),
        )
        with self._lock:
            existing = self._error_terminations.get(key)
            if existing is not None:
                if existing.record_digest != frozen.record_digest:
                    raise JournalConflictError(
                        "conflicting error-termination record for identity "
                        f"tuple {key[1:]}: existing digest "
                        f"{existing.record_digest} != incoming digest "
                        f"{frozen.record_digest}"
                    )
                return self._isolated_error_termination(existing)
            self._error_terminations[key] = frozen
        # EMJ-S05 deep-copy isolation: the write boundary hands out a
        # mutation-isolated copy, never the stored record itself.
        return self._isolated_error_termination(frozen)

    def lookup_error_termination(
        self,
        stage_id: str,
        invocation_index: int,
        event_kind: str,
        event_sequence: int,
    ) -> ErrorTerminationRecord | None:
        """Retrieve an error-termination record by its identity tuple.

        Write-side evidence API (mirrors the EMR-I/EMR-II boundary): returns
        None on explicit absence.
        """

        key = (
            self._execution_id,
            stage_id,
            int(invocation_index),
            event_kind,
            int(event_sequence),
        )
        with self._lock:
            found = self._error_terminations.get(key)
        if found is None:
            return None
        return self._isolated_error_termination(found)

    def error_termination_records(self) -> list[ErrorTerminationRecord]:
        """All stored error-termination records (evidence helper; isolated)."""

        with self._lock:
            found = list(self._error_terminations.values())
        return [self._isolated_error_termination(record) for record in found]

    def error_termination_sequence(
        self, stage_id: str, invocation_index: int, event_kind: str
    ) -> int:
        """Next deterministic event sequence for one (stage, invocation, kind).

        Commission §7: the event sequence distinguishes multiple errors
        within one invocation. It is derived from the journal's own recorded
        population — deterministic within the execution, stable across
        recorded replay, never a process-global mutable counter.
        """

        with self._lock:
            return sum(
                1
                for key in self._error_terminations
                if key[1] == stage_id
                and key[2] == int(invocation_index)
                and key[3] == event_kind
            )

    def verify_error_termination_integrity(
        self, record: ErrorTerminationRecord
    ) -> bool:
        """Recompute the stored payload digest and compare (EMJ-S06 convention).

        Mirrors ``verify_integrity``: the record's identity tuple locates the
        AUTHORITATIVE stored record; missing records fail (``False``), never
        fabricate an acceptance.
        """

        with self._lock:
            found = self._error_terminations.get(
                (
                    record.execution_id,
                    record.stage_id,
                    int(record.invocation_index),
                    record.event_kind,
                    int(record.event_sequence),
                )
            )
        if found is None:
            return False
        return _digest(found.payload) == found.record_digest

    def reconstruct_error_termination(
        self, record: ErrorTerminationRecord
    ) -> Mapping[str, Any]:
        """Journal-backed reconstruction of one recorded error/termination.

        Commission §8: recorded reconstruction verifies the record's schema
        version and digest, verifies its execution identity against this
        journal's scope, locates the AUTHORITATIVE stored record by identity
        and hands out an isolated deep copy of its payload. Zero provider,
        tool or Registry/CSP calls are involved — this is a pure in-memory
        journal operation.

        Fail-explicit (NEG11/NEG12/NEG13 and fixtures F33/F34):
        * execution-identity mismatch → ``ValueError`` (cross-execution
          isolation);
        * schema-version mismatch → ``ValueError``;
        * identity not found in this journal → ``ValueError`` (missing
          recorded evidence);
        * incoming record digest differing from the stored record →
          ``JournalConflictError`` (conflicting recorded evidence);
        * stored payload no longer hashing to its recorded digest →
          ``ValueError`` (tampered evidence).
        """

        if record.execution_id != self._execution_id:
            raise ValueError(
                "error-termination reconstruction execution identity mismatch: "
                f"record execution_id {record.execution_id!r} does not match "
                f"this journal's execution scope {self._execution_id!r}"
            )
        key = (
            record.execution_id,
            record.stage_id,
            int(record.invocation_index),
            record.event_kind,
            int(record.event_sequence),
        )
        with self._lock:
            found = self._error_terminations.get(key)
        if found is None:
            raise ValueError(
                "error-termination reconstruction missing recorded evidence: "
                f"no stored record for identity tuple {key[1:]}"
            )
        if record.record_digest != found.record_digest:
            raise JournalConflictError(
                "conflicting error-termination record for identity tuple "
                f"{key[1:]}: existing digest {found.record_digest} != incoming "
                f"digest {record.record_digest}"
            )
        payload_schema = found.payload.get("schema_version")
        if payload_schema != WS7_ERROR_TERMINATION_SCHEMA_VERSION:
            raise ValueError(
                "error-termination reconstruction schema_version mismatch: "
                f"expected {WS7_ERROR_TERMINATION_SCHEMA_VERSION!r}, got "
                f"{payload_schema!r}"
            )
        if _digest(found.payload) != found.record_digest:
            raise ValueError(
                "error-termination reconstruction integrity failure: stored "
                "payload digest does not match the recorded record_digest "
                "(tampered evidence)"
            )
        return copy.deepcopy(dict(found.payload))

    def _frozen_error_termination(
        self, record: ErrorTerminationRecord
    ) -> ErrorTerminationRecord:
        """Deep-copy the error-termination payload away from the caller's graph."""

        return ErrorTerminationRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            invocation_index=record.invocation_index,
            event_kind=record.event_kind,
            event_sequence=record.event_sequence,
            record_digest=record.record_digest,
            payload=copy.deepcopy(dict(record.payload)),
            record_version=record.record_version,
        )

    def _isolated_error_termination(
        self, record: ErrorTerminationRecord
    ) -> ErrorTerminationRecord:
        """Hand out a mutation-isolated copy of a stored error-termination record."""

        return ErrorTerminationRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            invocation_index=record.invocation_index,
            event_kind=record.event_kind,
            event_sequence=record.event_sequence,
            record_digest=record.record_digest,
            payload=copy.deepcopy(record.payload),
            record_version=record.record_version,
        )

    # ------------------------------------------------------------------
    # WS-LE LE-M2: publication journalling (additive, evidence-only).

    def record_publication(self, record: PublicationRecord) -> PublicationRecord:
        """Record one publication evidence record; explicit duplicates.

        Mirrors the error-termination ``record_error_termination`` contract
        exactly: execution scope guard, schema-version validation, write-time
        digest verification, idempotent identical duplicates and loud
        ``JournalConflictError`` on digest conflict (no silent overwrite,
        ever).

        Evidence-only: recording evidence publishes nothing, mutates no
        namespace and alters no pre-existing record's identity or digest.
        """

        frozen = self._frozen_publication(record)
        if frozen.execution_id != self._execution_id:
            raise ValueError(
                "publication record execution identity mismatch: record "
                f"execution_id {frozen.execution_id!r} does not match this "
                f"journal's execution scope {self._execution_id!r}"
            )
        payload_schema = frozen.payload.get("schema_version")
        if payload_schema != WSLE_PUBLICATION_SCHEMA_VERSION:
            raise ValueError(
                "publication record schema_version mismatch: expected "
                f"{WSLE_PUBLICATION_SCHEMA_VERSION!r}, got {payload_schema!r}"
            )
        if _digest(frozen.payload) != frozen.record_digest:
            raise ValueError(
                "publication record integrity mismatch: recorded "
                "record_digest does not match the record's payload"
            )
        key = (
            frozen.execution_id,
            frozen.stage_id,
            frozen.name,
            int(frozen.source_order),
        )
        with self._lock:
            existing = self._publications.get(key)
            if existing is not None:
                if existing.record_digest != frozen.record_digest:
                    raise JournalConflictError(
                        "conflicting publication record for identity tuple "
                        f"{key[1:]}: existing digest "
                        f"{existing.record_digest} != incoming digest "
                        f"{frozen.record_digest}"
                    )
                return self._isolated_publication(existing)
            self._publications[key] = frozen
        # EMJ-S05 deep-copy isolation: the write boundary hands out a
        # mutation-isolated copy, never the stored record itself.
        return self._isolated_publication(frozen)

    def lookup_publication(
        self, stage_id: str, name: str, source_order: int
    ) -> PublicationRecord | None:
        """Locate one stored publication record by identity (isolated copy)."""

        key = (self._execution_id, stage_id, name, int(source_order))
        with self._lock:
            found = self._publications.get(key)
        if found is None:
            return None
        return self._isolated_publication(found)

    def publication_records(self) -> list[PublicationRecord]:
        """All stored publication records (evidence helper; isolated)."""

        with self._lock:
            found = list(self._publications.values())
        return [self._isolated_publication(record) for record in found]

    def verify_publication_integrity(self, record: PublicationRecord) -> bool:
        """Recompute the stored payload digest and compare (EMJ-S06 convention).

        Mirrors ``verify_error_termination_integrity``: the record's identity
        tuple locates the AUTHORITATIVE stored record; missing records fail
        (``False``), never fabricate an acceptance.
        """

        with self._lock:
            found = self._publications.get(
                (
                    record.execution_id,
                    record.stage_id,
                    record.name,
                    int(record.source_order),
                )
            )
        if found is None:
            return False
        return _digest(found.payload) == found.record_digest

    def reconstruct_publication(
        self, record: PublicationRecord
    ) -> Mapping[str, Any]:
        """Journal-backed reconstruction of one recorded publication (LE-M2).

        Verifies the record's schema version and digest, verifies its
        execution identity against this journal's scope, locates the
        AUTHORITATIVE stored record by identity and hands out an isolated
        deep copy of its payload. Zero provider, tool or Registry/CSP calls
        are involved — this is a pure in-memory journal operation.

        Fail-explicit:
        * execution-identity mismatch → ``ValueError`` (cross-execution
          isolation);
        * schema-version mismatch → ``ValueError``;
        * identity not found in this journal → ``ValueError`` (missing
          recorded evidence);
        * incoming record digest differing from the stored record →
          ``JournalConflictError`` (conflicting recorded evidence);
        * stored payload no longer hashing to its recorded digest →
          ``ValueError`` (tampered evidence).
        """

        if record.execution_id != self._execution_id:
            raise ValueError(
                "publication reconstruction execution identity mismatch: "
                f"record execution_id {record.execution_id!r} does not match "
                f"this journal's execution scope {self._execution_id!r}"
            )
        key = (
            record.execution_id,
            record.stage_id,
            record.name,
            int(record.source_order),
        )
        with self._lock:
            found = self._publications.get(key)
        if found is None:
            raise ValueError(
                "publication reconstruction missing recorded evidence: "
                f"no stored record for identity tuple {key[1:]}"
            )
        if record.record_digest != found.record_digest:
            raise JournalConflictError(
                "conflicting publication record for identity tuple "
                f"{key[1:]}: existing digest {found.record_digest} != incoming "
                f"digest {record.record_digest}"
            )
        payload_schema = found.payload.get("schema_version")
        if payload_schema != WSLE_PUBLICATION_SCHEMA_VERSION:
            raise ValueError(
                "publication reconstruction schema_version mismatch: "
                f"expected {WSLE_PUBLICATION_SCHEMA_VERSION!r}, got "
                f"{payload_schema!r}"
            )
        if _digest(found.payload) != found.record_digest:
            raise ValueError(
                "publication reconstruction integrity failure: stored "
                "payload digest does not match the recorded record_digest "
                "(tampered evidence)"
            )
        return copy.deepcopy(dict(found.payload))

    def _frozen_publication(self, record: PublicationRecord) -> PublicationRecord:
        """Deep-copy the publication payload away from the caller's graph."""

        return PublicationRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            name=record.name,
            source_order=record.source_order,
            record_digest=record.record_digest,
            payload=copy.deepcopy(dict(record.payload)),
            record_version=record.record_version,
        )

    def _isolated_publication(self, record: PublicationRecord) -> PublicationRecord:
        """Hand out a mutation-isolated copy of a stored publication record."""

        return PublicationRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            name=record.name,
            source_order=record.source_order,
            record_digest=record.record_digest,
            payload=copy.deepcopy(record.payload),
            record_version=record.record_version,
        )

    # ------------------------------------------------------------------
    # WS-LE LE-M3: iteration/fan-out invocation journalling (additive).

    def record_iteration(self, record: IterationRecord) -> IterationRecord:
        """Record one iteration/fan-out invocation record; explicit duplicates.

        Mirrors the publication ``record_publication`` contract exactly:
        execution scope guard, schema-version validation, write-time digest
        verification, idempotent identical duplicates and loud
        ``JournalConflictError`` on digest conflict (no silent overwrite,
        ever).

        Evidence-only: recording evidence invokes nothing, retries nothing
        and alters no pre-existing record's identity or digest.
        """

        frozen = self._frozen_iteration(record)
        if frozen.execution_id != self._execution_id:
            raise ValueError(
                "iteration record execution identity mismatch: record "
                f"execution_id {frozen.execution_id!r} does not match this "
                f"journal's execution scope {self._execution_id!r}"
            )
        payload_schema = frozen.payload.get("schema_version")
        if payload_schema != WSLE_ITERATION_SCHEMA_VERSION:
            raise ValueError(
                "iteration record schema_version mismatch: expected "
                f"{WSLE_ITERATION_SCHEMA_VERSION!r}, got {payload_schema!r}"
            )
        if _digest(frozen.payload) != frozen.record_digest:
            raise ValueError(
                "iteration record integrity mismatch: recorded "
                "record_digest does not match the record's payload"
            )
        key = (
            frozen.execution_id,
            frozen.stage_id,
            frozen.construct,
            frozen.path,
            int(frozen.ordinal),
            int(frozen.invocation_index),
        )
        with self._lock:
            existing = self._iterations.get(key)
            if existing is not None:
                if existing.record_digest != frozen.record_digest:
                    raise JournalConflictError(
                        "conflicting iteration record for identity tuple "
                        f"{key[1:]}: existing digest "
                        f"{existing.record_digest} != incoming digest "
                        f"{frozen.record_digest}"
                    )
                return self._isolated_iteration(existing)
            self._iterations[key] = frozen
        # EMJ-S05 deep-copy isolation: the write boundary hands out a
        # mutation-isolated copy, never the stored record itself.
        return self._isolated_iteration(frozen)

    def lookup_iteration(
        self,
        stage_id: str,
        construct: str,
        path: str,
        ordinal: int,
        invocation_index: int,
    ) -> IterationRecord | None:
        """Locate one stored iteration record by identity (isolated copy)."""

        key = (
            self._execution_id,
            stage_id,
            construct,
            path,
            int(ordinal),
            int(invocation_index),
        )
        with self._lock:
            found = self._iterations.get(key)
        if found is None:
            return None
        return self._isolated_iteration(found)

    def iteration_records(self) -> list[IterationRecord]:
        """All stored iteration records (evidence helper; isolated)."""

        with self._lock:
            found = list(self._iterations.values())
        return [self._isolated_iteration(record) for record in found]

    def verify_iteration_integrity(self, record: IterationRecord) -> bool:
        """Recompute the stored payload digest and compare (EMJ-S06 convention).

        Mirrors ``verify_publication_integrity``: the record's identity tuple
        locates the AUTHORITATIVE stored record; missing records fail
        (``False``), never fabricate an acceptance.
        """

        with self._lock:
            found = self._iterations.get(
                (
                    record.execution_id,
                    record.stage_id,
                    record.construct,
                    record.path,
                    int(record.ordinal),
                    int(record.invocation_index),
                )
            )
        if found is None:
            return False
        return _digest(found.payload) == found.record_digest

    def reconstruct_iteration(self, record: IterationRecord) -> Mapping[str, Any]:
        """Journal-backed reconstruction of one recorded invocation (LE-M3).

        Verifies the record's schema version and digest, verifies its
        execution identity against this journal's scope, locates the
        AUTHORITATIVE stored record by identity and hands out an isolated
        deep copy of its payload. Zero provider, tool or Registry/CSP calls
        are involved — this is a pure in-memory journal operation.

        Fail-explicit:
        * execution-identity mismatch → ``ValueError`` (cross-execution
          isolation);
        * schema-version mismatch → ``ValueError``;
        * identity not found in this journal → ``ValueError`` (missing
          recorded evidence);
        * incoming record digest differing from the stored record →
          ``JournalConflictError`` (conflicting recorded evidence);
        * stored payload no longer hashing to its recorded digest →
          ``ValueError`` (tampered evidence).
        """

        if record.execution_id != self._execution_id:
            raise ValueError(
                "iteration reconstruction execution identity mismatch: "
                f"record execution_id {record.execution_id!r} does not match "
                f"this journal's execution scope {self._execution_id!r}"
            )
        key = (
            record.execution_id,
            record.stage_id,
            record.construct,
            record.path,
            int(record.ordinal),
            int(record.invocation_index),
        )
        with self._lock:
            found = self._iterations.get(key)
        if found is None:
            raise ValueError(
                "iteration reconstruction missing recorded evidence: "
                f"no stored record for identity tuple {key[1:]}"
            )
        if record.record_digest != found.record_digest:
            raise JournalConflictError(
                "conflicting iteration record for identity tuple "
                f"{key[1:]}: existing digest {found.record_digest} != incoming "
                f"digest {record.record_digest}"
            )
        payload_schema = found.payload.get("schema_version")
        if payload_schema != WSLE_ITERATION_SCHEMA_VERSION:
            raise ValueError(
                "iteration reconstruction schema_version mismatch: "
                f"expected {WSLE_ITERATION_SCHEMA_VERSION!r}, got "
                f"{payload_schema!r}"
            )
        if _digest(found.payload) != found.record_digest:
            raise ValueError(
                "iteration reconstruction integrity failure: stored "
                "payload digest does not match the recorded record_digest "
                "(tampered evidence)"
            )
        return copy.deepcopy(dict(found.payload))

    def _frozen_iteration(self, record: IterationRecord) -> IterationRecord:
        """Deep-copy the iteration payload away from the caller's graph."""

        return IterationRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            construct=record.construct,
            path=record.path,
            ordinal=record.ordinal,
            invocation_index=record.invocation_index,
            record_digest=record.record_digest,
            payload=copy.deepcopy(dict(record.payload)),
            record_version=record.record_version,
        )

    def _isolated_iteration(self, record: IterationRecord) -> IterationRecord:
        """Hand out a mutation-isolated copy of a stored iteration record."""

        return IterationRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            construct=record.construct,
            path=record.path,
            ordinal=record.ordinal,
            invocation_index=record.invocation_index,
            record_digest=record.record_digest,
            payload=copy.deepcopy(record.payload),
            record_version=record.record_version,
        )

    def _frozen_collective(self, record: CollectiveResultRecord) -> CollectiveResultRecord:
        """Deep-copy the collective result away from the caller's graph."""
        return CollectiveResultRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            decision_procedure=record.decision_procedure,
            result_digest=record.result_digest,
            result=copy.deepcopy(dict(record.result)),
            record_version=record.record_version,
        )

    def _isolated_collective(
        self, record: CollectiveResultRecord
    ) -> CollectiveResultRecord:
        """Hand out a mutation-isolated copy of a stored collective record."""
        return CollectiveResultRecord(
            execution_id=record.execution_id,
            stage_id=record.stage_id,
            decision_procedure=record.decision_procedure,
            result_digest=record.result_digest,
            result=copy.deepcopy(record.result),
            record_version=record.record_version,
        )


# Module-level execution-scoped registry, keyed by ``(execution_id,
# id(owner_instance))``. See the module docstring for the two-part anchor
# rationale. Journals are created on first record for an execution and
# released explicitly via ``release_execution`` (determination §3.1
# lifetime policy: process-lifetime in-memory storage until explicit
# release; never silently shared between unrelated executions). The owner
# instance is held strongly so its id() cannot be reused while registered.
_journals: dict[tuple[str, int], tuple[Any, AcceptedOutputJournal]] = {}
_registry_lock = threading.Lock()


def journal_for_execution(execution_id: str, owner: Any) -> AcceptedOutputJournal:
    """Return (creating on first use) the journal for one execution.

    ``owner`` is the execution-instance anchor (the executing
    ``DefaultStageExecutor`` on the canonical path).
    """
    key = (execution_id, id(owner))
    with _registry_lock:
        entry = _journals.get(key)
        if entry is not None:
            return entry[1]
        journal = AcceptedOutputJournal(execution_id)
        _journals[key] = (owner, journal)
    return journal


def release_execution(execution_id: str) -> None:
    """Explicitly release every journal for one execution identity.

    Lifetime/cleanup: drops the journal entries (and the strong owner
    references) for all owner instances registered under ``execution_id``.
    """
    with _registry_lock:
        for key in [key for key in _journals if key[0] == execution_id]:
            del _journals[key]


def journals_for_execution_id(execution_id: str) -> list[AcceptedOutputJournal]:
    """Read-only evidence accessor: every journal registered under one
    execution identity (all owner instances). EMR-I acceptance evidence
    uses this to reach the journal written by a completed canonical
    execution; it performs no lookup contract itself (EMR-II boundary)."""
    with _registry_lock:
        return [
            entry[1] for key, entry in _journals.items() if key[0] == execution_id
        ]


def journal_record_count(execution_id: str, owner: Any) -> int:
    """Records currently held for one execution scope (evidence helper)."""
    with _registry_lock:
        entry = _journals.get((execution_id, id(owner)))
    if entry is None:
        return 0
    journal = entry[1]
    with journal._lock:
        return len(journal._records)


def build_accepted_output_record(
    *,
    execution_id: str,
    stage_id: str,
    invocation_index: int,
    persona_name: str,
    persona_version: str,
    arguments: Mapping[str, Any],
    schema_plan: Mapping[str, Any] | None,
    value: Any,
    materialisation: str,
    provider: str,
    model: str | None,
    governance: str,
    governance_schema_version: str | None,
    member_id: str | None = None,
    output_index: int | None = None,
    authored_alias: str | None = None,
    model_attribution: Mapping[str, Any] | None = None,
) -> AcceptedOutputRecord:
    """Compose an accepted-output record at the acceptance boundary.

    Identity and integrity fields are derived here so the write-site in
    ``stage_executor.py`` stays a single additive call:

    * ``input_hash`` — the existing canonical ``compute_input_hash`` over the
      RESOLVED invocation arguments (existing identity machinery; no new
      digest algorithm).
    * ``schema_identity`` — digest of the normalised schema plan
      (``rules`` + ``type_tokens``) for structured outputs; ``None`` for
      opaque-text outputs (no authored schema declared, PM-18).
    * ``output_digest`` — canonical-JSON digest of the accepted typed value.
    * ``acceptance`` is fixed at ``"accepted"``: this factory is only ever
      invoked AFTER the acceptance boundary has established a successful
      result; failed, refused, parse-failed and schema-invalid executions
      structurally never reach the write site (EMJ-W10/W11).
    * WS6-C M5: ``member_id``/``output_index`` are the per-document identity
      dimensions; ``authored_alias`` is provenance only.
      ``record_version`` is derived: ``2`` when any identity dimension is
      present, ``1`` for the legacy shape (all identity dimensions ``None``
      — including the alias-only carriage case, where ``authored_alias`` is
      provenance and identity stays legacy).
    """
    if materialisation == "structured":
        schema_identity: str | None = compute_input_hash(
            {
                "rules": dict(schema_plan.get("rules") or {}),
                "type_tokens": dict(schema_plan.get("type_tokens") or {}),
            }
        )
    elif materialisation == "opaque_text":
        schema_identity = None
    else:
        raise ValueError(f"unsupported materialisation {materialisation!r}")
    return AcceptedOutputRecord(
        execution_id=execution_id,
        stage_id=stage_id,
        invocation_index=int(invocation_index),
        persona_name=persona_name,
        persona_version=persona_version,
        input_hash=compute_input_hash(dict(arguments)),
        schema_identity=schema_identity,
        output_digest=_digest(value),
        materialisation=materialisation,
        provider=provider,
        model=model,
        governance=governance,
        governance_schema_version=governance_schema_version,
        acceptance="accepted",
        value=value,
        member_id=member_id,
        output_index=output_index,
        authored_alias=authored_alias,
        record_version=2 if (member_id is not None or output_index is not None) else 1,
        # W7-M5: deep-copied at the boundary, mirroring the value contract.
        model_attribution=(
            copy.deepcopy(dict(model_attribution))
            if model_attribution is not None
            else None
        ),
    )


def output_digest(value: Any) -> str:
    """Public canonical-JSON SHA-256 digest of an accepted output value.

    WS6-C M5: the same digest convention as the journal's internal
    ``_digest`` (sort keys, compact separators, non-ASCII preserved), exposed
    so the collective-result write site can record per-document accepted-output
    reference digests that match the journal's own stored record digests.
    """
    return _digest(value)
