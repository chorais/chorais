# ECOS-F:10:4 — D-1 Golden Evidence Corpus (EV-10-B)

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:4 · Deliverable: D-1
Executor: Fugue · Status: COMPLETE
Evidence class: EV-10-B · Verification runs: 2026-11-30, lattice commit `56a7f2f0b74a1fa120abfa1698aae256731a1321`, all test runs uncached (`-count=1`)

> Commission obligation (AUTHORITY-ECOS-F-10-4-COMMISSION-01): "Produce
> evidence for: G-1 .. G-7 including: Packaging reproducibility,
> Configuration validation, Deploy / verify / rollback, Authentication
> gate corpus, Secrets discipline, Restart purity, Operational
> visibility." Corpus per the ratified evidence architecture
> (ECOS-F-10-1-d5 §2 EV-10-B table).

## 1. Corpus posture

Golden evidence is the positive-demonstration estate: each corpus entry
demonstrates that a realised surface behaves as specified under its
ratified verification obligation (ECOS-F-10-2-d6 §4). All demonstrations
were produced by the 16-test behavioural corpus in
`lattice/internal/platform/platform_test.go` under unchanged-repository
conditions on the committed estate (REGENERATION GATE PASS, empty diff;
Register Revision 14). Full-suite run: `go build ./...` PASS, `go vet
./...` PASS, uncached `go test ./...` PASS — 30 packages ok, 0 FAIL
(log: `tests/results/ECOS/ECOS-F/Tranche-10-Platform-Surfaces/ECOS-F-10-4-full-suite-uncached.log`). Verbose corpus run: 16 RUN / 16 PASS
(log: `ECOS-F-10-4-platform-corpus-verbose.log`). Evidence-boundary
separation (PB-11) is preserved: these corpora are certification-estate
members, not operational-plane records.

## 2. Golden corpus — G-1..G-7

| Corpus | Demonstrates | Demonstrating tests (all PASS) | Milestone linkage | Result |
|---|---|---|---|---|
| G-1 Packaging reproducibility run | Package build reproduces repository truth; REGENERATION GATE empty-diff recorded; digest identical across independent builds of identical truth | `TestPackagingDeterminism`; `TestPackagingMandatoryProvenance`; REGENERATION GATE run (`ECOS-F-10-4-regeneration-gate.log`: "REGENERATION GATE: PASS (empty diff)") | M8-1 | **DEMONSTRATED** |
| G-2 Configuration validation corpus | Schema-accepted values function and materialise declared defaults; out-of-schema values typed-refused (deny-by-default, CFG-13); frozen-kernel/secret/identity keys unrepresentable at any schema version | `TestConfigurationAcceptsValidDocumentAndMaterialisesDefaults`; `TestConfigurationDenyByDefaultCorpus`; `TestFrozenKernelUnrepresentableAtAnySchemaVersion` | M8-2 | **DEMONSTRATED** |
| G-3 Deploy / verify / roll-back demonstration | Deployment acts only on verified packages (DEP-2); read-only verification with seam responsiveness (DEP-7..9); provenance-verified rollback without capability-state rewrite (DEP-10..13); single-node posture throughout (SI-1, PB-7) | `TestDeploymentChainWithRollbackAndRestartPurity` | M8-1, M8-9 | **DEMONSTRATED** |
| G-4 Authentication gate corpus | Closed A-1..A-14 gate across all three operator roles (OP-DEPLOY, OP-CONFIG, OP-OPS): legitimacy accepted, unauthorised actions typed-refused, no capability-plane effect, full-decision audit (AUTH-2/AUTH-9) | `TestAuthenticationGateCatalogue` (complete A-1..A-14 catalogue — satisfies the D-5 §4 recommended per-role coverage) | M8-4 | **DEMONSTRATED** |
| G-5 Secrets provisioning discipline | Provisioning reaches the operational plane only; redaction discipline; access-only rotation; fingerprint refusal; absence of persistence across all durable record classes (SEC-1..SEC-9) | `TestSecretsProvisioningRedactionAndAbsenceOfPersistence` | M8-3 | **DEMONSTRATED** |
| G-6 Restart purity demonstration | Restart reads recorded outcomes only; no recomputation of certified outcomes; `RecomputedOutcomes`/`StimulusInjected` structurally always-false (OC-5, DEP-14..16); restart never a stimulus source (RI-5 posture preserved) | `TestDeploymentChainWithRollbackAndRestartPurity` (restart-purity leg); `TestNoGovernanceMintage` | M8-7 (OC-5) | **DEMONSTRATED** |
| G-7 Operational-event visibility | PS-7/PS-8 records produced with the mandatory, typed, detectable SP-4 non-assessment marker; marker refused at emission when absent (OBS-1..3); event records remain operational-plane artefacts (PB-11) | `TestNonAssessmentMarkerContract`; `TestFindingsRouteToAuthorityOnly` | M8-2, M8-8 | **DEMONSTRATED** |

## 3. Corpus coverage statement

1. G-1..G-7 are complete — one golden corpus per surface family as
   required by the ratified evidence architecture (CR-G1 posture).
2. Every golden corpus exercises the same realising code that carries
   the dark estate (D-2): no golden pass exists without its adversarial
   complement (verification-first discipline, ECOS-F-10-2-d6 §1).
3. No golden demonstration required modification of any certified
   surface, specification or doctrine (PB-1..PB-12 preserved;
   verification-only commission observed).
4. G-4 exceeds the recommended minimum: the full A-1..A-14 catalogue
   across all three roles is exercised, not one representative role
   (CR-G7 recommended item satisfied).

## 4. Evidence inventory

- `tests/results/ECOS/ECOS-F/Tranche-10-Platform-Surfaces/ECOS-F-10-4-platform-corpus-verbose.log` — 16 RUN / 16 PASS verbose record of the corpus producing G-1..G-7.
- `tests/results/ECOS/ECOS-F/Tranche-10-Platform-Surfaces/ECOS-F-10-4-full-suite-uncached.log` — uncached full-suite record (30 packages ok, 0 FAIL).
- `tests/results/ECOS/ECOS-F/Tranche-10-Platform-Surfaces/ECOS-F-10-4-regeneration-gate.log` — REGENERATION GATE PASS (empty diff), SP-3 posture for every corpus assertion (PB-12).

*End of D-1.*
