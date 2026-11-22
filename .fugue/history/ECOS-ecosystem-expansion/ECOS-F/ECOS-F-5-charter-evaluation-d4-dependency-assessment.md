# ECOS-F:5 Charter Evaluation — D-4
# Dependency Assessment (CE-4)

## Status

Inter-tranche evaluation deliverable, produced under the ECOS-F:5
Charter Evaluation commission. Read-only: no charter approved, no
tranche opened, no pause lifted. Evidence-backed only.

---

## Dependency Inventory

Every dependency the candidate charter actually invokes, plus
dependencies the ratified ECOS-F:5 definition requires that the
candidate omits.

| # | Dependency | On | Candidate Records It? | Status | Basis |
|---|---|---|---|---|---|
| 1 | Realised model — Register Rev 11, 42 implemented / 1 determined, 426 fields, 259 invariants | ECOS-F (Tranche 4) | Yes | **SATISFIED** | ECOS-F:4 closure act; CP-1 C-1; M-2 verified |
| 2 | CP-1 certification battery (re-executable estate) | ECOS-F (Tranche 4) | Yes (exit condition) | **SATISFIED** | CP-1 achieved; 401-fixture corpus; three providers |
| 3 | V-01 baselines (composition, reference, persistence, equivalence — "the runtime must not regress") | ECOS-F (Tranche 4) | Yes | **SATISFIED** | ECOS-F:4:V-01 ACCEPTED & CLOSED |
| 4 | Successor inputs SI-1..SI-6 | ECOS-F (Tranche 4) | Yes | **SATISFIED** | Reviewed item-by-item in the Opening Readiness Review D-2 |
| 5 | CP-1 battery re-execution at F:5 exit | ECOS-F estate | Yes | **SATISFIED** — the estate exists and is re-runnable | ECOS-F:4:6 certification reports |
| 6 | **G-7 posture amendment** — ADR-0140 D-5 layer-2 interpretation amended by authority act before behaviour work | ECOS-F governance | **No — omitted** | **MISSING** | P-01 D-5 sequencing note 2 (verbatim requirement); candidate never mentions G-7 or ADR-0140 |
| 7 | Milestone M-3 linkage | ECOS-F ratified roadmap | **No — omitted** | **MISSING** | P-01 D-6 (M-3 at end ECOS-F:5); readiness-review condition C-1 |
| 8 | X-12 Estate Policy Pack disposition | ECOS-F governance | Yes (as re-examination) | **SATISFIED as an obligation** — the disposition itself is due at this evaluation | OG-4 determination; readiness-review condition C-3 |
| 9 | SD-1 PostgreSQL standing regression directive | ECOS-F (ECOS-F:2:3 D-11) | Yes ("SD-1 carries forward") | **SATISFIED** — mandatory whenever PostgreSQL-backed verification occurs | prior-tranche reference §Standing Pauses |
| 10 | Three certified persistence providers | ECOS-F (Tranches 2/4) | Implicit | **SATISFIED** | Filesystem, SQLite, PostgreSQL — 42/42 per-class verified (V-01 V-4) |
| 11 | Go toolchain / generation pipeline | External | Implicit | **SATISFIED** | Proven across ECOS-F:3:7..ECOS-F:4:5; zero-correction cohort at 4:4 |
| 12 | Lattice platform binary | External | Explicitly excluded | **N/A** — correctly excluded; no dependency declared | Candidate NOT-in-scope list; roadmap places platform surfaces at ECOS-F:10 |

## Programme-Level Dependency Questions

### ECOS-F

All recorded dependencies on ECOS-F outcomes are satisfied (rows
1–5, 8–10). Two **missing** dependencies exist *within* ECOS-F
governance: the G-7 posture amendment (row 6) and the M-3 / Milestone-CP-2
boundary linkage (row 7). Both are authority acts or authority
records, not execution work.

### ECOS-G

The candidate declares **no dependency on ECOS-G** (Provider
Expansion: Data & Flow — NOT OPENED, deps ECOS-D). Verified correct:
no item of candidate scope consumes data/flow provider capability.
**Status: no dependency — none required.** (`ECOS-A/state/tranche-map.md` tranche frame.)

### ECOS-H

The candidate declares **no dependency on ECOS-H** (Provider
Expansion: Identity & Trust — NOT OPENED, deps ECOS-D). Verified
correct: runtime identity behaviour in F:5 scope operates on the
realised model's identity surfaces, not the ECOS-H trust/federation
provider estate. **Status: no dependency — none required.**

### ECOS-I

The candidate declares **no dependency on ECOS-I** (Plugin
Formalisation & Architecture — 2nd Pass, deps ECOS-E, ECOS-F,
ECOS-G, ECOS-H all closed). Verified correct — and the dependency
runs the other way: ECOS-I requires ECOS-F closed, so F:5 work
contributes to ECOS-I's precondition rather than consuming it.
**Status: no dependency — none required (reverse dependency).**

### External Components

No external dependency is required beyond the already-proven Go
toolchain and the three certified providers (row 11). The lattice
binary is explicitly excluded (row 12). **Status: satisfied / not
applicable.**

## CE-4 Output

```text
ECOS-F      5 SATISFIED · 2 MISSING (G-7 posture amendment;
            M-3/certification-boundary linkage)
ECOS-G      no dependency declared — verified none required
ECOS-H      no dependency declared — verified none required
ECOS-I      no dependency declared — verified none required
            (ECOS-I depends on ECOS-F, not vice versa)
External    satisfied or correctly excluded
```

The two MISSING entries are governance records the redraft must
carry as explicit preconditions; neither is an execution defect.

## End Of D-4
