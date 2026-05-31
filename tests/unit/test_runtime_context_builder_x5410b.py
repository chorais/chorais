"""Tests for X.5.4.10.B — Deterministic Runtime Context Builder.

Coverage:
- AC1: ``build_runtime_context`` implemented and deterministic.
- AC2: No nondeterministic fields (UUIDs, timestamps, random ordering).
- AC3: Provider/tool/memory/governance resolution deterministic.
- AC4: Backward compatibility — host-style scena still works.
- AC5: Tests pass.
- AC6: X.5.4.10.C (public bootstrap entrypoint) unblocked.
"""

from __future__ import annotations

import re
import unittest
from types import MappingProxyType

from chorais.runtime.context_builder import RuntimeContext, build_runtime_context
from chorais.scena.canonical import (
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalScena,
    CanonicalStage,
    CanonicalTransition,
    CanonicalVersion,
)
from chord.errors import ChordIngestionError, ChordIRError


_CANONICAL_PROFILE_PREAMBLE = """\
profile chorais@1.0 {
    posture: "chorais@1.0.0"
    compatibility: { postures ["chorais@1.0.0"] }
}

"""


# ---------------------------------------------------------------------------
# Shared fixtures
# ---------------------------------------------------------------------------

def _origin() -> CanonicalOrigin:
    return CanonicalOrigin(source_type="ast")


def _version(major: int = 1, minor: int = 0, patch: int = 0) -> CanonicalVersion:
    return CanonicalVersion(major=major, minor=minor, patch=patch)


def _stage(
    name: str,
    *,
    config: dict | None = None,
    index: int = 0,
) -> CanonicalStage:
    return CanonicalStage(
        id=f"stage_{name}",
        name=name,
        type="custom",
        config=config or {},
        index=index,
        origin=_origin(),
    )


def _transition(from_: str, to: str, index: int = 0) -> CanonicalTransition:
    return CanonicalTransition(from_=from_, to=to, index=index)


def _single_stage_scena(name: str = "Solo") -> CanonicalScena:
    return CanonicalScena(
        name=name,
        scena_id=f"scena_{name}",
        version=_version(),
        stages=(_stage(name),),
    )


def _multi_stage_scena() -> CanonicalScena:
    return CanonicalScena(
        name="Multi",
        scena_id="scena_Multi",
        version=_version(1, 2, 3),
        stages=(
            _stage("Init", index=0),
            _stage("Process", index=1),
            _stage("Done", index=2),
        ),
        transitions=(
            _transition("Init", "Process", index=0),
            _transition("Process", "Done", index=1),
        ),
    )


def _host_style_scena() -> CanonicalScena:
    """Scena with no stages (host-style / X.5.4.10.B backward-compat)."""
    return CanonicalScena(
        name="Host",
        scena_id="scena_Host",
        version=_version(),
        stages=(),
    )


# ---------------------------------------------------------------------------
# AC1 / AC3: Core structure and identity
# ---------------------------------------------------------------------------

