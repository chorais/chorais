"""WS-1 I-11 loader disposition tests.

Authority basis: AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01
and Addendum I-11 (binding conformance and negative-path acceptance matrix).

Proves that the provider entry-point loader:

- admits ONLY explicitly authorised local-development candidates through the
  bounded shadow-compatible loading posture (pipes-category precedent);
- preserves the strict X8419 posture byte-unchanged for every other
  candidate (third-party, unknown-origin, workspace-namespace claimants);
- never fabricates signature status, signature authority, publisher
  verification, provenance chains or ownership (missing stays missing);
- keeps canonical post-load admission and runtime authorisation mandatory
  (successful loading is not successful admission is not permission to
  execute);
- records origin classification, authorisation basis, loader policy and
  outcome for every I-11 loading decision (ruling §8.4).

Real-distribution conformance (RD-1..RD-3, Addendum I-11 §3) lives in
``test_ws1_i11_real_distribution.py``; manifest version disagreement
(I11-11) is covered by ``test_ws1_probe_manifest_admission.py`` and
entry-point/distribution version disagreement (I11-10) by
``test_ws1_version_carrier.py``.
"""

from __future__ import annotations

import unittest
from types import SimpleNamespace
from typing import Any
from unittest.mock import patch

from chorais.execution.admission import (
    RegistryExtensionLoader,
    RuntimeRegistryHubBuilder,
)
from chorais.providers.adapter import ProviderRequest, ProviderResponse


# ---------------------------------------------------------------------------
# Doubles: real-EntryPoint-shaped candidates WITHOUT authoritative envelope
# attributes. importlib.metadata EntryPoints cannot carry signature attrs, so
# attribute absence is what separates reality from test doubles that set them;
# doubles carrying envelope attributes always route strict (by design).
# ---------------------------------------------------------------------------


class _StubProvider:
    def invoke(self, request: ProviderRequest, context: Any) -> ProviderResponse:
        return ProviderResponse(
            provider_name="stub",
            model_name=None,
            output_text="stub",
            raw_output={},
            metadata={},
        )


def _make_clean_ep(
    name: str,
    version: str,
    *,
    dist_name: str | None = "chorais-probe",
    load_value: Any = None,
    load_error: Exception | None = None,
) -> SimpleNamespace:
    """A candidate shaped like a real installed EntryPoint (no envelope attrs)."""

    def _load() -> Any:
        if load_error is not None:
            raise load_error
        return load_value if load_value is not None else _StubProvider()

    return SimpleNamespace(
        name=f"{name}@{version}",
        value=f"chorais_probe.adapter:{name}",
        group="chorus.providers",
        dist=SimpleNamespace(name=dist_name, version=version) if dist_name is not None else None,
        load=_load,
    )


def _policy(entry: str = "probe@0.1.0", **overrides: Any) -> dict[str, dict[str, str]]:
    record = {
        "distribution": "chorais-probe",
        "version": "0.1.0",
        "basis": "WS-1 I-11 local-development authorisation",
        "environment": "test",
    }
    record.update(overrides)
    return {entry: record}


def _ingest(loader: RegistryExtensionLoader, eps: list[Any]) -> None:
    with patch(
        "chorais.execution.admission.entry_points",
        side_effect=lambda group=None, *_a, **_k: eps if group == "chorus.providers" else [],
    ):
        loader.ingest_entry_points()


def _diagnostics(loader: RegistryExtensionLoader, code: str) -> list[dict[str, Any]]:
    return [d for d in loader.boundary_diagnostics if d.get("code") == code]


# ---------------------------------------------------------------------------
# I11-01 / I11-12 / I11-18 — authorised local-development loading
# ---------------------------------------------------------------------------


