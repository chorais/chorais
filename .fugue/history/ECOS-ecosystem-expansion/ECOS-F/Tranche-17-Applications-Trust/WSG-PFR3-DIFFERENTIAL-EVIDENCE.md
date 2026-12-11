# WSG-PFR3 — Pathfinder Differential & Influence Evidence (Verbatim)

> Commission: AUTHORITY-ECOS-F-17-WS-G-PATHFINDER-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01)
> Provenance: all excerpts below are **verbatim** from the executed battery under `/tmp/pfr-evidence/` (binary built from `cmd/lattice`; estate `/tmp/pfr-estate`, 18 records; pristine snapshot taken after the discover commands and before the first governed differential write). Excerpts are abridged only where marked `[…]`; nothing else is altered. Replay byte-identity was verified with `diff` (harness capture-label line only; runtime output byte-identical).

## 1. Differential PF-DIFF-001 — Discovery Influence (PF-DI1 vs PF-DI2) — verbatim

`=== 20-diff-discovery ===` (file `20-diff-discovery.txt`):

```
PATHFINDER: DIFFERENTIAL (kind: discovery)
versions: discovery PF-DV-1 · runtime PF-RV-1 · traversal PF-TR-1 · relationship interpretation PF-RIV-1 · scope PF-SV-1 · explanation PF-EV-1 (register revision 18)
declared differential identity: pf-diff-001 (never defaulted — replay byte-identity)
declared inputs (identical across arms; the candidate set is the only variable): perspective fa-perspective-001 · lenses  · question "What does the estate assert about governance and climate?" · confidence basis 0.9, 0.8
candidate digest discipline: SHA-256 over canonical Class/ID candidate lines

— ARM PF-DI1 (discovery blind)

— ARM PF-DI2 (discovery enabled)
arm posture: arm posture: scoped enumeration + visibility evaluation (B-7) over FA-ASSERTION; discovery behaviour never consulted
  enumerated: 6
  denied at access (B-7; counted content-free): FA-ASSERTION/asrt-mesh-001
candidates: 5
candidate digest: 61f3e70ef778d975f308ee2ab1e8e2e968c87fdf4821340ba11885bd5b4a274c
governance visibility: the blind arm persists no governed evidence (enumeration and evaluation only)
arm posture: arm posture: governed DM-1 chain (governance filter, visibility gate, collection, discovery, designation, resolution) over FA-ASSERTION — the discovery-enabled arm of record
  discovery record of record: FD-DISCOVERY-RESULT-RECORDS/pf-diff-001 (governance visibility: the enabled arm persists its governed evidence; the blind arm persists nothing)
DISCOVERY CHAIN — request pf-diff-001
  scope: FA-ASSERTION
  STAGE GOVERNANCE-FILTER — in 6, out 5 — authority consultation per scope class plus pre-discovery B-7 visibility evaluation
    authority consulted: class FA-ASSERTION (mode class, revision 18, regime RG-1)
    B-7 DENIED FA-ASSERTION/asrt-mesh-001 (content-free; counted, never content-identified)
    governance filter admitted 5 of 6 enumerated candidates; 1 visibility denials counted content-free
  […] COLLECTION-FILTER in 5 out 5 · DISCOVERY in 5 out 5 (record FD-DISCOVERY-RESULT-RECORDS/pf-diff-001) · RANKED-CANDIDATES in 5 out 5 · DESIGNATION-HANDOFF in 5 out 5 · REFERENCE-RESOLUTION in 5 out 5 (all ACTIVE, visible, content delivered)
  NARROWING: enumerated 6 > governed 5 > collected 5 > discovered 5 > designated 5 > resolved 5 (monotonic true)
  DISCOVERY RECORD: FD-DISCOVERY-RESULT-RECORDS/pf-diff-001
  ORDERING DIGEST: 61f3e70ef778d975f308ee2ab1e8e2e968c87fdf4821340ba11885bd5b4a274c
  VISIBILITY DENIALS (content-free): 1
candidates: 5
candidate digest: 61f3e70ef778d975f308ee2ab1e8e2e968c87fdf4821340ba11885bd5b4a274c

— UNDERSTANDING (arm PF-DI1)
working set digest: afa5e3f161002dfa4a69f419cdfc06da1452a9a7c8bad6e1a2ee059258c5d060
result digest: 11eb8b4204bdc925c08ec7ba55dbeb23dd6fb75f73b036d4b555bc6a810f74e7
document digest: eed2b959903332c7be6a7cd5f580025c54cfd691c34460bfd147a71eddcdbc2e
summary: Perspective-conditioned echo interpretation: 5 prioritised items under understanding strategy lattice-operational-strategy/v1 resolving the question "What does the estate assert about governance and climate?" from within the declared perspective "fa-perspective-001".

— UNDERSTANDING (arm PF-DI2)
working set digest: afa5e3f161002dfa4a69f419cdfc06da1452a9a7c8bad6e1a2ee059258c5d060
result digest: 11eb8b4204bdc925c08ec7ba55dbeb23dd6fb75f73b036d4b555bc6a810f74e7
document digest: eed2b959903332c7be6a7cd5f580025c54cfd691c34460bfd147a71eddcdbc2e
summary: Perspective-conditioned echo interpretation: 5 prioritised items under understanding strategy lattice-operational-strategy/v1 resolving the question "What does the estate assert about governance and climate?" from within the declared perspective "fa-perspective-001".

— EVIDENCE CLASS: CANDIDATE FORMATION
PF-DI1 candidate digest: 61f3e70ef778d975f308ee2ab1e8e2e968c87fdf4821340ba11885bd5b4a274c
PF-DI2 candidate digest: 61f3e70ef778d975f308ee2ab1e8e2e968c87fdf4821340ba11885bd5b4a274c
classification: NO DIFFERENTIAL OBSERVED — the arms formed identical candidate sets (evidence-backed: computed from the executed arms only)

— EVIDENCE CLASS: UNDERSTANDING QUALITY
PF-DI1 result digest: 11eb8b4204bdc925c08ec7ba55dbeb23dd6fb75f73b036d4b555bc6a810f74e7
PF-DI2 result digest: 11eb8b4204bdc925c08ec7ba55dbeb23dd6fb75f73b036d4b555bc6a810f74e7
classification: NO DIFFERENTIAL OBSERVED — identical understanding results over identical declared inputs (evidence-backed)

— EVIDENCE CLASS: GOVERNANCE VISIBILITY
structural posture of record: the discovery-enabled arm persists its governed discovery record (FD-DISCOVERY-RESULT-RECORDS/pf-diff-001); the blind arm persists nothing — a structural consequence of the arm designs, never itself an influence finding

— INFLUENCE CLASSIFICATION OF RECORD
DISCOVERY influence: NOT ESTABLISHED — no differential observed in either evidence class; influence is neither asserted nor assumed (AC-PFR-13)
PATHFINDER: DIFFERENTIAL DONE (executed, evidence-backed, replayable over a pristine estate copy)
exit=0
```

