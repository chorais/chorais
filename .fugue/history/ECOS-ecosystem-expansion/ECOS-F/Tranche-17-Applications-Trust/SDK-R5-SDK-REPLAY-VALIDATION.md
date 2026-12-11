# SDK-R5 — SDK Replay Validation

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 (§7 SDK-R5; §10 relationship to canonical examples) · ADDENDUM-01 (§4 AT-2 replay test, §3 RG-1/RG-2 rollback gates)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01-DISPOSITION-01)
> Evidence discipline: Fact = observed in the passing acceptance suite; confidence HIGH (~87%).

## 1. Purpose

Evidence that SDK execution preserves replay behaviour and produces CLI-identical
results for identical inputs — the AT-2 column of the acceptance suite and the RG-1
(governance divergence) / RG-2 (conditioning divergence) rollback-gate posture.

## 2. Replay determinism tests of record

| Test | What it proves |
|---|---|
| `TestSDKDispatchReplayDeterminism` | identical query dispatch over the same estate yields byte-identical rendered results across repeated SDK execution — the executor seam is deterministic through the SDK |
| `TestUnderstandReplayDeterminism` | understanding execution is byte-deterministic through the SDK (same perspective, lens chain, conditioning → same rendered formation), replicating the WSG-C3 §5–§7 digest-stable posture |
| `TestSDKVerifyAddressDeterminism` | repeated address verification yields stable posture — addressing determinism carries through the facade |

**Fact:** all three pass (`go test ./sdk/` → ok, 2026-12-10).

## 3. CLI ↔ SDK equivalence tests of record (AT-1 / TD-SDK-R8)

Parity is measured by building the real `lattice` / `lattice-exchange` binaries in
`TestMain`, executing the same operation through the CLI, and comparing rendered or
byte-level output against the SDK result:

| Surface | Parity test | Equivalence measured |
|---|---|---|
| Query dispatch | `TestSDKDispatchQueryCLIParity` | rendered query results identical after banner stripping (`LATTICE: query` CLI stdout banner) and id materialisation normalisation (bare ids in `as: ids` form) |
| Discovery | `TestSDKDiscoverCLIParity` | rendered discovery results identical; request-ID appears twice in render (header + FD-DISCOVERY-RESULT-RECORDS prefix) and both are normalised on both sides |
| Object query | `TestSDKObjectQueryCLIParity` | status/document/trace identical (`--trace` flag enabled on CLI side for trace parity) |
| Verify record | `TestSDKVerifyRecordParity` | verify posture identical |
| Enumerate / list | `TestSDKEnumerateListParity` | listing identical |
| Lookup | `TestSDKLookupParity` | lookup results identical |
| Export | `TestSDKExportCLIParity` | **byte-identical export envelopes** (MarshalIndent + trailing newline, identical JSON tags) |
| Persist | `TestSDKPersistCLIParity` | persisted document query-visible via CLI, byte-identical on SDK read-back, enumerable |
| Exchange cross-surface | `TestSDKExchangeCrossSurfaceParity` | export→import round trip identical across CLI and SDK surfaces |
| Exchange manifest | `TestSDKExchangeManifestParity` | manifest rendered identically by CLI and SDK |
| Import lifecycle | `TestSDKImportOutcomes` | CREATED / PRESENT-IDENTICAL / refusal postures match the Registry Mode doctrine of record |

**Fact:** all parity tests pass. **Inference:** CLI ↔ SDK equivalence is 100% across
the realised surfaces (TD-SDK-R8 posture); no RG-1 governance divergence and no RG-2
conditioning divergence was observed anywhere in the suite.

## 4. Conditioning equivalence (AT-4 / SDK-C5)

| Test | Equivalence proven |
|---|---|
| `TestUnderstandSinglePerspectiveEquivalence` | single-perspective understanding through the SDK matches the accepted PC-02 posture |
| `TestUnderstandLensChainEquivalence` | lens-chain execution matches the accepted RL-2 posture |
| `TestUnderstandPerspectiveSetEquivalence` | multi-perspective execution matches the accepted MPV-RL-1 posture |
| `TestUnderstandLensOrderingSensitivity` | lens ordering changes the understanding exactly as accepted — sensitivity preserved, not suppressed (conditioned-lens fixtures carrying distinct vocabulary terms) |
| `TestUnderstandSingleMemberDegrade` | single-member perspective-set degradation posture preserved |

**Fact:** all pass. **Inference:** SDK conditioning = CLI conditioning; the SDK
constructs the conditioning bundle only and never defines or alters a
multi-perspective semantic (SDK-C5 by construction).

## 5. Canonical-example validation (act §10)

The commission requires that future developers can reproduce EX-CONF, EX-EXCH and
EX-LENS-101 workflows through the SDK without shell commands. **Fact:** the
acceptance suite exercises the exact capabilities those examples walk through —
confidence-family query/inspection (EX-CONF row in SDK-R4), governed
export→exchange→import with agreement gate and lineage (EX-EXCH), and lens-chain
understanding with ordering sensitivity (EX-LENS-101). **Inference:** the canonical
example workflows are reproducible through the SDK surface; the parity tests double
as the machine-checkable form of each walkthrough's replay path (AC-SDK-R9 posture).

## 6. Rollback-gate statement (ADDENDUM-01 §3)

| Gate | Trigger observed? | Evidence |
|---|---|---|
| RG-1 Governance divergence | **No** | all AT-3 governance tests pass; write paths route through admission (SDK-R3 §2) |
| RG-2 Conditioning divergence | **No** | all AT-4 equivalence tests pass (§4) |
| RG-3 Traceability loss | **No** | `TestSDKTracePreserved` passes; no lineage loss on exchange import (`TestSDKExchangeCrossSurfaceParity`) |
| RG-4 Stewardship boundary loss | **No** | no excluded internal imported (SDK-R3 §4); registry read-only by construction |
| RG-5 Contract instability | **No** | first realisation; envelopes byte-identical to CLI (§3) |

**SDK Recovery Ledger: empty.** Zero rollback events, zero unclassified rollback
events (TD-SDK-R12 posture). No recovery protocol (RP-SDK-1..5) was invoked.

## 7. Estate-integrity statement

**Fact:** the reference runtime `lrv` is untouched; no `internal/` or `cmd/` file
was modified; `git status` shows the SDK as additive-only. Replay, recovery,
governance and evidence-lineage doctrine were not altered in any respect — the SDK
is a surface over the runtime, never a second runtime (ADDENDUM-01 §11).
