"""X.8.4.8 — Security determinism model.

Defines the canonical determinism rules for all security-relevant operations,
including trust classification, provenance validation, evaluator behaviour,
runtime enforcement, federated enforcement, diagnostics, envelope hashing,
and replay.

This module is the authoritative source for:

- determinism rules and their canonical identifiers
- determinism violation records (immutable, severity-BLOCK)
- assertion functions for each security surface
- canonical ordering constants consumed by all security surfaces
- the master ``validate_security_determinism`` validator
- nondeterministic-token detection

Design principles
-----------------
- Every function is pure: given identical inputs, it returns identical outputs.
- Violations are always severity ``BLOCK``.
- No function imports at runtime from outside the chorais.execution package
  (aside from canonical_hash which is a stable replay-contract import).
- No function depends on system clock, environment variables, or node identity.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any, Sequence

from chorais.runtime.replay_contract import canonical_hash, canonical_json


# ---------------------------------------------------------------------------
# Canonical ordering constants — single authoritative source for all surfaces
# ---------------------------------------------------------------------------

#: Trust classification order: higher value = higher privilege.
#: Used for monotonic trust comparisons across all security surfaces.
CANONICAL_TRUST_ORDER: dict[str, int] = {
    "unknown": 0,
    "untrusted": 1,
    "guest": 2,
    "trusted": 3,
}

#: Extended trust rank including provider/federation aliases.
CANONICAL_TRUST_RANK: dict[str, int] = {
    "untrusted": 0,
    "guest": 1,
    "external": 2,
    "partner": 3,
    "authorized": 4,
    "trusted": 5,
    "high_trust": 6,
}

#: Severity order for deterministic diagnostic sorting.  Lower = more severe.
CANONICAL_SEVERITY_ORDER: dict[str, int] = {
    "BLOCK": 0,
    "ERROR": 1,
    "WARN": 2,
    "INFO": 3,
}

#: Evaluator order for deterministic pipeline sequencing.  Lower = earlier.
CANONICAL_EVALUATOR_ORDER: dict[str, int] = {
    "security": 0,
    "governance": 1,
    "precedence": 2,
    "federation": 3,
    "compatibility": 4,
    "replay_sealing": 5,
}

#: Severity assigned to every determinism violation.
DETERMINISM_VIOLATION_SEVERITY: str = "BLOCK"

#: Tokens whose presence in a serialised payload indicates nondeterministic input.
NONDETERMINISTIC_TOKENS: frozenset[str] = frozenset(
    {"random", "randint", "uuid4", "os.environ", "time.time", "datetime.now"}
)


# ---------------------------------------------------------------------------
# Error
# ---------------------------------------------------------------------------


class SecurityDeterminismError(RuntimeError):
    """Raised when a hard determinism invariant is violated."""


# ---------------------------------------------------------------------------
# Determinism rule enumeration
# ---------------------------------------------------------------------------


class DeterminismRule(str, Enum):
    """Canonical determinism rules for all security surfaces (X.8.4.8)."""

    TRUST_CLASSIFICATION = "trust_classification"
    PROVENANCE_VALIDATION = "provenance_validation"
    EVALUATOR_BEHAVIOUR = "evaluator_behaviour"
    RUNTIME_ENFORCEMENT = "runtime_enforcement"
    FEDERATED_ENFORCEMENT = "federated_enforcement"
    DIAGNOSTICS = "diagnostics"
    ENVELOPE_HASH = "envelope_hash"
    REPLAY = "replay"


# ---------------------------------------------------------------------------
# Violation record
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class DeterminismViolation:
    """Immutable record of a single determinism violation.

    Every violation is severity BLOCK per §3.4, §4.5, and §9 of X.8.4.8.
    """

    rule: str
    surface: str
    detail: str
    severity: str = DETERMINISM_VIOLATION_SEVERITY

    def canonical_payload(self) -> dict[str, str]:
        return {
            "rule": self.rule,
            "surface": self.surface,
            "detail": self.detail,
            "severity": self.severity,
        }


# ---------------------------------------------------------------------------
# Validation result
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class DeterminismValidationResult:
    """Aggregated result of one or more determinism checks."""

    valid: bool
    violations: tuple[DeterminismViolation, ...]

    def assert_valid(self) -> None:
        """Raise :class:`SecurityDeterminismError` if any violations exist."""
        if not self.valid:
            details = "; ".join(v.detail for v in self.violations)
            raise SecurityDeterminismError(
                f"Security determinism violated: {details}"
            )

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "valid": self.valid,
            "violations": [v.canonical_payload() for v in self.violations],
        }


# ---------------------------------------------------------------------------
# Nondeterministic-token detection
# ---------------------------------------------------------------------------


def has_nondeterministic_token(value: Any) -> bool:
    """Return True if ``value`` serialises to a string containing a forbidden token.

    Checks the lowercased string representation of ``value`` against
    :data:`NONDETERMINISTIC_TOKENS`.  Used as an early guard at runtime
    boundaries.
    """
    serialised = str(value).lower()
    return any(token in serialised for token in NONDETERMINISTIC_TOKENS)


def nondeterministic_tokens_present(value: Any) -> list[str]:
    """Return the list of forbidden tokens found in ``value``'s string form."""
    serialised = str(value).lower()
    return [token for token in sorted(NONDETERMINISTIC_TOKENS) if token in serialised]


