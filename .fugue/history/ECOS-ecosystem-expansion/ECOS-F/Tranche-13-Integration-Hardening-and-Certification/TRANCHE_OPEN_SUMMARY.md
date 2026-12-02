# ECOS-F:13 — Tranche Open Summary

> FM-M1 summary artefact (fugue-tranche-open Phase 6). The authoritative
> opening record is `session-log.md` in this directory; the tranche DECOR
> is `DECOR.md`.

## Tranche

| Field | Value |
|---|---|
| Programme | ECOS (ECOS-ecosystem-expansion) |
| Tranche | ECOS-F:13 — Integration, Hardening and Certification |
| Opened | 2026-12-02 |
| Opening authority | AUTHORITY-ECOS-F-13-OPENING-01 (Tranche Opening Act + Addendum; EFFECTUAL UPON ISSUE; filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-13-OPENING-01.md`) |
| Tranche status posture | OPEN · CONFORMANCE IN PROGRESS (AD-13-OPEN-2) |
| Programme state | OPEN · INTER-TRANCHE → OPEN · ACTIVE-TRANCHE |
| DECOR anchor | DECOR-ECOS.F-13 |
| Charter provenance | TIER-3 (opening act = mandate; session-log.md = charter-of-record; ECOS-F:12 left no successor charter — lifecycle gap, ECOS-F:9/:10/:11/:12 precedent) |
| Predecessor | ECOS-F:12 — COMPLETE · CLOSED · ARCHIVE READY 2026-12-01 (AUTHORITY-ECOS-F-12-CLOSURE-REVIEW-01); Lattice 1.0 ARCHITECTURALLY COMPLETE; F:13 ENTRY CONDITION SATISFIED (AD-CLOSE-12-4) |
| Transition confidence | 50 (MEDIUM) |
| Mode | ECOS FM-M2/FM-M3 execution |
| Tech lead | figurativelycthulhu |
| Executor | Fugue agent (Zed) |

## What this tranche is for

The opening act states the purpose explicitly (§3): **to integrate; to
harden; to verify conformance; to certify conformance; to prepare CP-F**
— and explicitly NOT to determine, invent or reopen architecture. The
governing principle (AD-13-OPEN-3) is **"F:12 Determines. F:13
Conforms."** — the F:12 architecture is treated as authoritative, with
the ratified convergence doctrine layer (ADR-0145..ADR-0150) as the
preferred retrieval target wherever ambiguity exists.

## Scope at activation

- **Objectives (act §5)**: Verify Whole-Register Conformance · Harden
  Determined Surfaces · Resolve Realisation Obligations · Define
  Certification Gates · Prepare Programme Completion Position · Prepare
  CP-F.
- **Mandatory inputs (act §6)**: complete F:12 determination estate;
  complete convergence ADR estate; F:13 entry estate; deferred-concern
  classification estate; carried governance obligations (ADR-0145..0150;
  FE-1..FE-4; D-1..D-5; RC-11-1..RC-11-3; SP-4; RM-5/RM-6/RM-12;
  CR-5/CR-8).
- **Exit gates (act Addendum §14)**: EG-13-A Architecture Conformance ·
  EG-13-B Whole-Register Conformance · EG-13-C Hardening · EG-13-D
  Certification Estate · EG-13-E Deferred Concern Audit · EG-13-F
  Architectural Closure Preservation · EG-13-G CP-F Readiness · EG-13-H
  Convergence Doctrine Stability. All eight must be satisfied — no
  partial completion state exists. F:13 Completion ≠ Programme
  Completion, but is a mandatory prerequisite for CP-F.

## Entry preconditions

5/5 MET (EP-1..EP-5; session-log §3). EP-4 carried a documented finding:
`.fugue/state/ecos/active-tranche.md` was stale (still recorded
ECOS-F:12 ACTIVE despite the 2026-12-01 closure act). Resolved by
lossless verbatim preservation to `ECOS-F/state/`
(`active-tranche-ECOS-F-12-closed.md`, `tranche-decor-ECOS-F-12-closed.md`,
`tranche-open-report-ECOS-F-12-closed.md`,
`prior-tranche-ECOS-F-11-superseded.md`) — not silently overwritten.

## Authority grants

- **A1 pause lifts: none required** — the act lifts no pause (§9
  restates the Thirteen Standing Pauses as binding); all thirteen
  carried forward UNLIFTED.
- **A2 opening authorisation (verbatim)**: AD-13-OPEN-1 ("The Authority
  opens: ECOS-F:13 Integration, Hardening and Certification."), AD-13-
  OPEN-2 ("Status becomes: ECOS-F:13 OPEN CONFORMANCE IN PROGRESS."),
  Final Determination ("ECOS-F:13 OPEN CONFORMANCE IN PROGRESS. The
  programme transitions from Architecture Determination to Architecture
  Conformance and Certification. AUTHORITY-ECOS-F-13-OPENING-01
  ISSUED.").
- **A3 precondition decisions: none required** — F:13 Entry Condition
  SATISFIED by the predecessor closure act (AD-CLOSE-12-4; FE-1..FE-4).

## Non-goals (binding)

No determination of topology, addressing, registry architecture,
collaboration, federation or mesh; no re-opening of contradiction
closures or F:12 determinations except through explicit Authority
override (act §7). D-3 future-programme candidates remain future-
programme candidates — opening F:13 does not authorise their
implementation (act §8; F13-R-3). No pause lift; no register mutation
(RM-12); no Store-semantics change without the RC-11 restart chain; no
modification of the ratified convergence estate (EG-13-H).

## Initial risk register (act §10)

F13-R-1 Architecture Drift (convergence ADRs govern) · F13-R-2 Hidden
Re-Determination (route to Authority) · F13-R-3 Deferred Concern Leakage
(require separate authority act) · F13-R-4 Conformance Fragmentation
(ADR-0145..ADR-0150 are preferred doctrine).

## Success criteria

All exit gates **EG-13-A .. EG-13-H** satisfied (act Addendum §14/§15)
— architecture conforms; register conforms; hardening complete;
certification estate complete; deferred concerns classified; CP-F
readiness assessed and accepted; convergence doctrine stable.

## Potential follow-on work (recognised, not opened)

- **CP-F — Programme Completion Review** (act Addendum §16; SD-13-OPEN
  successor posture): F:13 completion establishes eligibility only.
- **D-3 future-programme candidates** (ECOS-F-12-8-d3): Registry
  Federation Realisation; Registry Family Realisation; Cross-Registry
  Discovery Realisation; Cross-Estate Registry Interoperability; F12-C
  Realisation; DF-C Successors; selected F10-OQ items — each requires a
  separate authority act; NOT authorised by opening F:13.
- **First successor activity**: AUTHORITY-ECOS-F-13-1-COMMISSION-01 —
  Conformance and Hardening Assessment (SD-13-OPEN-1/SD-13-OPEN-2) —
  to be issued by the Programme Authority.
