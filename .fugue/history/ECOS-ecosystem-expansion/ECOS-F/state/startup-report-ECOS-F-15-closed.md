# Fugue Startup Report — ECOS (ECOS-ecosystem-expansion)

> Working-state artefact (Priority-1 state domain: `.fugue/state/ecos/`).
> Generated 2026-12-09 by fugue-startup v1.3 following receipt of
> AUTHORITY-ECOS-F-16-OPENING-01 (Tranche-16 Opening Act, received in-session).
> Supersedes the 2026-12-03 F:15-era copy (working state, regenerable).

## Summary

The ECOS programme stands at **OPEN · INTER-TRANCHE**. ECOS-F:15 (Lattice
Realisation Validation) is **COMPLETE · ACCEPTED · RECONCILED · CLOSED**
with the accepted determination **LATTICE REALISED WITH CARRIED ITEMS**
(S13 disposition §248; RECONCILIATION-01 + TRANCHE-CLOSURE-01 §249). The
Tranche-15 preservation commit was executed per PRESERVATION-01 (§250) in
both repositories of the preservation boundary. The Authority has now
issued **AUTHORITY-ECOS-F-16-OPENING-01**, opening ECOS-F:16
(Operationalisation, Applications & Successor Validation) with the
tranche question *How is the realised system operationalised, used,
extended, deployed and integrated into real environments?* The next state
transition is the ECOS-F:16 opening execution (`fugue-tranche-open`), with
the Tranche-15 closure-state recording (`fugue-tranche-closure`) still
outstanding as a pending mechanic.

## Evidence Sources

1. `.fugue/state/ecos/active-tranche.md` — status updates §247–§250:
   S13 commission/execution/acceptance; RECONCILIATION-01 +
   TRANCHE-CLOSURE-01 accepted (ECOS-F:15 COMPLETE · ACCEPTED ·
   RECONCILED · CLOSED; ECOS-F:16 AUTHORISED TO COMMENCE);
   PRESERVATION-01 accepted; G-12 preservation commit executed with
   commit hashes of record (`chorais` = `16011025cf00…`,
   `lattice` = `c071e980301b…`).
2. `AUTHORITY-ECOS-F-16-OPENING-01` — received verbatim in-session from
   the Authority (Tranche-16 Opening Act + Tranche Startup Checklist
   T16-X1..X5 + workstream acceptance criteria AC-WSF-1..7,
   AC-LRV2-1..10, AC-WSS-1..10). **Not yet filed in the history root** —
   filing belongs to the opening execution.
3. `.fugue/state/ecos/tranche-map.md` — addenda terminate at the F:15
   LRV estate (`:15-lrv-a1-realisation` heading range); no F:16 entries.
4. `.fugue/programmes/INDEX.md` — ECOS row (OPEN · ACTIVE-TRANCHE
   section) still carries the refresh-170 F:15-ACTIVE posture. Registry
   is derived state; the state domain is authoritative. Discrepancy
   reported, not self-healed; refresh proposed at the opening acts.
5. History root
   `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` — F:15 authority
   acts filed (LRV-S13-DISPOSITION-01, LRV-RECONCILIATION-01,
   TRANCHE-CLOSURE-01, PRESERVATION-01); **no**
   `active-tranche-ECOS-F-15-closed.md`, **no** Tranche-15
   `closure-record.md` / `TRANCHE_CLOSE_SUMMARY.md` — F:15 closure-state
   recording (fugue-tranche-closure) not yet executed.
6. Programme state domain governance artefacts: `programme-decor.md`,
   `programme-inputs.md`, prior-tranche records, F:14-era opening
   artefacts.

## Current Initiative

**ECOS (ECOS-ecosystem-expansion)** — the only programme with live
session activity; state domain `.fugue/state/ecos/` updated through
2026-12-09 (§250). No dormancy marker exists
(`.fugue/state/ecos/programme-dormancy.md` absent) — the programme is
not dormant (Known, direct evidence).

## Current Tranche

- **ECOS-F:15 — CLOSED** (Known). Fact chain: S13 accepted (§248) →
  RECONCILIATION-01 + TRANCHE-CLOSURE-01 accepted (§249) → PRESERVATION-01
  accepted, commit executed (§250). Determination of record: LATTICE
  REALISED WITH CARRIED ITEMS.