class TestRuntimeContextStructure(unittest.TestCase):

    def test_build_returns_runtime_context(self) -> None:
        ctx = build_runtime_context(_single_stage_scena())
        self.assertIsInstance(ctx, RuntimeContext)

    def test_scena_id_from_scena_id_field(self) -> None:
        """scena_id uses scena.scena_id when populated."""
        ctx = build_runtime_context(_single_stage_scena("Alpha"))
        self.assertEqual(ctx.scena_id, "scena_Alpha")

    def test_scena_id_falls_back_to_name(self) -> None:
        """scena_id falls back to scena.name when scena_id is empty."""
        scena = CanonicalScena(name="Fallback", scena_id="", version=_version())
        ctx = build_runtime_context(scena)
        self.assertEqual(ctx.scena_id, "Fallback")

    def test_scena_name_matches(self) -> None:
        ctx = build_runtime_context(_single_stage_scena("Beta"))
        self.assertEqual(ctx.scena_name, "Beta")

    def test_scena_version_populated(self) -> None:
        ctx = build_runtime_context(_single_stage_scena())
        self.assertEqual(ctx.scena_version, "1.0.0")

    def test_scena_version_empty_when_no_version(self) -> None:
        scena = CanonicalScena(name="NoVer", version=None)
        ctx = build_runtime_context(scena)
        self.assertEqual(ctx.scena_version, "")

    def test_stage_graph_populated(self) -> None:
        ctx = build_runtime_context(_single_stage_scena("Solo"))
        self.assertIn("stage_Solo", ctx.stage_graph)

    def test_stage_graph_sorted_by_id(self) -> None:
        """stage_graph keys are in lexicographic order."""
        ctx = build_runtime_context(_multi_stage_scena())
        keys = list(ctx.stage_graph.keys())
        self.assertEqual(keys, sorted(keys))

    def test_stage_graph_contains_all_stages(self) -> None:
        ctx = build_runtime_context(_multi_stage_scena())
        self.assertEqual(set(ctx.stage_graph.keys()), {"stage_Done", "stage_Init", "stage_Process"})

    def test_stage_graph_values_are_canonical_stages(self) -> None:
        ctx = build_runtime_context(_single_stage_scena("Solo"))
        stage = ctx.stage_graph["stage_Solo"]
        self.assertIsInstance(stage, CanonicalStage)

    def test_transition_graph_keyed_by_stage_id(self) -> None:
        ctx = build_runtime_context(_multi_stage_scena())
        self.assertIn("stage_Init", ctx.transition_graph)
        self.assertIn("stage_Process", ctx.transition_graph)
        self.assertIn("stage_Done", ctx.transition_graph)

    def test_transition_graph_edges_correct(self) -> None:
        ctx = build_runtime_context(_multi_stage_scena())
        self.assertIn("stage_Process", ctx.transition_graph["stage_Init"])
        self.assertIn("stage_Done", ctx.transition_graph["stage_Process"])
        self.assertEqual(ctx.transition_graph["stage_Done"], ())

    def test_execution_state_is_empty(self) -> None:
        ctx = build_runtime_context(_single_stage_scena())
        self.assertEqual(dict(ctx.execution_state), {})

    def test_all_mappings_are_immutable(self) -> None:
        """All mapping fields must be MappingProxyType (frozen)."""
        ctx = build_runtime_context(_single_stage_scena())
        for attr in (
            "stage_graph",
            "transition_graph",
            "governance",
            "provider_registry",
            "tool_registry",
            "memory_registry",
            "scena_metadata",
            "execution_state",
        ):
            val = getattr(ctx, attr)
            self.assertIsInstance(
                val,
                MappingProxyType,
                f"'{attr}' should be a MappingProxyType",
            )


# ---------------------------------------------------------------------------
# AC2: Determinism
# ---------------------------------------------------------------------------

class TestRuntimeContextDeterminism(unittest.TestCase):

    def test_same_scena_same_context_dict(self) -> None:
        """Same scena → identical to_dict() output."""
        scena = _multi_stage_scena()
        ctx_a = build_runtime_context(scena)
        ctx_b = build_runtime_context(scena)
        self.assertEqual(ctx_a.to_dict(), ctx_b.to_dict())

    def test_same_scena_same_stage_ordering(self) -> None:
        """Stage graph key order is identical across two builds."""
        scena = _multi_stage_scena()
        keys_a = list(build_runtime_context(scena).stage_graph.keys())
        keys_b = list(build_runtime_context(scena).stage_graph.keys())
        self.assertEqual(keys_a, keys_b)

    def test_same_scena_same_initial_stage(self) -> None:
        ctx_a = build_runtime_context(_multi_stage_scena())
        ctx_b = build_runtime_context(_multi_stage_scena())
        self.assertEqual(ctx_a.initial_stage_id, ctx_b.initial_stage_id)

    def test_no_uuid_patterns_in_context(self) -> None:
        """No UUID patterns (xxxxxxxx-xxxx-...) appear anywhere in the context."""
        ctx = build_runtime_context(_multi_stage_scena())
        serialised = str(ctx.to_dict())
        uuid_pattern = re.compile(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
            re.IGNORECASE,
        )
        self.assertIsNone(
            uuid_pattern.search(serialised),
            f"UUID pattern found in context: {serialised!r}",
        )

    def test_no_timestamp_fields_in_context(self) -> None:
        """RuntimeContext has no timestamp attribute."""
        ctx = build_runtime_context(_single_stage_scena())
        self.assertFalse(hasattr(ctx, "timestamp"))
        self.assertFalse(hasattr(ctx, "created_at"))
        self.assertFalse(hasattr(ctx, "request_id"))


