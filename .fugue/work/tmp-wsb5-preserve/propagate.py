import io, os

sl_path = os.path.join(".fugue", "history", "ECOS-ecosystem-expansion", "ECOS-F", "Tranche-15-Understanding-Realisation", "session-log.md")
tm_path = os.path.join(".fugue", "state", "ecos", "tranche-map.md")
idx_path = os.path.join(".fugue", "programmes", "INDEX.md")
at_path = os.path.join(".fugue", "state", "ecos", "active-tranche.md")

sec73 = """## 73. WS-B-5 M-B5-7 DISPOSITION FILED · PASS · WS-B-5 COMPLETE · ACCEPTED · PRESERVATION PACKAGE ADDENDA FILED (UNCOMMITTED)

**Date: 2026-12-04.** **AUTHORITY-ECOS-F-15-WS-B-5-M-B5-7-DISPOSITION-01 filed verbatim** at `ECOS-F/` — **PASS**; EA-1..7 all **YES** (Engram explains how/why understanding occurred, what evidence participated, what confidence existed, what governance occurred; replays its own lineage; auditable without external reconstruction). **AC-EA-1..8 all SATISFIED.** M-B5-1..M-B5-6 all ACCEPTED (Option B REFUSE-AND-REQUIRE implemented and verified; FF-4 reviewed and future posture established). **WS-B-5 Engram Contract Completion → COMPLETE · ACCEPTED.** WS-B position: **WS-B-1 · WS-B-2 · WS-B-4 · WS-B-5 all COMPLETE · ACCEPTED** — the WS-B foundation programme is substantially realised. The Engram is now the authoritative **Understanding Record** for ECOS-F:15. Authorisation: **WS-B-5 Preservation Package** preparation and execution; acceleration of **WS-C Perspective Execution Realisation** and **WS-D Understanding Generation Realisation** on the completed Foundation Layer.

**Preservation package addenda filed verbatim** at `ECOS-F/`: **AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-PACKAGE-ADDENDUM-01** (Preservation Commit Manifest — preservation scope: authority acts · review/determination estate · runtime evidence incl. all WS-B-5 acceptance reports under `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`; candidate transition M-B5-1..7 ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE; state propagation §§49–72 + active-tranche + tranche-map + INDEX refreshes 212/215/220/226–231/234/235; commit message prescribed; **refresh 236 approved for package execution**) and **ADDENDUM-02** (Execution Receipt Template). Disclosure: the parent act AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-PACKAGE-01 was **not transmitted** and is therefore not filed by this execution — the two addenda are filed as received; the ACTIVE checklist AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-CHECKLIST-01 (§54) governs package scope. Manifest deltas disclosed for the receipt: (a) manifest session-log scope **§§49–72** is necessarily extended to **§§49–74** — the M-B5-7 disposition and package execution are filed within the same execution window; (b) manifest lists ADDENDA-01/02/04/05 in authority-acts scope (ADDENDUM-03 exists as the M-B5-2 addendum, already filed); (c) candidate transition scope is satisfied **vacuously** — no candidate-class artefacts exist for M-B5-1..7 anywhere in `.fugue/work/tranche-candidates/` (M-B5 milestones were executed directly as verification records, never ACTIVE-CANDIDATE); recorded per the §27 precedent. **Preservation package execution follows in §74.** Filing UNCOMMITTED pending the package commit. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Next authorised activity: **WS-B-5 PRESERVATION PACKAGE EXECUTION** (refresh 236). Source: act transmissions."""

