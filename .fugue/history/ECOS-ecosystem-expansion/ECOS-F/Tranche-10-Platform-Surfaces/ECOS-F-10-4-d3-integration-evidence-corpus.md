# ECOS-F:10:4 — D-3 Integration Evidence Corpus (EV-10-I)

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:4 · Deliverable: D-3
Executor: Fugue · Status: COMPLETE · I-1..I-5 DEMONSTRATED
Evidence class: EV-10-I · Verification runs: 2026-11-30, lattice commit `56a7f2f0b74a1fa120abfa1698aae256731a1321`, all test runs uncached (`-count=1`)

> Commission obligation (AUTHORITY-ECOS-F-10-4-COMMISSION-01):
> "Integration Obligations: Demonstrate: I-1 .. I-5 including: Package →
> Distribute → Deploy → Configure → Operate; Replay equivalence; Finding
> routing; Audit provenance; Estate consumption." Chains per the
> ratified evidence architecture (ECOS-F-10-1-d5 §2 EV-10-I table).

## 1. Corpus posture

Integration evidence demonstrates cross-surface chains against the
realised estate under unchanged-repository conditions (REGENERATION
GATE PASS, empty diff; Register Revision 14). I-1 was demonstrated by a
transient verification harness (`TestF104ContinuousPlatformChain`)
written for this work unit, executed once against the committed estate,
and deleted after execution — the harness introduced no implementation
or specification change (one harness-local fixture adjustment was
required: seam directories `var/lattice/store` and `var/lattice/registry`
are created before `VerifyDeployment`, matching the :10:3 chain-test
fixture posture; this was a fixture requirement, not an implementation
defect). The harness execution record is preserved at
`tests/results/ECOS/ECOS-F/Tranche-10-Platform-Surfaces/ECOS-F-10-4-integration-chain-harness.log`
(`TestF104ContinuousPlatformChain` PASS); the tree was verified clean at
`56a7f2f` before the REGENERATION GATE run. Corpus-maintained chains
(I-2..I-5) are carried by the 16-test corpus
(`ECOS-F-10-4-platform-corpus-verbose.log`).

## 2. Integration chains — I-1..I-5

| Chain | Demonstrates | Demonstrating evidence | Milestone linkage | Result |
|---|---|---|---|---|
| I-1 Full chain: package → distribute → deploy → configure → operate → replay digest match | Pinned replay (REQ-9-08) survives the entire platform path unchanged — digest invariance spine across the continuous chain; SP-4 marker sweep across all operational records produced on the chain; zero findings raised | Transient harness `TestF104ContinuousPlatformChain` PASS (build → verify → distribute → receive → deploy → verify → configure/apply → operate/restart); corroborated in-corpus by `TestDeploymentChainWithRollbackAndRestartPurity` and `TestPackagingDeterminism` | M8-7 | **DEMONSTRATED** |
| I-2 Gate-through-distribution chain | REGENERATION GATE integrity from build origin to deployment receipt: provenance records bind gate result + Register Revision identity at packaging; receipts verify integrity and refuse divergence in both directions | `TestPackagingDeterminism`; `TestPackagingMandatoryProvenance` (gate + revision 14 bound from the real registry seam); `TestDistributionReceiptVerification` (fail-closed both directions, DST-1..4, RT-8) | M8-1 | **DEMONSTRATED** |
| I-3 Finding-routing chain | Operator condition → finding record → Authority route; no operational act on findings; no resolution path; findings never trigger estates | `TestFindingsRouteToAuthorityOnly` (OPS-4/OPS-14/OPS-15, OB-4) | M8-5 | **DEMONSTRATED** |
| I-4 Audit-provenance chain | Every administrative action across the full A-1..A-14 catalogue traceable through full-decision audit (OC-7) and configuration provenance records (append-only, non-secret fingerprints) | `TestAuthenticationGateCatalogue` (all 14 actions, all three roles); `TestConfigurationProvenanceAndApplication` (provenance-required application, append-only chain) | M8-2, M8-5 | **DEMONSTRATED** |
| I-5 Estate-consumption chain | The three certified estates (`ecos/understanding`, `ecos/reeval`, `ecos/lifecycle`) operated through platform surfaces with zero capability-semantics delta (PB-1): surfaces consume validated capabilities without redefining them | I-1 continuous chain operated all three estates through deployment/configuration/operation with capability-state rewrite absent (rollback leg) and replay digests unchanged; `TestFacetSplitRouting` (capability-requiring facets routed, not synthesised); `TestNoGovernanceMintage`/`TestZeroGrantStructural` (no capability-plane mutation paths) | M8-5..M8-9 | **DEMONSTRATED** |

## 3. Corpus coverage statement

1. I-1..I-5 are complete; both M8 anchors required by the ratified
   architecture (I-1 for M8-7, I-2 for M8-1) are demonstrated, meeting
   CR-G3.
2. I-1's replay-equivalence ground is the digest-invariance spine: the
   pinned replay digest computed at package build matches at every
   downstream stage (receipt verification, deployment verification,
   post-configure operation, restart). No stage recomputed a certified
   outcome (DX-8 holds on the same evidence).
3. I-4 covers the full A-1..A-14 catalogue rather than a sample,
   exceeding the recommended minimum and satisfying CR-G7's
   audit-provenance recommended item in full.
4. I-5 was demonstrated through the continuous chain rather than
   per-estate aggregation; the recommended per-estate split
   (ECOS-F-10-1-d5 §4) is noted as satisfied-in-substance by the chain
   operating each estate's surface path with zero capability-semantics
   delta — no further assembly work is required for :10:V-01.
5. DX-5 treatment note: the repository-truth item is gate-based (not
   dark-form) per the ratified coverage rule; its chain evidence is I-2,
   and the gate itself passed empty-diff at review time.

*End of D-3.*
