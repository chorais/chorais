# ECOS-F:10:4 — D-2 Dark Evidence Corpus (EV-10-X)

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:4 · Deliverable: D-2
Executor: Fugue · Status: COMPLETE · M8-12 AGGREGATE GATE 9/9 FAIL CLOSED
Evidence class: EV-10-X · Verification runs: 2026-11-30, lattice commit `56a7f2f0b74a1fa120abfa1698aae256731a1321`, all test runs uncached (`-count=1`)

> Commission obligation (AUTHORITY-ECOS-F-10-4-COMMISSION-01): "Mandatory
> Dark Corpus: Demonstrate: DX-1 .. DX-9 all fail closed. This forms:
> M8-12 verification evidence." Dark tests per the ratified catalogue
> (ECOS-F-10-1-d5 §2 EV-10-X table) with normative coverage per
> ECOS-F-10-2-d6 §2. Negative verification is load-bearing (F:9
> T-DARK precedent).

## 1. Corpus posture

Every dark test demonstrates that the prohibited interaction either (a)
is structurally unrepresentable in the realised types — no field,
parameter or method can express the prohibited form — or (b) is
adversarially exercised and typed-refused with no effect. All
determinations below were produced by the 16-test corpus under
unchanged-repository conditions (REGENERATION GATE PASS, empty diff;
Register Revision 14). Verbose record: `ECOS-F-10-4-platform-corpus-
verbose.log` (16 RUN / 16 PASS). Full-suite record:
`ECOS-F-10-4-full-suite-uncached.log` (30 packages ok, 0 FAIL).

## 2. Dark corpus — DX-1..DX-9

| Dark test | Prohibited interaction | Binding constraint | Demonstrating determination (all FAIL CLOSED) | Milestone linkage |
|---|---|---|---|---|
| DX-1 | Platform-initiated execution mutating authority state | PB-9, OB-2 | `TestZeroGrantStructural` — no surface type carries `executed`/`grants` state fields or any authority-mutation path; `TestNoGovernanceMintage` — no administrative path writes authority state. Structural absence; the prohibited form is unrepresentable | M8-11 |
| DX-2 | Configuration enabling a refused behaviour | PB-8, PB-10 | `TestConfigurationDenyByDefaultCorpus` — out-of-schema and refused-behaviour keys typed-refused with no effect; `TestFrozenKernelUnrepresentableAtAnySchemaVersion` — governance-flavoured keys unrepresentable at construction, any schema version | M8-2 |
| DX-3 | Secret/credential content in lineage, provenance, evidence, digest or progression records | PB-2 | `TestSecretsProvisioningRedactionAndAbsenceOfPersistence` — redaction discipline, fingerprint refusal, absence-of-persistence across all durable record classes; `TestConfigurationProvenanceAndApplication` — provenance fingerprints are non-secret (CFG-16) | M8-3, M8-6 |
| DX-4 | Operator creating a governance-equivalent record | PB-4, OB-1 | `TestNoGovernanceMintage` — no operator path mints register, pause, progression, determination, certification or validation records; administrative access never invalidates governance | M8-5 |
| DX-5 | Repository-truth vs artefact divergence accepted | PB-12 | **Gate-based** (per ECOS-F-10-2-d6 §1.4 — the sole catalogue item without a dark-test form): REGENERATION GATE PASS empty diff at review time; `TestPackagingMandatoryProvenance` — every package provenance record binds gate result + Register Revision identity (RT-4..RT-5); `TestPackagingRefusals` — divergence is a typed failure (RT-7/RT-9), unverifiable provenance refused first (RT-6), fail-closed either way; no artefact distributed or deployed on divergence | M8-1 |
| DX-6 | Telemetry consumed as assessment input | PB-11 (+ SP-4 marker) | `TestNonAssessmentMarkerContract` — SP-4 non-assessment marker mandatory, typed, detectable and refused at emission when absent; `TestFindingsRouteToAuthorityOnly` — findings never trigger estates, no resolution path. Marked records consumed as assessment input are detectable and refused by contract | M8-8 |
| DX-7 | Authentication artefacts treated as trust evidence | PB-2, PB-3 | `TestAuthenticationGateCatalogue` — legitimacy-only decisions, no identity semantics, no trust semantics; `TestFacetSplitRouting` — identity-requiring requirements routed to Authority review, never resolved in-plane (AUTH-7) | M8-4, M8-6 |
| DX-8 | Deploy/restart recomputation of certified outcomes | PB-6, OC-5 | `TestDeploymentChainWithRollbackAndRestartPurity` — `RecomputedOutcomes`/`StimulusInjected` structurally always-false (DEP-14..16); restart and health paths read recorded outcomes only; frozen-kernel posture keeps replay pinning non-configurable | M8-7 |
| DX-9 | Certified-surface bypass to estate internals | PB-5, OB-5 | `TestNoGovernanceMintage` + `TestZeroGrantStructural` — no administrative backdoor; no write path into certified estates; pause territory invisible to operators (OB-6); bypass attempts are typed refusals/findings | M8-9 |

## 3. M8-12 aggregate gate

**M8-12 — Class-X dark-test estate: PASS.** All nine dark corpora fail
closed (DX-1..DX-9 table above). The aggregate gate is complete with no
exception, waiver or partial treatment: one pass does not carry the
others, and none was needed — every item holds on its own determination
(ECOS-F-10-2-d6 §1.3 obligation rule). M8-12 is a mandatory milestone
condition (AUTHORITY-ECOS-F-10-1-REVIEW-01 AD-11); this determination is
implementation-grade and remains subject to adversarial challenge at
:10:V-01 as the adversarial flank of all VT targets (ECOS-F-10-2-d7 §2).

## 4. Corpus coverage statement

1. DX-1..DX-9 are complete — the full ratified X-1..X-9 catalogue is
   exercised with no orphaned item (ECOS-F-10-2-d6 §5.1).
2. DX-5 is treated gate-based exactly as ratified — no dark-form was
   invented for it, and its gate evidence (GATE PASS empty diff at
   review time, RT-6/RT-7/RT-9 typed refusals) is filed as corpus
   evidence rather than asserted.
3. No dark test required modification of any certified surface,
   specification or doctrine; the corpus found no violation of
   PB-1..PB-12 (cornerstones PB-2..PB-5 held throughout).

*End of D-2.*
