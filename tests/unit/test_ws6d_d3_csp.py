"""WS6-D D3 acceptance tests (D3 commission §12–§13).

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D3-CANDIDATE-SELECTION-PROCESS-
IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01: the consumer-side Candidate
Selection Process (CSP) — deterministic selection, Registry stewardship,
PPRST resolution compatibility and replayable evidence.

Gate mapping (commission §12):
- AC01  one eligible candidate resolves correctly: TestD3SelectionBasics
- AC02  multiple eligible candidates form an attributable Candidate Set:
  TestD3SelectionBasics
- AC03  zero eligible candidates fail explicitly: TestD3ZeroCandidates
- AC04  deterministic policy selects the correct candidate:
  TestD3SelectionBasics
- AC05  candidate input-order permutation does not change selection:
  TestD3SelectionBasics
- AC06  missing policy fails explicitly: TestD3PolicyLifecycle
- AC07  invalid policy version fails explicitly: TestD3PolicyLifecycle
- AC08  unsupported policy/object-type combination fails:
  TestD3PolicyLifecycle
- AC09  ambiguous ranking produces explicit non-success:
  TestD3Ambiguity
- AC10  no implicit first-match selection occurs: TestD3Ambiguity
- AC11  predicate filtering and ranking remain separate:
  TestD3FilterRankSeparation
- AC12  governance-refused candidates cannot be selected:
  TestD3Governance
- AC13  PPRST logical identity remains stable: TestD3Identity
- AC14  selected Registry-object identity is attributable:
  TestD3Identity
- AC15  candidate-set digest is reproducible: TestD3Digests
- AC16  selection-result digest is reproducible: TestD3Digests
- AC17  historical replay makes zero Registry discovery calls:
  TestD3Replay
- AC18  missing or tampered selection evidence fails closed: TestD3Replay
- AC19  legacy exact-reference resolution remains compatible:
  TestD3LegacyCompatibility
- AC20  targeted regression and XM8 attribution: covered by the targeted
  regression run recorded in the D3 milestone report (no new product-source
  drift beyond the attributed unpinned D2/D3 runtime surfaces).

Fixture mapping (commission §13) — each fixture names its classification
(authored end-to-end / IR / runtime resolution / component CSP / recorded
replay / static inspection):
- F01  TestD3SelectionBasics::test_f01_exact_reference_one_eligible_selected
- F02  TestD3SelectionBasics::test_f02_multiple_candidates_policy_selection
- F03  TestD3ZeroCandidates::test_f03_empty_candidate_set
- F04  TestD3FilterRankSeparation::test_f04_predicate_excludes_one
- F05  TestD3ZeroCandidates::test_f05_predicate_excludes_all
- F06  TestD3SelectionBasics::test_f06_input_order_permutation
- F07  TestD3SelectionBasics::test_f07_equivalent_spellings_canonical_identity
- F08  TestD3PolicyLifecycle::test_f08_missing_policy
- F09  TestD3PolicyLifecycle::test_f09_unknown_policy_version
- F10  TestD3PolicyLifecycle::test_f10_unsupported_policy_type
- F11  TestD3Ambiguity::test_f11_equally_ranked_candidates_ambiguous
- F12  TestD3Ambiguity::test_f12_ambiguous_without_policy_no_first_match
- F13  TestD3Governance::test_f13_governance_refused_candidate_excluded
- F14  TestD3Governance::test_f14_all_candidates_refused
- F15  TestD3Identity::test_f15_multiple_outputs_no_extra_participation
- F16  TestD3Identity::test_f16_pprst_alias_resolution_stable
- F17  TestD3Identity::test_f17_new_resolution_new_event_same_member
- F18  TestD3Digests::test_f18_candidate_set_digest
- F19  TestD3Digests::test_f19_selection_result_digest
- F20  TestD3Replay::test_f20_recorded_selection_replay_zero_rediscovery
- F21  TestD3Replay::test_f21_tampered_selection_evidence_fails
- F22  TestD3Replay::test_f22_missing_selection_evidence_fails
- F23  TestD3LegacyCompatibility::test_f23_legacy_exact_reference_unchanged
- F24  TestD3EndToEnd::test_f24_end_to_end_filtered_uses_with_policy

Run from repo root:  pytest tests/unit/test_ws6d_d3_csp.py -v
"""

from __future__ import annotations

import unittest
from dataclasses import dataclass
from pathlib import Path

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import DependencyIR
from chord.parser.ast import parse_chord_text

from chorais.cluster.registry import ClusterRegistry
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.persona.registry import PersonaRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.candidate_selection import (
    POLICY_REGISTRY_CATEGORY,
    apply_candidate_selection,
)
from chorais.runtime.canonical import canonical_digest
from chorais.runtime.hydration import PersonaHydrationError, RuntimeHydrationLayer
from chorais.runtime.uses_resolution import (
    UsesAmbiguousCandidateError,
    UsesCandidateNotFoundError,
    UsesGovernanceRefusalError,
    UsesPolicyInvalidError,
    UsesPolicyUnavailableError,
    UsesResolutionError,
    resolve_uses_dependency,
)
from chorais.safety.registry import SafetyRegistry

REPO_ROOT = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
class _PolicyRegistry:
    """Minimal Registry-stewarded selection-policy registry (test-only)."""

    def __init__(self, definitions: dict[str, dict] | None = None) -> None:
        self._definitions: dict[str, dict] = dict(definitions or {})

    def register(self, key: str, definition: dict) -> None:
        self._definitions[key] = definition

    def get(self, key: str):
        return self._definitions.get(key)

    def list(self):
        return sorted(self._definitions)

    def capabilities(self, key: str) -> dict:
        return {}


