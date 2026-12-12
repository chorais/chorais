# OSSD-RA-D1 — Reanalysis Scope, Method and Findings Review

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis (Authority Position: OSSD-01 Reanalysis Request, Cross-Runtime Integration, Trust Entry Points and Service Boundary Reconsideration, with binding Addendum: Dual-Layer Runtime Exposure, Cross-Runtime Integration and Deferred Trust Hardening) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Scope of record

The Authority requested a supplemental reanalysis of OSSD-01 answering:

```text
Is there a viable architecture in which ECOS-F establishes stable service
contracts, transport boundaries and trust entry points now, while WS-S later
provides the concrete trust implementation operating behind those boundaries?
```

with Chorais↔Lattice cross-runtime integration treated as a **primary architectural concern**, not grouped with generic future external consumers.

Binding reanalysis inputs:

```text
CRI-1 .. CRI-6      Cross-runtime interface assessment questions
Q-1 .. Q-6          Additional investigation questions
RM-F                Dual-Layer Runtime Exposure model (new)
Doorway Principle   Doors (contracts/transport/hooks) vs Locks (enforcement)
Risk A / Risk B     Premature-exposure risk vs retrofit risk
OSSD-RA-1 .. RA-5   Required determinations
Outcome A .. D      Authorised outcome space
```

Explicit non-request honoured: no trust bypass, no governance bypass, no authentication/authorisation bypass, no AG-4 removal. WS-S trust ownership is not in dispute.

## 2. What the Authority does not dispute (and this reanalysis does not reopen)

```text
OSSD-D4  P3/P5 classifications
OSSD-D5  Trust dependency analysis (no networked surface better than TR-3)
OSSD-D8  Governance/trust interaction
OSSD-D10 Realisation strategy phasing
AG-4     P5 gate until Trust Fabric posture exists
```

The Authority's question is narrower and sharper: whether `"no service interfaces until WS-S"` is the only viable interpretation of the trust findings, given that the programme has ratified a dual-runtime future.

## 3. Method

Read-only re-examination of OSSD-01 conclusions against:

1. The **ratified dual-runtime doctrine** (AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01, 2026-12-11): ECOS-F Knowledge Runtime (Lattice) · ECOS-G Content Providers (Chorais) · ECOS-H Data & Flow (Chorais) · ECOS-I Cross-System Trust Expansion (Chorais + completed ECOS-F trust outputs) · ECOS-J Plugin Formalisation. Doctrine of record: *"ECOS-F completes the trust model. ECOS-I consumes and extends the trust model."*
2. **Verified runtime facts** in the Lattice codebase (SDK language surface, FFI absence, exchange-plane realisation, network-listener absence).
3. The Doorway Principle and the CRI/Q question batteries.
4. Consistent re-scoring where the addendum requires matrix work (RM-F, DM-1..18).

Zero runtime changes made. Zero deliverable bodies of OSSD-01 modified.

## 4. Material finding 1 — the in-process-consumer assumption

The reanalysis confirms the Authority's observation at the strongest available evidentiary strength: OSSD-01 contained an assumption that does not survive the dual-runtime context.

```text
OSSD-D3-B of record:
  "Chorais integration is served by SDK embedding (RM-B), not by services
   — no P5 contract is required for Chorais onboarding."

Verified reality:
  sdk/ is a pure Go library. The Lattice repository contains zero cgo:
  no `import "C"` and no `//export` directive exists anywhere in the
  codebase. No Python SDK, binding, or FFI surface exists or is authorised.

  A Python runtime cannot embed a Go library.
