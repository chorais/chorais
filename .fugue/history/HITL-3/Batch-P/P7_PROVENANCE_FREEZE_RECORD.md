# P7 Provenance Freeze Record — HITL-3 Provenance Freeze

**Tranche:** HITL-3 Batch P — Governed Cluster Capability Completion
**DECOR anchor:** DECOR-X.9.1 — Title: HITL-3 Batch P Governed Cluster Capability Completion
**Date:** 2026-10-13
**Authority:** P-R11 — Batch P Work Session 7 Authority (figurativelycthulhu, Tech Lead; received SIGNED; verbatim in `session-log.md` §14.1; DECOR.md P-R11 row; charter §26)
**Purpose (per the ruling):** "Establish the final authoritative artefact state representing completed HITL-3 capability. P7 is not limited to xm8. xm8 remains the primary provenance control surface but shall be treated as one component of the freeze."
**Execution record:** `session-log.md` §15; charter disposition `CHARTER_EVALUATION.md` §27.

**Status of this record:** this record and its recommendation are P7 outputs — **recommendations for reconciliation consideration only**. "P7 creates recommendations only. Final disposition remains a reconciliation authority act." (P-R11, verbatim). Nothing in this record performs reconciliation, ratification, or closure.

---

## 0. Execution summary

The freeze executed on 2026-10-13 under P-R11's verbatim bounds, as the late-stage provenance activity scheduled by the P-R5 xm8 Scheduling Decision and prepared under P-R10 (§25; `P7_PROVENANCE_FREEZE_PREPARATION.md`). The previously open §25 preconditions — separate recorded commencement authority, and manifest-ownership resolution within the commencement ruling — were both MET by P-R11's own text.

Acts performed (each mapped to an authorised activity):

| Authorised activity (P-R11) | Act performed |
|---|---|
| review lockdown-manifest contents | Manifest read in full: 403 `files` entries (path → sha256); `locked_surfaces` (8 surfaces); `status: locked`; `version: X.M.8`; `rebaseline` provenance history. Read-only posture capture before any mutation (`p7-xm8-before-freeze-pytest.txt`). |
| review recorded residuals | Residual inventory reviewed (§3 below): the xm8 residual (OPEN/TRACKED/OWNED/VISIBLE since Batch P entry), full-suite residuals R2/R3, the census observations, the §22 slice-composition observation, standing items 2 and 4. |
| re-freeze hashes | The 6 divergent entries re-pinned to the current accepted tree state via `p7-refreeze-script.py` (preserved as evidence); re-pin map with from→to per entry (`p7-repin-map.json`). |
| update xm8 lockdown test comparative hashes | **Execution finding:** `tests/mvp/test_xm8_lockdown.py` embeds NO hashes — it pins `version == "X.M.8"`, `status == "locked"`, an exact `locked_surfaces` dict, and compares every manifest `files` entry against live sha256 (`_sha256(path) == expected_hash`, L68–72). The comparative hashes live in the manifest itself; the activity therefore maps to manifest re-pin, and **no test-file edit was needed or performed** (the test file is itself xm8-pinned — `rebaseline.recovery_re_pinned` history). |
| update provenance records | Manifest `rebaseline` extended in the manifest's own schema/conventions: `p7_re_pinned` (from→to map, 6 entries) and `p7_freeze_note` (dated authority note) appended; the manifest was updated rather than replaced. Session/charter/DECOR records updated at capture and execution (§14/§15; §26/§27; DECOR P-R11 row + note). |
| verify deterministic artefact state | Live-hash snapshots computed twice and required equal (stable); manifest digest re-read twice after write (stable); all 403 entries verified equal to live state post-write. |
| validate final manifest membership | All 403 entries exist on disk (zero missing); membership count UNCHANGED (403 before = 403 after); no entries added, removed, or pruned — membership validation, never membership invention. |
| produce freeze evidence | Artefacts listed in §4 below. |
| produce reconciliation inputs | This record (five outputs, §1–§5) is the reconciliation input. |

---

## 1. Required output 1 — Final manifest definition

The final authoritative provenance control surface is `tests/fixtures/mvp/lockdown_manifest.json` (the xm8 lockdown manifest), pinned by `tests/mvp/test_xm8_lockdown.py`:

