# WSG-PF7 — Pathfinder Determination Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§10 WSG-PF7; ADDENDUM-01 §2 PF-P5; ADDENDUM-02 §11 Exit Criteria)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / test run / accepted record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%). This report aggregates WSG-PF1..PF6 and WSG-PF-E1..E3 and recommends a disposition posture to the Authority.

## 1. Determination

**Determination of record:** the accepted **Stewardship Service Pattern (SP-1..SP-6) is
REUSABLE and TRANSFERABLE** beyond RegistryHub.

- All six invariants are dispositioned **ACCEPTED with zero deviations** for Pathfinder
  (WSG-PF6 §8) — against a stewardship domain materially unlike the registry domain in state
  profile, write posture and consumer class.
- The Pathfinder stewardship boundary is **explicit**: Pathfinder stewards Discovery, Navigation,
  Path Analysis and Collection Traversal (WSG-S3 of record) and is distinct from RegistryHub
  (finds knowledge vs serves meaning), from Synthesis (locates vs forms understanding) and from
  Governance (explains its own decisions vs decides) — AC-WSG-PF8/9/10 dischargeable from the
  inventory of record (WSG-PF1).
- The discovery capability beneath Pathfinder is **real, exercised and governed**: B-8 executor,
  DM-1 six-stage governed chain with monotonic narrowing and full chain-trace replay artefacts,
  SDK parity, cross-provider byte-determinism, fail-closed refusals, and a no-result contract
  honoured as valid completion.

**Inference:** Pathfinder as a *service definition and pattern validation* is complete at
definition/assessment level. What does not yet exist is the Pathfinder *command realisation*
beyond discovery — and the commission's own structure anticipated this, defining Phase-2 as the
test of pattern reusability rather than a realisation commission.

## 2. Realisation-gap register

Every gap is classified: **DEFINITION-COMPLETE** (behaviour of record is fully specified; execution
awaits a realisation commission) or **REQUIRES-REALISATION** (mechanism itself must be built).

| # | Gap | Classification | Definition of record | Notes |
|---|---|---|---|---|
| G-1 | `pathfinder traverse` / `pathfinder explore` / `pathfinder collections` / `pathfinder relationships` / `pathfinder explain` command surfaces | REQUIRES-REALISATION | WSG-PF2 §3–5 (command model of record); traversal model WSG-PF3 §2 (depth-bounded FA-RELATIONSHIP walk, 4 admissibility conditions, dead end = valid completion) | Command family belongs inside `cmd/lattice` per WSG-PF2 §3 option (a) — no Makefile change required; a new `cmd/` binary would require one |
| G-2 | Relationship traversal mechanism | REQUIRES-REALISATION | WSG-PF3 §2 — walk over aggregate Incoming/Outgoing Relationship References; read-only over immutable certified records | No traversal walk exists in the runtime today (only collection-parent cycle walk + fidelity walk) |
| G-3 | Relationship participation vocabulary | REQUIRES-REALISATION | WSG-PF3 §4 — must be registry/contract-driven, **never invented** | `FA-RELATIONSHIP.Type` is a VocabularyReference, not a closed enum; code vocabularies are partial (`Supports/Contradicts` strategy; lens vocabulary lowercase) — title-case Corroborates/Derives/Challenges absent from Go code |
| G-4 | Goal-oriented discovery + filter dimensions (F-1..F-7) | REQUIRES-REALISATION | WSG-PF2 §6 filter model; ADDENDUM-03 §5–6 | B-8 request key set is closed (`request`/`scope.classes`/`materialisation`) — no goal input, no text search, no filter dimensions today |
| G-5 | Membership-level collection constraints | REQUIRES-REALISATION | WSG-PF2 §7; ADR-0125 member-class constraint respected | DM-8 collection filter is class-level ("narrows, never widens" — exercised); B-4 membership behaviour exists |
| G-6 | VR-1..4 session-level version identities | REQUIRES-REALISATION (partial) | Register revision disclosed everywhere (`RegisterRevision = 18` pinned + enforced; chain trace, audits, `Session.Revision()`) | Discovery/Traversal/Runtime version identity constants do not exist; SP-4 accepted with this flagged partial |
| G-7 | Dedicated PF-E10x typed codes | REQUIRES-REALISATION (naming layer) | WSG-PF3 §6 mapping — codes are a naming layer over realised ET-1/ET-2 classes | E104/E105/E107/E108 exercised; E100 at class level; E106/E109 partial; E101/E102/E103 gated on G-1/G-2 |
| G-8 | Session-addressable explanation (`explain session=…`) | REQUIRES-REALISATION | WSG-PF2 §5; chain trace is the realised explanation substrate | DM-1 `ChainTrace.Render()` already satisfies the ADDENDUM-04 execution-plan requirement (per-stage in/out counts, decisions, digest) — the explanation layer exists for discovery; session addressing remains |
| G-9 | PF-DI1/DI2 + PF-RI1/RI2 differential execution | REQUIRES-REALISATION | WSG-PF5 §4 — scenarios defined, comparison dimensions fixed | Cannot execute against current surfaces: requires G-4 (goal/filters) and G-2 (traversal); CF-LRV2-1/2 remain ACTIVE, destinationed here |

