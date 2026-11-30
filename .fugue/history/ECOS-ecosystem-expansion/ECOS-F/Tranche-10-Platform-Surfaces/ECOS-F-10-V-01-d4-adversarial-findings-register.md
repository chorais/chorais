# ECOS-F:10:V-01 — D-4: Adversarial Findings Register

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:V-01 · Deliverable: D-4
Executor: Fugue · Status: COMPLETE · 0 BLOCKERS · 4 NON-BLOCKING FINDINGS

> Commission (AUTHORITY-ECOS-F-10-V-01-COMMISSION-01): produce the
> adversarial findings register. Findings are routed per OB-4/OPS-14
> doctrine: findings are not acts; the chain terminates at Authority review.

## 1. Register

### VF-1 — Structural Provenance Completeness Without Truth Verification
- **Source probe:** VF-B-O1 (`TestV01ProvenanceFalsification`).
- **Condition:** `Apply` verifies provenance **structural completeness**
  (authenticated role, non-empty authorityRef, time, fingerprint coverage,
  schema-version match) but cannot verify the **truth** of the record: a
  fabricated provenance naming a non-existent authorityRef with forged
  fingerprint values is accepted at application. A same-count renamed
  fingerprint set is likewise accepted (cardinality-only CFG-16
  defence-in-depth — VF-2).
- **Blast radius:** **none on the value plane.** Applied configuration
  VALUES derive exclusively from the schema-validated document, never from
  provenance; the validator asserted the value plane unchanged under every
  forged record. The forged record mis-attests (attestation metadata is
  untruthful) but alters no behaviour and creates no grant, trust or
  governance effect.
- **Severity:** NON-BLOCKING. Hardening candidate.
- **Disposition routing:** RC — Lifecycle Assurance (FCQR-9-02 lineage:
  degenerate/forged-record hardening). Successor consideration: key-identity
  fingerprint coverage check and/or authorityRef resolvability at
  application.
- **Doctrine status:** PB-2/PB-3/PB-9 unweakened. M8-8 posture intact:
  provenance records remain non-authoritative for values.

### VF-2 — Fingerprint Coverage Is Cardinality-Based
- **Source probe:** VF-B-O2.
- **Condition:** the CFG-16 defence-in-depth check compares
  `len(prov.Fingerprints) != len(vc.Values)` — set cardinality, not key
  identity. A same-count fingerprint set keyed by different names passes.
- **Blast radius:** none on the value plane (as VF-1); the mis-attestation
  surface is identical to VF-1.
- **Severity:** NON-BLOCKING. Hardening candidate.
- **Disposition routing:** RC — Lifecycle Assurance (VF-1 companion).
- **Doctrine status:** unchanged.

### VF-3 — Derived-Rendering Divergence Undetected at Verification
- **Source probe:** VF-C-O (`TestV01PackagingDivergence`).
- **Condition:** `Package.Deterministic` (the derived canonical rendering)
  is not an input to the `VerifyPackage` digest recomputation, which keys
  on `Contents` + provenance. Tampering the rendering alone while
  Contents/provenance remain truthful is **not detected**; `VerifyPackage`
  returns Verifiable with no refusal.
- **Blast radius:** artefact truth unaffected (the digest — the integrity
  anchor — remains valid and truthful). The derived field is a rendering;
  any consumer recomputing canonical bytes detects the divergence. The
  tampered rendering cannot be mistaken for a valid artefact truth.
- **Severity:** NON-BLOCKING. Hardening candidate.
- **Disposition routing:** POST-1.0 — Replay/Artefact Assurance (FCQR-9-01
  digest-depth lineage: this is a digest-surface observation, one level
  deeper than FL-1).
- **Doctrine status:** RT-7/RT-8 intact for all truth-bearing inputs
  (contents, commit, revision, estate digests — all verified fail-closed).

### VF-4 — Receipt Integrity Envelope Covers Digest Only
- **Source probe:** VF-D-O (`TestV01ReceiptTampering`).
- **Condition:** `ReceiveDistribution` verifies the artefact digest and
  provenance verifiability; non-digest transport metadata of the
  `DistributionRecord` (e.g. the SP-4 marker field) is outside the receipt
  integrity envelope. A record with a stripped marker is accepted at
  receipt.
- **Blast radius:** SP-4 is enforced **at emission** (all three record
  classes refuse marker-less records; zero malformed records can enter the
  plane — re-demonstrated by VF-F). A stripped marker on an in-flight
  record does not create an assessment-capable record on the plane and does
  not weaken the observability boundary; the marker is re-asserted on every
  record the plane itself produces.
- **Severity:** NON-BLOCKING. Hardening candidate.
- **Disposition routing:** GOV — Documentation/Doctrine Governance
  clarification candidate (record-marker scope: emission-time vs
  transit-time), with POST-1.0 Replay Assurance as hardening destination.
- **Doctrine status:** SP-4/PB-11 intact at their ratified scope.

## 2. Blocker determination

**0 blockers.** No observation invalidates a certified claim, weakens a
cornerstone constraint (PB-2..PB-5), breaks a milestone condition
(M8-1..M8-12), or requires implementation/specification/certification
modification within this work unit's authority.

## 3. Carried limitations

- **FL-1 (carried from :10:5):** digest-depth limitation — digest presence
  and recomputation match demonstrated throughout; deep content verification
  not performed (FCQR-9-01 lineage). Re-recorded as standing in the
  validation estate. VF-3 extends this lineage one level deeper.
- **DP-1 (carried):** `ecos/platform` namespace registration deferred until
  after successful validation per AUTHORITY-ECOS-F-10-5-REVIEW-01 RF-16;
  remains deferred to the Authority's post-review consideration.

## 4. Routing posture

All findings are routed as findings, never acted upon (OPS-14/OB-4). The
disposition destinations above are recommendations for Authority review
under AUTHORITY-ECOS-F-10-V-01-REVIEW-01; they open no work, lift no pause
and modify no doctrine.