```

Therefore the D3 claim is architecturally unsound as stated: the Go SDK is embeddable only by **Go** consumers. Chorais — the ratified primary future consumer (ECOS-G/H/I) — can consume Lattice today only through process-external channels. The DM-17 score for RM-B (`SF — embed the runtime`) was scored from a Go-consumer perspective and is corrected in OSSD-RA-D2 for the cross-language reality.

This does not by itself overturn any P3/P5 boundary determination — the exchange plane already provides a sanctioned cross-runtime channel (OSSD-RA-D2) — but it converts the Authority's hypothesis ("evaluated through the lens of Current Runtime Consumers") into a verified finding.

## 5. Material finding 2 — disclosed arithmetic defect in OSSD-D11 §2

During consistent-method verification for the RM-F assessment (OSSD-RA-D3), the stated decision-matrix totals in OSSD-D11 §2 were re-derived and do **not** reproduce from the published cells under the published scale (SF=+2, F=+1, N=0, U=−1, SU=−2):

| Model | Published total | Recomputed total | Delta |
|---|---|---|---|
| RM-A | +27 | **+23** | −4 |
| RM-B | +28 | +28 | ✓ |
| RM-C | −16 | **−10** | +6 |
| RM-D | +29 | **+24** | −5 |
| RM-E | +20 | **+15** | −5 |

Corrected ranking: **RM-D +24 · RM-B +28 → RM-B now numerically leads; RM-A +23 · RM-E +15 · RM-C −10.**

Disclosed consequences, stated plainly:

- RM-B (+28) exceeds RM-D (+24) on corrected arithmetic. RM-B was previously reported second by one point; it now leads by four.
- **No qualitative determination changes.** RM-B remains insufficient alone (fails DM-9 operator usability: operators do not embed; and its DM-17 SF basis is the assumption corrected in §4). RM-C remains the only negative-scoring model and remains rejected. The recommendation remains RM-D as primary posture with RM-B and RM-A as its realised legs — the recommendation now rests on the qualitative insufficiency arguments and matrix structure rather than on the erroneous point totals.
- This is an executor arithmetic defect in OSSD-D11 §2, disclosed here per evidence discipline. Per precedent (fixture-validity and methodology corrections in TIT-13, CF-PFR-2, RR-01), the correction is **disclosed and Authority-directed, not self-executed**: no OSSD-01 body was modified. The Authority may direct a totals-line correction at disposition.

## 6. What survives reanalysis unchanged

```text
OSSD-D4   P3/P5 membership — unchanged by this reanalysis (see D6, RA-Outcome D)
OSSD-D5   Trust dependency findings — confirmed; the TR-3 set ≡ AG-4 gate holds
OSSD-D7   NR-1 required and sufficient for Tranche 17 — confirmed
OSSD-D8   Governance/trust interaction — confirmed and strengthened (D5)
OSSD-D10  Phased RM-D strategy — confirmed in structure, refined in basis (D3)
AG-4      Preserved without exception (D4, D5, D6)
```

## 7. Deliverable set of this reanalysis

```text
OSSD-RA-D1  Reanalysis Scope, Method and Findings Review        (this document)
OSSD-RA-D2  Cross-Runtime Integration Analysis (primary concern)
OSSD-RA-D3  RM-F Dual-Layer Runtime Exposure Assessment
OSSD-RA-D4  Doorway Analysis (Doors vs Locks; Q-1..Q-6; CRI-1..CRI-6)
OSSD-RA-D5  Trust Interface Assessment (hooks, stub taxonomy, SP-5)
OSSD-RA-D6  Retrofit Risk and Required Determinations (OSSD-RA-1..5)
```

## 8. Traceability

```text
Finding:      The in-process-consumer assumption (OSSD-D3-B) is verified unsound;
              a disclosed arithmetic defect exists in OSSD-D11 §2; the ratified
              dual-runtime doctrine makes cross-runtime integration first-order.
Evidence:     Zero cgo repo-wide (Lattice); sdk/ pure Go; RATIFICATION-01 tranche
              map; recomputed DM totals from published cells.
Determination: The reanalysis proceeds on corrected facts. OSSD-01's trust and
              boundary findings stand; its consumer-basis findings are corrected.
Implication:  The Authority's requested viability question (D4) is answered on
              verified ground, and the cross-runtime channel question (D2) has a
              realised, sanctioned answer that OSSD-01 underweighted.
```
