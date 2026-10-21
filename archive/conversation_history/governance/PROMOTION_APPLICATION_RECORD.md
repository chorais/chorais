# Promotion Application Record — Baseline Review Approved Promotions (12)

**Record class:** Programme record (governance) — `conversation_history/governance/`
**Created:** 2026-10-12 (system clock; FM-10 dating caveat applies to every date in this record — see §10)
**Status:** APPLIED — 12/12 approved promotions applied, verified by direct read, and hash-evidenced. Governance freeze hashes re-captured after application (§7).
**Authority basis:** Promotion Application Authority Review (figurativelycthulhu, Tech Lead), quoted verbatim in §1. Executed under the recorded mutation discipline of `PROMOTION_APPLICATION_PACKAGE.md` §3.
**Companion records:** `PROMOTION_APPLICATION_PACKAGE.md` (procedure + verified anchors); `BASELINE_REVIEW.md` §Promotions Approved L145–158 (approved content, verbatim source); `V2_RESOLUTION_RECORD.md` (P1–P3 evidence).

Every claim in this record cites `<artefact path> <locator>`. Every post-application locator was verified by direct read this session. Hash outputs are recorded verbatim.

---

## 1. Authority (verbatim, as issued)

```text
Promotion Application Authority Review

Authority:
figurativelycthulhu

Decision:

The Promotion Application Package is
approved for execution.

The twelve approved promotions may
be applied in accordance with the
recorded mutation discipline.

Amendment:

FM-7 shall be applied as:

ADOPT WITH AMENDMENT

The procedure is retained but shall
remain provisional pending additional
operational use.

All remaining promotions are approved
as recorded.

Apply the package.

Create:

PROMOTION_APPLICATION_RECORD.md

Capture:

- authority
- before hashes
- after hashes
- version updates
- verification evidence

Re-capture governance freeze hashes
after application.

No other governance artefacts are
authorised for modification.

Signed:

figurativelycthulhu
Tech Lead
```

Note: the grant carries no explicit date line. Recorded as received 2026-10-12 (FM-10 caveat, §10).

---

## 2. Preconditions at Application Time

| # | Precondition | State at application | Evidence |
|---|---|---|---|
| P1 | V-2 resolved | CLOSED — D1 (Ratify); V-2 RESOLVED; classification Documented Amendment | `V2_RESOLUTION_RECORD.md` §10 L178–204 |
| P2 | Provenance verified | EVIDENCED | `V2_RESOLUTION_RECORD.md` §2–§4, §6 |
| P3 | Freeze hashes re-captured | Re-captured 2026-10-12 (`V2_RESOLUTION_RECORD.md` §2.2); fresh before-hash capture of all three application targets performed immediately before application (this record §3) | `V2_RESOLUTION_RECORD.md` §2.2 L42–47; §3 below |
| P4 | Package prepared | `PROMOTION_APPLICATION_PACKAGE.md` | — |
| P5 | Authority approval | Verbatim grant, §1 above | — |

---

## 3. Pre-State Capture (before hashes)

Captured immediately before application, 2026-10-12 (`shasum -a 256`, outputs verbatim):

```text
b179e6d2e6a4bc741c02c3866be99212a29ef1d562b724c6ddaee2af1c1ef286  .agents/skills/fugue-governance/work-model.md
f71d8e5f61c85999530347039e1fc599d85ec2c95ad5bfb2d1610595b9e4fbe9  .agents/skills/fugue-governance/execution-model.md
4dbed6a06e20ef6d353c6bd53242e9d93bc8f4a888353b330846c08e159493fe  .agents/skills/fugue-governance/procedures/evidence-session-bundle.md
```

The work-model pre-hash equals the frozen value (`FUGUE_BASELINE.md` L34, MATCH per `V2_RESOLUTION_RECORD.md` §2.2 L45). The execution-model pre-hash equals the V-2 re-capture value accepted in current form under D1 (`V2_RESOLUTION_RECORD.md` §2.2 L46).

---

## 4. Per-Edit Application Table

Authority for every row: §1 (Promotion Application Authority Review, figurativelycthulhu, Tech Lead, 2026-10-12). Approved content source for every row: `BASELINE_REVIEW.md` §Promotions Approved L147–158 (verbatim skeleton), with elaborating phrasing taken only from the same review's findings rows (L74–158); formatting adapted to each target file's style; no semantic rewording.

Application order followed `PROMOTION_APPLICATION_PACKAGE.md` §3 step 3: `work-model.md` §9 → §8 → §7 → §4 → §2 → header bump; then `execution-model.md` FM-12 → FM-14 → header bump; then `procedures/evidence-session-bundle.md` status line.

