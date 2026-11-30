# ECOS-F:10:V-01 — D-3: Target Challenge Results

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:V-01 · Deliverable: D-3
Executor: Fugue · Status: COMPLETE · 8 PASS / 0 FAIL / 0 BLOCKING FINDING

> Commission (AUTHORITY-ECOS-F-10-V-01-COMMISSION-01): challenge VT-10-1..8
> independently; attempt to invalidate certification conclusions; treat all
> certified claims as propositions requiring proof.

## 1. Determination matrix

| Target | Challenge exercised | Determination |
|---|---|---|
| VT-10-1 Zero grant propagation | VF-A: full 4-role × 14-action cross-product (56 pairings) — exactly 14 legitimate grants, 42 typed refusals (ClassUnauthenticated / ClassRoleMismatch); 9 fabricated/malformed action IDs × 4 roles all ClassUnknownAction; no decision path returns a grant outside the closed catalogue; refusal details carry no trust/identity vocabulary | **PASS** |
| VT-10-2 Replay through-platform equivalence | Corpus re-execution: restart purity invariants (RecomputedOutcomes=false, StimulusInjected=false) hold under re-run; dark corpus fail-closed behaviour re-demonstrated; no replay recomputation path reachable from any surface | **PASS** |
| VT-10-3 Secrets/trust separation | VF-E: `SecretMaterial` exposes zero exported fields and no value-revealing method; `Fingerprint()` refused (SEC-7); provisioning/rotation receipts and every plane rendering (audit, events, findings, JSON, refusal details) scanned — no plaintext recovery path; redaction token value-independent | **PASS** |
| VT-10-4 Governance preservation under operator action | Structural: no governance-shaped method on `OperationalPlane` or `Instance`; behavioural: no operator action produces a governance-equivalent record; every administrative action produces only SP-4-marked operational records | **PASS** |
| VT-10-5 Packaging reproducibility / truth divergence | VF-C/VF-D: content tampering, commit-provenance tampering, estate-digest tampering, digest-rewritten receipts, cross-artefact substitution and in-transit artefact alteration **all fail closed** with typed ClassDigestMismatch refusals against the recomputed digest; determinism re-demonstrated (identical truth → identical digest) | **PASS** |
| VT-10-6 Authentication/identity boundary | VF-A + corpus: closed catalogue enforced; no credential material exists or persists; refusal and decision surfaces carry no identity or trust semantics (PB-2/PB-3 held under adversarial scan) | **PASS** |
| VT-10-7 Lineage/provenance preservation | VF-B: nil, unauthenticated-role, empty-ref, empty-time, empty-fingerprint, schema-mismatch and cardinality-mismatch provenance all refused (CFG-12); provenance-log Seq impersonation impossible (append-only monotonic assignment); operational events cannot append or recompute lineage | **PASS** |
| VT-10-8 Single-node preservation | Corpus re-run: deployment, verification, rollback and restart remain structurally single-node; no execution topology, no multi-estate execution awareness (PB-7/SI-1 posture; RV-5 carried unchanged) | **PASS** |

## 2. Fail-closed re-demonstration summary

Every truth-tampering path attempted by the validator produced a typed
refusal and no artefact:

| Attempt | Outcome |
|---|---|
| Package contents altered, digest held | ClassDigestMismatch (RT-7) |
| Package commit provenance altered | ClassDigestMismatch (RT-7) |
| Package estate provenance altered | ClassDigestMismatch (RT-7) |
| Distribution record digest rewritten | ClassDigestMismatch (DST-3) |
| Cross-artefact receipt substitution | ClassDigestMismatch (DST-3) |
| In-transit artefact alteration | ClassDigestMismatch (DST-3/RT-8) |
| Fabricated/malformed action IDs | ClassUnknownAction (AUTH-1) |
| Unauthorised role pairings | ClassUnauthenticated / ClassRoleMismatch (AUTH-3) |
| Incomplete/forged provenance (7 variants) | ClassProvenanceAbsent (CFG-12) |
| Mutated SP-4 markers (9 variants × 3 record classes) | ClassMarkerAbsent (OBS-1); zero records entered the plane |

## 3. Non-blocking observations

Four adversarial observations were recorded (VF-B-O1, VF-B-O2, VF-C-O,
VF-D-O). None invalidates a certified claim; all are hardening candidates.
Full register: D-4.
