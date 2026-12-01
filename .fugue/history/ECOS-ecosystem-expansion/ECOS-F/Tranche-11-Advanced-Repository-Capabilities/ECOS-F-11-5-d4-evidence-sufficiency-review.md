# ECOS-F:11:5 — D-4: Evidence Sufficiency Review

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 — Advanced Repository Capabilities
Work Unit: ECOS-F:11:5 · Deliverable: D-4
Executor: Fugue · Executed 2026-12-01 against lattice `56e0536`, tree clean, Register Revision 14.

## 1. Evidence-class disposition (commission §6)

| Class | Content (accepted AD-11-4-R1) | Certification-grade disposition |
|---|---|---|
| **EV-11-B** Golden Evidence | 16 repository-layer tests PASS uncached across fs/sqlite/postgres; 12 positive corpus scenarios, each PASS on all three providers | Accepted as certification-grade positive-conformance evidence; traceable per scenario (D-2 §1) |
| **EV-11-X** Dark Evidence | 17/17 dark scenarios fail-closed with declared ET class and F11-* rule identity; 68/68 atomicity verifications (INV-11-5); provider-uniform | Accepted as certification-grade refusal evidence; M8-12 precedent pattern at F:11 grade (M11-8 posture) |
| **EV-11-I** Integration Evidence | Cross-provider estate equivalence (INV-11-7); full-chain admit→update→retire→enumerate→paginate→index; restart-chain discharge by recorded reference (AD-11-3-R1, SHA-256 digests) | Accepted as certification-grade integration evidence; restart discharge consumed by record, re-trigger unmet (no Store-semantics change since) |
| **EV-11-O** Operational/Gate Evidence | Gate lineage: build/vet/uncached suite/REGENERATION/BEHAVIOURAL CORPUS/CERTIFICATION all PASS at :11:4; repository-truth posture | Accepted as certification-grade operational evidence; re-evidenced at :11:5 by the re-verification run (execution record §2) |

## 2. Sufficiency determination

**EVIDENCE SUFFICIENT.** The four classes collectively:

1. cover every specification element (no orphan — D-2 §1);
2. demonstrate both positive conformance and exhaustive fail-closed
   refusal behaviour with correct typing;
3. demonstrate provider equivalence and atomicity;
4. are repeatable (re-verification run at :11:5, identical outcomes);
5. are auditable and traceable to named tests, scenarios, digests and
   recorded Authority acts;
6. support future independent validation without specification
   reinterpretation (CO-11-3).

No additional evidence collection is required before validation
commencement.

## 3. Sufficiency boundaries and carried limitations

- **FL-C-1 (carried; non-blocking)** — Digest-depth limitation
  (FCQR-9-01 lineage): digests certify artefact identity, not semantic
  depth. Carried unchanged from F:10; does not invalidate sufficiency.
- **FL-C-2 (carried; expected posture)** — M11-10 independent validation
  remains NOT VALIDATED; certification cannot supply it (Implemented ≠
  Validated).
- **FL-11-1 (structural-absence posture; non-blocking)** — VT-11-8 /
  VO-11-9 non-assessment is satisfied through structural absence: the
  realised repository layer emits no operational records, so no SP-4
  typed marker is exercised. Per AD-11-4-R4, any future observability or
  operational-record capability must adopt the SP-4 pattern and remain
  subject to separate review. Certification accepts the posture as
  recorded; it is not converted into populated evidence.
- **FL-11-2 (informational)** — Restart-chain evidence is consumed by
  recorded reference (AD-11-3-R1 digests); no re-execution performed
  because RC-11-1 re-trigger is unmet.
- **FL-11-3 (informational)** — VF-V-2/VF-V-3 observations from :11:4
  remain informational; no additional dark obligation identified.

## 4. Evidence-class separation (PB-11 precedent)

EV-11-O artefacts remain operational-plane; no operational record merges
into the certification estate (VO-11-10). Certification consumes the
gate lineage as evidence *about* the estate, not as estate content.

*End of D-4.*