| # | Finding | Target | What was inserted (post-application locator, direct-read verified) | Evidence |
|---|---|---|---|---|
| 1 | FM-4 | `work-model.md` §9 | Acceptance-oracle precedence rule appended after the behavioural-effect boundary paragraph → `work-model.md` §9 L339–344 | before b179e6d2… → after 3ca6c25e… |
| 2 | FM-6 (amended) | `work-model.md` §9 | Resumption discipline — claims extension appended directly beneath the locator-recovery rule → `work-model.md` §9 L323–325 (rule extended: L320–325) | before b179e6d2… → after 3ca6c25e… |
| 3 | FM-13 | `work-model.md` §9 | Derivation-provenance rule appended (after FM-4) → `work-model.md` §9 L346–349 | before b179e6d2… → after 3ca6c25e… |
| 4 | FM-16 | `work-model.md` §9 | Evidence-artefact anti-transcription rule appended (after FM-13) → `work-model.md` §9 L351–353 | before b179e6d2… → after 3ca6c25e… |
| 5 | FM-20 (amended) | `work-model.md` §9 | Derived-locator hazard rule appended (after FM-16) → `work-model.md` §9 L355–357 | before b179e6d2… → after 3ca6c25e… |
| 6 | FM-5 | `work-model.md` §8 | Authority-consumption calculus for design forks appended after the tech-lead-authority rule → `work-model.md` §8 L306–310 | before b179e6d2… → after 3ca6c25e… |
| 7 | FM-23 | `work-model.md` §7 | Unit-scoped standing-pause-lift exclusion binding appended after the authorisation block → `work-model.md` §7 L266–268 | before b179e6d2… → after 3ca6c25e… |
| 8 | FM-8 (amended) | `work-model.md` §4 | Evidence-link media-span completeness consideration (guidance) appended after the Required Fields block → `work-model.md` §4 L158–161 | before b179e6d2… → after 3ca6c25e… |
| 9 | BO-04 (amended) | `work-model.md` §2 | Working-state retirement rule appended after the cross-tranche-citation rule → `work-model.md` §2 L100–102 | before b179e6d2… → after 3ca6c25e… |
| 10 | FM-12 | `execution-model.md` §4 | New subsection `## Live-Evidence Gating` (declared gate, property assertions, disclosed non-executed skip path; live-crossing persistence per evidence grade) → `execution-model.md` §4 L318–325. **Anchor decision recorded:** §4 chosen over the §3 alternative (application sheet row 6) — the convention gates validation, so it fits with Validation Gates | before f71d8e5f… → after 25b7a2bc… |
| 11 | FM-14 (amended) | `execution-model.md` §3 | Basis-election disclosure appended immediately after the Regression Evidence block's closing lines → `execution-model.md` §3 L245–247 (adjacent to L230–243 as required) | before f71d8e5f… → after 25b7a2bc… |
| 12 | FM-7 (as amended by authority) | `procedures/evidence-session-bundle.md` | Status line L5 `Status: Experimental` → `Status: Adopted procedure — PROVISIONAL, pending additional operational use (Promotion Application Authority Review, 2026-10-12)` → `evidence-session-bundle.md` L5–6. Status-line edit only; Origin: FM-7 header (L8) retained verbatim; no `fugue-verify` skill created or authorised (review row 4; grant amendment) | before 4dbed6a0… → after 1fac11cd… |

**Version updates (same mutation record):**

| File | Before | After | Locator |
|---|---|---|---|
| `work-model.md` | Version: 1.0 | Version: 1.1 | `work-model.md` L3–4 (direct-read verified) |
| `execution-model.md` | Version: 1.0 | Version: 1.1 | `execution-model.md` L3–4 (direct-read verified) |
| `evidence-session-bundle.md` | Version: 1.0 | Version: 1.0 (unchanged — package §3 step 4 requires the status-line edit only) | `evidence-session-bundle.md` L3 |

---

## 5. Post-State (after hashes)

Captured immediately after application, 2026-10-12 (`shasum -a 256`, outputs verbatim):

```text
1fac11cddfe1501ce3b5c441134928b9b2e5e6b473d2a02f3fe70370bbb35804  .agents/skills/fugue-governance/procedures/evidence-session-bundle.md
3ca6c25eee5b2148029fed47a40b245187e997c6e081335d674fd58b3bad698d  .agents/skills/fugue-governance/work-model.md
25b7a2bc10c24f7c363b5e9af182fb90e9dd4395bf7f8c0117b8160813963a2d  .agents/skills/fugue-governance/execution-model.md
```

---

## 6. FM-7 Amendment (authority-modified adoption)

The review's approved form for FM-7 was "record the procedure as adopted (Experimental → standard)" (`BASELINE_REVIEW.md` L150). The Promotion Application Authority Review amended the adoption: **ADOPT WITH AMENDMENT** — "The procedure is retained but shall remain provisional pending additional operational use." The applied status line therefore records **adopted procedure, PROVISIONAL**, with the authority ruling cited in place (`evidence-session-bundle.md` L5–6). The `fugue-verify` skill component remains not created and not authorised (review row 4; both sources agree).

---

## 7. Freeze-Hash Re-Capture (after application)

Per the grant ("Re-capture governance freeze hashes after application"), all four `FUGUE_BASELINE.md` §Freeze Integrity Baseline files were re-hashed 2026-10-12 (`shasum -a 256`, outputs verbatim):

