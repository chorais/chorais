# ECOS-F-11-6-d1-validation-plan.md

Programme: ECOS (ECOS-ecosystem-expansion)
Tranche: ECOS-F:11 — Advanced Repository Capabilities
Work Unit: ECOS-F:11:6 — Repository Capability Independent Validation
Deliverable: D-1 Validation Plan
Governing Authority: AUTHORITY-ECOS-F-11-6-COMMISSION-01
Date: 2026-12-01

## 1. Purpose

This plan governs the independent validation of the certified F:11 repository-capability estate. Validation is executed under AD-11-6-1..AD-11-6-3 and is limited to:

Fitness-for-purpose assessment
Milestone-model assessment
Independent challenge
Validation determination preparation

No specification, implementation, verification or certification decision is re-opened. No milestone achievement is determined; achievement remains reserved to the review authority.

## 2. Independence Posture

Commission §6 requires active challenge, not confirmation. The validation estate therefore:

Consumes accepted findings as propositions requiring proof, not as evidence (RF-V-1 discipline inherited from AUTHORITY-ECOS-F-10-V-01-REVIEW-01).

Re-derives expected behaviour from the ratified specification estate (OC-0..OC-4, UPS/DEL/IDX/PAG/RM/GE families, CB-1..CB-7, INV-11-1..INV-11-10) rather than from golden-corpus conclusions.

Executes an independent adversarial probe harness against the realised estate directly.

Follows the ratified F:10:V-01 precedent (RF-10, AUTHORITY-ECOS-F-10-4-REVIEW-01): a transient verification harness executed, recorded, and removed without modifying the realised estate.

Validation was executed against the certified estate at:

Lattice Commit: 56e0536
Register Revision: 14
Working Tree: Clean
Provider Legs: Filesystem, SQLite, PostgreSQL (live; R-1 precondition satisfied)

## 3. Independent Challenge Instrument — Probe Harness VPC-1..VPC-8

A transient probe harness (`validation_probe_test.go`, package `repository`) was authored, executed, recorded and removed. It reuses no verification-era assertions; every expectation is restated from the specification estate. Probe-to-validation-question mapping:

| Probe | Challenge | Validation Questions |
|---|---|---|
| VPC-1 | Supersession falsification: competing, unbound, cross-class and retirement-carrier update postures; typed refusals; estate atomicity; single-current invariant | VQ-11-1, VQ-11-5 |
| VPC-2 | Retirement terminality: chain-tip supersession refused; history retention at store surface; ET-2 idempotent-absent re-retirement; retired-target disclosure | VQ-11-3 |
| VPC-3 | Index divergence: out-of-band store mutation bypassing admission; stale index fail-closed (IDX-2); store-truth precedence; rebuild conformance | VQ-11-2 |
| VPC-4 | Determinism and explainability: byte-stable repeated full-state enumeration; pagination walk exact single coverage in canonical order | VQ-11-4 |
| VPC-5 | Governability: RM-3 construction refusal; RM-1 revision gate; RM-2 class gate; atomicity; posture disclosure; conforming admission remains possible | VQ-11-5 |
| VPC-6 | Provider equivalence: identical scripted capability sequence across all provider legs; identical canonical estate digest; identical pagination coverage | VQ-11-6 |
| VPC-7 | Recoverability: layer reopen against the same filesystem root reproduces digest, current view, retirement disclosure and chain lifecycle state | VQ-11-3 |
| VPC-8 | Declaration honesty and structural absence: composed capability and posture disclosure; enumeration contains exactly the admitted records — no side-channel records | VQ-11-8 |

Execution command: `go test ./internal/repository/ -run TestValidationProbe -count=1 -v`.

Harness disposal: deleted immediately after execution; `git status --short` verified empty at commit 56e0536.

## 4. Scope of Assessment

Validation considers:

Repository Operations — Update, Delete, Enumeration, Indexing, Pagination, Registry Mode.

Repository Truth — store-truth precedence, fail-closed divergence, canonical ordering.

Restart Obligations — RC-11-1..RC-11-3 posture (discharge by recorded reference, FL-11-2; not re-executed — re-trigger unmet).

Provider Equivalence — Filesystem, SQLite, PostgreSQL.

Certification Evidence — EV-11-B/X/I/O consumed as claims under challenge.

Governance Constraints — CR-5, CR-8, SI-1, PB-2..PB-5, thirteen standing pauses, Register Revision 14.

## 5. Assessment Instruments

VQ-11-1..VQ-11-8 (commission §7) — each answered in D-2 and D-3.

M11-1..M11-12 independent assessment — D-4.

VCV-11-A..VCV-11-H checklist dispositions — D-6.

Findings register — D-5.

## 6. Exclusions

No specification amendment. No implementation amendment. No verification re-execution. No certification amendment. No restart-chain re-execution (FL-11-2). No standing-pause lift. No F:12 authority exercised. No M-11 achievement determination.

## 7. Success Criteria

Validation is complete when:

VQ-11-1..VQ-11-8 are dispositioned.
M11-1..M11-12 are independently assessed.
Probe outcomes are recorded.
A milestone-achievement recommendation is produced.
The estate is review-ready for AUTHORITY-ECOS-F-11-6-REVIEW-01.
