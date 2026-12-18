"""WS6-D D2-L2 acceptance tests (COMMISSION-02 §7.3 — L2-AC01..L2-AC08).

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-
PARSER-REGENERATION-COMMISSION-02, milestone D2-L2: predicate-filtered uses
and selection-policy carriage.

Gate mapping:
- L2-AC01 (predicate syntax lowers correctly): TestL2AC01PredicateLowering
- L2-AC02 (typed filtering is deterministic): TestL2AC02DeterministicFiltering
- L2-AC03 (candidate identity is preserved): TestL2AC03CandidateIdentity
- L2-AC04 (selection-policy reference is versioned): TestL2AC04PolicyCarriage
- L2-AC05 (missing/invalid policies and candidates fail explicitly):
  TestL2AC05ExplicitFailures
- L2-AC06 (ambiguity is not silently resolved): TestL2AC06Ambiguity
- L2-AC07 (PPRST and Registry contracts remain preserved): TestL2AC07HubContracts
- L2-AC08 (resolution evidence and targeted regression): TestL2AC08ReplayEvidence

Mandated negative-path coverage (L2 checkpoint disposition §4): matching
candidates, zero matches, multiple matches, invalid predicate types, missing
candidate attributes, invalid policy references, version mismatch, ambiguous
selection, deterministic candidate ordering, replay without Registry
rediscovery.

Run from repo root:  pytest tests/unit/test_ws6d_d2l2_uses.py -v
"""

from __future__ import annotations

import json
import unittest
from dataclasses import dataclass
from pathlib import Path

from chord.emitter import emit_scena
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import DependencyIR
from chord.parser.ast import parse_chord_file, parse_chord_text

from chorais.cluster.registry import ClusterRegistry
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.persona.registry import PersonaNotFoundError, PersonaRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.hydration import PersonaHydrationError
from chorais.runtime.hydration import RuntimeHydrationLayer
from chorais.runtime.uses_resolution import (
    UsesAmbiguousCandidateError,
    UsesCandidateNotFoundError,
    UsesGovernanceRefusalError,
    UsesMissingAttributeError,
    UsesPolicyInvalidError,
    UsesPolicyUnavailableError,
    UsesPredicateTypeError,
    UsesResolutionError,
    UsesResolutionInputError,
    resolve_uses_dependency,
)
from chorais.safety.registry import SafetyRegistry

REPO_ROOT = Path(__file__).resolve().parents[2]
FILTERED_FIXTURE = REPO_ROOT / "tests/fixtures/ws6d/d2l2_filtered_uses_scena.chord"
CLASSIC_FIXTURE = REPO_ROOT / "tests/fixtures/ws6d/d2l2_classic_uses_scena.chord"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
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
        extra_registries={"selection_policies": _PolicyRegistry(policies)},
    )


class _PolicyRegistry:
    """Minimal Registry-stewarded selection-policy registry (test-only).

    Consumed through the same generic ``hub.get_registry`` interface as any
    other category (supplied via the hub's existing ``extra_registries``
    parameter); no Registry implementation or API is modified.
    """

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


def _policy_def(ordering: str = "canonical_identity", tie_rule: str = "ambiguous", **overrides) -> dict:
    """A valid Registry-stewarded selection-policy definition."""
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