tm_entries = """### :15-mb57-disposition — M-B5-7 DISPOSITIONED · PASS · WS-B-5 COMPLETE · ACCEPTED (2026-12-04, UNCOMMITTED)

AUTHORITY-ECOS-F-15-WS-B-5-M-B5-7-DISPOSITION-01 filed verbatim — PASS. EA-1..7 all YES (Engram explains how/why understanding occurred · what evidence participated · what confidence existed · what governance occurred; replays its own lineage; auditable without external reconstruction). AC-EA-1..8 all SATISFIED; M-B5-1..M-B5-7 all COMPLETE · ACCEPTED → **WS-B-5 Engram Contract Completion COMPLETE · ACCEPTED**. WS-B position: WS-B-1 · WS-B-2 · WS-B-4 · WS-B-5 all COMPLETE · ACCEPTED — foundation programme substantially realised. Engram is the authoritative **Understanding Record** for ECOS-F:15. Authorised: WS-B-5 Preservation Package; accelerated WS-C / WS-D on the completed Foundation Layer. Next: **WS-B-5 Preservation Package EXECUTION** (refresh 236). Source: session-log §73.

### :15-wsb5-preservation — WS-B-5 PRESERVATION PACKAGE ADDENDA FILED · PACKAGE EXECUTION AUTHORISED (2026-12-04, UNCOMMITTED)

PRESERVATION-PACKAGE-01 ADDENDUM-01 (Preservation Commit Manifest) and ADDENDUM-02 (Execution Receipt Template) filed verbatim at `ECOS-F/`. Parent act PRESERVATION-PACKAGE-01 not transmitted — disclosed. Manifest: preservation scope (authority acts · review/determination estate · runtime evidence incl. all WS-B-5 acceptance reports); candidate transition M-B5-1..7 ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE (satisfied vacuously — no candidate-class M-B5 artefacts exist; M-B5 milestones executed directly as verification records; §27 precedent); commit message prescribed (typo "enggram" preserved verbatim); **refresh 236 approved for package execution**. Manifest deltas disclosed: session-log scope §§49–72 necessarily extended to §§49–74. Executed under the ACTIVE checklist (§54). Next: **package execution + commit** → receipt. Source: session-log §73."""

at_entries = """### 2026-12-04 — CONSOLIDATED CATCH-UP: WS-B-5 M-B5-5 DISPOSITIONED · M-B5-6 COMMISSIONED/EXECUTED/DISPOSITIONED · FF-4 IMPLEMENTED (UNCOMMITTED)

Consolidated catch-up entry — active-tranche propagation lag §§65–70 disclosed and closed. **M-B5-5 DISPOSITIONED (PASS)**: F-MB25-A RESOLVED — **Option B REFUSE-AND-REQUIRE ADOPTED** (DA-25-1 justification expired · DA-25-2 no current PI-1 violation · DA-25-3 placeholders-not-provenance · DA-25-5 no migration required); CA-25-1..6 mandatory outcomes. **M-B5-6 Contract Fidelity Review COMMISSIONED (ADDENDUM-05) → EXECUTED (M6-D1..D6 + receipt, review-only, no behaviour altered) → DISPOSITIONED (PASS)**: CF-1..5 all YES; CFR-1..5 all PASS; **F-MB25-A CLOSED** (Option B verified); **FF-4 reviewed — TYPED REFUSAL determined** for new engram craft against unresolvable Understanding Event references; present-but-empty retained only as historical replay disclosure; AC-CF-1..8 SATISFIED; M-B5-1..M-B5-6 all COMPLETE · ACCEPTED. **FF-4 IMPLEMENTED · VERIFIED**: typed ET-1 refusal at `Session.engramLensChain`/`engramUnderstandingConfidence`; disclosed precedence identity ownership → event resolution → event content → identity declaration → attribution → lineage refs; test estates re-pinned onto persisted real events (TestMB56DarkDanglingEventRefused · TestMB56DarkDanglingEventConfidenceRefused · TestMB54DarkMissingLensLineage re-pin); CLI estates persist events programmatically (M-B5-1-F3 deferral honoured); FV-D7/FV-D8 amended; receipt `WS-B-5-M-B5-6-ff4-implementation.md`. Gates ALL GREEN throughout. Source: session-log §§65–70.

### 2026-12-04 — WS-B-5 M-B5-7 COMMISSIONED/EXECUTED/DISPOSITIONED · WS-B-5 COMPLETE · ACCEPTED · PRESERVATION PACKAGE EXECUTING (UNCOMMITTED)

**M-B5-7 Engram Contract Acceptance COMMISSIONED (ADDENDUM-06) → EXECUTED (review-only: M7-D1..D5 + receipt; EA-1..7 all YES; RAT-B5-7-1..8 all PASS; verification matrix SATISFIED; exit criteria MET → COMPLETE · REVIEW-READY) → DISPOSITIONED (PASS)**: **AC-EA-1..8 all SATISFIED; WS-B-5 Engram Contract Completion → COMPLETE · ACCEPTED**. WS-B position: WS-B-1 · WS-B-2 · WS-B-4 · WS-B-5 all COMPLETE · ACCEPTED. **Preservation package addenda filed** (ADDENDUM-01 Commit Manifest · ADDENDUM-02 Receipt Template; parent act not transmitted — disclosed; candidate transition vacuously satisfied); **refresh 236 approved for package execution** — commit per manifest message, receipt to follow, execution record at session-log §74. Source: session-log §§71–73."""

