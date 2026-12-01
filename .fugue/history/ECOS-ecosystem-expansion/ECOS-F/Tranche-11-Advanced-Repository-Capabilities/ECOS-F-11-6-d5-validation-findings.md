# ECOS-F-11-6-d5-validation-findings.md

Programme: ECOS (ECOS-ecosystem-expansion)
Tranche: ECOS-F:11 — Advanced Repository Capabilities
Work Unit: ECOS-F:11:6 — Repository Capability Independent Validation
Deliverable: D-5 Validation Findings
Governing Authority: AUTHORITY-ECOS-F-11-6-COMMISSION-01
Date: 2026-12-01

## 1. Purpose

This register records all findings produced by the independent validation execution. Findings are classified: BLOCKER (prevents validation acceptance), MATERIAL (requires routing or disposition), INFORMATIONAL (recorded, no action).

## 2. Probe Execution Findings

PF-11-6-1 — The probe harness executed 8 probes (VPC-1..VPC-8) across all three certified provider legs (Filesystem, SQLite, PostgreSQL — live; R-1 precondition satisfied). OUTCOME: 8/8 PASS, 27/27 provider-leg subtests PASS, 0 FAIL, 0 BLOCKER.

PF-11-6-2 — Every falsified admission posture was refused with its typed rule and left the estate byte-identical (INV-11-5): `F11-UPS-COMPETING`, `F11-UPS-BINDING`, `F11-UPS-CLASS`, `F11-DEL-CARRIER`, `F11-DEL-TERMINAL`, `F11-RM-REVISION`, `F11-RM-CLASS`, `F11-IDX-DIVERGENCE`. OUTCOME: PASS — all prohibited behaviours remain fail-closed (M8-11 pattern preserved on the repository plane).

PF-11-6-3 — Retirement is terminal, idempotent-absent (ET-2 on re-retirement), history-preserving (no physical purge; store-surface retrieval intact post-retirement) and disclosed on the read path. OUTCOME: PASS.

PF-11-6-4 — Derived index state fail-closes against primary repository truth on out-of-band mutation; rebuild restores conformance. Store-truth precedence holds. OUTCOME: PASS.

PF-11-6-5 — Full-state enumeration is byte-stable across repeated evaluation; pagination walks cover the population exactly once in canonical order. OUTCOME: PASS.

PF-11-6-6 — Identical scripted capability sequences produce identical canonical estate digests and identical pagination coverage across all three providers. OUTCOME: PASS — INV-11-7 independently confirmed at validation grade.

PF-11-6-7 — Layer reopen against the same filesystem root reproduces digest, current view, retirement disclosure and chain lifecycle state. OUTCOME: PASS. (Filesystem leg only; separate-process restart chain discharged at realisation per AD-11-3-R1 — FL-11-2 posture, correctly not re-executed.)

PF-11-6-8 — Composed capability declarations and posture are factual; the enumeration surface contains exactly the admitted records with no side-channel operational records (FL-11-1 structural-absence posture observed, not merely recorded). OUTCOME: PASS.

## 3. Validation Findings

VF-11-6-A — INFORMATIONAL. Two probe expectations were corrected during execution (VPC-2 current-view expectation; VPC-6 population count). Both corrections were to the harness's own expectations, re-derived from the specification estate; the realised estate was not modified and no probe weakened. No realised-estate finding arises.

VF-11-6-B — INFORMATIONAL. VPC-7 recoverability is exercised on the filesystem leg only, because `fs.Open` is stateless and permits in-process reopen. This is an instrument limitation, not an estate limitation: the per-provider restart chain was discharged by actual execution at realisation (AD-11-3-R1) and no Store-semantics change has occurred since (FL-11-2). Recorded for completeness.

VF-11-6-C — INFORMATIONAL. Registry-mode refusal ordering (class gate before revision gate) was observed during VPC-5. This matches the realised ordering and is immaterial to conformance since both gates precede admission effect and both refusals are atomic. Recorded for the record.

## 4. Routing Disposition

No new BLOCKER or MATERIAL finding was produced. No new routing is required:

F12-RFC-REG-01 (Federated Registry Architecture) — remains IDENTIFIED · DEFERRED · NON-BLOCKING, routed to the F:12 review domain by AD-11-3-R7. This validation records no change to that disposition. Registry Mode ≠ Federated Registry Architecture was confirmed structurally under challenge: no federation, taxonomy, cross-registry discovery or authority-delegation capability exists in the realised estate (VPC-5, VPC-8).

Carried limitations FL-C-1, FL-11-1, FL-11-2, FL-11-3 — remain NON-BLOCKING (materiality assessed in D-4 §4). FL-C-2 is resolved-by-execution pending review acceptance.

## 5. Findings Summary

| Class | Count |
|---|---|
| BLOCKER | 0 |
| MATERIAL | 0 |
| INFORMATIONAL | 3 (VF-11-6-A, VF-11-6-B, VF-11-6-C) |

Validation produced no finding that prevents acceptance of the certified repository-capability estate.