# ---------------------------------------------------------------------------
# L2-AC01 — predicate syntax lowers correctly
# ---------------------------------------------------------------------------
class TestL2AC01PredicateLowering(unittest.TestCase):
    def test_fixture_carriages_typed_predicate_and_policy(self):
        file_ir = IRBuilder().build_file_ir(parse_chord_file(str(FILTERED_FIXTURE)))
        scena_ir = file_ir.scenas["FilteredUses@1.0"]
        self.assertEqual(len(scena_ir.uses), 1)
        dep = scena_ir.uses[0]
        self.assertEqual(dep.name, "Reviewer")
        self.assertEqual(dep.version, "1.0")
        self.assertEqual(dep.alias, "Rev")
        self.assertEqual(
            dep.predicate,
            _expr("==", _ref("capability"), _lit("string", "review")),
        )
        self.assertEqual(dep.select_policy, "highest_compatible@1.0")

    def test_classic_dependency_ir_shape_unchanged(self):
        file_ir = IRBuilder().build_file_ir(parse_chord_file(str(CLASSIC_FIXTURE)))
        dep = file_ir.scenas["ClassicUses@1.0"].uses[0]
        self.assertIsNone(dep.predicate)
        self.assertIsNone(dep.select_policy)
        self.assertEqual((dep.dependency_type, dep.name, dep.version, dep.alias),
                         ("persona", "Analyst", "1.0", "analyst"))

    def test_effective_ir_carriages_predicate_through_merge(self):
        effective = _effective_ir(FULL_SCENA_TEMPLATE.format(
            uses_body='    persona Reviewer@1.0 where capability == "review" as Rev'
        ))
        dep = effective.uses[0]
        self.assertEqual(dep.predicate, _expr("==", _ref("capability"), _lit("string", "review")))

    def test_emitter_roundtrip_preserves_predicate_by_alias(self):
        file_ir = IRBuilder().build_file_ir(parse_chord_file(str(FILTERED_FIXTURE)))
        scena_ir = file_ir.scenas["FilteredUses@1.0"]
        emitted = emit_scena(scena_ir)
        reparsed_file_ir = IRBuilder().build_file_ir(parse_chord_text(emitted))
        original = {d.alias: d for d in scena_ir.uses}
        roundtripped = {d.alias: d for d in reparsed_file_ir.scenas["FilteredUses@1.0"].uses}
        self.assertEqual(sorted(original), sorted(roundtripped))
        for alias, dep in original.items():
            self.assertEqual(roundtripped[alias].predicate, dep.predicate, alias)
            self.assertEqual(roundtripped[alias].select_policy, dep.select_policy, alias)


# ---------------------------------------------------------------------------
# L2-AC02 — typed filtering is deterministic
# ---------------------------------------------------------------------------
class TestL2AC02DeterministicFiltering(unittest.TestCase):
    REGISTRY = {
        "Reviewer@1.0.0": {"capability": "review", "tier": 1},
        "Reviewer@1.1.0": {"capability": "triage", "tier": 2},
        "Auditor@1.0.0": {"capability": "review", "tier": 3},
    }

    def test_predicate_filter_resolves_single_survivor(self):
        hub = _hub(personas=self.REGISTRY)
        payload, record = resolve_uses_dependency(
            hub, _dep(predicate=_expr("==", _ref("capability"), _lit("string", "review")))
        )
        self.assertEqual(record.resolved_key, "Reviewer@1.0.0")
        self.assertEqual(payload, self.REGISTRY["Reviewer@1.0.0"])

    def test_version_equivalence_1_0_matches_1_0_0(self):
        hub = _hub(personas=self.REGISTRY)
        # Authored spelling 1.0 resolves against the registered 1.0.0 key.
        payload, record = resolve_uses_dependency(
            hub, _dep(version="1.0", predicate=_expr("==", _ref("capability"), _lit("string", "review")))
        )
        self.assertEqual(record.resolved_key, "Reviewer@1.0.0")
        # And the authored 1.0.0 spelling resolves against a 1.0 registry key.
        hub2 = _hub(personas={"Reviewer@1.0": {"capability": "review"}})
        payload2, record2 = resolve_uses_dependency(
            hub2, _dep(version="1.0.0", predicate=_expr("==", _ref("capability"), _lit("string", "review")))
        )
        self.assertEqual(record2.resolved_key, "Reviewer@1.0")

    def test_resolution_is_deterministic_across_runs(self):
        hub = _hub(personas=self.REGISTRY)
        dep = _dep(predicate=_expr("==", _ref("capability"), _lit("string", "review")))
        first = resolve_uses_dependency(hub, dep)[1].to_canonical_dict()
        second = resolve_uses_dependency(hub, dep)[1].to_canonical_dict()
        self.assertEqual(first, second)

    def test_compound_boolean_predicate_filters_deterministically(self):
        hub = _hub(personas={
            "Reviewer@1.0.0": {"capability": "review", "active": True, "tier": 1},
            "Reviewer@1.1.0": {"capability": "review", "active": False, "tier": 2},
        })
        predicate = _expr("and", _expr("==", _ref("capability"), _lit("string", "review")), _ref("active"))
        payload, record = resolve_uses_dependency(hub, _dep(predicate=predicate))
        self.assertEqual(record.resolved_key, "Reviewer@1.0.0")
        # Negation form isolates the other candidate (version 1.1 scope).
        payload2, record2 = resolve_uses_dependency(
            hub, _dep(alias="Rev2", version="1.1", predicate=_expr("not", _ref("active")))
        )
        self.assertEqual(record2.resolved_key, "Reviewer@1.1.0")

    def test_numeric_comparison_predicate(self):
        hub = _hub(personas={
            "Reviewer@1.0.0": {"score": 0.9},
            "Reviewer@1.1.0": {"score": 0.5},
        })
        payload, record = resolve_uses_dependency(
            hub, _dep(predicate=_expr(">=", _ref("score"), _lit("number", 0.75)))
        )
        self.assertEqual(record.resolved_key, "Reviewer@1.0.0")

    def test_candidate_ordering_is_sorted_in_evidence(self):
        hub = _hub(personas={
            "Zeta@1.0.0": {"capability": "review"},
            "Alpha@1.0.0": {"capability": "review"},
            "Mid@1.0.0": {"capability": "triage"},
        })
        record = resolve_uses_dependency(
            hub, _dep(name="Zeta", predicate=_expr("==", _ref("capability"), _lit("string", "review")))
        )[1]
        self.assertEqual(list(record.candidates_considered), sorted(record.candidates_considered))
        self.assertEqual(record.candidates_considered,
                         ("Alpha@1.0.0", "Mid@1.0.0", "Zeta@1.0.0"))