# ---------------------------------------------------------------------------
# AC3: Governance, provider, tool, memory resolution
# ---------------------------------------------------------------------------

class TestGovernanceResolution(unittest.TestCase):

    def test_governance_extracted_from_metadata(self) -> None:
        scena = CanonicalScena(
            name="Gov",
            version=_version(),
            metadata=CanonicalMetadata(
                values={"governance": {"max_stages": 50, "tool_allowlist": ["noop"]}}
            ),
        )
        ctx = build_runtime_context(scena)
        self.assertEqual(ctx.governance.get("max_stages"), 50)
        self.assertIn("tool_allowlist", ctx.governance)

    def test_governance_empty_when_no_metadata(self) -> None:
        ctx = build_runtime_context(_single_stage_scena())
        self.assertEqual(dict(ctx.governance), {})

    def test_governance_empty_when_metadata_has_no_governance_key(self) -> None:
        scena = CanonicalScena(
            name="NoGov",
            version=_version(),
            metadata=CanonicalMetadata(values={"other_key": "value"}),
        )
        ctx = build_runtime_context(scena)
        self.assertEqual(dict(ctx.governance), {})


class TestProviderResolution(unittest.TestCase):

    def test_provider_registry_from_metadata(self) -> None:
        scena = CanonicalScena(
            name="WithProviders",
            version=_version(),
            metadata=CanonicalMetadata(
                values={"providers": {"openai": {"model": "gpt-4"}, "anthropic": {}}}
            ),
        )
        ctx = build_runtime_context(scena)
        self.assertIn("openai", ctx.provider_registry)
        self.assertIn("anthropic", ctx.provider_registry)

    def test_provider_registry_empty_when_not_declared(self) -> None:
        ctx = build_runtime_context(_single_stage_scena())
        self.assertEqual(dict(ctx.provider_registry), {})

    def test_provider_registry_sorted_by_key(self) -> None:
        scena = CanonicalScena(
            name="P",
            version=_version(),
            metadata=CanonicalMetadata(
                values={"providers": {"zzz": {}, "aaa": {}, "mmm": {}}}
            ),
        )
        ctx = build_runtime_context(scena)
        keys = list(ctx.provider_registry.keys())
        self.assertEqual(keys, sorted(keys))


