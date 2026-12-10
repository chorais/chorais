# MPV-RL-D5 — Realisation Determination (Executor Recommendation)

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-MPV-RL-1 (§8 AC-MPV-RL-1..11, §9 TD-MPV-RL-1..6, §10 Deliverables MPV-RL-D1..D5, §11 Architecture Protection, §13 Authority Intent)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED. The determination below is the executor's advisory recommendation; acceptance, disposition wording and any ASSESSMENT-01 hold decision are the Authority's acts.**
**Date:** 2026-12-10

---

## 1. Purpose

MPV-RL-D5 consolidates MPV-RL-D1..D4 into the executor's realisation determination for the Multi-Perspective Conditioning Realisation (MPV-RL-1), mapped to every commission acceptance criterion and threshold.

## 2. Capability Determination (per commission §3)

| Capability | Classification | Basis |
|---|---|---|
| MPV-RL-1A Perspective Set Carriage | **Realised** | `generation.PerspectiveCarriage` ordered slice; declared order/identity/visibility preserved end-to-end; MPV-1 records verbatim (D1 §2/§5) |
| MPV-RL-1B Multi-Perspective Conditioning | **Realised** | One formation carrying the full declared set on all 29 arms; distinct result digests per composition/strategy delta (D1 §5; D2 §4) |
| MPV-RL-1C Attribution Layer | **Realised** — with a disclosed finding | Per-item attribution disclosure on the understanding surface under every strategy; prose-token permissiveness finding carried for Authority disposition (D3 §2/§5) |
| MPV-RL-1D Replay Layer | **Realised** | 319 replay entries, 0 diverged; set digest carriage key; cross-family byte-identity (D4 §2/§4) |
| Conflict Strategy Surface (MPV-CR1..CR5) | **Realised** | Five strategies active/selectable; declared default; 13 refusal postures; distinct deterministic outcomes (D2 §2/§4) |

The grounding boundary of MPV-01 — *Many Perspectives → One Formation does not exist* — is closed: 29 single-formation multi-perspective arms of record.

## 3. Scenario Corpora Coverage (commission §6/§7)

| Corpus | Scenario | Perspectives | Deterministic (o1 estate) | Live (live-llm) |
|---|---|---|---|---|
| MPV-R1 Disease | What causes disease? | religious, historical, scientific | estate-r1-disease + d4 differential families | r1-visibility |
| MPV-R2 Climate | What is climate change? | scientific, economic, policy | estate-r2-climate | r2-visibility |
| MPV-R3 Nuclear | What is nuclear power? | engineering, governance, environmental | estate-r3-nuclear | r3-visibility |
| MPV-R4 Hospital | What is a hospital? | clinical, financial, patient | estate-r4-hospital | r4-visibility |
| MPV-R5 City | What is a city? | historical, economic, cultural | estate-r5-city | r5-visibility |
| MPV-I1 Recovery | How should recovery occur? | operational, governance, preservation | estate-i1-recovery | i1-visibility |
| MPV-I2 Evolution | How should knowledge change? | evolution, preservation, governance | estate-i2-evolution | i2-visibility |
| MPV-I3 Exchange | How should understanding move between services? | stewardship, governance, operational | estate-i3-exchange | i3-visibility |

