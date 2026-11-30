# ECOS-F:10:V-01 — D-1: Validation Plan

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:V-01 · Deliverable: D-1
Executor: Fugue · Status: COMPLETE · VALIDATION PLAN

> Commission (AUTHORITY-ECOS-F-10-V-01-COMMISSION-01): conduct independent
> adversarial validation of the certified Platform Surface estate. This
> plan defines the challenge methodology. Validation is the sole authority
> capable of determining M8-10.

## 1. Validation posture

- **Independence:** all certified claims (H-2, H-6, H-7) are treated as
  propositions requiring proof. No certification conclusion is consumed as
  validation evidence (SD-3 of AUTHORITY-ECOS-F-10-5-REVIEW-01).
- **Adversarial stance:** the validator attempts to invalidate. Every
  challenge seeks a path by which a certified property could be violated:
  a grant path, a trust input, a governance mintage, a truth divergence,
  an identity semantic, a topology introduction.
- **Unchanged-repository conditions:** lattice at commit `56a7f2f`
  (`ECOS-F-10 surface realisation`), tree clean, Register Revision 14.
  Repository truth re-verified before and after all validation activity
  (REGENERATION GATE PASS, empty diff, both).
- **Validation-only:** the validator may add a transient probe harness,
  execute it, record results and remove it. The realised estate, the
  ratified specification estate and the certification estate are not
  modified.

## 2. Challenge methodology per validator target

| Target | Challenge method | Certified proposition challenged |
|---|---|---|
| VT-10-1 Zero grant propagation | Full role×action cross-product sweep (4 roles × A-1..A-14) plus fabricated/malformed action IDs; assert every unauthorised path is typed-refused and exactly one grant exists per catalogue action (VF-A probe) | M8-11, DX-1 |
| VT-10-2 Replay through-platform equivalence | Full-suite + platform-corpus re-execution under unchanged truth; restart-purity and no-recomputation invariants re-asserted; dark corpus fail-closed behaviour re-demonstrated | M8-7, DX-8 |
| VT-10-3 Secrets/trust separation | Exported-recovery-path sweep on `SecretMaterial` (reflection), fingerprint refusal, whole-plane plaintext scan across every record rendering incl. JSON and refusal details (VF-E probe) | M8-3, M8-6, SEC-4/SEC-5/X-3 |
| VT-10-4 Governance preservation under operator action | Structural governance-mintage surface re-check (no Register/Pause/Progression/Determine/Certify/Validate methods) + grant-path sweep confirming no authority mutation (VF-A, corpus re-run) | M8-5, OB-1..OB-6 |
| VT-10-5 Packaging reproducibility / truth divergence | Adversarial tampering of contents, commit provenance, estate provenance digests, distribution-record digests, cross-artefact substitution, in-transit artefact alteration — all against the recomputed digest (VF-C, VF-D probes) | M8-1, RT-7/RT-8 |
| VT-10-6 Authentication/identity boundary | Refusal-detail semantic scan (no trust/identity vocabulary), closed-catalogue enforcement, facet-split routing re-check (VF-A, corpus re-run) | M8-4, PB-2/PB-3 |
| VT-10-7 Lineage/provenance preservation | Provenance falsification battery: incomplete, mismatched, forged, cardinality-perturbed and renamed fingerprint sets; provenance-log impersonation attempt (VF-B probe) | M8-8, CFG-12/CFG-16/CFG-17, I-4 |
| VT-10-8 Single-node preservation | Corpus re-execution confirming deployment remains structurally single-node; no execution-topology introduction (PB-7/SI-1 posture; RV-5 carried) | PB-7, SI-1 |

## 3. Transient probe harness

A validation-only file (`internal/platform/validation_v01_test.go`, package
`platform`) implementing six probe families VF-A..VF-F, reusing the ratified
:10:3 corpus fixtures (`stubGate`, `tempRepo`, `validDoc`, `mustSchema`,
`newPlane`) without modifying them. The harness is executed once, its output
recorded to the evidence log directory, and the file removed; net repository
diff is asserted empty afterwards.

## 4. Evidence classes consumed

- **EV-10-B/X/I/O corpora** (H-7): re-executed, not trusted.
- **Ratified boundary estate** (H-8): the normative yardstick.
- **Ratified specification estate** (H-9): the requirement set under challenge.
- **Repository truth logs** (this work unit, SP-3 posture): build+vet,
  uncached full suite, verbose platform corpus, REGENERATION GATE pre/post.

## 5. Determinations to be produced

- Per-target PASS / FAIL / FINDING for VT-10-1..VT-10-8 (D-3).
- Adversarial findings register, blocker vs non-blocker (D-4).
- M8-10 determination with explicit reasoning; M8-1..M8-12 validity under
  challenge (D-5).
- Validation determination and readiness summary (D-6, D-7).
