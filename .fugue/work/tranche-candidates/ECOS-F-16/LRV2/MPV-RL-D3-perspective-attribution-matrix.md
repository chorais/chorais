# MPV-RL-D3 — Perspective Attribution Matrix

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-MPV-RL-1 (§3 MPV-RL-1C Attribution Layer, §8 AC-MPV-RL-2/3/4/7/10, §9 TD-MPV-RL-1/2/3, §11 Stop Conditions)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** as MPV-RL-D1. Attribution outputs are `lattice understand` stdout captures at `run-01/o1-operational/attribution/` (journals do not carry finding statements — attribution evidence lives on the understanding surface).

---

## 1. Purpose

MPV-RL-D3 evidences the realised Attribution Layer: for composite understandings, the runtime discloses **which declared perspective(s) contributed each admitted item**, resolved under the declared conflict strategy, with no silent collapse. It also records — honestly and without remediation-by-edit — an empirical finding about attribution matching semantics that the Authority must disposition.

## 2. Attribution Matrix (13 operational-surface arms)

Two declaration paths were exercised on the identical estates, question sets and evidence:

- **Path A — no `-perspective-explanations` declared** (13 `understand-*-set` arms): attribution proceeds by **member-name substring matching** only.
- **Path B — full declared explanations** (13 `attribution-*` arms): member explanations are declared inputs; matching considers explanation tokens as well as names.

| Arm | Strategy | Set | Contested | Attributed | Unattributed | Result digest |
|---|---|---|---|---|---|---|
| understand-r1-baseline | *(no set)* | — | 0 | 0 | 0 | `2d693bf9e980a448` |
| understand-r1-set-visibility | visibility | religious, historical, scientific | 0 | 6 | 2 | `c572c04f2e021fd5` |
| understand-r1-set-priority | priority | 〃 | 0 | 6 | 2 | `4cbff96ab416e798` |
| understand-r1-set-ordered-shr | ordered (shr) | 〃 | 0 | 6 | 2 | `cc552aa23141512a` |
| understand-r1-set-ordered-rhs | ordered (rhs) | 〃 | 0 | 6 | 2 | `2ea61ee7b36364e8` |
| understand-r1-set-weighted-211 | weighted | 〃 | 0 | 6 | 2 | `e4cc4866a033968e` |
| understand-r1-set-hybrid-111 | hybrid | 〃 | 0 | 6 | 2 | `fcce53120d5d081f` |
| understand-r2-set-visibility | visibility | scientific, economic, policy | 0 | 0 | 8 | `b847a6865b63661a` |
| understand-r4-set-visibility | visibility | clinical, financial, patient | 0 | 6 | 2 | `c3e37239897655a8` |
| understand-r5-set-visibility | visibility | historical, economic, cultural | 0 | 0 | 8 | `da27679efdc3a93b` |
| understand-i1-set-priority | priority | operational, governance, preservation | 0 | 6 | 2 | `ac4c2cabcf44e57b` |
| understand-i2-set-ordered | ordered | evolution, preservation, governance | 0 | 4 | 4 | `cfa2bc8654e0b7e2` |
| understand-i3-set-visibility | visibility | stewardship, governance, operational | 0 | 0 | 8 | `1a4716addc05f4c6` |

Path A summary: own-stem items read `attributed to declared perspective <name>`; the neutral posture record reads `unattributed (absence disclosed)`. The R2/R5/I3 "clean corpus" descriptor-header design (explanation tokens anchored to own records) **holds on this path**.

| Arm | Strategy | Set | Contested | Attributed | Unattributed | Result digest |
|---|---|---|---|---|---|---|
| attribution-r1-visibility | visibility | religious, historical, scientific | **8** | 0 | 0 | `9061aa7a28825bc9` |
| attribution-r1-priority | priority | 〃 | 0 | 8 | 0 | `c7d1bf4ac0a26c9a` |
| attribution-r1-ordered-shr | ordered (shr) | 〃 | 0 | 8 | 0 | `7b96d0ada07b711d` |
| attribution-r1-ordered-rhs | ordered (rhs) | 〃 | 0 | 8 | 0 | `49297de3da257b15` |
| attribution-r1-weighted-211 | weighted | 〃 | 0 | 8 | 0 | `c11d3075b51ea562` |
| attribution-r1-hybrid-211 | hybrid | 〃 | 0 | 8 | 0 | `abdc3c0441cba5e4` |
| attribution-r1-hybrid-111 | hybrid (equal w) | 〃 | **8** | 0 | 0 | `fb70c8f7ae043d8e` |
| attribution-r2-visibility | visibility | scientific, economic, policy | **8** | 0 | 0 | `4482b4dc345f280f` |
| attribution-r4-visibility | visibility | clinical, financial, patient | **8** | 0 | 0 | `8a25e9b89616e505` |
| attribution-r5-visibility | visibility | historical, economic, cultural | **8** | 0 | 0 | `0a56b8dcfe4a0989` |
| attribution-i1-priority | priority | operational, governance, preservation | 0 | 8 | 0 | `f5c08bd9326c9ba5` |
| attribution-i2-ordered | ordered | evolution, preservation, governance | 0 | 8 | 0 | `d45008d41bd821b1` |
| attribution-i3-visibility | visibility | stewardship, governance, operational | **8** | 0 | 0 | `db957d1e5772c1ef` |