```text
b269a46712fe872537d344db63309ce2acaca76dc00008dd8feb645d5001f680  .agents/skills/fugue-governance/SKILL.md
856f09fcfc13e6157996e3058fb67916e9ebab8662a7251c3ccd25090b094570  .agents/skills/fugue-governance/decor-model.md
3ca6c25eee5b2148029fed47a40b245187e997c6e081335d674fd58b3bad698d  .agents/skills/fugue-governance/work-model.md
25b7a2bc10c24f7c363b5e9af182fb90e9dd4395bf7f8c0117b8160813963a2d  .agents/skills/fugue-governance/execution-model.md
```

| File | Frozen value (`FUGUE_BASELINE.md` L32–35) | After application | Disposition |
|---|---|---|---|
| SKILL.md | b269a467… | b269a467… | MATCH — unchanged by this application (its git-modified state is the documented pre-freeze diff; `V2_RESOLUTION_RECORD.md` §2.3) |
| decor-model.md | 856f09fc… | 856f09fc… | MATCH — unchanged by this application |
| work-model.md | b179e6d2… | 3ca6c25e… | CHANGED — by this authorised application (9 promotions + version bump, §4 rows 1–9) |
| execution-model.md | cf1cbc23… (V-2 subject; current form f71d8e5f… accepted under D1) | 25b7a2bc… | CHANGED — by this authorised application (2 promotions + version bump, §4 rows 10–11) |

The post-application freeze table above is the current integrity baseline for the governance corpus. `FUGUE_BASELINE.md` itself is not edited (package §2 exclusions); the divergence between it and the post-application hashes is recorded here rather than by amending the frozen Batch N record.

---

## 8. Verification Evidence

- Every insertion verified by direct read at its recorded locator (§4 locators; reads performed this session, 2026-10-12).
- Version bumps verified by direct read and grep (`work-model.md` L3–4; `execution-model.md` L3–4).
- Package anchor agreement: all pre-application anchors matched the package's verified line numbers within tolerance (`PROMOTION_APPLICATION_PACKAGE.md` §4); no anchor required reinterpretation.
- Scope check: `git --no-optional-locks status --short` after application shows, within `.agents/skills/fugue-governance/`, only the three mutated targets (untracked; content changed on disk) and the pre-existing `M SKILL.md`. Within `conversation_history/governance/`, only this record is new.

---

## 9. Scope Statement and Deviations

**Files written by this application (complete list):**

1. `.agents/skills/fugue-governance/work-model.md` (9 promotions + version bump)
2. `.agents/skills/fugue-governance/execution-model.md` (2 promotions + version bump)
3. `.agents/skills/fugue-governance/procedures/evidence-session-bundle.md` (FM-7 status line)
4. `conversation_history/governance/PROMOTION_APPLICATION_RECORD.md` (this record)

No other governance artefact, model, Core file, procedure, `FUGUE_BASELINE.md`, `BASELINE_REVIEW.md`, `V2_RESOLUTION_RECORD.md`, `.fugue/state/` file, or tranche record was modified. The V-3 charter-evaluation termination defect remains recorded and open — not fixed under this grant.

**Deviations from the package procedure (both disclosed):**

- `PROMOTION_APPLICATION_PACKAGE.md` §3 step 2 recommends a pre-application `git add … && git commit` integrity snapshot, and §3 step 7 recommends a post-application commit. **Neither was executed.** Basis: the authority grant is silent on git commits (a repository write beyond the artefact edits it authorises), and the session's standing discipline is no unsolicited commits. Consequence: rollback via git snapshot is unavailable; the applied content remains fully reconstructible from this record (§4), `BASELINE_REVIEW.md` L147–158, and the findings rows L74–158; before/after hashes are recorded (§3, §5).
- No other deviation. Application order, anchor selection (FM-12 §4 recorded), version handling, and the FM-7 amendment followed the package and grant exactly.

**Pre-existing repository state (not caused by this application, unchanged by it):** `M .agents/skills/fugue-governance/SKILL.md` (documented pre-freeze diff, `V2_RESOLUTION_RECORD.md` §2.3; hash matches freeze), `M .agents/skills/fugue-tranche-open/SKILL.md`, `M .fugue/state/tranche-map.md`.

---

## 10. Dating Caveat (FM-10)

All dates in this record are system-clock readings captured 2026-10-12. The dating-authority question (which clock is authoritative — record text vs filesystem mtime) remains open per `BASELINE_REVIEW.md` (FM-10, DEFER; Question 8). Dating evidence in this record is subject to that open question.

---

## 11. Completion Statement

Twelve of twelve approved promotions are applied: 8 to `work-model.md` (v1.1), 2 to `execution-model.md` (v1.1), 1 status-line adoption to `evidence-session-bundle.md` (PROVISIONAL per authority amendment), with FM-6's and FM-14's "already present" halves verified in place before extension. Before/after hashes, version updates, per-edit locators, and post-application freeze hashes are recorded above. The Baseline Review Acceptance's promotion-application gate is closed. No further authority is exercised by this record.