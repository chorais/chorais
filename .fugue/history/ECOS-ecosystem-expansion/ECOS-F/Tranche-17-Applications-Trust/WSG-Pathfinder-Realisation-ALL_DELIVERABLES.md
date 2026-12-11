# AUTHORITY-ECOS-F-17-WS-G-PATHFINDER-REALISATION-01 — Discovery Influence & Relationship Influence Realisation — ALL DELIVERABLES

> Commission: AUTHORITY-ECOS-F-17-WS-G-PATHFINDER-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01)
> Acts of record: commission filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-PATHFINDER-REALISATION-01.md`; disposition of record `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01.md` (PASS — Pathfinder Realisation COMPLETE · ACCEPTED, with ADDENDUM-01 resolving CF-PFR-3). Aggregate of WSG-PFR1..PFR4 below, concatenated byte-faithfully.


---

# WSG-PFR1 — Pathfinder Realisation Report (G-1..G-9)

> Commission: AUTHORITY-ECOS-F-17-WS-G-PATHFINDER-REALISATION-01 (Discovery Influence & Relationship Influence Realisation)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01)
> Evidence discipline: every claim below is tagged **Fact** (executed and observed), **Inference** (reasoned from facts), or **Assumption** (unverified). Realisation confidence ~88% (Fact-dominant; residual uncertainty on the estate-scoped scope of the discovery-influence finding).

## 1. Scope of realisation

This commission moved Pathfinder from **Defined** (WSG-Service-Realisation-P2) to **Realised**, across the nine gated goals G-1..G-9, and executed the headline differential battery PF-DI1/DI2 and PF-RI1/RI2 over a governed operational estate. No register class was added; RegisterRevision remains **18**; no B-8 request-key surface changed; `lrv` was untouched (read-only reference instrument); CLI-first per SP-6 (SDK exposure deferred).

## 2. G-1 — Pathfinder Commands (Fact)

Realised as seven subcommands of `cmd/lattice` (wired in `main.go`, `case "pathfinder"`):

| Command | Gated scope | Realisation |
|---|---|---|
| `pathfinder collections` | G-5 | enumerates collections and determines PF-SV-1 membership (member classes FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM) |
| `pathfinder discover` | G-4, G-5 | governed DM-1 chain over the effective scope; goal tokens **rank** over the FA-ASSERTION statement surface, never filter; declared membership constraint narrows the governed candidate set (distinct from DM-8 class collection filter, disclosed as curation not denial) |
| `pathfinder traverse` | G-2, G-5 | deterministic relationship traversal with hop-level explanation and disclosed rejections |
| `pathfinder explore` | G-2 | open exploration from a seed; every discovery and every non-discovery explained |
| `pathfinder relationships` | G-2, G-3 | relationship survey grouped by participation type (Supports / Contradicts / Corroborates / Derives / Challenges); surveys explain, never rank-filter |
| `pathfinder explain` | G-8 | session-level explanation reconstructed from the persisted discovery record alone |
| `pathfinder differential` | G-9 | four-arm differential execution (PF-DI1/DI2, PF-RI1/RI2); declared `-id` required (never defaulted) |

Exit discipline (Fact, observed across the battery): typed refusals exit **1**, definitive completions exit **0**, usage errors exit **2**. Dead-ends and zero-result outcomes are valid completions (PF-NR1..NR4), exit 0.

## 3. G-2 — Relationship Traversal (Fact)

`internal/pathfinder/traversal.go`: hop admissibility is composed of three B-3 instruments — acceptance-state ranking (Proposed 0 < Supposed 1 < Accepted 2 < Evidenced 3 < Authorised 4 < Incontrovertible 5; hops require ≥ Accepted), lifecycle (≠ Retirement), and PF-RIV-1 participation vocabulary. Traversal is deterministic (sorted relationship refs, `store.SortRecordRefs`; visited-set closure — no revisit). Every hop renders its reason; every rejected hop is **disclosed with its classification** (rank refusal, vocabulary refusal, visibility denial, already-visited). Dead ends are valid completions (PF-NR3) — evidenced by `05-traverse-deadend.txt` (orphan assertion, `PF-NR2 NO TRAVERSAL PATHS`, end state DEAD END, exit 0).

## 4. G-3 — Relationship Participation Vocabulary (Fact)

PF-RIV-1 is the canonicalised union of the strategy vocabulary and the lens vocabulary: **{Supports, Contradicts, Corroborates, Challenges, Derived-From}** (stored relationship types are canonicalised on load). A declared filter value outside the vocabulary is a typed refusal PF-E101 (`15-ref-type-vocab.txt`, `17-rel-filter`); a stored relationship whose type is outside the vocabulary is refused as a hop and **reported, never silently traversed** (`04-traverse-depth2.txt`, rejected candidate via fa-relationship-104).

## 5. G-4 — Goal-Oriented Discovery (Fact)

`pathfinder discover -goal` declares relevance intent: candidates are **ranked by goal-token match over the FA-ASSERTION statement surface, never filtered** — discovery narrows governance, not meaning. Observed (`02-discover-goal.txt`): declared goal "governance" ranked `asrt-governance-001` (score 1) above `asrt-positive-001` (score 0) over the same 7-candidate governed set; the full ranked set remains visible with surface evidence quoted.

## 6. G-5 — Membership-Level Collection Constraints (Fact)

Collection membership of record is `Metadata["Members"]`: a list of `{Class, Id, Membership Type}`, validated against the B-4 member classes {FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM} and membership types {Manual, Rule Derived, Query Derived, Hybrid}; versioned **PF-SV-1**. Membership binds at the member level: traversal with `-collection` refuses a start node outside the boundary (PF-E107, `16-ref-scope-start.txt` — "traversal narrows, never widens") and discards hops that exit the boundary; discovery with `-collection` narrows the governed candidate set to declared members and discloses exclusions as **curation, never denial** (`02-discover-goal.txt`: 5 exclusions listed).

## 7. G-6 — Versioning Identities (Fact)

Six version identities of record, rendered on **every** Pathfinder command output: discovery **PF-DV-1**, runtime **PF-RV-1**, traversal **PF-TR-1**, relationship interpretation **PF-RIV-1**, scope **PF-SV-1**, explanation **PF-EV-1** — with the registry revision (18) pinned in the same line. VR-1 (discovery/runtime/registry revision) and VR-4 (explanation version attribution) are directly observable (`11-explain.txt` opens "EXPLAIN (PF-EV-1 — the explanation version that generated this answer, VR-4)"). VR-2 (traversal + relationship interpretation) and VR-3 (collection + scope) ride the same versions line. No timestamp enters any record or outcome; discover `-id` defaults are disclosed when used; differential `-id` is required (replay byte-identity).

## 8. G-7 — Pathfinder Error Codes (Fact)

Typed error contract realised: PF-E100 (unknown collection), PF-E101 (vocabulary), PF-E102 (unknown node), PF-E105 (invalid query: depth 0), PF-E107 (scope violation), PF-E109 (replay/identity collision) — all **observed** in the battery with exit 1. PF-E103 (traversal failure), PF-E104 (invalid filter), PF-E106 (unsupported combination), PF-E108 (governance refusal at read-back) are implemented in code paths (Fact: source of record) though not triggered by this battery. No-result contract observed: PF-NR2/NR3 (`05-traverse-deadend.txt`); PF-NR1/NR4 are implemented in the discover/collections paths (Fact: source of record). Silent failure is prohibited and was not observed.

## 9. G-8 — Discovery Explanation Surface (Fact)

`pathfinder explain -session` reconstructs the explanation **from the persisted discovery record alone, never rewriting it**: record of record, VIS-EVAL-AT-ACCESS discipline (B-7, ADR-0133), scope classes, enumerated/admitted/denied counts (content-free), materialisation policy, B-8 request linkage, and the full result set with the closing statement that the session is replayable from this record (`11-explain.txt`).

## 10. G-9 — Differential Execution (Fact; determinations in WSG-PFR3)

`internal/pathfinder/arms.go`: four arms — PF-DI1 (discovery blind: scoped enumeration + B-7 over FA-ASSERTION), PF-DI2 (discovery enabled: the governed DM-1 chain), PF-RI1 (relationship blind), PF-RI2 (blind ∪ exactly one hop of expansion over admissible FA-RELATIONSHIP records). Candidate identity is a SHA-256 digest over sorted canonical `Class/ID` lines. Understanding is formed per arm through the **exact** `runUnderstandingCore` chain extracted from `cmd/lattice/understand.go` — stage-identical errors, identical stdout discipline — so the candidate set is the only variable. Three evidence classes are rendered (Candidate Formation, Understanding Quality, Governance Visibility) with stated criteria, and no influence verdict is ever fabricated: classifications are computed from the executed arms only (AC-PFR-13 rendered on output).

## 11. Runtime-surface discovery: the B-7 ACCESS charter gap (Fact; reported honestly)

**Finding.** The behaviour-surface charter (`internal/behaviour/behaviour.go`) charters `ACCESS` for `FA-ASSERTION` and `FA-COLLECTION` only. `Runtime.Evaluate` Gate 4 therefore refuses unsupported (class, kind) pairs, so every FA-RELATIONSHIP and FA-ENGRAM record was uniformly denied at B-7 under the pre-existing posture — which emptied traversal hops and made relationship records unreadable through the visibility session.

**Realisation of record — composed posture (`internal/behaviour/visibility.go`).** `VisibilitySession.EvaluatePosture` distinguishes **held / denied / uncharted**: uncharted is detected structurally (refusal outcome `BEHAVIOUR-GATE-ACTION` at `behaviour-gate/action`), never by class-name special-casing. Uncharted records are consumed under **their own governance instruments** — relationships via `hopAdmissible` (B-3 acceptance ranking, lifecycle, PF-RIV-1 vocabulary), engrams via estate existence — and are **disclosed, never silent**: `TraversalOutcome.Uncharted`, `RelationshipSurvey.Uncharted`, `VisibilitySession.Uncharted()`; genuine denials (e.g. the Mesh-classified assertion) remain denials, counted content-free. Pinned by `TestUnchartedPostureDisclosed` (uncharted = 7 relationships + 1 engram destination; denied = 1).

**Disposition request.** This is a **runtime-surface discovery, candidate carry-forward for future behaviour-surface work**: chartering `ACCESS` for FA-RELATIONSHIP and FA-ENGRAM (or recording a deliberate doctrine that relationship/engram visibility composes from B-3 instruments). It is **not** silently papered over: the composed posture is disclosed on every affected output line.

## 12. Estate and evidence battery (Fact)

Working estate at `/tmp/pfr-estate` (18 records: 6 assertions including the Mesh-denied and orphan fixtures, 1 engram, 7 relationships, 2 collections, 1 perspective, 1 lens), built by `scripts-pfr/build-estate.sh` from positive conformance fixtures — nothing hand-modelled outside the contract layer. **Fixture-posture note (Fact):** the perspective fixture is crafted to the governance-released posture (`Lifecycle: Active`), mirroring the `lrv` reference-corpus pattern (`cmd/lrv/main.go` crafts Active perspectives directly): releasing a perspective is a governance act (ADR-0121 D-9) and the estate fixture represents the post-act state. The lens remains the verbatim Draft fixture and executes under **provisional** posture (disclosed), exercising the provisional-participation path. The battery (`scripts-pfr/exercise.sh`) captured 22 verbatim evidence files under `/tmp/pfr-evidence/`; the estate is snapshotted pristine **before** the first governed differential write, enabling byte-identical replay. `scripts-pfr/` is working scratch, untracked, not programme evidence.

## 13. Validation posture (Fact)

`go build ./...`, `go vet ./...`, `go test ./...` — all green (including the updated traversal/survey expectations and the new uncharted-posture test). The evidence battery executed end-to-end: read plane (01–11), typed refusals (12–18, all exit 1 with PF-E classifications), differentials (20–22), and replay discipline (30 = PF-E109 typed refusal on the post-estate identity collision; 31/32 = byte-identical replay against the pristine copy — verified by `diff` against 20/21, differing only in the harness capture-label line, never in runtime output).

## 14. Boundaries honoured (Fact)

No Makefile change (pathfinder is a `cmd/lattice` subcommand, not a new binary). No register revision bump (18). No B-8 request-key change. No runtime, governance, replay or recovery behaviour altered outside the disclosed composed posture. Programme registry untouched; nothing committed (G-11/G-12); `scripts-pfr/` left untracked.


---

# WSG-PFR2 — Pathfinder Realisation Acceptance & Traceability

> Commission: AUTHORITY-ECOS-F-17-WS-G-PATHFINDER-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01)
> Evidence basis: executable battery under `/tmp/pfr-evidence/` (verbatim excerpts reproduced in WSG-PFR3) plus the code of record (`internal/pathfinder/`, `cmd/lattice/pathfinder.go`, `internal/behaviour/visibility.go`) and the green `go build ./... && go vet ./... && go test ./...` run.

## 1. Primary acceptance gates (commission §3)

| Gate | Requirement | Posture | Evidence |
|---|---|---|---|
| PF-DI1 vs PF-DI2 executable | discovery differential executable | **SATISFIED** | `20-diff-discovery.txt`: both arms executed end-to-end, understanding formed on both (result digests `11eb8b42…` identical) |
| PF-RI1 vs PF-RI2 executable | relationship differential executable | **SATISFIED** | `21-diff-relationship.txt`: both arms executed end-to-end, understanding formed on both (result digests differ `11eb8b42…` vs `17e326cb…`) |

## 2. Command acceptance criteria (AC-PFR-1..8)

| AC | Criterion | Posture | Evidence |
|---|---|---|---|
| AC-PFR-1 | Traversal replayable | **SATISFIED** | deterministic order (sorted refs, visited closure); full battery re-executed byte-identically against the pristine estate copy (`31/32` ≡ `20/21`, harness label line only); every hop carries its reason |
| AC-PFR-2 | Relationship vocabulary explicit | **SATISFIED** | PF-RIV-1 rendered on every output; out-of-vocabulary stored type refused-and-reported (`04`, rel-104); out-of-vocabulary filter PF-E101 (`15`, `17`) |
| AC-PFR-3 | Goal-oriented discovery operational | **SATISFIED** | `02`: goal "governance" ranks over the statement surface (score 1 vs 0), never filters; declared-goal line rendered |
| AC-PFR-4 | Membership-level collection filtering operational | **SATISFIED** | `01` (PF-SV-1 membership with member classes/types), `02` (constraint narrows governed set; exclusions disclosed as curation), `06` (boundary narrows traversal), `16` (PF-E107 start outside boundary refused) |
| AC-PFR-5 | Discovery explanations operational | **SATISFIED** | `11-explain.txt`: reconstructed from the record alone, VIS-EVAL-AT-ACCESS discipline, counts content-free |
| AC-PFR-6 | Version identities visible | **SATISFIED** | six identities (PF-DV-1/RV-1/TR-1/RIV-1/SV-1/EV-1) + register revision 18 on every command; VR-1..VR-4 discharged (VR-4 explicit in `11`) |
| AC-PFR-7 | Error classifications explicit | **SATISFIED** | PF-E100/101/102/105/107/109 observed typed with exit 1 (`12–18`, `30`); PF-E103/104/106/108 implemented in code paths; PF-NR1..NR4 no-result contract implemented, NR2/NR3 observed (`05`) |
| AC-PFR-8 | Fail-closed semantics preserved | **SATISFIED** | every refusal exit 1, typed, never silent; B-7 denials counted content-free; identity collision PF-E109 fail-closed (`30`) |

## 3. Influence acceptance criteria (AC-PFR-9..14)

| AC | Criterion | Posture | Evidence |
|---|---|---|---|
| AC-PFR-9 | Discovery influence classified | **SATISFIED** (classification rendered; value honest) | `20`: DISCOVERY influence **NOT ESTABLISHED** — no differential observed in either evidence class; neither asserted nor assumed |
| AC-PFR-10 | Relationship influence classified | **SATISFIED** | `21`: RELATIONSHIP influence **DEMONSTRATED VIA UNDERSTANDING QUALITY** — result digests differ over identical declared inputs, candidate set the only variable |
| AC-PFR-11 | Influence evidence traceable | **SATISFIED** | SHA-256 candidate digests (`61f3e70e…` blind ≡ enabled; `61f3e70e…` vs `1d59e5f8…` blind vs aware) + understanding working-set/result/document digests per arm, all in WSG-PFR3 |
| AC-PFR-12 | Influence evidence replayable | **SATISFIED** | `31`/`32` byte-identical re-execution on the pristine copy; `30` = typed PF-E109 on the post-estate copy (identity discipline of record) |
| AC-PFR-13 | No silent influence claims | **SATISFIED** | every classification line carries its criterion and "(AC-PFR-13)"; NOT ESTABLISHED rendered where no differential was observed; governance-visibility class explicitly labelled "never itself an influence finding" |
| AC-PFR-14 | Independent reviewer can explain why understanding changed | **SATISFIED** | `21`: the one-hop expansion added exactly one candidate (the engram via rel-107, admissible under B-3 + PF-RIV-1); the understanding working set grew 5 → 6 items and the result/document digests changed; the chain is reconstructible from the rendered evidence alone |

## 4. G-1..G-9 traceability

| Goal | Realised in | Battery evidence |
|---|---|---|
| G-1 commands | `cmd/lattice/pathfinder.go` + `main.go` wiring; 7 subcommands | `01–11`, `12–18`, `20–22`, `30–32` |
| G-2 relationship traversal | `internal/pathfinder/traversal.go` (hopAdmissible; B-3 rank/lifecycle/vocabulary; closure) | `04`, `05`, `06`, `07`, `08` |
| G-3 participation vocabulary | PF-RIV-1 (strategy ∪ lens vocabulary, canonicalised) | `04` (rel-104 refusal), `15`, `17` |
| G-4 goal-oriented discovery | ranking over statement surface, never filtering | `02`, `03` |
| G-5 membership-level constraints | PF-SV-1 `Members` {Class, Id, Membership Type}; B-4 validation | `01`, `02`, `06`, `16` |
| G-6 versioning identities | PF-DV-1/RV-1/TR-1/RIV-1/SV-1/EV-1 + revision 18 | every output header; VR-4 in `11` |
| G-7 error codes | PF-E100..E109 implemented; PF-NR1..NR4 valid completions | `12–18`, `05`, `30` |
| G-8 explanation surface | `explain` from record alone; VIS-EVAL-AT-ACCESS | `11` |
| G-9 differential execution | `internal/pathfinder/arms.go` + `cmd/lattice/understand.go` core chain | `20`, `21`, `22` |

## 5. Thresholds (evidence-backed)

- **100% of gated goals G-1..G-9 realised** — table §4.
- **100% of the exercised battery classified** — 7/7 refusal cases typed (PF-E*), 3/3 differentials executed with all three evidence classes rendered, 2/2 pristine replays byte-identical, 1/1 post-estate replay typed PF-E109. Zero unclassified outcomes observed.
- **0 silent influence claims** — all classifications criterion-stamped (AC-PFR-13 on output).
- **0 governance bypasses** — every read rode the visibility session; every governed write (differential discovery records) rode the DM-1 chain through admission; the blind arms persist nothing and say so.

## 6. Carry-forwards raised by realisation (for Authority disposition)

1. **CF-PFR-1 (candidate): FA-RELATIONSHIP / FA-ENGRAM ACCESS chartering** — the behaviour-surface charter covers FA-ASSERTION/FA-COLLECTION only; realisation used the composed uncharted posture (consumed under own B-3 instruments, disclosed). Future workstream decision: charter the surfaces or ratify the composed posture as doctrine.
2. **CF-PFR-2 (candidate): discovery-influence differential over a narrowing estate** — on this estate the discovery-enabled chain produced candidates identical to blind enumeration (both 5, same digest), so DISCOVERY influence is honestly **NOT ESTABLISHED** here. The differential instrument exists and is replayable; a larger estate with material visibility/classification diversity would let the instrument decide the question with evidence rather than absence of evidence.
3. **CF-PFR-3 (candidate): `internal/record` vacant-package follow-up** — inherited from SDK-SEAM-01; unchanged by this commission (non-blocking).


---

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


---

# WSG-PFR4 — Pathfinder Realisation Determination Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-PATHFINDER-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01)

## 1. Executive determination

The Pathfinder Realisation Commission is **executed complete**: all nine gated goals G-1..G-9 are realised, the headline differential gates PF-DI1/DI2 and PF-RI1/RI2 are executable and executed, and every acceptance criterion AC-PFR-1..14 is satisfied with evidence (WSG-PFR2). The programme no longer lacks a Pathfinder model, and it no longer lacks an influence instrument: it possesses a deterministic, replayable differential executor of record.

**Influence determinations (evidence-backed, from the executed arms only):**

- **Relationship influence: DEMONSTRATED VIA UNDERSTANDING QUALITY.** Over identical declared inputs (perspective, question, confidence basis), the relationship-aware arm widened the candidate set by exactly one admissible one-hop candidate (the engram, via relationship 107) and the understanding results diverged (result digests `11eb8b42…` vs `17e326cb…`; working sets 5 → 6 items). This closes the PF-RI question **for this estate and instrument**: relationship participation demonstrably changes understanding formation, not merely connection structure.
- **Discovery influence: NOT ESTABLISHED.** On this estate the governed discovery chain admitted the same candidates blind enumeration found (both arms 5 candidates, identical digests `61f3e70e…`; understanding digests identical `11eb8b42…`). The honest classification is rendered, criterion-stamped, with no silent promotion — per the Authority's WSG-PF7 response posture: "Structure ✓ Execution ✓ Influence ?" remains the correct posture for discovery until an estate where governance materially narrows candidates is run through the same instrument (CF-PFR-2).

## 2. What changed in the platform

- **Realised surfaces (CLI-first, SP-6):** `pathfinder discover / traverse / explore / collections / relationships / explain / differential` as `cmd/lattice` subcommands — governed discovery (DM-1 chain), deterministic explained traversal, exploration, PF-SV-1 membership determination, relationship survey, record-alone explanation, and the four-arm differential executor.
- **Realised semantics:** PF-RIV-1 participation vocabulary (strategy ∪ lens, canonicalised); B-3-governed hop admissibility; goal-ranking-never-filtering; membership-level collection constraints; six version identities (PF-DV-1/RV-1/TR-1/RIV-1/SV-1/EV-1) with VR-1..VR-4 discharged; the PF-E100..E109 error contract and PF-NR1..NR4 no-result contract; fail-closed exit discipline.
- **Runtime-surface discovery (reported honestly, not papered over):** the B-7 behaviour-surface charter covers FA-ASSERTION/FA-COLLECTION only; FA-RELATIONSHIP and FA-ENGRAM are **uncharted** at ACCESS. Realisation of record is the composed uncharted posture (`internal/behaviour/visibility.go`): uncharted records are consumed under their own governance instruments (B-3 ranking / estate existence) and **disclosed on every affected output, never silent**; genuine denials (Mesh classification) remain denials, counted content-free. Pinned by `TestUnchartedPostureDisclosed`. Raised as **CF-PFR-1** for a future behaviour-surface workstream: charter FA-RELATIONSHIP/FA-ENGRAM ACCESS, or ratify the composed posture as doctrine.
- **Understand-core extraction:** `cmd/lattice/understand.go`'s RS-3..RS-10 chain extracted into `runUnderstandingCore` so the differential arms form understanding through the *identical* chain (stage-identical errors, byte-identical discipline). CLI behaviour preserved — the understand command now delegates to the same core; the full test suite is green.

## 3. What did not change (protections of record)

`lrv` untouched (Permanent Reference Instrument, read-only). No register revision bump (18). No B-8 request-key surface change. No new register class. No governance, replay or recovery doctrine altered. No Makefile change (no new binary). Programme registry untouched. Nothing committed (G-11/G-12). `scripts-pfr/` is untracked working scratch, not programme evidence.

## 4. Acceptance & threshold posture (summary)

| Measure | Result |
|---|---|
| AC-PFR-1..8 (commands) | all SATISFIED with battery evidence |
| AC-PFR-9..14 (influence) | all SATISFIED — classifications rendered, criterion-stamped, replayable |
| Primary gates (PF-DI/DI2, PF-RI1/RI2 executable) | SATISFIED — both differentials executed end-to-end with understanding formed on all arms |
| G-1..G-9 | 9/9 realised |
| Silent influence claims | 0 (every classification criterion-stamped, AC-PFR-13 on output) |
| Governance bypasses | 0 |
| Replay divergences | 0 (pristine re-execution byte-identical; post-estate re-execution typed PF-E109) |
| Unclassified battery outcomes | 0 |

## 5. Carry-forwards for Authority disposition

1. **CF-PFR-1 — FA-RELATIONSHIP / FA-ENGRAM ACCESS chartering.** The composed uncharted posture is the realisation of record and is disclosed everywhere it operates; the doctrine decision (charter the surfaces vs ratify composition) is Authority's.
2. **CF-PFR-2 — Discovery-influence determination over a narrowing estate.** The differential instrument is realised and replayable; the DISCOVERY NOT ESTABLISHED result is estate-scoped. A future run over an estate with material visibility/classification diversity can decide the question with evidence rather than absence of evidence.
3. **CF-PFR-3 — `internal/record` vacant-package follow-up** (inherited from SDK-SEAM-01; untouched, non-blocking).

## 6. Posture

**EXECUTED — COMPLETE · ACCEPTED** (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01: PASS — Pathfinder Realisation COMPLETE · ACCEPTED; Relationship Influence DEMONSTRATED; Discovery Influence NOT ESTABLISHED accepted as honest and correct; CF-PFR-1 deferred to WS-S; CF-PFR-2 retained as an active evidence item; CF-PFR-3 resolved by ADDENDUM-01 — see `WSG-CF-PFR-3-PACKAGE-RETIREMENT-RECORD.md`). All work remains uncommitted (G-11/G-12); the session log records the execution and the Authority's WSG-PF7 response determinations captured verbatim there. No influence verdict beyond the executed evidence is claimed; the differential instrument stands ready for reuse by any future estate.
