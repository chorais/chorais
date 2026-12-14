# AUTHORITY-CHORAIS-MVP-ER-WS1-PREIMPLEMENTATION-DECISIONS-01 — Consolidated Preimplementation Decision Package

**Programme:** Chorais MVP Execution Realisation · **Proposed tranche:** CHORAIS-MVP-ER-01 · **Workstream:** WS-1
**Authority:** Calum Shaw-Mackay · **Executor:** Zed · **Date:** 2026-12-12
**Classification:** Authority decision preparation and governance recording. **Status:** COMPLETE — package prepared for Authority review.

> **Authority position of this document.** Every instrument herein (D1, D3, D4, D6, D8, D9, D10, D11) is *prepared for ratification*. Nothing in this package is a ratified Authority decision, lifts a pause, closes a concern, amends an ADR, or authorises implementation. Where the commission expressed an intended Authority position, that position is formulated as a ratifiable instrument and any evidence materially challenging it is recorded (§12 Contradictions; §14 D13 conditions).

**Consumed evidence base:** `AUDIT-PACKAGE.md` (semantic audit, complete D1–D11) at `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01/`; three parallel read-only investigations executed for this commission — (i) thirteen-pause authoritative inventory, (ii) R-17-6 sixteen-concern inventory, (iii) plugin-admission / version-carrier / tool-vocabulary evidence. All citations are `path:locator` at chorais `main@5ddbb88c` unless otherwise stated.

**Confidence: 88/100 (HIGH).** Deductions recorded at §15.

---

## 0. Headline

**H-1. No pause lift is required for WS-1 as bounded.** All thirteen standing pauses are individually inspected (D5) and dispositioned RETAIN or NOT-APPLICABLE (D6). WS-1's scope (fidelity corrections, System Probe, conformance estate) touches none of the prohibited activities. Three **conditions** (not lifts) bind implementation: no persona/cluster stage-kind dispatch in WS-1 (pauses #1/#2 boundary); a narrow certified-surface authority determination for the System Probe execution surface (pause #6, AD-ECOS-D-5-CS-01 pattern); freeze-path discipline for any pinned/frozen-API file modification (pause #3).

**H-2. The three System Probe blockers are resolvable by ruling without architectural invention.** Evidence establishes: admission machinery is code-complete and real-wired-tested but has **zero installed population** (`pyproject.toml` declares zero entry points; no `importlib.metadata` version read exists; `ep.version` is unsatisfiable by real dist-info); the closed tool vocabulary `_TOOL_CAPABILITY_IDS` (`provider_binding_v1.py:9–25`) exists **de facto with no ratifying record**; ECOS-HELLO's manifest was hand-constructed (no YAML loader — recorded DX gap). D9–D11 prepare canonical, fail-closed resolutions for all three.

**H-3. Two material evidence corrections surfaced by this commission** (§12): (i) **ADR-0151 narrative-vs-code divergence** — the ADR Context still describes a `1.0` default version that was removed under A3-A of AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01; HEAD code is fully fail-closed (`core_identity.py:92–129`). Correction requires an Authority-approved ADR erratum note (protected area). (ii) The "permanently closed tool identifier list" is implemented but **never ratified** — D10 is therefore not an amendment of an existing closed list's authority; it is the *first* ratification of tool-vocabulary governance, which strengthens (not weakens) the fail-closed posture.

**H-4. The R-17-6 population is exactly sixteen and fully reconcilable** (D7/D8). CF-WSG-1..3 CLOSED/RESOLVED (executed WSG-C1..C3, accepted CANONICAL-01); CF-WSG-4..5 ACTIVE standing constraints (consumable by WS-1 documentation discipline); CF-LRV2-1..3 OPEN (future LRV2 scope); CF-WSS-1..2 OPEN (routed ECOS-F:18); DP-1..6 ACCEPTED·CLOSED with successor concerns recorded. None silently disappears; none is absorbed into WS-1.

**H-5. Readiness determination: READY WITH CONDITIONS** (D14). No further architectural investigation is required before the WS-1 implementation commission can be prepared; specified conditions must be satisfied before/at execution.

---

## 1. D1 — Audit Acceptance Disposition

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-AUDIT-DISPOSITION-01` — prepared for ratification.

### 1.1 Proposed acceptance determination

The Authority is invited to ACCEPT the package `AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01` (`AUDIT-PACKAGE.md`: D1–D11, contradictions C-1..C-9, AC trace AC-01..AC-20, confidence 87/100 HIGH) as **sufficient evidence for WS-1 architectural and implementation planning**, subject to the qualifications in §1.3.

### 1.2 Findings accepted (commission §3.2, verified against audit evidence)

| # | Finding | Acceptance basis (audit locator) |
|---|---|---|
| A-1 | The canonical Chord bootstrap pathway remains the authoritative governed Chord execution route | §3 #1 (ECOS-A AO-3, `ECOS-A/DECOR.md:130–134`; live-verified `basic.chord` run) |
| A-2 | `ExecutionEngine` and related execution machinery are not deprecated merely because disconnected from Chord | §6.3 (no staleness/fence flags; frozen API symbol; fence removed under recorded Batch P authority); C-2 resolved |
| A-3 | The principal defect is incomplete semantic carriage, consumption and dispatch across identifiable boundaries | §2.1 four-layer fidelity model (L0–L4), five identifiable loss points |
| A-4 | Rich runtime and cognition capabilities are valid implementation assets, subject to actual evidence and authority limitations | §3 #9–#16 (all executing, Chord-unreachable); §5 classifications bound the claims |
| A-5 | Historical component/contract acceptance does not automatically establish end-user runtime realisation | §5 (14 claims: 2 VALID-END-USER, 6 VALID-CONTRACT, 4 VALID-COMPONENT, 1 VALID-TEST-ONLY, 1 recorded OVERSTATED precedent) |
| A-6 | ECOS-HELLO establishes plugin contract evidence, not execution of the capability body through the canonical runtime | §5 C1; §8 C-9; controlling disclosure "importable, not platform-executed" (`ECOS-HELLO/session-log.md:14`; `tests/ecos_hello/plugins/hello_world/hello_world.py:1–13`) |
| A-7 | System Probe is an appropriate instrument for demonstrating the missing execution boundary | §11 (D9 spec); it converts the ECOS-HELLO VALID-CONTRACT posture into execution-proof |

### 1.3 Acceptance qualifications (recorded per commission §2.1)

1. Acceptance establishes evidence sufficiency for planning, **not** ratification of the audit's recommendations. G-14, EBC-1, the disposition matrix and the System Probe spec are ratified (or not) by the separate instruments D3/D4 herein.
2. The audit's fidelity labels (CONSUMED / CARRIED-NOT-CONSUMED / SILENTLY-DISCARDED / LOUD) and acceptance-integrity labels (VALID-END-USER etc.) are **audit labels, not canonical governance states**; D2 maps them into the ratifiable realisation-evidence model.
3. Confidence deductions carried forward unconditionally: `when`-predicate evaluation depth unverified; three example characterisations from same-HEAD prior reads; consensus engine has no unit test (coverage gap, not proof of absence); C-7 end-user evidence relies on the record's own verification claim (pause-gated).

### 1.4 Historical acceptance preservation (commission §3.3)

No historical acceptance record is invalidated by this disposition. Where the audit established a lower realisation level than a derived artefact's headline implied (e.g. WS-G register rows "REALISED · ACCEPTED" = battery-validated component, audit §5 C10), the correction mechanism is **re-labelling under the D2 realisation model at the evidence-supported level**, not reversal of the underlying acceptance. The DEMO-AL-3 OVERSTATED precedent (audit §5 C8) already demonstrates the estate's correction pattern: record the discrepancy, correct the derived labelling, preserve the acceptance. Discrepancies identified by the audit are enumerated in D2 §2.4 and require no further act beyond D2's adoption.

---

## 2. D2 — Five-Level Realisation Evidence Model

**Scope:** Chorais MVP programme only (commission §4.4). Wider adoption across ECOS, Lattice, GOV, DX or RC is **not authorised** by this commission and is not proposed.

### 2.1 Levels (as commissioned)

| Level | Classification | Required evidence |
|---|---|---|
| R1 | DESIGN-REALISED | Accepted design and documented understanding |
| R2 | CONTRACT-REALISED | Authoritative, validated contract incorporation |
| R3 | COMPONENT-REALISED | Executable component and component-level evidence |
| R4 | RUNTIME-REALISED | Behaviour consumed through the canonical runtime |
| R5 | END-USER-REALISED | Behaviour demonstrated through an intended user-facing execution path |

### 2.2 Interpretation constraints (binding)

R-levels describe progression from accepted design towards end-user realisation. They confer no execution authority, replace no governance state, imply no release readiness, conceal no contractual deficiency, and **never convert test-only evidence into runtime evidence**. A claimed level requires evidence appropriate to that level; component-level implementation without contractual or runtime integration is explicitly recordable as an exception.

### 2.3 Mapping from audit labels to R-levels (interpretive aid, not equivalence)

| Audit label | Maximum claimable R-level | Rationale |
|---|---|---|
| VALID-END-USER | R5 | Demonstrated through an intended user-facing path |
| VALID-COMPONENT | R3 | Component execution evidenced; runtime/end-user not established |
| VALID-CONTRACT | R2 | Contract validated; execution not established |
| VALID-TEST-ONLY | R3 with explicit test-infra qualification | Component evidence only; **never** R4/R5 |
| CARRIED-NOT-CONSUMED | At most R2/R3 for carriage; R4/R5 prohibited | Semantics survive without behavioural consumption |
| DISCONNECTED | R3 (machinery); R4/R5 unestablished | Executable but unreachable from the intended pathway |
| OVERSTATED | Claim exceeds evidence level; re-label at supported level | Per §1.4 correction mechanism |

### 2.4 Initial application (14 audited claims + headline capabilities)

| Item | R-level | Qualification / exception |
|---|---|---|
| C1 ECOS-HELLO plugin chain | R2 (chain); R3 (admission machinery) | Capability body never platform-executed — R4/R5 prohibited |
| C2 F:16 OUV determinations | R3 | Clean-room `lrv` instrument, single provider; not the operational CLI |
| C3 F:14 Lattice 1.0 | R2 | "Authorised-Absent" items recorded |
| C4 F:15 LATTICE REALISED | R2 | Semantics carried; runtime effect arrived via F:16 |
| C5 CIET-2.9 persona/cluster | R3 (test-only) | Stub-based, in-process; must not back R4/R5 claims |
| C6 Cluster-execution gate | R3 (machinery) | Authority-gated (pauses #1/#2); R4/R5 unestablished |
| C7 ALPHA-DEMO certified surfaces | **R5 (bounded)** | Certified surface only; re-execution pause-gated |
| C8 DEMO-AL-3 | OVERSTATED (historical, corrected) | Correction-programme precedent |
| C9 F:17 Registry Resolve | **R5** | lattice CLI, RRV corpus, byte-identical replay |
| C10 WS-G register rows | R3 | Battery-validated component |
| C11 F:16 OUV-4 exchange | R3 | Governance refusal at exchange layer, not user layer |
| C12 ECOS readiness ledger | Boundary acknowledgments | Self-recorded gaps — cite, don't re-derive |
| C13 ECOS-A WU7 tool convergence | R2/R3 | Structural governance-in-invocation proof |
| C14 VERIFICATION lineage | R2 | Contract-proven; user-visible refusal UX bounded by C7 |
| Bootstrap loop (Chord-executable core) | **R4 → R5** | R4: canonical runtime consumption; R5: live-verified CLI run of `basic.chord` (audit §3 #1) |
| Tool invocation + governance refusal | R4 | Unit-tested; end-user refusal UX at R3 (C11/C14 boundary) |
| PersonaExecutor / ClusterExecutor / AssemblyExecutor / ScenaExecutor | R3 | Real, tested, Chord-unreachable (audit §3 #9–#13) |
| CognitionOrchestrator + ConsensusEngine | R3 | CLI/bridge-reachable; consensus has **no unit test** (audit §3 #15–#16) |
| Plugin admission/registry/capability machinery | R3 | Code-complete, real-wired-tested, **zero installed population** (audit §3 #17) |
| Replay engines (both) | R3 | Suite-backed; operator-surface replay not Chord-authored (audit §3 #20) |
| Sutarti / Presence | R4→R5 (chord-file mode) | Router to bootstrap stack; UI over `/api/execute` (audit §3 #19/#24) |

Rule of use: any future MVP claim must cite its R-level and evidence; a claim may not exceed the mapped level without new evidence at the higher level.

---

## 3. D3 — G-14 Option A′ + D Architectural Ratification

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-EXECUTION-ARCHITECTURE-RATIFICATION-01` — prepared for ratification.

