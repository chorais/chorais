# ALPHA-DEMO:2 — Tranche Open Report

**Opened:** 2026-11-22 · **Skill:** fugue-tranche-open v1.9 · **DECOR anchor:** DECOR-ALPHA-DEMO.2

## Summary of the Transition

ALPHA-DEMO transitioned OPEN · INTER-TRANCHE → OPEN · ACTIVE-TRANCHE with the lawful opening of ALPHA-DEMO:2 "Implementation and Demonstration Integration" — the programme's first delivery tranche, commissioned by the Authority simultaneously with the FM-M7 closure of ALPHA-DEMO:1 and authorised for opening by the Authority Confirmation (2026-11-22).

## Evidence Sources Examined (priority-ordered)

1. **Priority-1 working state:** `.fugue/state/ALPHA-DEMO/` — prior-tranche.md (:1 CLOSED · PASS), tranche-map.md (:1 `[x]`, :2 COMMISSIONED · NOT OPENED), programme-inputs.md, programme-open-report.md; no active-tranche.md; no programme-dormancy.md (dormancy check PASS)
2. **Authority records:** ALPHA-02 `AUTHORITY-OPENING-ALPHA-02.md` (verbatim, recorded this opening); ALPHA-01 `AUTHORITY-CLOSURE-ALPHA-01.md`, `AUTHORITY-COMMISSIONING-ALPHA-02.md`, `closure-record.md`, `TRANCHE_CLOSURE_REPORT.md`
3. **Predecessor evidence:** ALPHA-01 session-log §9, SUCCESSOR_INPUTS.md, TRANCHE_CLOSE_SUMMARY.md
4. **Programme governance artefacts:** programme-charter.md (§2, §4 incl. AD-A1, §5, §7, §8 incl. AD-AMD-01, §10), programme-completion-model.md, programme-map.md, programme-debt-register.md (§A dispositions; §B constraints)
5. **Assessment evidence:** `tests/results/ALPHA-DEMO/ALPHA-01/ALPHA-01-GAP-ASSESSMENT.md` (binding governing input per opening act)
6. **Registry:** `.fugue/programmes/INDEX.md` refresh 41 — ALPHA-DEMO OPEN · INTER-TRANCHE; matched observed state at consult
7. **Repository signals:** chorais HEAD `bb596dbe` = origin/main (AP-6 baseline); lattice `a48b2e4`; 22 uncommitted paths, all additive governance records

## Charter Provenance Tier

TIER-2 — authority-verbatim charter issued directly with closure (ALPHA-DEMO:2 Commissioning Authority Act; executor draft formation superseded by direct authority issuance, recorded at ALPHA-01 `SUCCESSOR_TRANCHE_CHARTER.md`) + named binding substitutes (ALPHA-01-GAP-ASSESSMENT.md; programme-charter.md; AD-A1; AD-AMD-01; FM-M7 Closure Determination).

## Preconditions Disposition

| # | Precondition | State | Evidence |
|---|---|---|---|
| P1 | Programme governance artefacts present and consumed | MET | state + history domains listed and consumed this opening |
| P2 | Predecessor closure evidenced | MET | ALPHA-01 closure act + closure record + closure report (FM-M7 PASS) |
| P3 | AP-6 baseline intact | MET | HEAD `bb596dbe` = origin/main; additive-only delta |
| P4 | Governing inputs available | MET | assessment + charter + acts all located and consumed |

**4 MET / 0 resolved-by-decision / 0 accepted-unknown.** No A3 grants required.

## Authority Grants (verbatim)

- **A1 pause lifts:** none required — no standing pause names ALPHA-DEMO:2; opening act binds all standing pauses as carried (verbatim: "The tranche shall remain governed by: AP-1 … all standing pauses").
- **A2 opening authorisation:** "Status: APPROVED FOR OPENING … Authority Outcome: ALPHA-DEMO:2 OPENING APPROVED … Proceed with fugue-tranche-open for ALPHA-DEMO:2 – Implementation and Demonstration Integration." (Authority Confirmation — ALPHA-DEMO:2 Opening, 2026-11-22; verbatim at ALPHA-02 `AUTHORITY-OPENING-ALPHA-02.md`)
- **A3 precondition decisions:** none required (queue empty).

## Rulings Adopted at Activation

- **N-R2 — Demonstration First Prioritisation** (ADOPTED, binding): End-User Demonstration Path → Governed Congregation Execution → Operator Visibility → Developer Workflow Polish → Ancillary Tooling.

## Contradictions Surfaced

**None detected.** Lineage consistent: charter ↔ commissioning act ↔ FM-M7 closure ↔ prior-tranche ↔ tranche map ↔ registry refresh 41 ↔ repository state. Transcription note: the opening act contains minor typographical artefacts ("AD-S-11", "auhorised", "Cnfirmed", "f ALPHA-DEMO:2 completes") — recorded as issued; "AD-S-11" read in context as AD-SC-11 (noted in the verbatim record header).

## Confidence Score

**55 (MEDIUM)** — TIER-2 provenance (−10) offset by explicit predecessor closure + FM-M7 ratification-grade evidence (+15), complete verbatim grants (+10), all preconditions MET (+15), consistent lineage (+10), state/repo agreement (+10). Disclosure: programme-open artefacts serve as the startup-state evidence base (no separate fugue-startup re-run for this domain — same disclosed substitution as :1). Decoupling: no hard-stop condition fired; no pause, precondition, or authority gap was crossed on score alone.

## Artefacts Created

**Working state (`.fugue/state/ALPHA-DEMO/`):**
- `active-tranche.md` (created — authoritative ACTIVE marker)
- `tranche-decor.md` (created — staging copy, five sections per decor-model §3)
- `tranche-map.md` (updated — :2 `[>]` OPENED 2026-11-22; programme status ACTIVE-TRANCHE)
- `tranche-open-report.md` (this file)

**Programme records (`.fugue/history/ALPHA-DEMO/ALPHA-02/`):**
- `AUTHORITY-OPENING-ALPHA-02.md` (verbatim act)
- `session-log.md` (§1–7)
- `DECOR.md` (promoted, Status: ACTIVE)
- `TRANCHE_OPEN_SUMMARY.md` (FM-M1 — informational, non-authoritative)

**Results:** `tests/results/ALPHA-DEMO/ALPHA-02/` (created; empty — no fixture directories created)

**Registry proposal (not self-applied):** programme state changed to OPEN · ACTIVE-TRANCHE; per FM-M5-APPLICATION-02, a registry refresh (INDEX "OPEN · ACTIVE-TRANCHE" row for ALPHA-DEMO:2) is proposed at the next registry touch or explicit authority direction.

---

*End of open report.*
