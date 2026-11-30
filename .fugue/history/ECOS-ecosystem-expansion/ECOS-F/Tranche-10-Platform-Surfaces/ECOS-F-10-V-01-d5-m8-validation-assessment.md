# ECOS-F:10:V-01 — D-5: M-8 Validation Assessment

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:V-01 · Deliverable: D-5
Executor: Fugue · Status: COMPLETE · M8-10 DETERMINED · M8-1..M8-12 HELD

> Commission (AUTHORITY-ECOS-F-10-V-01-COMMISSION-01): "Determine M8-10
> with explicit reasoning. Determine whether M8-1..M8-12 remain valid under
> independent challenge." This work unit is the sole mechanism capable of
> converting M-8 from UNACHIEVED to a state the Authority may determine
> ACHIEVED. The executor does not determine M-8; the Authority does, at
> AUTHORITY-ECOS-F-10-V-01-REVIEW-01.

## 1. M8-10 determination

**M8-10 — Independent validation confirms operational readiness:
VALIDATED.**

Explicit reasoning:

1. **Independence was real.** All certified claims (H-2, H-6, H-7) were
   treated as propositions requiring proof. No certification conclusion was
   consumed as validation evidence (SD-3 of AUTHORITY-ECOS-F-10-5-REVIEW-01
   honoured). Every challenge was executed against the realised estate
   under unchanged-repository conditions (commit `56a7f2f`, tree clean,
   Register Revision 14, REGENERATION GATE PASS empty diff before and after).
2. **Every validator target was independently challenged and held.**
   VT-10-1..VT-10-8: 8 PASS / 0 FAIL / 0 blocking finding (D-3). The
   challenge battery went beyond the :10:3 corpus: a full grant-path
   cross-product, a provenance-falsification battery, five distinct
   truth-tampering vectors, an exported-recovery-path sweep and a
   nine-variant marker-tamper corpus.
3. **Adversarial invalidation attempts failed where certified claims
   assert protection.** Every attempt to induce a grant outside the closed
   catalogue, secret-material persistence, governance mintage, packaged-truth
   divergence, identity semantics, lineage mutation or topology introduction
   was typed-refused or structurally absent.
4. **Findings produced do not reach the milestone bar.** Four non-blocking
   hardening observations were recorded (VF-1..VF-4, D-4). None weakens a
   cornerstone constraint, breaks an acceptance condition or invalidates a
   certified claim. The dark corpus remains 9/9 fail-closed (M8-12).
5. **The ratified M-8 wording is satisfied at validation grade.** The
   validated capability estate (ecos/understanding, ecos/reeval,
   ecos/lifecycle) upon the certified registry architecture can be
   reproducibly packaged, distributed, configured, authenticated, deployed
   and operated under production conditions without violating governance,
   boundary, trust or replay doctrine — demonstrated under independent
   adversarial challenge, not merely asserted.

**M-8 disposition:** all twelve acceptance conditions are now validated.
The executor records that the milestone is **ready for the Authority's
ACHIEVED determination** at AUTHORITY-ECOS-F-10-V-01-REVIEW-01. Implemented
≠ Validated is preserved by the boundary of this record: validation has
done its work; ratification of the milestone state remains an Authority act.

## 2. M8-1..M8-12 under independent challenge

| Condition | Challenge exercised | Determination |
|---|---|---|
| M8-1 Deployable platform package exists | VF-C/VF-D tampering battery; determinism re-demonstration | HELD |
| M8-2 Configuration formalised and governed | Corpus re-run; deny-by-default and frozen-kernel posture re-demonstrated | HELD |
| M8-3 Secrets handling defined and validated | VF-E recovery-path sweep + whole-plane plaintext scan | HELD |
| M8-4 Authentication boundaries defined and validated | VF-A cross-product + semantic scan of refusal/decision surfaces | HELD |
| M8-5 Operational controls preserve governance doctrine | Structural governance-mintage check + corpus re-run | HELD |
| M8-6 Operational controls preserve trust doctrine | VF-A/VF-E: no trust semantics in any surface output | HELD |
| M8-7 Operational controls preserve replay doctrine | Restart purity invariants; no recomputation path | HELD |
| M8-8 Operational controls preserve lineage/provenance | VF-B falsification battery; log impersonation impossible | HELD |
| M8-9 Deployment requires no certified-surface bypass | Corpus re-run; X-catalogue negative estate held | HELD |
| M8-10 Independent validation confirms operational readiness | **This validation** (§1) | **VALIDATED** |
| M8-11 Zero grant propagation (mandatory) | VF-A full cross-product + fabricated-action corpus | HELD |
| M8-12 Class-X dark-test estate (mandatory) | Corpus re-run: DX-1..DX-9 fail-closed; VF probes add 10 further fail-closed vectors | HELD |

## 3. Evidence basis

- `ECOS-F-10-V-01-build-vet.log`, `ECOS-F-10-V-01-full-suite-uncached.log`
  (30 ok / 0 FAIL), `ECOS-F-10-V-01-platform-corpus-verbose.log` (16/16),
  `ECOS-F-10-V-01-regeneration-gate.log` (pre),
  `ECOS-F-10-V-01-adversarial-probes.log` (6/6 PASS),
  `ECOS-F-10-V-01-regeneration-gate-post.log` (post).
- All raw logs in `chorais/tests/results/ECOS/ECOS-F/Tranche-10-Platform-Surfaces/`
  (SP-3 repository-truth posture).

## 4. Limitations carried into this assessment

- FL-1 digest-depth limitation (FCQR-9-01 lineage) stands: validation
  demonstrated digest presence and recomputation match at every challenge
  point; deep content verification was not performed. VF-3 extends this
  lineage one level deeper and is routed with it.
- Validation operated on the realised estate as found; no hardening change
  arising from VF-1..VF-4 is authorised within this work unit.