### 3.1 Proposed determination

The Authority is invited to RATIFY **Option A′ + D**: *bootstrap-canonical execution convergence through delegation bridges, accompanied by selective consolidation*, as recorded in audit §7.2, consuming the corrected G-14 premise (no stale Engine stack — audit §6.3; contradiction C-2 resolved).

### 3.2 Binding architectural principles (C-1..C-8, as commissioned)

| # | Principle | Binding content | Evidence anchor |
|---|---|---|---|
| C-1 | Canonical execution | The existing Chord bootstrap pathway (`run_chord_source` → `DefaultRuntimeLoop`) remains authoritative for Chord-source execution | ECOS-A AO-3 (`ECOS-A/DECOR.md:130–134`) |
| C-2 | Delegation | Existing runtime and cognition capabilities are consumed through the established delegation-bridge pattern (R8 one-bridge; precedents `chorus_executor.py:14–53`; sutarti congregation route) | Audit §7.2 item 2 |
| C-3 | No competing runtime | No alternative canonical Chord runtime is introduced | Audit §7.1 (Option C rejected: convergence-programme cost, highest replay risk) |
| C-4 | Semantic fidelity | Chord declarations retain executable meaning through materialisation and dispatch (EBC-1 is the enforcement instrument) | Audit §2.1 |
| C-5 | Governance equivalence | Delegated execution preserves the governance guarantees of the canonical pathway (governed bootstrap executor pin respected) | `_GovernedBootstrapStageExecutor`; ECOS-A AO-3 |
| C-6 | Identity integrity | Authored identity, version, configuration and capability restrictions survive execution boundaries (L4 carriage fix is a prerequisite for any registry-routed persona/cluster work) | Audit §2.1 L4; EBC-1 rule 5 |
| C-7 | Replay and provenance | Convergence preserves applicable deterministic-execution and evidence requirements (standing pause #7 byte-identity expectation respected) | EBC-1 rule 8; `chord/lowering/scena_provenance.py:79–98` |
| C-8 | Selective consolidation | Existing execution implementations are retained, merged or retired **only through separately authorised dispositions**; no retirement is authorised by this ratification | D3.3 below |

### 3.3 Execution machinery dispositions (commission §5.4, verified against audit §6/§9)

| Component | Proposed disposition | Verification |
|---|---|---|
| Bootstrap runtime | **RETAIN, canonical** | Audit §3 #1; finding A-1 |
| PersonaExecutor | **RETAIN, future delegation consumer** | Audit §3 #9; no staleness flags (§6.3) |
| ClusterExecutor | **RETAIN, DAG-node execution** | Audit §6.2 P4; §9 matrix |
| CognitionOrchestrator | **RETAIN, cognitive execution** | Audit §3 #15 |
| ConsensusEngine | **RETAIN, consensus and dissent** — plus a unit-test coverage obligation (recorded gap, audit §3 #16; stale docstring correction is M-1) | §8 C-4/C-5 |
| AssemblyExecutor | **RETAIN, defer direct Chord integration** (not wired into Chord in WS-1; re-evaluated at WS-4/WS-5) | Audit §7.2 item 5; §6.2 P2 |
| Execution/ABC engine family | **RETAIN WITH LIMITATION** (fenced modes documented, no production caller); separate consolidation disposition later | Audit §6.2 P1; §9 |
| ChordExecutor | **RETAIN AS TEST-ONLY** (already governance-recorded, RA-ADR-1) | Audit §6.1 #8 |
| Replay engines (two) | **RETAIN DISTINCT ROLES** (simulation-based vs evaluator-pipeline; roles note required) | Audit §6.2 P6 |
| Dual expansion engines | **REFER FOR SUBSEQUENT CONSOLIDATION DECISION** (governance written against the L1 engine does not bind the bootstrap path — must be recorded either way) | Audit §2.2 tail; §9 |

**No component retirement is authorised** by this instrument (commission §5.4).

### 3.4 Consensus boundary (O-R10 preserved, commission §5.5)

The ratification **explicitly preserves O-R10**: `ClusterExecutor.first_non_empty` (`cluster_executor.py:84–91`) is **not** cognitive consensus — the prohibition is recorded in code itself. The CognitionOrchestrator/ConsensusEngine pathway (`cognition/consensus/engine.py:55–107`, veto at `dissent_ratio > 0.66`) remains the appropriate existing cognitive consensus mechanism, subject to applicable authority and acceptance requirements. Satisfaction of the O-R10 ordering gate (2026-10-09) is not an activation authority; any arbitration work requires its own explicit recorded authority (Batch-O DECOR L27).

### 3.5 Ratification effect boundaries

Ratifying A′+D: (i) fixes the wiring *direction* for WS-1 (bootstrap-delegation, not assembly-lowering-extension, not new canonical representation); (ii) makes C-1..C-8 binding acceptance criteria for WS-1 and subsequent WS workstreams; (iii) does **not** authorise any code change, does not activate cluster execution (pauses #1/#2 remain), and does not retire any component.

---

## 4. D4 — EBC-1 Ratification Instrument

**Instrument:** `EBC-1: Chord-to-Chorais Execution Boundary Contract` — prepared for ratification, consuming the audit's proposed EBC-1 (audit §10) **without redesign**.

### 4.1 Adopted principles (verbatim obligations, audit §10 preserved)

| ID | Principle | Obligation |
|---|---|---|
| EBC-1A | No silent semantic loss | Every executable construct is consumed, explicitly deferred under authority, or rejected with an appropriate diagnostic. Silent successful execution without performing declared executable behaviour is prohibited |
| EBC-1B | Invocation fidelity | Authored tool identity, provider selection and typed arguments must reach the actual invocation |
| EBC-1C | Configuration integrity | Authored configuration survives relevant materialisation and execution boundaries |
| EBC-1D | Stage dispatch integrity | Runtime stage dispatch corresponds to supported Chord execution semantics |
| EBC-1E | Governance carriage | Governance envelopes, restrictions and refusal decisions remain attributable |
| EBC-1F | Failure typing | Unsupported operations produce explicit failure outcomes |
| EBC-1G | Provenance | Execution evidence identifies relevant actors, capabilities, providers, plugins and invocations |
| EBC-1H | Entry-point parity | Equivalent claimed behaviour across CLI, HTTP and programmatic entry points honours the same semantic contract (SP-15) |
| EBC-1I | Delegation discipline | Delegation uses the authorised bridge architecture and preserves canonical governance |

### 4.2 Progressive implementation map (commission §6.3 — ratification must not imply capabilities are already implemented)

| Tier | Principles | Effect |
|---|---|---|
| **Binding immediately upon ratification** | EBC-1A (as an *accounting* obligation: the audit §9 disposition matrix becomes the maintained machine-checkable conformance artefact; unlisted construct = conformance failure), EBC-1F, EBC-1E (for the existing refusal pathway `tool_invoker.py:167–179` as reference implementation), EBC-1H (for any equivalence claim made), EBC-1I (for any delegation introduced) | Normative discipline on all WS-1+ work and documentation; no code change implied |
| **WS-1 implementation obligations** | EBC-1A carriage corrections for the L1/L2 field sets (carry or loudly disposition); EBC-1B (extract authored `provider_id`; invocation carriage or loud diagnostic for invocation-bearing custom stages); EBC-1C for WS-1 scope; EBC-1D for the `> tool` anchor dispatch closure + loud diagnostics for unsupported anchors; EBC-1G for System Probe provenance (SP-10) | Enforced by the WS-1 charter completion gate: no executable construct within WS-1 scope silently disappears |
| **Reserved for later workstreams** | EBC-1C full configuration integrity incl. cognition carriage L4 fix (prerequisite for WS-5/WS-6 registry routes); EBC-1D persona/cluster/memory stage-kind closure (WS-5/WS-6/WS-3); parallel qualifier realisation (WS-4; SP-13/SP-14 specify now, implement then); governance envelope full carriage (WS-7); SP-07 full typed carriage (WS-3) | Deferred with explicit status; each remains in the disposition table (DEFERRED-AUTHORISED), never silently dropped |

### 4.3 Ratification effect boundaries

Ratifying EBC-1 establishes the execution-boundary contract as binding acceptance doctrine for the MVP programme. It does not implement anything, does not amend the audit's §10 text, and does not authorise grammar or runtime changes. Interim silent-loss behaviour (the current L1 discard set, audit §2.1) is explicitly non-conforming from ratification and must be corrected or loudly dispositioned within WS-1 scope.

---

## 5. D5 — Thirteen-Pause Applicability Ledger

**Method:** every pause inspected from its authoritative record, not from summaries (commission §7.1). Canonical enumeration confirmed at `ECOS-F-5-opening-readiness-review-d4-standing-pause-assessment.md` "Pause Assessment Table" (L38–52), citing `.fugue/state/ecos/prior-tranche.md` §Standing Pauses; corroborated by `programme-decor.md` P-CON-01 and every ECOS-F closure record F:4→F:17 ("thirteen standing pauses UNLIFTED"). **No lifting record exists for any of the thirteen** (verified against FCQR-1 Stream E, G-7 note, and every tranche closure/opening F:4–F:17; the XM8 re-freeze of 2026-11-25 and AD-ECOS-D-5-CS-01 are a freeze refresh and a bounded gate exercise respectively — neither is a lift). Programme posture at investigation: ECOS-F:17 OPEN · ACTIVE (opened 2026-12-10); all thirteen bind F:17 work.

| # | Identifier | Authoritative source | Status | Prohibited / required activity | WS-1 applicability | Proposed disposition | Conditions / review point |
|---|---|---|---|---|---|---|---|
| 1 | ADR-RX-01 implementation pause | `.fugue/history/HITL-3/Batch-M/session-log.md` §39 (L8564–8566); ECOS debt-register §C1 | IN FORCE, never lifted | "no Batch N, no ADR-RX-01 implementation, no cluster cognition work, no handoff-contract implementation" | **None.** WS-1 does none of these; WS-1 excludes persona/cluster realisation (WS-5/WS-6) | **RETAIN** (commission posture) | WS-1 charter must record the exclusion explicitly; review at WS-5/WS-6 commissioning |
| 2 | Post-closure cluster execution/activation/unfencing authority ungranted | `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §5 item 2, §2 row 8; completion-authority-record §9(d); ECOS debt-register §C2 | IN FORCE; P-S1/P-S2 expired 2026-10-13 with Batch P closure | Cluster execution, activation, unfencing — each requires separate recorded authority | **None for WS-1 scope** (see §6.2 boundary condition) | **RETAIN for WS-1** (commission posture) | Future lift decision preserved for WS-5/WS-6 (§6.3); never lifted by MVP-destination acceptance |
| 3 | XM8 freeze discipline | Origin `HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §7 item 7; current digest: `AUTHORITY-AD-XM8-REFREEZE-CLOSE-01` / FCQR INDEX DA-FC-17 (CLOSED 2026-11-25, digest `c9561e06…`) | IN FORCE — re-frozen 2026-11-25, not lifted | Changes to hash-pinned files break pins loudly; require authority-owned re-freeze; new-module pins need their own ruling (RQ-D-3) | **Applicable as process discipline:** WS-1 fidelity corrections and tool-vocabulary work may modify pinned/frozen-API files (e.g. `capability_for_tool_id`, `DefaultToolGovernanceEnforcer` are frozen runtime symbols) | **RETAIN**; each modification follows the established freeze/re-freeze authority path | Condition C-3 in D14; never silent correction |
| 4 | HITL-3 five-fixture reference-corpus sentinel | `HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §7 item 8 (P-R9); fixtures `tests/fixtures/hitl_3/reference_corpus/` | IN FORCE | Grammar/parser work breaking the five fixtures is a loud intended signal requiring authority disposition, never patched around | **Applicable as discipline:** WS-1 L1/L2 corrections touch IR/materialisation adjacent to parser output | **RETAIN** | If a WS-1 correction breaks a sentinel fixture, the breakage is reported and dispositioned by authority, not worked around |
| 5 | O-R10 consensus-before-arbitration | `.fugue/history/HITL-3/Batch-O/DECOR.md` L21, L27 | BINDING/IN FORCE (ordering gate satisfied 2026-10-09; activation prohibition persists) | Arbitration implementation/activation before consensus requires its own authority | **None.** WS-1 activates neither; D3 §3.4 preserves O-R10 explicitly | **RETAIN** | Reviewed whenever cluster/consensus work is commissioned (WS-6) |
| 6 | Certified-surface authority requirement (AD-ECOS-D-5-CS-01 pattern) | `.fugue/history/governance/AD-ECOS-D-5-CS-01_ECOS-D_5_CERTIFIED_SURFACE_AUTHORITY_DISPOSITION.md`; ECOS-C DECOR L71 | IN FORCE (the AD was a bounded exercise for one work unit, not a lift) | Provider-path/transport implementation work proceeds only through a certified-surface authority event | **Possible narrow touchpoint:** System Probe is provider-backed execution through the canonical boundary — plausibly provider-path work (see §6.2) | **RETAIN**; narrow authority event proposed for the probe surface, per the established AD-ECOS-D-5-CS-01 pattern | Resolved as condition C-2 in D14 (decision for the WS-1 commission to carry) |
| 7 | Deterministic-path byte-identity expectation | `ECOS-C/DECOR.md` L71, L114; origin ECOS-A DECOR A-R2 (L16) | IN FORCE — honoured as discipline, not lifted | Deterministic-path executions reproduce byte-identical outputs | **Applicable as discipline:** SP-11 replay evidence and probe determinism must satisfy it | **RETAIN** | Enforced by determinism gates; verified in WS-1 conformance estate |
| 8 | Federated six-peer-root shape and frozen API surface | `ECOS-A/DECOR.md` L99; carried ECOS-A..D closure records | IN FORCE | Federated topology and API surface pinned; changes require authority | **None.** WS-1 touches no federated surface | **NOT-APPLICABLE to WS-1 scope**; RETAIN generally | — |
| 9 | Protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/`) | `.fugue/fugue-config.yaml` (`protected:`); governance core §9/§10 | IN FORCE | Writes approval-gated; `archive/` always protected | **Applicable if** WS-1 requires ADR errata (e.g. ADR-0151 narrative correction, §12 NC-1) or design-doc updates | **RETAIN** | Any ADR erratum requires explicit Authority approval per protected-area rules |
| 10 | SD-1 PostgreSQL standing regression directive (ECOS-F:2:3 D-11) | `ECOS-F-2-3-postgresql-persistence-provider-disposition.md` "D-11 Standing Regression Directive" (L457ff) | IN FORCE — a directive, obeyed not lifted | PostgreSQL started and available whenever PostgreSQL-backed verification occurs; re-adopted as P-CON-05 (restart chain mandatory on store-semantics change) | **None.** WS-1 touches no store semantics | **NOT-APPLICABLE to WS-1 scope**; RETAIN generally | Triggers only if WS-1 verification later scopes persistence surfaces |
| 11 | TA-01 D-7 sharding/relationships pause | `ECOS-F-TA-01-tranche-a-opening-authority-act.md` "D-7 Explicit Exclusions" (L452–478) | IN FORCE — conditional on charter scoping those surfaces | Discovery/Understanding/Collections/Relationships/Governance Runtime/Federation/etc. excluded unless separately authorised | **None.** WS-1 scopes no repository surfaces | **NOT-APPLICABLE to WS-1 scope**; RETAIN generally | — |
| 12 | ADR-0137 snapshot/preservation pause | `docs/adr/ADR-0137-preservation-snapshot-backup-and-recovery.md` + ECOS-F tranche-register deferral rulings | IN FORCE — conditional | Runtime implementation of preservation/snapshot/recovery surfaces | **None.** WS-1 scopes none | **NOT-APPLICABLE to WS-1 scope**; RETAIN generally | — |
| 13 | IA-01 optimistic-concurrency deferral | ECOS-F Tranche-3 closure-record L241/L279; OP-7 (tranche-map L7572) | IN FORCE — conditional | Optimistic-concurrency repository surfaces deferred | **None.** WS-1 scopes none | **NOT-APPLICABLE to WS-1 scope**; RETAIN generally | — |

---

## 6. D6 — Standing-Pause Disposition and Narrow Authorisation Assessment

**Instrument:** standing-pause disposition — prepared for ratification.

### 6.1 Proposed disposition summary

All thirteen pauses: **RETAIN** (five explicitly per the commission's directed posture — #1, #2, #3, #5, #6; eight as NOT-APPLICABLE-to-WS-1-scope with general retention). **No pause lift is proposed.** The commission posture is adopted without deviation: the evidence supports it — WS-1's audit-derived scope (audit §12: fidelity corrections, System Probe, conformance estate; explicit exclusions of scheduler/cluster/persona/MCP/Lattice/frontend work) intersects none of the prohibited activities.

### 6.2 Narrow authorisation assessment (commission §7.3, activity-by-activity)

| WS-1 activity | Within a standing prohibition? | Analysis |
|---|---|---|
| Chord semantic carriage (L1/L2 fidelity corrections) | No | Touches materialisation/IR routing; not ADR-RX-01 implementation, not cluster cognition work, not handoff-contract implementation. Fixture-sentinel discipline (#4) and freeze discipline (#3) apply as process, not prohibition |
| Provider selection (extract authored `provider_id`) | No | Runtime provider-binding logic; no certified-surface transport work in itself |
| Argument propagation (invocation carriage) | No | As above |
| Unsupported-construct diagnostics | No | Pure diagnostics; strengthens fail-closed posture |
| Canonical plugin registration (entry-point participation) | No | Uses existing canonical groups; no bespoke pathway; pause #8's frozen API surface is respected via the freeze path |
| **System Probe execution** | **Possible narrow touchpoint with #6** | The probe is provider-backed execution through the canonical boundary. The certified-surface gate historically governed "provider-path/transport implementation work" (ECOS-C DECOR L71). Whether probe execution constitutes provider-path work is not determined by any record found. **Resolution proposed:** a narrow certified-surface authority determination for the System Probe execution surface, pattern-matched to AD-ECOS-D-5-CS-01 (bounded exercise for one work unit, not a lift) — carried as condition C-2 (D14). The conservative reading is adopted; no blanket lift is proposed |
| Governance refusal (SP-08 negative path) | No | Exercises the existing, unit-tested refusal pathway; prohibits nothing, activates nothing |
| Replay and provenance tests | No | Subject to byte-identity discipline (#7), which they affirm rather than conflict with |

**Boundary condition (recorded, binding on the WS-1 commission):** WS-1 MUST NOT add persona/cluster stage-kind dispatch, activate cluster machinery, or unfence any fenced surface. Such work belongs to WS-5/WS-6 and remains behind pauses #1/#2. If WS-1 implementation encounters a need to dispatch persona/cluster kinds, that is evidence for the future pause adjudication, not licence to proceed.

### 6.3 Future cluster work (commission §7.4)

The Authority's intended position — defer cluster-execution pause lifting until the persona and cluster workstreams (WS-5/WS-6) are ready — is **preserved**. The required future decision is recorded: at WS-5/WS-6 commissioning, the Authority will need (at minimum) a pause #1 adjudication (ADR-RX-01 implementation authority) and a pause #2 adjudication (cluster execution/activation, and unfencing separately per completion-authority-record §9(d)). This package neither prepares nor presumes those acts.

---

## 7. D7 — Sixteen-Concern R-17-6 Applicability Ledger

**Authoritative frame (verified):** R-17-6 is a **Tranche-17 DECOR governance ruling** recorded at activation — `ECOS-F/Tranche-17-Applications-Trust/DECOR.md`, "Governance Rulings (recorded at activation, binding)": *"The first charter, assessment or execution package of each workstream shall explicitly disposition CF-LRV2-1..3, CF-WSG-1..5, CF-WSS-1..2 (and DP-1..DP-6); no item may silently disappear (OPENING-01 §12; ADDENDUM-01 §7)"*. Authority basis: `AUTHORITY-ECOS-F-17-OPENING-01.md` §12 (ten CF items; "No item may silently disappear") + `AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02-DISPOSITION-01-ADDENDUM-01.md` §7 (Future Review Requirement) and §6 (DP register). **Count verified: exactly sixteen** (3+5+2+6; corroborated by T16 SUCCESSOR_INPUTS §6 "all 16 items destinationed of record"). This ledger is the WS-1-package disposition required by R-17-6 (WS-1 being the first ER workstream package).

Legend for WS-1 applicability: **DIRECT** (WS-1 must act), **INDIRECT** (binding constraint on WS-1 outputs), **NONE** (irrelevant to WS-1 — destination preserved).

### LRV2 group

| Field | CF-LRV2-1 | CF-LRV2-2 | CF-LRV2-3 |
|---|---|---|---|
| Identifier | Discovery Influence Differential | Relationship Influence Differential | Lens Coverage Expansion (originating-register name; elsewhere "Future Lens Expansion" — same ID, same trigger) |
| Source | ADDENDUM-01 §3 (L75–112 / L114–149 / L151–173) | 〃 | 〃 |
| Status | **OPEN**, routed to future LRV2 scope (WSG-C7 §2; WSG-D7 §4.2) | **OPEN** | **OPEN**; no LRV2 work commenced against it |
| Owner | LRV2 workstream / future LRV2 operational scope | 〃 | 〃 |
| Destination | Future LRV2 Scope (ADDENDUM-01 §3) | 〃 | 〃 |
| WS-1 applicability | **NONE** | **NONE** | **NONE** |
| Required protection | No-silent-disappearance; disposition by first LRV2 charter/assessment (ADDENDUM-01 §7) | 〃 | 〃 |
| Proposed treatment | **PRESERVE EXISTING AUTHORITY AND CARRY FORWARD BY REFERENCE** | 〃 | 〃 |
| Authority impact | None for WS-1 | None | None |
| Evidence note | PFR2 produced *relevant but non-closing* evidence (discovery influence NOT ESTABLISHED on that estate, `WSG-PFR2-ACCEPTANCE-TRACEABILITY.md` §3; relationship influence DEMONSTRATED VIA UNDERSTANDING QUALITY); CF-PFR-2 (candidate) is CLOSED — **do not conflate with CF-LRV2-1/2**, which remain OPEN | 〃 | — |

### WS-G group

| Field | CF-WSG-1 | CF-WSG-2 | CF-WSG-3 | CF-WSG-4 | CF-WSG-5 |
|---|---|---|---|---|---|
| Identifier | Confidence Family Canonical Example (EX-CONF) | Exchange Canonical Example (EX-EXCH) | EX-LENS-101 | Stewardship Naming Guidance | Invocation Guidance |
| Source | ADDENDUM-01 §4 (L181–203 / L205–224 / L227–243 / L245–279 / L281–302) | 〃 | 〃 | 〃 | 〃 |
| Status | **CLOSED / RESOLVED** — executed WSG-C1; accepted `AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01-DISPOSITION-01` §4 ("CF-WSG-1 / EX-CONF / RESOLVED") | **CLOSED / RESOLVED** — WSG-C2; CANONICAL-01 §4 | **CLOSED / RESOLVED** — WSG-C3; CANONICAL-01 §4 | **ACTIVE — standing constraint** (CANONICAL-01 §4: binding on future WS-G work) | **ACTIVE — standing constraint** (scope extended by MPV-RL-1 to the multi-perspective surface, T16 session-log §54) |
| Owner | WS-G workstream | 〃 | 〃 | WS-G (binding on all WS-G surfaces: WSG-D1 §0, WSG-D4 §3, WSG-D5 §0) | 〃 |
| Destination | Executed: WS-G canonical-example programme | 〃 | 〃 | All WS-G documentation surfaces, until a runtime-distinction determination supersedes | 〃 |
| WS-1 applicability | **NONE** (resolved; record only) | **NONE** | **NONE** | **INDIRECT** — WS-1 documentation describing cognition/delegation machinery must not present Iceberg, Synaptic, Pathfinder, RegistryHub, Synthesis as runtime services unless realised | **INDIRECT** — if WS-1 documentation describes invocation pathways, it must honour the invocation-guidance requirement |
| Required protection | Closure records remain authoritative | 〃 | 〃 | Naming discipline on WS-1 conformance artefacts and briefings | 〃 |
| Proposed treatment | **Record resolved status; no action** | 〃 | 〃 | **CONSUME** as binding constraint on WS-1 documentation | **CONSUME** |
| Authority impact | None | None | None | None (existing disposition governs; supersession would require CANONICAL-01 §5-adjacent runtime-distinction determination) | None |
| Evidence | WSG-C7 §2 L13; CANONICAL-01 §4 L125–142 | 〃 | 〃 | CANONICAL-01 §4 L145–161; WSG-C7 §2 L14–15 | 〃 |

### WS-S group

| Field | CF-WSS-1 | CF-WSS-2 |
|---|---|---|
| Identifier | Trust Fabric | Identity, Key & Secret Management |
| Source | ADDENDUM-01 §5 (L304–327 / L329–349) | 〃 |
| Status | **OPEN — preserved, never commenced** ("WS-S READY · NOT YET COMMENCED", T17 session-log §9/§11; "CF-WSS-1..2 remain unstarted — recorded, not absorbed", WSG-D7 §6.4) | **OPEN — preserved, never commenced** (commission §8 expansion: Authentication · Authorisation · RBAC · Secrets · Keys · Encryption · Federated Trust) |
| Owner | WS-S workstream; ownership retained at ECOS-F programme level | 〃 |
| Destination | **ECOS-F:18** (`AUTHORITY-ECOS-F-17-TRANCHE-BOUNDARY-DISPOSITION-01`; ratified `AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01` SD-1: "PRESERVED · ROUTED · NOT CANCELLED · OWNERSHIP RETAINED") | 〃 |
| WS-1 applicability | **INDIRECT** — trust-between-actors questions are adjacent to plugin trust/provenance in D9–D11, but WS-1 consumes *existing* admission/trust machinery only; it establishes no new trust model | **INDIRECT** — the version-carrier ruling touches identity semantics but establishes no authentication/key-management capability |
| Required protection | WS-1 rulings (D9–D11) must not claim to resolve CF-WSS concerns; no absorption into WS-1 | 〃 |
| Proposed treatment | **PRESERVE — destination ECOS-F:18 unchanged**; disposition by first WS-S charter/assessment | 〃 |
| Authority impact | None for WS-1 | None |
| Evidence | OPENING-01 §12; T17 DECOR; WSG-C11 L17; CANONICAL-01 §10 | 〃 |

### DP group (Documentation Preservation)

| Field | DP-1..DP-6 (Lens Behaviour / Perspective Conditioning / Knowledge Evolution / Governed Knowledge Transfer / Operational Recovery / Governed Runtime Behaviour) |
|---|---|
| Source | ADDENDUM-01 §6 "Documentation Preservation Register" (L351–385); enters R-17-6 via DECOR parenthetical "(and DP-1..DP-6)" — **not** enumerated in OPENING-01 §12 (two-layer binding, verified) |
| Status | **ACCEPTED · CLOSED within commissioned scope** — executed via the WS-G Documentation Preservation commission (T17 session-log §63: C-01..C-12, DPT-1..12 12/12 PASS); accepted `AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01` (DP-D1..D12 COMPLETE · ACCEPTED); reconciled WSG-C6; correctives AD-DP-1..4 executed §65, verified WSG-C12, adjudicated ACCEPTED · COMPLETE in `AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01-DISPOSITION-01` §4 |
| Owner | WS-G documentation workstream |
| Destination | Preserved in RTM · CEM · WS-G Documentation · Future Agent Guidance; successor concerns `FUTURE-DOC-DP-1..10` at `.fugue/future/ecos/FUTURE-DOC-wsg-documentation-concerns.md` (FUTURE-DOC-DP-4 PRESERVED · PRIORITY CONCERN; DP-1/2/3/5 enrichment preserved; DP-6/DP-10 WS-S-dependent) |
| WS-1 applicability | **INDIRECT (DP-6, Governed Runtime Behaviour)** — WS-1 execution evidence and governance documentation should remain consistent with the preserved governed-runtime-behaviour documentation. Others: NONE |
| Required protection | Successor concerns remain live; closures remain authoritative |
| Proposed treatment | **Record closure; consume DP-6 as a consistency constraint on WS-1 evidence documentation** |
| Authority impact | None |

**No-silent-disappearance verification:** all sixteen accounted above; none removed, closed (beyond their own recorded closures), reassigned, or implicitly satisfied by WS-1. The R-17-6 obligation for the WS-G workstream was recorded DISCHARGED (WSG-C8 §2); this ledger discharges it for the WS-1 package.

---

## 8. D8 — R-17-6 Preservation Disposition

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-WS1-R17-6-CONCERN-DISPOSITION-01` — prepared for ratification (constituted by D7's ledger plus this disposition).

1. **Preservation rule applied individually, not generically.** The default disposition (PRESERVE EXISTING AUTHORITY AND CARRY FORWARD BY REFERENCE) was applied only where no more specific recorded disposition governs. Deviations: CF-WSG-1..3 and DP-1..6 carry **recorded closures** — preserved *as closed*, by citation (§7); CF-WSG-4..5 carry **active standing constraints** — consumed by WS-1 documentation discipline; CF-LRV2-* and CF-WSS-* carry **open destinations** — preserved with destinations unchanged.
2. **No absorption.** Nothing in D9–D11 claims to resolve CF-WSS-1/2 (trust/identity management) or CF-LRV2-* (knowledge-estate influence questions). The plugin rulings consume existing admission/trust machinery; they create no new trust model.
3. **Concerns requiring additional Authority action before WS-1 implementation: none.** No R-17-6 concern gates WS-1. The only pre-implementation Authority items are outside the R-17-6 population: the three rulings (D9–D11), the certified-surface determination (§6.2), and the WS-1 commission itself (R-17-4).
4. **Carriage into WS-1.** The WS-1 commission opening package shall include this ledger by reference (per R-17-6's "first charter, assessment or execution package of each workstream" requirement), and WS-1 acceptance evidence must show the ledger was consumed (documentation constraints CF-WSG-4/5 and DP-6 honoured).

---

## 9. D9 — Plugin Version-Carrier Ruling

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-PLUGIN-VERSION-CARRIER-01` — prepared for ratification.

### 9.1 Established facts (evidence)

| Fact | Evidence |
|---|---|
| Identity is `{namespace, name, version}`; version change = new identity, never aliasing | ADR-0151 D-3 (`docs/adr/ADR-0151-registry-identity-model.md:272–299`), Accepted, ratified 2026-11-25 |
| Version resolution is fail-closed with no silent default at HEAD | `chorais/core_identity.py:92–129` (`resolve_identity_version`; empty/inconsistent → `RegistryIdentityVersionError`; exact-match `name@version` ↔ declared) |
| Entry-point admission requires a declared version on the entry point itself; real `importlib.metadata.EntryPoint` objects carry no version attribute; no distribution version is read anywhere (`importlib.metadata.version()` calls: zero) | Extension tier `chorais/execution/admission.py:553–565`; category tier `:901–916` (A3-A removal note, verbatim: "identity version fabrication during admission is not conformant with ADR-0151"); test evidence `tests/unit/test_ecosd_plugin_substrate_real_wired.py:18–22, 146–151` |
| Manifest version is mandatory and must agree with runtime metadata | `plugin_manifest_contract.py:84–96, 111–112, 138–141` (`ManifestAuthorityError` on disagreement) |
| The ADR's Context clause is stale relative to code | ADR-0151 Context L78–79 ("defaults unversioned declarations to version 1.0") vs A3-A removal under AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §5 (in-code at `admission.py:903–907`) — see §12 NC-1 |
| The `1.0`/`1.0.0` mismatch class is real and fail-closed by design | `chord/stdlib/loader.py:14–21` (`core.Analyst@1.0`) vs `cognition/registry/resolve.py:65–68, 78–91, 124–134` (exact-match, no aliasing) — the 61-test red population |

### 9.2 Proposed determination (ratifiable)

**The authoritative plugin version is the declared version carried on the entry-point object itself, cross-validated against the declaring distribution's metadata; no source may be fabricated, defaulted, normalised or silently substituted.**

1. **Primary identity source:** the loaded entry-point object MUST expose a version attribute (string, non-empty). This is the ADR-0151 identity-bearing declaration; admission fails closed without it (current behaviour, unchanged in principle — the ruling authorises the *carrier mechanism*, not a relaxation).
2. **Distribution cross-validation carrier:** the admission pipeline MAY read `importlib.metadata.version(distribution_name)` for the distribution that supplied the entry point and MUST require **exact string equality** with the declared entry-point version; any mismatch is a loud typed failure (`RegistryIdentityVersionError`), collected as a load error without partial registration. This is *reconciliation of two declared sources*, not normalisation: neither source is "corrected" against the other — disagreement is failure.
3. **Manifest reconciliation:** `PluginManifest.version` MUST equal the declared/validated version (`assert_manifest_authoritative` unchanged, `plugin_manifest_contract.py:138–141`).
4. **No normalisation as aliasing (ADR-0151 D-3):** version comparison is exact-match. SemVer normalisation (`1.0` ↔ `1.0.0`) is prohibited as identity aliasing. The stdlib red-test population is resolved by aligning the *carrier* (`chord/stdlib/loader.py` registering the literal declared form) or the *declarations*, under separate maintenance authority (M-1) — never by loosening the resolver.
5. **Version freezing and provenance:** the validated version participates in the `x13.core.identity.v1` identity-contract hash (`base_registry.py:207, 536–546`); replay evidence carries plugin identity `{namespace, name, version}` + distribution identity.
6. **Failure behaviour:** absence, emptiness, or any disagreement across (entry-point declaration, distribution metadata, manifest) = fail-closed typed refusal before registration; no versionless admission; no identity aliasing; no weakening of existing fail-closed behaviour.
7. **ADR erratum (requires separate Authority approval, protected area):** ADR-0151 Context L78–79 should be annotated to record the A3-A removal of the default-version behaviour (§12 NC-1). The erratum is documentation-only; D-3/D-4 semantics are unchanged.

**Mandatory constraints honoured:** no fabricated version; no silent fallback; no versionless admission; no identity aliasing; no weakening of fail-closed behaviour. **Outcome:** a deterministic, implementable version-carriage contract suitable for System Probe (`probe@0.1.0`) and future third-party plugins.

---

## 10. D10 — Tool-Vocabulary / Capability-Mapping Ruling

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-TOOL-CAPABILITY-VOCABULARY-01` — prepared for ratification.

### 10.1 Established facts (evidence)

| Fact | Evidence |
|---|---|
| The closed tool identifier list exists in implementation: `_TOOL_CAPABILITY_IDS`, 15 ids → capability ids | `chorais/runtime/provider_binding_v1.py:9–25`; fail-closed accessor `capability_for_tool_id` (`:203–207`, `KeyError` outside map) |
| **No ratifying record exists** — no ADR or authority record establishes the closed list | Grep across `docs/adr/` (150+ ADRs): no hit for `provider_binding_v1` / `_TOOL_CAPABILITY_IDS` / tool-vocabulary decision; prerequisite status recorded only in assessment packages (audit §7.2; DESTINATION-ASSESSMENT G-7) — see §12 NC-2 |
| Invocation governance enforcement is canonical and unit-tested | `DefaultToolGovernanceEnforcer` (`chorais/runtime/tool_governance.py:51–126`: allow/deny lists, provider allowlists, per-stage budgets, argument-schema validation, sensitive-data redaction); call site `tool_invoker.py:167–179`; refusal → typed canonical error |
| Plugin capability declarations, matching, resolution and candidate sets exist as canonical machinery | `capability_contract.py`, `capability_matching.py`, `candidate_set_contract.py`, `resolution_stage.py` (ADR-0104); ECOS-E:13 negotiation lifecycle (`chorais/memory/capability_runtime.py`) |
| Composed plugin addresses are namespaced and versioned | ADR-0101 §7.1 (`plugins.<ns>.<name>.<registration>@<version>`) |
| Enforcement symbols are API-frozen | `api_freeze_manifest.json`: `DefaultToolGovernanceEnforcer`, `DefaultToolInvoker`, `capability_for_tool_id`, binding-envelope family frozen — extension is a freeze event under the established authority path |

### 10.2 Proposed determination (ratifiable)

**Plugin tools participate as registry-resolved capabilities; the intrinsic closed vocabulary remains authoritative for intrinsic tools; tool identity remains unambiguous, namespaced and versioned; execution authority is granted by admission and governance, never by declaration.**

1. **Two identity planes, one invocation path.** Intrinsic tools keep the closed vocabulary (`_TOOL_CAPABILITY_IDS`) as their authoritative identity space, extended **only by recorded authority** (this ruling establishes that governance going forward; §12 NC-2). Independently distributed plugins expose executable tool capabilities through the canonical capability pipeline (manifest declaration → admission → registry capability objects → matching/resolution per ADR-0104), with tool identities namespaced by plugin identity (ADR-0101 composed addresses), e.g. `plugins.probe.greet@0.1.0` — collision-free by construction; a namespace/version collision is an admission failure, not an override.
2. **Registry-mediated resolution.** Capability resolution (candidate sets → selection → admission) is the sole route from "plugin declares a capability" to "invocable tool identity". Manifests do not grant execution authority; capability declaration does not imply admission.
3. **Governance unchanged.** Plugin-tool invocations flow through the existing governed `DefaultToolInvoker` path with `DefaultToolGovernanceEnforcer` enforcement (allow/deny, budgets, argument schemas, redaction) unchanged and authoritative. Unknown tools fail explicitly (`capability_for_tool_id` unchanged for intrinsics; unresolved plugin capabilities fail at resolution).
4. **No unrestricted arbitrary command execution.** The System Probe's subprocess operations are declared capabilities with typed argument contracts and per-capability argument schemas — there is no generic shell/tool passthrough capability, and none may be admitted under this ruling.
5. **Versioning.** Tool identity includes plugin version; version change = new tool identity (ADR-0151 D-3). Vocabulary evolution (intrinsics) and capability evolution (plugins) each require recorded authority or the canonical pipeline respectively.
6. **Freeze path.** Any implementation touching frozen symbols (`capability_for_tool_id`, governance/binding families) is a freeze event under the established refreeze authority path (pause #3 discipline) — a condition, not a blocker.
7. **MCP forward-compatibility.** The participation model is defined at the capability level, not the transport level; WS-8 MCP integration consumes the same resolution/governance path with a transport adapter — no vocabulary bypass.

**Mandatory constraints honoured:** manifests grant no execution authority; declaration ≠ admission; tool identity unambiguous; existing governance enforcement authoritative; unknown tools fail explicitly; no unrestricted command execution; no parallel plugin architecture. **Outcome:** a canonical tool-capability participation model suitable for System Probe and later MCP integration.

---

## 11. D11 — Python Entry-Point Declaration Ruling

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-PLUGIN-ENTRYPOINT-DECLARATION-01` — prepared for ratification.

### 11.1 Established facts (evidence)

| Fact | Evidence |
|---|---|
| Two admission tiers over six canonical groups exist and are code-complete | Extension tier `RegistryExtensionLoader` (`admission.py:394+`; groups `chorus.providers/.memory/.safety/.pipes/.scenas`, prefix default `"chorus"`, `:534–541`); category tier `RegistryCategoryLoader` (`chorus.registry_providers`; `~:870–960`); shared seam `AdmissionIngestionBoundary` (security-gate → admission-gate → construct → attach → validate → record, `:152+`) |
| Zero installed population; repo declares zero entry points | `pyproject.toml:22–31` (`[project.scripts]` only, no `[project.entry-points…]`); `chorus_runtime.egg-info/entry_points.txt` (9 console scripts, zero `chorus.*` groups); ECOS-D:1 U-C1-2 installed population zero, PG-8 "No packaging recipe" |
| The surface is real-wired-tested against an actual installed distribution posture | `tests/unit/test_ecosd_plugin_substrate_real_wired.py` (real-dist-info admission refusal codified `:146–151`) |
| Manifest admission is transactional and fail-closed | `plugin_admission.py:323–365` (`admit_plugin`: admissibility → identity realisation → registration derivation → coherent-set construction → transactional commit; `AtomicAdmissionError`, no partial state) |
| No manifest-from-YAML loader exists (recorded DX gap) | `tests/ecos_hello/plugins/hello_world/plugin.yaml:2–6` (consumer hand-constructs `PluginManifest`) |
| Precedence rule | Static registrations take precedence over discovered adapters of the same name (ECOS-D:1; `admission.py:686–691`) |
| Namespace families are closed | `NAMESPACE_FAMILIES = {stdlib, plugins, workspace, scena}` (`plugin_manifest_contract.py:46`) |

### 11.2 Proposed determination (ratifiable)

**System Probe is declared, discovered and loaded exclusively through the existing canonical entry-point architecture: a separate installable distribution (`chorais-probe`) declaring an entry point in the existing canonical group `chorus.providers`, with a namespace-valid manifest admitted through the canonical pipeline. No bespoke loader exists.**

1. **Entry-point group:** existing canonical group `chorus.providers` (extension tier) — no new group, no new prefix.
2. **Distribution packaging:** distribution `chorais-probe` (audit D9 identity), plugin `probe` version `0.1.0`; packaged as its own installable distribution (in-repo subpackage with its own packaging metadata is acceptable; the ruling requires a real distribution boundary so that D9's distribution-metadata cross-validation has a source).
3. **Plugin namespace:** `plugins` (within `NAMESPACE_FAMILIES`); manifest declares `name`, `version`, `namespace` (all mandatory, `plugin_manifest_contract.py:73–96`).
4. **Manifest discovery:** a minimal canonical manifest loader (YAML → `PluginManifest` with full admissibility validation) is authorised as part of WS-1 implementation, closing the recorded ECOS-HELLO DX gap; the loader performs no execution authority — it is a parsing surface feeding the existing `admit_plugin` sequence.
5. **Registration and admission:** entry-point load → D9 version gates → security gate → admission gate → construct/attach (existing `RegistryExtensionLoader` sequence, unchanged); manifest admission via `admit_plugin` transactional commit. Precedence rule respected (static > discovered).
6. **Installation and test isolation:** the probe distribution is installed explicitly (editable or wheel) in development/test environments only; never bundled implicitly with the core distribution; CI uses isolated environments. No implicit activation: admission registers; execution requires an authorised invocation.
7. **Uninstallation and removal:** standard distribution uninstall; registry objects derived from a removed distribution become stale references that fail loudly at use time (ADR-0151 D-4 semantics — no dangling aliases).
8. **Provenance:** `PluginOrigin` required fields (`distribution, plugin_identity, plugin_name, plugin_version, namespace`, `plugin_admission.py:114–124`) populate from the declared sources; identity-contract hash commits at registration.

**Mandatory constraints honoured:** existing canonical entry-point groups consumed; no bespoke System Probe loader; no direct runtime import as a substitute for plugin execution (the subprocess boundary is itself the anti-bypass instrument — SP-01); no registry-admission bypass; no hidden registration; no implicit activation. **Outcome:** an approved declaration/discovery approach implementable under the subsequent WS-1 commission.

---

## 12. Contradictions Record (per Governance Core §5)

| # | Conflict | Sources | Resolution status |
|---|---|---|---|
| NC-1 | ADR-0151 Context describes a default version `1.0`; HEAD code is fully fail-closed (default removed under A3-A) | `docs/adr/ADR-0151-registry-identity-model.md:78–79` vs `chorais/core_identity.py:92–129` + `admission.py:901–916` + `AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01` §5 | **Unresolved (documentation-vs-code divergence).** Code is authoritative; ADR erratum note proposed in D9 §9.2(7). Requires Authority approval (protected area). No ruling impact — D9 codifies the code posture |
| NC-2 | The commission describes a "permanently closed tool identifier list"; evidence shows the list is established in implementation only, with **no ratifying record** | Commission §9 G-2 vs `provider_binding_v1.py:9–25` + absence of any ADR/authority record | **Resolved for this commission (premise corrected, posture strengthened):** D10 is the first ratification of tool-vocabulary governance, not an amendment of existing authority. The fail-closed accessor is unchanged. Confidence: HIGH |
| NC-3 | Pause #6 (certified-surface gate) may plausibly cover System Probe provider-backed execution; no record determines this | ECOS-C DECOR L71 vs probe design (audit §11) | **Unresolved (applicability ambiguity).** Conservative resolution prepared: narrow bounded authority event per AD-ECOS-D-5-CS-01 pattern, carried as condition C-2 (D14). Requires the Authority's determination in the WS-1 commission |
| NC-4 (carried) | `.fugue/state/ecos/active-tranche.md` "WS-S ACTIVE" vs ratified routing WS-S→ECOS-F:18; registry INDEX row also stale | Audit §8 C-6 (confirmed current 2026-12-12) | **Unresolved (state-vs-act divergence).** Ratified acts take precedence; requires recorded R-4 registry refresh. **No WS-1 impact** (WS-1 does not depend on WS-S) |
| NC-5 (carried) | ConsensusEngine docstring claims no logic vs fully implemented veto/consensus body | Audit §8 C-4 | **Unresolved (stale docstring).** M-1 corrective item; no behaviour impact |
| NC-6 (carried) | 61 red batch/integration tests vs unit suite 9687 green; root cause stdlib version-normalisation mismatch, fail-closed per ADR-0151 | Audit §8 C-7 | **Diagnosed, disposition pending.** M-1 maintenance; D9 §9.2(4) fixes the resolution *rule* (exact-match, no normalisation); the carrier/declaration alignment is separate maintenance authority |

---

## 13. D12 — Consolidated Authority Decision Register

| # | Instrument (prepared herein) | Decision required from Authority | Evidence | Unresolved matters |
|---|---|---|---|---|
| 1 | D1 Audit acceptance disposition (`…SEMANTIC-AUDIT-DISPOSITION-01`) | Accept the semantic audit as sufficient planning evidence (§1.1 qualifications) | Audit package; §1.2 A-1..A-7 | Confidence deductions carried (§1.3(3)) |
| 2 | D2 Realisation evidence model (R1–R5) | Adopt the model for the MVP programme (scope-limited) | §2 | None |
| 3 | D3 G-14 ratification (`…EXECUTION-ARCHITECTURE-RATIFICATION-01`) | Ratify Option A′ + D and principles C-1..C-8; machinery dispositions; O-R10 boundary | Audit §6–§7; §3 herein | Dual-expansion-engine consolidation deferred (separate disposition) |
| 4 | D4 EBC-1 ratification | Adopt EBC-1A..I with the §4.2 progressive map | Audit §10 | Reserved-tier items tracked in the conformance table |
| 5 | D5/D6 Standing-pause disposition | Confirm: RETAIN all thirteen; no lifts; adopt the three WS-1 conditions (no persona/cluster dispatch; certified-surface determination for probe; freeze-path discipline) | §5–§6 | NC-3 (pause #6 applicability to probe) needs the Authority's determination |
| 6 | D7/D8 R-17-6 disposition (`…R17-6-CONCERN-DISPOSITION-01`) | Confirm the sixteen-concern ledger; require its carriage into the WS-1 opening package | §7–§8 | None gating WS-1 |
| 7 | D9 Version-carrier ruling (`…PLUGIN-VERSION-CARRIER-01`) | Ratify the declared-version + distribution-cross-validation determination | §9; ADR-0151; admission code | ADR-0151 erratum approval (NC-1); M-1 carrier alignment |
| 8 | D10 Tool-vocabulary ruling (`…TOOL-CAPABILITY-VOCABULARY-01`) | Ratify the registry-mediated capability participation model | §10; provider_binding_v1; capability pipeline | Freeze events for frozen symbols |
| 9 | D11 Entry-point declaration ruling (`…PLUGIN-ENTRYPOINT-DECLARATION-01`) | Ratify the canonical-group distribution declaration approach (incl. minimal canonical manifest loader) | §11; admission machinery; ECOS-HELLO records | Manifest-loader implementation is WS-1 scope |
| 10 | WS-1 implementation commission | Issue under R-17-4 (serial commissioning), carrying: this package's ratifications, the R-17-6 ledger, the pause dispositions + conditions, the three rulings, M-1 disposition | D14 | Separate Authority act — not prepared in detail here beyond boundary conditions |

**Authority acts explicitly NOT performed by this package:** no pause lift; no concern closure/reassignment; no ADR amendment; no programme/tranche opening; no implementation authorisation; no System Probe construction.

---

## 14. D13/D14 — WS-1 Implementation Readiness Determination

### 14.1 Readiness questions (commission §10.1, answered)

| Question | Answer |
|---|---|
| Semantic audit accepted? | Prepared for acceptance (D1) — Authority act pending |
| G-14 Option A′ + D ratified? | Prepared for ratification (D3) — Authority act pending |
| EBC-1 adopted with clear applicability? | Prepared with three-tier applicability map (D4) — Authority act pending |
| All standing pauses individually assessed? | Yes — all thirteen, from authoritative records (D5) |
| Any pause lifts required for WS-1? | **No** (D6); three binding conditions adopted instead |
| All R-17-6 concerns dispositioned or preserved? | Yes — all sixteen individually reconciled (D7/D8); none gates WS-1 |
| Plugin version-carrier resolved? | Determination prepared, evidence-backed, fail-closed (D9) |
| Tool-vocabulary resolved? | Determination prepared — first ratification of vocabulary governance (D10) |
| Entry-point declaration resolved? | Determination prepared — canonical groups only (D11) |
| Any architecture conflicts unresolved? | None blocking WS-1. NC-1 (ADR erratum), NC-3 (certified-surface determination), NC-4..6 (carried items) recorded with owners and paths |
| Can System Probe be implemented without bypassing governance? | Yes — D9/D10/D11 all route through canonical admission/registry/governance; no parallel mechanism proposed anywhere in this package |
| What precise implementation authority remains to be granted? | (i) Ratification of instruments 1–9 (D12); (ii) the WS-1 implementation commission under R-17-4 carrying the D12 conditions; (iii) the narrow certified-surface determination (C-2); (iv) M-1 maintenance authority (61-test disposition + ConsensusEngine docstring) — separable, not blocking probe work |

### 14.2 Determination

**READY WITH CONDITIONS.**

The implementation commission can be prepared immediately; no further architectural investigation is required. The following conditions must be satisfied before or at execution:

- **C-1 (Ratification):** instruments D1/D3/D4/D6/D8/D9/D10/D11 are ratified by the Authority. Until ratified, they carry no authority.
- **C-2 (Certified-surface determination):** a narrow, bounded certified-surface authority determination for the System Probe execution surface (pattern: AD-ECOS-D-5-CS-01), included in or attached to the WS-1 commission (resolves NC-3).
- **C-3 (Freeze path):** any modification of XM8-pinned files or API-frozen symbols follows the established freeze/re-freeze authority path; pins break loudly and are never silently corrected (pause #3).
- **C-4 (Scope fence):** WS-1 implements no persona/cluster stage-kind dispatch, no cluster activation, no unfencing, no scheduler, no MCP transport build-out, no Lattice integration, no frontend work (pauses #1/#2; audit §12 exclusions).
- **C-5 (Conformance gates):** WS-1 completion requires the charter gate (no silent disappearance within scope), SP-01..06, SP-08..SP-12 green through the Chord pathway, SP-13/SP-14 *specified* (implementation WS-4), regression suite green (`tests/unit` 9687 unmodified), and the R-17-6 ledger consumed.
- **C-6 (Maintenance separation):** the 61-test population is diagnosed and dispositioned under M-1 (separate authority); it does not block probe work but must be dispositioned before WS-1 closes (audit §12 step 4).

### 14.3 Remaining implementation prerequisites (exact list)

1. Authority ratification acts (C-1) — decision register D12, rows 1–9.
2. The WS-1 implementation commission (R-17-4), carrying C-1..C-6 and the D7 ledger by reference.
3. The C-2 certified-surface determination.
4. M-1 maintenance authority (separable; C-6).

No other prerequisites were identified. In particular: no additional architectural assessment, no pause lift, no R-17-6 resolution, no grammar redesign, and no further evidence-gathering stand between this package and WS-1 commissioning.

---

## 15. Confidence Statement and Deductions

**Overall: 88/100 (HIGH).** Evidence basis: the accepted-grade audit package; three targeted investigations with verified locators (pauses, R-17-6 population, plugin admission); governance core v1.7 discipline. Deductions:

- −6: the certified-surface applicability question (NC-3) is an evidence ambiguity resolved conservatively, not by determination.
- −3: three plugin-machinery locators are section-relative (grep coordinates) rather than re-pinned exact lines (`admission.py` category-tier group string; noted by the investigation).
- −3: R-17-6 status items depend on tranche-session records whose authoritative weight (T17 still formally ACTIVE pending final closure act) means statuses could shift with a future closure act; ledger entries cite the current recorded state.

**Search trail (summary):** audit package (full read); `.fugue/state/ecos/*` (pause/continuity surfaces); `.fugue/history/HITL-3/*` (Batch-M/O/P pause origins); `.fugue/history/ECOS-ecosystem-expansion/*` (ECOS-A..E, ECOS-F D-4 enumeration, ECOS-HELLO, F:16/F:17 records, ADDENDUM-01); `.fugue/history/governance/AD-ECOS-D-5-CS-01*`; `.fugue/future/fcqr/*` (XM8 refreeze); `docs/adr/` (ADR-0151, ADR-0101..0106 corpus); `chorais/execution/{admission,plugin_manifest_contract,plugin_admission,admission_stage,capability_contract,capability_matching}.py`; `chorais/registry/{base_registry}.py`, `chorais/core_identity.py`; `chorais/runtime/{provider_binding_v1,tool_governance,tool_invoker}.py`; `api_freeze_manifest.json`; `pyproject.toml`; `tests/ecos_hello/*`; `tests/unit/test_ecosd_plugin_substrate_real_wired.py`. Full per-stream trails in the three investigation reports (session 7aa964b8 pauses; 78c0b4a2 concerns; 9c062f82 plugin evidence).

**Read-only verification (AC-18 analogue):** no production code modified; no servers started; no credentials; the only write is this package, to Working State. Promotion into programme records occurs upon the Authority's acceptance disposition.

---

*End of package. Every instrument herein is prepared for ratification and confers no authority. The subsequent WS-1 implementation commission remains a separate Authority decision. No code changes are authorised by this document.*