Path B summary: with full prose explanations declared, **every corpus — including the "clean" R2/R5/I3 corpora — shows contested-everywhere attribution under the visibility strategy** (8/8 items `contested between declared perspectives …, all matches attributed, no winner selected`). Resolution strategies resolve the universal contest deterministically with declared precedence fully disclosed (8/8 attributed).

## 3. Verbatim Attribution Wording (selected)

- **R1 ordered-rhs** (declared order religious → historical → scientific; all matches disclosed):
  > `attributed to declared perspective religious with later-ordered matches historical, scientific (ordered strategy: declared-order precedence; later-ordered matches disclosed)`
  Applied uniformly to all 8 admitted items, including the scientific germ-theory record — the precedence result is disclosed per item, not hidden.
- **R2 visibility** (contested-everywhere):
  > `contested between declared perspectives scientific, economic, policy (visibility strategy: all matches attributed, no winner selected)`
- **R1 baseline (no set)**: carries no MPV notes — the unchanged PC-02 single-perspective posture (result digest `2d693bf9e980a448`, distinct from every set arm).

## 4. Strategy Resolution of the Universal Contest

Every resolution strategy resolves contested attribution **deterministically with declared precedence disclosed**: priority (`attributed to declared perspective <first>`), ordered (declared-order precedence with later-ordered matches disclosed), weighted and hybrid-211 (declared weights), hybrid-111 (equal declared weights → visibility fallback wording, as designed). No strategy silently reconciles or drops a perspective (AC-MPV-RL-8/9); attribution wording on every finding/proposal line names the contributing perspective(s) explicitly (AC-MPV-RL-2/10).

## 5. Finding of Record — Prose-Token Attribution Permissiveness (carried to the Authority)

Root cause, established from `internal/generation/echo.go` `perspectiveAttribution` (sha256 `875de6e3…`):

- A member **matches** an item when any **≥4-rune whitespace token of its declared explanation** is a substring of the item basis.
- On this surface the item basis quote is the **default selection explanation** — *"included by the default selection posture — no Perspective rule decided this item"* — which contains the word **"perspective"**; every declared prose explanation also contains "perspective". Generic prose vocabulary therefore **universalises matching** under Path B: any declared explanation matches every default-selection item, producing contested-everywhere under visibility.
- Secondary instance of the same permissiveness: the R2 scientific explanation's token **"transition"** is a substring of the economic record id `CARBON-PRICE-TRANSITION-01`.

**Classification (executor):** this is a finding about **prose-token attribution permissiveness on the deterministic path**, *not* a failure of the conflict-strategy surface or of carriage. Attribution remains a deterministic, replayable, disclosed function of the declared set, strategy and basis (AC-MPV-RL-2/3/7 posture holds). The contested-everywhere wording materially strengthens the contested-attribution evidence corpus (AC-MPV-RL-4/5) while the "clean corpus" expectation of the R2/R5/I3 descriptor headers is shown to be **path-dependent** (holds on Path A only).

**Discipline of record:** no descriptor edits and no matching-semantics edits were made to produce cleaner-looking numbers; the finding is recorded as evidence. Per commission §11 (stop conditions), influence remains traceable and distinguishable — no stop condition triggered. The disposition of the matching semantics (tighten token matching, re-basis the default selection explanation, or accept as disclosed behaviour) **belongs to the Authority**; this deliverable makes no such change.

## 6. Threshold Mapping (partial; final determination in MPV-RL-D5)

- TD-MPV-RL-2 (100% of perspective influences attributable): every admitted item on every arm carries explicit attribution wording (attributed / contested / unattributed-with-disclosure). No unattributed influence exists — "unattributed" is itself a disclosed attribution class.
- TD-MPV-RL-3 (0 silent perspective collapses): no arm dropped a perspective; contested wording preserves all matches.
- AC-MPV-RL-4/5 (conflicts visible, no silent collapse): satisfied by construction on both paths.

## 7. Limitations

- The matching-semantics finding bounds how strongly Path B contested counts may be read as *semantic* contest; they are evidence that **the attribution mechanism is exercised and discloses**, not that every contested item is a genuine inter-perspective disagreement.
- Attribution evidence is surface-level stdout (journals carry digests only); digests per arm are recorded in the ledger.

## 8. Acceptance Recommendation (executor, advisory)

The executor recommends the Authority record the **Attribution Layer as Realised with a disclosed prose-token permissiveness finding** (MPV-RL-1C), take the two-path matrix (§2) as the attribution evidence of record, and disposition the matching semantics explicitly (§5) rather than by inference. Determination remains the Authority's act.
