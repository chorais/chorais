# ADR Candidate Area — `.fugue/work/adr-candidates/`

> Established by ADR-SKILLS AS-T2-D1 (Repository Bootstrap), 2026-11-04, under the
> authorised AS-T2 Opening Commission. Implements the ratified AS-T1 baseline:
> D4 as amended (Model B location; project-owned candidates; mandatory provenance —
> DA-1…DA-6), D5-3 candidate model (CM-1…CM-5) and D5-4 rules (PWA-1…PWA-8).
> Sources: `.fugue/history/governance/ADR-SKILLS/AS-T1/` — `AS-T1-CLOSE-01-closure-record.md` §4,
> `AS-T1-D5-implementation-plan.md` §D5-3/§D5-4, `AS-T1-D4-REFINEMENT-01-project-scope-assessment.md` §D4-R3/D4-R4.

## Purpose

Holds **candidate ADRs, review sidecars and readiness outputs only** (D1-B scope).
A candidate ADR is a draft architectural decision record awaiting quality review,
strategic assessment, readiness determination and — ultimately — **disposition by an
external authority**. Nothing in this directory is an authoritative architectural
record; the authoritative corpus is `docs/adr/` (approval-gated).

## Ownership

**Project scope** (PWA-2) — candidates are Project Working Artefacts, owned by the
project, not by any programme. Candidates are not programme state (PWA-3): they never
enter `.fugue/state/`, and reconcile/tranche lifecycle behaviour is unaffected. The
surface and its dispositions persist after any originating programme closes, retires
or becomes dormant (PWA-7).

## Lifecycle

Canonical ADR lifecycle (AS-T1-D2 §3; no ADR-dormancy state exists — dormancy is a
programme-level FM-M5 capability, not an ADR state):

```text
IDEA → CANDIDATE → UNDER REVIEW → ACCEPTED
                        ↘ REQUIRES REVISION (loop back to CANDIDATE)
                        ↘ DEFERRED / REJECTED (retained here with disposition)
                        ↘ SUPERSEDED (corpus-side, via promotion act)
```

State transitions are **recommended** by the skills (`adr-lifecycle`); they are
**applied** only by external authority (CR-05 / PWA-6 / AC-06).

## Naming — CM-1

Format: **`CAND-<NNNN>-<slug>.md`**

- `<NNNN>` is the **reserved corpus number**, allocated at draft time under
  next-free-number discipline (next free = **0109**; ADR-0106 is the highest corpus
  entry, and the validation numbers 0107/0108 were retired with the AS-T2-D7
  validation evidence archive — see
  `.fugue/history/governance/ADR-SKILLS/AS-T2/validation/README.md`).
- Allocation is performed by the drafting session reading `docs/adr/` for the highest
  existing number; the reserved number is recorded in the candidate header
  (`Candidate Number:`).
- Reserving at draft time makes promotion a **move + status change, not a rename**,
  and prevents duplicate-number recurrence (D4 V-4 incident).
- The `CAND-` prefix guarantees candidates are unmistakably working artefacts, never
  mistakable for corpus entries.

## Review sidecars — CM-3 (consolidated set, AS-T2-D6)

Review outputs are sidecar files beside the candidate:

- `CAND-<NNNN>-<slug>-quality-review.md` (adr-quality)
- `CAND-<NNNN>-<slug>-decor-assessment.md` (adr-decor; optional — Path B; "Missing DECOR ≠ Failure")
- `CAND-<NNNN>-<slug>-readiness-determination.md` (adr-determine)
- `CAND-<NNNN>-<slug>-governance-traceability.md` (adr-governance)
- `CAND-<NNNN>-<slug>-lifecycle-guidance.md` (adr-lifecycle)

Sidecars remain attached to their candidate for evidence continuity, including after
REJECTED/DEFERRED disposition.

## Provenance — CM-5 (mandatory, DA-3)

Every candidate carries the provenance block in its header:

```markdown
**Candidate Number:** <NNNN>
**Status:** Candidate
**Created:** <date>
**Provenance:**
- Origin: <programme | authority-act | strategic-work | unaffiliated>
- Source Refs: <programme/tranche/work-unit/authority-act references, by reference>
- Disposition Authority: external
```

Cross-cutting ADRs name participating programmes/tranches/authority acts **by
reference** without forcing programme ownership (DA-4). Provenance is **never
discarded at promotion** (DA-5) — it collapses into the corpus `Origin:` field.

## Promotion — CM-2 / CM-4 (authority-gated)

On **authority approval only** (never by a skill — AC-06):

1. The candidate is promoted as `ADR-<NNNN>-<slug>.md` into `docs/adr/` with the
   rich corpus header (Status / Date / Category / Supersedes / Depends On / Blocks /
   Origin).
2. `Provenance:` collapses into the `Origin:` field plus the disposition-act
   reference (DA-5; formalising the ADR-0101/0106 practice).
3. Where supersession applies, the promoted ADR carries `**Supersedes:** ADR-<NNNN>`
   and the superseded corpus ADR gains `**Superseded-By:** ADR-<NNNN>` with Status
   `Superseded` — **both edits within the single approval-gated promotion act**
   (`docs/adr/` is protected; the back-pointer write is part of the authority's
   disposition, not a skill action).
4. Superseded ADRs remain in `docs/adr/` as architectural history.

## Disposition rules — PWA-6 / CM-3

| Disposition | Effect |
|---|---|
| **ACCEPTED** | External authority promotion act per the workflow above; candidate leaves this directory |
| **REJECTED** | `Disposition:` field recorded in the candidate header; candidate **retained here** with its sidecars |
| **DEFERRED** | `Disposition:` field recorded in the candidate header; candidate **retained here** with its sidecars |

REJECTED/DEFERRED candidates are never deleted — they are evidence of decisions
considered and declined.

## Discovery

By **direct read of this directory** — not via the programme registry (PWA-5).
`adr-discover` reads both this directory and `docs/adr/` (marked by lifecycle status).

## Writers

Skill writes are confined to this directory: `adr-draft` writes candidates;
`adr-quality` / `adr-decor` / `adr-determine` / `adr-governance` / `adr-lifecycle`
write their respective sidecars (D5-2, consolidated AS-T2-D6); all other skills are
read-only. No skill writes `docs/adr/`.

---

End of ADR candidate area README.