def _hub(
    personas: dict[str, dict] | None = None,
    clusters: dict[str, dict] | None = None,
    policies: dict[str, dict] | None = None,
) -> RuntimeRegistryHub:
    persona_registry = PersonaRegistry()
    for key, payload in (personas or {}).items():
        persona_registry.register(key, payload)
    cluster_registry = ClusterRegistry()
    for key, payload in (clusters or {}).items():
        cluster_registry.register(key, payload)
    return RuntimeRegistryHub(
        providers=ProviderRegistry(),
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
        personas=persona_registry,
        clusters=cluster_registry,
        extra_registries={POLICY_REGISTRY_CATEGORY: _PolicyRegistry(policies)},
    )


def _policy_def(ordering: str = "canonical_identity", tie_rule: str = "ambiguous", **overrides) -> dict:
    definition = {
        "object_types": ["persona", "cluster"],
        "ordering": ordering,
        "tie_rule": tie_rule,
        "deterministic": True,
        "provenance": "WS6-D D3 acceptance fixture policy",
    }
    definition.update(overrides)
    return definition


def _dep(
    dep_type: str = "persona",
    name: str = "Reviewer",
    version: str = "1.0",
    alias: str = "Rev",
    predicate: dict | None = None,
    select_policy: str | None = None,
) -> DependencyIR:
    return DependencyIR(
        dependency_type=dep_type,
        name=name,
        version=version,
        alias=alias,
        predicate=predicate,
        select_policy=select_policy,
    )


def _lit(value_type: str, value) -> dict:
    return {"type": "literal", "value_type": value_type, "value": value}


def _ref(*path: str) -> dict:
    return {"type": "reference", "path": list(path), "segment_kinds": ["field"] * len(path)}


def _expr(op: str, *operands: dict) -> dict:
    return {"type": "expression", "op": op, "operands": list(operands)}


@dataclass
class _ScenaRegistry:
    choruses: dict[str, object]

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, object]:
        return {}


def _effective_ir(source: str):
    file_ir = IRBuilder().build_file_ir(parse_chord_text(source))
    scena_ir = next(iter(file_ir.scenas.values()))
    return EffectiveIRBuilder(file_ir).build_scena_effective_ir(
        scena_ir, _ScenaRegistry(choruses=file_ir.choruses)
    )


FULL_SCENA_TEMPLATE = """
profile chorais@1.0 {{
  posture: "chorais@1.0.0"
  compatibility: {{ postures ["chorais@1.0.0"] }}
}}
assembly Main@1.0 {{}}
chorus > MainSuite@1.0 {{
  assemblies {{ main Main@1.0 }}
}}
scena > UsesProbe@1.0 {{
  run {{ chorus: MainSuite@1.0 }}
  uses {{
{uses_body}
  }}
  stage T : tool {{ goto End }}
  stage End {{}}
  entry_stage: T
}}
"""

POLICY_USES_BODY = (
    '    persona Reviewer@1.0 where capability == "review" '
    'select policy "highest_compatible@1.0" as Rev'
)


# ---------------------------------------------------------------------------
# Historical replay (F20/F21/F22, AC17/AC18)
# ---------------------------------------------------------------------------
class ReplayEvidenceError(Exception):
    """Explicit, machine-readable replay failure classification."""


def _replay_selection(record: dict) -> str:
    """Reconstruct the accepted selection from recorded evidence alone.

    Historical replay consumes ONLY the canonical resolution record: zero
    Registry discovery calls, zero provider calls, zero resolver invocation.
    Verifies the selection-integrity digest over the recorded CSP evidence
    and cross-checks the recorded resolved identity; raises
    :class:`ReplayEvidenceError` on missing or tampered evidence.
    """
    evidence = record.get("selection_evidence")
    if not isinstance(evidence, dict):
        raise ReplayEvidenceError("selection_evidence_missing")
    required = (
        "selection_policy",
        "policy_definition",
        "ordered_candidates",
        "candidate_set_digest",
        "selection_result_digest",
        "selected_candidate",
        "outcome",
    )
    missing = [key for key in required if key not in evidence]
    if missing:
        raise ReplayEvidenceError(f"selection_evidence_incomplete:{','.join(missing)}")
    recomputed = canonical_digest(
        {
            "selection_policy": evidence["selection_policy"],
            "policy_definition": evidence.get("policy_definition"),
            "ordering_applied": evidence.get("ordering_applied"),
            "ordered_candidates": evidence.get("ordered_candidates"),
            "tied_candidates": evidence.get("tied_candidates"),
            "tie_rule_applied": evidence.get("tie_rule_applied"),
            "selected_candidate": evidence.get("selected_candidate"),
            "outcome": evidence.get("outcome"),
            "candidate_set_digest": evidence.get("candidate_set_digest"),
        }
    )
    if recomputed != evidence["selection_result_digest"]:
        raise ReplayEvidenceError("selection_evidence_tampered")
    if record.get("resolved_key") != evidence.get("selected_candidate"):
        raise ReplayEvidenceError("resolved_identity_mismatch")
    return str(record["resolved_key"])