class TestToolResolution(unittest.TestCase):

    def _scena_with_tools(self, tools: list[str]) -> CanonicalScena:
        invocations = [
            {
                "kind": "tool",
                "target": t,
                "arguments": {},
                "source_order": i,
            }
            for i, t in enumerate(tools)
        ]
        return CanonicalScena(
            name="Tools",
            version=_version(),
            stages=(
                _stage("Work", config={"invocations": invocations}),
            ),
        )

    def test_tool_registry_from_invocations(self) -> None:
        ctx = build_runtime_context(self._scena_with_tools(["call_api", "noop"]))
        self.assertIn("call_api", ctx.tool_registry)
        self.assertIn("noop", ctx.tool_registry)

    def test_tool_registry_empty_when_no_invocations(self) -> None:
        ctx = build_runtime_context(_single_stage_scena())
        self.assertEqual(dict(ctx.tool_registry), {})

    def test_tool_registry_records_stage_id(self) -> None:
        ctx = build_runtime_context(self._scena_with_tools(["my_tool"]))
        self.assertEqual(ctx.tool_registry["my_tool"]["stage_id"], "stage_Work")

    def test_tool_registry_deduplicates_same_name(self) -> None:
        """The same tool referenced in two stages appears once."""
        scena = CanonicalScena(
            name="Dup",
            version=_version(),
            stages=(
                _stage("A", config={"invocations": [
                    {"kind": "tool", "target": "shared", "arguments": {}, "source_order": 0}
                ]}),
                _stage("B", config={"invocations": [
                    {"kind": "tool", "target": "shared", "arguments": {}, "source_order": 0}
                ]}),
            ),
        )
        ctx = build_runtime_context(scena)
        self.assertEqual(len([k for k in ctx.tool_registry if k == "shared"]), 1)


class TestMemoryResolution(unittest.TestCase):

    def test_memory_registry_from_metadata(self) -> None:
        scena = CanonicalScena(
            name="Mem",
            version=_version(),
            metadata=CanonicalMetadata(
                values={"memory_scopes": {"short_term": {}, "long_term": {}}}
            ),
        )
        ctx = build_runtime_context(scena)
        self.assertIn("short_term", ctx.memory_registry)
        self.assertIn("long_term", ctx.memory_registry)

    def test_memory_autodiscovery_when_no_declared_scopes(self) -> None:
        """Memory scopes are auto-discovered from invocations when not declared."""
        scena = CanonicalScena(
            name="AutoMem",
            version=_version(),
            stages=(
                _stage("Recall", config={"invocations": [
                    {"kind": "memory", "target": "episodic", "arguments": {}, "source_order": 0}
                ]}),
            ),
        )
        ctx = build_runtime_context(scena)
        self.assertIn("episodic", ctx.memory_registry)

    def test_memory_registry_empty_when_no_invocations_and_no_declaration(self) -> None:
        ctx = build_runtime_context(_single_stage_scena())
        self.assertEqual(dict(ctx.memory_registry), {})


# ---------------------------------------------------------------------------
# AC3: Initial stage resolution
# ---------------------------------------------------------------------------

class TestInitialStageResolution(unittest.TestCase):

    def test_initial_stage_for_single_stage(self) -> None:
        ctx = build_runtime_context(_single_stage_scena("Solo"))
        self.assertEqual(ctx.initial_stage_id, "stage_Solo")

    def test_initial_stage_is_topological_root(self) -> None:
        """For a linear chain Init→Process→Done, initial stage is Init."""
        ctx = build_runtime_context(_multi_stage_scena())
        self.assertEqual(ctx.initial_stage_id, "stage_Init")

    def test_initial_stage_from_metadata_hint(self) -> None:
        """entry_stage_id in metadata is respected."""
        scena = CanonicalScena(
            name="Hinted",
            version=_version(),
            stages=(_stage("A", index=0), _stage("B", index=1)),
            metadata=CanonicalMetadata(values={"entry_stage_id": "stage_B"}),
        )
        ctx = build_runtime_context(scena)
        self.assertEqual(ctx.initial_stage_id, "stage_B")

    def test_initial_stage_lexicographic_minimum_when_multiple_roots(self) -> None:
        """When multiple root candidates exist, the lexicographic minimum is chosen."""
        scena = CanonicalScena(
            name="MultiRoot",
            version=_version(),
            stages=(_stage("Zebra", index=0), _stage("Alpha", index=1)),
        )
        ctx = build_runtime_context(scena)
        # stage_Alpha < stage_Zebra lexicographically
        self.assertEqual(ctx.initial_stage_id, "stage_Alpha")

    def test_initial_stage_none_for_host_style_scena(self) -> None:
        """Host-style scena (no stages) has initial_stage_id = None."""
        ctx = build_runtime_context(_host_style_scena())
        self.assertIsNone(ctx.initial_stage_id)