- **Schema:** top-level keys `files` (403 × rel_path → sha256), `locked_surfaces`, `status`, `version`, `rebaseline` (provenance history: dated closure notes, re-pin maps, recovery record).
- **`version`:** `X.M.8` — UNCHANGED (asserted by the lockdown test; the freeze did not alter it).
- **`status`:** `locked` — UNCHANGED.
- **`locked_surfaces` (unchanged, verbatim):**

```json
{
  "grammar_version": "HITL-3-BATCH-M",
  "ebnf_version": "HITL-3-BATCH-M",
  "ir_version": "HITL-3-BATCH-M",
  "scena_version": "X.M.3",
  "governance_metadata_version": "X.M.3",
  "runtime_surface_version": "X.M.4",
  "documentation_version": "X.M.8",
  "test_corpus_version": "X.M.8"
}
```

- **No epoch advancement:** the locked-surface epochs are unchanged by this freeze. Epoch advancement was never authorised by any Batch P ruling (P-R11 authorises re-freezing hashes, not advancing epochs); the manifest's own history records "epochs: None advanced" as the standing discipline (x8133 closure determination).
- **Membership:** 403 entries — UNCHANGED by the freeze (validated, not expanded).
- **`rebaseline` provenance:** extended with `p7_re_pinned` (the 6-entry from→to map) and `p7_freeze_note` (dated P-R11 authority note), following the manifest's own `m5s3_re_pinned`/`m5s3_note` convention. The manifest was updated rather than replaced.
- **Pinning mechanism:** `tests/mvp/test_xm8_lockdown.py::test_manifest_matches_frozen_hashes_and_versions` — version/status/locked_surfaces assertions plus per-entry existence + sha256 comparison. The test embeds no hashes (see §0 table — the P-R11 "comparative hashes" activity maps to the manifest).
- **The freeze is the xm8 component of P7.** Per P-R11, P7 is not limited to xm8; no additional HITL-3 provenance surface beyond the manifest required correction in this execution — the recorded programme artefact state (session records, DECOR, charter, census, assessment, evidence captures) was reviewed and found already recorded and internally consistent as captured; the manifest was the single divergent deterministic-provenance surface. This determination is recorded here as a P7 finding for reconciliation consideration.

## 2. Required output 2 — Final hash set

- **Final hash set:** the `files` map of `tests/fixtures/mvp/lockdown_manifest.json` post-freeze — 403 entries, every entry verified equal to the live sha256 of the pinned file (verified twice during the freeze act; full set is the manifest itself — not duplicated here).
- **Frozen-manifest digest (after freeze):** `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`
- **Before-freeze digest:** `80db30e30d73e71ddaac4b3b4627b7699706aff4b8e7d3df314b2a9b2143f735` (full before-copy preserved: `p7-lockdown-manifest-before-freeze.json`)
- **Re-pin map (the complete correction; all other 397 entries already matched live state):**