class TestAuthorisedLocalDevelopmentLoading(unittest.TestCase):
    def test_i11_01_authorised_local_probe_is_eligible_for_bounded_loading(self) -> None:
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        ep = _make_clean_ep("probe", "0.1.0")
        _ingest(loader, [ep])

        self.assertEqual(list(loader.providers), ["probe@0.1.0"])
        self.assertIsInstance(loader.providers["probe@0.1.0"], _StubProvider)
        self.assertEqual(loader.entry_point_versions, {"probe@0.1.0": "0.1.0"})
        self.assertEqual(loader.load_errors, [])
        self.assertEqual(_diagnostics(loader, "X8419"), [])

    def test_i11_12_missing_signature_evidence_recorded_as_missing_never_verified(self) -> None:
        """The eligible pathway uses the minimal shadow-compatible payload:
        no envelope keys, so the authoritative envelope gate never triggers,
        and no signature claim is fabricated anywhere."""
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        ep = _make_clean_ep("probe", "0.1.0")
        _ingest(loader, [ep])

        decision = _diagnostics(loader, "I11-LOCAL-DEV-LOAD")
        self.assertEqual(len(decision), 1)
        details = decision[0]["details"]
        self.assertEqual(details["signature_evidence"], "missing")
        for diagnostic in loader.boundary_diagnostics:
            blob = f"{diagnostic.get('message', '')}{diagnostic.get('details', '')}"
            self.assertNotIn("verified", blob.lower())

    def test_i11_12_eligible_payload_is_minimal_shadow_compatible(self) -> None:
        """Direct evidence that the eligible candidate receives exactly the
        pipes-precedent payload at the pre-load gate: the four minimal keys
        and nothing else (the post-validation entry gate intentionally
        passes only ``entry_point``/``category``)."""
        import chorais.execution.admission as admission_module
        from chorais.registry_entry_boundary_adapter import (
            run_admission_security_gate_authoritative as real_gate,
        )

        calls: list[dict[str, Any]] = []

        def capturing_gate(**kwargs: Any) -> Any:
            calls.append(dict(kwargs))
            return real_gate(**kwargs)

        original = admission_module.run_admission_security_gate_authoritative
        admission_module.run_admission_security_gate_authoritative = capturing_gate
        try:
            loader = RegistryExtensionLoader(local_development_plugins=_policy())
            _ingest(loader, [_make_clean_ep("probe", "0.1.0")])
        finally:
            admission_module.run_admission_security_gate_authoritative = original

        self.assertTrue(calls, "security gates were invoked for the eligible candidate")
        pre_load_payloads = [call["payload"] for call in calls if "entry_point" not in call["payload"]]
        self.assertEqual(len(pre_load_payloads), 1)
        payload = pre_load_payloads[0]
        self.assertEqual(
            sorted(payload),
            ["admission_mechanism", "category", "source_type", "version"],
        )
        self.assertNotIn("signature_status", payload)
        self.assertNotIn("provenance_chain", payload)

    def test_i11_18_loading_decision_trace_is_attributable(self) -> None:
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        _ingest(loader, [_make_clean_ep("probe", "0.1.0")])

        decision = _diagnostics(loader, "I11-LOCAL-DEV-LOAD")
        self.assertEqual(len(decision), 1)
        details = decision[0]["details"]
        self.assertEqual(details["origin_classification"], "LOCAL-DEVELOPER")
        self.assertEqual(details["loader_policy"], "shadow_compatible")
        self.assertEqual(details["outcome"], "eligible-for-bounded-loading")
        self.assertEqual(details["distribution"], "chorais-probe")
        self.assertEqual(details["distribution_version"], "0.1.0")
        self.assertEqual(details["authorisation_basis"], "WS-1 I-11 local-development authorisation")
        self.assertEqual(details["environment_scope"], "test")
        self.assertEqual(details["entry_point"], "chorais_probe.adapter:probe")


# ---------------------------------------------------------------------------
# I11-02 / I11-03 / I11-04 / I11-13 / I11-22 / I11-25 / I11-26 — strict posture
# ---------------------------------------------------------------------------


