# RL3-D2E — Realisation Determination

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-03 · RL3-D2 Realisation Assessment (COMMISSIONED), §2 (Realisation Assessment Question), §5 (RL3-M1), §11 (Deliverables)
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980` (working tree carries accepted RL-1 + RL-2 realisations, disclosed per G-11/G-12; no commits)
**Determination posture:** CANDIDATE — never self-ACCEPTED. The RL-3 disposition belongs to the ECOS Authority.

---

## 1. Realisation Determination

**Composition, Ordering, Conflict and Stack Depth are all ALREADY REALISED.** No capability requires additional realisation; none is partially realised. RL-3 is validation-dominant, exactly as RL3-D1 §F-8 predicted and as RL-1 held. The RL3-D2 act's evidence requirements (§10: code path + runtime behaviour + replay evidence + operational surface evidence — not source inspection alone) are met for every determination:

| Capability | Classification | Code path | Runtime behaviour | Replay | Operational surface |
|---|---|---|---|---|---|
| Composition | Already Realised | `conditioning.go:96–164`; `echo.go:366–380` | Additive on disjoint corpus; synergistic dual-attribution on contested corpus; all 16 arms mutually distinct digests | 11/11 × 16 arms, 0 diverged | `understand-govop/opgov.txt`, con-* captures |
| Ordering | Already Realised | `conditioning.go:155–164` (order-sensitive digest); `echo.go:370` (stable tie-break) | All 3 ordered pairs digest-distinct; tie item flips with declared order; count-ranked items unchanged under swap | both orders replay clean | `understand-con-govop.txt` vs `con-opgov.txt` |
| Conflict | Already Realised | CR-5 = CR-2 + CR-3 + CR-4 (D2C §2); **no CR-1 override exists** | Both attributions coexist per item; no merge/winner/de-dup; swap effects match strategy semantics | 4/4 conflict arms 11/11 | `understand-con-*.txt` captures |
| Stack Depth | Already Realised | `conditioning.go` entry count in digest; `execute.go:581–608` per-position stages | J-6 records 1/2/4 lens stages (gov/govop/depth4); 4-segment carriage in declared order; depth4 distinct from all 15 other arms | depth4 11/11 | `understand-depth4.txt` (PI-2 4-segment chain) |

**Evidence base of record:** `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL3/run-01/` — 16 DV arms (4 singles reusing byte-unchanged RL-1/RL-2 descriptors, 8 structural, 4 conflict), 12 new `EX-RL3-*` descriptors with VERIFIED deterministic predictions, 11 successful operational-surface captures (+3 disclosed first-estate failures), and the verification record `verify/rl3-d2-verification.py` → `verify/verify-output.txt` (**89 checks, 0 failures, exit 0**) with `verify/sha256-inventory.txt`.

## 2. RL3-M1 — Lens Interaction Matrix (§5 minimum coverage)

| Lens A × B | Composition | Ordering | Conflict | Depth participation | Evidence |
|---|---|---|---|---|---|
| Governance ↔ Operational | Exercised — additive (LV-1) + synergistic (contested) | Exercised — both corpora, both orders; tie flip demonstrated | Exercised — CON-GOV, CON-OP, CON-GOVOP, CON-OPGOV; CR-5 determined | depth4 positions 1–2 | D2A §2–4; D2B §3–4; D2C §3–6; depth4 journal J-6 |
| Governance ↔ Preservation | Exercised — additive (LV-1) | Exercised — govpres vs presgov, digest-distinct | *Not declared* — no preservation conflict corpus | depth4 positions 1,3 | D2A §2; D2B §3; D2B §4 scope note |
| Operational ↔ Preservation | *Not declared* as a pair (both appear in depth4) | *Not declared* | *Not declared* | depth4 positions 2,3 | depth4 journal + capture |
| Discovery | Single baseline (EX-RL2-DISC reused byte-unchanged) + depth4 member (absence-disclosing on every LV-1 item — extended neutral posture) | *Not declared* | *Not declared* | depth4 position 4 | dv3-singles/disc; depth4 journal/capture |
| Synaptic | Single-lens posture exercised (EX-RL3-S-SYN): 14 per-item absence disclosures — relationship-meaning vocabulary matches no LV-1 record; stewardship-specific behaviour deferred | Deferred | Deferred | Not declared | dv3-structure/syn; synaptic capture |
| Registry | Single-lens posture exercised (EX-RL3-S-REG): 14 absence disclosures; registry-specific behaviour deferred | Deferred | Deferred | Not declared | dv3-structure/reg; registry capture |
| Lattice | Single-lens posture exercised (EX-RL3-S-LAT): **universal** `lens-lattice:assertion` carriage on every item (term matches target class FA-ASSERTION) | Deferred | Deferred | Not declared | dv3-structure/lat; lattice capture |

**Matrix honesty statement:** synaptic/registry/lattice rows exercise the single-lens stack-entry posture only (declared-absence / declared-universal) over the LV-1 corpus; their stewardship-specific interaction behaviour — and the preservation/discovery ordering and conflict pairs — are **Deferred To LENS-VALIDATION-02** (destinationed, not uncategorised). This is consistent with the D2 act's classification vocabulary and the binding claims boundary; it is not a silent omission.

## 3. Acceptance Criteria (RL3-D2 act §8, AC-RL3-1..11 — superseding base-act AC-RL3-1..7)

| AC | Statement | Status | Evidence |
|---|---|---|---|
| AC-RL3-1 | Every declared stack configuration executes | SATISFIED | 16/16 arms exit 0; 12/12 new descriptors executed |
| AC-RL3-2 | Stack behaviour explained | SATISFIED | D2A–D2C mechanisms; verification record R1–R9 |
| AC-RL3-3 | Composition behaviour explained | SATISFIED | D2A §3–4 (additive/synergistic, same disclosed mechanism) |
| AC-RL3-4 | Ordering behaviour explained | SATISFIED | D2B §2–4 (digest-always; formation-at-ties; disclosed LV-1 invisibility) |
| AC-RL3-5 | Conflict behaviour explained | SATISFIED | D2C §2–5 (CR-5 determination + §4 mandatory answers) |
| AC-RL3-6 | Stacked understanding replayable | SATISFIED | 16 arms × 11 replay entries, 0 diverged (R1) |
| AC-RL3-7 | Stacked understanding traceable | SATISFIED | per-lens attribution + order-sensitive digest through Proposal/Candidate/Governance (D2D §2) |
| AC-RL3-8 | Conflicting lens priorities remain visible | SATISFIED | dual-attribution notices verbatim (D2C §5) |
| AC-RL3-9 | Explanations identify competing lens influences | SATISFIED | notices name both lenses + matched terms (D2C §5) |
| AC-RL3-10 | No silent conflict collapse | SATISFIED | no merge/winner/de-dup path exists (D2C §2 negative finding) |
| AC-RL3-11 | Independent reviewer can explain A+B ≠ B+A | SATISFIED | D2B §6 (order-sensitive digest + stable tie-break, replayable) |

**Runtime protection:** Replay / Recovery / Governance Doctrines and Evidence Lineage unchanged — no runtime modification occurred in this cycle (D2A §1; D2D §2 is read-only confirmation); RS-15 boundary intact; 0 governance bypasses.

## 4. Quantitative Thresholds (RL3-D2 act §8, TD-RL3-1..6)

| TD | Threshold | Result | Basis |
|---|---|---|---|
| TD-RL3-1 | 100% of stack combinations classified | **100%** — 16/16 arms classified (§1–2); undeclared pairs destinationed to LENS-VALIDATION-02 | D2E §2 matrix |
| TD-RL3-2 | 100% of ordering effects explained | **100%** — all 3 ordered pairs (digest) + tie flip (formation) + disclosed LV-1 formation-invisibility, each explained | D2B §2–4 |
| TD-RL3-3 | 100% of conflict outcomes explained | **100%** — every executed conflict outcome explained (§7 deferral destinationed) | D2C §4–7 |
| TD-RL3-4 | 0 untraceable stack effects | **0** | per-lens attribution + digest carriage end-to-end (D2D §2) |
| TD-RL3-5 | 0 replay mismatches | **0** — 176/176 replay entries reproduced across 16 arms | verification R1 |
| TD-RL3-6 | 0 silent governance bypasses | **0** | RS-15 posture unchanged; conditioning never a governance surface |

## 5. Claims Boundary of Record (binding)

**RL-2 proves Lens Influence. RL-3 proves Lens Structure Interaction. LENS-VALIDATION-02 proves Lens Coverage.** This filing claims only Lens Structure Interaction: composition, ordering, conflict and depth are exercised, classified and explained **over the declared deterministic corpus**. No live-LLM claim is made. The D2 act mandates no live stage (§10 evidence requirements); live E4 evidence over the real-world (City/Forest/River/Hospital/Climate) and stewardship corpora belongs to LENS-VALIDATION-02, whose matrices (ADDENDUM-01, E0–E5 evidence levels) govern that determination. The RL3-D1-proposed RL3-D3 (deterministic differential) and RL3-D4 (live stack) deliverable slots are accordingly carried into the LENS-VALIDATION-02 posture: deterministic differential evidence is contained in this pack and its evidence tree; live evidence awaits the corpus cycle. Nothing in this pack overstates that boundary.

## 6. Authority Observation Alignment (RL3-D2 act §12)

The deeper question — *when multiple lenses matter, how does the runtime decide what understanding emerges?* — is now answered with evidence: by **matched-concept count ranking (CR-2), with declared order as digest fact and tie-break (CR-3), with competing attributions preserved visible (CR-4), and no override (no CR-1)** — deliberately, traceably, governed, replayable. The behaviour is not incidental: the swap experiment (D2C §4.3) demonstrates the outcome changes exactly where and only where the strategy semantics say it should.

## 7. Determination Statement

Lens Structure Interaction: **Already Realised · Operationally Exercised · Deterministically Evidenced · Operationally Surfaced · Replay-Clean · Placement-Closed.**

Next steps remain Authority-governed: RL-3 disposition; then the LENS-VALIDATION-02 corpus (live E4 + real-world + stewardship interaction coverage), Coverage Enrichment, the final lens determination, and only then resumption of the HELD `AUTHORITY-ECOS-F-16-LRV2-ASSESSMENT-01`. The executor does not commence LENS-VALIDATION-02 execution.
