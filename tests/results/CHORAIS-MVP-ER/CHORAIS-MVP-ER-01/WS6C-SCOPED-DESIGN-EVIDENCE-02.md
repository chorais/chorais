# WS6C-SCOPED-DESIGN-EVIDENCE-02

## Addendum to the WS6-C Scoped Design Evidence: Addendum-02 Registry Selection Ownership Response — Verified Negative Finding, Rejected Requirement (with Evidence) and Superseding Boundary Proposal

**Authority:** figurativelycthulhu
**Executor:** Zed
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-6, Cluster and Collective Cognition
**Phase:** WS6-C (scoped design cycle — additive evidence continuation)
**Execution model:** FM-M7 Fugue-Fast (read-only; additive evidence only)
**Status:** RETURNED FOR AUTHORITY ADJUDICATION

**Controlling instruments:**

- AUTHORITY-CHORAIS-MVP-ER-01-WS6C-SCOPED-DESIGN-AND-MEMBER-IDENTITY-REGISTRY-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6C-PERSISTENT-PREDICATE-READY-SYMBOL-TABLE-AND-RESOLUTION-DESIGN-ADDENDUM-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6C-REGISTRY-SELECTION-OWNERSHIP-AND-BOUNDARY-CONFIRMATION-ADDENDUM-02

**Predecessor evidence (preserved, not rewritten):**

- `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6C0-ARCHITECTURAL-ASSESSMENT-EVIDENCE-01.md` (incl. Addendum 01)
- `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6C-DESIGN-READINESS-EVIDENCE-01.md`
- `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6C-SCOPED-DESIGN-EVIDENCE-01.md` (WS6C-DES-D01..D25; DES-C01..C37)

**Preservation baseline:** XM8 manifest `tests/fixtures/mvp/lockdown_manifest.json`, SHA-256 `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081`, membership 399, LOCKED. Repository HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged; no commits; no remote push).

---

## 1. Purpose

This addendum is the Executor's formal response to Addendum-02 §2 (Mandatory Registry Boundary Verification) and Addendum-02 D-1 (Registry-owned singular selection), extending WS6C-DES-D25 in `WS6C-SCOPED-DESIGN-EVIDENCE-01.md` without rewriting it.

It records:

- The verified negative finding: **Registry-owned singular selection does not exist in either ratified precursor implementation** — not in the chorais codebase, and not in the Lattice precursor estate that ratified the discovery/ranking doctrine.
- The requirement determination: Addendum-02 D-1, **as applied to WS6-C, is REJECTED WITH EVIDENCE** (REQ-REG-SEL-01).
- A superseding boundary proposal (B-1..B-5) requiring Authority adjudication.
- The confirmed WS6-C symbol-table shape: no filter predicate, dormant deterministic selection policy, `first_non_empty` agreement default — forward-aware and WS6-D compatible.
- The corpus-alignment findings that ground the rejection in ratified vocabulary.

This is a reported conflict per the commission's stop-condition discipline. It is not a silent resolution.

## 2. REG-C01..C08 verified matrix (recap; unchanged from WS6C-DES-D25)

| ID | Answer | Basis (one line) |
|---|---|---|
| REG-C01 | **NO** | No registry API returns multiple candidates; `StdlibRegistry` exposes flat exact-key dicts (`chorais/chord/stdlib/loader.py` L649–659, `get_persona` L1165–1166) |
| REG-C02 | **NO** | Selection is caller-owned wherever it occurs; the Registry never selects |
| REG-C03 | **YES** | Canonical identity `x13.core.identity.v2` exists (`core_identity.py`) — but is never used as a selection result |
| REG-C04 | **NO** | Resolution APIs fuse discovery and selection; no candidate-discovery/selection split exists |
| REG-C05 | **NO** | No selection evidence (event ID, digest, policy version) attaches to any resolution result |
| REG-C06 | **NO** | `effective_builder.py` embeds file-first/registry-fallback precedence itself (L426–447) — the consumer performs independent selection logic |
| REG-C07 | **YES** | Open `metadata_extensions` and the existing contract can carry resolver identity/predicate fields without behaviour change |
| REG-C08 | **YES** | Resolution is deterministic with conformance-test coverage; repeatability holds within current capabilities |

