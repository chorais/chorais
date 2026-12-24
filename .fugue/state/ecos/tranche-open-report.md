# Tranche Open Report — ECOS-F:18

Authoritative Fugue opening report for ECOS-F:18 — Trust, Secure Service
Exposure & Distributed Registry Foundations. Opened 2026-12-24 under
AUTHORITY-ECOS-F-18-OPENING-01 (ISSUED / OPERATIVE) with four companion
instruments and one binding supplement. Authoritative programme record:
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-18-Trust-Service-Registry/session-log.md` §1.
Predecessor report preserved losslessly at
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/tranche-open-report-ECOS-F-17-closed.md`.

## 1. Transition Summary

ECOS-F:17 CLOSED 2026-12-24 (GREEN WITH CARRIED SUCCESSOR OBLIGATIONS;
chained closure accepted at `16836734`). ECOS-F:18 OPENED 2026-12-24 by
verbatim recording of the consolidated Authority issuance package
(OPENING-01 + Security & Identity Addendum + Distributed Registry
Addendum + 26-gate Checklist + Minimum Secure-Service Contract Direction)
and the CLI Security & Test-Isolation Assessment supplement, followed by
the state-lane transition: F:17 active state archived through dated
supersession (`*-ECOS-F-17-closed.md`, `prior-tranche-ECOS-F-16-superseded.md`),
new F:18 active state written. F18-0 (architecture, contracts and design)
is the ONLY released phase; F18-1..F18-5 RESERVED pending separate
Authority release of each. Entry conditions ENT-01..ENT-10 verified 10/10.

## 2. Evidence Sources

- **Governing predecessor evidence (OPENING-01 §1):** WS-G final closure `0a258bbe`; ECOS-F:17 final closure `717120cd`; F:17 Authority review `16836734` (HEAD at receipt).
- **Recorded instruments (verbatim, this opening):** `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-18-*/` (six instrument directories + ISSUANCE-PACKAGE-RECEIPT-01).
- **F:17 closure records:** `AUTHORITY-ECOS-F-17-FINAL-TRANCHE-CLOSURE-AND-F18-TRANSITION-01/`, `Tranche-17-Applications-Trust/AUTHORITY-REVIEW-ECOS-F-17-FINAL-CLOSURE-RECEIPT-01.md`, WS-G closure `AUTHORITY-ECOS-F-17-WSG-FINAL-WORKSTREAM-CLOSURE-01/`.
- **Accepted P5-D design:** `Tranche-17-Applications-Trust/SCD-D1..D10` (CF-1/CF-2 families, wire spec, trust seams TS-1..4, seven forward gates).
- **Accepted Distributed Registry ADRs:** `docs/adr/ADR-0151..0159-*.md` (all Accepted) + CONV-01..05 (ADR-0145..0149) + foundational ADR-0100/0101/0103/0104.
- **WS-S scoping (F:15):** foundation constraint + attest-never-grant + retrofit-prevention; WS-B-3 M-B3-1..6 PASS.
- **Standing pauses:** `CHORAIS-MVP-ER-01/...P-D1-STANDING-PAUSE-INVENTORY-01.md`.
- **Read-only inspections (design inputs, no writes):** Lattice codebase (13 cmd/ commands, SDK facade, existing auth surface, registry/family contracts) and Chorais corpus — inspection reports ground F18-D1..D9 and CLI-SEC-D1..D7.

## 3. Authority Grants (of record)