# ---------------------------------------------------------------------------
# Trust classification determinism
# ---------------------------------------------------------------------------


def is_canonical_trust_ordering(trust_levels: Sequence[str]) -> bool:
    """Return True if *trust_levels* are in canonical descending order.

    Canonical order (descending privilege): trusted > guest > untrusted > unknown.
    An empty sequence is vacuously canonical.
    """
    ranks = [CANONICAL_TRUST_ORDER.get(str(t).lower().strip(), -1) for t in trust_levels]
    return all(ranks[i] >= ranks[i + 1] for i in range(len(ranks) - 1))


def assert_trust_classification_deterministic(
    trust_a: str,
    trust_b: str,
    context_label: str = "",
) -> DeterminismValidationResult:
    """Assert that two independent trust classifications of identical inputs match.

    Both ``trust_a`` and ``trust_b`` are the normalised trust level strings
    produced by two separate classification runs with identical inputs.

    A mismatch is a BLOCK-severity determinism violation (§3.4).
    """
    violations: list[DeterminismViolation] = []
    if str(trust_a).lower().strip() != str(trust_b).lower().strip():
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.TRUST_CLASSIFICATION,
                surface=context_label or "trust_classification",
                detail=(
                    f"Trust classification divergence: got {trust_a!r} and {trust_b!r}; "
                    "identical inputs must produce identical trust levels"
                ),
            )
        )
    return DeterminismValidationResult(valid=not violations, violations=tuple(violations))


# ---------------------------------------------------------------------------
# Provenance chain determinism
# ---------------------------------------------------------------------------


def assert_provenance_chain_deterministic(
    chain_a: Sequence[str],
    chain_b: Sequence[str],
    context_label: str = "",
) -> DeterminismValidationResult:
    """Assert that two serialised provenance chains are identical.

    Each chain is a sequence of canonical hash strings produced by
    ``serialize_provenance_chain`` (X.8.4.6).  A mismatch is a BLOCK-severity
    determinism violation (§4.5).
    """
    violations: list[DeterminismViolation] = []
    if tuple(chain_a) != tuple(chain_b):
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.PROVENANCE_VALIDATION,
                surface=context_label or "provenance_chain",
                detail=(
                    "Provenance chain divergence: chains differ for identical inputs; "
                    f"chain_a length={len(tuple(chain_a))}, chain_b length={len(tuple(chain_b))}"
                ),
            )
        )
    return DeterminismValidationResult(valid=not violations, violations=tuple(violations))


def assert_authority_allowlist_canonical(
    allowlist: Sequence[str],
    context_label: str = "",
) -> DeterminismValidationResult:
    """Assert that an authority allowlist is in canonical sorted order (§4.3)."""
    violations: list[DeterminismViolation] = []
    sorted_list = sorted(str(a) for a in allowlist)
    if list(allowlist) != sorted_list:
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.PROVENANCE_VALIDATION,
                surface=context_label or "authority_allowlist",
                detail=(
                    "Authority allowlist is not canonically sorted; "
                    "allowlists must be sorted for deterministic validation"
                ),
            )
        )
    return DeterminismValidationResult(valid=not violations, violations=tuple(violations))


# ---------------------------------------------------------------------------
# Diagnostics determinism
# ---------------------------------------------------------------------------