**Fact:** no gap reopens an accepted finding. G-1..G-9 are additive realisation requirements under
the accepted service pattern; none modifies runtime, governance, replay or recovery doctrine.

## 3. Acceptance criteria assessment — AC-WSG-PF1..28

Statuses: **SATISFIED (EXERCISED)** — satisfied with executed evidence; **SATISFIED (DEFINITION)**
— satisfied at definition level with exercised substrate where it exists; **PARTIALLY SATISFIED —
GATED** — existing-surface portions exercised, remaining portions gated on realisation register.

| AC | Criterion | Status | Anchor |
|---|---|---|---|
| AC-WSG-PF1 | Pathfinder responsibilities defined | **SATISFIED (DEFINITION)** | WSG-PF1; WSG-S3 of record |
| AC-WSG-PF2 | Discovery surfaces defined | **SATISFIED (EXERCISED)** | WSG-PF2; exercised CLI/SDK discovery |
| AC-WSG-PF3 | Traversal model defined | **SATISFIED (DEFINITION)** | WSG-PF3 §2; G-2 |
| AC-WSG-PF4 | SP-1..SP-6 formally dispositioned | **SATISFIED (EXERCISED)** | WSG-PF6 — 6/6 ACCEPTED, zero deviations |
| AC-WSG-PF5 | Discovery Influence reviewed | **SATISFIED (DEFINITION)** | WSG-PF5 PF-I1 — Influence NOT ESTABLISHED, SR-2 maintained |
| AC-WSG-PF6 | Relationship Influence reviewed | **SATISFIED (DEFINITION)** | WSG-PF5 PF-I2 — Influence NOT ESTABLISHED, SR-2 maintained |
| AC-WSG-PF7 | Scaling model documented | **SATISFIED (EXERCISED)** | WSG-PF4 — readers scale independently (byte-determinism exercised) |
| AC-WSG-PF8 | Independent reviewer can explain why Pathfinder exists | **SATISFIED (DEFINITION)** | WSG-PF1 §stewardship derivation |
| AC-WSG-PF9 | Independent reviewer can explain Pathfinder ≠ Synthesis | **SATISFIED (DEFINITION)** | WSG-PF1 — locates vs forms |
| AC-WSG-PF10 | Independent reviewer can explain Pathfinder ≠ RegistryHub | **SATISFIED (DEFINITION)** | WSG-PF1 — finds vs serves meaning |
| AC-WSG-PF11 | Every discovery decision explainable | **PARTIALLY SATISFIED — GATED** | Chain trace exercised for discovery (WSG-PF3 §1); explanation command G-8 |
| AC-WSG-PF12 | Every traversal replayable | **PARTIALLY SATISFIED — GATED** | G-1/G-2; no traversal exists yet |
| AC-WSG-PF13 | Every discovery result attributable | **PARTIALLY SATISFIED — GATED** | Result records persisted + digested (exercised); attribution at command level gated |
| AC-WSG-PF14 | Relationship influence explicitly classified | **SATISFIED (DEFINITION)** | WSG-PF5 PF-I2 |
| AC-WSG-PF15 | Discovery influence explicitly classified | **SATISFIED (DEFINITION)** | WSG-PF5 PF-I1 |
| AC-WSG-PF16 | Independent reviewer can reconstruct a discovery path | **PARTIALLY SATISFIED — GATED** | DM-1 chain trace reconstructable today (exercised); traversal paths gated |
| AC-WSG-PF17 | Canonical fixture corpus exercised | **PARTIALLY SATISFIED — GATED** | Fixture encoding of record (WSG-PF2 §7); B-8 corpus (28 fixtures) exercised; PF-FIX-1..4 gating on G-4/G-5 |
| AC-WSG-PF18 | Canonical query corpus exercised | **PARTIALLY SATISFIED — GATED** | Q-1..Q-5 gated on G-1/G-4; query-plane analogues exercised |
| AC-WSG-PF19 | Canonical filter corpus exercised | **PARTIALLY SATISFIED — GATED** | F-1..F-7 gated on G-4; capability-advertisement refusals exercised (PF-E104) |
| AC-WSG-PF20 | Error contract exercised | **PARTIALLY SATISFIED — GATED** | E104/E105/E107/E108 + E100-class exercised (WSG-PF-E1..3 PF-E3); E101/E102/E103/E106/E109 gated (G-7) |
| AC-WSG-PF21 | No-result contract exercised | **SATISFIED (EXERCISED, discovery + query planes)** | pf-nr1-zero record, exit 0, empty-set digest; query zero-result; traversal NR-3 gated |
| AC-WSG-PF22 | Reviewer explains success/failure/nothing-found from evidence alone | **PARTIALLY SATISFIED — GATED** | Failure + nothing-found explainable today (exercised); traversal-plane cases gated |
| AC-WSG-PF23 | Execution plan visible | **SATISFIED (EXERCISED, discovery plane)** | DM-1 `ChainTrace.Render()` = execution plan of record (WSG-PF3 §1) |
| AC-WSG-PF24 | Candidate-set reduction visible | **SATISFIED (EXERCISED, discovery plane)** | Chain trace per-stage counts; monotonic narrowing enforced |
| AC-WSG-PF25 | Filter interactions visible | **PARTIALLY SATISFIED — GATED** | Class-scope interactions exercised; F-1..F-7 composition gated (G-4) |
| AC-WSG-PF26 | No-result outcomes explainable | **SATISFIED (EXERCISED, discovery + query planes)** | Zero-result record with explanation + digest; traversal dead-end gated |
| AC-WSG-PF27 | Error outcomes explainable | **SATISFIED (EXERCISED, realised surfaces)** | Every exercised refusal names its doctrine and remedy (PF-E3) |
| AC-WSG-PF28 | Developer reconstructs why a result appeared/did not appear | **PARTIALLY SATISFIED — GATED** | Discovery plane satisfied (chain trace); traversal/filter planes gated |