- **A2 opening authorisation:** OPENING-01 §1 — "The Authority accepts the completed ECOS-F:17 closure and authorises the opening of ECOS-F:18." Disposition: OPEN ECOS-F:18 / AUTHORISE F18-0 DESIGN AND PLANNING ONLY / STOP AT AUTHORITY REVIEW. Package operative upon receipt, subject to entry conditions; no further routine Authority decision needed.
- **Companion grants:** Security & Identity Addendum (BINDING); Distributed Registry ADR & Interoperability Addendum (BINDING); 26-gate Opening Acceptance Checklist (BINDING); Minimum Secure-Service Contract Direction (BINDING design direction); CLI Security & Test-Isolation Assessment (BINDING F18-0 supplement).
- **A1 pause lifts:** none required — thirteen standing pauses remain UNLIFTED; none names ECOS-F:18 or tranche-opening; PATH-01 pause-gating binds.
- **A3 precondition decisions:** the OPENING-01 §2 entry-condition table (ENT-01..ENT-10) replaces the draft-charter EP mechanism; all ten VERIFIED (no material failure → the entry failure rule did not fire and the opening proceeded directly).

## 4. Entry Conditions (ENT-01..ENT-10 — per OPENING-01 §2)

All ten MET with exact evidence — see `active-tranche.md` §Entry Conditions table and session-log §1. Anchors: ENT-01 `717120cd` 12/12; ENT-02 `0a258bbe` 10/10; ENT-04 Lattice `d50c2f8` == `ecos-f17-wsg-accepted-preservation-baseline`; ENT-08 thirteen pauses UNLIFTED; ENT-09 HEAD `16836734` (main), tracked tree clean, 21 pre-existing scratch entries preserved; ENT-10 no conflicting Authority act.

## 5. Governance Rulings Recorded

DECOR-ECOS.F-18 rulings R-18-1..R-18-10 of record at
`Tranche-18-Trust-Service-Registry/DECOR.md`: R-18-1 security-first sequencing; R-18-2 no test-mode authority bypass (fail closed); R-18-3 ADR-faithful registry; R-18-4 Identity=Declared/Attribution=Recorded/Authority=Governance-Evaluated; R-18-5 storage separation; R-18-6 no implicit impersonation; R-18-7 P5-D/P5-R boundary; R-18-8 design-only release with independent phase gates; R-18-9 mandatory carry-forward; R-18-10 ECOS-G/H/I/J and RC boundaries preserved.

## 6. Carry-Forward Routing (summary)

WS-S F:15 remit → WS-S design (F18-1/F18-2) · WS-I ratified charter → WS-I design (F18-4) · P5-D → P5-R realisation path (gated on MSS contract) · P5-R → F18-3 after separate MSS acceptance · ISR-1..5 → WS-S requirements · CF-PFR-1 → WS-S + Pathfinder · DR-1..10 → WS-I · DP-6/DP-10 → successor documentation/security-federation obligations · DP-4 → future documentation · X-5/X-6/G1 → reserved DECOR · CF-WSG-4/5 → standing · MVP successors (R-33/R-34, WS-8/WS-10) → preserved without activation · thirteen pauses → UNLIFTED. Full register with source/status/destination/dependency/acceptance evidence: F18-D7.

## 7. Contradictions

- **SUCCESSOR_TRANCHE_CHARTER.md (DRAFT · NOT APPROVED)** was the F:16 closure's draft successor charter; the issued OPENING-01 supersedes it where they differ (established pattern from F:17). The draft is referenced, not applied; charter provenance of record is TIER-1 instrument-as-charter-authority.
- **F:17 session-log is closed; §76 is additive-only** — the F:18 opening cross-reference does not reopen F:17 records; the F:18 lane owns all new records.
- **Draft-stage documents** ("Reserved Security and Identity Addendum"; "Proposed WS-I Amendment") were superseded by Instruments 2 and 3 respectively; lineage recorded in ISSUANCE-PACKAGE-RECEIPT-01 §4 so no pre-issuance text is lost.
- No material contradiction with the accepted F:17 closure evidence was found; ENT-10 VERIFIED.

## 8. Transition Confidence

