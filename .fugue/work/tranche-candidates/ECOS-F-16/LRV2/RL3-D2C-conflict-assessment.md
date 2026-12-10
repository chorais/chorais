# RL3-D2C — Conflict Assessment (Conflict Resolution Determination)

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-03 · RL3-D2 Realisation Assessment (COMMISSIONED), §3 (Conflict Resolution Review) and §4 (Mandatory Determination)
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980` (working tree carries accepted RL-1 + RL-2 realisations, disclosed)
**Scope:** RL3-X4 (Conflict) — CR-model determination with runtime evidence, per the D2 act §2/§10.

---

## 1. Classification of Record

**Conflict: ALREADY REALISED.** Validation-dominant. No runtime modification was performed.

## 2. Conflict Resolution Model Determination — CR-5 Hybrid

The runtime implements **CR-5 Hybrid = CR-2 (weighted) + CR-3 (ordered) + CR-4 (visibility)**. **No CR-1 priority override exists** — no mechanism in the carriage, salience, digest or governance path lets one lens suppress another's attribution.

| Component | Mechanism | Citation |
|---|---|---|
| CR-2 Weighted | Per-item salience notices ranked by **matched-concept count** (descending), stable sort | `internal/generation/echo.go:366–374` (`lensConditioningSalience`, `sort.SliceStable` :370) |
| CR-3 Ordered | Declared chain order: (a) permanent, order-sensitive `ConditioningDigest` (`internal/lens/conditioning.go:155–164`); (b) **stable tie-break** at equal matched count | `echo.go:370` stable sort preserves declared order at ties |
| CR-4 Visibility | Competing attributions **coexist per item** — both render in the notice, both enter the digest; **no merge, no winner, no de-duplication** | `echo.go:366–380`; contested-item captures below |
| CR-1 Priority | **Absent** — nothing in `internal/lens/conditioning.go`, `internal/lens/execute.go`, `internal/generation/echo.go` or the carriage/digest path removes, overrides or reconciles another lens's contribution | Negative finding, line-cited |

## 3. Conflict Corpus of Record

The declared conflict family exercises **Governance vs Operational** in both declared orders over a purpose-built contested corpus (`EX-RL3-CON-*` descriptors; contested assertions: `asrt-lrv-approval-restart-failure-01` — contested, gov approval = 1 vs op restart|failure = 2; `asrt-lrv-review-recovery-01` — TIE, gov review = 1 vs op recovery = 1; plus gov-majority, op-majority and neutral records). Descriptors carry deterministic predictions of record — **all VERIFIED** by the verification record (89 checks, 0 failures).

**Executed arms:** `dv3-conflict/con-gov`, `con-op`, `con-govop`, `con-opgov` — all 11/11 replay, 0 diverged (R1).

## 4. §4 Mandatory Determination — answered per the D2 act

**4.1 What strategies exist?** Exactly the components of CR-5 above: matched-count weighting (CR-2), declared-order digest + stable tie-break (CR-3), coexistence without reconciliation (CR-4). No override (CR-1).

**4.2 Which strategy is chosen?** The runtime's fixed, deterministic posture: CR-5. It is not configurable, not inferred, and not per-execution — it *is* the runtime behaviour of record.

**4.3 Does changing the resolution strategy empirically change the outcome — and should it, for the given swap?** This is empirically answered by the **declared-order swap** (the only legitimate in-runtime strategy swap: reversing the declared chain):

| Item | con-govop (gov→op) | con-opgov (op→gov) | Effect of swap |
|---|---|---|---|
| Contested `…approval-restart-failure-01` (op restart\|failure = 2 > gov approval = 1) | `lens-operational:restart|failure; lens-governance:approval` | `lens-operational:restart|failure; lens-governance:approval` | **Unchanged** — CR-2 weighting dominates ranking; correct: the swap should *not* change a count-decided ranking |
| Tie `…review-recovery-01` (1 = 1) | `lens-governance:review; lens-operational:recovery` | `lens-operational:recovery; lens-governance:review` | **Flips with declared order** — CR-3 tie-break activates; correct: the swap *should* change a tie |

Both outcomes are exactly what CR-5 predicts, and the empirical behaviour matches the strategy semantics per component. Evidence: `rl3-o1/understand-con-govop.txt`, `understand-con-opgov.txt` (findings/proposals [0] and [3]); verified verbatim (R5).

**4.4 Where does it exist?** Runtime, not harness: `internal/lens/conditioning.go:96–164` (multi-record resolution + order-sensitive digest), `internal/generation/echo.go:366–380` (per-item weighted salience with stable tie-break), `internal/lens/execute.go` (chain execution, `:341–364` resolution, `:581–608` sequential positions). Placement closure: RL3-D2D.

**4.5 What evidence proves it exists?** (a) surface captures with verbatim dual-attribution notices; (b) 16-arm digest table (conflict arms mutually distinct, R2); (c) 11/11 replay per arm (R1); (d) the swap table in 4.3; (e) the negative CR-1 finding (no override path line-cited).

**4.6 What runtime behaviour demonstrates it?** Per-item notices carrying **both** lens attributions in count-ranked order (`lens-operational:restart|failure; lens-governance:approval` — exactly the CR-2 ranking, not the declared order), tie items flipping with declared order, and digests diverging with declared order on identical inputs.

## 5. Conflict Visibility Determination (AC-RL3-4 / AC-RL3-8 / AC-RL3-9 / AC-RL3-10)

- Both attributions **remain visible per item** on the contested and tie records — no silent winner, no collapse (R5).
- Explanations **explicitly identify competing lens influences**: each dual-attribution notice names both lenses and their matched terms verbatim.
- **No silent conflict collapse occurs**: contested corpus produces no merged or de-duplicated attribution anywhere in the carriage, digest or governance path.

## 6. Governance Boundary Screen

Governance Intake digests recorded for all conflict arms (`c8811fcf1d444caa…` con-govop, `dd092f760849e780…` con-opgov, `36837ecee6ea2698…` con-gov, `378b96308d67e73e…` con-op) with the RS-15 posture unchanged: conditioning is a condition, never a governance surface; **0 governance-bypass influences** across all 16 arms (TD-RL3-6).

## 7. Conflict Types Not Executed Here — Destinationed, Not Omitted

The LENS-VALIDATION-02 conflict corpus additionally mandates **Preservation vs Evolution** and **Safety vs Performance**. These are **not** exercised in RL3-D2: the contested corpus of record declares a Governance↔Operational conflict family only, and no declared lens records exist for Safety/Performance in the run estates. Per the binding claims boundary, these belong to the LENS-VALIDATION-02 corpus cycle. They are carried as **Deferred To LENS-VALIDATION-02** — a destinationed deferral, not an uncategorised gap (TD-RL3-3 counts conflict outcomes *executed*; 100% of executed conflict outcomes are explained above).

## 8. Stop-Condition Screen

- *Lens conflict invisible* — **not triggered** (dual attribution verbatim in captures).
- *Untraceable influence* — not triggered.
- *Replay mismatch* — not triggered (4/4 conflict arms 11/11).
- *Governance bypass* — not triggered.