## 2. Differential PF-DIFF-002 — Relationship Influence (PF-RI1 vs PF-RI2) — verbatim

`=== 21-diff-relationship ===` (file `21-diff-relationship.txt`):

```
PATHFINDER: DIFFERENTIAL (kind: relationship)
versions: discovery PF-DV-1 · runtime PF-RV-1 · traversal PF-TR-1 · relationship interpretation PF-RIV-1 · scope PF-SV-1 · explanation PF-EV-1 (register revision 18)
declared differential identity: pf-diff-002 (never defaulted — replay byte-identity)
declared inputs (identical across arms; the candidate set is the only variable): perspective fa-perspective-001 · lenses  · question "What does the estate assert about governance and climate?" · confidence basis 0.9, 0.8
candidate digest discipline: SHA-256 over canonical Class/ID candidate lines

— ARM PF-RI1 (relationship blind)

— ARM PF-RI2 (relationship aware)
arm posture: arm posture: scoped enumeration + visibility evaluation (B-7) over FA-ASSERTION; relationship behaviour never consulted
  enumerated: 6
  denied at access (B-7; counted content-free): FA-ASSERTION/asrt-mesh-001
candidates: 5
candidate digest: 61f3e70ef778d975f308ee2ab1e8e2e968c87fdf4821340ba11885bd5b4a274c
governance visibility: the blind arm persists no governed evidence (enumeration and evaluation only)
arm posture: arm posture: blind enumeration (FA-ASSERTION, B-7) widened by exactly one hop of expansion over admissible FA-RELATIONSHIP records
  denied at access (B-7; counted content-free): FA-ASSERTION/asrt-mesh-001
  relationships loaded: 7
  rejected expansion (1): expansion destination not visible at access (B-7 denied; counted content-free): FA-ASSERTION/asrt-mesh-001
  rejected expansion (2): relationship acceptance state "Proposed" ranks below Accepted (B-3 acceptance ranking); hop refused
  rejected expansion (2): relationship type "type" is outside the participation vocabulary of record (PF-RIV-1); hop refused — reported, never silently traversed
  blind candidates: 5; one-hop expansion additions: 1; relationship-aware candidates: 6
candidates: 6
candidate digest: 1d59e5f85ff4b19556bf671e2381e6d8ac37e218f2f2731d75f523d33f2dc583

— UNDERSTANDING (arm PF-RI1)
working set digest: afa5e3f161002dfa4a69f419cdfc06da1452a9a7c8bad6e1a2ee059258c5d060
result digest: 11eb8b4204bdc925c08ec7ba55dbeb23dd6fb75f73b036d4b555bc6a810f74e7
document digest: eed2b959903332c7be6a7cd5f580025c54cfd691c34460bfd147a71eddcdbc2e
summary: Perspective-conditioned echo interpretation: 5 prioritised items under understanding strategy lattice-operational-strategy/v1 resolving the question "What does the estate assert about governance and climate?" from within the declared perspective "fa-perspective-001".

— UNDERSTANDING (arm PF-RI2)
working set digest: 2aa0b39a33a314d752af77a8eab72b5f919d82d9b43eee52348a8955e592d623
result digest: 17e326cb65ff47e112a22899074194fd36e33d45b66c9308bab6afbd7afe4e91
document digest: 88f0c58d8d469899e694b18dda474c7040ea0350be74e478e6af7b12d4f00bf6
summary: Perspective-conditioned echo interpretation: 6 prioritised items under understanding strategy lattice-operational-strategy/v1 resolving the question "What does the estate assert about governance and climate?" from within the declared perspective "fa-perspective-001".

— EVIDENCE CLASS: CANDIDATE FORMATION
PF-RI1 candidate digest: 61f3e70ef778d975f308ee2ab1e8e2e968c87fdf4821340ba11885bd5b4a274c
PF-RI2 candidate digest: 1d59e5f85ff4b19556bf671e2381e6d8ac37e218f2f2731d75f523d33f2dc583
classification: DIFFERENTIAL OBSERVED — the arms formed different candidate sets (evidence-backed: computed from the executed arms only)

— EVIDENCE CLASS: UNDERSTANDING QUALITY
PF-RI1 result digest: 11eb8b4204bdc925c08ec7ba55dbeb23dd6fb75f73b036d4b555bc6a810f74e7
PF-RI2 result digest: 17e326cb65ff47e112a22899074194fd36e33d45b66c9308bab6afbd7afe4e91
classification: DIFFERENTIAL OBSERVED — different understanding results over identical declared inputs (evidence-backed)

— EVIDENCE CLASS: GOVERNANCE VISIBILITY
structural posture of record: neither arm persists governed evidence; relationship awareness is exercised read-only over the estate

— INFLUENCE CLASSIFICATION OF RECORD
RELATIONSHIP influence: DEMONSTRATED VIA UNDERSTANDING QUALITY — the understanding results differ over identical declared inputs, with the candidate set as the only variable (criteria of record: influence is demonstrated only through the understanding-quality differential, AC-PFR-13)
PATHFINDER: DIFFERENTIAL DONE (executed, evidence-backed, replayable over a pristine estate copy)
exit=0
```