def is_canonical_severity_ordering(severities: Sequence[str]) -> bool:
    """Return True if *severities* are in canonical ascending order (BLOCK first).

    Canonical order: BLOCK(0) < ERROR(1) < WARN(2) < INFO(3).
    """
    ranks = [CANONICAL_SEVERITY_ORDER.get(str(s).upper().strip(), 999) for s in severities]
    return all(ranks[i] <= ranks[i + 1] for i in range(len(ranks) - 1))


def assert_diagnostics_deterministic(
    diags_a: Sequence[Any],
    diags_b: Sequence[Any],
    context_label: str = "",
    *,
    key_attr: str = "code",
) -> DeterminismValidationResult:
    """Assert that two diagnostic sequences from identical runs are identical.

    Compares code, severity, evaluator, and posture_domain of each diagnostic
    in order.  Ordering differences are treated as a violation.
    """
    violations: list[DeterminismViolation] = []

    def _fingerprint(diag: Any) -> tuple[str, str, str, str]:
        return (
            str(getattr(diag, "code", "")),
            str(getattr(diag, "severity", "")),
            str(getattr(diag, "evaluator", "")),
            str(getattr(diag, "posture_domain", "")),
        )

    fp_a = [_fingerprint(d) for d in diags_a]
    fp_b = [_fingerprint(d) for d in diags_b]

    if fp_a != fp_b:
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.DIAGNOSTICS,
                surface=context_label or "diagnostics",
                detail=(
                    f"Diagnostic sequence divergence: {len(fp_a)} vs {len(fp_b)} diagnostics; "
                    "identical runs must produce identical diagnostics in identical order"
                ),
            )
        )
    return DeterminismValidationResult(valid=not violations, violations=tuple(violations))


def assert_diagnostic_provenance_deterministic(
    provenance_a: Sequence[tuple[str, ...]],
    provenance_b: Sequence[tuple[str, ...]],
    context_label: str = "",
) -> DeterminismValidationResult:
    """Assert that per-diagnostic provenance tuples are identical across runs."""
    violations: list[DeterminismViolation] = []
    if [tuple(p) for p in provenance_a] != [tuple(p) for p in provenance_b]:
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.DIAGNOSTICS,
                surface=context_label or "diagnostic_provenance",
                detail=(
                    "Diagnostic provenance divergence: provenance tuples differ "
                    "across identical runs"
                ),
            )
        )
    return DeterminismValidationResult(valid=not violations, violations=tuple(violations))


# ---------------------------------------------------------------------------
# Evaluator behaviour determinism
# ---------------------------------------------------------------------------


def assert_evaluator_output_deterministic(
    allowed_a: bool,
    diagnostics_a: Sequence[Any],
    allowed_b: bool,
    diagnostics_b: Sequence[Any],
    context_label: str = "",
) -> DeterminismValidationResult:
    """Assert that two evaluator runs on identical inputs produce identical outputs.

    Per §5, evaluators must produce identical outputs for identical inputs.
    """
    violations: list[DeterminismViolation] = []

    if bool(allowed_a) != bool(allowed_b):
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.EVALUATOR_BEHAVIOUR,
                surface=context_label or "evaluator_allowed",
                detail=(
                    f"Evaluator allowed divergence: run A={allowed_a!r}, run B={allowed_b!r}; "
                    "identical inputs must produce identical allowed flag"
                ),
            )
        )

    diag_result = assert_diagnostics_deterministic(
        diagnostics_a, diagnostics_b,
        context_label or "evaluator_diagnostics",
    )
    violations.extend(diag_result.violations)

    return DeterminismValidationResult(valid=not violations, violations=tuple(violations))


# ---------------------------------------------------------------------------
# Runtime enforcement determinism
# ---------------------------------------------------------------------------