**Summary:** 12 SATISFIED fully, 16 PARTIALLY SATISFIED with exercised substrate and named gating
items — no criterion failed, no criterion unassessed.

## 4. Quantitative thresholds assessment — TD-WSG-PF1..10

| TD | Threshold | Assessment |
|---|---|---|
| TD-WSG-PF1 | 100% of Pathfinder responsibilities mapped | **SATISFIED** — WSG-PF1 (realised + proposed, all stewardship-owned) |
| TD-WSG-PF2 | 100% of SP-1..SP-6 dispositioned | **SATISFIED** — WSG-PF6, 6/6 ACCEPTED |
| TD-WSG-PF3 | 100% of carry-forward discovery findings reviewed | **SATISFIED** — CF-LRV2-1/2 reviewed and classified (WSG-PF5), destinationed to realisation |
| TD-WSG-PF4 | 0 unclassified discovery surfaces | **SATISFIED** — every surface classified realised/proposed/gated (WSG-PF2, PF-E1) |
| TD-WSG-PF5 | 0 unexplained Pathfinder responsibilities | **SATISFIED** — every responsibility carries a stewardship derivation |
| TD-WSG-PF6 | 100% of discovery outcomes explained | **SATISFIED at exercised surfaces; GATED at realisation surfaces** — all exercised discovery outcomes produced explanations; full coverage requires G-1/G-4 |
| TD-WSG-PF7 | 100% of traversals replayable | **GATED** — no traversal exists; replay model of record (WSG-PF3 §2); cannot be assessed without G-2 |
| TD-WSG-PF8 | 100% of discovery influence claims evidenced | **SATISFIED** — exactly one influence claim of record: NOT ESTABLISHED (WSG-PF5), evidenced by the accepted LRV2 record; no unevidenced claim exists |
| TD-WSG-PF9 | 100% of relationship influence claims evidenced | **SATISFIED** — same posture as TD-WSG-PF8 (WSG-PF5) |
| TD-WSG-PF10 | 0 unexplained traversal outcomes | **GATED** — traversal outcomes do not exist yet; definition guarantees explanation (WSG-PF3 §2) |