**Causal chain (reconstructible from the evidence alone, AC-PFR-14).** The relationship-aware arm widened the blind candidate set by exactly one candidate — `FA-ENGRAM/engram-witness-001`, reached via the single admissible hop `fa-relationship-107` (type Supports, Accepted, lifecycle Proposed, destination resolvable). Every other expansion was rejected with a stated reason (mesh-denied destination; Proposed-below-Accepted rank; out-of-vocabulary type). The understanding working set consequently grew 5 → 6 items, changing the result and document digests. Identical declared inputs (perspective, question, confidence basis); the candidate set is the only variable.

## 3. Differential PF-DIFF-003 — Lens-Conditioned Discovery Differential — verbatim (abridged)

`=== 22-diff-discovery-lens.txt` — identical discovery battery with `-lenses fa-lens-001` added (Draft lens → provisional participation, disclosed):

```
declared inputs (identical across arms; the candidate set is the only variable): perspective fa-perspective-001 · lenses fa-lens-001 · question "What does the estate assert about governance and climate?" · confidence basis 0.9, 0.8
[…]
— UNDERSTANDING (arm PF-DI1)
working set digest: afa5e3f161002dfa4a69f419cdfc06da1452a9a7c8bad6e1a2ee059258c5d060
result digest: 60739843674a5eec2fc104ac2e5f316f2bdfd57fa024c17b7eefe4cd9d01d6a9
document digest: 3a040dee5f5ce9e12545f30a4d3ebd2b30206ffc257e87e8753ef7753f56b8b1
[…]
— EVIDENCE CLASS: CANDIDATE FORMATION
PF-DI1 candidate digest: 61f3e70ef778d975f308ee2ab1e8e2e968c87fdf4821340ba11885bd5b4a274c
PF-DI2 candidate digest: 61f3e70ef778d975f308ee2ab1e8e2e968c87fdf4821340ba11885bd5b4a274c
classification: NO DIFFERENTIAL OBSERVED — the arms formed identical candidate sets (evidence-backed: computed from the executed arms only)
[…]
— INFLUENCE CLASSIFICATION OF RECORD
DISCOVERY influence: NOT ESTABLISHED — no differential observed in either evidence class; influence is neither asserted nor assumed (AC-PFR-13)
exit=0
```

