# D7 — Integrity / Non-Tamper Review

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D7 · Integrity / Non-Tamper Review |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Area 7 (dedicated section per commission) |
| Boundaries | Evidence only. No threat-model invention. No design, no ADR. DP-7: evidence ≠ acceptance. |
| Classification | **Present** · **Implied** (inference labelled) · **Missing** (absence by recorded search) · **Unknown** |

Paths are repository-relative. ECOS-D records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`.

---

## 1. Hashing (machinery Present; plugin-specific advertisement Missing)

- **XM8 byte-identity:** pinned-file manifest `tests/fixtures/mvp/lockdown_manifest.json`; frozen digest; census 78F baseline; refreeze owned by Programme-Close (ECOS-D:6; XM8 discipline).
- **Golden fingerprints + ECOS-D state SHA-256 verification** (ECOS-D tranche records).
- **ExecutionEnvelope determinism hashes:** `chorais/runtime/envelope.py` L80–201.
- **SHA-256 digest chains:** `archive/retired/chorais/runtime/state_transition_v2.py` L37–68 — **retired RET-1 estate copy** (pyproject `norecursedirs` comment: "archive/ holds retired RET-1 estate copies", `pyproject.toml` L37–38). Cited as pattern evidence, not live code.
- **ADR-0100:** Lineage identity `lineage_digest` sha256; Provenance identity `canonical_hash` (ADR-0100 L35–111).
- **Missing:** plugin/manifest-specific hash advertisement (no recorded surface).

## 2. Signing (contract layer Present; wired layer permissive)

- `RegistrySignature` (algorithm e.g. ed25519, base64 value, signed_at, signer_id) — `chorais/execution/canonical_registry_contract.py` L102–107.
- `RegistrySignatureStatus` + `SignatureVerifier` Protocol + canonical 8-stage verification pipeline — `chorais/execution/registry_security_gate_contract.py` L18–24, L195–200, L272–282.
- **Wired verifier permissive:** `_PermissiveSignatureVerifier` returns True/None/MISSING — `chorais/execution/registry_entry_boundary_adapter.py` L391–393.
- Stdlib: "signature verification is a build-time concern" — `chorais/discovery_security_gate.py` L834–838.
- Provider certificates: `ProviderCertificationEngine` HMAC-SHA256 with hardcoded secret (`chorais/providers/certification.py` L55–59, validate L104–108); `ProviderCertificate` public_key_id/certificate_chain (`chorais/providers/certification_models.py` L88–92).

## 3. Per-artefact answers (authority's questions)

| Question | Answer from evidence | Locator |
|---|---|---|
| Can plugins be hashed? | Hashing machinery exists for files/bytes (XM8 manifest, envelope hashes, lineage digests); plugin-specific hash advertisement does not | §1 |
| Can plugins be signed? | Signature contracts exist and discovery-gate enforcement uses `signature_status`; a substrate plugin defaults to AUTHORIZED-with-warning when unsigned | `chorais/discovery_security_gate.py` L11–22, L471–558 |
| Can manifests be signed? | No manifest-signing surface recorded. Web-manifest integrity = ETag derived from manifest hash (cache-validation integrity, not signing) | `docs/spec/test_plugin_hot_reload_x27.md` |
| Can capability contracts be signed? | No signature surface recorded on `capabilities_contract` | Missing |
| Can registry advertisements be signed? | Contract layer yes (`RegistrySignature` + 8-stage pipeline); the recorded distributed-sync call disables verification (`verify_signatures=False`) | `chorais/execution/distributed_registry_sync_engine.py` L184–224 |

## 4. Are hashes and signatures the only integrity models? — No; alternatives are evidenced

1. **Integrity by byte-identity freeze** — XM8 pinned-file manifest discipline; deterministic-path byte-identity expectations (ECOS-D:5/6; XM8 discipline).
2. **Integrity by replay equality** — ADR-0100 AF-6 "identity equality = replay primitive" (ADR-0100 L35–111); golden-corpus replay.
3. **Integrity by deterministic digest chains** — envelope determinism hashes (`chorais/runtime/envelope.py` L80–201); retired digest-chain pattern (§1).
4. **Integrity by authority-set admission** — trust classification and ACCEPT/WARN/BLOCK/FAIL_CLOSED enforcement keyed to authority membership and source-type, not to cryptographic verification (`chorais/discovery_security_gate.py` L214–216, L646–670).
5. **Integrity by cache validation** — mtime + TTL(5min) + ETag-from-manifest-hash (web plugins, `docs/spec/test_plugin_hot_reload_x27.md`).

**Observation (recorded, not designed):** the estate already operates at least three non-cryptographic integrity models alongside the hash/signature contract layer. Whether any becomes the plugin integrity model is an authority decision.

## 5. Tamper evidence

- `tamper_status` field on `DiscoverySecurityMetadata` (`chorais/discovery_security_gate.py` L93–103).

## 6. What remains unknown

1. Whether any non-permissive `SignatureVerifier` implementation is wired at runtime.
2. Whether distributed sync ever runs with `verify_signatures=True`.
3. Whether the digest-chain pattern exists in live code outside `archive/` (`state_transition_v2.py` resolves only under `archive/retired/`).
4. Whether plugin manifests would adopt hash/signature integrity or rely on the determinism/authority models.