# RL3-D2B — Ordering Assessment

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-03 · RL3-D2 Realisation Assessment (COMMISSIONED)
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980` (working tree carries accepted RL-1 + RL-2 realisations, disclosed)
**Scope:** RL3-X3 (Ordering) — classification of ordering behaviour with runtime evidence, per the D2 act §2/§10.

---

## 1. Classification of Record

**Ordering: ALREADY REALISED.** Validation-dominant. No runtime modification was performed.

## 2. The Ordering Mechanism of Record

Two distinct, both traceable, ordering surfaces exist in the runtime:

1. **Digest-level ordering (always visible).** `ConditioningDigest` (`internal/lens/conditioning.go:155–164`) hashes every lens entry **in declared order**. A→B and B→A therefore always produce distinct conditioning digests, and the digest enters Understanding → Proposal → Candidate → Governance (`proposal.go:239, 303–309`; `candidate.go:378, 447–453`). Ordering is a permanent, replayable lineage fact by construction.
2. **Formation-level ordering (visible exactly where ranking does not decide).** `lensConditioningSalience` (`internal/generation/echo.go:366–374`) ranks per-item salience notices by **matched-concept count** (`sort.SliceStable`), with **declared chain order as the stable tie-break**. Ordering therefore changes per-item formation exactly when two lenses match an item at equal count — and not otherwise. This is deterministic, disclosed, and demonstrated empirically below.

## 3. Evidence — Ordering Is Digest-Visible and Formation-Visible

**Digest evidence (R3 of the verification record — all PASS):**

| Pair | A→B | B→A | Verdict |
|---|---|---|---|
| gov→op / op→gov (LV-1 corpus) | Proposal `def8b6423cd8cab6…` | Proposal `dd03af6e8d1fb851…` | All four estate digests differ |
| gov→pres / pres→gov (LV-1 corpus) | Proposal `8a97a9dbd3967dc9…` | Proposal `ef1a7222bfd7fa9d…` | All four estate digests differ |
| gov→op / op→gov (conflict corpus) | Proposal `2f844245011bad38…` | Proposal `7e606168ea49bca2…` | All four estate digests differ |

**Formation evidence — the tie-break demonstration (conflict corpus, surface captures):**

| Item | con-govop (gov→op) | con-opgov (op→gov) |
|---|---|---|
| Tie item `asrt-lrv-review-recovery-01` (gov review = 1, op recovery = 1) | `lens-governance:review; lens-operational:recovery` | `lens-operational:recovery; lens-governance:review` |

The tie item's per-item notice **flips exactly with the declared chain order** — the stable tie-break (`sort.SliceStable`, `echo.go:370`) resolves equal-count matches in declared order. Ordering is materially visible in per-item formation precisely where count ranking does not decide. Captures: `rl3-o1/understand-con-govop.txt` (finding [3] / proposal [3]) and `understand-con-opgov.txt` (finding [3] / proposal [3]) — verified verbatim by the verification record (R5).

## 4. Disclosure — Ordering Is Formation-Invisible Where Ranking Decides (LV-1 corpus)

On the disjoint LV-1 corpus, **every item matches exactly one lens vocabulary**, so per-item salience ranking never encounters a tie and the declared order cannot change per-item formation. Verified empirically: `understand-govop.txt` vs `understand-opgov.txt` — 8 per-item salience sequences **byte-equal** across the two ordering arms (R6 of the verification record), while all estate digests differ.

This is recorded as a **disclosed, explained property, not a failure**: on a corpus with disjoint lens vocabularies, ordering differences manifest in the lineage digests (and carriage rendering order) but cannot alter per-item notice order, because there is nothing to tie-break. The conflict corpus (§3) demonstrates that when the corpus *can* express an ordering difference in formation, the runtime **does** express it — materially, deterministically, and in the predicted direction. The same mechanism is exercised at both postures; the differential is corpus-dependent, not runtime-dependent.

*Scope note (accuracy of record):* the surface-capture formation equality is evidenced for the govop↔opgov pair; the govpres↔presgov pair is evidenced at digest level (all four estate digests differ — R3) with per-item formation equality carried as descriptor prediction over the same byte-identical disjoint corpus (descriptors EX-RL3-C-GOVPRES / EX-RL3-O-PRESGOV, predictions VERIFIED at digest level).

## 5. MI-1..MI-5 (ordering)

| Question | Answer of record |
|---|---|
| MI-1 Understanding | Ordering changes understanding digests in all three ordered pairs; changes per-item formation exactly at count ties (conflict corpus tie flip) |
| MI-2 Proposals | Proposal digests differ per ordering arm (all three pairs, R3) |
| MI-3 Candidates | Candidate digests differ per ordering arm (R3) |
| MI-4 Governance visibility | Governance intake digests differ per ordering arm; RS-15 boundary unchanged; 0 bypasses |
| MI-5 Replay | Both orderings of every pair replay 11/11, 0 diverged (R1) — order is a replayable declared input, not an incidental execution artifact |

## 6. AC-RL3-3 / AC-RL3-11 Alignment

- **AC-RL3-3** (ordering changes understanding where expected): demonstrated — digest-level always; formation-level exactly at ties.
- **AC-RL3-11** (independent reviewer can explain why A+B differs from B+A): the explanation of record is §2 — entry-sequence reversal in an order-sensitive digest (always) plus stable-tie-break salience ranking (where counts tie); both are line-cited, replayable and reproduced in `verify/verify-output.txt`.

## 7. Stop-Condition Screen

- *Stack order ignored* — **not triggered**: order changes digests in every ordered pair and per-item formation at ties.
- *Replay mismatch* — not triggered: both orders replay clean.
- *Untraceable influence* — not triggered: ordering influence is digest-carried end to end.
