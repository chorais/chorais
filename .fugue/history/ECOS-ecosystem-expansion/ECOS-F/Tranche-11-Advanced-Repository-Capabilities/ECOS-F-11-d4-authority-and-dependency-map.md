# ECOS-F:11 — D-4: Authority and Dependency Map

> Work unit: ECOS-F:11 (definition estate, commissioned by
> **AUTHORITY-ECOS-F-11-COMMISSION-01** §4).
> Deliverable: D-4 Authority and Dependency Map.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 —
> Advanced Repository Capabilities · Executed 2026-12-01.
> Status: definition-only. PROVISIONAL pending Authority review at
> AUTHORITY-ECOS-F-11-REVIEW-01.

## 1. Authority Chain

```
Register Revision 14 (governing register baseline)
  └─ Thirteen standing pauses (UNLIFTED; programme doctrine)
  └─ AUTHORITY-ECOS-F-12-MANDATE-REVISION-01
       (F:12 = Foundational Completion Review Domain;
        governs all F:12 interactions; Mesh Capability ≠ Distributed
        Execution; L2-R-1..L2-R-4)
  └─ POST-7-RESTART/PROGRAMME-COMPLETION-PATH-01
       (programme completion path; §1 F:11 scope line; §2 mandatory
        F:11 → F:13 ordering)
  └─ AUTHORITY-ECOS-F-10-CLOSURE-REVIEW-01
       (ECOS-F:10 CLOSED · ARCHIVE READY; M-8 ACHIEVED;
        thirteen pauses UNLIFTED)
  └─ AUTHORITY-ECOS-F-10-ISR-01 + ISR-REVIEW-01
       (standing-position estate; ESTABLISHED AND ACCEPTED;
        consumed as PRECEDENT ONLY per act BC-11-1)
  └─ AUTHORITY-ECOS-F-11-COMMISSION-01   ← governing act (EFFECTUAL
       UPON ISSUE; AD-11-1 opens F:11; AD-11-2 definition-only
       authority; §7 restrictions; BC-11-1..BC-11-3)
       └─ This definition estate (D-1..D-5 + execution record)
       └─ AUTHORITY-ECOS-F-11-REVIEW-01  ← next eligible Authority
            activity (act SD-11-1)
```

Authority posture: the definition estate is **dispositional-proposal
only** — it identifies, maps and proposes; determinations (scope-tension
resolution, OP-6..OP-16 inclusion, milestone wording, risk acceptance)
remain Authority acts.

## 2. Authority Boundaries (what F:11 does NOT govern)

- **F:12 authority** — not exercised; no F:12 capability opened or
  realised (act §7; BC-11-3). Pause-gated OP items route to F:12
  review domains; routing ≠ lift.
- **F:10 determinations** — not amended; the F:10 platform estate and
  ISR standing estate are consumed as precedent (BC-11-1).
- **Programme constitution** — not modified (act §7).
- **Standing pauses** — not lifted (act §7; BC-11-2).
- **ECOS-G boundary** — provider-set expansion remains ECOS-G scope
  (TRANCHE-REFORMULATION-01 §3.4 non-objective).
- **Milestone authority** — M-11 candidate is PROVISIONAL; final
  milestone wording/acceptance model is an Authority act.

## 3. Dependency Map

### 3.1 Upstream dependencies (consumed, not modified)

| Dependency | Source | Nature |
|---|---|---|
| Certified Store seam | E2 contract-freeze lineage | Realisation substrate — consumed, not redefined; D-CON-1 binds (CR-5 monotonicity; CR-8 versioned change only) |
| F:8 Understanding estate (M-6 ACHIEVED) | `ECOS-F/Tranche-8-Understanding-Services/` | Certified capability estate — consumed |
| F:9 RE-EVALUATE/Lifecycle estate (M-7 ACHIEVED; `ecos/reeval`, `ecos/lifecycle`) | `ECOS-F/Tranche-9-.../` | Certified capability estate — consumed |
| F:10 platform estate (M-8 ACHIEVED; SP-3, SP-4, PB-2..PB-5) | `ECOS-F/Tranche-10-Platform-Surfaces/` | Precedent posture per BC-11-1 — repository-truth posture applies to any future F:11 packaging carrying OP fixtures; SP-4 non-assessment posture applies to any future operations telemetry |
| CP4 floor (CP4-C1..CP4-C8) | F:9 closure RF-10 lineage | Certification floor — preserved |
| OP absence register | lattice `docs/providers/outstanding-persistence-capabilities.md`; P-01 D-4 O-1..O-12 | Scope-defining evidence — statement of absence |
| XM8 re-freeze (resolved 2026-11-25) | programme records | No open re-freeze dependency |

### 3.2 Downstream dependents (F:11 outputs consumed by)

| Dependent | Requirement | Source |
|---|---|---|
| **ECOS-F:13** — integration, hardening & certification | Repository-operations authority posture must exist before whole-register conformance — **mandatory ordering** | PATH-01 §2 |
| PCSA capability ladder (A→C→D) | OP family is the substrate for update/transactions (A) and, eventually, collections/relationships (D — sequenced LAST, highest scope risk) | PCSA L399-403 |
| Deferred programme decisions DP-1 (`ecos/platform` registration), DP-V-4 | Programme-level; non-blocking; may be considered independently of F:11 | F:10 :10:5 RF-16; V-01 review RF-V-23 |

### 3.3 Parallel/conditional relationships

- **ECOS-F:12 (conditional, pause-gated)** — Foundational Completion
  Review Domain. F:11 identifies interactions (D-2 §8) and routes them
  to F:12 review; no realisation. PATH-01 §2 notes the F:10→F:11 pair
  as "parallel-capable after the first successor tranche"; the
  parallel option is **mooted in practice** by the actual sequential
  posture (F:10 closed 2026-11-30; F:11 opened 2026-12-01) — recorded
  as a mooted obligation (P-EXT-03 lineage).
- **Restart-chain re-execution** — the restart chain re-runs per SD-1
  on every store-semantics change (mandatory re-execution, never
  assumed; P-01 D-6 M-11 line). Any F:11 realisation that changes
  store semantics triggers re-execution; recorded as a standing
  obligation for later work units.

## 4. Dependency-Graph (visual)

```mermaid
graph TD
    RR[Register Revision 14] --> ACT[AUTHORITY-ECOS-F-11-COMMISSION-01]
    P13[Thirteen pauses UNLIFTED] --> ACT
    F12MR[AUTHORITY-ECOS-F-12-MANDATE-REVISION-01] --> ACT
    F10C[F:10 CLOSED - M-8 ACHIEVED] --> ACT
    ISR[F:10 ISR estate - precedent only BC-11-1] --> ACT
    ACT --> DE[Definition estate D-1..D-5]
    SEAM[Certified Store seam] --> DE
    OPREG[OP absence register] --> DE
    DE --> REV[AUTHORITY-ECOS-F-11-REVIEW-01]
    REV --> F13[ECOS-F:13 - mandatory ordering]
    ACT -. routes, no lift .-> F12[ECOS-F:12 conditional review domain]
```

---
*End of D-4. PROVISIONAL pending AUTHORITY-ECOS-F-11-REVIEW-01.*
