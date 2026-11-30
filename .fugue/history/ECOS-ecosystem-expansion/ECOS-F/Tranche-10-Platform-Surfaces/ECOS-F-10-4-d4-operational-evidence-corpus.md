# ECOS-F:10:4 — D-4 Operational Evidence Corpus (EV-10-O)

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:4 · Deliverable: D-4
Executor: Fugue · Status: COMPLETE · O-1..O-4 DEMONSTRATED
Evidence class: EV-10-O · Verification runs: 2026-11-30, lattice commit `56a7f2f0b74a1fa120abfa1698aae256731a1321`, all test runs uncached (`-count=1`)

> Commission obligation (AUTHORITY-ECOS-F-10-4-COMMISSION-01, via the
> ratified evidence architecture ECOS-F-10-1-d5 §2 EV-10-O table):
> operational-plane record classes O-1..O-4 demonstrated in the realised
> estate, remaining in the operational plane per PB-11.

## 1. Corpus posture

Operational evidence demonstrates the record classes the realised
platform produces in the operational plane. Per the ratified
architecture, O-class records remain operational-plane artefacts
(PB-11): certification consumes certified copies/extracts, never the
plane itself. The record formats carrying the SP-4 non-assessment
marker (SP-4 discharged at realisation, AUTHORITY-ECOS-F-10-2-REVIEW-01
AD-10; realised and refused-at-emission at :10:3) are demonstrated
behaviourally by the corpus. All determinations under unchanged-
repository conditions (REGENERATION GATE PASS, empty diff; Register
Revision 14); verbose corpus record:
`ECOS-F-10-4-platform-corpus-verbose.log`.

## 2. Operational record classes — O-1..O-4

| Record class | Producer | Demonstrating evidence | Consumed by | Result |
|---|---|---|---|---|
| O-1 Action audit records (who / what / when / configuration-provenance) | OC-7 full-decision audit (AUTH-2, AUTH-9) | `TestAuthenticationGateCatalogue` — every decision across A-1..A-14, all three roles, audited; `TestNoGovernanceMintage` — audit records are operational-plane, never governance-equivalent | Certification (M8-2, M8-5) | **DEMONSTRATED** |
| O-2 Configuration provenance records | A-4/A-5 (provenance-required application, append-only, non-secret fingerprints CFG-14..18) | `TestConfigurationProvenanceAndApplication` — application without provenance refused; provenance chain append-only; fingerprints secret-free | Certification (M8-2) | **DEMONSTRATED** |
| O-3 Absence-of-persistence corpus (secrets absent from all durable record classes) | OC-4 (SEC-4..SEC-9) | `TestSecretsProvisioningRedactionAndAbsenceOfPersistence` — redaction discipline; fingerprint refusal; ephemeral secret material; corpus-wide serialisation scan confirms no secret-derived content in any durable record (DX-3 ground) | Certification (M8-3, M8-6) | **DEMONSTRATED** |
| O-4 Operational event records with non-assessment markers | PS-8 (SP-4; OBS-1..3) | `TestNonAssessmentMarkerContract` — marker mandatory, typed, detectable, refused at emission when absent; `TestFindingsRouteToAuthorityOnly` — findings/events never trigger estates | Certification (M8-8 posture) | **DEMONSTRATED** |

## 3. Plane separation (PB-11)

1. The four record classes are produced and consumed entirely within the
   operational plane; no O-class record merges into the certified
   evidence estate (EV-9 untouched; EV-10 a distinct, non-merging class
   family).
2. Evidence-boundary separation is demonstrated: certification consumes
   extracts (OBS-4), never the plane (`TestNonAssessmentMarkerContract`).
3. The SP-4 non-assessment marker makes the observability-to-assessment
   boundary structurally detectable: any future consumption of marked
   records as assessment input is a detectable violation rather than an
   invisible drift (DX-6 ground; F10-R-8 mitigation demonstrated).

## 4. Corpus coverage statement

1. O-1..O-4 are complete; the required absence-of-persistence corpus
   (O-3) is demonstrated across all durable record classes, meeting
   CR-G4 and anchoring M8-3/M8-6.
2. No operational record was promoted into any governance, authority or
   assessment role during verification; no governance-equivalent record
   was created (DX-4 holds on the same evidence).

*End of D-4.*