idx_line = "- **2026-12-04 (refresh 236 — WS-B-5 M-B5-7 DISPOSITIONED · WS-B-5 COMPLETE · ACCEPTED · PRESERVATION PACKAGE EXECUTED · PRESERVED).** **AUTHORITY-ECOS-F-15-WS-B-5-M-B5-7-DISPOSITION-01 filed verbatim — PASS; M-B5-7 Engram Contract Acceptance · COMPLETE · ACCEPTED.** EA-1..7 all **YES** (Engram explains how/why understanding occurred · what evidence participated · what confidence existed · what governance occurred; replays its own lineage; auditable without external reconstruction). **AC-EA-1..8 all SATISFIED.** Workstream position: **M-B5-1..M-B5-7 all COMPLETE · ACCEPTED → WS-B-5 Engram Contract Completion COMPLETE · ACCEPTED**; WS-B-1 · WS-B-2 · WS-B-4 · WS-B-5 all COMPLETE · ACCEPTED — WS-B foundation programme substantially realised; **Engram = authoritative Understanding Record for ECOS-F:15**. **WS-B-5 PRESERVATION PACKAGE EXECUTED** under PRESERVATION-PACKAGE-01 ADDENDUM-01 (Commit Manifest — approved refresh 236) and ADDENDUM-02 (Receipt Template), both filed verbatim (parent act not transmitted — disclosed; candidate transition ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE satisfied vacuously — no candidate-class M-B5 artefacts exist, M-B5 milestones executed directly as verification records). Estate committed across lattice (implementation + runtime evidence + all WS-B-5 acceptance reports) and chorais (authority acts + governance propagation) with the manifest commit message (typo \"enggram\" preserved verbatim); **filled execution receipt filed at `ECOS-F/AUTHORITY-ECOS-F-15-WS-B-5-PRESERVATION-PACKAGE-RECEIPT-01.md`** — all categories PASS; F-MB25-A PRESERVED · RESOLVED (M-B5-5); FF-4 PRESERVED · REVIEWED (M-B5-6, implemented); gates fresh ALL GREEN (gofmt baseline · vet · `go test ./...` · `-race` · `registergen -verify` PASS empty-diff; invariants 321 / DOCTRINE-BOUND 271 stable); propagation verified on all four surfaces. **WS-B-5 COMPLETE · ACCEPTED · PRESERVED.** Authorised next: **WS-B-3 Roles & Permissions** and/or accelerated **WS-C Perspective Execution / WS-D Understanding Generation** on the completed Foundation Layer. No tranche transition — ECOS-F:15 remains OPEN · ACTIVE · UNDERSTANDING REALISATION. Source: session-log §§73–74.\n"

with io.open(sl_path, encoding="utf-8") as f:
    sl = f.read()
assert "## 72. " in sl and "## 73. " not in sl
assert sl.rstrip().endswith("Source: execution receipt.")
sl2 = sl.rstrip() + "\n\n" + sec73 + "\n"
assert sl2.count("## 73. ") == 1
with io.open(sl_path, "w", encoding="utf-8") as f:
    f.write(sl2)

with io.open(tm_path, encoding="utf-8") as f:
    tm = f.read()
anchor = "\n\n---\n\n---\n\n*End of tranche map."
assert anchor in tm and ":15-mb57-disposition" not in tm and ":15-wsb5-preservation" not in tm
tm2 = tm.replace(anchor, "\n\n" + tm_entries + anchor)
assert tm2.count(":15-mb57-disposition") == 1 and tm2.count(":15-wsb5-preservation") == 1
with io.open(tm_path, "w", encoding="utf-8") as f:
    f.write(tm2)

with io.open(idx_path, encoding="utf-8") as f:
    idx = f.read()
marker = "## Refresh log\n"
assert marker in idx and "refresh 236" not in idx and "refresh 235" in idx
i = idx.index(marker) + len(marker)
idx2 = idx[:i] + idx_line + idx[i:]
assert idx2.count("(refresh 236 ") == 1
with io.open(idx_path, "w", encoding="utf-8") as f:
    f.write(idx2)

with io.open(at_path, encoding="utf-8") as f:
    at = f.read()
assert at.rstrip().endswith("Source: session-log §64.")
at2 = at.rstrip() + "\n\n" + at_entries + "\n"
assert at2.count("CONSOLIDATED CATCH-UP") == 1
with io.open(at_path, "w", encoding="utf-8") as f:
    f.write(at2)

print("PROPAGATION OK")