# ---------------------------------------------------------------------------
# L2-AC03 — candidate identity is preserved
# ---------------------------------------------------------------------------
class TestL2AC03CandidateIdentity(unittest.TestCase):
    def test_resolved_payload_is_the_registry_payload(self):
        payload_dict = {"capability": "review", "provider": "openai"}
        hub = _hub(personas={"Reviewer@1.0.0": payload_dict})
        resolved, record = resolve_uses_dependency(
            hub, _dep(predicate=_expr("==", _ref("capability"), _lit("string", "review")))
        )
        self.assertEqual(record.resolved_key, "Reviewer@1.0.0")
        self.assertEqual(resolved, payload_dict)
        self.assertEqual(hub.get_persona("Reviewer@1.0.0"), payload_dict)

    def test_resolution_does_not_mutate_candidate_payload(self):
        payload_dict = {"capability": "review", "nested": {"a": 1}}
        hub = _hub(personas={"Reviewer@1.0.0": payload_dict})
        resolve_uses_dependency(
            hub, _dep(predicate=_expr("==", _ref("capability"), _lit("string", "review")))
        )
        self.assertEqual(payload_dict, {"capability": "review", "nested": {"a": 1}})

    def test_identity_never_rewritten_by_predicate_or_policy(self):
        # D3: with a resolvable policy the authored identity is still the
        # only eligible candidate and the CSP cannot rewrite it.
        hub = _hub(
            personas={"Reviewer@1.0.0": {"capability": "review"}},
            policies={"highest_compatible@1.0": _policy_def()},
        )
        record = resolve_uses_dependency(
            hub,
            _dep(
                predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                select_policy="highest_compatible@1.0",
            ),
        )[1]
        self.assertEqual(record.resolved_key, "Reviewer@1.0.0")
        self.assertEqual(record.name, "Reviewer")
        self.assertEqual(record.version, "1.0")
        self.assertEqual(record.resolution_basis, "policy_selected")
        self.assertEqual(record.ordered_candidates, ("Reviewer@1.0.0",))
        self.assertIsNotNone(record.candidate_set_digest)
        self.assertIsNotNone(record.selection_digest)