def assert_enforcement_deterministic(
    result_a: Any,
    result_b: Any,
    context_label: str = "",
) -> DeterminismValidationResult:
    """Assert that two enforcement results from identical inputs are identical.

    Compares ``allowed``, ``blocked``, ``security_level``, and diagnostic
    sequence fingerprints (§6).
    """
    violations: list[DeterminismViolation] = []

    for field_name in ("allowed", "blocked", "security_level"):
        val_a = getattr(result_a, field_name, None)
        val_b = getattr(result_b, field_name, None)
        if val_a != val_b:
            violations.append(
                DeterminismViolation(
                    rule=DeterminismRule.RUNTIME_ENFORCEMENT,
                    surface=context_label or f"enforcement.{field_name}",
                    detail=(
                        f"Enforcement field {field_name!r} divergence: "
                        f"run A={val_a!r}, run B={val_b!r}"
                    ),
                )
            )

    diags_a = getattr(result_a, "diagnostics", ())
    diags_b = getattr(result_b, "diagnostics", ())
    diag_result = assert_diagnostics_deterministic(
        diags_a, diags_b,
        context_label or "enforcement_diagnostics",
    )
    violations.extend(diag_result.violations)

    return DeterminismValidationResult(valid=not violations, violations=tuple(violations))


# ---------------------------------------------------------------------------
# Federated enforcement determinism
# ---------------------------------------------------------------------------


def assert_federated_enforcement_deterministic(
    result_a: Any,
    result_b: Any,
    context_label: str = "",
) -> DeterminismValidationResult:
    """Assert that two federated enforcement results are identical (§7).

    Compares ``allowed``, ``blocked``, ``security_level``, and the federated
    node classification on both results.
    """
    violations: list[DeterminismViolation] = []

    for field_name in ("allowed", "blocked", "security_level"):
        val_a = getattr(result_a, field_name, None)
        val_b = getattr(result_b, field_name, None)
        if val_a != val_b:
            violations.append(
                DeterminismViolation(
                    rule=DeterminismRule.FEDERATED_ENFORCEMENT,
                    surface=context_label or f"federated_enforcement.{field_name}",
                    detail=(
                        f"Federated enforcement field {field_name!r} divergence: "
                        f"run A={val_a!r}, run B={val_b!r}"
                    ),
                )
            )

    diags_a = getattr(result_a, "diagnostics", ())
    diags_b = getattr(result_b, "diagnostics", ())
    diag_result = assert_diagnostics_deterministic(
        diags_a, diags_b,
        context_label or "federated_enforcement_diagnostics",
    )
    violations.extend(diag_result.violations)

    return DeterminismValidationResult(valid=not violations, violations=tuple(violations))


# ---------------------------------------------------------------------------
# Envelope hash determinism
# ---------------------------------------------------------------------------


def assert_envelope_hash_deterministic(
    hash_a: str,
    hash_b: str,
    context_label: str = "",
) -> DeterminismValidationResult:
    """Assert that two independently computed envelope hashes are identical (§9).

    A mismatch is a BLOCK-severity determinism violation.
    """
    violations: list[DeterminismViolation] = []
    if str(hash_a) != str(hash_b):
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.ENVELOPE_HASH,
                surface=context_label or "envelope_hash",
                detail=(
                    "Envelope hash divergence: independently computed hashes differ; "
                    "identical envelope payloads must produce identical hashes"
                ),
            )
        )
    return DeterminismValidationResult(valid=not violations, violations=tuple(violations))


def assert_envelope_payload_canonical(
    payload: dict[str, Any],
    context_label: str = "",
) -> DeterminismValidationResult:
    """Assert that an envelope payload does not contain nondeterministic tokens (§9).

    Serialises the payload via ``canonical_hash`` first to catch any nested
    nondeterministic values.
    """
    violations: list[DeterminismViolation] = []
    try:
        serialised = canonical_json(payload)
    except Exception as exc:
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.ENVELOPE_HASH,
                surface=context_label or "envelope_payload",
                detail=f"Envelope payload is not canonicalisable: {exc}",
            )
        )
        return DeterminismValidationResult(valid=False, violations=tuple(violations))

    tokens = nondeterministic_tokens_present(serialised)
    if tokens:
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.ENVELOPE_HASH,
                surface=context_label or "envelope_payload",
                detail=(
                    "Nondeterministic tokens found in envelope payload: "
                    + ", ".join(repr(t) for t in tokens)
                ),
            )
        )
    return DeterminismValidationResult(valid=not violations, violations=tuple(violations))


# ---------------------------------------------------------------------------
# Replay determinism
# ---------------------------------------------------------------------------