class TestStrictPosturePreserved(unittest.TestCase):
    def test_i11_02_local_plugin_without_registration_is_refused(self) -> None:
        loader = RegistryExtensionLoader()
        _ingest(loader, [_make_clean_ep("probe", "0.1.0")])

        self.assertEqual(loader.providers, {})
        refusals = _diagnostics(loader, "X8419")
        self.assertEqual(len(refusals), 1)
        self.assertNotEqual(loader.load_errors, [])

    def test_i11_03_installed_third_party_distribution_keeps_strict_policy(self) -> None:
        loader = RegistryExtensionLoader()
        _ingest(loader, [_make_clean_ep("vendor", "2.0.0", dist_name="vendor-plugin")])

        self.assertEqual(loader.providers, {})
        self.assertEqual(len(_diagnostics(loader, "X8419")), 1)

    def test_i11_04_unknown_origin_fails_closed(self) -> None:
        # A candidate whose supplying distribution identity cannot be
        # established can never qualify: the A-1 version gate fails closed
        # (collected load error) before any loader-policy classification.
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        _ingest(loader, [_make_clean_ep("probe", "0.1.0", dist_name=None)])

        self.assertEqual(loader.providers, {})
        self.assertEqual(len(loader.load_errors), 1)
        self.assertIn("no supplying distribution version", str(loader.load_errors[0]))
        # No I-11 loading decision occurred: origin classification never ran.
        self.assertEqual(_diagnostics(loader, "I11-LOCAL-DEV-LOAD"), [])

    def test_i11_13_missing_signature_on_third_party_keeps_strict_refusal(self) -> None:
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        _ingest(loader, [_make_clean_ep("vendor", "2.0.0", dist_name="vendor-plugin")])

        self.assertEqual(loader.providers, {})
        self.assertEqual(len(_diagnostics(loader, "X8419")), 1)

    def test_i11_25_loader_configuration_absent_selects_strict_default(self) -> None:
        loader = RegistryExtensionLoader(group_prefix="chorus")
        self.assertEqual(loader._local_development_plugins, {})
        _ingest(loader, [_make_clean_ep("probe", "0.1.0")])
        self.assertEqual(loader.providers, {})
        self.assertEqual(len(_diagnostics(loader, "X8419")), 1)

    def test_i11_26_local_development_policy_absent_in_production_ingest_refuses(self) -> None:
        builder = RuntimeRegistryHubBuilder()
        with patch(
            "chorais.execution.admission.entry_points",
            side_effect=lambda group=None, *_a, **_k: (
                [_make_clean_ep("probe", "0.1.0")] if group == "chorus.providers" else []
            ),
        ):
            builder.ingest()
        self.assertNotIn("probe@0.1.0", builder._providers)


# ---------------------------------------------------------------------------
# I11-05 / I11-06 — false ownership and namespace claims
# ---------------------------------------------------------------------------


class TestOwnershipAndNamespaceClaims(unittest.TestCase):
    def test_i11_05_falsely_declared_local_ownership_is_refused(self) -> None:
        # Candidate matches the policy NAME but its supplying distribution
        # identity does not match the registration: strict pathway.
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        _ingest(loader, [_make_clean_ep("probe", "0.1.0", dist_name="impostor-distribution")])

        self.assertEqual(loader.providers, {})
        self.assertEqual(len(_diagnostics(loader, "X8419")), 1)
        not_eligible = _diagnostics(loader, "I11-LOCAL-DEV-LOAD")
        self.assertEqual(len(not_eligible), 1)
        self.assertEqual(not_eligible[0]["details"]["outcome"], "strict-pathway-applied")
        self.assertIn("LD-2", not_eligible[0]["details"]["classification_reason"])

    def test_i11_06_workspace_namespace_without_workspace_authority_is_refused(self) -> None:
        # A distribution declaring a workspace-shaped namespace gains nothing:
        # namespace is not evidence of ownership (ruling §3 important
        # distinction; LD-1 registration is the only basis).
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        _ingest(loader, [_make_clean_ep("probe", "0.1.0", dist_name="workspace-plugin")])

        self.assertEqual(loader.providers, {})
        self.assertEqual(len(_diagnostics(loader, "X8419")), 1)

    def test_double_carrying_envelope_attributes_always_routes_strict(self) -> None:
        # Authorisation never downgrades signature evidence: a candidate that
        # carries authoritative envelope evidence keeps the strict pathway
        # even when policy-named.
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        ep = _make_clean_ep("probe", "0.1.0")
        ep.signature_status = "verified"
        ep.signature_authority = "registry-hub"
        _ingest(loader, [ep])

        self.assertEqual(loader.providers, {})
        self.assertEqual(len(_diagnostics(loader, "X8419")), 1)
        not_eligible = _diagnostics(loader, "I11-LOCAL-DEV-LOAD")
        self.assertEqual(len(not_eligible), 1)
        self.assertIn("envelope evidence", not_eligible[0]["details"]["classification_reason"])