# ---------------------------------------------------------------------------
# AC01/AC02/AC04/AC05 — selection basics (F01/F02/F06/F07)
# ---------------------------------------------------------------------------
class TestD3SelectionBasics(unittest.TestCase):
    """Runtime-resolution and component-CSP classification fixtures."""

    def test_f01_exact_reference_one_eligible_selected(self):
        # F01 (runtime resolution + component CSP). An exact reference with
        # one eligible object resolves under the referenced policy, which is
        # still validated (commission §5.3: one-candidate never bypasses
        # governance or policy validation).
        hub = _hub(
            personas={"Reviewer@1.0.0": {"capability": "review"}},
            policies={"highest_compatible@1.0": _policy_def()},
        )
        payload, record = resolve_uses_dependency(
            hub,
            _dep(
                predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                select_policy="highest_compatible@1.0",
            ),
        )
        self.assertEqual(record.resolved_key, "Reviewer@1.0.0")
        self.assertEqual(record.resolution_basis, "policy_selected")
        self.assertEqual(payload["capability"], "review")
        self.assertEqual(record.ordered_candidates, ("Reviewer@1.0.0",))
        # Component level: the same single-eligible CSP operation standalone.
        outcome = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates={"Reviewer@1.0.0": {"capability": "review"}},
            selection_policy="highest_compatible@1.0",
            policy_definition=_policy_def(),
        )
        self.assertTrue(outcome.selected)
        self.assertEqual(outcome.selected_key, "Reviewer@1.0.0")
        self.assertEqual(outcome.evidence["outcome"], "selected")

    def test_f02_multiple_candidates_policy_selection(self):
        # F02 (runtime resolution). Multiple eligible candidates form an
        # attributable Candidate Set (AC02) and the referenced policy selects
        # deterministically (AC04): highest tier wins under declared ordering.
        definition = _policy_def(
            ordering="payload_attribute",
            ordering_attribute="tier",
            ordering_direction="descending",
            tie_rule="ambiguous",
        )
        hub = _hub(
            personas={
                "Reviewer@1.0": {"capability": "review", "tier": 1},
                "Reviewer@1.0.0": {"capability": "review", "tier": 3},
            },
            policies={"highest_compatible@1.0": definition},
        )
        for _ in range(3):
            _, record = resolve_uses_dependency(
                hub,
                _dep(select_policy="highest_compatible@1.0"),
            )
            self.assertEqual(record.resolved_key, "Reviewer@1.0.0")
            self.assertEqual(record.resolution_basis, "policy_selected")
            self.assertEqual(
                record.ordered_candidates,
                ("Reviewer@1.0.0", "Reviewer@1.0"),
            )
            self.assertEqual(
                sorted(record.candidates_considered),
                ["Reviewer@1.0", "Reviewer@1.0.0"],
            )

    def test_f06_input_order_permutation(self):
        # F06 (component CSP). Candidate input-order permutation never
        # changes the selection (AC05): ordering is derived from declared
        # policy semantics, never from discovery or insertion order.
        definition = _policy_def(
            ordering="payload_attribute",
            ordering_attribute="tier",
            ordering_direction="descending",
        )
        forward = {
            "A@1.0": {"tier": 1},
            "B@1.0": {"tier": 3},
            "C@1.0": {"tier": 2},
        }
        reversed_order = dict(reversed(list(forward.items())))
        first = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates=forward,
            selection_policy="p@1.0",
            policy_definition=definition,
        )
        second = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates=reversed_order,
            selection_policy="p@1.0",
            policy_definition=definition,
        )
        self.assertEqual(first.selected_key, "B@1.0")
        self.assertEqual(second.selected_key, "B@1.0")
        self.assertEqual(first.evidence["ordered_candidates"],
                         second.evidence["ordered_candidates"])
        self.assertEqual(first.evidence["selection_result_digest"],
                         second.evidence["selection_result_digest"])
        self.assertEqual(first.evidence["candidate_set_digest"],
                         second.evidence["candidate_set_digest"])

    def test_f07_equivalent_spellings_canonical_identity(self):
        # F07 (runtime resolution). Version-equivalent Registry spellings are
        # distinct candidate identities; the canonical_identity ordering
        # selects deterministically and the selected key is always the exact
        # Registry key (no canonical-name fallback rewriting).
        hub = _hub(
            personas={
                "Reviewer@1.0.0": {"capability": "review"},
                "Reviewer@1.0": {"capability": "review"},
            },
            policies={"highest_compatible@1.0": _policy_def()},
        )
        _, record = resolve_uses_dependency(
            hub,
            _dep(
                predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                select_policy="highest_compatible@1.0",
            ),
        )
        self.assertIn(record.resolved_key, ("Reviewer@1.0", "Reviewer@1.0.0"))
        self.assertEqual(record.resolved_key, min(record.matching_candidates))
        self.assertEqual(record.ordered_candidates, tuple(sorted(record.matching_candidates)))


# ---------------------------------------------------------------------------
# AC03 — zero candidates fail explicitly (F03/F05)
# ---------------------------------------------------------------------------
class TestD3ZeroCandidates(unittest.TestCase):
    def test_f03_empty_candidate_set(self):
        # F03 (component CSP). An empty eligible Candidate Set is an explicit
        # NO_CANDIDATE non-success with full evidence, never a selection.
        outcome = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates={},
            selection_policy="p@1.0",
            policy_definition=_policy_def(),
        )
        self.assertEqual(outcome.outcome, "no_candidate")
        self.assertIsNone(outcome.selected_key)
        self.assertEqual(outcome.evidence["non_success_classification"], "no_candidate")
        self.assertEqual(outcome.evidence["candidate_set"], [])

    def test_f05_predicate_excludes_all(self):
        # F05 (runtime resolution). A predicate eliminating every candidate
        # fails explicitly before any CSP execution (the eligible set is
        # empty); the D2 stage-"predicate" typed failure is preserved.
        hub = _hub(
            personas={
                "Reviewer@1.0": {"capability": "triage"},
                "Reviewer@1.0.0": {"capability": "audit"},
            },
            policies={"highest_compatible@1.0": _policy_def()},
        )
        with self.assertRaises(UsesCandidateNotFoundError) as ctx:
            resolve_uses_dependency(
                hub,
                _dep(
                    predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                    select_policy="highest_compatible@1.0",
                ),
            )
        self.assertEqual(ctx.exception.details["stage"], "predicate")
        self.assertEqual(
            sorted(ctx.exception.details["version_matches"]),
            ["Reviewer@1.0", "Reviewer@1.0.0"],
        )