def assert_replay_deterministic(
    *,
    original_allowed: bool,
    replay_allowed: bool,
    original_diagnostic_codes: Sequence[str],
    replay_diagnostic_codes: Sequence[str],
    original_envelope_hash: str,
    replay_envelope_hash: str,
    context_label: str = "",
) -> DeterminismValidationResult:
    """Assert that replay reconstruction is deterministically identical to original.

    Compares allowed flag, diagnostic codes (in order), and envelope hashes
    per §10 of X.8.4.8.
    """
    violations: list[DeterminismViolation] = []
    surface = context_label or "replay"

    if bool(original_allowed) != bool(replay_allowed):
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.REPLAY,
                surface=surface,
                detail=(
                    f"Replay allowed flag divergence: original={original_allowed!r}, "
                    f"replay={replay_allowed!r}"
                ),
            )
        )

    orig_codes = list(original_diagnostic_codes)
    rep_codes = list(replay_diagnostic_codes)
    if orig_codes != rep_codes:
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.REPLAY,
                surface=surface,
                detail=(
                    "Replay diagnostic codes divergence: "
                    f"original={orig_codes!r}, replay={rep_codes!r}"
                ),
            )
        )

    if str(original_envelope_hash) != str(replay_envelope_hash):
        violations.append(
            DeterminismViolation(
                rule=DeterminismRule.REPLAY,
                surface=surface,
                detail=(
                    "Replay envelope hash divergence: original and replay hashes differ"
                ),
            )
        )

    return DeterminismValidationResult(valid=not violations, violations=tuple(violations))


# ---------------------------------------------------------------------------
# Master validator
# ---------------------------------------------------------------------------


def validate_security_determinism(
    *,
    trust_pairs: Sequence[tuple[str, str]] | None = None,
    provenance_chain_pairs: Sequence[tuple[Sequence[str], Sequence[str]]] | None = None,
    diagnostics_pairs: Sequence[tuple[Sequence[Any], Sequence[Any]]] | None = None,
    enforcement_pairs: Sequence[tuple[Any, Any]] | None = None,
    federated_enforcement_pairs: Sequence[tuple[Any, Any]] | None = None,
    envelope_hash_pairs: Sequence[tuple[str, str]] | None = None,
    replay_checks: Sequence[dict[str, Any]] | None = None,
    context_label: str = "",
) -> DeterminismValidationResult:
    """Run all determinism checks and return an aggregated result.

    Each argument accepts zero or more pairs of (run_a, run_b) values
    produced from identical inputs.  All violations are BLOCK severity.

    Parameters
    ----------
    trust_pairs:
        Pairs of ``(trust_a, trust_b)`` strings to compare.
    provenance_chain_pairs:
        Pairs of ``(chain_a, chain_b)`` hash-tuple sequences to compare.
    diagnostics_pairs:
        Pairs of ``(diags_a, diags_b)`` diagnostic sequences to compare.
    enforcement_pairs:
        Pairs of ``(result_a, result_b)`` enforcement result objects to compare.
    federated_enforcement_pairs:
        Pairs of ``(result_a, result_b)`` federated enforcement results.
    envelope_hash_pairs:
        Pairs of ``(hash_a, hash_b)`` strings to compare.
    replay_checks:
        Dicts with keys matching keyword arguments of
        :func:`assert_replay_deterministic`.
    context_label:
        Optional label for context in violation messages.
    """
    all_violations: list[DeterminismViolation] = []

    for pair in trust_pairs or []:
        result = assert_trust_classification_deterministic(pair[0], pair[1], context_label)
        all_violations.extend(result.violations)

    for pair in provenance_chain_pairs or []:
        result = assert_provenance_chain_deterministic(pair[0], pair[1], context_label)
        all_violations.extend(result.violations)

    for pair in diagnostics_pairs or []:
        result = assert_diagnostics_deterministic(pair[0], pair[1], context_label)
        all_violations.extend(result.violations)

    for pair in enforcement_pairs or []:
        result = assert_enforcement_deterministic(pair[0], pair[1], context_label)
        all_violations.extend(result.violations)

    for pair in federated_enforcement_pairs or []:
        result = assert_federated_enforcement_deterministic(pair[0], pair[1], context_label)
        all_violations.extend(result.violations)

    for pair in envelope_hash_pairs or []:
        result = assert_envelope_hash_deterministic(pair[0], pair[1], context_label)
        all_violations.extend(result.violations)

    for check in replay_checks or []:
        result = assert_replay_deterministic(**check, context_label=context_label)
        all_violations.extend(result.violations)

    return DeterminismValidationResult(
        valid=not all_violations,
        violations=tuple(all_violations),
    )