# ---------------------------------------------------------------------------
# L2-AC04 — selection-policy reference is versioned
# ---------------------------------------------------------------------------
class TestL2AC04PolicyCarriage(unittest.TestCase):
    def test_policy_carried_into_resolution_record(self):
        # D3: a resolvable referenced policy executes through the CSP and the
        # record carries the policy evidence and policy_selected basis.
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
        self.assertEqual(record.select_policy, "highest_compatible@1.0")
        self.assertEqual(record.resolution_basis, "policy_selected")
        self.assertIsNotNone(record.policy_definition)
        self.assertEqual(record.selection_basis, "policy_ordering")

    def test_policy_only_entry_selects_via_csp(self):
        # D3: a policy-only entry's eligible set is the version-match set and
        # the CSP applies the referenced policy deterministically.
        hub = _hub(
            personas={"Reviewer@1.0.0": {"capability": "review"}},
            policies={"highest_compatible@1.0": _policy_def()},
        )
        payload, record = resolve_uses_dependency(
            hub, _dep(select_policy="highest_compatible@1.0")
        )
        self.assertEqual(record.resolved_key, "Reviewer@1.0.0")
        self.assertEqual(record.resolution_basis, "policy_selected")
        self.assertIsNone(record.predicate)
        self.assertEqual(record.ordered_candidates, ("Reviewer@1.0.0",))

    def test_policy_without_registry_is_unavailable_not_executed(self):
        # D3 supersedes carriage-only: a carried policy must now resolve to a
        # Registry-stewarded definition. Without the policy registry the
        # resolution fails closed as POLICY_UNAVAILABLE — carriage alone
        # never selects, and no policy is invented.
        hub = _hub(personas={
            "Reviewer@1.0.0": {"capability": "review"},
            "Reviewer@1.0": {"capability": "review"},
        })
        with self.assertRaises(UsesPolicyUnavailableError) as ctx:
            resolve_uses_dependency(hub, _dep(select_policy="highest_compatible@1.0"))
        self.assertEqual(ctx.exception.details["csp_outcome"], "policy_unavailable")
        self.assertEqual(
            ctx.exception.details["csp_evidence"]["policy_failure_reason"],
            "policy_reference_unresolved",
        )

    def test_policy_with_ambiguous_tie_rule_never_picks_first(self):
        # Even with a resolvable policy, an ordering that cannot distinguish
        # equally-ranked candidates under the declared ambiguous tie rule is
        # an explicit non-success — never a silent first-match.
        hub = _hub(
            personas={
                "Reviewer@1.0.0": {"capability": "review", "tier": 1},
                "Reviewer@1.0": {"capability": "review", "tier": 1},
            },
            policies={
                "highest_compatible@1.0": _policy_def(
                    ordering="payload_attribute",
                    ordering_attribute="tier",
                    ordering_direction="descending",
                    tie_rule="ambiguous",
                )
            },
        )
        with self.assertRaises(UsesAmbiguousCandidateError) as ctx:
            resolve_uses_dependency(hub, _dep(select_policy="highest_compatible@1.0"))
        self.assertEqual(ctx.exception.details["csp_outcome"], "ambiguous")
        self.assertEqual(
            ctx.exception.details["csp_evidence"]["tied_candidates"],
            ["Reviewer@1.0", "Reviewer@1.0.0"],
        )

    def test_unversioned_policy_reference_fails_at_resolution(self):
        hub = _hub(personas={"Reviewer@1.0.0": {"capability": "review"}})
        with self.assertRaises(UsesResolutionInputError):
            resolve_uses_dependency(hub, _dep(select_policy="highest_compatible"))

    def test_malformed_policy_reference_fails_at_resolution(self):
        hub = _hub(personas={"Reviewer@1.0.0": {"capability": "review"}})
        for policy in ("name@", "@1.0", "a@b@c", ""):
            with self.assertRaises(UsesResolutionInputError, msg=policy):
                resolve_uses_dependency(hub, _dep(select_policy=policy))