- **Charter provenance:** HIGH — instrument-as-charter-authority recorded verbatim; no invented charter text.
- **Entry conditions:** HIGH — all ten anchored to recorded commits and repo state.
- **State-lane transition:** HIGH — archive naming follows the established convention; historical records preserved losslessly through dated supersession; no rewrite of historical status records.
- **Design grounding:** HIGH for F18-0 inputs — two read-only inspections captured the Lattice auth surface (PS-3/PS-4, operator authority records, Layer-A gate, declared identity), registry architecture (ADR-0151..0159, 9 family contracts, register.yaml r18) and CLI/test estate (13 commands, ~1,773 tests, subprocess tests, WS_D_LLM_* isolation risk); these ground F18-D1..D9 and CLI-SEC-D1..D7 without modifying any product surface.
- **Residual uncertainty:** LOW-MEDIUM — design deliverables must classify inherited obligations without inventing ownership (OWNER DESIGNATION PENDING where unknown), and unresolved ADR implementation choices must be explicitly dispositioned rather than silently resolved.

## 9. Artefacts Created By This Opening

| Artefact | Location |
|---|---|
| OPENING-01 verbatim receipt + package receipt | `ECOS-F/AUTHORITY-ECOS-F-18-OPENING-01/` |
| Security & Identity Addendum verbatim receipt | `ECOS-F/AUTHORITY-ECOS-F-18-SECURITY-AND-IDENTITY-ADDENDUM-01/` |
| Distributed Registry Addendum verbatim receipt | `ECOS-F/AUTHORITY-ECOS-F-18-DISTRIBUTED-REGISTRY-ADR-AND-INTEROPERABILITY-ADDENDUM-01/` |
| Checklist verbatim receipt | `ECOS-F/AUTHORITY-ECOS-F-18-OPENING-ACCEPTANCE-CHECKLIST-01/` |
| MSS Direction verbatim receipt | `ECOS-F/AUTHORITY-ECOS-F-18-MINIMUM-SECURE-SERVICE-CONTRACT-DIRECTION-01/` |
| CLI-SEC Assessment verbatim receipt | `ECOS-F/AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01/` |
| Session log §1 | `Tranche-18-Trust-Service-Registry/session-log.md` |
| DECOR-ECOS.F-18 | `Tranche-18-Trust-Service-Registry/DECOR.md` |
| Tranche open summary | `Tranche-18-Trust-Service-Registry/TRANCHE_OPEN_SUMMARY.md` |
| State archives (4) | `ECOS-F/state/{active-tranche-ECOS-F-17-closed, tranche-decor-ECOS-F-17-closed, tranche-open-report-ECOS-F-17-closed, prior-tranche-ECOS-F-16-superseded}.md` |
| New state (4) | `.fugue/state/ecos/{active-tranche, prior-tranche, tranche-decor, tranche-open-report}.md` |
| Tranche map bullet | `.fugue/state/ecos/tranche-map.md` `:18-opening-01` |
| INDEX refresh 470 | `.fugue/programmes/INDEX.md` (ECOS row dated lifecycle update) |
| Tranche-17 cross-reference | `Tranche-17-Applications-Trust/session-log.md` §76 (additive only) |

## 10. Posture & Next Steps

**Posture:** ECOS-F:18 — OPEN · ACTIVE · F18-0 DESIGN IN PROGRESS. ECOS programme remains OPEN · ACTIVE-TRANCHE.

**Next steps (all within issued authority):**

1. Execute F18-0 design: produce F18-D1..D9 (grounded in the recorded inspections), disposition the 26 opening gates in the required format, record session §2.
2. Execute the CLI-SEC assessment: produce CLI-SEC-D1..D7, disposition CLI-SEC-AC-01..12, record session §3.
3. Combine into a single GREEN/AMBER/RED return; commit locally per-path; NO remote push.
4. **STOP at Authority review** — awaiting separate Authority decisions on the minimum secure-service contract acceptance and the F18-1..F18-5 releases.

**Not authorised by this opening:** any product implementation; any CLI or test change; any security-policy mutation; P5-R implementation; ECOS-G/H/I/J or RC activity; standing-pause lifts; remote push.
