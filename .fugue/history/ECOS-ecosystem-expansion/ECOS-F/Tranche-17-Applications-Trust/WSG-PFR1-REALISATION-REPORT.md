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