# ---------------------------------------------------------------------------
# I11-14 / I11-27 / I11-28 — admission failure, independence, isolation
# ---------------------------------------------------------------------------


class TestAdmissionFailureAndIsolation(unittest.TestCase):
    def test_i11_14_eligible_plugin_failing_load_commits_no_registration(self) -> None:
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        _ingest(loader, [_make_clean_ep("probe", "0.1.0", load_error=ImportError("broken plugin"))])

        self.assertEqual(loader.providers, {})
        self.assertEqual(len(loader.load_errors), 1)
        self.assertIn("broken plugin", str(loader.load_errors[0].cause))

    def test_i11_27_candidates_evaluated_independently_no_trust_inheritance(self) -> None:
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        authorised = _make_clean_ep("probe", "0.1.0")
        unauthorised = _make_clean_ep("vendor", "2.0.0", dist_name="vendor-plugin")
        _ingest(loader, [unauthorised, authorised])

        self.assertEqual(list(loader.providers), ["probe@0.1.0"])
        self.assertEqual(len(_diagnostics(loader, "X8419")), 1)
        decisions = _diagnostics(loader, "I11-LOCAL-DEV-LOAD")
        self.assertEqual(len(decisions), 1)
        self.assertEqual(decisions[0]["entry_id"], "probe@0.1.0")

    def test_i11_28_loader_import_failure_is_explicit_without_partial_admission(self) -> None:
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        failing = _make_clean_ep("probe", "0.1.0", load_error=ImportError("module import failed"))
        healthy = _make_clean_ep("probe2", "0.2.0")
        policy = _policy()
        policy["probe2@0.2.0"] = {
            "distribution": "chorais-probe",
            "version": "0.2.0",
            "basis": "WS-1 I-11 local-development authorisation",
            "environment": "test",
        }
        loader2 = RegistryExtensionLoader(local_development_plugins=policy)
        _ingest(loader2, [failing, healthy])

        self.assertEqual(list(loader2.providers), ["probe2@0.2.0"])
        self.assertEqual(len(loader2.load_errors), 1)
        self.assertEqual(loader2.load_errors[0].entry_point, "probe@0.1.0")


# ---------------------------------------------------------------------------
# I11-24 — replay/provenance inspection: no fabricated claims anywhere
# ---------------------------------------------------------------------------


class TestNoFabricatedProvenance(unittest.TestCase):
    def test_i11_24_no_verified_signature_or_ownership_claim_in_any_diagnostic(self) -> None:
        loader = RegistryExtensionLoader(local_development_plugins=_policy())
        _ingest(loader, [_make_clean_ep("probe", "0.1.0")])
        _ingest_again = RegistryExtensionLoader()
        _ingest(_ingest_again, [_make_clean_ep("vendor", "2.0.0", dist_name="vendor-plugin")])

        for candidate in (loader, _ingest_again):
            for diagnostic in candidate.boundary_diagnostics:
                blob = f"{diagnostic.get('message', '')} {diagnostic.get('details', '')}"
                self.assertNotIn("signature_status=verified", blob)
                self.assertNotIn('"signature_status": "verified"', blob)
                self.assertNotIn("verified publisher", blob.lower())
                self.assertNotIn("cryptographically verified", blob.lower())


# ---------------------------------------------------------------------------
# I11-07 / I11-08 / I11-09 — workspace-level participation via existing
# contracts (no admission.py change): eligibility comes from explicit
# registration in the ACTIVE workspace's manifest only.
# ---------------------------------------------------------------------------


