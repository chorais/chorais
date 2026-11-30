# ECOS-F:10:4 — D-6 M-8 Verification Matrix

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:4 · Deliverable: D-6
Executor: Fugue · Status: COMPLETE · M8-1..M8-9, M8-11, M8-12 VERIFIED (implementation-grade); M8-10 NOT VALIDATED (readiness-only)
Verification runs: 2026-11-30, lattice commit `56a7f2f0b74a1fa120abfa1698aae256731a1321`, all test runs uncached (`-count=1`)

> Commission obligation (AUTHORITY-ECOS-F-10-4-COMMISSION-01): "Establish
> the complete behavioural and evidential basis for: M8-1 .. M8-12 using
> the realised platform estate." Matrix per the normative producers table
> (ECOS-F-10-2-d6 §4) and the four-plane certification mapping
> (ECOS-F-10-2-d7 §2).

## 1. Matrix

| Condition | Required evidence | Verification rule | :10:4 determination | Evidence |
|---|---|---|---|---|
| M8-1 package exists, reproducible, distributable, gate-passing | G-1; I-2; RT-1..RT-9 | Gate empty-diff + reproducibility run must both hold | **VERIFIED** (implementation-grade) | Gate PASS empty diff (`ECOS-F-10-4-regeneration-gate.log`); `TestPackagingDeterminism` (digest identical across independent builds); `TestPackagingMandatoryProvenance` + `TestPackagingRefusals` (RT posture); I-2 receipt chain |
| M8-2 configuration formalised, validated, deny-by-default, provenance-recorded | G-2; O-2; I-4 | Accept/refuse corpus + provenance chain | **VERIFIED** (implementation-grade) | `TestConfigurationAcceptsValidDocumentAndMaterialisesDefaults`; `TestConfigurationDenyByDefaultCorpus`; `TestConfigurationProvenanceAndApplication`; `TestFrozenKernelUnrepresentableAtAnySchemaVersion`; I-4 audit-provenance chain |
| M8-3 secrets defined and validated, absence-of-persistence evidenced | G-5; O-3 | Absence corpus across all durable record classes | **VERIFIED** (implementation-grade) | `TestSecretsProvisioningRedactionAndAbsenceOfPersistence` (redaction, fingerprint refusal, ephemeral material, absence across all durable classes) |
| M8-4 authentication boundaries validated (operator-legitimacy only) | G-4; DX-7 | Role corpus + trust-separation dark test | **VERIFIED** (implementation-grade) | `TestAuthenticationGateCatalogue` (full A-1..A-14, all three roles); DX-7 fail-closed (`TestFacetSplitRouting`; legitimacy-only posture) |
| M8-5 operational controls preserve governance doctrine | DX-4; I-3 | Governance-mintage dark test + finding-routing chain | **VERIFIED** (implementation-grade) | DX-4 fail closed (`TestNoGovernanceMintage`); I-3 demonstrated (`TestFindingsRouteToAuthorityOnly`); PB-4/OB-1 held |
| M8-6 operational controls preserve trust doctrine | O-3; DX-3; DX-7 | Trust-use-time posture unchanged across all operator paths | **VERIFIED** (implementation-grade) | O-3 absence corpus; DX-3 and DX-7 fail closed; secrets never create trust (PB-2); authentication ≠ identity (PB-3) |
| M8-7 operational controls preserve replay doctrine — pinned replay survives packaging → distribution → deployment → restart | I-1; G-6; DX-8 | Through-platform replay digest match (REQ-9-08 unchanged) | **VERIFIED** (implementation-grade) | I-1 digest-invariance spine across the continuous chain (harness PASS); G-6 restart purity; DX-8 recomputation structurally always-false |
| M8-8 operational controls preserve AppendOnlyLineage and provenance | DX-6; O-4; OPS-10..12 | No operational event touches capability lineage | **VERIFIED** (implementation-grade) | DX-6 fail closed (SP-4 marker contract); O-4 marked event records; lineage non-interaction (OPS-10..12); rollback without capability-state rewrite |
| M8-9 deployment without certified-surface bypass | G-3; DX-9 | Every surface need satisfied within the certified estate or routed as a finding | **VERIFIED** (implementation-grade) | G-3 deploy/verify/rollback chain; DX-9 fail closed (no backdoor, pause territory invisible, OB-6); deployment of verified packages only |
| M8-10 independent validation confirms operational readiness | :10:V-01 | Validation-gated | **NOT VALIDATED — readiness only** | This work unit records readiness posture; M-8 remains UNACHIEVED until :10:V-01 succeeds (F:9 AD-6/AD-8 precedent; ECOS-F-10-2-d7 CR-G8) |
| M8-11 zero grant propagation (mandatory) | DX-1; VT-10-1 | Aggregate over every surface path; no exceptions | **VERIFIED** (implementation-grade) | DX-1 fail closed (structural absence); VT-10-1 PASS; aggregate holds over all surfaces — configuration, packaging, distribution, deployment, authentication, secrets, operations, observability |
| M8-12 Class-X dark-test estate passes (mandatory) | DX-1..DX-9 | Aggregate gate: all nine fail closed or M-8 cannot be claimed | **VERIFIED** (implementation-grade) — 9/9 fail closed | D-2 dark corpus complete; no exception, waiver or partial treatment |

## 2. Determination summary

1. **M8-1..M8-9, M8-11, M8-12: VERIFIED at implementation grade.** All
   required evidence per the normative producers table exists and holds.
2. **M8-10: NOT VALIDATED.** Readiness-only record; the Implemented ≠
   Validated gate is preserved — only :10:V-01 can convert the estate's
   implementation-grade claims into validated claims and achieve M-8.
3. **Mandatory conditions hold:** M8-11 (zero grant propagation,
   aggregate over every surface path) and M8-12 (9/9 dark corpora fail
   closed) are both satisfied without exception, as required by
   AUTHORITY-ECOS-F-10-1-REVIEW-01 AD-11.
4. Every condition traces to its named producing surfaces and evidence
   classes with no orphan conditions (ECOS-F-10-2-d6 §1.2; full
   certification mapping in ECOS-F-10-2-d7 §2).

*End of D-6.*
