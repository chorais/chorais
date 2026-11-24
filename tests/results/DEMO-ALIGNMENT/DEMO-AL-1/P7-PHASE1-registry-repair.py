"""P7 Phase 1 — Registry corrections (AD-P7-REVIEW-01, D-E + defect repair).

Authority: AD-P7-REVIEW-01 (2026-11-24), verbatim at
.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-REVIEW-01.md

Actions on .fugue/programmes/INDEX.md:
1. Repair the ALPHA-DEMO OPEN · INTER-TRANCHE row, which was stored one
   character per physical line (lines 70-947). The row is rejoined into a
   single line; concatenation is the exact inverse of the corruption, so
   no character is added, removed or altered. Completeness is asserted by
   the script (row starts '| **ALPHA-DEMO**', ends '|').
2. Insert the DEMO-ALIGNMENT row into OPEN · ACTIVE-TRANCHE (discharges
   the parked INDEX.md omission per D-E).
3. Amend the '_None._' placeholder note (now false once the row exists);
   the ECOS historical parenthetical is preserved.
4. Update the programme count line 8 -> 9.
5. Prepend refresh 42 to the refresh log.

Run from repository root: python3 tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE1-registry-repair.py
"""
from pathlib import Path

REG = Path(".fugue/programmes/INDEX.md")
text = REG.read_text()
lines = text.split("\n")

# --- sanity on the corrupted region (1-based lines 70..947) ---------------
corrupt = lines[69:947]
assert corrupt[0] == "|", f"expected line 70 to be '|', got {corrupt[0]!r}"
row = "".join(corrupt)
assert row.startswith("| **ALPHA-DEMO**"), row[:40]
assert row.endswith("|"), row[-40:]
assert "\n" not in row

# --- rebuild with the repaired row ----------------------------------------
out = lines[:69] + [row] + lines[947:]
new_text = "\n".join(out)

# --- insert DEMO-ALIGNMENT row into OPEN · ACTIVE-TRANCHE -----------------
HEADER = "| Programme | Active tranche | Opened | Opening authority (act + locator) | Charter / work units | State domain |"
SEP = "|---|---|---|---|---|---|"
hi = new_text.index(HEADER)
sep_i = new_text.index(SEP, hi)
insert_at = new_text.index("\n", sep_i) + 1

DEMO_ROW = (
    "| **DEMO-ALIGNMENT** (demo-alignment) "
    "| DEMO-AL:1 Surface Alignment — ACTIVE (opened 2026-11-24) "
    "| 2026-11-24 (programme-open + first-tranche open same day) "
    "| Programme Charter Act (verbatim: `.fugue/history/DEMO-ALIGNMENT/"
    "AUTHORITY-PROGRAMME-OPEN-DEMO-ALIGNMENT.md`) + determinations AD-DA-01 / "
    "AD-DA-02 / AD-DA-03 (same directory); tranche opening authority: DEMO-AL:1 "
    "opening interview — AUTHORISED TO OPEN (session-log §1–§5; tranche DECOR "
    "`DECOR-DEMO-AL:1` at `.fugue/state/DEMO-ALIGNMENT/tranche-decor.md`) "
    "| Charter: `.fugue/history/DEMO-ALIGNMENT/programme-charter.md` "
    "(completion model, debt register, programme map in same directory); "
    "tranche topology DEMO-AL:1–:5 (AD-DA-03 canonical IDs); work units: "
    "WS-1 CLOSED 2026-11-24 · WS-3 CLOSED 2026-11-24 · P6 CLOSED 2026-11-24 "
    "(AD-P6-CLOSE-01) · P7 Retirement Readiness OPEN (proposal APPROVED by "
    "AD-P7-REVIEW-01 2026-11-24: phases 1–3 execution authorised; P7-WP-7 "
    "Capability Recovery Assessment mandated before orphan retirement) "
    "| `.fugue/state/DEMO-ALIGNMENT/` (live state) + "
    "`.fugue/history/DEMO-ALIGNMENT/` (charter/authority domain) + "
    "`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/` (tranche session log) |"
)
new_text = new_text[:insert_at] + DEMO_ROW + "\n" + new_text[insert_at:]

# --- amend the now-false '_None._' note, preserving the ECOS note ---------
OLD_NOTE = "_None. (The ECOS row was restated"
NEW_NOTE = "_(The ECOS row was restated"
assert new_text.count(OLD_NOTE) == 1
new_text = new_text.replace(OLD_NOTE, NEW_NOTE)

# --- programme count 8 -> 9 ------------------------------------------------
OLD_COUNT = (
    "- Programmes tracked: 8 (ADR-GOV, ALPHA-DEMO, FM-M5, FM-M6, ECOS, "
    "HITL-3, Strategic Review Programme, ADR-SKILLS)"
)
NEW_COUNT = (
    "- Programmes tracked: 9 (ADR-GOV, ALPHA-DEMO, DEMO-ALIGNMENT, FM-M5, "
    "FM-M6, ECOS, HITL-3, Strategic Review Programme, ADR-SKILLS)"
)
assert new_text.count(OLD_COUNT) == 1
new_text = new_text.replace(OLD_COUNT, NEW_COUNT)

# --- prepend refresh 42 -----------------------------------------------------
LOG_HEAD = "## Refresh log\n"
REFRESH_42 = """
- **2026-11-24 (refresh 42 — DEMO-ALIGNMENT programme row added OPEN ·
ACTIVE-TRANCHE; ALPHA-DEMO row storage repaired).** Discharged the parked
INDEX.md omission per AD-P7-REVIEW-01 ruling D-E (2026-11-24, verbatim:
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-REVIEW-01.md`):
"the DEMO-ALIGNMENT programme row shall be incorporated as part of the
first registry-affecting activity arising from this determination."
DEMO-ALIGNMENT added OPEN · ACTIVE-TRANCHE (DEMO-AL:1 Surface Alignment,
opened 2026-11-24; authority chain: Programme Charter Act +
AD-DA-01/02/03 + DEMO-AL:1 opening interview AUTHORISED TO OPEN).
Registry defect repair (discovered during this act; content-preserving):
the ALPHA-DEMO OPEN · INTER-TRANCHE row had been stored one character per
physical line (~880 lines, lines 70–947); rejoined to a single line —
concatenation is the exact inverse of the corruption and the script
asserts the joined row starts `| **ALPHA-DEMO**` and ends `|`, so no
character was added, removed or altered. Adjacent maintenance: the
"_None._" placeholder note in OPEN · ACTIVE-TRANCHE amended to remove the
now-false "None" claim while preserving the ECOS historical note intact.
Programme count 8 → 9. Repair script preserved as provenance:
`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE1-registry-repair.py`.
Classification: registry reconciliation under recorded authority act
(AD-P7-REVIEW-01 D-E) + storage-defect repair — not a programme
determination.
"""
assert new_text.count(LOG_HEAD) == 1
new_text = new_text.replace(LOG_HEAD, LOG_HEAD + REFRESH_42, 1)

REG.write_text(new_text)
print("registry repaired + DEMO-ALIGNMENT row inserted")
