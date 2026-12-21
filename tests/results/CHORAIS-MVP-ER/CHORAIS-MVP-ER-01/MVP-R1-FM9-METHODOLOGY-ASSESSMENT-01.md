# FM-M9 METHODOLOGY CANDIDATE ASSESSMENT (FM9-D01..D05)

**Parent instrument**: AUTHORITY-CHORAIS-MVP-ER-01-MVP-R1-STANDING-TRANCHE-PRODUCTION-CONFORMANCE-FM-M9-METHODOLOGY-CANDIDATE-ADDENDUM-01
**Executor**: Zed | **Authority**: figurativelycthulhu | **Date**: 2026-12-21
**Status**: ASSESSMENT COMPLETE — methodology-wide adoption remains separately Authority-reserved (Addendum D-11).

## FM9-D01 — General Applicability Assessment

The proposed principle — a capability is not fully delivered merely because its
implementation and acceptance tests pass where an authorised user would reasonably
expect to exercise it through a production interface — **generalises beyond Chorais**.

- It is orthogonal to FM-M7 execution mechanics: it adds a tranche-completion
  reconciliation obligation, not a new execution gate. No FM-M7 instrument requires
  amendment for compatibility.
- It corrects a failure mode observed empirically in this programme (MVP-PROD audit:
  accepted capability vs end-user capability divergence; PB-1/PB-2), which is
  structural to any test-rich, production-integration-poor codebase, not specific to
  Chorais.
- The role-appropriate framing (Addendum §2) is what makes it general: without it the
  rule would degenerate into "everything needs a CLI", which would be wrong for
  web-first, library, and internal-platform projects.

## FM9-D02 — Role-to-Production-Surface Matrix

Adopted as an **assessment template, not a fixed methodology table** — surfaces are
programme-specific. Recommended methodology text: for each accepted capability, the
Executor records intended user, the authorised surface that user would reasonably
expect, and the executable evidence class (E1..E9 per Part II hierarchy) demonstrated
through that surface. Reference mapping (from this programme's evidence):

| Role | Chorais surfaces evidenced |
|---|---|
| End user | Chord CLI (`python -m chorais.cli.main`), Scena CLI, onboarding |
| Developer | `run_chord.py` bootstrap, test corpora, LSP entry points |
| Operator/administrator | Governance analyze, ensemble onboarding |

Internal runtime capabilities (E-S stage execution internals, provider adapters)
are demonstrated through their intended internal consumers — INTERNAL-CONFORMANT,
not production gaps.

## FM9-D03 — Security, Governance and Platform Exception Contract

The Addendum §4 exception table is **adoptable as drafted**, with two operational
notes from this programme's experience:

1. Exceptions must bind to a concrete Authority record (in Chorais: commission or
   checkpoint disposition), not to a report note. The MVP-PROD disposition's
   treatment of raw-spec Scena (X7G01 refusal retained, entry-contract assessment
   directed) is the working pattern: refusal is correct behaviour, the exception is
   the recorded Authority posture, and the gap is scheduled, not hidden.
2. Dark/negative-path tests must be pinned as permanent tests (Addendum §7): the
   MVP-R1 NEG01..NEG12 population demonstrates this — fail-closed rejections are
   evidence of governance integrity and must never be converted into accessible
   features to "complete" a conformance matrix.

## FM9-D04 — Tranche Completion Acceptance Template

Adopt Part II's operational machinery as the template: TRANCHE-PROD01..PROD16 gates,
PC-1..PC-6 classifications, TP-D01..D10 deliverables, the PC-5 downstream-dependency
exception (evidence-backed, successor-owned, review-triggered, Authority-accepted),
and the workstream-closure ≠ tranche-completion distinction. The evidence hierarchy
E1..E9 correctly ranks production reachability without demoting golden/dark tests as
acceptance evidence. FM9-01..05 provide the per-capability question set that drives
the matrix.

## FM9-D05 — Methodology Adoption Recommendation

**Recommendation: ADOPT WITH MODIFICATIONS.**

- ADOPT the core principle (Addendum §1), role-appropriate surfaces (§2), the
  no-automatic-exposure prohibition (§3), the exception contract (§4 with the FM9-D03
  notes), and Part II's gates/classifications/deliverables as the standard
  tranche-completion checkpoint for Fugue-managed programmes.
- MODIFICATIONS: (a) the role-to-surface matrix is a per-programme assessment input,
  not fixed methodology content; (b) PC-5 exceptions require an explicit successor
  acceptance obligation in the receiving tranche/programme instrument; (c) adoption
  is prospective — no retrospective reclassification of already-closed workstreams
  (mirroring Part II §22's preservation rule); (d) final FM-M9 numbering, scope and
  ratification remain a separate Authority act (Addendum D-11).

Preservation: no behavioural change, no certified-surface modification, no pause
lift, no FCQR mutation, no remote push. This assessment is additive evidence.