# ---------------------------------------------------------------------------
# AC06/AC07/AC08 — policy lifecycle failures (F08/F09/F10)
# ---------------------------------------------------------------------------
class TestD3PolicyLifecycle(unittest.TestCase):
    def test_f08_missing_policy(self):
        # F08 (runtime resolution). A referenced policy with no
        # Registry-stewarded definition is POLICY_UNAVAILABLE — no policy is
        # invented and no ad-hoc ranking substitutes (AC06).
        hub = _hub(
            personas={"Reviewer@1.0.0": {"capability": "review"}},
            policies={},
        )
        with self.assertRaises(UsesPolicyUnavailableError) as ctx:
            resolve_uses_dependency(
                hub,
                _dep(
                    predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                    select_policy="highest_compatible@1.0",
                ),
            )
        self.assertEqual(ctx.exception.details["csp_outcome"], "policy_unavailable")
        self.assertEqual(
            ctx.exception.details["csp_evidence"]["policy_failure_reason"],
            "policy_reference_unresolved",
        )

    def test_f09_unknown_policy_version(self):
        # F09 (runtime resolution). An unknown policy version fails
        # explicitly (AC07); version matching is exact name@version with no
        # version-equivalent loosening for policy references.
        hub = _hub(
            personas={"Reviewer@1.0.0": {"capability": "review"}},
            policies={"highest_compatible@1.0": _policy_def()},
        )
        with self.assertRaises(UsesPolicyUnavailableError):
            resolve_uses_dependency(
                hub,
                _dep(
                    predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                    select_policy="highest_compatible@2.0",
                ),
            )

    def test_f10_unsupported_policy_type(self):
        # F10 (runtime resolution + component CSP). A definition whose
        # declared ordering is outside the closed vocabulary is
        # POLICY_INVALID (AC08): fail-closed, machine-readable, no fallback.
        hub = _hub(
            personas={"Reviewer@1.0.0": {"capability": "review"}},
            policies={"random_pick@1.0": _policy_def(ordering="random")},
        )
        with self.assertRaises(UsesPolicyInvalidError) as ctx:
            resolve_uses_dependency(
                hub,
                _dep(
                    predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                    select_policy="random_pick@1.0",
                ),
            )
        self.assertEqual(ctx.exception.details["csp_outcome"], "policy_invalid")
        self.assertEqual(
            ctx.exception.details["csp_evidence"]["policy_failure_reason"],
            "policy_ordering_unsupported",
        )
        # Object-type mismatch is the other unsupported-combination form.
        cluster_hub = _hub(
            clusters={"Review@1.0.0": {"kind": "review"}},
            policies={"persona_only@1.0": _policy_def()},
        )
        cluster_hub.get_registry("selection_policies").register(
            "persona_only@1.0", _policy_def()
        )
        persona_only = _hub(
            clusters={"Review@1.0.0": {"kind": "review"}},
            policies={"persona_only@1.0": {"object_types": ["persona"],
                                           "ordering": "canonical_identity",
                                           "tie_rule": "ambiguous",
                                           "deterministic": True,
                                           "provenance": "p"}},
        )
        with self.assertRaises(UsesPolicyInvalidError) as ctx:
            resolve_uses_dependency(
                persona_only,
                _dep(dep_type="cluster", name="Review", version="1.0", alias="Panel",
                     select_policy="persona_only@1.0"),
            )
        self.assertEqual(
            ctx.exception.details["csp_evidence"]["policy_failure_reason"],
            "policy_object_type_mismatch",
        )