# ---------------------------------------------------------------------------
# L2-AC05 — missing/invalid candidates and policies fail explicitly
# ---------------------------------------------------------------------------
class TestL2AC05ExplicitFailures(unittest.TestCase):
    REGISTRY = {
        "Reviewer@1.0.0": {"capability": "triage", "tier": 1},
        "Reviewer@1.0": {"capability": "audit", "tier": 2},
    }

    def test_zero_predicate_survivors_fail_explicitly(self):
        hub = _hub(personas=self.REGISTRY)
        with self.assertRaises(UsesCandidateNotFoundError) as ctx:
            resolve_uses_dependency(
                hub, _dep(predicate=_expr("==", _ref("capability"), _lit("string", "review")))
            )
        self.assertEqual(ctx.exception.details["stage"], "predicate")
        self.assertEqual(ctx.exception.details["version_matches"],
                         ["Reviewer@1.0", "Reviewer@1.0.0"])

    def test_version_mismatch_fails_explicitly(self):
        hub = _hub(personas=self.REGISTRY)
        with self.assertRaises(UsesCandidateNotFoundError) as ctx:
            resolve_uses_dependency(
                hub, _dep(version="2.0", select_policy="highest_compatible@1.0")
            )
        self.assertEqual(ctx.exception.details["stage"], "version")

    def test_name_mismatch_fails_explicitly(self):
        hub = _hub(personas=self.REGISTRY)
        with self.assertRaises(UsesCandidateNotFoundError) as ctx:
            resolve_uses_dependency(
                hub, _dep(name="Stranger", version="1.0",
                          select_policy="highest_compatible@1.0")
            )
        self.assertEqual(ctx.exception.details["stage"], "name")

    def test_empty_registry_fails_at_discovery(self):
        hub = _hub()
        with self.assertRaises(UsesCandidateNotFoundError) as ctx:
            resolve_uses_dependency(
                hub, _dep(select_policy="highest_compatible@1.0")
            )
        self.assertEqual(ctx.exception.details["stage"], "discovery")

    def test_missing_candidate_attribute_fails_explicitly(self):
        hub = _hub(personas={"Reviewer@1.0.0": {"tier": 1}})
        with self.assertRaises(UsesMissingAttributeError) as ctx:
            resolve_uses_dependency(
                hub, _dep(predicate=_expr("==", _ref("capability"), _lit("string", "review")))
            )
        self.assertEqual(ctx.exception.details["missing_segment"], "capability")
        self.assertEqual(ctx.exception.details["candidate"], "Reviewer@1.0.0")

    def test_nested_missing_attribute_fails_explicitly(self):
        hub = _hub(personas={"Reviewer@1.0.0": {"meta": {"tier": 1}}})
        with self.assertRaises(UsesMissingAttributeError):
            resolve_uses_dependency(
                hub, _dep(predicate=_expr("==", _ref("meta", "capability"), _lit("string", "review")))
            )

    def test_string_number_ordering_is_typed_error(self):
        hub = _hub(personas={"Reviewer@1.0.0": {"tier": "gold"}})
        with self.assertRaises(UsesPredicateTypeError):
            resolve_uses_dependency(
                hub, _dep(predicate=_expr(">=", _ref("tier"), _lit("number", 1)))
            )

    def test_boolean_number_equality_is_typed_error(self):
        # Fixed typed-equality oracle: Python's True == 1 never leaks.
        hub = _hub(personas={"Reviewer@1.0.0": {"active": True}})
        with self.assertRaises(UsesPredicateTypeError):
            resolve_uses_dependency(
                hub, _dep(predicate=_expr("==", _ref("active"), _lit("integer", 1)))
            )

    def test_string_number_equality_is_typed_error(self):
        hub = _hub(personas={"Reviewer@1.0.0": {"tier": "1"}})
        with self.assertRaises(UsesPredicateTypeError):
            resolve_uses_dependency(
                hub, _dep(predicate=_expr("==", _ref("tier"), _lit("integer", 1)))
            )

    def test_boolean_operators_reject_non_boolean_operands(self):
        hub = _hub(personas={"Reviewer@1.0.0": {"tier": 1}})
        with self.assertRaises(UsesPredicateTypeError):
            resolve_uses_dependency(
                hub, _dep(predicate=_expr("and", _ref("tier"), _lit("boolean", True)))
            )

    def test_non_boolean_predicate_verdict_is_typed_error(self):
        hub = _hub(personas={"Reviewer@1.0.0": {"tier": 1}})
        with self.assertRaises(UsesPredicateTypeError):
            resolve_uses_dependency(hub, _dep(predicate=_ref("tier")))

    def test_index_segment_in_predicate_reference_rejected(self):
        hub = _hub(personas={"Reviewer@1.0.0": {"items": [1, 2]}})
        bad = {"type": "reference", "path": ["items"], "segment_kinds": ["index"]}
        with self.assertRaises(UsesPredicateTypeError):
            resolve_uses_dependency(hub, _dep(predicate=_expr("==", bad, _lit("integer", 1))))

    def test_unknown_predicate_value_type_fails_closed(self):
        hub = _hub(personas={"Reviewer@1.0.0": {"tier": 1}})
        bad = {"type": "literal", "value_type": "float", "value": 1.5}
        with self.assertRaises(UsesResolutionInputError):
            resolve_uses_dependency(hub, _dep(predicate=_expr("==", bad, _lit("integer", 1))))