| Entry | From (pinned) | To (re-pinned live state) |
|---|---|---|
| `chorais/governance_metadata_family.py` | `8f72dedfa1852c9defb834b39c7216b9064851fcb6e6d0af90e3cc0044935ec5` | `b0083a2a3d69078a763a5bfed09ee42def08060414fc8253387fa746864ace7f` |
| `chorais/runtime/chorus_executor.py` | `6ec8097b3e823e042a1ac2ec8f7989828c4dc4c32a33677134674c2f34382832` | `3867767d98a6a946450084c45ec1a62606a02907606b65e3600e1fe9bb68d483` |
| `chorais/runtime/persona_executor.py` | `67857e455f93a9914b323a2362544f879a521df30498b874c23e80be5321962a` | `973eb2d8ef1943c6ac292193650f81880dbc32f3500fb13632f5169802c0d9bd` |
| `chord/parser/generated/ChordLexer.py` | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` | `90c6a0114d781f248241c6948d0e0e621c75a35ad1833adffad26dc350ce6279` |
| `chord/parser/generated/ChordParser.py` | `cfb3fbf6317d6b197e8c01ddac34a438f1e580880ea38ed81371c912a25ecfd1` | `a56b79ae3c89f31c791ce815b818e7b35cc84d1d06b4468218b76eb574fe47a0` |
| `chord/parser/generated/ChordVisitor.py` | `87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf2f9042ecfe7` | `c6aad822a88ffe30082ca5be560b236e50de1f4f489d119c6209e8d4e90a2993` |

- **Attribution observations (recorded, not asserted):** the re-pin map is byte-consistent with every recorded P1–P5 xm8 residual posture capture — the mismatch set was membership-stable across all of them (e.g. the ChordVisitor from/to pair appears verbatim in `p5-xm8-residual-posture-pytest.txt`). Git last-commit evidence (read-only): manifest last committed `fea5d41a` ("HITL-3 Batch M Tests"); `governance_metadata_family.py` @ `42d31e82` ("Batch N implementation and fugue skills 1st runthrough"); `persona_executor.py` and the three generated parser files @ `f57c8ed3` (Batch-M persona materialisation commit) with later working-tree evolution not attributed per-entry; `chorus_executor.py` carries the recorded Batch P P1 C1 unfencing (P-S1/A3.1) and P2 optional provider transport (P-S2/P-R4 D2) surface changes. No per-entry batch attribution is asserted beyond these observations and the recorded Batch P acts.

## 3. Required output 3 — Residual disposition inventory

**This inventory dispositions nothing.** It is a reconciliation INPUT: each row states the residual, its post-P7 state, and its recorded destination. Formal dispositions are reconciliation authority acts.

| # | Residual | Post-P7 state | Recorded destination |
|---|---|---|---|
| 1 | xm8 lockdown-manifest residual (the 6-entry pin mismatch; OPEN/TRACKED/OWNED/VISIBLE since Batch P entry baseline) | **Resolved by authorised freeze.** The correction was executed under P-R11 (owner deemed Batch P Tech Lead for P7 only); post-freeze `tests/mvp/test_xm8_lockdown.py` is green. The residual was surfaced at every P1–P5 posture capture and never silently corrected; this freeze is the loud recorded correction event P-R5 deferred, with before/after evidence. Ratification of the correction remains a reconciliation act (Decision 2: "corrected or ratified as recorded drift at Batch P reconciliation" — the correction branch has now been exercised under authority; the ratification branch remains the reconciliation act). | Batch P reconciliation — ratify the freeze event and close the residual (Decision 2; P-R5 scheduling; P-R11 outputs). |
| 2 | Full-suite residual R2 — Batch-M M5S4A timeouts ×2 | Unchanged by P7 (outside the freeze's permitted surfaces). | Batch P reconciliation disposition inventory (per Decision 2). |
| 3 | Full-suite residual R3 — `tests/verification/test_fastlane_cli.py` intermittent failure | Unchanged by P7 (outside the freeze's permitted surfaces). | Verification-suite owning authority, routed per Decision 2 discipline (DECOR.md routed row L83). |
| 4 | Census observations (session-log §13.2 items 4i–4iii: the unreachable `governance_profile` fallback; the registration-time aliasing / invocation-time refusal two-layer posture; the `governanceProfileEnvelope` detection-superset note) | Unchanged — recorded findings, not open work units; no change made by the read-only census and none by P7. | Recorded for the owning authority / reconciliation (census record §"Residuals"). |
| 5 | §22 item 4 slice-composition observation (P4-era prose label vs captured ten-file artefacts) | Unchanged — recorded for the tech lead / reconciliation; no evidence value changes. | Tech lead / reconciliation. |
| 6 | Standing item 2 — CS5 activation decisions (consensus/response-contract placement; dissent-sourcing mandate) | Still open — untouched by P1–P7. | Own recorded authority decisions, if ever contemplated (charter §6.5; O-R10 binds). |
| 7 | Standing item 4 — standing-rule re-adoption (P-S4–P-S8 never minted) | Still open — untouched by P1–P7. | Charter-evaluation matter (DECOR.md note; never silently resolved). |

## 4. Required output 4 — Provenance freeze evidence

All artefacts under `tests/results/HITL-3/Batch-P/`:

| Artefact | Content |
|---|---|
| `p7-lockdown-manifest-before-freeze.json` | Full before-state copy of the manifest (digest `80db30e3…735`). |
| `p7-lockdown-manifest-after-freeze.json` | Full after-state copy (digest `72586f2b…8c6`). |
| `p7-repin-map.json` | Membership validation result, the 6-entry from→to re-pin map, before/after digests, stability flags, attribution observations, consistency-with-recorded-residual note. |
| `p7-refreeze-script.py` | The exact re-freeze script (preserved verbatim per the manifest's own ruled-script-record convention): asserts version/status/locked_surfaces unchanged, validates membership (zero missing), re-pins divergent entries only, appends `p7_re_pinned`/`p7_freeze_note`, double-hash stability checks. |
| `p7-xm8-before-freeze-pytest.txt` | Pre-freeze posture: `6 failed, 3 passed, 403 subtests passed` — the six SUBFAILED paths are exactly the membership-stable recorded mismatch set. |
| `p7-xm8-post-freeze-pytest.txt` | Post-freeze: `3 passed, 409 subtests passed` — GREEN. The residual is resolved by the freeze, not by test changes (the test file is untouched and itself xm8-pinned). |
| `p7-cluster-regression-pytest.txt` | The recorded 133-item ten-file regression lineage (O1/O2/O3/O4 + P1/P2/P3/P4 + M-S2 NATOS integration + M-S7 CLI Mode B integration): `132 passed, 1 skipped` (the P2 live gate; skipped stays skipped — live provider not invoked, per the recorded PR4 posture). |
| `p7-corpus-pytest.txt` | HITL-3 Chord Reference Corpus suite: `5 passed, 25 subtests passed`. |

**Correction-scope verification (loud-correction discipline):** a full before/after line diff shows exactly 41 changed lines — the 6 pinned-hash value pairs and the appended `rebaseline` provenance keys (`p7_re_pinned`, `p7_freeze_note`); zero other changes (verified programmatically: 0 unexpected `<`/`>` lines outside those classes). No formatting rewrite occurred; the manifest was updated rather than replaced.

**Deterministic artefact state verification:** live-hash snapshots computed twice and equal; manifest digest stable across re-reads; all 403 entries equal to live state after write (asserted by the script; re-confirmed by the green lockdown test).

**Surfaces touched by P7 (exhaustive):** `tests/fixtures/mvp/lockdown_manifest.json` (6 hash values + `rebaseline` append); evidence artefacts under `tests/results/HITL-3/Batch-P/` (8 files listed above); session records (`session-log.md` §14/§15 + status line; `CHARTER_EVALUATION.md` §26/§27; `DECOR.md` P-R11 row + note). **Not touched:** all code, tests (including `tests/mvp/test_xm8_lockdown.py` — no edit needed or made), fixtures, configuration, grammar surfaces (`spec/chord.ebnf`, `chord/grammar/`, `chord/parser/`), `docs/architecture/`, `docs/design/`, `docs/adr/`, other tranches' records (cited by path + locator only). No git commits (no unsolicited commits).

## 5. Required output 5 — Recommendation

**Recommendation: GREEN** — for reconciliation consideration only.

Rationale:

1. The freeze executed completely within P-R11's verbatim bounds: the manifest was reviewed, the divergent entries corrected with deterministic sha256 evidence, membership validated (403/403, unchanged), deterministic artefact state verified (double-hash stable), and the correction is evidenced before/after.
2. The recorded residual is resolved by an authorised, loud correction event — exactly the P-R5-scheduled late-stage activity — with the residual having remained surfaced, highlighted, and visible in validation outputs at every P1–P5 posture capture and never silently corrected, ignored, or removed.
3. Post-freeze validation is green across the recorded lineage: the xm8 lockdown suite (3 passed / 409 subtests), the exact 133-item ten-file regression slice (132 passed, 1 skipped live gate), and the HITL-3 reference corpus suite (5 passed / 25 subtests).
4. The provenance control surface now matches the final accepted HITL-3 capability state produced by the accepted P1–P6 records; the recorded programme artefact state required no correction beyond the manifest.

**Carried caveats (recorded, not concealed):** full-suite residuals R2/R3 remain open with recorded destinations (they are not provenance drift and are outside the freeze's permitted surfaces); the census observations and the slice-composition observation remain recorded findings for the owning authority/reconciliation; standing items 2 and 4 remain open. The recommendation is P7's evidence-based view for reconciliation consideration; per P-R11, "Final disposition remains a reconciliation authority act."

---

**Expected sequence (per P-R11):** P7 (this freeze) → Reconciliation → Ratification → Closure → ECOS readiness determination.

**Gate status:** P6 COMPLETE (P-R11) and P7 COMPLETE (this record) — the P-R10 ordering gate is satisfied for reconciliation to be *considered*. Reconciliation itself has NOT been commenced or authorised by this record and awaits its own recorded authority.