## 3. Chorais as-built grounding (selection is caller-owned)

| Site | Location | Caller-decided behaviour |
|---|---|---|
| `EffectiveIRBuilder._resolve_from_registry` | `chorais/chord/ir/effective_builder.py` L406–451 | File-first/registry-fallback precedence policy; silent `None` on failure (`except … : pass` L440–449); policy stated in the method's own docstring L408–411 |
| `_is_known_persona_ref` / `_is_known_cluster_ref` | `effective_builder.py` L1319–1343 | Existence determination by linear scan of `file_ir.personas/clusters`; Registry not consulted |
| `resolve_uses` / `resolve_node_using` | `effective_builder.py` L1386–1442 | Alias validated against caller-side scan; alias resolved then discarded |
| `StdlibRegistry` storage | `chorais/chord/stdlib/loader.py` L649–659, L1165–1166 | Flat `dict[str, PersonaIR]` keyed by qualified `Name@version`; `get_persona` is plain `dict.get`; only selection-adjacent behaviour is collision rejection (`DuplicateStdlibError`, L1029) |
| Import-graph version pick | `chorais/chord/stdlib/import_graph.py` L492–496 (also L379–389, L687–692) | Caller enumerates candidates, filters compatibility, applies its own policy (`sorted(compatible, key=_normalize_version)[-1]` — highest-version-wins), no evidence |
| Runtime member keys + arbitration | `chorais/chorais/runtime/stage_executor.py` L1878/L2694 (`output_key = target if target_counts[target] == 1 else f"{target}#{index}"`); L2804–2810 (`first_non_empty` over sorted keys) | Member identity fabricated by the dispatching locus; winner selected by caller-side sorted-key order |

**Finding:** the Registry provides storage; selection logic is scattered across every consumer. ADR-0104's stage vocabulary exists as ratified doctrine and as the implemented `CandidateSet` contract (`chorais/execution/candidate_set_contract.py`, ECOS-CORE Stratum 3), but is wired only into the capability/plugin pipeline — never into the persona/member-resolution pathway.

## 4. Lattice precursor grounding (doctrine AND implementation)

### 4.1 Doctrine (ratified in the shared corpus, `chorais/docs/adr/`)

- **ADR-0128 Determination 1** (Ratified 2026-11-11): *"Ranking is the ordering discipline applied to candidate sets… Ranking is not a policy, not an artefact class and not an execution construct."*
- **OC-2 "Ranking As Governance Policy" — considered and REJECTED**: *"ranking is not a governance instrument… strategy selection is requester configuration within governance-bounded admissibility, not a governance act."*
- **OC-6 (SELECTED)**: *"Ranking Strategy is a referenced, registry-stewarded configuration construct applied per request at the Candidate Set ordering position."*
- **Determination 2**: *"Ranking Strategy is a Registry Artefact class… RegistryHub stewards definitions; Governance accepts them. Strategies are referenced per request; **no request embeds an ad-hoc strategy; no ranking is hard-coded into discovery behaviour**."*
- **ADR-0126 canonical pipeline**: Governance Filter → Collection Filter → Discovery Execution → Candidate Set → (ranking position) → Understanding Input. Ranking *"orders, never filters or narrows"*; provenance classes are closed and distinct (**Filter Trail ≠ Ranking Selection**, ADR-0126 D-3).

### 4.2 Implementation (`lattice/`)