# ---------------------------------------------------------------------------
# L2-AC06 — ambiguity is not silently resolved
# ---------------------------------------------------------------------------
class TestL2AC06Ambiguity(unittest.TestCase):
    def test_multiple_predicate_survivors_are_ambiguous(self):
        hub = _hub(personas={
            "Reviewer@1.0.0": {"capability": "review"},
            "Reviewer@1.0": {"capability": "review"},
        })
        with self.assertRaises(UsesAmbiguousCandidateError) as ctx:
            resolve_uses_dependency(
                hub, _dep(predicate=_expr("==", _ref("capability"), _lit("string", "review")))
            )
        self.assertEqual(
            ctx.exception.details["matching_candidates"],
            ["Reviewer@1.0", "Reviewer@1.0.0"],
        )

    def test_carried_policy_does_not_break_ambiguity(self):
        # D3: predicate-filtered survivors with a carried policy route through
        # the CSP. With no policy registry the resolution fails closed as
        # POLICY_UNAVAILABLE — the carried reference never silently selects.
        hub = _hub(personas={
            "Reviewer@1.0.0": {"capability": "review"},
            "Reviewer@1.0": {"capability": "review"},
        })
        with self.assertRaises(UsesPolicyUnavailableError) as ctx:
            resolve_uses_dependency(
                hub,
                _dep(
                    predicate=_expr("==", _ref("capability"), _lit("string", "review")),
                    select_policy="highest_compatible@1.0",
                ),
            )
        self.assertEqual(ctx.exception.details["select_policy"], "highest_compatible@1.0")
        self.assertEqual(ctx.exception.details["csp_outcome"], "policy_unavailable")
        self.assertEqual(
            ctx.exception.details["csp_evidence"]["candidate_set"],
            ["Reviewer@1.0", "Reviewer@1.0.0"],
        )

    def test_no_silent_first_match_even_when_sorted_first_matches(self):
        # The alphabetically-first registry key satisfies the predicate but a
        # second survivor exists: resolution must fail, never pick the first.
        hub = _hub(personas={
            "Aardvark@1.0.0": {"capability": "review"},
            "Aardvark@1.0": {"capability": "review"},
        })
        with self.assertRaises(UsesAmbiguousCandidateError):
            resolve_uses_dependency(
                hub, _dep(name="Aardvark",
                          predicate=_expr("==", _ref("capability"), _lit("string", "review")))
            )


# ---------------------------------------------------------------------------
# L2-AC07 — PPRST and Registry contracts remain preserved
# ---------------------------------------------------------------------------
class _CountingPersonaHub(RuntimeRegistryHub):
    """Hub recording typed-accessor usage (resolution must go through it)."""

    def __init__(self, personas=None, clusters=None, **kwargs) -> None:
        kwargs.setdefault("providers", ProviderRegistry())
        kwargs.setdefault("memory", MemoryRegistry())
        kwargs.setdefault("safety", SafetyRegistry())
        if isinstance(personas, dict):
            persona_registry = PersonaRegistry()
            for key, payload in personas.items():
                persona_registry.register(key, payload)
            personas = persona_registry
        if isinstance(clusters, dict):
            cluster_registry = ClusterRegistry()
            for key, payload in clusters.items():
                cluster_registry.register(key, payload)
            clusters = cluster_registry
        super().__init__(
            personas=personas if personas is not None else PersonaRegistry(),
            clusters=clusters if clusters is not None else ClusterRegistry(),
            **kwargs,
        )
        # RuntimeRegistryHub is immutable after construction; the counters
        # bypass the guard deliberately for test observation only.
        object.__setattr__(self, "persona_lookups", [])
        object.__setattr__(self, "cluster_lookups", [])

    def get_persona(self, name: str) -> dict:
        self.persona_lookups.append(name)
        return super().get_persona(name)

    def get_cluster(self, name: str) -> dict:
        self.cluster_lookups.append(name)
        return super().get_cluster(name)


