# ECOS-F:11 — D-2: Scope and Boundaries

> Work unit: ECOS-F:11 (definition estate, commissioned by
> **AUTHORITY-ECOS-F-11-COMMISSION-01** §4).
> Deliverable: D-2 Scope and Boundaries.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 —
> Advanced Repository Capabilities · Executed 2026-12-01.
> Status: definition-only. PROVISIONAL pending Authority review at
> AUTHORITY-ECOS-F-11-REVIEW-01.

## 1. Operative Scope

The operative capability scope, per POST-7-RESTART/TRANCHE-REFORMULATION-01
§3.4 (operative post-restart scope) corroborated by the ECOS-F-authority-
brief Track 3:

- **OP-1** — update semantics on the certified Store seam.
- **OP-2** — transaction semantics on the certified Store seam.
- **OP-3 (via general enumeration)** — the general-enumeration
  capability per the §3.4 framing ("OP-1, OP-2, OP-4, OP-5 + general
  enumeration + registry mode + repository operations"); the EX-7
  routing lineage (`ECOS-F-7-charter-evaluation-d4-exclusion-routing-`
  `assessment.md` L54: "EX-7 Indexing, Pagination, General
  Enumeration -> :11") locates general enumeration within F:11.
- **OP-4, OP-5** — per the OP register (lattice
  `docs/providers/outstanding-persistence-capabilities.md`), preserved
  to F:11 by `Tranche-6-Discovery-Query/ECOS-F-6-0-d6-successor-input-`
  `reconciliation.md` L85.
- **Registry mode** — registry-mode operation on the Store seam.
- **Repository operations** — the repository-operations authority
  posture (BRIEF Track 3: "The Repository Operations Authority for the
  entire platform").

All of the above is realised **on the certified Store seam** — consumed,
not redefined.

### 1.1 Scope-tension reconciliation (recorded, not resolved)

Three documentary sources state F:11 scope at different widths:

| Source | Scope statement |
|---|---|
| PATH-01 §1 (L48-50) | "OP-1..OP-16 family on the certified Store seam" |
| TRANCHE-REFORMULATION-01 §3.4 (L114-122) | "OP-1, OP-2, OP-4, OP-5 + general enumeration + registry mode + repository operations" |
| P-01 D-6 M-11 line (L74-76, L139) | "OP-1..OP-5 certified" (milestone framing) |

**Disposition:** recorded as an explicit **scope tension**. The
definition estate does **not** silently pick a winner. The operative
working baseline is the §3.4 list (narrowest, post-restart, constraint-
bearing); the PATH-01 §1 and D-6 framings are recorded as candidate
wider readings. The disposition — which width governs F:11 realisation,
and which items of OP-6..OP-16 (if any) enter the operative scope — is
routed to the Authority for determination at
AUTHORITY-ECOS-F-11-REVIEW-01. All subsequent F:11 work treats OP-6..
OP-16 as **outside the operative baseline until the Authority
dispositions the tension**.

## 2. Pause-Gated Carve-Outs (routed to F:12 — routing ≠ lift)

The following OP items are **not in scope** for F:11 realisation; they
are identified and routed to the F:12 review domain named by the gate.
This is identification and routing only — **routing is not a lift**
(no standing pause is lifted by this estate; act BC-11-2/BC-11-3).

| OP item | Gate | F:12 review domain |
|---|---|---|
| OP-7 (concurrency) | IA-01 pause | Concurrency Architecture |
| OP-8, OP-9 (snapshot/preservation) | ADR-0137 pause | Snapshot Runtime |
| OP-10 (replication) | Fabric-era posture | Sub-Lattice Realisation / Mesh (per F:12 mandate revision — Mesh Capability ≠ Distributed Execution) |
| OP-11 (sharding) | TA-01 D-7 pause | Sharding |

Evidence: P-01 D-4 O-3/O-4/O-5/O-6 gate map; F:12 mandate revision
review-domain list (Identity, Snapshot Runtime, Sub-Lattice
Realisation, Concurrency Architecture, Sharding, B-13).

## 3. Authority-Disposition Candidates

OP items whose inclusion is genuinely open and requires an Authority
determination (neither in the operative baseline nor cleanly
pause-routed):

- **OP-6** — not exposed through the provider surface; no gate; D-4
  O-2 records no gate. Candidate for operative-scope inclusion if the
  Authority widens the baseline beyond §3.4.
- **OP-12** — not implemented; no gate; D-4 O-7 records no gate.
  Same disposition class as OP-6.
- **OP-13, OP-14** — deferred with the record-envelope programme
  (OP register; D-4 O-8). Default posture: **excluded pending
  disposition** (F11-R-8 — record-envelope coupling; premature
  inclusion creates an unmanaged dependency).
- **OP-15, OP-16** — deferred through IC-1; IC-1 is DISCHARGED
  (ECOS-F:3; P-CON-06 never reintroduced) so these are technically
  unblocked, but the PCSA A→C→D sequencing places the
  collections/relationships class LAST ("highest scope risk"; PCSA
  L399-403). Default posture: **excluded pending disposition**;
  recorded informationally as candidate follow-on substrate only.

## 4. External Boundaries

- **Store seam consumed, not redefined.** The certified Store seam
  (E2 contract-freeze lineage) is the substrate; F:11 adds operations,
  it does not amend the seam contract. D-CON-1 binds: CR-5 provenance
  monotonicity (chains extend, never rewrite); CR-8 versioned contract
  change only.
- **No provider-set expansion.** Provider expansion remains ECOS-G
  scope (TRANCHE-REFORMULATION-01 §3.4 non-objective). Closure
  criterion: three-provider equivalence maintained; *new semantics
  cost fixtures, not providers*.
- **No in-place semantic swaps; no unversioned contract change**
  (TRANCHE-REFORMULATION-01 §3.4 non-objectives).
- **SI-1 preserved.** Single-node posture unchanged; F:11 does not
  introduce distributed execution, federation or cross-estate topology
  (F:10 ISR SRF-8 lineage; act BC-11-3).
- **F:10 estate unamended.** No F:10 determination is modified
  (act BC-11-1). The F:10 platform estate (SP-3 repository-truth,
  SP-4 non-assessment marker, PB-2..PB-5 cornerstones) is consumed as
  precedent (BC-11-1), not amended.
- **ISR estate precedent-only** (BC-11-1).
- **Corpus frozen** where established by prior tranches.

## 5. Internal Boundaries

- **Definition estate boundary (this commission).** Definition,
  discovery, boundary/risk/dependency identification,
  success-criteria formation only (AD-11-2). No implementation, no
  specification authority, no validation authority.
- **Definition ≠ specification.** The definition estate identifies and
  proposes; it does not produce normative surface specifications. Any
  later specification activity requires an Authority commission.
- **Disposition boundary.** Scope-tension resolution, OP-6..OP-16
  inclusion, milestone wording and risk acceptance are Authority acts
  (AUTHORITY-ECOS-F-11-REVIEW-01 and successors) — this estate
  proposes only.
- **Work-unit convention.** The commission is the work unit (FM-M2);
  no separately numbered :11:0 unit exists; later work units are
  Authority-commissioned.

## 6. Known Exclusions

- OP-7, OP-8, OP-9, OP-10, OP-11 — pause-gated / Fabric-era; F:12
  routed (§2).
- OP-13, OP-14 — record-envelope coupled; excluded pending disposition
  (§3).
- OP-15, OP-16 — unblocked but PCSA-sequenced LAST; excluded pending
  disposition (§3).
- Identity architecture — F:12 territory (F:10 ISR SRF-7; act BC-11-3).
- Distributed execution, federation, cross-estate topology — outside
  F:11 authority (F:10 ISR SRF-8; SI-1; BC-11-3).

## 7. Deferred Concerns

- **DP-1 — `ecos/platform` namespace registration.** Deferred
  programme decision (F:10 :10:5 review RF-16; ISR SRF-9); non-blocking
  for F:11 definition and not required for milestone consideration.
- **DP-V-4** — deferred programme decision (F:10 V-01 review RF-V-23);
  programme-level, non-blocking.
- **FCQR-9-01 — digest-depth limitation.** Standing limitation carried
  from the F:9 lineage (F:10 :10:5 FL-1; ISR SRF-10); continues
  without invalidating prior verification/certification/validation;
  carried forward as a standing limitation of the estate F:11 builds
  upon.
- **Record-envelope programme coupling** — OP-13/OP-14 depend on a
  programme that has not yet opened; carried as a deferred dependency
  (F11-R-8).

## 8. Potential F:12 Interactions (identification only)

| Interaction | Domain | Posture |
|---|---|---|
| OP-7 concurrency semantics | Concurrency Architecture | Routed; no realisation |
| OP-8/OP-9 snapshot/preservation | Snapshot Runtime | Routed; no realisation |
| OP-10 replication | Sub-Lattice/Mesh (Mesh Capability ≠ Distributed Execution) | Routed; no realisation |
| OP-11 sharding | Sharding | Routed; no realisation |
| Store-seam multi-estate awareness (if surfaced by registry-mode work) | F:12 review | Identification only; SI-1 preserved — platform awareness of multiple estates remains distinct from distributed execution (F:12 mandate-revision distinction; F:10 RV-5 lineage) |

No F:12 capability is opened, realised or exercised. All interaction
findings route to F:12 review (F:12 mandate revision posture).

---
*End of D-2. PROVISIONAL pending AUTHORITY-ECOS-F-11-REVIEW-01.*
