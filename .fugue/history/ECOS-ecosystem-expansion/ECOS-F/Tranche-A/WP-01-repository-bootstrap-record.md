# WP-01 — Repository Bootstrap Record

```text
Tranche:    ECOS-F Tranche A (DECOR-ECOS.7)
Executed:   2026-11-18
Authority:  TA-01 D-6 (WP-01 authorised immediately); bootstrap plan §4.1
            (opening preparation record) binds execution to tranche-open
Target:     ~/dev/lattice (independent repository; no Fugue machinery — TA-R2)
Status:     CLOSED — actions executed; no tests applicable (structure-only WP)
```

---

## Actions Executed

### BA-1 — Directory skeleton — EXECUTED

```text
cmd/lattice/            created — binary entrypoint (PD-03)
internal/               created
internal/record/        created — canonical record types (WP-04 target)
internal/store/         created — persistence provider interface (WP-05)
internal/store/fs/      created — filesystem provider (WP-05)
internal/contract/      created — contract validation (WP-07)
contracts/              created — generated contract artefacts + provenance
docs/                   created — implementation notes citing ECOS-F records
tests/                  created — per-WP test packages (WP-07/WP-08)
```

### BA-2 — .gitignore preserved — CONFIRMED

The pre-existing Go-standard `.gitignore` (588 bytes) is untouched.

### BA-3 — VCS remote recorded (TSD-1 evidence) — RECORDED; DECISION OPEN

```text
Remote:   origin = git@github.com-fig:chorais/lattice.git (fetch/push)
Branch:   main, tracking origin/main
TSD-1:    Module path decision remains AUTHORITY-GATED at WP-03.
Evidence: a remote now exists (the bootstrap plan's "until a remote exists"
          default condition is superseded by recorded evidence).
Evidence-based candidate paths (not decided):
          - "lattice" (bootstrap-plan default proposal)
          - "github.com/chorais/lattice" (remote-derived convention; the
            "github.com-fig" host is an SSH alias — the canonical host is
            presumed github.com, unverified)
Authority input is required at WP-03; no module path is applied by WP-01.
```

### BA-4 — README — EXECUTED

`README.md` created: one-paragraph system statement (Lattice = independent
knowledge fabric implementation; governance lineage ECOS-F) with pointers to
the ECOS-F governance records by path (charter, session log, DECOR, ADR
estate, PSU set, IA set) and the WP-01 layout. No Fugue machinery, no
Chorais/Chord dependency, no build surface (TA-R2).

---

## Independence Verification

- No Go module file, no imports, no shared code with Chorais/Chord — none
  exists to share (P8 held).
- Governance references flow one way: Lattice records cite ECOS-F paths;
  no ECOS-F record depends on Lattice code.
- Standing pauses honoured: no excluded surface scaffolded or stubbed
  (TA-R3) — the skeleton contains no Discovery/Understanding/Governance
  Runtime/Collections/Relationships/Federation/Mesh/Placement/Recovery/
  Background Processing surfaces.

## Work-Package State After WP-01

```text
WP-01  CLOSED (this record)
WP-02  next — Contract Strategy (depends on WP-01 — satisfied)
WP-03  pending — Go Module Bootstrap (TSD-1 authority input required)
WP-04…WP-08  pending (serial order, TA-R4)
```

## End Of WP-01 Record