class TestL2AC07HubContracts(unittest.TestCase):
    def test_persona_resolution_routes_through_typed_accessor(self):
        hub = _CountingPersonaHub(personas={
            "Reviewer@1.0.0": {"capability": "review"},
            "Reviewer@1.1.0": {"capability": "triage"},
        })
        payload, record = resolve_uses_dependency(
            hub, _dep(predicate=_expr("==", _ref("capability"), _lit("string", "review")))
        )
        # Exactly one typed-accessor fetch (the resolved candidate), proving
        # resolution went through hub.get_persona and its enforcement hooks.
        self.assertEqual(hub.persona_lookups, ["Reviewer@1.0.0"])
        self.assertEqual(record.category, "personas")

    def test_cluster_resolution_routes_through_typed_accessor(self):
        hub = _CountingPersonaHub(clusters={
            "Review@1.0.0": {"kind": "review", "quorum": 2},
            "Audit@1.0.0": {"kind": "audit", "quorum": 3},
        })
        payload, record = resolve_uses_dependency(
            hub,
            _dep(
                dep_type="cluster",
                name="Review",
                alias="Panel",
                predicate=_expr("==", _ref("kind"), _lit("string", "review")),
            ),
        )
        self.assertEqual(hub.cluster_lookups, ["Review@1.0.0"])
        self.assertEqual(record.category, "clusters")
        self.assertEqual(record.resolved_key, "Review@1.0.0")
        self.assertEqual(payload["quorum"], 2)

    def test_registry_mutation_is_impossible_through_resolution(self):
        # The resolver exposes no mutation path: PersonaRegistry payloads are
        # fetched through the typed accessor and never written back.
        registry = PersonaRegistry()
        registry.register("Reviewer@1.0.0", {"capability": "review"})
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(), memory=MemoryRegistry(),
            safety=SafetyRegistry(), personas=registry, clusters=ClusterRegistry(),
        )
        resolve_uses_dependency(
            hub, _dep(predicate=_expr("==", _ref("capability"), _lit("string", "review")))
        )
        self.assertEqual(registry.get("Reviewer@1.0.0"), {"capability": "review"})

    def test_unknown_dependency_type_fails_closed(self):
        hub = _hub(personas={"Reviewer@1.0.0": {}})
        with self.assertRaises(UsesResolutionInputError):
            resolve_uses_dependency(
                hub, _dep(dep_type="assembly", predicate=_lit("boolean", True))
            )

    def test_listed_but_unretrievable_candidate_fails_closed(self):
        class _InconsistentRegistry:
            def list(self):
                return ["Ghost@1.0"]

            def get(self, name: str):
                raise KeyError(name)

            def capabilities(self, name: str):
                return {}

        class _GhostHub:
            def get_registry(self, category: str):
                return _InconsistentRegistry()

            def get_persona(self, name: str) -> dict:
                raise PersonaNotFoundError(name)

        with self.assertRaises(UsesResolutionInputError):
            resolve_uses_dependency(
                _GhostHub(), _dep(name="Ghost", version="1.0",
                                  select_policy="highest_compatible@1.0")
            )

    def test_registry_category_absence_fails_closed(self):
        class _NoRegistriesHub:
            def get_registry(self, category: str):
                raise KeyError(category)

            def get_persona(self, name: str) -> dict:
                raise PersonaNotFoundError(name)

        with self.assertRaises(UsesResolutionInputError):
            resolve_uses_dependency(
                _NoRegistriesHub(), _dep(select_policy="highest_compatible@1.0")
            )