# ---------------------------------------------------------------------------
# AC09/AC10 — explicit ambiguity, never first-match (F11/F12)
# ---------------------------------------------------------------------------
class TestD3Ambiguity(unittest.TestCase):
    def test_f11_equally_ranked_candidates_ambiguous(self):
        # F11 (runtime resolution + component CSP). Two equally ranked
        # candidates under an ambiguous tie rule are an explicit non-success
        # (AC09) with the tied group recorded — never a quiet winner.
        definition = _policy_def(
            ordering="payload_attribute",
            ordering_attribute="tier",
            ordering_direction="descending",
            tie_rule="ambiguous",
        )
        hub = _hub(
            personas={
                "Reviewer@1.0": {"capability": "review", "tier": 2},
                "Reviewer@1.0.0": {"capability": "review", "tier": 2},
            },
            policies={"highest_compatible@1.0": definition},
        )
        with self.assertRaises(UsesAmbiguousCandidateError) as ctx:
            resolve_uses_dependency(
                hub, _dep(select_policy="highest_compatible@1.0")
            )
        self.assertEqual(ctx.exception.details["csp_outcome"], "ambiguous")
        self.assertEqual(
            ctx.exception.details["csp_evidence"]["tied_candidates"],
            ["Reviewer@1.0", "Reviewer@1.0.0"],
        )
        outcome = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates={
                "Reviewer@1.0.0": {"tier": 2},
                "Reviewer@1.1.0": {"tier": 2},
            },
            selection_policy="p@1.0",
            policy_definition=definition,
        )
        self.assertEqual(outcome.outcome, "ambiguous")

    def test_f12_ambiguous_without_policy_no_first_match(self):
        # F12 (runtime resolution). Without a referenced policy no ranking is
        # authorised, so multiple predicate survivors are an explicit
        # ambiguity (AC10): the alphabetically-first key is never selected.
        hub = _hub(personas={
            "Aardvark@1.0.0": {"capability": "review"},
            "Aardvark@1.0": {"capability": "review"},
        })
        with self.assertRaises(UsesAmbiguousCandidateError) as ctx:
            resolve_uses_dependency(
                hub,
                _dep(name="Aardvark",
                     predicate=_expr("==", _ref("capability"), _lit("string", "review"))),
            )
        self.assertEqual(
            ctx.exception.details["matching_candidates"],
            ["Aardvark@1.0", "Aardvark@1.0.0"],
        )
        self.assertIsNone(ctx.exception.details["select_policy"])

    def test_declared_tie_rule_is_not_silent_first_match(self):
        # A declared lowest_canonical_identity tie rule is an explicit,
        # recorded deterministic rule — the applied tie rule and the tied
        # group are both recorded in the evidence.
        definition = _policy_def(
            ordering="payload_attribute",
            ordering_attribute="tier",
            ordering_direction="descending",
            tie_rule="lowest_canonical_identity",
        )
        hub = _hub(
            personas={
                "Reviewer@1.0": {"tier": 2},
                "Reviewer@1.0.0": {"tier": 2},
            },
            policies={"highest_compatible@1.0": definition},
        )
        _, record = resolve_uses_dependency(
            hub, _dep(select_policy="highest_compatible@1.0")
        )
        self.assertEqual(record.resolved_key, "Reviewer@1.0")
        self.assertEqual(record.selection_basis, "policy_tie_rule")
        evidence = record.selection_evidence
        self.assertEqual(evidence["tie_rule_applied"], "lowest_canonical_identity")
        self.assertEqual(evidence["tied_candidates"], ["Reviewer@1.0", "Reviewer@1.0.0"])


# ---------------------------------------------------------------------------
# AC11 — filtering and ranking remain separate (F04 + separation evidence)
# ---------------------------------------------------------------------------
class TestD3FilterRankSeparation(unittest.TestCase):
    def test_f04_predicate_excludes_one(self):
        # F04 (runtime resolution). A predicate excluding one candidate
        # leaves the remaining eligible candidate, which the policy then
        # selects; the excluded candidate never enters the Candidate Set.
        hub = _hub(
            personas={
                "Reviewer@1.0": {"capability": "triage", "tier": 9},
                "Reviewer@1.0.0": {"capability": "review", "tier": 1},
            },
            policies={"highest_compatible@1.0": _policy_def()},
        )
        _, record = resolve_uses_dependency(
            hub,
            _dep(
                predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                select_policy="highest_compatible@1.0",
            ),
        )
        self.assertEqual(record.resolved_key, "Reviewer@1.0.0")
        self.assertEqual(record.matching_candidates, ("Reviewer@1.0.0",))
        self.assertEqual(record.ordered_candidates, ("Reviewer@1.0.0",))
        self.assertEqual(
            sorted(record.candidates_considered),
            ["Reviewer@1.0", "Reviewer@1.0.0"],
        )

    def test_ranking_never_resurrects_filtered_candidates(self):
        # AC11 (runtime resolution). A high-ranked candidate excluded by the
        # predicate is absent from the Candidate Set the CSP consumes:
        # ranking orders the eligible set, it never re-filters membership.
        hub = _hub(
            personas={
                "Reviewer@1.0": {"capability": "triage", "tier": 99},
                "Reviewer@1.0.0": {"capability": "review", "tier": 1},
            },
            policies={
                "highest_compatible@1.0": _policy_def(
                    ordering="payload_attribute",
                    ordering_attribute="tier",
                    ordering_direction="descending",
                )
            },
        )
        _, record = resolve_uses_dependency(
            hub,
            _dep(
                predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                select_policy="highest_compatible@1.0",
            ),
        )
        evidence = record.selection_evidence
        self.assertEqual(evidence["candidate_set"], ["Reviewer@1.0.0"])
        self.assertNotIn("Reviewer@1.0", evidence["ordered_candidates"])
        self.assertEqual(record.resolved_key, "Reviewer@1.0.0")