# ---------------------------------------------------------------------------
# AC4: Backward compatibility
# ---------------------------------------------------------------------------

class TestBackwardCompatibility(unittest.TestCase):

    # C-category governance-hardened rewrite: explicit profile/posture required.

    def test_host_style_scena_produces_valid_context(self) -> None:
        ctx = build_runtime_context(_host_style_scena())
        self.assertIsInstance(ctx, RuntimeContext)
        self.assertEqual(dict(ctx.stage_graph), {})
        self.assertEqual(dict(ctx.transition_graph), {})
        self.assertIsNone(ctx.initial_stage_id)

    def test_single_stage_no_transitions_valid(self) -> None:
        ctx = build_runtime_context(_single_stage_scena())
        self.assertIsInstance(ctx, RuntimeContext)

    def test_pipeline_to_context_happy_path(self) -> None:
        """Full chord→scena→context pipeline produces a valid RuntimeContext."""
        from chord.bootstrap.chord_to_scena import chord_to_scena

        source = """\
    """ + _CANONICAL_PROFILE_PREAMBLE + """\
assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > Pipeline@1.0.0 {
  stage Init {
    tool bootstrap(mode: "safe")
        goto Process
  }
  stage Process {
    tool execute(workers: 4)
        when is_done -> Done
  }
  stage Done {}

  run { chorus: Suite@1.0 }
}
"""
        canonical = chord_to_scena(source)
        ctx = build_runtime_context(canonical)
        self.assertIsInstance(ctx, RuntimeContext)
        self.assertEqual(ctx.scena_name, "Pipeline")
        self.assertGreater(len(ctx.stage_graph), 0)

    def test_pipeline_tool_registry_populated(self) -> None:
        """Tool invocations from the full pipeline appear in tool_registry."""
        from chord.bootstrap.chord_to_scena import chord_to_scena

        source = """\
    """ + _CANONICAL_PROFILE_PREAMBLE + """\
assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > WithTools@1.0.0 {
  stage Work {
    tool call_api(url: "https://example.com")
  }
  run { chorus: Suite@1.0 }
}
"""
        canonical = chord_to_scena(source)
        ctx = build_runtime_context(canonical)
        self.assertIn("call_api", ctx.tool_registry)


# ---------------------------------------------------------------------------
# Error cases
# ---------------------------------------------------------------------------