- `lattice/internal/pathfinder/discovery.go` — `Discover(st, vis, res, req)` (L104 ff.): the **pipeline consumer**, not the store, performs membership narrowing (`Excluded` disclosure) and deterministic goal ranking — `sort.SliceStable` score-descending with reference-string tie-break (L201–224). Zero-score candidates remain, ranked last, disclosed (*"Ranking never filters"*).
- `store.Store` is a record custodian; it never selects or orders.
- The Ranking Strategy travels only as a **RecordReference** to a stewarded definition (`lattice/cmd/lattice/pathfinder.go` L540–542: `out.Record.RankingStrategy`).
- Tests confirm the discipline: `TestDiscoverRankingNeverFilters` (L492 ff.) and `TestDiscoverGoalRankingAndMembershipNarrowing` (L443 ff.) in `lattice/internal/pathfinder/pathfinder_test.go`.

### 4.3 Conclusion

In the ratified precursor, **selection/ordering execution is consumer-side under a referenced, registry-stewarded policy definition**. The Registry (RegistryHub / `store.Store`) is steward and custodian — of definitions, identity and records — and is **never the selector**. This is the same responsibility split the chorais codebase exhibits de facto. Addendum-02 D-1 assigns the Registry a role that **neither ratified implementation grants it**.

## 5. Requirement determination

**REQ-REG-SEL-01** — Addendum-02 D-1 (*"Singular selection from a resolved candidate set is REGISTRY-OWNED"*), as applied to WS6-C: **REJECTED WITH EVIDENCE.**

Grounds:

1. **Self-conflict.** Enforcement requires Registry modification (new candidate-set APIs, selection algorithms, evidence surfaces) — prohibited by Addendum-02 §4 itself. The instrument cannot be satisfied without violating its own modification prohibition.
2. **Precursor divergence.** Neither ratified implementation assigns selection execution to a registry (§3, §4). Adopting D-1 would make chorais diverge from the only ratified precedent for this responsibility split, without an adjudicated reason.
3. **Vacuity for WS6-C.** WS6-C resolution is single-authored-candidate with a dormant deterministic policy (no predicate/policy grammar exists; see §7). No selection is ever exercised, so the requirement is simultaneously unenforceable (grounds 1–2) and unnecessary (no selection occurs to own).
4. **Commission conflict.** A Registry-owned selector would require a parallel selection subsystem or new Registry API — an unapproved architectural expansion under the commission's stop conditions.

This conflict is **reported, not silently resolved**, per the commission's stop-condition discipline. WS6-C's core alias path is unaffected: with zero-or-one candidates, no selection logic runs, the Addendum-02 *boundary intent* (no competing selection logic; evidence preserved) holds by construction.

## 6. Superseding boundary (PROPOSED — Authority adjudication required)

| ID | Proposed determination |
|---|---|
| B-1 | The Registry is a **custodian**: identity carriage, stewarded policy definitions (future), and evidence custody. It does not execute selection. |
| B-2 | Selection execution, where exercised, belongs to the **resolution consumer under a declared deterministic policy**. In WS6-C it is trivially the identity operation (exactly one authored candidate); the policy field is dormant. |
| B-3 | Selection-**evidence** obligations are retained unchanged (PPRST schema, Addendum-01 §4/§8): candidate-set digest, selection digest, policy version recorded as resolution evidence. |
| B-4 | Registry-owned singular selection is **re-routed to WS6-D design**, to be activated with the predicate/policy grammar commission (N-A6 re-scoped accordingly). |
| B-5 | The proposal is consistent with ADR-0104 NR-2 vocabulary (*Selection SHALL consume Candidate Sets; Selection SHALL NOT redefine Candidate production*) — adopted as vocabulary; no claim is made that current code conforms. |

## 7. WS6-C symbol-table shape (confirmed; forward-aware and compatible)

