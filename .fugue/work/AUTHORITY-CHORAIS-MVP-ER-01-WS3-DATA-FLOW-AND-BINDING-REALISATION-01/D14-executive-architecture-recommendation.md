# D14 — Executive Architecture Recommendation

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D14 (§13) — executive recommendation and commission §16 determination statements
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** Recommendation to the Authority. No self-certification; acceptance and commissioning remain reserved.

## 1. Executive summary

The estate is **consumers-built, carriers-missing** (D1 §5). Chorais already implements everything WS-3 needs on the consumer side: a ten-source binding resolver, recorded bindings-over-arguments precedence, a structured predicate evaluator, governed memory operations, and attributable, merge-ordered, evidence-backed join-result storage. What does not exist is the **naming and carriage layer**: Chord cannot name `accumulated_outputs`, join-qualified keys, `initial_payload`, or memory scopes, its sole binding producer emits `{}`, and unresolved `${...}` tokens ride to tools as literal text. The design package therefore proposes not a new runtime but a **contract layer over verified machinery**:

- **One binding model** (D2 R1): five author-facing qualified roots — `inputs.`, `stages.`, `joins.`, `memory.`, `error.` — each mapping onto one verified runtime source; no implicit unqualified lookup (R2), so reference ambiguity is dissolved by construction.
- **Loud by default** (D4): marker-bearing strings are references; unknown root or missing path fails explicitly, attributable, before the dependent execution; the WS-1-ratified silent serialisation is re-dispositioned on both surfaces identically.
- **Join-selected result integrity** (D5): the `joins.` root exposes only the join-selected eligible population derived from `join_evidence`; failed/refused/late participants appear as attribution, never as values; the aggregate-body boundary adopts Alternative 2 (aggregate → result → downstream `: tool` stage).
- **Interpolators consume the same model** (D6): filter chains evaluate after reference resolution, loud on failure, chain identity in provenance.
- **Memory consumes, never competes** (D7): Family A governed binding ops behind the `memory.` root; durable persistence only via `MemoryBoundary`; namespaces do not apply to execution memory (PF-MEM-002), and the L-2 layer is not cited as realised.
- **System Probe as the conformance instrument** (D8): all nine SP-A/SP-B scenarios are executable with the four existing operations once the binding contracts exist; two minimal extensions (SP-X2 Value Inspector, SP-X3 Writer/Reader) are recommended, Authority-reserved.
- **Language magnitude: class A** — the entire mandatory design closes C-8a and C-8b with **no grammar or parser change**; reference markers already parse as arbitrary dotted paths. Phase-2 declared bindings (D3 Option B) are the only additive syntax, separately gated.
- **Staged implementation** (D13): four gated stages (WS3-A → B → C → D), unpinned surfaces preferred, interim XM8 ledger discipline per stage, consolidated re-freeze post-WS-3 per WS3-TRANSITION §9.

## 2. Recommendation

**DESIGN ACCEPTABLE WITH CONDITIONS.**

The design is complete, internally consistent, evidence-cited throughout, and satisfies every mandatory design gate of the commission (§3 gate answered by D2; three-option comparison by D3; §10 usability gate by D9). It is acceptable subject to the conditions in §5 — principally that the Authority make the determinations in the decision ledger (§4) before any implementation commission issues, and that the standing integrity obligations (B-G-1) are honoured as preconditions.

## 3. Commission §16 separate statements

**WS3-A readiness (C-8a reference resolution).** Ready. D4 supplies the complete contract: classification, resolution timing and environment, loudness table, recorded precedence, the literal/reference boundary stated honestly (including the undecided escape form), diagnostics, and the provenance surface. Gate WS3-A is satisfiable with no grammar change. Two Authority decisions gate implementation (AD-1, AD-2); two more shape it (AD-3, AD-4).

**WS3-B readiness (C-8b participant and join results).** Ready. D5 supplies the eligibility model (value boundary = evidence boundary), the proposed reference forms with participant key carriage, failure/collision semantics, the Alternative-2 aggregate-body posture with evidence, and provenance/replay. Gate WS3-B is satisfiable with no grammar change. Decisions: AD-1 (shared), AD-5, AD-6.

