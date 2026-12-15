# XM8-D4 — Membership Change Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01 (§3, §6 XM8-D4).

## 1. Current membership

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json`, `files` dict verified **397 entries** (live `json.load`).
- Manifest digest unchanged: `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`.

## 2. Proposed membership change (single)

| Field | Value |
|---|---|
| Path | `tests/golden/errors/scena_validation_error.chord` |
| Digest | `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127` (recomputed live 2026-12-15; byte-identical to the historically verified reserved-name fixture — ledger "Changed but unpinned surfaces" table) |
| Current status | NOT a manifest member (live grep verification: 0 occurrences in the manifest) |
| Proposed membership | **397 → 398** |
| Creation authority | AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01 §3 C3 (Option C additive split); implemented in commit `8ec9a05d` ("implement(WS3-TRANSITION): Option C additive split (C1–C4 …)") |
| Rationale | The fixture is a deliberate, permanent, sanity-positive golden-error corpus member (`test_xm7_full_system_validation.py` dark-pipeline repoint consumes it); leaving it unpinned would exempt it from the freeze discipline that governs every sibling golden-error fixture (`ir_error.chord`, `validation_error.chord`). The deferral disposition itself anticipated the membership change at consolidation (ledger header: "will require membership 397 → 398 at the consolidated post-WS-3 re-freeze") |
| Companion assessment | Assessed SEPARATELY from the 18 digest-only re-pins per commission §3. No `.json` companion exists (the corpus sibling fixtures with companions already have their companions pinned) |

## 3. No other membership changes

- Verified: none of the 18 drift paths is a new member (all 18 are existing members with stale digests — XM8-D2).
- Verified: no manifest entry is proposed for removal.
- Verified: no other new protected file requires membership (the unpinned H4/WS3 surfaces — CLI modules,
  snapshot fixture, test modules, docs — remain unpinned by design; `chorais/runtime/cli_lsp_schema_snapshot.json`
  is confirmed NOT manifest-pinned and its ratification remains recorded as the R-26/R4-linked unpinned-surface note).
- Final expected membership if the re-freeze act executes unchanged: **398**.

**XM8-P5: SATISFIED** — one membership change, separately justified, authority cited.