class TestRuntimeContextErrors(unittest.TestCase):

    def test_invalid_entry_stage_raises_chord_ir_error(self) -> None:
        """entry_stage_id pointing to a non-existent stage raises ChordIRError."""
        scena = CanonicalScena(
            name="BadEntry",
            version=_version(),
            stages=(_stage("Real"),),
            metadata=CanonicalMetadata(values={"entry_stage_id": "NonExistent"}),
        )
        with self.assertRaises(ChordIRError) as ctx:
            build_runtime_context(scena)
        self.assertIn("NonExistent", ctx.exception.message)

    def test_invalid_entry_stage_codepoint(self) -> None:
        """Error code is chord.ir_error."""
        scena = CanonicalScena(
            name="BadEntry",
            version=_version(),
            stages=(_stage("Real"),),
            metadata=CanonicalMetadata(values={"entry_stage_id": "Ghost"}),
        )
        with self.assertRaises(ChordIRError) as ctx:
            build_runtime_context(scena)
        self.assertEqual(ctx.exception.code, "chord.ir_error")

    def test_missing_provider_raises_chord_ir_error(self) -> None:
        """A stage config referencing an undeclared provider raises ChordIRError."""
        scena = CanonicalScena(
            name="MissingProv",
            version=_version(),
            stages=(
                _stage("Work", config={"provider": "anthropic"}),
            ),
            metadata=CanonicalMetadata(
                values={"providers": {"openai": {}}}
            ),
        )
        with self.assertRaises(ChordIRError) as ctx:
            build_runtime_context(scena)
        self.assertIn("anthropic", ctx.exception.message)

    def test_missing_provider_attaches_filename(self) -> None:
        scena = CanonicalScena(
            name="MissingProv",
            version=_version(),
            stages=(_stage("Work", config={"provider": "unknown"}),),
            metadata=CanonicalMetadata(values={"providers": {"declared": {}}}),
        )
        with self.assertRaises(ChordIRError) as ctx:
            build_runtime_context(scena, filename="my.chord")
        self.assertEqual(ctx.exception.filename, "my.chord")

    def test_missing_tool_target_raises_chord_ir_error(self) -> None:
        """A tool invocation with an empty target raises ChordIRError."""
        scena = CanonicalScena(
            name="EmptyTool",
            version=_version(),
            stages=(
                _stage("Work", config={
                    "invocations": [
                        {"kind": "tool", "target": "", "arguments": {}, "source_order": 0}
                    ]
                }),
            ),
        )
        with self.assertRaises(ChordIRError) as ctx:
            build_runtime_context(scena)
        self.assertIn("no target", ctx.exception.message)

    def test_missing_memory_scope_raises_chord_ir_error(self) -> None:
        """A memory invocation targeting an undeclared scope raises ChordIRError."""
        scena = CanonicalScena(
            name="MissingMem",
            version=_version(),
            stages=(
                _stage("Recall", config={
                    "invocations": [
                        {
                            "kind": "memory",
                            "target": "long_term",
                            "arguments": {},
                            "source_order": 0,
                        }
                    ]
                }),
            ),
            metadata=CanonicalMetadata(
                values={"memory_scopes": {"short_term": {}}}
            ),
        )
        with self.assertRaises(ChordIRError) as ctx:
            build_runtime_context(scena)
        self.assertIn("long_term", ctx.exception.message)

    def test_all_errors_are_chord_ingestion_error(self) -> None:
        """All errors raised by build_runtime_context are ChordIngestionError."""
        bad_cases = [
            # invalid entry stage
            CanonicalScena(
                name="E1",
                version=_version(),
                stages=(_stage("R"),),
                metadata=CanonicalMetadata(values={"entry_stage_id": "Missing"}),
            ),
            # missing provider
            CanonicalScena(
                name="E2",
                version=_version(),
                stages=(_stage("R", config={"provider": "x"}),),
                metadata=CanonicalMetadata(values={"providers": {"y": {}}}),
            ),
            # empty tool target
            CanonicalScena(
                name="E3",
                version=_version(),
                stages=(_stage("R", config={
                    "invocations": [{"kind": "tool", "target": "", "arguments": {}, "source_order": 0}]
                }),),
            ),
            # missing memory scope
            CanonicalScena(
                name="E4",
                version=_version(),
                stages=(_stage("R", config={
                    "invocations": [{"kind": "memory", "target": "undeclared", "arguments": {}, "source_order": 0}]
                }),),
                metadata=CanonicalMetadata(values={"memory_scopes": {"declared": {}}}),
            ),
        ]
        for scena in bad_cases:
            try:
                build_runtime_context(scena)
            except ChordIngestionError:
                pass  # expected
            except Exception as exc:
                self.fail(
                    f"Internal exception leaked for {scena.name!r}: {type(exc).__name__}: {exc}"
                )

    def test_missing_provider_not_raised_when_no_declared_registry(self) -> None:
        """Provider validation is skipped when the scena doesn't declare a providers registry."""
        scena = CanonicalScena(
            name="NoProv",
            version=_version(),
            stages=(_stage("Work", config={"provider": "anything"}),),
            # No metadata["providers"] declared — so no validation.
        )
        ctx = build_runtime_context(scena)
        self.assertIsInstance(ctx, RuntimeContext)


if __name__ == "__main__":
    unittest.main()