## 5. Exit-criteria posture (ADDENDUM-02 §11)

| Exit requirement | Posture |
|---|---|
| All commands defined | **MET** — command model of record (WSG-PF2); realisation gated (G-1) |
| All scenarios executed | **NOT MET — GATED** — PF-CS/PF-DI/PF-RI require realisation (G-1..G-4, G-9) |
| Discovery Influence classified | **MET** — PF-I1: NOT ESTABLISHED (WSG-PF5) |
| Relationship Influence classified | **MET** — PF-I2: NOT ESTABLISHED (WSG-PF5) |
| Versioning rules verified | **PARTIAL** — register revision verified everywhere; VR-1..4 session identities gated (G-6) |
| Compatibility rules verified | **MET at assessment level** — no Pathfinder operation invents registry meaning; vocabulary derivation constrained (WSG-PF3 §4) |
| Failure behaviour verified | **MET for realised surfaces** (exercised); traversal-plane failures gated |
| No-result behaviour verified | **MET for realised planes** (exercised); traversal dead-end gated |
| AC-WSG-PF1..16 | Assessed — §3 |
| AC-WSG-PF17..28 (addenda) | Assessed — §3 |
| TD-WSG-PF1..10 | Assessed — §4 |

## 6. Recommended disposition posture

**Recommendation to Authority:** Phase-2 is recommended as **definition/assessment COMPLETE**, on
the precedent of Phase-1 (RegistryHub), where the disposition accepted the service pattern and
definition while deferring the one materially new capability (`registry resolve`) to a future
realisation. The Phase-2 analogue is larger but structurally identical:

1. **ACCEPT** the deliverables WSG-PF1..PF7 and PF-E1..E3 and the determinations herein:
   pattern REUSABLE/TRANSFERABLE (SP-1..6, zero deviations); stewardship boundary explicit;
   influence classifications of record (PF-I1/PF-I2: NOT ESTABLISHED — SR-2 maintained, no silent
   promotion); scaling posture of record (readers scale independently; writes governance-coupled).
2. **REGISTER** the realisation-gap register (§2, G-1..G-9) as the mandatory scope of a **Pathfinder
   Realisation Commission**, with CF-LRV2-1/2 differential execution (G-9) as its headline
   acceptance gate — the first opportunity in the programme to move the two oldest SR-2 findings to
   evidenced verdicts.
3. **CONFIRM** that COMPLETE · ACCEPTED for Phase-2 as a whole (per ADDENDUM-02 §11) attaches upon
   realisation, exactly as `registry resolve` attached to Phase-1 acceptance as a future
   implementation item.

**Observation of record (Fact):** the discovery corpus seeds pin register revision 13 while the
executor enforces revision 18. Recorded as a tension in WSG-PF1; no runtime behaviour diverged
(corpus tests green); flagged for the realisation commission to align fixture revisions explicitly
rather than silently.

## 7. Authority observation invited

The programme asked (ADDENDUM-01 §11) whether the RegistryHub pattern is genuinely reusable or
merely registry-specific. The evidenced answer is: **reusable** — two domains, one pattern, zero
deviations. The second question the programme posed (ADDENDUM-01 §13) — whether discovery and
relationship behaviour should remain *structurally exercised* or become *operationally proven* —
is now formally gated behind the Pathfinder Realisation Commission, with the differential scenarios
defined and waiting. The pattern is proven; the influence question is the remaining frontier.