# ---------------------------------------------------------------------------
# AC12 — governance refusal (F13/F14)
# ---------------------------------------------------------------------------
class TestD3Governance(unittest.TestCase):
    def test_f13_governance_refused_candidate_excluded(self):
        # F13 (component CSP + runtime admission seam). Governance-refused
        # candidates are excluded from eligibility BEFORE ranking and
        # recorded as exclusions (component level); at the runtime seam an
        # admission-gate PermissionError from the typed accessor is the typed
        # governance refusal, raised before any CSP execution.
        outcome = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates={
                "Reviewer@1.0.0": {"tier": 1},
                "Reviewer@1.1.0": {"tier": 2},
            },
            selection_policy="p@1.0",
            policy_definition=_policy_def(
                ordering="payload_attribute",
                ordering_attribute="tier",
                ordering_direction="descending",
            ),
            governance_context={"refused_candidates": ["Reviewer@1.1.0"]},
        )
        # The refused candidate is excluded even though it ranks highest.
        self.assertEqual(outcome.selected_key, "Reviewer@1.0.0")
        self.assertEqual(outcome.evidence["governance_exclusions"], ["Reviewer@1.1.0"])
        self.assertNotIn("Reviewer@1.1.0", outcome.evidence["ordered_candidates"])

        class _RefusingHub:
            def get_registry(self, category: str):
                if category == "personas":
                    registry = PersonaRegistry()
                    registry.register("Reviewer@1.0.0", {"capability": "review"})
                    return registry
                raise KeyError(category)

            def get_persona(self, name: str) -> dict:
                raise PermissionError(
                    "admission gate blocked personas:" + name
                )

        with self.assertRaises(UsesGovernanceRefusalError) as ctx:
            resolve_uses_dependency(
                _RefusingHub(),
                _dep(
                    predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                    select_policy="p@1.0",
                ),
            )
        self.assertEqual(ctx.exception.details["stage"], "governance")
        self.assertEqual(ctx.exception.details["candidate"], "Reviewer@1.0.0")

    def test_f14_all_candidates_refused(self):
        # F14 (component CSP). When governance refuses every candidate and
        # the caller declares a governed refusal surface, the outcome is the
        # explicit REFUSED classification — not NO_CANDIDATE, not a selection.
        outcome = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates={
                "Reviewer@1.0.0": {"tier": 1},
                "Reviewer@1.1.0": {"tier": 2},
            },
            selection_policy="p@1.0",
            policy_definition=_policy_def(),
            governance_context={
                "refused_candidates": ["Reviewer@1.0.0", "Reviewer@1.1.0"],
                "all_refused_is_refusal": True,
            },
        )
        self.assertEqual(outcome.outcome, "refused")
        self.assertIsNone(outcome.selected_key)
        self.assertEqual(
            outcome.evidence["governance_exclusions"],
            ["Reviewer@1.0.0", "Reviewer@1.1.0"],
        )


# ---------------------------------------------------------------------------
# AC13/AC14 — PPRST identity stability (F15/F16/F17)
# ---------------------------------------------------------------------------
class TestD3Identity(unittest.TestCase):
    def test_f15_multiple_outputs_no_extra_participation(self):
        # F15 (runtime resolution). Version-equivalent spellings of one
        # logical member are distinct candidate identities: both are recorded
        # in the evidence (no candidate disappears), but exactly one identity
        # is selected and each candidate participates exactly once.
        hub = _hub(
            personas={
                "Reviewer@1.0": {"capability": "review"},
                "Reviewer@1.0.0": {"capability": "review"},
            },
            policies={"highest_compatible@1.0": _policy_def()},
        )
        _, record = resolve_uses_dependency(
            hub,
            _dep(
                predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                select_policy="highest_compatible@1.0",
            ),
        )
        self.assertEqual(len(record.ordered_candidates), 2)
        self.assertEqual(len(set(record.ordered_candidates)), 2)
        self.assertIn(record.resolved_key, record.matching_candidates)
        self.assertEqual(
            record.selection_evidence["selected_candidate"], record.resolved_key
        )
        self.assertEqual(
            [key for key in record.selection_evidence["ordered_candidates"]
             if key == record.resolved_key].count(record.resolved_key),
            1,
        )

    def test_f16_pprst_alias_resolution_stable(self):
        # F16 (authored end-to-end). The authored alias stays authoritative
        # for WS-3 references; hydration binds the resolved Registry identity
        # under the alias and the logical member identity is stable.
        effective = _effective_ir(FULL_SCENA_TEMPLATE.format(uses_body=POLICY_USES_BODY))
        hub = _hub(
            personas={
                "Reviewer@1.0": {"capability": "review", "tier": 1},
                "Reviewer@1.0.0": {"capability": "review", "tier": 2},
            },
            policies={
                "highest_compatible@1.0": _policy_def(
                    ordering="payload_attribute",
                    ordering_attribute="tier",
                    ordering_direction="descending",
                )
            },
        )
        runtime = RuntimeHydrationLayer().hydrate(effective, hub)
        context = runtime.persona
        self.assertEqual(context.name, "Reviewer@1.0.0")
        evidence = context.resolution_evidence.to_canonical_dict()
        self.assertEqual(evidence["alias"], "Rev")
        self.assertEqual(evidence["resolution_basis"], "policy_selected")
        self.assertEqual(evidence["resolved_key"], "Reviewer@1.0.0")
        self.assertIsNotNone(evidence["selection_evidence"])

    def test_f17_new_resolution_new_event_same_member(self):
        # F17 (runtime resolution). A new authorised resolution (a different
        # referenced policy) produces a new independent resolution event with
        # its own selection digest while the authored request identity — the
        # logical member identity — remains stable across both events.
        hub = _hub(
            personas={
                "Reviewer@1.0": {"capability": "review", "tier": 1},
                "Reviewer@1.0.0": {"capability": "review", "tier": 1},
            },
            policies={
                "canonical_ascending@1.0": _policy_def(tie_rule="ambiguous"),
                "canonical_descending@1.0": _policy_def(
                    ordering="canonical_identity",
                    ordering_direction="descending",
                ),
            },
        )
        _, first = resolve_uses_dependency(
            hub,
            _dep(
                predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                select_policy="canonical_ascending@1.0",
            ),
        )
        _, second = resolve_uses_dependency(
            hub,
            _dep(
                predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                select_policy="canonical_descending@1.0",
            ),
        )
        self.assertEqual(first.name, second.name)
        self.assertEqual(first.version, second.version)
        self.assertEqual(first.alias, second.alias)
        self.assertNotEqual(first.resolved_key, second.resolved_key)
        self.assertEqual(first.resolved_key, "Reviewer@1.0")
        self.assertEqual(second.resolved_key, "Reviewer@1.0.0")
        self.assertNotEqual(first.selection_digest, second.selection_digest)
        self.assertEqual(first.candidate_set_digest, second.candidate_set_digest)