class TestWorkspaceParticipation(unittest.TestCase):
    def _write_manifest(self, root: Any, payload: dict[str, Any]) -> None:
        import json

        (root / "chorais.workspace.json").write_text(json.dumps(payload), encoding="utf-8")

    def test_i11_07_workspace_registration_eligible_under_recorded_policy(self) -> None:
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write_manifest(
                root,
                {
                    "providers": [
                        {
                            "provider_id": "probe",
                            "version": "0.1.0",
                            "adapter": {
                                "entrypoint": (
                                    "tests.unit.test_ws1_i11_loader_disposition:"
                                    "_workspace_adapter_factory"
                                )
                            },
                        }
                    ]
                },
            )
            builder = RuntimeRegistryHubBuilder().with_workspace_assets(
                workspace_roots=[str(root)], load_provider_adapters=True
            )
            self.assertIn("probe", builder._providers)

    def test_i11_08_registration_outside_active_workspace_is_refused(self) -> None:
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            outside = Path(td) / "outside"
            outside.mkdir()
            self._write_manifest(
                outside,
                {
                    "providers": [
                        {
                            "provider_id": "probe",
                            "version": "0.1.0",
                            "adapter": {
                                "entrypoint": (
                                    "tests.unit.test_ws1_i11_loader_disposition:"
                                    "_workspace_adapter_factory"
                                )
                            },
                        }
                    ]
                },
            )
            builder = RuntimeRegistryHubBuilder().with_workspace_assets(
                workspace_roots=[str(root)], load_provider_adapters=True
            )
            self.assertNotIn("probe", builder._providers)

    def test_i11_09_removed_workspace_registration_is_no_longer_eligible(self) -> None:
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            manifest = root / "chorais.workspace.json"
            self._write_manifest(
                root,
                {
                    "providers": [
                        {
                            "provider_id": "probe",
                            "version": "0.1.0",
                            "adapter": {
                                "entrypoint": (
                                    "tests.unit.test_ws1_i11_loader_disposition:"
                                    "_workspace_adapter_factory"
                                )
                            },
                        }
                    ]
                },
            )
            RuntimeRegistryHubBuilder().with_workspace_assets(
                workspace_roots=[str(root)], load_provider_adapters=True
            )
            manifest.unlink()
            builder = RuntimeRegistryHubBuilder().with_workspace_assets(
                workspace_roots=[str(root)], load_provider_adapters=True
            )
            self.assertNotIn("probe", builder._providers)

    def test_workspace_registration_missing_version_fails_closed(self) -> None:
        """ADR-0151 fail-closed identity: a workspace registration without a
        declared version must not silently register an unversioned identity."""
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write_manifest(
                root,
                {"providers": [{"provider_id": "probe", "adapter": {"entrypoint": "x:y"}}]},
            )
            with self.assertRaises(Exception):
                RuntimeRegistryHubBuilder().with_workspace_assets(
                    workspace_roots=[str(root)], load_provider_adapters=True
                ).build()


def _workspace_adapter_factory() -> _StubProvider:
    return _StubProvider()


# ---------------------------------------------------------------------------
# I11-07 hub-level ingest with the I-11 policy threading
# ---------------------------------------------------------------------------


class TestIngestPolicyThreading(unittest.TestCase):
    def test_ingest_forwards_local_development_policy_to_loader(self) -> None:
        builder = RuntimeRegistryHubBuilder()
        with patch(
            "chorais.execution.admission.entry_points",
            side_effect=lambda group=None, *_a, **_k: (
                [_make_clean_ep("probe", "0.1.0")] if group == "chorus.providers" else []
            ),
        ):
            builder.ingest(local_development_plugins=_policy())
        self.assertIn("probe@0.1.0", builder._providers)
        self.assertEqual(builder._provider_versions.get("probe@0.1.0"), "0.1.0")

    def test_malformed_policy_fails_closed_at_loader_construction(self) -> None:
        for bad in (
            {"": {"distribution": "d", "version": "1", "basis": "b", "environment": "e"}},
            {"probe@0.1.0": "not-a-mapping"},
            {"probe@0.1.0": {"distribution": "chorais-probe", "version": "0.1.0"}},
            {"probe@0.1.0": {"distribution": "", "version": "0.1.0", "basis": "b", "environment": "e"}},
            {"probe@0.1.0": {"distribution": "chorais-probe", "version": "", "basis": "b", "environment": "e"}},
            {"probe@0.1.0": {"distribution": "chorais-probe", "version": "0.1.0", "basis": " ", "environment": "e"}},
            {"probe@0.1.0": {"distribution": "chorais-probe", "version": "0.1.0", "basis": "b"}},
        ):
            with self.assertRaises(ValueError):
                RegistryExtensionLoader(local_development_plugins=bad)


if __name__ == "__main__":
    unittest.main()