**WS3-C readiness (interpolators).** Ready as design. The documented filter-chain model is consumed, not extended; evaluation timing on the scena pathway is the one new determination (AD-7). No new syntax authorised (AD-8). Implementation is the smallest of the four stages and rides Stage 1's resolution point (D13 §3).

**WS3-D readiness (memory).** Ready as design, deliberately narrower than the commission's ambition. The design consumes Family A governed ops and the durable boundary without new architecture; the namespace question is settled negatively for execution memory (PF-MEM-002 verbatim); MEM-L1 was found remediated at HEAD (D7 §5 discrepancy record). MEM-03 (cross-execution) is acceptance-mandatory **only if** SP-X3 is authorised (AD-11) — otherwise it is blocked-on-Authority, never silently waived. Lattice integration remains outside mandatory acceptance.

**System Probe extension requirements.** All SP-A/SP-B scenarios are executable with existing operations once bindings exist — zero structurally-insufficient scenarios (D8 §2). Two extensions recommended with full §9 eight-point cases: **SP-X2** (smallest honest typed-carriage proof for C8A-05 at the process boundary) and **SP-X3** (MEM-03 cross-execution). SP-X1 contingent/deferred; SP-X4 rejected (would duplicate join machinery — R-1-class risk). The probe surface is verified not XM8-pinned. Both remain Authority-reserved (AD-10, AD-11).

**Language and parser implications.** The mandatory design is class A end-to-end: no grammar, parser, or AST change. The only syntax-adjacent items are the optional escape form (AD-3) and optional-absence form (AD-4), both deferrable with diagnostic interims. Phase-2 declared bindings are class B, separately commissioned (AD-17). Predicate carriage (GAP-A7) is class C and explicitly outside the binding model (AD-14). One syntax correction was surfaced by verification: the aggregate qualifier orders `timeout` before `strategy` (D9 verification record) — relevant to fixture authoring, not to this design's grammar posture.

**Implementation risks.** R-1..R-12 dispositioned in D11 §1 with residual exposures named; the dominant ones are R-2 (the second serialisation surface must receive the identical loud disposition — a bypass would recreate C-8a silently) and R-10 (scope expansion — controlled by the D13 stage gates). Standing obligations: B-G-1 reserved-key leakage must be fixed regardless (precondition of the `stages.` root); GOV-1 binding-level admission is an open design decision (AD-12); B-G-2 `args_schema` disposition is open but non-blocking (AD-13).

**Required Authority decisions.** The consolidated ledger follows (§4). Seventeen determinations are requested; two (AD-1, AD-2) block implementation commissioning; the remainder shape or condition it and may be taken at commissioning time or deferred with recorded interims.

## 4. Consolidated Authority decision ledger