# ---------------------------------------------------------------------------
# L2-AC08 — resolution evidence and replay
# ---------------------------------------------------------------------------
class TestL2AC08ReplayEvidence(unittest.TestCase):
    REGISTRY = {
        "Reviewer@1.0.0": {"capability": "review", "tier": 1},
        "Reviewer@1.1.0": {"capability": "triage", "tier": 2},
    }

    def test_record_canonical_json_is_deterministic(self):
        hub = _hub(
            personas=self.REGISTRY,
            policies={"highest_compatible@1.0": _policy_def()},
        )
        dep = _dep(
            predicate=_expr("==", _ref("capability"), _lit("string", "review")),
            select_policy="highest_compatible@1.0",
        )
        first = resolve_uses_dependency(hub, dep)[1].to_canonical_json()
        second = resolve_uses_dependency(hub, dep)[1].to_canonical_json()
        self.assertEqual(first, second)
        json.loads(first)  # JSON-safe by construction

    def test_record_evidence_identifies_identity_without_rediscovery(self):
        # The evidence record alone is sufficient to reconstruct the resolved
        # identity at replay time: resolved key, basis and survivor set.
        hub = _hub(personas=self.REGISTRY)
        record = resolve_uses_dependency(
            hub, _dep(predicate=_expr("==", _ref("capability"), _lit("string", "review")))
        )[1].to_canonical_dict()
        self.assertEqual(record["resolved_key"], "Reviewer@1.0.0")
        self.assertEqual(record["matching_candidates"], ["Reviewer@1.0.0"])
        self.assertEqual(record["resolution_basis"], "unique_predicate_match")

    def test_filtered_hydration_carries_evidence_in_canonical_shape(self):
        effective = _effective_ir(FULL_SCENA_TEMPLATE.format(
            uses_body='    persona Reviewer@1.0 where capability == "review" as Rev'
        ))
        hub = _hub(personas=self.REGISTRY)
        runtime = RuntimeHydrationLayer().hydrate(effective, hub)
        context = runtime.persona
        self.assertEqual(context.name, "Reviewer@1.0.0")
        self.assertIsNotNone(context.resolution_evidence)
        canonical = context.to_canonical_dict()
        self.assertIn("resolution_evidence", canonical)
        self.assertEqual(canonical["resolution_evidence"]["resolved_key"], "Reviewer@1.0.0")

    def test_classic_hydration_canonical_shape_unchanged(self):
        effective = _effective_ir(FULL_SCENA_TEMPLATE.format(
            uses_body="    persona Reviewer@1.0.0 as analyst"
        ))
        hub = _hub(personas=self.REGISTRY)
        runtime = RuntimeHydrationLayer().hydrate(effective, hub)
        context = runtime.persona
        self.assertEqual(context.name, "Reviewer@1.0.0")
        self.assertIsNone(context.resolution_evidence)
        canonical = context.to_canonical_dict()
        self.assertNotIn("resolution_evidence", canonical)

    def test_filtered_hydration_failure_is_typed(self):
        effective = _effective_ir(FULL_SCENA_TEMPLATE.format(
            uses_body='    persona Reviewer@1.0 where capability == "review" as Rev'
        ))
        # No candidate carries the "review" capability: the predicate stage
        # empties the version-match set and hydration must fail with the
        # typed uses error code carried in the hydration error details.
        hub = _hub(personas={"Reviewer@1.0.0": {"capability": "triage"}})
        with self.assertRaises(PersonaHydrationError) as ctx:
            RuntimeHydrationLayer().hydrate(effective, hub)
        self.assertEqual(ctx.exception.details["uses_error_code"], "uses_candidate_not_found")
        self.assertEqual(ctx.exception.details["uses_error_details"]["stage"], "predicate")

    def test_ambiguous_filtered_hydration_failure_is_typed(self):
        effective = _effective_ir(FULL_SCENA_TEMPLATE.format(
            uses_body='    persona Reviewer@1.0 where capability == "review" as Rev'
        ))
        # Two version-equivalent candidates both satisfy the predicate:
        # hydration must fail ambiguous rather than silently first-match.
        hub = _hub(personas={
            "Reviewer@1.0": {"capability": "review"},
            "Reviewer@1.0.0": {"capability": "review"},
        })
        with self.assertRaises(PersonaHydrationError) as ctx:
            RuntimeHydrationLayer().hydrate(effective, hub)
        self.assertEqual(ctx.exception.details["uses_error_code"], "uses_ambiguous_candidate")


# ---------------------------------------------------------------------------
# Error-model sanity: every uses error is a typed UsesResolutionError
# ---------------------------------------------------------------------------
class TestTypedErrorModel(unittest.TestCase):
    def test_all_uses_errors_are_typed_runtime_errors(self):
        for exc_type in (
            UsesCandidateNotFoundError,
            UsesAmbiguousCandidateError,
            UsesPredicateTypeError,
            UsesMissingAttributeError,
            UsesResolutionInputError,
        ):
            instance = exc_type(message="probe")
            self.assertIsInstance(instance, UsesResolutionError)
            self.assertEqual(instance.error_type, "uses_resolution_error")
            payload = instance.to_payload()
            self.assertEqual(payload["error_code"], instance.error_code)
            self.assertIn("message", payload)

    def test_resolution_record_has_no_mutation_surface(self):
        hub = _hub(personas={"Reviewer@1.0.0": {"capability": "review"}})
        record = resolve_uses_dependency(
            hub, _dep(predicate=_expr("==", _ref("capability"), _lit("string", "review")))
        )[1]
        with self.assertRaises(Exception):
            record.resolved_key = "other"  # type: ignore[misc]


if __name__ == "__main__":
    unittest.main()
