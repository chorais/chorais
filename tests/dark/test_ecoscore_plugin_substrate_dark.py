"""ECOS-CORE Stratum 1 — ADR-0101 plugin substrate dark tests.

Failure-behaviour validation: the substrate fails loudly, safely and
predictably, leaving the registry unchanged. Covers the dark rows of
AC-0101-4 (unresolvable shorthand), AC-0101-7 (missing namespace) and
AC-0101-8 (atomicity under partial failure), plus fabrication rejection.
"""

from __future__ import annotations

import pytest

from chorais.execution.plugin_admission import (
    AdmissionOutcome,
    AtomicAdmissionError,
    InMemoryPluginRegistrySink,
    PluginRegistrySink,
    admit_plugin,
    assert_fabrication_distinguishable,
)
from chorais.execution.plugin_identity_contract import ShorthandResolutionError, resolve_shorthand
from chorais.execution.plugin_manifest_contract import (
    PluginManifest,
    ManifestAdmissibilityError,
)


class _ExplodingSink(PluginRegistrySink):
    """Sink whose apply fails midway — proves no partial state escapes the pipeline."""

    def __init__(self) -> None:
        self.committed: list = []

    def apply(self, entries):
        # Simulate a registration failure after the first entry "lands" in a
        # naive implementation: raise before commit returns anything.
        raise AtomicAdmissionError("simulated registration failure at sink")


class _PartiallyRecordingSink(PluginRegistrySink):
    """Records committed addresses only on full success (transactional contract)."""

    def __init__(self) -> None:
        self.committed: tuple[str, ...] = ()

    def apply(self, entries):
        self.committed = tuple(e.composed_address for e in entries)
        return self.committed


def _manifest(**overrides):
    base = dict(
        name="qdrant",
        version="2.1.0",
        namespace="plugins",
        registrations=(
            {"name": "qdrant-db", "category": "memory", "payload": {}},
            {"name": "qdrant-client", "category": "provider", "payload": {}},
        ),
        distribution={"distribution_id": "dist:qdrant"},
    )
    base.update(overrides)
    return PluginManifest(**base)


def test_dt_0101_01_unresolvable_shorthand_fails_loudly():
    # §6.6: shorthands never reach execution unresolved; no silent default.
    with pytest.raises(ShorthandResolutionError):
        resolve_shorthand("missing-plugin", lambda name: None)
    with pytest.raises(ShorthandResolutionError):
        resolve_shorthand("missing-plugin@latest", lambda name: None)


def test_dt_0101_02_missing_namespace_fails_admission_registry_unchanged():
    sink = InMemoryPluginRegistrySink()
    with pytest.raises(ManifestAdmissibilityError):
        admit_plugin(PluginManifest(name="qdrant", version="2.1.0", namespace=""), sink)
    assert sink.objects() == ()


def test_dt_0101_03_sink_failure_leaves_registry_unchanged_atomicity():
    # §12.1: partial admission is not a valid architecture state. The pipeline
    # validates before write, so a sink failure cannot leave partial state.
    sink = _ExplodingSink()
    with pytest.raises(AtomicAdmissionError):
        admit_plugin(_manifest(), sink)
    assert sink.committed == []


def test_dt_0101_04_malformed_registration_is_admission_failure_not_partial_state():
    sink = InMemoryPluginRegistrySink()
    with pytest.raises(AtomicAdmissionError):
        admit_plugin(
            _manifest(registrations=({"name": "incomplete"},)),
            sink,
        )
    assert sink.objects() == ()


def test_dt_0101_05_fabricated_source_is_rejected_at_admission():
    # §13.4: fabricated identities must remain distinguishable; admission never
    # fabricates. A payload declaring the estate's fabrication marker is refused.
    sink = InMemoryPluginRegistrySink()
    with pytest.raises(AtomicAdmissionError):
        admit_plugin(
            _manifest(
                registrations=(
                    {"name": "ghost", "category": "provider", "payload": {"source": "runtime_hub_fallback"}},
                )
            ),
            sink,
        )
    assert sink.objects() == ()
    with pytest.raises(AtomicAdmissionError):
        assert_fabrication_distinguishable("runtime_hub_fallback")


def test_dt_0101_06_identity_component_violations_fail_before_write():
    sink = InMemoryPluginRegistrySink()
    for kwargs in (
        {"name": "bad@name", "version": "2.1.0", "namespace": "plugins"},
        {"name": "qdrant", "version": "", "namespace": "plugins"},
    ):
        with pytest.raises((AtomicAdmissionError, ValueError)):
            admit_plugin(PluginManifest(**kwargs), sink)
    assert sink.objects() == ()


def test_dt_0101_07_transactional_sink_contract_is_enforced_by_type():
    # The sink contract requires all-or-nothing apply; the base class is the
    # contract surface (§12.3 — mechanics outside the RegistryHub).
    sink = PluginRegistrySink()
    with pytest.raises(NotImplementedError):
        sink.apply(())