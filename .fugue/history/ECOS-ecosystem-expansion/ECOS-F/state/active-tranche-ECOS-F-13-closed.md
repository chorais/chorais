# Active Tranche — ECOS-F:13

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-13-Integration-Hardening-and-Certification/session-log.md`

Status: ACTIVE
Tranche: ECOS-F:13
Megatranche/Branch: ECOS-F
Formal name: Integration, Hardening and Certification (act header + AD-13-OPEN-1)
Opened: 2026-12-02
Authority grants:
  A1 pause lifts: none required — the act lifts no pause (§9 restates the Thirteen Standing Pauses as binding); all thirteen standing pauses carried forward UNLIFTED.
  A2 opening authorisation (verbatim, act AD-13-OPEN-1 + AD-13-OPEN-2 + Final Determination): "The Authority opens: ECOS-F:13 Integration, Hardening and Certification." / "Status becomes: ECOS-F:13 OPEN CONFORMANCE IN PROGRESS." / "Accordingly: ECOS-F:13 OPEN CONFORMANCE IN PROGRESS. The programme transitions from: Architecture Determination to: Architecture Conformance and Certification. AUTHORITY-ECOS-F-13-OPENING-01 ISSUED." (Effect: EFFECTUAL UPON ISSUE.)
  A3 precondition decisions: none required — the F:13 Entry Condition was SATISFIED by the predecessor closure act (AD-CLOSE-12-4; FE-1..FE-4, RF-CLOSE-12-9); all entry preconditions observed MET with documentary evidence (session-log §3); the Phase-2.5 queue was empty.
DECOR anchor: DECOR-ECOS.F-13 (ECOS-F:13 Tranche Activation)
Charter provenance: TIER-3 (AUTHORITY-ECOS-F-13-OPENING-01 is the mandate; session-log.md is the charter-of-record. Lifecycle gap: ECOS-F:12 closed without a successor charter — no SUCCESSOR_TRANCHE_CHARTER.md in the Tranche-12 records directory, verified by directory listing 2026-12-02; same precedent as the ECOS-F:9/:10/:11/:12 openings.)
Predecessor: ECOS-F:12 — CLOSED 2026-12-01 (COMPLETE · CLOSED · ARCHIVE READY; Lattice 1.0 ARCHITECTURALLY COMPLETE — AD-CLOSE-12-6; F:13 ENTRY CONDITION SATISFIED — AD-CLOSE-12-4); evidence: `ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/AUTHORITY-ECOS-F-12-CLOSURE-REVIEW-01.md` §Final Determination; inter-tranche reference `.fugue/state/ecos/prior-tranche.md`
Location (programme records): `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-13-Integration-Hardening-and-Certification/`
Results location: `tests/results/ECOS/ECOS-F/Tranche-13-Integration-Hardening-and-Certification/`

## Entry Preconditions (five-state)

| # | Precondition | State | Evidence / Resolution (A3) |
|---|---|---|---|
| EP-1 | Predecessor tranche closed COMPLETE/ACCEPTED | MET | `ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/AUTHORITY-ECOS-F-12-CLOSURE-REVIEW-01.md` §Final Determination (ECOS-F:12 COMPLETE · CLOSED · ARCHIVE READY; AD-CLOSE-12-5..8); F:13 ENTRY CONDITION SATISFIED (AD-CLOSE-12-4; FE-1..FE-4 accepted RF-CLOSE-12-9); `.fugue/state/ecos/prior-tranche.md` §Closure Posture |
| EP-2 | Mandate, scope and non-goals available (TIER-3 substitute for charter) | MET | AUTHORITY-ECOS-F-13-OPENING-01 §2 (AD-13-OPEN-1/AD-13-OPEN-2), §3 (Tranche Purpose), §4 (AD-13-OPEN-3), §5 (Objectives), §6 (Mandatory Inputs), §7 (Non-Scope), §8 (Deferred Concern Position), §9 (Standing Constraints), §10 (F13-R-1..R-4), §11 (SD-13-OPEN-1/2), §12 (Success Criteria); Addendum §13..§17 (EG-13-A..EG-13-H exit gates). Documentary substitutes consumed as planning evidence: ADR-0145..ADR-0150 (Ratified — AUTHORITY-ADR-CONVERGENCE-REVIEW-01 AD-CONV-4..9); F:13 entry estate `ECOS-F-12-8-d4-f13-entry-estate.md`; deferred-concern disposition `ECOS-F-12-8-d3-deferred-concern-disposition.md` (D-1..D-5, D-1 EMPTY) |
| EP-3 | Opening authority act issued and filed | MET | AUTHORITY-ECOS-F-13-OPENING-01 (with Addendum, one file) EFFECTUAL UPON ISSUE; filed verbatim this session at `ECOS-F/AUTHORITY-ECOS-F-13-OPENING-01.md`; session-log header records receipt, body unmodified |
| EP-4 | Programme state domain clean for activation | MET (documented resolution) | `active-tranche.md` found stale — still recorded ECOS-F:12 ACTIVE although AUTHORITY-ECOS-F-12-CLOSURE-REVIEW-01 (EFFECTUAL UPON ISSUE, 2026-12-01) had closed F:12. Lifecycle gap: the closure act was issued in-session but working-state retirement had not been executed before the F:13 opening. Not a live contradiction — the closure act unambiguously closes F:12. Resolution (lossless, verbatim — ECOS-F:11 closure precedent): `active-tranche.md` → `ECOS-F/state/active-tranche-ECOS-F-12-closed.md`; `tranche-decor.md` → `tranche-decor-ECOS-F-12-closed.md`; `tranche-open-report.md` → `tranche-open-report-ECOS-F-12-closed.md`; `prior-tranche.md` → `prior-tranche-ECOS-F-11-superseded.md`. No `programme-dormancy.md`. INDEX refresh-126 (latest, 2026-12-01) recorded ECOS-F:12 ACTIVE — superseded by this refresh-127 write point. Finding recorded in session-log §3 EP-4, `tranche-open-report.md` §Contradictions Surfaced and the tranche-map addendum. |
| EP-5 | Single-active-tranche rule satisfiable; planning baseline available | MET | Exactly one active tranche (ECOS-F:13) after the EP-4 retirement; planning baseline reconstructed from the opening act + Addendum, the ratified convergence estate, the F:13 entry estate, the closure act and the preserved F:12 working-state files |

**Documented startup-state substitution.** `.fugue/state/startup-report.md`
does **not** exist (verified 2026-12-02). Per the documented-substitution
precedent (ECOS-CORE opening; ECOS-F:8 opening §3; ECOS-F:9 opening §3;
ECOS-F:10 opening §3; ECOS-F:11 opening §3; ECOS-F:12 opening §3), current
state was reconstructed from `.fugue/state/ecos/tranche-map.md` (:12-opening
addendum), `.fugue/state/ecos/prior-tranche.md`, `.fugue/programmes/INDEX.md`
(refresh 126, 2026-12-01), the ECOS-F:12 closure records and the ratified
convergence estate. The startup-agreement confidence signal is **not
claimed**. Substitution recorded here and in `tranche-open-report.md`.

## Standing Pauses Carried Forward

- All thirteen standing pauses remain **UNLIFTED** (ECOS-F:12 closure
  determination RF-CLOSE-12-11; `.fugue/state/ecos/programme-decor.md`
  §Constraints P-CON-01 enumerates the canonical thirteen — ADR-RX-01;
  cluster execution/activation authority ungranted; xm8 freeze; HITL-3
  sentinel; O-R10; certified-surface requirement AD-ECOS-D-5-CS-01;
  byte-identity; six-peer-root; protected areas `docs/adr/`·`docs/design/`·
  `docs/architecture/`; SD-1 PostgreSQL directive; TA-01 D-7 sharding;
  ADR-0137 snapshot/preservation; IA-01 concurrency). None lifted by this
  opening (A1: none required — the act lifts no pause; §9 restates the
  thirteen pauses as binding). Routing ≠ lift. SP-4 binds any
  F:13-realised observability surface; RC-11-1..RC-11-3 bind any
  Store-semantics change.

## Authority Context (FM-M3 — informational)

- The act's own framing is captured in the authoritative act and mirrored
  in DECOR §Design/§Constraints: conformance/hardening/certification
  posture (act §3 — explicitly NOT determine/invent/reopen architecture);
  governing principle AD-13-OPEN-3 ("F:12 Determines. F:13 Conforms.");
  six tranche objectives (act §5); mandatory inputs (act §6); explicit
  non-scope (act §7); deferred-concern position (act §8 — D-3 candidates
  NOT activated); standing constraints (act §9); initial risk register
  F13-R-1..R-4 with required responses (act §10); exit gates EG-13-A..H
  (Addendum §14); successor direction SD-13-OPEN-1/2
  (AUTHORITY-ECOS-F-13-1-COMMISSION-01 — Conformance and Hardening
  Assessment). The convergence doctrine layer ADR-0145..ADR-0150 is the
  preferred retrieval target (AD-CONV-3/AD-CONV-11; F13-R-4). No
  additional authority context was captured beyond the act and its cited
  predecessor evidence.

## Transition Confidence

Score: 50 (MEDIUM)
Reason: explicit predecessor closure (COMPLETE · CLOSED · ARCHIVE READY;
F:13 Entry Condition SATISFIED) +15; verbatim authority grants complete
+10; all entry preconditions MET with evidence (EP-4 staleness resolved
losslessly, not silently) +15; consistent lineage (act ↔ AUTHORITY-
ECOS-F-12-CLOSURE-REVIEW-01 ↔ AUTHORITY-ADR-CONVERGENCE-REVIEW-01 ↔
F:13 entry estate ↔ map/INDEX refresh chain) +10; documentary substitutes
richer than the F:12 case (ratified convergence doctrine layer
ADR-0145..ADR-0150; EG-13-A..H exit gates; explicit F:13 entry estate
FE-1..FE-4) +10; TIER-3 no-charter −10 applied per the no-charter signal.
Startup-state agreement signal NOT claimed (`.fugue/state/startup-report.md`
absent — documented-substitution precedent, ECOS-F:8..F:12 lineage).
No negative signals beyond the recorded charter gap.