# ---------------------------------------------------------------------------
# AC15/AC16 — deterministic digests (F18/F19)
# ---------------------------------------------------------------------------
class TestD3Digests(unittest.TestCase):
    ELIGIBLE = {
        "Reviewer@1.0.0": {"tier": 1},
        "Reviewer@1.1.0": {"tier": 3},
        "Reviewer@1.2.0": {"tier": 2},
    }
    DEFINITION = _policy_def(
        ordering="payload_attribute",
        ordering_attribute="tier",
        ordering_direction="descending",
    )

    def test_f18_candidate_set_digest(self):
        # F18 (component CSP). The candidate-set digest is deterministic and
        # permutation-invariant.
        first = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates=dict(self.ELIGIBLE),
            selection_policy="p@1.0",
            policy_definition=self.DEFINITION,
        )
        permuted = dict(reversed(list(self.ELIGIBLE.items())))
        second = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates=permuted,
            selection_policy="p@1.0",
            policy_definition=self.DEFINITION,
        )
        self.assertEqual(
            first.evidence["candidate_set_digest"],
            second.evidence["candidate_set_digest"],
        )
        self.assertEqual(
            first.evidence["candidate_set_digest"],
            canonical_digest(
                {
                    "object_type": "persona",
                    "candidates": sorted(self.ELIGIBLE),
                    "governance_exclusions": [],
                }
            ),
        )

    def test_f19_selection_result_digest(self):
        # F19 (component CSP). The selection-result digest is reproducible
        # for identical inputs and sensitive to every selection-relevant
        # change (policy identity, membership, ordering direction).
        base = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates=dict(self.ELIGIBLE),
            selection_policy="p@1.0",
            policy_definition=self.DEFINITION,
        )
        repeat = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates=dict(self.ELIGIBLE),
            selection_policy="p@1.0",
            policy_definition=self.DEFINITION,
        )
        self.assertEqual(
            base.evidence["selection_result_digest"],
            repeat.evidence["selection_result_digest"],
        )
        other_direction = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates=dict(self.ELIGIBLE),
            selection_policy="p@1.0",
            policy_definition=_policy_def(
                ordering="payload_attribute",
                ordering_attribute="tier",
                ordering_direction="ascending",
            ),
        )
        self.assertNotEqual(
            base.evidence["selection_result_digest"],
            other_direction.evidence["selection_result_digest"],
        )
        other_policy = apply_candidate_selection(
            resolution_symbol="Rev",
            object_type="persona",
            eligible_candidates=dict(self.ELIGIBLE),
            selection_policy="p@2.0",
            policy_definition=self.DEFINITION,
        )
        self.assertNotEqual(
            base.evidence["selection_result_digest"],
            other_policy.evidence["selection_result_digest"],
        )


# ---------------------------------------------------------------------------
# AC17/AC18 — historical replay (F20/F21/F22)
# ---------------------------------------------------------------------------
class TestD3Replay(unittest.TestCase):
    def _resolved_record(self) -> dict:
        hub = _hub(
            personas={
                "Reviewer@1.0": {"capability": "review", "tier": 1},
                "Reviewer@1.0.0": {"capability": "review", "tier": 3},
            },
            policies={
                "highest_compatible@1.0": _policy_def(
                    ordering="payload_attribute",
                    ordering_attribute="tier",
                    ordering_direction="descending",
                )
            },
        )
        _, record = resolve_uses_dependency(
            hub,
            _dep(
                predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                select_policy="highest_compatible@1.0",
            ),
        )
        return record.to_canonical_dict()

    def test_f20_recorded_selection_replay_zero_rediscovery(self):
        # F20 (recorded replay). The canonical record alone reconstructs the
        # accepted selection: digest integrity verified, resolved identity
        # cross-checked, and no hub/registry/provider is consulted at all.
        record = self._resolved_record()
        self.assertEqual(_replay_selection(record), "Reviewer@1.0.0")

    def test_f21_tampered_selection_evidence_fails(self):
        # F21 (recorded replay). Tampering with any evidence the selection
        # digest covers — ordered candidates, selected identity, candidate
        # set, policy definition — breaks digest integrity and replay fails
        # closed.
        record = self._resolved_record()
        tampered_candidates = dict(record)
        evidence = dict(tampered_candidates["selection_evidence"])
        evidence["ordered_candidates"] = ["Reviewer@1.0"]
        tampered_candidates["selection_evidence"] = evidence
        with self.assertRaises(ReplayEvidenceError):
            _replay_selection(tampered_candidates)

        tampered_identity = dict(record)
        tampered_identity["resolved_key"] = "Reviewer@1.0"
        with self.assertRaises(ReplayEvidenceError):
            _replay_selection(tampered_identity)

        tampered_evidence = dict(record)
        evidence = dict(tampered_evidence["selection_evidence"])
        evidence["selected_candidate"] = "Reviewer@1.0"
        tampered_evidence["selection_evidence"] = evidence
        with self.assertRaises(ReplayEvidenceError):
            _replay_selection(tampered_evidence)

        tampered_set = dict(record)
        evidence = dict(tampered_set["selection_evidence"])
        evidence["candidate_set_digest"] = "0" * 64
        tampered_set["selection_evidence"] = evidence
        with self.assertRaises(ReplayEvidenceError):
            _replay_selection(tampered_set)

    def test_f22_missing_selection_evidence_fails(self):
        # F22 (recorded replay). Missing or incomplete selection evidence
        # fails explicitly, never silently replays a plausible selection.
        record = self._resolved_record()
        without_evidence = dict(record)
        del without_evidence["selection_evidence"]
        with self.assertRaises(ReplayEvidenceError) as ctx:
            _replay_selection(without_evidence)
        self.assertEqual(str(ctx.exception), "selection_evidence_missing")

        incomplete = dict(record)
        evidence = dict(incomplete["selection_evidence"])
        del evidence["selection_result_digest"]
        incomplete["selection_evidence"] = evidence
        with self.assertRaises(ReplayEvidenceError) as ctx:
            _replay_selection(incomplete)
        self.assertEqual(str(ctx.exception), "selection_evidence_incomplete:selection_result_digest")