| ID | Decision | Source | Blocking? |
|---|---|---|---|
| AD-1 | Ratify the five-root vocabulary (`inputs.`/`stages.`/`joins.`/`memory.`/`error.`) — the ST-10 binding-namespace determination | D2 §1, D3 §4.1, D4 §6.1, D5 §8.1 | **Yes** |
| AD-2 | Confirm the marker-bearing-strings-are-references rule and the re-disposition of WS-1 EBC-1A serialisation (supersedes the AB-09 silent carriage; both serialisation surfaces, identical disposition) | D4 §2.5, §6.2 | **Yes** |
| AD-3 | Decide the literal-escape form (new interpolation syntax; may be deferred with `binding.literal.marker_escape_required` diagnostic interim) | D4 §6.3 | No |
| AD-4 | Decide optional-absence syntax (may be deferred; default loud) | D4 §6.4 | No |
| AD-5 | Ratify participant bare-identity key carriage in the `joins.` root (verbatim runtime keys preserved in evidence/provenance) | D5 §3, §8.2 | With AD-1 |
| AD-6 | Ratify Alternative 2 as the aggregate-body boundary (aggregate → result → downstream `: tool`) | D5 §4, §8.3 | With AD-1 |
| AD-7 | Ratify scena-pathway filter evaluation timing (evaluate-at-resolution; assembly compile-time path unchanged) | D6 §2, §6.1 | Before Stage 3 |
| AD-8 | Confirm no new filters/chain syntax in WS-3 implementation | D6 §6.2 | No |
| AD-9 | Confirm GAP-A9 disposition: memory invocation-form stays loudly refused; binding-form ops preferred (or override) | D7 §4 | Before Stage 4 |
| AD-10 | SP-X2 Value Inspector: authorise / defer / reject | D8 §3 | Conditions C8A-05 honesty |
| AD-11 | SP-X3 Writer/Reader: authorise / defer / reject — determines MEM-03 acceptance status | D8 §3, D7 §11, D13 §4 | Conditions MEM-03 |
| AD-12 | GOV-1: mandate binding-level admission vs boundary-only governance for the implementation commission | D11 §2 | Before Stage 1 scope-setting |
| AD-13 | B-G-2 `args_schema` dead carriage: disposition (recorded / removed / wired) | D11 §2 | No |
| AD-14 | GAP-A7 predicate carriage: commission expressive predicates or defer (separate from WS-3) | D3 §4.4, D11 §2 | No |
| AD-15 | GAP-A8 `with`: confirm the no-repurposing disposition (persona scoping belongs to WS-5) | D3 §4.3, D11 §2 | No |
| AD-16 | Hosted-input carriage form for the dropped `query` pathway | D4 §2.2, D11 §2 | Before Stage 1 scope-setting |
| AD-17 | Confirm phase-2 declared bindings as a separate class-B commission (not folded into Stages 1–4) | D3 §4.2, D13 §6 | No |

No decision above is self-granted; none may be treated as taken by this package.

## 5. Conditions attached to the recommendation

1. **C-1:** No implementation commission issues before AD-1 and AD-2 are determined.
2. **C-2:** The B-G-1 reserved-key admission fix is a precondition of the `stages.` root going live (standing integrity obligation, D11 §2).
3. **C-3:** Both serialisation surfaces (`chorais/scena/ast.py`, `chorais/runtime/hydration.py`) receive the identical loud disposition; a second silent bypass is prohibited (D4 §2.5.3).
4. **C-4:** MEM-03's mandatory status follows AD-11 explicitly; it is never silently waived (D13 §4).
5. **C-5:** WS-4 join machinery is consumed, never semantically modified (`parallel_coordinator.py` untouched).
6. **C-6:** Interim XM8 ledger discipline (D12) at every stage gate; consolidated re-freeze post-WS-3 by separate Authority act only.
7. **C-7:** Failed-join evidence granularity (D5 §8.4) is confirmed at implementation commissioning.
8. **C-8:** Every stage commission binds acceptance to the D10 populations, tightening permitted, weakening prohibited.

## 6. Validation evidence for this package

- **Chord sanity:** `scripts/chord-sanity tests` — **106/106, zero errors**, re-confirmed during package authoring (post-D9 and post-package).
- **Unit regression:** not re-run this session (read-only design phase); standing baseline from C-7a D9: **10,262 pass / 12 skip / 0 fail** at code-identical HEAD. No code was modified by this package.
- **XM8 lockdown (targeted, read-only):** 9 failed / 394 passed subtests, reconciling **one-to-one by exact path** with the 9 authorised interim-ledger rows; manifest digest `c29c6aeb…` unchanged; membership 397 (D12).
- **Evidence baseline:** HEAD `91f7d8c3`, local-only, no push performed; no file outside `.fugue/` modified.

## 7. What this package does not do

It grants no implementation authority, opens no workstream, closes no concern (C-8a/C-8b remain owned and mandatory for WS-3), modifies no grammar, runtime, probe, manifest, or fixture, and does not self-certify. WS-5 remains unopened. The Executor returns D1–D14 plus the consolidated package digest for Authority determination under commission §16.