- **ECOS-F:16 — AUTHORED, NOT YET OPENED** (Known). Evidence: the
  opening act (in-session); no F:16 DECOR, no F:16 opening records, no
  F:16 entries in the tranche map, no registry row. Fugue-startup does
  not open tranches — the opening is `fugue-tranche-open` work under the
  Authority's act.

## Tranche Lifecycle State

- F:15: **CLOSED** at the authority level; **closure-state recording
  pending** at the Fugue machinery level (stale live marker remains in
  the state domain — retirement is a closure/opening act, F:13→F:14
  precedent).
- F:16: **AUTHORISED / PENDING OPENING** (inter-tranche → active-tranche
  transition not yet performed).

## Open Decisions

1. **Sequencing of the two pending mechanics:** F:15 closure-state
   recording vs. F:16 opening — Authority to direct order (session-log
   §249 lists both as strictly Authority-driven).
2. **T16-X checklist verification:** all five checklist groups are
   evidence-supported (see Checklist Verification below) but formal
   check-off belongs to the opening execution.
3. **Workstream sequencing:** WS-F / LRV2 / WS-S initial ordering
   ("Initial sequencing agreed") to be settled in the F:16 opening.
4. Carried-item routing (FRA-D3 destinations) remains pending
   re-commissioning inside F:16.

## Risks

- **Stale live marker:** `.fugue/state/ecos/active-tranche.md` still
  carries the F:15 record — expected pending-state, not a contradiction;
  must be retired only by a closure/opening act.
- **Registry divergence:** INDEX.md row vs. state domain — derived-only;
  report + refresh at opening acts; never silently self-healed.
- **Unfiled act:** AUTHORITY-ECOS-F-16-OPENING-01 exists only in-session
  until filed; opening execution must file it verbatim first.
- **Foundation re-litigation risk** if F:16 work proceeds without the
  accepted-foundations posture recorded in its DECOR.
- No known blockers to the opening itself: preservation baseline is
  clean and snapshotted; working trees were clean at the §250 commits.

## T16-X Startup Checklist — Evidence Position (startup observation; formal verification belongs to fugue-tranche-open)

| Check | Evidence position |
|---|---|
| X1 Baseline Preservation | Closure recorded (§248/§249); preservation commit recorded (§250) with hashes (chorais `16011025…`, lattice `c071e980…`); canonical corpus CAN-1..CAN-12 carried (FRA-D8/S13). MET |
| X2 Foundational Reference Set | RTM-1..RTM-6 accepted (§243); CEM-D1..D3 accepted (§245); BUILD-REALISATION-01 accepted (§246); S13 determination recorded (§248). MET |
| X3 Workstream Registration | WS-F / LRV2 / WS-S transferred as successor workstreams (TRANCHE-CLOSURE-01 §249; RECONCILIATION-01 CF-1..CF-3); LRV2 commission of future-preparation posture filed (§207). Formal registration + sequencing = opening act. PARTIALLY MET (machinery-level) |
| X4 Successor Boundaries | Clean-room posture recorded (TRANCHE-CLOSURE-01 §249); operational assumptions + governance inheritance (thirteen foundations) recorded in the opening act. MET at act level; to be restated in F:16 DECOR |
| X5 Documentation Baseline | Canonical examples indexed (CAN-1..12); journeys indexed (10 journeys, FRA); evidence lineage indexed (J-1..J-15 journal structure of record; RTM-1..6); build process indexed (`docs/developer-build-guide.md`, make targets — BUILD-REALISATION-01). MET |

## Confidence

**Confidence Score: 90 · Level: HIGH**

Multiple authoritative artefacts agree (state domain §247–§250, filed
closure acts, preservation hashes, absence of F:16 machinery artefacts);
no contradictions within programme records. Two known divergences are
explicitly non-contradictory pending-state items (stale live marker;
stale derived registry row), both scheduled for resolution by the
opening/closure acts.

Uncertainties:
- Sequencing of closure-state recording vs. F:16 opening (Authority
  decision, not resolvable from evidence).
- The opening act's in-session status: content is Known; filed locator
  is Unknown until filed.