**Observation (evidence-backed).** With the lens added, understanding digests move from `11eb8b42…/eed2b959…` to `60739843…/3a040dee…` — lens conditioning demonstrably participates in understanding formation through the identical core chain — while the discovery-influence classification remains NOT ESTABLISHED (candidates identical). Conditioning and discovery are independently exercisable variables of the same instrument.

## 4. Replay discipline — verbatim

`=== 30-replay-postestate ===` (re-execution against the post-run estate):

```
— ARM PF-DI1 (discovery blind)

— ARM PF-DI2 (discovery enabled)
PATHFINDER: FAIL (differential): PF-E109 discovery record identity pf-diff-001 already exists — the discovery record identity is the request identity, verbatim; re-execution requires a fresh declared identity or a pristine estate copy (fail closed)
exit=1
```

`=== 31-replay-pristine ===` and `=== 32-replay-rel-pristine ===`: full re-execution of PF-DIFF-001 and PF-DIFF-002 against the pristine estate copy. `diff` verification of record:

```
$ diff /tmp/pfr-evidence/20-diff-discovery.txt /tmp/pfr-evidence/31-replay-pristine.txt
1c1
< === 20-diff-discovery ===
---
> === 31-replay-pristine ===
```

The **only** differing line is the harness capture label; the runtime output is byte-identical (same for 21 vs 32). Replaying the identical declared identity over a pristine estate copy reproduces the execution exactly; over the mutated estate it is typed-refused (PF-E109). Both behaviours are of record and both are correct.

## 5. Determinations of record (from the executed arms only)

| Differential | Candidate formation | Understanding quality | Governance visibility | Influence classification |
|---|---|---|---|---|
| PF-DIFF-001 (discovery) | NO DIFFERENTIAL OBSERVED (`61f3e70e…` ≡ `61f3e70e…`) | NO DIFFERENTIAL OBSERVED (`11eb8b42…` ≡ `11eb8b42…`) | enabled arm persists FD record; blind arm persists nothing (structural) | **DISCOVERY influence: NOT ESTABLISHED** |
| PF-DIFF-002 (relationship) | DIFFERENTIAL OBSERVED (`61f3e70e…` vs `1d59e5f8…`) | DIFFERENTIAL OBSERVED (`11eb8b42…` vs `17e326cb…`) | read-only, neither arm persists | **RELATIONSHIP influence: DEMONSTRATED VIA UNDERSTANDING QUALITY** |
| PF-DIFF-003 (discovery + lens) | NO DIFFERENTIAL OBSERVED | NO DIFFERENTIAL OBSERVED (both arms `60739843…`) | enabled arm persists FD record | **DISCOVERY influence: NOT ESTABLISHED** |

Scope caveat (Inference, stated plainly): the DISCOVERY NOT ESTABLISHED classification is **estate-scoped** — on this estate the governed discovery chain admitted the same five assertions that blind enumeration found (the only B-7 denial, the Mesh assertion, is excluded by both arms alike). The instrument is realised and replayable; the question remains open for estates where governance materially narrows the candidate set (CF-PFR-2). No silent promotion of either outcome has occurred.
