# D6 — Security & Trust Review

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D6 · Security & Trust Review |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Area 6 ("a big one") |
| Boundaries | Evidence only. No threat-model invention — future-metadata candidates are mapped to observed fields only. No design, no ADR. DP-7: evidence ≠ acceptance. |
| Classification | **Present** · **Implied** (inference labelled) · **Missing** (absence by recorded search) · **Unknown** |

Paths are repository-relative. ECOS-D records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`.

---

## 1. How the platform trusts a plugin (Present)

- **Classification chain:** source-type → trust level (`chorais/discovery_security_gate.py` L11–22): stdlib → TRUSTED (unsigned acceptable); entry_point/plugin → AUTHORIZED, missing signature → X7402 warning; shim → GUEST X7404; unknown → UNTRUSTED X7401. Diagnostic space X7400–X7499.
- **Trust vocabularies:** `SecurityTrustLevel` TRUSTED/AUTHORIZED/GUEST/UNTRUSTED (L41–47); `LoaderTrustClass` + UNKNOWN (L68–74).
- **Authoritative authority set:** `{chorus-stdlib, chorus-runtime, workspace-root, registry-hub}` (L214–216).
- **Enforcement per classification:** ACCEPT/WARN/BLOCK/FAIL_CLOSED (`_classify_authoritative_trust` L646–660 — INVALID/revoked/expired signature → UNTRUSTED; `_enforcement_for_classification` L661–670).
- **Authoritative gate runner:** `run_loader_discovery_security_gate_authoritative` (L471–558).

## 2. How the platform distrusts (Present)

- UNTRUSTED classification + FAIL_CLOSED enforcement (§1).
- Workspace undercut detection (`chorais/runtime/orchestration_surface.py` L25274–25275).

## 3. Trust taxonomy vs the authority's questions

| Question | Evidence | Classification |
|---|---|---|
| Local trust | `workspace-root` + `registry-hub` in the authoritative set (discovery_security_gate.py L214–216); workspace undercut detection | Present |
| Publisher trust | `signer_id` on `RegistrySignature` (`chorais/execution/canonical_registry_contract.py` L102–107); `public_key_id`, `certificate_chain` on `ProviderCertificate` (`chorais/providers/certification_models.py` L88–92); **declared publisher field**: none in substrate or web manifests (the editor extension's `publisher` is an external format) | Partially Present (signer/publisher-of-record exists in certificate contracts) / Missing (declared plugin publisher) |
| Runtime trust | Federated model — classification inputs: node identity, signature validity, trust authority, authority sets, trust scale, provenance presence; ACCEPT/WARN/BLOCK/FAIL_CLOSED; missing federated provenance → BLOCK (`docs/spec/security/` X.8.4.5) | Present |
| Execution trust | Binding trust — binding trust must satisfy scena trust; mismatch BLOCK X8424; missing signature fail-closed X8423; guest permitted under compatible posture X8421; invalid trust metadata X8422 ("Trust mismatch behavior is BLOCK, not degrade-to-allow"; surfaces `chorais/scena/execution_envelope.py` + `chorais/execution/runtime_evaluator_invocation.py`) (`docs/spec/security/` X.8.4.2) | Present |
| Capability trust | No capability-trust classification concept recorded; `ceiling_capabilities_forbidden` is a constraint surface, not a trust classification | Missing |
| Distributed trust | `federation_trust_anchor` propagates through overlays, merges, effective IR (`chorais/discovery_security_gate.py` L93–103); federated sync runs `apply_registry_updates(verify_signatures=False)` at the recorded call site (`chorais/execution/distributed_registry_sync_engine.py` L184–224) | Present (model) / evidence-quality note (signature verification disabled at recorded call) |
| Layering | Already layered: 4 trust levels × loader classes × `loader_layer` × per-classification enforcement; X.8.4.2 execution-layer trust sits atop X.8.4.5 federation-layer trust atop the discovery gate | Present |

## 4. Future metadata candidates (commission ask — candidates only, mapped to what exists)

| Candidate | Status | Nearest existing evidence |
|---|---|---|
| Publisher | Missing (declared) | `signer_id` (`canonical_registry_contract.py` L102–107); editor `publisher` field (`editors/vscode/chord/package.json` L6) |
| Maintainer | Missing | none observed |
| Signature | Present | `signature_status` / `signature_algorithm` (`discovery_security_gate.py` L93–103); `RegistrySignature`; `SignatureVerifier` Protocol (`chorais/execution/registry_security_gate_contract.py` L195–200) |
| Hash | Present | `canonical_hash`; `lineage_digest`; `tamper_status` (`discovery_security_gate.py` L93–103) |
| Source | Present | `source_type` (L11–22, L93–103) |
| Trust Class | Present | `LoaderTrustClass` (L68–74) |
| Execution Class | Partially Present | `loader_layer` (L93–103); execution-time trust via X.8.4.2; a distinct *declared* execution class is Missing |

No threat model is invented here; candidates are mapped to observed fields only.

## 5. Evidence-quality notes (recorded facts, cited without judgement)

- Hardcoded HMAC secrets: `chorais/providers/certification.py` `b"chorais-cert-secret"` (L55–59; validate L104–108); `chorais/providers/provenance.py` `b"chorais-prov-key"` (L48–58).
- Permissive wired verifier: `_PermissiveSignatureVerifier` returns True/None/MISSING (`chorais/execution/registry_entry_boundary_adapter.py` L391–393).
- Stdlib: "signature verification is a build-time concern" (`chorais/discovery_security_gate.py` L834–838; `build_stdlib_security_metadata` L834–838).
- Governance band floor check placeholder: "Placeholder: actual check would verify against bindings; pass" (`chorais/runtime/orchestration_surface.py` L15032–15042).

## 6. What remains unknown

1. Whether publisher trust becomes a declared plugin field or remains certificate-derived.
2. Whether capability trust becomes a concept.
3. Whether distributed sync ever runs with `verify_signatures=True` (the recorded call disables it; other call sites not searched to resolution).
4. Whether any non-permissive `SignatureVerifier` implementation is wired at runtime.