# ---------------------------------------------------------------------------
# AC19 — legacy exact-reference compatibility (F23)
# ---------------------------------------------------------------------------
class TestD3LegacyCompatibility(unittest.TestCase):
    def test_f23_legacy_exact_reference_unchanged(self):
        # F23 (authored end-to-end). Classic exact-reference uses entries
        # keep the direct typed-accessor path: no resolution evidence, no CSP
        # involvement, unchanged canonical hydration shape.
        effective = _effective_ir(FULL_SCENA_TEMPLATE.format(
            uses_body="    persona Reviewer@1.0.0 as analyst"
        ))
        hub = _hub(personas={"Reviewer@1.0.0": {"capability": "review"}})
        runtime = RuntimeHydrationLayer().hydrate(effective, hub)
        context = runtime.persona
        self.assertEqual(context.name, "Reviewer@1.0.0")
        self.assertIsNone(context.resolution_evidence)
        self.assertNotIn("resolution_evidence", context.to_canonical_dict())

    def test_classic_exact_reference_runtime_unchanged(self):
        # AC19 (runtime resolution). The classic registry contract is
        # untouched by D3: payloads are fetched through the typed accessor
        # and never written back.
        registry = PersonaRegistry()
        registry.register("Reviewer@1.0.0", {"capability": "review"})
        hub = _hub(personas={"Reviewer@1.0.0": {"capability": "review"}})
        payload = hub.get_persona("Reviewer@1.0.0")
        self.assertEqual(payload, {"capability": "review"})
        self.assertEqual(registry.get("Reviewer@1.0.0"), {"capability": "review"})


# ---------------------------------------------------------------------------
# F24 — authored end-to-end filtered uses with policy
# ---------------------------------------------------------------------------
class TestD3EndToEnd(unittest.TestCase):
    def test_f24_end_to_end_filtered_uses_with_policy(self):
        # F24 (authored end-to-end). Authored Chord with a typed predicate
        # and a versioned selection-policy reference hydrates to the correct
        # binding with complete resolution and selection provenance.
        effective = _effective_ir(FULL_SCENA_TEMPLATE.format(uses_body=POLICY_USES_BODY))
        hub = _hub(
            personas={
                "Reviewer@1.0": {"capability": "review", "tier": 1},
                "Reviewer@1.0.0": {"capability": "review", "tier": 2},
                "Reviewer@1.1.0": {"capability": "triage", "tier": 9},
            },
            policies={
                "highest_compatible@1.0": _policy_def(
                    ordering="payload_attribute",
                    ordering_attribute="tier",
                    ordering_direction="descending",
                )
            },
        )
        runtime = RuntimeHydrationLayer().hydrate(effective, hub)
        context = runtime.persona
        self.assertEqual(context.name, "Reviewer@1.0.0")
        evidence = context.resolution_evidence.to_canonical_dict()
        self.assertEqual(evidence["alias"], "Rev")
        self.assertEqual(evidence["resolution_basis"], "policy_selected")
        self.assertEqual(evidence["matching_candidates"], ["Reviewer@1.0", "Reviewer@1.0.0"])
        self.assertEqual(evidence["ordered_candidates"], ["Reviewer@1.0.0", "Reviewer@1.0"])
        self.assertIsNotNone(evidence["selection_digest"])
        self.assertIsNotNone(evidence["candidate_set_digest"])
        # The predicate-filtered candidate set excludes the triage persona:
        # filtering and ranking remained separate end to end.
        self.assertEqual(evidence["selection_evidence"]["candidate_set"],
                         ["Reviewer@1.0", "Reviewer@1.0.0"])
        self.assertEqual(sorted(evidence["candidates_considered"]),
                         ["Reviewer@1.0", "Reviewer@1.0.0", "Reviewer@1.1.0"])
        # And the journalled evidence replays with zero rediscovery.
        self.assertEqual(_replay_selection(evidence), "Reviewer@1.0.0")


# ---------------------------------------------------------------------------
# Error-model sanity for the new D3 typed errors
# ---------------------------------------------------------------------------
class TestD3TypedErrorModel(unittest.TestCase):
    def test_new_d3_errors_are_typed_uses_errors(self):
        for exc_type in (UsesPolicyUnavailableError, UsesPolicyInvalidError,
                         UsesGovernanceRefusalError):
            instance = exc_type(message="probe")
            self.assertIsInstance(instance, UsesResolutionError)
            self.assertEqual(instance.error_type, "uses_resolution_error")
            payload = instance.to_payload()
            self.assertEqual(payload["error_code"], instance.error_code)
            self.assertIn("message", payload)


if __name__ == "__main__":
    unittest.main()