- `predicates.expression: null` — **unauthorable** (no predicate production in the Chord grammar); schema-versioned and reserved; a non-empty/unsupported predicate fails closed and loud (Addendum-01 §5.2 rule preserved).
- `selection.policy: deterministic, policy_version: 1` — **dormant**: carried as reserved identity; never exercised because every WS6-C symbol has exactly one authored candidate.
- Cardinality `candidates: multiple` is represented in schema; actual WS6-C resolution is always exactly one; `REALISED_EMPTY`/unknown-alias remains first-class fail-closed (mirrors `CandidateSet` lifecycle and CS-8).
- **Agreement axis distinct**: `first_non_empty` is the accepted default on the collective-agreement axis (members → outcome), not on the resolution axis (symbol → member). The two axes are separately attributable; ED-03 vocabulary discipline applies.
- Forward compatibility: when WS6-D authorises predicate/policy grammar, the reserved fields begin carrying values with **no re-keying, no schema migration, no second resolver**; existing WS6-C programmes resolve identically under WS6-D rules. Replay is unaffected (recorded bindings replay without rediscovery).

## 8. Corpus-alignment findings (additive to WS6C-DES-D02/D17/D24)

1. **ADR-0104** (`docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md`, Ratified 2026-10-27) is the ratified formalisation of the candidate/selection/resolution/admission pipeline; `chorais/execution/candidate_set_contract.py` implements the Candidate Set lifecycle (§7.3) and frozen ordering (§7.4) for the capability/plugin pathway (ECOS-CORE Stratum 3). The WS6-C PPRST design **aligns to this vocabulary** rather than minting a parallel concept.
2. **ECOS-F-8-2-d1** (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-Services/ECOS-F-8-2-d1-discovery-candidate-set-consumption-specification.md`) is a **consumption/specification record — implements no code**; its realisation lives in Lattice (`lattice/contracts/families/fd-discovery-exchange.yaml` ratified contract family; `lattice/internal/pathfinder/`). Its CS-rules (CS-2 verbatim carriage, CS-6 replay pinning, CS-8 first-class empty, CS-9 fail-closed, CS-10 resolution-at-use-through-the-seam) are adopted as consumption-discipline constraints on the WS6-C design.
3. **Lattice discovery semantics (expressions, visibility, subscriptions, ranking strategies) remain out of chorais scope.** ADR-0129's one-logical-candidate-set partition doctrine is cited as successor-interface vocabulary (WS6-D/mesh) only.
4. ED-03 (collapsed resolution vocabulary) is respected by keeping the three lineages distinct: ADR-0104 selection pipeline (chorais, implemented), ECOS-F discovery consumption (Lattice, implemented; chorais history = specification), WS6-C member-identity resolution (this design).

## 9. Gate impact

- **DES-C33**: unchanged — REG-C01..C08 answered explicitly with evidence (§2).
- **DES-C34**: satisfied under the **amended reading** — Registry singular-selection ownership is preserved as "no selection exercised in WS6-C; consumer-side identity operation; Registry as custodian" (B-1/B-2), pending Authority ratification. The literal D-1 assignment is rejected per §5.
- **DES-C35**: satisfied — Effective IR performs no selection (single-candidate identity); no selection duplication exists.
- **DES-C36**: satisfied — capability gaps recorded (§2–§3); the separate Authority requirement is N-A6, re-scoped to WS6-D activation with predicate/policy grammar.
- **DES-C37**: unchanged — **no Registry modification undertaken** (attestation).
- WS6C-DES-D25 is amended by this addendum; `WS6C-SCOPED-DESIGN-EVIDENCE-01.md` is preserved verbatim. All other DES gates and the EVIDENCE-01 classification (**PASS WITH CONDITIONS**) are unchanged; condition text for N-A6 is superseded by B-1..B-5 pending adjudication.

## 10. Stop-condition and posture attestation

- The §16-relevant condition (design requires unapproved Registry/selection expansion) **fired and is reported here** — this addendum is the report; nothing was silently resolved.
- No Registry edit; no grammar/parser edit; no runtime edit; no EMR schema edit; no consensus wiring; no manifest change; WS6-D not opened; no concern closed.
- HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe` unchanged; no commits; **no remote push**; XM8 `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081` / 399 members / LOCKED.
- Records additive and attributable; no historical evidence rewritten.

*End of WS6C-SCOPED-DESIGN-EVIDENCE-02.*
