# ECOS-F Tranche A — Opening Preparation Record

Executed: 2026-11-18
Direction: Tranche A Opening Preparation (Authority session direction)
Nature: Preparation and review. Opens no tranche, ratifies nothing,
executes no work package, performs no repository mutation beyond the
recorded artefacts. Produces the Tranche Open Recommendation for the
Authority's opening act.

Authority basis: ACA-07, ACA-09, ACA-10, ACA-11, RRA-01, ACA-12.

System note: Lattice is an independent system with its own technology
considerations and choices, separate from Chorais and Chord; governance
and execution are linked to the ECOS work stream as Lattice is an output
of ECOS. All technology decisions recorded here bind Lattice only.

---

# 1. Objective Outcomes

## Objective 1 — Review and validate the Technology Selection Analysis Report

**FINDING — report was zero-byte; repopulated; now validated.**

The file `ECOS-F/technology-selection-analysis-report.md` existed at 0
bytes (`wc -c` = 0, 2026-11-18). The "Technology Selection Analysis
Complete" current-state claim was therefore not evidenced on disk.
Consistent with the Authority's standing direction that ECOS-F artefacts
no longer be zero-byte, the report was repopulated in full from the
recorded inputs (WP constraints, repository evidence, architecture
corpus) and is now the analysis of record. Validation outcome recorded
in the report itself: PD-01/PD-02 constraints (Go; filesystem
persistence) validated against the architecture corpus — no conflict;
PD-03/04/05 derived consistently. Three implementation decision points
recorded (TSD-1 module path, TSD-2 identity posture, TSD-3 durability
semantics) — none architectural.

## Objective 2 — Final PD recommendations

**COMPLETE.** PD-01…PD-05 recorded in the Technology Selection Analysis
Report §2–§6:

```text
PD-01  Go
PD-02  Filesystem persistence provider (embedded; no external database)
PD-03  Single static binary — standalone process, local-first
PD-04  Contract-first, table-driven, invariants-as-tests (native go test)
PD-05  Trunk-based, serial work packages, governance-linked commits
```

## Objective 3 — Assemble the proposed Tranche A Charter

**COMPLETE.** `ECOS-F-TRANCHE-A-charter.md` — Status: PROPOSED/DRAFT;
Authority: NOT APPROVED (a charter never authorises its own use).

## Objective 4 — Incorporate ACA-12 Conditions

**COMPLETE.** CC-1…CC-5 incorporated verbatim in charter §5 as tracked,
non-lapsing items, mapped to their executing work packages (CC-2/3/4 →
WP-04; CC-1 → tranche-open adoption; CC-5 → alignment work).

## Objective 5 — Define initial work packages

**COMPLETE.** WP-01…WP-08 defined in charter §7 with dependencies and
the Explicit Exclusions bound as standing pauses (charter TA-R3).

## Objective 6 — Conduct tranche-open review

**COMPLETE — no issue identified.** See §2 below.

## Objective 7 — Tranche Open Recommendation and Implementation Bootstrap Plan

**COMPLETE.** §3 (recommendation + decision) and §4 (bootstrap plan).

---

# 2. Tranche-Open Review (read-only verification)

Preconditions verified against recorded evidence — each cited:

| # | Precondition | State | Evidence |
|---|---|---|---|
| P1 | Architecture complete | MET | ACA-12 A1; ECOS-F-09 §1; ADR-0115–0144 ratified (ECOS-F-01 register) |
| P2 | ADR estate reconciled | MET | ACA-12 A2 (C01/C02/C11/AR-02/AC-08-2/G-2 closed, cited); ACA-08/09/10 records |
| P3 | Authority determinations executed | MET | ACA-12 A3 (ACA-07 D-9/D-10; ACA-09 D-1…D-9; ACA-10 D-1…D-9) |
| P4 | Readiness baseline established | MET | `ECOS-F-09-tranche-a-readiness-baseline-2026-11.md` (READY-STATE REGISTER CLEAN) |
| P5 | Readiness verdict terminal | MET | ACA-12: READY WITH CONDITIONS, conditions charter-bound (§CC-1…CC-5) |
| P6 | Technology selection analysis complete and validated | MET | Technology Selection Analysis Report (repopulated + validated this record) |
| P7 | Repository created | MET | `~/dev/lattice` exists (Go-standard `.gitignore`; no source — implementation not commenced) |
| P8 | No implementation work commenced | MET | Lattice repository contains no `go.mod`, no source files |
| P9 | Charter assembled with conditions | MET | `ECOS-F-TRANCHE-A-charter.md` §5 |
| P10 | No active-tranche contradiction | MET | No active tranche in the ECOS state domain (`.fugue/state/` check 2026-11-18: active-tranche markers exist only for unrelated programmes — adr-skills, adr-gov, fm-m5) |
| P11 | Opening authority present | MET | ACA-07 D-10 (granted, recorded, unexercised); unaffected through ACA-12 |
| P12 | Charter approval + verbatim A2/A3 grants | PENDING-DECISION | Resolved at the tranche-open act (interview + verbatim grants per tranche-open discipline) — the only queued item; it is the opening act itself, not a blocker to recommending opening |

Standing pauses carried into the tranche (from charter §4, TA-R3):
Discovery, Understanding, Governance Runtime, Collections,
Relationships, Federation, Mesh, Placement, Recovery, Background
Processing — binding until the assertion persistence path is proven.

**Review verdict: no issue identified.** One item queues to the opening
act by design (P12).

---

# 3. Tranche Open Recommendation and Decision

## Recommendation