All 8 estates validate and execute on both the deterministic echo posture and the live provider posture (8/8). The attribution and strategy differentials were exercised over the same estates on the operational surface (26 `lattice understand` arms). Competing truth models remain visible under the declared visibility strategy (e.g. R1's religious vs scientific causality contested, never reconciled) — commission §6 expectations met.

## 4. Acceptance Criteria Mapping (AC-MPV-RL-1..11)

| AC | Statement | Executor record |
|---|---|---|
| AC-MPV-RL-1 | Multi-perspective conditioning exists operationally | **Observed** — 29 single-formation arms incl. 8 operational-surface estates and 8 live arms |
| AC-MPV-RL-2 | Perspective attribution survives composition | **Observed** — attribution wording on every finding/proposal of every set arm (D3) |
| AC-MPV-RL-3 | Perspective ordering remains visible | **Observed** — `ordered-shr` vs `ordered-rhs` distinct digests with declared-order precedence wording (D2 §4) |
| AC-MPV-RL-4 | Perspective conflicts remain visible | **Observed** — visibility posture contested-everywhere, no winner selected (D2/D3) |
| AC-MPV-RL-5 | Perspective contributions replay correctly | **Observed** — 319/0 replay record (D4) |
| AC-MPV-RL-6 | Perspective-set behaviour traceable | **Observed** — MPV-1/MPV-2 journal carriage, MPV-3 trace, set digest key |
| AC-MPV-RL-7 | Conflict strategy explainable | **Observed** — strategy declared, posture recorded, wording per strategy deterministic |
| AC-MPV-RL-8 | No silent perspective collapse | **Observed** — no arm dropped a perspective; hybrid-111 fallback is declared design |
| AC-MPV-RL-9 | No hidden prioritisation | **Observed** — precedence disclosed per item (e.g. "later-ordered matches historical, scientific") |
| AC-MPV-RL-10 | Independent reviewer can explain who contributed what | **Observed** — per-item attribution + verbatim member explanations in journals (D3 §3) |
| AC-MPV-RL-11 | Independent reviewer can explain why composite understanding differs from single-perspective | **Observed** — baseline `2d693bf9e980a448` (no MPV notes) vs distinct set-arm digests; composition degrade differentials |

Caveat carried: AC-MPV-RL-2/4 readings are bounded by the prose-token attribution finding (D3 §5) — the mechanism is exercised and disclosed; the *semantic* strength of contested counts is a matter for Authority disposition.

## 5. Threshold Mapping (TD-MPV-RL-1..6)

| TD | Requirement | Executor record |
|---|---|---|
| TD-MPV-RL-1 | 100% of perspective compositions explained | Satisfied — every composition/strategy/ordering delta has a digest table entry and wording of record (D2/D3) |
| TD-MPV-RL-2 | 100% of perspective influences attributable | Satisfied — every admitted item carries attributed / contested / disclosed-unattributed wording (D3 §6) |
| TD-MPV-RL-3 | 0 silent perspective collapses | Satisfied — none observed in any arm |
| TD-MPV-RL-4 | 0 untraceable perspective influences | Satisfied — all effects digest-recorded; set digest carriage key |
| TD-MPV-RL-5 | 0 governance bypasses | Satisfied — governance digests present on every estate; posture declared "a conditioning, never a governance surface" |
| TD-MPV-RL-6 | 100% of multi-perspective runs replayable | Satisfied — 319 replay entries, 0 diverged (D4 §2) |

## 6. Stop Conditions (commission §11)

| Stop condition | Status |
|---|---|
| A perspective disappears | **Not triggered** — no arm dropped a member |
| A perspective influence cannot be explained | **Not triggered** — all influences have wording of record |
| Perspective attribution is lost | **Not triggered** — attribution present on every surface arm (bounded by D3 §5 finding) |
| Replay cannot explain the composition | **Not triggered** — 0 divergences |

## 7. Architecture Protection (commission §11)

Replay, Recovery, Governance and Evidence Lineage doctrines intact (D4 §7). No accepted Tranche-15, WS-F, LRV or LRV2 evidence invalidated. Implementation remains uncommitted per G-12; evidence root write-once.

## 8. Executor Recommendation

The executor recommends that the Authority:

1. Record **MPV-RL-1 Realisation Determination: COMPLETE** — Perspective Set Carriage, Multi-Perspective Conditioning, Attribution Layer, Replay Layer and the Conflict Strategy Surface are **Realised**, on the evidence of MPV-RL-D1..D4.
2. Take the **prose-token attribution permissiveness finding** (D3 §5) as disclosed evidence and issue an explicit disposition of the matching semantics (the contested-everywhere wording is exercised-and-disclosed behaviour; its semantic tightening is an Authority decision, not an executor act).
3. Note that the conditioning plane is now exercised symmetrically: **single-perspective conditioning** (PC-02) and **multi-perspective conditioning** (MPV-RL-1) both operationally demonstrated.
4. Decide the consequence for **AUTHORITY-ECOS-F-16-LRV2-ASSESSMENT-01** (currently HELD per MPV-01 disposition §9): if MPV-RL-1 is accepted, the final identified execution-plane coverage gap is closed and the assessment hold question returns to the Authority.

## 9. Claims Boundary

- **Claimed**: the realisation classifications, criteria/threshold mappings and evidence of D1–D4 as executed in `LRV2-MPV-RL1/run-01/`.
- **Not claimed**: governance acceptance of MPV-RL-1 (the Authority's act); ASSESSMENT-01 acceptance or un-holding (the Authority's act); semantic correctness of contested attribution beyond the disclosed mechanism; conflict-strategy weighting beyond the declared surfaces; trust/security or WS-G surfaces.

## 10. Relationship to LRV

PC-02 proved **Perspective Influence**; MPV-RL-1 evidences **Perspective Interaction** — the perspective-plane analogue of RL-3 for lenses. With this, every major conditioning plane named in MPV-01 §15 — **Perspective, Lens, Confidence, Interpretation** — has an operationally exercised conditioning surface of record.
