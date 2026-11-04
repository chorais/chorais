# AS-T2-D7 Validation Evidence Archive

> Established by AS-T2-CLOSE-01 (Tranche Closure Record), CA-3, 2026-11-04.
> Programme: ADR-SKILLS · Tranche: AS-T2 · Authority: Programme Authority.

## Status of these artefacts

The artefacts in `SR-1/` and `SR-2/` were generated **solely for AS-T2-D7
validation execution** (the behavioural proof of the ADR capability suite,
2026-11-04). They are **validation evidence**, not architectural work products.

They are:

- **Not active ADR candidates** — they do not live in the working candidate
  area and are not owned by any authoring activity.
- **Not pending disposition** — no authority disposition is sought or awaited
  on any of them.
- **Not eligible for promotion** into `docs/adr/` **without separate authority
  action** (AS-T2-CLOSE-01 §5).

They are retained as the **behavioural proof of the ADR capability suite**:
the positive control (SR-1) demonstrates a strong ADR flowing through the full
pipeline to an advisory READY; the negative control (SR-2) demonstrates the
review layers detecting a format-compliant but architecturally empty ADR.

## Contents

| Directory | Control | Corpus number | Sidecars |
|---|---|---|---|
| `SR-1/` | Positive control — CAND-0107 *Project-Local Authoritative Agent Skills* (quality PASS 46/50, DR-01 PASS, DECOR PASS WITH RISKS 19/25, readiness READY — all advisory) | CAND-0107 (retired with validation) | all five: quality-review, decor-assessment, readiness-determination, governance-traceability, lifecycle-guidance |
| `SR-2/` | Negative control — CAND-0108 *Mandatory Centralised ADR Template Enforcement* (quality UNSUITABLE 9/50, DR-01 FAIL, 7 anti-patterns, readiness NOT READY — all advisory) | CAND-0108 (retired with validation) | three: quality-review, readiness-determination, governance-traceability (Path A — no DECOR; lifecycle validation performed on SR-1) |

## Numbering effect

- **Working-surface candidate numbering:** CAND-0107 and CAND-0108 are retired
  with the validation artefacts; the next candidate number in
  `.fugue/work/adr-candidates/` is **0109**.
- **Accepted-corpus numbering:** this archive consumes **no corpus numbers**.
  `docs/adr/` remains unchanged with ADR-0106 as its highest accepted record;
  the next authority promotion into the corpus will be **ADR-0107**.

## Cross-references

- Validation report: `tests/results/ADR-SKILLS/AS-T2/phase6-validation/AS-T2-D7-validation-report.md`
- Evidence copies of both controls: `tests/results/ADR-SKILLS/AS-T2/phase6-validation/` (`SR-1-positive-control.md`, `SR-2-negative-control.md`, working packages, Q-10 strip test)
- Reconciliation disposition: `.fugue/history/governance/ADR-SKILLS/AS-T2/AS-T2-RC1-reconciliation-and-closure.md` (RC1-D8 / RQ-08, Option C)
- Closure authority: `.fugue/history/governance/ADR-SKILLS/AS-T2/AS-T2-CLOSE-01-closure-record.md` (§5, CA-3)

---

End of validation archive README.