```text
TRANCHE OPEN RECOMMENDATION: OPEN
```

Tranche A is recommended to open under ACA-07 D-10 authority with the
proposed charter, immediately upon the Authority's opening act.

## Decision

```text
TRANCHE OPEN DECISION: RECOMMENDED OPEN — AWAITING AUTHORITY ACT
```

This record performs no authority act. The opening act (verbatim A2
grant confirming ACA-07 D-10 + ACA-12, charter approval, A3 disposition
of P12) executes the governed tranche-open and creates the authoritative
active-tranche state, tranche records, and results directory.

## Implied scope confirmation

On opening, the charter becomes the charter-of-record inputs for the
tranche session log and DECOR; the explicit exclusions become standing
pauses recorded at activation.

---

# 4. Implementation Bootstrap Plan

## 4.1 Repository Bootstrap Actions (WP-01 scope — listed; executed at tranche-open)

Target: `~/dev/lattice` (independent repository; no Fugue machinery).

```text
BA-1  Create directory skeleton:
        cmd/lattice/            — binary entrypoint (PD-03)
        internal/               — non-exported implementation packages
        internal/record/        — canonical record types (WP-04 target)
        internal/store/         — persistence provider interface (WP-05)
        internal/store/fs/      — filesystem provider implementation (WP-05)
        internal/contract/      — contract validation (WP-07)
        contracts/              — generated contract artefacts + provenance
        docs/                   — implementation notes pointing to ECOS-F
                                  governance records by path+locator
        tests/                  — per-WP test packages (WP-07/WP-08)
BA-2  Preserve the Go-standard .gitignore (already present).
BA-3  Record the VCS remote (resolves TSD-1 module path) — Authority
      input required; default proposal: module path `lattice` until a
      remote exists.
BA-4  README: one-paragraph system statement (Lattice = independent
      knowledge fabric implementation; governance lineage ECOS-F) with
      pointers to the ADR estate by path.
```

## 4.2 Work Package Execution Order

```text
WP-01 → WP-02 → WP-03 → WP-04 → WP-05 → WP-06 → WP-07 → WP-08
(serial; TA-R4; each closes with record + passing tests)
```

Key WP mechanics:

```text
WP-02  defines: contract representation (Go types + provenance header),
       generation approach (deterministic regeneration gate per PD-05),
       error taxonomy (fail-closed vs degrade type-distinguishable per
       ACA-10 D-5).
WP-04  generates canonical record contract types from ADR-0140; outputs
       feed F-4/F-F (CC-2), G-3 crosswalk (CC-3), and surface D2-5
       naming flags (CC-4).
WP-05  implements the provider against PSU-002 posture: versioned
       records (Record Versioning, L311), explicit concurrency control
       (Concurrency Control, L367), mutability only where the record
       class permits (Mutability, L256), transactional writes (L124);
       durability semantics explicit and testable (TSD-3).
WP-06  proves the path: create → persist → read back → restart re-read.
WP-07  validates schema conformance + doctrine invariants
       (records never confer authority — ADR-0141 AF-04; no unguarded
       destroy path; fail-closed/degrade type separation).
WP-08  executes the integration suite on a real filesystem store in a
       temp directory; results recorded to the tranche results location.
```

## 4.3 Results Location

```text
ECOS-F history root, Tranche A directory (created at tranche-open):
  ECOS-F/Tranche-A/           — session log, DECOR, WP records
  ECOS-F/Tranche-A/results/   — WP-08 test execution records
```

(The exact directory name is confirmed at the tranche-open act per the
programme's naming convention.)

## 4.4 Exit Gate

The tranche exits when §8 Success Criteria SC-1…SC-5 of the charter are
met — chiefly: the assertion persistence path proven end-to-end with
contract validation and integration tests passing, and all CC-1…CC-5
addressed. The explicit exclusions lift only for successor tranches;
nothing in this tranche builds them.

## 4.5 Independence Statement

The bootstrap creates no dependency from Lattice to Chorais or Chord
code, modules, services or runtimes. Governance lineage flows one way:
Lattice implementation cites ECOS-F governance records; ECOS-F governance
references Lattice as its implementation target. Where Chorais is
Go-based, that is coincidental: shared libraries and shared builds are
excluded by charter ruling TA-R2.

---

# 5. Artefacts Produced

```text
ECOS-F/technology-selection-analysis-report.md      — repopulated (was 0 bytes); PD-01…05
ECOS-F/ECOS-F-TRANCHE-A-charter.md                  — proposed charter (DRAFT)
ECOS-F/ECOS-F-TRANCHE-A-opening-preparation-record.md — this record
```

No other file was created or modified. No work package was executed. No
repository mutation occurred beyond the ECOS-F records listed above.

## Opening-Act Resolution Annotation (2026-11-18)

```text
P12 (the only non-MET precondition) RESOLVED at the tranche-open act:

  A2 (verbatim): ECOS-F TA-01 D-2 — "The Authority hereby opens: ECOS-F
     Tranche A."
  A3 (verbatim): ECOS-F TA-01 D-4 — "The proposed Tranche A Charter is
     approved." (CC-1…CC-5 mandatory conditions)

Tranche A OPENED 2026-11-18 (DECOR-ECOS.7). Records:
ECOS-F/Tranche-A/ (session log, DECOR, open summary, results). Execution
record: ECOS-F/ECOS-F-TA-01-tranche-a-opening-execution-record.md.
```

This annotation is addendum-only; §2–§4 above are preserved unaltered as
the pre-opening state of record.

## End Of Opening Preparation Record
