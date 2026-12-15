# DACT1-D2: Fugue Historical-Destination Authority Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-1-HISTORICAL-PRESERVATION-01
Executor: Zed
Date: 2026-12-15
Status: COMPLETE — DESTINATION VALIDATED, PRESERVATION PERMITTED

## 1. Question

Commission §4 requires verification that the proposed historical destination is permitted by established Fugue governance before any copying, and prohibits assuming that `programme-history/` is appropriate for bulk execution evidence.

## 2. Destination Determination

The authorised historical destination is the owning tranche's directory:

```
.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/
```

with parent-child grouped subdirectories mirroring the established tranche-record convention.

## 3. Governance Basis

### 3.1 Canonical history tier (fugue-config.yaml)

`fugue-config.yaml` L110–114 declares `.fugue/history/` the canonical history tier, nominally protected, with an explicit exception:

> "Items that are recorded outputs of an open tranche (session logs, DECOR files, etc.) are mutable while that tranche is open. After tranche closure they become nominally protected without explicit approval."

CHORAIS-MVP-ER-01 is an **open** tranche (confirmed in `.fugue/state/CHORAIS-MVP-ER/active-tranche.md`). Writing preservation copies into its tranche-scoped history directory is therefore permitted.

### 3.2 Tranche-scoped records (Governance Core §9, SKILL.md L411–414)

> "Every record lives inside its owning tranche's directory (`history root/<BRANCH_NAME>/<TRANCHE_ID>/`). Never place a record where its owning tranche is ambiguous."

Every commission in the D-ACT-1 population is owned by tranche CHORAIS-MVP-ER-01. The destination must therefore be under `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`. This also satisfies the programme-level scope check: `.fugue/history/CHORAIS-MVP-ER/` is the branch directory, and no cross-programme material enters the population (Commission §14).

### 3.3 Promotion semantics (Governance Core §8, SKILL.md L316–318)

> "Promotion is the one-way act of copying content from Working State into Programme Records. After promotion, the programme record is authoritative and the working-state copy is a staging mirror."

Phase A of this commission is precisely a promotion act. It does not require working-copy removal; retirement is separately gated (Commission §11, DACT1-B).

### 3.4 Programme-history exclusion

`programme-history/` (64 files) holds Authority instruments only. Commission §4 explicitly warns against assuming it suits bulk execution evidence. **Not used** for the evidence population; it is used only for verbatim recording of the two governing instruments (already completed this session).

## 4. Grouping Layout (parent-child, per tranche convention)

The estate's own convention (`.fugue/history/BRANCH-0_core-runtime/X0-initial-tasks/X.1-x2-ebnf-ir/`) groups related working directories under a named parent tranche directory, preserving parent-child relationships. The existing `CHORAIS-MVP-ER-01/workstreams/WS-1/` skeleton (created with the pre-implementation staging packages 2026-12-12, currently empty) confirms workstream-scoped nesting is the intended convention for this tranche.

The layout adopts two grouping levels, preserving parent-child relationships exactly as active and historical tranches are grouped:

### Level 1 — tranche directory (parent)

`.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` — the owning tranche, already established with `assessment/`, `audit/`, `preimplementation/`, `workstreams/` children.

### Level 2 — grouping children

| Grouping directory | Contents |
| --- | --- |
| `workstreams/WS-1/` | The five WS-1 commissions (incl. the two root-named `AUTHORITY-CHORAIS-MVP-ER-WS1-*` dirs) |
| `workstreams/WS-3/` | The fifteen WS-3 commissions, plus the disclosed W-G `WS3-COMMISSIONING-INPUTS/` |
| `workstreams/WS-4/` | `WS4-PARALLELISM-AND-COORDINATION-01/` and the WS-4 residual corrective commission `RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/` |
| Tranche directory root (direct children, alongside `assessment/` and `audit/`) | The twelve non-workstream corrective/governance commissions (C-7a, RC-FCP-1, aggregate XM8, CAND-0162 ×2, Chord fixture ×2, ECOS-J documentation, MVP residual register, standing pauses, XM8 blocker, destination assessment) |

**Attribution rule.** A commission directory nests under `workstreams/<WS-ID>/` where its authoritative commission is that workstream's commission (including residual-concern corrective commissions named for the workstream, e.g. RC-WS4-6). All other commissions remain direct children of the tranche directory, preserving their commission identity as their directory name. No commission is renamed; commission identity is preserved verbatim (Commission §6).

**No new record class is created.** The record class is the existing "tranche-scoped record" class (Governance Core §9); the `workstreams/` grouping already exists in the tranche skeleton, and non-workstream commission directories occupy the same level as the existing `assessment/` and `audit/` children. No `archive/` directory is created; `archive/` is protected and never modified.

## 5. Forbidden-destination checks

| Check | Result |
| --- | --- |
| `programme-history/` for bulk evidence | Rejected (Commission §4 warning; instruments only) |
| `archive/` | Protected, never modified — not used |
| Cross-programme directories (`.fugue/state/ecos/`, ECOS-F history) | Not used; population contains no cross-programme material |
| `docs/adr/` | Approval-gated; ADR-0162 evidence preserved under the tranche directory instead; the accepted ADR itself remains untouched in `docs/adr/` |
| Cross-tranche placement | Prohibited by Governance Core §9; all population members are CHORAIS-MVP-ER-01 records |
| FM-M6 conflict | None — D-ACT-4 (governing disposition §5) determined PWA-6/CR-05 suffices for these individually authorised acts; FM-M6 formalisation remains a future concern |

## 6. Destination Validation Checklist

| Check | Result |
| --- | --- |
| Destination within canonical history tier | PASS — `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` |
| Owning tranche unambiguous for every artefact | PASS — all 34(+1) commissions are CHORAIS-MVP-ER-01 records |
| Open-tranche mutability exception applies | PASS — tranche open; config exception L110–114 |
| Existing skeleton conventions respected | PASS — extends `workstreams/WS-1/`; mirrors `assessment/`/`audit/` child pattern |
| No new historical record class invented | PASS — tranche-scoped record class reused; no `archive/` dir |
| Existing historical records untouched | PASS — Phase A is purely additive; no existing file is modified (Commission §6, §19) |
| Reproducibility material preserved in full | PASS — RC-WS4-6 parser baseline preserved (Commission §8.4) |

## 7. Determination

DESTINATION AUTHORISED: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` with the parent-child grouping layout in §4.

No mandatory stop condition (Commission §4) is triggered: the established Fugue governance permits this destination for an open tranche's records.
