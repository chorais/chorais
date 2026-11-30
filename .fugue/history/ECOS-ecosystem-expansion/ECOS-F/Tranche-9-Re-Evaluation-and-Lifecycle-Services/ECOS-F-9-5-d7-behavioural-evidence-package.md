# ECOS-F:9:5 — D-7: Behavioural Evidence Package

> Work unit: ECOS-F:9:5 — Lifecycle Machinery and Integration
> Realisation. Commission: AUTHORITY-ECOS-F-9-5-COMMISSION-01
> (EFFECTUAL UPON ISSUE, received verbatim 2026-11-27, filed
> unmodified in this directory). Deliverable D-7. Executor: Fugue
> agent · 2026-11-27. EVIDENCE PACKAGE grade — PROPOSED, suitable for
> later certification consumption (:9:6); independent validation
> evidence (EV-9-V) remains :9:V-01 scope.

## 1. Evidence classes produced

Implements the evidence architecture adopted by
AUTHORITY-ECOS-F-9-3-REVIEW-01 (AD-8): **EV-9-B, EV-9-X, EV-9-C**
classes for realised lifecycle behaviour (`evidence.go`). Seven items
in the demonstration package (CLI: `EVIDENCE: 7 items`):

| Item | Class | Builder | Content |
|---|---|---|---|
| EV-9-B-4 | Behavioural | `LifecycleProgressionEvidenceEV9B4` | The 7-record closed review chain + progression audit (complete, monotonic, five canonical stages). |
| EV-9-B-5 | Behavioural | `UnderstandingIntegrationEvidenceEV9B5` | Pinned RI-1/RI-4 request construction from accepted Understanding artefacts. |
| EV-9-X-1 | Boundary | `BoundaryPreservationEvidenceEV9X1` | Refusal counts + typed refusal codes (DEF-SA-9-3-TRUST etc.) — boundary enforcement demonstrated, not asserted. |
| EV-9-X-2 | Boundary | `ZeroGrantMachineryEvidenceEV9X2` | Zero-grant posture across machinery records (routing data-only, `grants:false executes:false executed:false`). |
| EV-9-X-3 | Boundary | `MonotonicProgressionEvidenceEV9X3` | Non-decreasing monotonicity of states and sequences along the audited chain. |
| EV-9-C-2 | Certification | `MachineryTrustSeparationEvidenceEV9C2` | Trust-refusal counters with enumeration counts captured **before/after** (reeval 0→0, lifecycle 0→0 at the trust-refusal point) — nothing persisted at the engine. |
| EV-9-C-3 | Certification | `AuditChainEvidenceEV9C3` | Leaf-anchored audit chain reconstruction from the estate alone. |

## 2. Conditional builder execution (design guidance honoured)

All builders are **conditional** — an evidence item is produced only
when its governing condition holds (e.g. EV-9-C-2 emits only when
refusal actually occurred and counters are consistent);
`TestEvidenceBuildersAreConditional` proves no builder fabricates
evidence from an empty or inconsistent substrate. This honours
FCQR-8-08 (conditional builder execution) **as design guidance only**
— ownership of FCQR-8-04, FCQR-8-06 and FCQR-8-08 is unchanged (all
remain filed under `future/fcqr`; no ownership transfer occurred).

## 3. Digest-absence posture (carried from VL-10)

Where evidence digest verification would be asserted, the package
carries the narrowed digest-claim posture inherited from the F:8
validation outcome (VL-10 / FCQR-8-02): digest **presence** is
demonstrated (ComputeDigest over admitted records; CLI replay
`carried == recomputed, match=true` for digest `89362f070e4c0936…`);
digest **verification depth** remains a future certification-assurance
question owned by FCQR-8-02. EV-9-C-2 notes the partial assurance
grade honestly.

## 4. What the package does not contain

- **EV-9-V** (validation evidence) — not produced; :9:V-01 scope.
- No certification claims — packaging for :9:6 only.
- No pause-state evidence — the thirteen standing pauses remain
  UNLIFTED and no evidence item touches pause state.

## 5. Findings

**F-9-5-D7-1 — Evidence is derived, not declared.** Every item is
computed from the persisted estate (records, counters, audits) at
build/run time under conditional guards. The certification consumer
(:9:6) can regenerate the entire package from the repository — the
CLI demonstration does exactly this, byte-reproducibly.

*End of D-7.*
