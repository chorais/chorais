# ECOS-F:8:4 — D-6 Certification Evidence Package

> Work unit: **ECOS-F:8:4** — Provenance Carriage.
> Commission: **AUTHORITY-ECOS-F-8-4-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-4-commission-authority-act.md`). Date: 2026-11-27.
>
> **CONSUMPTION / SPECIFICATION RECORD.** This deliverable is the
> commission §3/D-6 certification evidence package, mapping to **M6-4**,
> **M6-8**, **CP4-C3** and **CP4-C6**. It fixes traceability and evidence
> obligations only; it makes no certification claim itself (assembly is
> :8:8 scope; validation is :8:8/:8:V-01 per :8:1 D-7 §4). It implements
> no code, creates no trust records, amends no doctrine.

---

## 1. Milestone claim mapping

| Claim | Claim content (DI-B verbatim posture) | Evidence realised by this work unit | Evidence work unit |
|---|---|---|---|
| **M6-4** | PR-1..PR-6 provenance carriage + monotonicity | D-1 §3 per-element carriage specification; D-1 §4 carriage floor; D-2 carriage model (element production/attachment/extension); D-3 §1–§2 monotonicity property + 12-scenario verification matrix; D-4 FF-9 failure half | **:8:4** (this work unit — carriage demonstration); invariant evidence INV-8-7..8-10 (:8:1 D-6 I-B) |
| **M6-8** | Trust Layer-B only: evaluated at use, never cached, never propagated | D-5 §2 surface posture; §4 no-stored-trust check table; §5 no-propagation demonstration — the carriage-side half of M6-8 (evaluate-at-use behaviour itself is :8:7 scope per :8:1 D-7 §1 and :8:0 D-5 §3.4) | :8:4 (carriage-side separation) + :8:7 (use-time evaluation demonstration) |
| **CP4-C3** | Trust consumption certified (CP-4 floor claim) | D-5 §4: zero contact with certified trust-consumption behaviour; the extension carries provenance only and never alters the floor claim | :8:4 (this work unit) + :8:8 (floor re-demonstration beneath the extension) |
| **CP4-C6** | Provider and restart certification (CP-4 floor claim) | D-2 §7/D-3 S-11: provider-independent PR-6 digests and replay pins; restart-stable chain conformance across supported register revisions (`register.yaml` supported_revisions L151); provider independence invariant INV-8-24 | :8:4 (this work unit) + :8:8 (re-demonstration with the extension in place) |

## 2. Evidence obligations established by :8:4

| # | Obligation | Source | Consumer |
|---|---|---|---|
| EO-1 | Complete six-element floor demonstrably present and answerable on every durable record from Ingest onward | D-1 §4; D-2 §4 | :8:3 (admission integration), :8:8 (assembly) |
| EO-2 | Chain append-only behaviour demonstrated in every D-3 §2 scenario, with rewrite detection typed (CR-5 violation) | D-3 §1–§3; INV-8-7 | :8:4 demonstration; :8:8 assembly |
| EO-3 | FF-9 fail-closed behaviour demonstrated: unanswerable element → typed failure, nothing persists; replay never approximates | D-4 §2–§4; INV-8-9/8-23 | :8:3/:8:5 (replay demonstrations) |
| EO-4 | Must-not-travel screening demonstrated: no trust verdict/grant/interpretation/acceptance in any element or field | D-5 §3; INV-8-8; V-4 | :8:4; :8:7 |
| EO-5 | Zero stored trust state and zero propagation paths demonstrated on the record and its caches | D-5 §4–§5; INV-8-26/8-28/8-29 | :8:7; :8:8 |
| EO-6 | Revision 14 compatibility demonstrated against the register-declared `provenance_chain` machinery and the pinned seam | D-3 §4; `register.yaml` L29/L70–91/L151/L222–307; `seam.go` L51–60/L187–192 | :8:3 (register declaration), :8:8 |

No certification claim is made by this work unit; the matrix fixes
traceability only (:8:8 assembles; :8:V-01 validates — :8:1 D-7 §4).

## 3. Evidence integrity rules (inherited)

- Replay evidence records, if persisted, enter through admission
  themselves — no self-admission path (:8:0 D-7 §4).
- CR-9 delta records are certification evidence produced at :8:3
  (:8:1 D-4 §4) — the provenance obligations of this work unit are
  inputs to, not substitutes for, those records.
- The specification is semantic only: no serialisation format adopted
  (ADR-0157 D-11; RC-3 routed) — evidence obligations are behavioural
  and structural, never format-based.

## 4. Acceptance-criteria coverage (Addendum C)

| AC | Where evidenced |
|---|---|
| AC-8-4-1 PR-1..PR-6 demonstrated | D-1 §3; D-2 §2 |
| AC-8-4-2 CR-5 monotonicity in every tested scenario | D-3 §2 (S-1..S-12) |
| AC-8-4-3 Lineage extension never rewrites prior provenance | D-3 §2 (S-2..S-4, S-9); D-2 §3 |
| AC-8-4-4 FF-9 fail-closed demonstrated | D-4 §2–§4 |
| AC-8-4-5 Trust outputs never travel as provenance | D-5 §3; D-3 S-10 |
| AC-8-4-6 No stored trust state | D-5 §4 |
| AC-8-4-7 No trust propagation path | D-5 §5 |
| AC-8-4-8 M6-4 evidence package complete and reviewable | §1 M6-4 row + §2 EO-1..EO-3 |
| AC-8-4-9 M6-8 evidence package complete and reviewable | §1 M6-8 row + §2 EO-4..EO-5 |

## 5. Certification contact summary (C-5)

All four targeted claims (M6-4, M6-8, CP4-C3, CP4-C6) are mapped with
evidence source and evidence work unit in §1; affected-claim
identification appears in every deliverable of this work unit (D-1 §5,
D-2 §7, D-3 §5, D-4 §5, D-5 §8). No other milestone or floor claim is
touched: M6-1/M6-2/M6-3/M6-5/M6-6/M6-7/M6-9/M6-10 evidence remains in
:8:1/:8:2/:8:3/:8:5/:8:6/:8:7 scope (:8:1 D-7 §1), and CP4-C1/C2/C4/C5/
C7/C8 have no provenance-carriage contact beyond what is already
recorded in :8:1 D-7 §2.

*End of D-6.*
