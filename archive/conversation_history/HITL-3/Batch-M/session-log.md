# HITL-3 Batch M: Grammar Unification & Cognition Engine Integration — Session Log

**Session:** HITL-3-BATCH-M-GRAMMAR-UNIFICATION-COGNITION-ENGINE-INTEGRATION
**Date of opening:** 2026-09-25
**Mode:** HITL-3 (Governance + Grammar + Cognition)
**Status:** 🟢 M.0 CLOSED (2026-09-25) · 🟢 M.1 CLOSED (2026-09-28, full suite 17,443/17,443, `tests/results/HITL-3/Batch-M/testsuite-M1.json`) · 🟢 M.2.0 CLOSED (ratified 2026-09-28, §14.4) · M.2.1 OPEN (authorised: P1, P3, P4, P5 scoped subset, P6, P7, R-A option (c); M-S9 now in force)

---

## 1. Tranche Identity & DECOR Anchor

| Field | Value |
|---|---|
| Tranche | Batch M |
| Formal name | **Batch M — Grammar Unification & Cognition Engine Integration** (M-R4) |
| Tech lead | fig (figurativelycthulhu) |
| Executor | Zed (GC) |
| Mode | HITL-3 (Governance + Grammar + Cognition) |
| Location | `conversation_history/HITL-3/Batch-M/` |
| Purpose | Unify all grammar surfaces into a single canonical grammar (EBNF ≡ ANTLR4); unify the IR pipeline; integrate the Cognition Engine into the unified grammar + IR pipeline; absorb cluster grammar; reconcile legacy Chord files; regenerate parser stack; green grammar contract tests |
| Anchor | **DECOR-X.9.1 (HITL-3 Successor Tranche Activation)** — Batch M activated by tech-lead opener, 2026-09-25 |
| Lineage | Second successor tranche following Batch K closure chain (K → L → M) |
| Predecessor batch | L (Domain Remediation & RC Stabilization) — **CLOSED 2026-09-24, 100% green** (`tests/results/HITL-3/Batch-L/testsuite-L6.json`) |
| Successor batches | TBD by tech lead at Batch M closure |

### Batch M Firsts

- **Batch M is the first tranche to reopen the grammar gate** since its closure
  at end of Batch K (K-R4). The gate is reopened **exclusively** for Batch M
  surfaces (M-R1).
- **Batch M is the first tranche to formally overturn a prior boundary ruling:**
  the Batch K Addendum 2 §7 ruling ("cluster grammar unification is
  ECOS-scoped") is overturned by M-R2, superseding Batch-L ruling L-R4.
- **Batch M is the first tranche to mandate Cognition Engine integration as a
  first-class tranche mandate** on the unified grammar + IR pipeline (M.3).
- **Batch M is governed by M-R3 (no duplication of IR or grammar entities):**
  all work extends/amends existing implementation; new entities only for
  M.0-identified gaps.

---

## 2. Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| **M-R1** | Grammar gate reopened (Batch M surfaces only) | The grammar gate (closed end of Batch K) is reopened **exclusively** for: Persona grammar (frozen baseline from Batch K), Execution grammar, Cognition grammar, Provider grammar, Cluster grammar, Envelope grammar, Registry grammar. **No other surfaces may mutate grammar.** |
| **M-R2** | Cluster grammar absorbed into Batch M | The Batch K Addendum 2 §7 ruling ("cluster grammar unification is ECOS-scoped") is **overturned**. Cluster grammar is now a Batch M surface and must be unified under the single canonical grammar. Supersedes L-R4. |
| **M-R3** | No duplication of IR or grammar entities | All grammar and IR work must be grounded in existing implementation: existing IR types are extended/amended, never duplicated; existing grammar surfaces are unified/refactored, never recreated. New IR or grammar entities may only be created when the M.0 analysis explicitly identifies a gap. |
| **M-R4** | Formal name | "Batch M — Grammar Unification & Cognition Engine Integration" |
| **M-R5** | Scope | Charter scope (§3, §6a): unified grammar model (EBNF ≡ ANTLR4), unified IR pipeline (Persona/Cluster/Cognition/Runtime/Provider/Effective/Provenance), Cognition Engine integration, legacy Chord reconciliation, fixtures/examples/documentation, grammar contract tests & closure. |
| **M-R6** | Closure criteria | §7. |
| **M-R7** | Documentation placement | All Batch M documentation placed in correct folders under `docs/` and `conversation_history/` and their subfolders (§9). |

### Inherited standing rules (carried forward, binding)

| # | Source | Content |
|---|---|---|
| M-S1 | Batch L §2 (user-run protocol, binding) | GC MUST NOT execute the full test suite. GC runs targeted/standalone validations directly; full-suite re-runs are requested from the user; outputs recorded under `tests/results/HITL-3/Batch-M/`. **Confirmed unchanged by C-Q7 ruling (2026-09-25).** |
| M-S2 | Batch L standing ratification (user, 2026-09-24) | Test modernization to new counterparts / new data fields / outdated hashes is approved, subject to equivalent-or-stronger expectations — never gutted assertions. |
| M-S3 | Inherited (impasse protocol) | Raise test + issue + code/contract location; retrofit > rewrite > remove (removals need evidence); never gut assertions. |
| M-S4 | Inherited (standing) | No commits without explicit user direction. |
| M-S5 | Batch H.5 precedent | Real-wired-test preference; deterministic stubs follow the `tests/mvp/scena/_snapshot_hub_stub.py` mixin precedent. |
| M-S6 | Batch L §2 (obligation) | **Clarification & conflict-surfacing obligation:** GC MUST pause and raise any clarification or contradiction before proceeding on an ambiguous or conflicting surface — with evidence, never silently resolved. |
| M-S7 | User directive (M.1 opening, 2026-09-25) | **Pause-and-ask on contradictions, spec-staleness included:** whenever GC finds additional contradictions or needed clarifications — explicitly including specs not modernised while other language constructs and the runtime have changed — GC must pause and ask for clarification rather than proceed or silently resolve. Applied concretely in M.1: the M.1A classification deliverable opens with a contradictions register (`docs/design/language/m1-drift-classification.md` §2) for tech-lead ruling before any grammar mutation. |

### Clarification & Conflict-Surfacing Obligation (restated)

Contracts and specs are valuable context, but the language and implementation
may have evolved since they were defined; conflicts must be surfaced with
evidence (file + line), not silently resolved. M.0 exists precisely to surface
grammar/IR/cognition conflicts before M.1 mutates any surface. **M-S7
(2026-09-25) extends this:** spec-staleness relative to evolved constructs and
runtime behaviour is itself a contradiction class that must be raised for
ruling — e.g. EBNF text never updated when a fixture pinned a different parse
(OverrideEntry colon), or spec-promised features the runtime never implemented
(interpolation).

---

## 3. Batch M Charter

Batch M is the tranche where Chorais becomes a single grammar system and where
the Cognition Engine is integrated into that unified grammar and IR pipeline.
This batch also absorbs cluster grammar, overturning the Batch K Addendum 2 §7
boundary ruling.

Batch M reopens the grammar gate for Batch M surfaces only (M-R1).

### Charter scope summary

1. **Unified Grammar Model (M.1):** reconcile EBNF ↔ ANTLR4 into a single
   canonical grammar; regenerate the parser stack; update grammar contract tests.
2. **Unified IR Pipeline (M.2):** unify PersonaIR, ClusterIR, CognitionIR,
   RuntimeIR, ProviderIR, EffectiveIR, ProvenanceIR; round-tripability across
   all surfaces.
3. **Cognition Engine Integration (M.3 — CLOSED 2026-09-29):** integration
   architecture ratified via ADR-0092; integration implementation migrated to
   M.4 (tech-lead re-scoping, charter delta approved).
4. **Delegation Boundary Design & Implementation (M.4):** design (decision
   package) and implement the authoritative Chorais ↔ Cognition delegation
   boundary per ADR-0092 — seam, request/response contracts, ownership
   transitions, governance/memory transport, replay/determinism treatment,
   arbitration integration.
5. **Legacy Chord Reconciliation (M.5):** all legacy Chord files parse under the
   unified grammar or are ratified-retired with justification.
6. **Documentation & Examples (M.6):** language-compliant Chord files in
   `tests/fixtures`; documented examples in `examples/`; end-user and developer
   documentation in `docs/user/`.
7. **Grammar Contract Tests & Closure (M.7):** green contract tests, no drift,
   no duplicate IR or grammar entities.

---

## 4. Batch M Deliverables (baseline décor)

| Tranche | Deliverables | Target paths |
|---|---|---|
| **M.0** | State-of-the-union: authoritative Cognition Engine map (all CEIT branches/changes, CEIT documents, top-layer integrations, mocked/stubbed/missing, partial, spec-only/design-only, deprecated/superseded artefacts; cognition CLI routing analysis — real vs mocked flows, integration points, stubbed logic); EBNF↔ANTLR4 drift report (inline grammar fixtures, keyword collisions e.g. `timeout`, precedence mismatches, envelope grammar fragments, post-Batch-H drift); IR surface map (overlaps, duplications, missing types, misaligned semantics, unification/refactor requirements); implementation-grounding register | `docs/design/cognition/state-of-the-union.md` |
| **M.1** | Single canonical grammar (EBNF ≡ ANTLR4); regenerated canonical parser, hydration parser, runtime envelope parser, cluster grammar parser; updated grammar contract tests | `spec/chord.ebnf`, `chord/grammar/Chord.g4`, `chord/parser/generated/`, hydration/envelope parser surfaces, grammar contract tests |
| **M.2** | Unified IR pipeline across the seven named surfaces; round-trip guarantees | `chord/ir/` (extend/amend per M-R3), round-trip tests |
| **M.3** | **CLOSED 2026-09-29 via ADR-0092** (architecture ratified; charter delta approved — integration implementation migrated to M.4) | `docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md` |
| **M.4** | Delegation boundary design package (`docs/design/cognition/delegation-boundary-design.md`) ratified; delegation seam implemented under the M.4 implementation-mode directive — **the seam MUST exist by M.4 closure** | `docs/design/cognition/delegation-boundary-design.md`, `cognition/`, `chorais/chorais/runtime/` seam surfaces |
| **M.5** | Legacy Chord reconciliation record: every legacy Chord file parses under the unified grammar or is ratified-retired with justification | session log record + fixture/example updates |
| **M.6** | Language-compliant Chord fixture files; documented examples; end-user + developer documentation | `tests/fixtures/`, `examples/`, `docs/user/` |
| **M.7** | Grammar contract test suite green; zero drift; zero duplicate IR/grammar entities; closure declaration | session log closure + `tests/results/HITL-3/Batch-M/` |

---

## 5. Batch M Dependency Chain

```mermaid
graph TD
    K[Batch K — Persona Grammar Hardening<br/>CLOSED · grammar gate shut] --> L[Batch L — Domain Remediation<br/>CLOSED 100% green · testsuite-L6]
    L --> M0[M.0 State-of-the-Union<br/>Cognition map · grammar drift · IR map]
    M0 --> M1[M.1 Unified Grammar<br/>EBNF ≡ ANTLR4 · parser stack regenerated]
    M1 --> M2[M.2 Unified IR Pipeline<br/>round-tripable surfaces]
    M2 --> M3[M.3 Cognition Engine Integration<br/>CLOSED — ADR-0092]
    M2 --> M5[M.5 Legacy Chord Reconciliation]
    M3 --> M4[M.4 Delegation Boundary<br/>design → implementation]
    M4 --> M6[M.6 Fixtures · Examples · Documentation]
    M5 --> M6
    M6 --> M7[M.7 Contract Tests & Closure]
```

| Dependency | Nature |
|---|---|
| Batch K persona grammar (frozen baseline) | Frozen except reconciliation-required mutation (C-Q3 RULED 2026-09-25): no new constructs, no structural redesigns, no additive features |
| Batch K Addendum 2 §7 ruling | **Overturned by M-R2** — cluster grammar is Batch M-scoped |
| Batch-L ruling L-R4 | **Superseded by M-R2** |
| Batch-L closure suite (`testsuite-L6.json`: 17435 passed / 0 failed / 0 timed out) | Entry baseline — Batch M must not regress it |
| L-Q9(c) ingestion goldens (ratified under frozen grammar) | Re-record only when parsing behaviour changes (C-Q3 RULED) |
| Parked rider x8133 (replay_engine canonicalization determinism) | RULED (C-Q4): resolved opportunistically during Batch M; disposition recorded at closure; must not carry into Batch N |
| Internal chain | M.0 → M.1 → M.2 → M.3 (CLOSED, ADR-0092) → M.4 → M.5/M.6 → M.7; each phase gated on predecessor completion + tech-lead approval |

**Gating rule:** M.0 is mandatory-first and a governed requirement. No grammar
or IR mutation occurs before M.0 is complete and approved.

---

## 6. Batch M Tranche Structure

| Phase | Content | Status |
|---|---|---|
| **M.0** | Cognition Engine & grammar state-of-the-union (MANDATORY FIRST STEP): (1) CE artefact enumeration & classification — CEIT branches/changes/docs, top-layer integrations, mocked/stubbed/missing, partial, spec-only/design-only, deprecated/superseded, cognition CLI command routing (real vs mocked flows, integration points, stubbed logic); (2) grammar drift analysis EBNF↔ANTLR4 + inline fixtures + keyword collisions (e.g. `timeout`) + precedence mismatches + envelope fragments + post-Batch-H drift; (3) IR surface analysis across the seven named surfaces — overlaps, duplications, missing types, misaligned semantics, unification/refactor needs; (4) implementation grounding — all Batch M work grounded in existing code/grammar/IR/envelopes/registries/runtime | ✅ CLOSED 2026-09-25 — rulings C-Q1→C-Q7 received; state-of-the-union complete; M.1 authorised |
| M.1 | Unified grammar model: reconcile EBNF ↔ ANTLR4; regenerate canonical parser, hydration parser, runtime envelope parser, cluster grammar parser; produce single canonical grammar; update grammar contract tests | ✅ CLOSED 2026-09-28 — full suite 17,443/17,443 (testsuite-M1.json) |
| M.2 | Unified IR pipeline: unify PersonaIR, ClusterIR, CognitionIR, RuntimeIR, ProviderIR, EffectiveIR, ProvenanceIR; round-tripability across all surfaces | ✅ CLOSED 2026-09-28 — full suite 17,443/17,443 (testsuite-M2.json); x8133 determinism-hygiene fix applied |
| M.3 | Cognition Engine integration: unified grammar, unified IR, provider registry, cognition routing, model bindings, envelope surfaces, deterministic replay substrate | ✅ CLOSED 2026-09-29 via ADR-0092 (charter delta approved — integration implementation migrated to M.4) |
| M.4 | Delegation boundary design and implementation: design the authoritative Chorais ↔ Cognition delegation seam per ADR-0092 (request/response contracts, ownership transitions, governance/memory transport, replay/determinism treatment, arbitration integration); implement the seam under the implementation-mode directive | 🟡 OPEN — DESIGN MODE (M-S7 active; implementation mode awaits tech-lead directive) |
| M.5 | Legacy Chord reconciliation: parse under unified grammar or ratified-retire with justification | pending |
| M.6 | Documentation & examples: language-compliant Chord files in `tests/fixtures`; documented examples in `examples/`; end-user + developer documentation in `docs/user/` | pending |
| M.7 | Grammar contract tests & closure | pending |

Phase semantics: analysis first (M.0 is a governed requirement, not a formality);
grammar reconciliation before IR unification; cognition integration on top of
the unified pipeline; legacy reconciliation and documentation after surfaces
stabilize; closure only on full contract-test green.

---

## 6a. Batch M Scope Declaration (M-R5)

**In scope (MUST):**

- The seven reopened grammar surfaces (M-R1): Persona, Execution, Cognition,
  Provider, Cluster, Envelope, Registry.
- Unification of the listed IR surfaces via extension/amendment of existing
  types; new types only for M.0-identified gaps (M-R3).
- Cognition Engine integration architecture across the M.3 surfaces
  (CLOSED 2026-09-29 via ADR-0092; integration implementation migrated to M.4).
- Delegation boundary design and implementation (M.4) per ADR-0092; legacy
  Chord reconciliation (M.5); fixtures/examples/docs generation (M.6).
- Grammar contract test updates (M.1, M.7).

**Out of scope (MUST NOT):**

- Mutating grammar on any surface not listed in M-R1.
- Duplicating IR or grammar entities (M-R3). No greenfield IR/grammar except
  for M.0-identified gaps.
- Regression of the Batch-L closure baseline (`testsuite-L6.json`) without
  explicit ratification.
- Superseded rulings are closed: L-R4 (cluster grammar ECOS boundary) and
  Batch K Addendum 2 §7 are overturned and must not be applied.
- Persona grammar new constructs, structural redesigns, or additive grammar
  features (C-Q3: allowed mutations are drift fixes, precedence/keyword
  alignment, golden re-records on parsing-behaviour change only).
- SDK bindings or multi-language artifact generation under M.5 (C-Q5:
  "language compliant" means Chord-language compliant only; SDK compliance
  belongs to ECOS).

---

## 7. Batch M Closure Criteria (M-R6)

Batch M closes when **all** of the following hold:

1. **EBNF ≡ ANTLR4** — canonical EBNF and ANTLR4 grammar reconciled and equivalent.
2. **Unified grammar is stable** — single canonical grammar for all Batch M surfaces.
3. **Unified parser stack is regenerated** — canonical, hydration, runtime
   envelope, and cluster grammar parsers all regenerated from the canonical grammar.
4. **Unified IR pipeline is stable** — the seven IR surfaces unified;
   round-tripability holds across all surfaces.
5. **Cognition Engine surfaces round-trip** — delegation-boundary architecture
   and design ratified: ADR-0092 ratified (M.3 CLOSED 2026-09-29); delegation
   boundary design package ratified (M.4 design mode). **AMENDED (tech-lead
   ruling 1, M.4.0):** the original criterion "cognition integration complete"
   is amended — integration implementation moves forward into M.4
   implementation mode and successor phases; ADR-0092 satisfies the
   architectural precondition for integration; Batch M closure no longer
   depends on implementation of the delegation bridge (M.4's own closure
   requires the seam to exist per its implementation-mode directive).
6. **Grammar contract tests are green.**
7. **No drift remains** — no unresolved EBNF↔ANTLR4, fixture, or keyword drift.
8. **No duplicate IR or grammar entities exist** (M-R3 fully honoured).
9. **Batch M session log contains all rulings and evidence.**

Ruling-dependent closure obligations: x8133 disposition recorded at closure
(C-Q4 — resolved opportunistically, not carried into Batch N); round-trip
contract definition finalized only with tech-lead sign-off (C-Q6), noting its
determinism impact on Batch O.

---

## 8. Implementation Grounding Register (M.0-verified, 2026-09-25)

Baseline facts established at activation, **updated per M.0.D** with verified findings
from the state-of-the-union analysis (`docs/design/cognition/state-of-the-union.md` —
this register is the M.1→M.6 ground truth).
The `.wt-prek/` pre-commit worktree copy exists but is **not authoritative**.

### 8.1 Grammar surfaces & tooling (M.0-verified)

| Artefact | Path | M.0-verified notes |
|---|---|---|
| Canonical EBNF | `spec/chord.ebnf` | 736 lines, 219 rules, 61 ReservedKeyword. **Correction (R-5): no `Cluster ::= "{" { "requires" StringLiteral } "}"` rule exists** — the live fragment is `PersonaCapabilitiesBody` (ebnf:302-303 ≡ g4:284-286, EBNF ≡ G4 exactly) |
| ANTLR4 grammar | `chord/grammar/Chord.g4` | 1,208 lines: 194 parser + 123 lexer rules; `spec_sha256: 794f8265…` embedded (g4:4) matches current EBNF hash and `ast_model_v2.json` `spec_sha256`; byte-identical to the static generator's inline `grammar_text` |
| Generated parser | `chord/parser/generated/` — `ChordLexer.py`, `ChordParser.py`, `ChordVisitor.py`, `Chord.tokens`/`.interp`, `ast_model_v2.py` | ANTLR-generated; production behavior (parser/ast.py:16-17) |
| AST layers | `chord/parser/ast.py`, `chord/parser/generated/ast_model_v2.py` | Hand-written + generated AST; interpolation post-parsed at AST-builder level |
| Grammar tooling | `scripts/generate_chord_g4_from_spec.py` (**authoritative static emitter**; inline `grammar_text` = G4 body of truth), `scripts/reconcile_grammar.py` (gate; keyword-only; `--check` **PASS**), `scripts/rebuild_chord_parser.sh` (backup→gate→regen→ANTLR→sanity), `scripts/generate_ast_model_from_spec.py` (AST-model artefacts) | M.1 must use/extend these, not replace them (M-R3) |
| Dead emitters ⚠️ | `scripts/ebnf_to_g4.py`, `scripts/generate_chord_g4_from_spec_dynamic.py`, `scripts/generate_chord_g4_from_spec.py.backup` | Live clobber hazards — would regenerate a materially different G4; retire/guard in M.1 step 2 |
| Makefile | `Makefile` | No antlr/parser targets; regeneration is script-driven |
| Drift state | `state-of-the-union.md` §3 | 101 drift rows: benign 78 / breaking 19 (4 exercised) / structural 3 / semantic 1; identityField = single frozen-persona divergence; zero post-K/L drift; zero NATOS grammar surface (R-4) |

### 8.2 IR surfaces (M.0-verified, live tree)

| Surface | Location | M.0-verified status |
|---|---|---|
| `PersonaIR` | `chord/ir/types.py:443-466` | authoritative authored grammar IR (Batch K seven-surface contract; no `uses` field) |
| `ClusterIR` / `AssemblyIR` / `ScenaIR` / `ScenaEffectiveIR` / `ChordFileIR` + full Effective family | `chord/ir/types.py` (78 classes, L1-1101) | exist; full map: `state-of-the-union.md` §4.2.1 |
| ⚠️ Duplicate `PersonaIR` | `chord/pipeline_v2/assembly_lowering.py:31-53` | **distinct-semantics-same-name** (H.1 metadata record; shared field: `name` only) — M.2 R1 rename, do not merge (M-R3) |
| ⚠️ Duplicate `AssemblyIR` | `chord/pipeline_v2/assembly_lowering.py:84-102` | same verdict (5-field lowering container) — M.2 R1 |
| V2 shadow family | `chord/pipeline_v2/types.py` (19 dataclasses) | projection family with fidelity loss (drops `dsl_name`, `seq`, `logical_tick`, G.2/G.3/J.x) + intra-file Effective≡base copies — M.2 R2 |
| Effective IR family | `chord/ir/types.py:487-963`; `chord/ir/effective_builder.py` | 20 Effective surfaces; prefix/suffix naming split (M.2 R4) |
| Provider IR | `ProviderConfigIR`/`ProviderConfigEffectiveIR` + `ProviderRef` + `ProviderRegistryRecordV1`/`ProviderBindingEnvelopeV1`/`ProviderBindingResultV1` + `ProviderResponse` + `ProviderRegistry` ×3 | provider semantics distributed across ≥7 stage-coherent surfaces; **C-Q1 verdict: MAP-AND-EXTEND (no ProviderIR)** |
| Provenance | `ValueIR.provenance` field + `PROVENANCE_*` constants + helpers (types.py:69-212); runtime `ProvenanceBundle` chains (`runtime/provenance_chain.py`), `CertificationProvenanceChain` | **no `ProvenanceIR` type exists**; two distinct domains (value-tag vs audit-chain) — **MAP-AND-EXTEND** |
| Runtime IR | `CanonicalScena` family (semantic normal form) + `PredicateIR`/`ExecutablePlan` + `RuntimeScena` family + `RuntimeLoopV2Request/Result` + `ExecutionPlan` | **no `RuntimeIR` type exists**; 9 stage representations, 3 predicate vocabularies — **MAP-AND-EXTEND** |
| Cognition IR | `PersonaIR.cognition`/`ClusterIR.cognition` (`dict[str, ValueIR]`, types.py:455/473) → `PersonaEffectiveIR.fields` → `PersonaModel`/`ClusterModel` (engine/contracts.py) via `cognition/registry/chord_adapter.py` | **no `CognitionIR` type exists**; typing seam at engine boundary — **MAP-AND-EXTEND** |
| Additional name collisions | `NatosEnvelopeType` ×2, `GovernanceContext` ×2, `ExecutionContext` ×2, `CanonicalError` ×2, `GovernanceValidationError` ×2, `RuntimeTransition` ≡ `TransitionIR` | M.2 R3/R5/R7/R8 |
| IR totals | ~215 named surfaces across 6 domains (`chord/ir` 78, `pipeline_v2` 25, `natos` 12, `runtime` ~55, `scena` ~40, cognition 16) | full register: `state-of-the-union.md` §4 |

### 8.3 Cognition Engine (M.0-verified)

| Artefact | Path | M.0-verified notes |
|---|---|---|
| Cognition package | `cognition/` — **43 subpackages** + `execution_integration.py` (**count correction E2**: directive said 44) | Classification (Template E): **real 37 · partial 3** (`adapter`, `invocation`, `engine`) **· stubbed 1** (`normalisation`); full map: `state-of-the-union.md` §2.5 |
| Architectural status | — | **Orphaned from chorais runtime**: zero imports from `runtime/`, `ensemble/`, ECOS/Persona surfaces; only 5 `cognition` import sites repo-wide, all CLI/helper-tier; live persona/runtime stack (CIET-2.10 locks) never routes through cognition |
| Integration entry | `cognition/execution_integration.py` — real 5-stage heuristic pipeline + 6 handlers + `get_cognition_registry()` | **unwired**: only importer `chorais/cli/cognition_commands.py:17` is itself dead code |
| Cognition CLI command | `chorais/cli/cognition_commands.py` — `cognition run\|explain\|inspect` via NATOS v2 | **real code, dead route, missing flag wiring** (`setup_*`/`execute_cognition_command` never imported; subparsers add only `file`, envelope args unwired — latent AttributeError); `run` reuses the trace handler |
| Mocked surface | `chorais/cli/cognition_integration.py` | all 5 handlers mocked (placeholder run, fake trace, hardcoded registry, replay always hash-match); dead route; uses NATOS **v1** types |
| Wired cognition CLIs | `python -m cognition.cli` (engine run — real), `python -m cognition.ui`, `python -m cognition.simulation` | real flows; engine CLI emits no NATOS envelope (plain prints); no console script in `pyproject.toml:22-27`; `chorais/cli/main.py` has 0 cognition references |
| Engine dual reality | `cognition/engine/__init__.py` (stub contract: 34 NotImplementedError sites, duplicated models/subsystems) vs `engine/runtime.py:36` facade + `engine/orchestrator.py:35-417` (12 stages, real) + 10 real subsystem engines | biggest fragmentation — M.2 reconciliation (pick one CognitionEngineRuntime) |
| CEIT-1.x chain | renderer→router→adapter→invocation→**normalisation→**crc/wrapper/validator | **broken mid-chain**: normalisation returns `{}` (`normalisation/provider_normaliser.py:231`); adapter/invocation delegate to injected callables; no stage reaches a provider |
| Envelope surfaces used by cognition | EE-1.0 (`execution-envelope-contract.md`), ECE 1.0 (`e2e_envelope/`), RDE 1.0 (`replay/replay_envelope.py`), PWIV 1.0 (`pipeline_invariants/`) | coexist with NATOS v1+v2 — envelope zoo; integration layers use different NATOS versions — M.3 dependency |
| Design contracts | `docs/design/cognition/` — 21 artefacts cross-checked | `ledger.json` active (32 tranches, stops at 2.6); `intake.md`/`verify.md` placeholders; ELEC header "DESIGN" stale; verdicts: `state-of-the-union.md` §2.2.3 |
| Related docs | `docs/design/chorais/cognition-engine-{api,folder-structure,integration,mvp-plan,persona-cognition-engine}.md` | all five self-report "CCE is not yet implemented" — stale (R-3) |
| Cognition tests | `tests/cognition/` — 130 files | unit-shaped: no e2e `CognitionEngineRuntime.execute` test; dead CLI routes have zero tests; `test_provider_normaliser.py` certifies a stub; `test_e2e_pipeline.py` self-declares non-enforcement |

### 8.4 Envelope / runtime surfaces (M.0-verified)

| Artefact | Path | M.0-verified notes |
|---|---|---|
| NATOS v1 | `chorais/natos/natos_envelope.py` | 8 envelope kinds; `NatosEnvelopeType` ~40 members; fragments `"provenance"/"governance"/"safety"/"ingress"/"cluster"` (untyped data) |
| NATOS v2 | `chorais/natos/natos_envelope_v2.py` | **duplicate `NatosEnvelopeType` name with divergent member set** (M.2 R3); `metadata.deterministic` hardcoded `True` (`:196`); `get_natos_envelope_v2` factory + canonical hash real |
| Envelope grammar | — | **no grammar artefact exists** — envelope shape enforced by dataclasses/enums/JSON, no lexer/parser; M-R1 "Envelope grammar" would be new-surface creation (R-4, M-R3 gate) |
| Envelope classification | — | natos envelopes = **transport containers, not IR surfaces** (state-of-the-union §4.2.3) |
| Runtime hydration | `chorais/runtime/hydration.py` | `RuntimeTransition` ≡ `TransitionIR` field-identical re-declaration (M.2 R7); RuntimeHydrationLayer = third provenance enforcement exit |
| Runtime loop / replay | `chorais/runtime/runtime_loop_v2.py` + `ReplayValidationPipeline` | deterministic replay substrate (M.3); results carry envelope-as-dict fields |
| Provider binding | `chorais/runtime/provider_binding_v1.py` | capability-binding authority — C-Q1 amend-target (M.2 R9) |
| Runtime trace schema | `chorais/runtime/runtime_trace_schema.json` | canonical per Batch L (L-R5); 39 event kinds, 9 sources |
| Cognition envelopes | EE-1.0 + ECE-1.0 + RDE-1.0 + PWIV-1.0 (in `cognition/`) | orphaned additional envelope grammars — M.3 unification target |
| Execution envelope (scena) | `chorais/scena/execution_envelope.py` (X.8) + `runtime/envelope.py` | distinct envelope layers — O9 overlap register |

### 8.5 Baseline & test surfaces (M.0-verified)

| Item | Value |
|---|---|
| Authoritative baseline | `tests/results/HITL-3/Batch-L/testsuite-L6.json` — 1191 files · 17435 executed · **17435 passed · 0 failed · 0 timed out** · 17 skipped · 100.0% pass |
| Parked rider | **x8133** (replay_engine_x8133 canonicalization determinism, contention-order sensitivity) — RULED (C-Q4): resolved opportunistically during Batch M; disposition recorded at closure |
| Skips | 17, stable across L0→L6, pre-existing, untriaged by design |
| Round-trip surfaces | `tests/test_roundtrip_g2b.py` (scenas only; 10 chorus fixtures), `tests/test_roundtrip_validation_g26.py` (full corpus, incl. entry_stage/implicit_entry/block_presence/source_order) — **L-Q1 residual RESOLVED at L6 baseline** (suite-validated); latent assembly-raising gap remains (assemblies absent from raised output; g26 compares scenas only) |
| Golden surfaces | `tests/test_golden_ingestion.py` (7 fixtures; `invocations` golden bakes in `SCENA_METADATA_SCHEMA_NOT_FOUND` errors — re-check if M.1 touches metadata grammar); **`tests/test_golden_runtime.py` EXISTS** (errata E1 — draft-C glob false-negative refuted; coverage role U5); runtime goldens in `tests/replay_golden/` + `tests/verification/test_providers_golden.py`; L-Q9(c) canonical hash `b2aec57a…` pinned |
| Cognition tests | `tests/cognition/` — 130 unit-shaped files; no e2e `CognitionEngineRuntime.execute` test; dead routes untested |
| Grammar contract tests | to be inventoried/updated in M.1/M.6 (candidates: `tests/unit/test_ast.py`, `tests/test_g5_timeout_semantics.py`, `tests/chord/syntax/test_parser_diagnostics_xm2.py`, `tests/test_golden_ingestion.py`, `tests/test_golden_runtime.py`, `tests/test_roundtrip_*.py`) |
| Batch-M suite outputs | `tests/results/HITL-3/Batch-M/` (M-S1) |

### 8.6 Discovered vectors (M.0 summary register)

| Vector class | Count | Detail (state-of-the-union.md ref) |
|---|---|---|
| Grammar drift vectors | 101 rows (23 non-benign) | §3.3-§3.8: 16-word mapKey exclusion (Table B); 41 G4-only reserved words (Table C); colon-policy inversion; identityField (frozen surface, R-1); dead interpolation rules; heredoc tag shape; G4-wider GraphEdge/providers; tooling clobber hazards |
| IR duplication vectors | 2 ruled pairs + 6 same-name collisions + V2 family | §4.3: `PersonaIR`, `AssemblyIR` (distinct-semantics-same-name); `NatosEnvelopeType`, `GovernanceContext`, `ExecutionContext`, `CanonicalError`, `GovernanceValidationError`, `RuntimeTransition` ≡ `TransitionIR`; 19-dataclass V2 shadow family |
| IR overlap concepts | 11 (O1-O11) | Provider/Runtime/Provenance/Cognition conceptual carriers, EffectiveIR umbrella, stage lifecycle ×9, predicate vocabularies ×3, metadata ×7, envelope ×5, uses-refs ×6, error-envelope proliferation |
| Cognition duplication vectors | 12 risk rows | §2.7: engine dual reality; 3 model sources; 3 `MetadataPropagationEngine` surfaces; 2 provider stacks; 2 persona state systems; 2 verification stacks; envelope zoo ×6; `cognition run` command-name collision |
| Mocked/stubbed/missing | 15 rows | §2.6 register |
| New-type justifications | **0** | C-Q1: all four conceptual IR names MAP-AND-EXTEND (§4.5); no new IR or grammar entities are justified by M.0 (except ratification-gated grammar alignments in M.1) |

### 8.7 Grounding addendum — M.1 execution discoveries (2026-09-25, live)

Surfaces discovered during the classified reconciliation pass; ground truth
for M.2/M.3:

- **Hydration provider contract (runtime)**: `chorais/runtime/hydration.py:818-855`
  — scena provider entries hydrate to **alias → backend-name STRING**
  (`ProviderHydrationError` on non-string); written to
  `RuntimeScena.provider_config`; consumed by `ProviderContext` /
  `ProviderExecutionRuntime`. The string-form scena providers entry is a live
  runtime semantic, not legacy noise (full corpus: classification doc §6.2).
- **Duration-timeout surface (user-ruled)**: `timeoutClause : TIMEOUT
  DURATION_LITERAL timeoutMode`; `ast.py:1441 _duration_literal_to_ms` → ms
  IR; `primitiveValue` intentionally excludes `DURATION_LITERAL` — kwarg
  timeouts are numeric/string (`default_timeout: 30` / `"30s"`).
- **Expansion providers body**: `expansionMapField : mapEntry` — expansion
  `providers` categories parse via generic map fields, NOT
  `scenaProviderEntry`; unaffected by row-12 narrowing.
- **Chorus/node providers**: `chorusProvidersBlock`/`nodeProvidersField` =
  `PROVIDERS (COLON)? mapValue` with scalar entries *inside* `mapEntry` —
  scalar provider values are legal at chorus/node scope but (today) only
  scena scope feeds hydration.
- **Parser regeneration tooling**: `scripts/rebuild_chord_parser.sh` runs
  chord-sanity against `tests/` (directory arg required);
  `scripts/chord-sanity` is a thin wrapper over `chord.tools.chord_sanity`.
- **Live test-tree layout**: ALL tests live under `tests/` at the repo root
  (there is no `chorais/tests/`); fixture corpus under `tests/fixtures/`.
  Tooling gotcha: grep/glob displays prefix paths with the root directory
  name (`chorais/…`), so survey output must have that prefix stripped before
  recording — the initial U4 providers miss came from exactly this
  mis-reading plus a `tests/**` glob that omitted the root-name prefix.
- **Parser AST builder**: `chord/parser/ast.py` (top-level `chord.*` package;
  `chorais/chord/` is a separate small subpackage — defaults/expander/lowering
  only, no parser).

### 8.8 Canonical directory map & sub-project ownership (user, 2026-09-25)

Recorded verbatim-grade from the tech lead; authoritative project topology:

| Path | Role |
|---|---|
| `<root> = chorais/` | overall project name (repo root) |
| `chorais/` (shown by tooling as `chorais/chorais`) | **core runtime** — "run" a workflow/program/assembly/chorus/persona |
| `chord/` | **the language** (Chorais Declarative) — all language code incl. parser + internal IR classes for the chord language |
| `cognition/` | cognition engine files — integration target of Batch M.3 |
| `sutarti/` | distributed/mesh wrapper around a chorais instance (node execution) |
| `presence/` | webui for the distributed system |
| `standard_library/` | core chord library loaded by the registry at chorais start — minimal personas/clusters available to all choruses/assemblies |

Note also removed by user: `.wt-prek/` stale worktree copy — no longer exists;
future surveys need no exclusion.

**Known confusion — `chorais/chord/` (user-flagged, disposition proposed):**
contains `defaults.py` + `expander.py` (+ empty `lowering/`) used when
realising/hydrating a chord file into EffectiveIR. Survey (2026-09-25, live
tree):

- `chord/defaults.py` is the **live canonical** defaults module
  (`chord/cli_helpers/config_commands.py`, `chord/pipeline_v2/assembly_lowering.py`,
  `tests/test_defaults_registry_cli.py`, `tests/test_defaults_registry_h2_integration.py`).
- `chorais/chord/defaults.py` is a **byte-identical stale duplicate**
  (`diff -q` empty).
- `chorais/chord/expander.py` (274 lines: `MinorChordExpander`,
  `MinorChordParser`) imports the duplicate; **no runtime code imports the
  expander** — sole external importer is
  `tests/test_hitl_2_batch_e_defaults.py:20-21`.

**Proposed disposition — RATIFIED (user, 2026-09-25, §13.8):** executed as
proposed below (primary option: `chord/expander.py`). See §13.8 for the
execution record; this proposal is now historical.
1. Move `chorais/chord/expander.py` → `chord/expander.py` (beside
   `chord/defaults.py`, which it is the consumer of); alternative: fold under
   `chord/expansion/` as `minor.py`.
2. Rewrite 3 import sites: `expander.py:13` and
   `tests/test_hitl_2_batch_e_defaults.py:20-21` → `from chord.defaults …` /
   `from chord.expander …`.
3. Delete `chorais/chord/` entirely (duplicate defaults.py, moved expander.py,
   empty lowering/, `__pycache__`). Net effect: `chorais.*` no longer has any
   `chord` subpackage; language realisation utilities live under `chord/`.
4. Validate: targeted pytest on the three defaults/expander test files + a
   tree-wide grep that `chorais\.chord` yields zero hits.

---

## 9. Documentation Placement Protocol (M-R7)

| Content | Location |
|---|---|
| Batch M session log | `conversation_history/HITL-3/Batch-M/session-log.md` (per opener mandate; supersedes the `HITL-3-BATCH-<X>-SESSION-LOG.md` filename convention used by Batches K/L) |
| M.0 state-of-the-union | `docs/design/cognition/state-of-the-union.md` |
| Grammar unification design docs | `docs/design/chord/` (existing Chord-language theme) unless the tech lead directs a dedicated `docs/design/grammar/` theme at M.1 |
| IR unification design docs | `docs/design/chord/` (Chord IR) and `docs/design/runtime/` (runtime IR) as applicable |
| Cognition integration design docs | `docs/design/cognition/` |
| ADRs for contract-level changes | `docs/adr/ADR-M-*.md` |
| End-user documentation (M.6) | `docs/user/` |
| Developer-level documentation (M.6) | `docs/user/` (developer subsection) or `docs/design/` per content type — decided at M.6 with tech-lead approval |
| Examples (M.6) | `examples/` |
| Fixture Chord files (M.6) | `tests/fixtures/` |
| Test result outputs (M-S1) | `tests/results/HITL-3/Batch-M/` |

No documentation at repository root or in non-theme folders; existing themes
under `docs/design/` are used or extended, never bypassed.

---

## 10. Clarifications — ALL RULED (user, 2026-09-25)

Per M-S6 and the opener instruction, clarifications C-Q1…C-Q7 were raised
before M.0 execution. The tech lead ruled on all seven on 2026-09-25; ruling
text is recorded verbatim below and is binding.

### C-Q1 — Absent IR names (ProviderIR, RuntimeIR, ProvenanceIR, CognitionIR) — RULED

The charter names seven IR surfaces. Observed: PersonaIR, ClusterIR, AssemblyIR,
ScenaIR/ScenaEffectiveIR and the Effective family exist in `chord/ir/types.py` /
`chord/ir/effective_builder.py`; **`ProviderIR`, `RuntimeIR`, `ProvenanceIR`,
`CognitionIR` do not exist as named types anywhere** (provider semantics:
`ProviderConfigIR`/`ProviderConfigEffectiveIR`; runtime: e.g. `PredicateIR`;
provenance: a `provenance` field + `chord/ir/raising.py`; cognition:
`dict[str, ValueIR]` on PersonaIR/ClusterIR). A **duplicate `PersonaIR`** exists
in `chord/pipeline_v2/assembly_lowering.py`.

Requested ruling for each of the four absent names: (a) **map** the conceptual
surface onto existing implementations under current names and unify those;
(b) **create** the named type only where M.0 proves a genuine gap (permitted by
M-R3); (c) **rename** existing equivalents to the canonical charter names.
GC recommendation: (a) as default, (b) only on proven gaps, explicit
distinct-handling for the pipeline_v2 `PersonaIR` duplicate under M-R3.

> **RULED (user, 2026-09-25):** These IR names must not be created as new types
> unless M.0 proves a semantic gap. Map each conceptual IR surface onto existing
> IR classes. If an existing IR class already expresses the semantics, extend or
> refactor it. Only introduce a new IR type if (i) M.0 identifies a real
> semantic gap AND (ii) no existing IR class can be amended to cover it.
> Reason: enforces M-R3 (no duplication) and grounds IR unification in the
> live tree.

### C-Q2 — Definition of "cluster grammar" — RULED

Cluster cognition/config declarations already exist **inside** the unified
grammar (`ClusterCognitionDecl`/`ClusterConfigDecl` in both `spec/chord.ebnf`
and `chord/grammar/Chord.g4`), plus a second chorus-graph
`Cluster ::= "{" { "requires" StringLiteral } "}"` fragment in the EBNF.
`cognition/cluster/model.py` exists; no separate cluster parser was found
(sutarti `cluster` subcommands are runtime CLI, not grammar). Does "cluster
grammar" (M-R2) mean (a) the in-grammar cluster declarations plus the
chorus-graph cluster fragment within the single canonical grammar, (b) a
separate cluster grammar artefact M.0 must locate and enumerate, or (c) both?
M.0 enumerates every cluster-grammar fragment regardless; the ruling determines
whether unification means absorption into the canonical grammar or
reconciliation of a separate artefact.

> **RULED (user, 2026-09-25):** "Cluster grammar" includes both (1) the cluster
> declarations already present in the grammar (Chord.g4 + EBNF) and (2) the
> chorus-graph fragment and any cluster-related envelope grammar. Cluster
> grammar is treated as a **distributed surface that needs to be unified, not a
> single file**. Reason: avoids missing hidden grammar surfaces; ensures full
> unification.

### C-Q3 — Persona grammar mutation policy under the reopened gate — RULED

M-R1 lists Persona grammar as a Batch M surface while citing the "frozen
baseline from Batch K". Confirmation requested: persona grammar may be mutated
in Batch M **only** where EBNF≡ANTLR4 reconciliation, cluster absorption, or
envelope/registry grammar unification requires it; the Batch K baseline is the
reference point; K-ratified goldens (including L-Q9(c) ingestion goldens) are
re-recorded only when the unified grammar changes their parsing; any
persona-grammar change is surfaced as an explicit ruling before regeneration.

> **RULED (user, 2026-09-25):** Persona grammar is frozen except where
> reconciliation requires mutation. **Allowed:** fixing drift between persona
> grammar and unified grammar; adjusting precedence or keyword rules to align
> with the canonical grammar; re-recording golden tests only when parsing
> behaviour changes. **Not allowed:** new persona grammar constructs,
> structural redesigns, additive grammar features. Reason: persona grammar is
> the Batch K output and must remain stable.

### C-Q4 — Parked rider x8133 disposition — RULED

Batch L parked x8133 (replay_engine_x8133 canonicalization determinism,
contention-order sensitivity) to the successor tranche. Should Batch M
(a) schedule it as an explicit M.6 closure item, (b) keep it parked for ECOS,
or (c) resolve it opportunistically if M.2/M.3 replay work touches the same
code, with a final disposition recorded at closure? GC recommendation: (c).

> **RULED (user, 2026-09-25):** x8133 is resolved opportunistically during
> Batch M, and its disposition recorded at closure. Reason: not blocking
> M.0/M.1, but must not be carried into Batch N.

### C-Q5 — Definition of "language compliant" — RULED

Confirm "language compliant" means Chord-language compliance — parse cleanly
under the unified grammar, pass round-trip/contract tests, conform to
authored-form conventions — rather than compliance with an external programming
language. If multi-language artifact generation (e.g. SDK bindings) is intended,
that is materially larger scope requiring its own ruling.

> **RULED (user, 2026-09-25):** "Language compliant" means **Chord-language
> compliant only**. It does not refer to SDK bindings or multi-language
> integrations. Reason: Batch M is grammar-focused; SDK compliance belongs to
> ECOS.

### C-Q6 — Round-trip contract definition authority — RULED

GC proposes to define the concrete round-trip contract per surface (source →
parse → IR → EffectiveIR → serialize → parse ≡ identity; envelope round-trips
via NATOS v2) in M.0/M.2 design docs and submit for tech-lead approval before
implementing tests. Confirm this approval gate, or delegate the definition
outright.

> **RULED (user, 2026-09-25):** Approval authority is **retained by the tech
> lead**. GC may propose the round-trip contract definition but cannot finalize
> without tech-lead sign-off. Reason: round-trip semantics affect determinism
> (Batch O) and must be user-approved.

### C-Q7 — Full-suite protocol inheritance — RULED

M-S1 inherits the Batch L user-run full-suite protocol. GC assumes this
standing rule continues for Batch M; recorded as binding unless overruled.

> **RULED (user, 2026-09-25):** Yes — the user-run full-suite protocol carries
> forward unchanged. Reason: standing HITL-3 rule; ensures correctness before
> tranche closure.

### 10.8 — M.0 mandate refinement (tech lead, 2026-09-25)

The tech lead's post-ruling M.0 scope statement is recorded as the operative
M.0 mandate (superset of the §6 M.0 row):

1. **Cognition Engine State-of-the-Union** — CEIT branches; CEIT documents;
   cognition CLI behaviour; NATOS v2 envelopes; all `cognition/` subpackages;
   mocked vs real functionality; missing or partial implementations; deprecated
   surfaces; integration points; duplication risks.
2. **Grammar Drift Analysis** — EBNF ↔ ANTLR4; inline fixtures; keyword
   collisions; precedence mismatches; envelope fragments; Batch-H debt; any
   drift introduced since Batch K/L.
3. **IR Surface Analysis** — PersonaIR, AssemblyIR, ClusterIR, CognitionIR
   (conceptual), RuntimeIR (conceptual), ProviderIR (conceptual), EffectiveIR,
   ProvenanceIR, duplicate IR surfaces. Evidence note (per M-S6): the
   duplicates observed at activation are **two pairs** — `PersonaIR`
   (`chord/pipeline_v2/assembly_lowering.py` vs `chord/ir/types.py`) and
   `AssemblyIR` (same two files); M.0 maps both pairs explicitly.
4. **Implementation Grounding** — all work must extend existing
   implementation; no new IR or grammar entities unless M.0 proves a gap
   (M-R3 + C-Q1).

### 10.9 — Tech-lead ratifications R-1…R-7 + M.1A binding rule (user, 2026-09-25)

Recorded from the tech lead's ratification message following M.0 closure. All
decisions are **binding** and were recorded **before grammar mutations begin**,
as the tech lead directed. Item numbering matches the M.0 ratification register
(state-of-the-union §8.2).

| # | Subject | Decision (binding) |
|---|---|---|
| **R-1** | identityField — APPROVED (**Spec Wins**) | G4 must move to EBNF, not vice versa. Canonical shape: `identity ::= Map`. EBNF remains authoritative; G4 reconciles to Map. Persona baseline remains conceptually unchanged. Rationale: identity must remain a structured semantic object; `identity: "foo"` or `identity: 123` must not be considered valid merely because the parser currently allows it. Satisfies the C-Q3/K-Addendum sign-off requirement for the single frozen-persona divergence (state-of-the-union §3.3.2). |
| **R-2** | CEIT vs CIET — APPROVED | Preserve both historically; standardise prospectively. **CEIT = implementation lineage; CIET = integration / certification lineage.** Do not rewrite history. Action: glossary entry created (`docs/glossary.md`); that classification is used going forward. |
| **R-3** | Stale implementation status — APPROVED | Several documents claim the Cognition Engine is not implemented while significant implementation exists (state-of-the-union evidence: five `docs/design/chorais/cognition-engine-*.md` files self-report "CCE is not yet implemented"; ELEC 1.0 header `Status: DESIGN`). Status markers shall be corrected during **M.2 documentation truthing** (not M.1). (The ruling message cites "state-of-the-union.txt"; the deliverable is `docs/design/cognition/state-of-the-union.md` — `.txt` read as shorthand.) |
| **R-4** | Envelope grammar — APPROVED | **No envelope grammar surface is created in M.1** (per the tech lead: the most important governance decision after R-1). No envelope grammar artefact currently exists (state-of-the-union §3.6); Batch M only reconciles and unifies **existing** grammar artefacts. Envelope grammar remains a future design concern, to be considered after Cognition Engine integration and NATOS surface consolidation. Keeps M.1 from becoming a design tranche. |
| **R-5** | Cluster fragment correction — APPROVED | The nonexistent `Cluster ::= "{" { "requires" StringLiteral } "}"` fragment is corrected in the register (already applied during M.0 as §8.1 errata E5). Cluster scope remains: cluster declarations; cluster-related grammar; chorus-graph interactions; cluster participation in grammar unification — **not** an imaginary fragment. |
| **R-6** | Ledger reconciliation — APPROVED (non-blocking) | May occur opportunistically in M.2/M.3. |
| **R-7** | Round-trip authority — CONFIRMED | Zed proposes; tech lead approves. No change (C-Q6 stands). |

**Authorisation recorded (user, 2026-09-25):** "M.0 is approved and closed. The
findings are sufficient to proceed. I would formally authorise: Batch M —
Phase M.1 — Unified Grammar Model — APPROVED TO COMMENCE — with the additional
M.1A classification rule above and the ratification decisions R-1 through R-7
recorded before grammar mutations begin."

**M.1A — Grammar Reconciliation Must Preserve Runtime Reality (binding, recorded verbatim):**

> I want one addition to the M.1 charter.
>
> **M.1A — Grammar Reconciliation Must Preserve Runtime Reality**
>
> The report exposed that: G4 is the live runtime parser. EBNF is the language
> specification.
>
> M.1 must therefore classify every drift as:
>
> - **Spec Wins** — EBNF is correct. G4 changes.
> - **Runtime Wins** — G4 represents actual intended behaviour. EBNF changes.
> - **Historical Artifact** — Both are wrong. Replace with new reconciled form.
>
> I do not want mechanical "make EBNF equal G4" behaviour. Every non-benign
> drift must be explicitly classified.

**Operational consequence:** the M.1A classification of all 23 non-benign drift
rows is proposed at `docs/design/language/m1-drift-classification.md` and
requires tech-lead sign-off before grammar mutations begin (mutation gate,
§13.1).

---

## 11. Session Log Maintenance

- All rulings (M-R1…M-R7, M-S1…M-S6) are recorded in §2; clarification rulings
  C-Q1…C-Q7 (ALL RULED, user 2026-09-25) in §10 with the M.0 mandate refinement
  in §10.8.
- Each phase (M.0+) appends its mandate, implementation record, validation
  results, and halt-clause status to this log upon execution.
- The status line at the top of this log is updated at each phase transition.
- Full-suite outputs are recorded under `tests/results/HITL-3/Batch-M/` and
  referenced from phase records herein.
- Halt clause: any contradiction between charter text and observed
  implementation halts the affected phase and is surfaced per M-S6 with
  file+line evidence.

---

## 12. Phase M.0 — Cognition Engine & Grammar State-of-the-Union (execution record)

### 12.1 Mandate & opening record (2026-09-25)

**Authority:** User execution directive, 2026-09-25. **Mutation policy:**
strictly read-only — no grammar, IR, or envelope mutations until M.0 closes
(directive mandate + M-R1/M-R3).

**Deliverable:** `docs/design/cognition/state-of-the-union.md` unifying:

- **M.0.A** — Cognition Engine state-of-the-union (CEIT branches/docs;
  top-layer integrations real-vs-mocked; cognition CLI flow map; all 44
  `cognition/` subpackages classified; NATOS v2 envelope usage; duplication &
  fragmentation risks).
- **M.0.B** — Grammar drift analysis (`spec/chord.ebnf` ↔ `chord/grammar/Chord.g4`,
  inline fixtures, keyword collisions, precedence mismatches, envelope
  fragments, Batch-H debt, post-K/L drift) with drift table + classification +
  reconciliation plan (no mutations).
- **M.0.C** — IR surface analysis (PersonaIR, AssemblyIR, ClusterIR,
  CognitionIR conceptual, RuntimeIR conceptual, ProviderIR conceptual,
  EffectiveIR, ProvenanceIR, pipeline_v2/envelope/semantic-pipeline IR)
  with duplications, overlaps, gaps, unification/refactor recommendations
  (per C-Q1: map/extend first; new types only on proven gaps).
- **M.0.D** — Implementation grounding register update (session-log §8 becomes
  the M.1→M.6 ground truth).

**Evidence collection checklist:** as issued in the directive (cognition
artefacts, grammar surfaces, IR classes, grounding inconsistencies/gaps/
duplication/drift vectors).

**Templates mandated:** A (Cognition Artefact Inventory), B (Cognition CLI Flow
Map), C (Grammar Drift Table), D (IR Surface Map), E (Cognition Subpackage
Classification) — all inside the state-of-the-union document.

**Status:** COMPLETE — see §12.2.

### 12.2 M.0 closure record (2026-09-25)

**Deliverable:** `docs/design/cognition/state-of-the-union.md` — COMPLETE
(self-contained; Templates A/B/C/D/E filled; sections §0-§9; evidence appendices
preserved at `conversation_history/HITL-3/Batch-M/m0-drafts/{A-cognition-inventory,B-grammar-drift,C-ir-surface-map}.md`).

**Execution record:**
- Three parallel read-only analysis streams (M.0.A cognition inventory; M.0.B
  grammar drift; M.0.C IR surfaces) executed by GC sub-agents, then unified into
  the state-of-the-union document.
- Mutation policy honoured: zero grammar/IR/envelope/test mutations; no tests
  executed (M-S1). Tool runs were read-only: EBNF sha256 (matches `Chord.g4:4`
  embedded hash and `ast_model_v2.json`), `reconcile_grammar.py --check` PASS,
  byte-identity check of shipped G4 vs static generator template, git archaeology
  (single `main` branch; no live CEIT branches), directory listings, repo-wide
  greps.

**Key results (full detail in the state-of-the-union doc):**
- **Cognition:** 43 subpackages classified (real 37 / partial 3 / stubbed 1);
  architecturally orphaned from the runtime; all three cognition CLI routes
  unwired; `cognition_integration.py` fully mocked; engine dual reality (34-site
  stub universe vs real facade + 12-stage orchestrator + 10 subsystems); CEIT-1.x
  chain broken at normalisation (returns `{}`); envelope zoo (NATOS v1/v2/EE/ECE/
  RDE/PWIV); NATOS v2 hardcodes `deterministic: True`; 130 unit-shaped tests, no
  e2e.
- **Grammar:** 101 drift rows (benign 78 / breaking 19 [4 exercised] / structural
  3 / semantic 1); root cause = G4 `mapKey` excludes 16 reserved words vs EBNF
  `Identifier` excluding none; 41 G4-only reserved words; colon-policy inversion;
  exactly one frozen-persona divergence (identityField, R-1); zero post-K/L drift;
  zero NATOS grammar surface (R-4); canonical contract recommended = EBNF spec +
  static-emitter `grammar_text`, hash-pinned; two dead emitters to retire;
  12-step M.1 reconciliation plan drafted (persona-surface guard included).
- **IR:** ~215 surfaces; `PersonaIR`/`AssemblyIR` duplicates are
  distinct-semantics-same-name (rename, not merge — M.2 R1); 19-dataclass V2
  shadow family (M.2 R2); 6 additional name collisions; **C-Q1 verdict: 0/4
  gap-justified, all MAP-AND-EXTEND** (CognitionIR → `PersonaIR.cognition` +
  `PersonaModel`/`ClusterModel`; RuntimeIR → `CanonicalScena` + `PredicateIR`/
  `ExecutablePlan`; ProviderIR → `ProviderConfigIR` + `ProviderRegistryRecordV1`/
  `ProviderBindingEnvelopeV1`; ProvenanceIR → `ValueIR.provenance` +
  `ProvenanceBundle`); 9 stage representations; 3 predicate vocabularies; ranked
  M.2 recommendations R1-R10.
- **Round-trip:** L-Q1 g26 residual **RESOLVED at L6 baseline** (17435 passed / 0
  failed); latent assembly-raising gap recorded for M.2 (assemblies absent from
  raised output).

**Errata applied:** E1 `tests/test_golden_runtime.py` exists (draft-C glob
false-negative refuted); E2 43 not 44 subpackages; E3 mapKey exclusion set = 16;
E4 cosmetic draft numbering; E5 no `Cluster ::= requires` EBNF fragment exists
(baseline register corrected in §8.1).

**Halt clause:** NONE TRIGGERED. Ratification items R-1…R-7 recorded
(state-of-the-union §8.2): identityField alignment (R-1 — needs sign-off per
C-Q3/K Addendum), CEIT/CIET naming (R-2), stale spec status lines (R-3),
envelope-grammar surface absence (R-4), baseline fragment correction (R-5),
ledger gaps (R-6), round-trip contract authority (R-7, per C-Q6).

**Grounding register:** §8 updated per M.0.D (8.1-8.6, M.0-verified) — this
register is the M.1→M.6 ground truth.

**Closure conditions:** all 8 met (state-of-the-union §9.1).

**Status:** 🟡 M.0 COMPLETE — AWAITING TECH-LEAD APPROVAL TO PROCEED TO M.1.
**Halt-clause status:** none triggered.

### 12.3 Extra recorded output — exploratory design note: reserved operators, pipelines & binding surfaces (non-binding, 2026-09-28)

**Provenance:** user-directed addition (2026-09-28), arising from the M.1
LT/SEMICOLON retirement review, recorded here as an extra M.0 recorded
output at the tech lead's instruction. If FE-M-001 is ever activated, this
note may be promoted to
`docs/design/language/enhancements/reserved-operators-pipelines-binding.md`.
This note is **informational only** — it creates no implementation, grammar,
parser, runtime, hydration, cognition, IR, or contract-test obligations for
Batch M, M.2, M.3, or M.4 unless separately ratified in a future tranche.
No code or grammar surfaces were touched by this recording; pins and guards
unaffected.

#### FE-M-001 — Reserved Operator Surface Investigation

**Status:** Exploratory · **Binding:** Non-Binding · **Scheduling:** Not
Scheduled · **Approved language changes:** None.

##### 1. Overview

- **Why the dead LT token was retired (F-4, 2026-09-28):** `LT : '<'` was
  defined in the grammar but never referenced by any parser rule — no active
  syntax, semantics, parser participation, or runtime behaviour. `<` appears
  in the language only inside the live heredoc lexical construct (`<<TAG`)
  and inside string literals. Retirement follows the same precedent as
  `SEMICOLON` (F-2) and the row-21 orphan deletions: Batch M removes dead
  language surface area, not speculative artefacts.
- **Why removal of an unused implementation artefact does not prevent
  future operator introduction:** the retirement is an implementation-cleanup
  act under the ratified M.1A regime. It records the current implementation
  state only; it neither ratifies nor forecloses future operator features.
  The permanent guard set (G6 orphan/dead-token detector; G3 reserved-word
  growth guard) ensures any future grammar-surface change is surfaced and
  classified through governance, never silent.
- **Distinction — implementation cleanup vs future language evolution:**
  cleanup removes artefacts that do not participate in the language;
  evolution introduces operators with real semantics and requires full
  grammar, IR, hydration, runtime, cognition, and determinism analysis under
  normal language-governance processes.

##### 2. Candidate Operator Domains

All examples below are illustrative pseudo-syntax only. **No current grammar
surface accepts them**; no reserved-word or token change is proposed.

###### 2.1 Dataflow / Pipeline Semantics

```
AskLlm(prompt)
    > memory://last-response

Retriever
    > Reranker
    > Generator
```

Potential meanings: flow of data; flow of execution; DAG shorthand;
pipeline readability.

Collision note: `>` already carries declared roles in the live grammar
(type-declaration arrows — `persona >`, `scena >`, `chorus >`; and
stage-modifier chains — `stage W > parallel timeout 30s continue`). Any
future dataflow semantics for `>` would require disambiguation
(context-sensitive parsing or a distinct token). Recorded as a design
consideration, not a blocker at this stage.

###### 2.2 Context Binding / Context Injection

```
AskLlm($input.query)
    < abyss://exec/lastoutput.txt

Agent {
    context < memory://customer-profile
}
```

Potential meanings: attach context; load memory; retrieve prior execution
artefacts; bind external state.

Collision notes: `<` is lexically adjacent to the live heredoc construct
`<<TAG` — a future `<` operator must not collide with heredoc start.
`$input.query` touches the C-2 lexical-interpolation story (interpolation
is absorbed lexically and post-processed; the grammar-only interpolation
constructs were removed in rows 20–22).

###### 2.3 Storage and Persistence Routing

```
AskLlm(prompt)
    > abyss://exec/lastoutput.txt

SearchDocs(topic)
    > memory://search-results
```

Potential meanings: write outputs; persist execution artefacts; cache
results; execution journaling.

Note: `abyss://` and `memory://` are candidate URI-style schemes from this
discussion only — no current grammar or envelope surface uses URI-addressed
forms (M.0 grounding, §8 register). Persisting execution artefacts
intersects determinism/replay concerns (M.3 substrate; Batch O).

###### 2.4 Cognition Engine Routing

```
Task()
    > ensemble://research

AskLlm(prompt)
    > cognition://planner
```

Potential meanings: orchestration; routing; provider selection; ensemble
execution; execution delegation.

M.0 reference: the Cognition Engine currently lacks a unified language
surface — cognition is reached via runtime/CLI/pipeline paths, not
first-class chord syntax (M.0 SotU cognition analysis; 43 cognition
subpackages mapped — erratum E2). Routing overlaps the row-12 provider
surface (R-C Hybrid; future ownership: M.2 provider-surface unification).
R-2 lineage note: CEIT = implementation lineage, CIET =
integration/certification lineage — a cognition language surface would be a
CIET-concerning integration.

###### 2.5 Predicate and Comparison Operators

```
score > 0.7
confidence < threshold
```

Recorded position: this domain appears less aligned with current Chord
design philosophy (declarative assembly/graph orientation; predicates are
currently expressed through stage/transition semantics rather than infix
comparison expressions) than the dataflow/routing concepts above, but it
remains a possible future evolution area. It is also the most
grammar-invasive domain (expression grammar + operator precedence).

##### 3. Design Considerations

Benefits: readability; concise routing; explicit dataflow; simpler graph
representation; cognition integration opportunities.

Risks: grammar complexity; parser ambiguity (ALL(*) ambiguity re-checks as
gate, per row-4 precedent); operator precedence (precedence mismatch was a
recognised M.0 drift class); collision with existing syntax (`>` dual role;
`<<` heredoc; `->` ARROW; `$` lexical interpolation per C-2); hydration
impacts (row-12 precedent: authored vs hydration-boundary forms must be
contract-pinned); IR impacts (C-Q1: extend/amend existing IR, never
duplicate); determinism concerns (M.3 deterministic replay substrate — any
routing operator must be replay-deterministic).

##### 4. Batch M Position

Recorded substantially verbatim per user direction:

> Batch M retired unused operator tokens because they had no active syntax,
> semantics, parser participation, or runtime behaviour.
>
> Batch M did not rule out future operator-based language features.
>
> Any future introduction of `<` and `>` semantics must proceed through
> normal language-governance processes with grammar, IR, runtime, cognition,
> and determinism impacts fully analysed.

##### 5. Future Enhancement Tracking

| Field | Value |
|---|---|
| ID | FE-M-001 |
| Title | Reserved Operator Surface Investigation |
| Status | Exploratory — Not Scheduled — No Approved Language Changes |
| Origin | Batch M dead-token review (F-2 SEMICOLON, F-4 LT) + user direction 2026-09-28 |
| Potential domains | pipeline semantics; context binding; storage routing; cognition routing; graph shorthand; predicate comparison operators |
| Activation path | M.1A-style classification; grammar/IR/runtime/cognition/determinism impact analysis; tech-lead ratification; guards G3/G6 must remain green or be re-pinned by ruling |
| Obligations created | None for Batch M, M.2, M.3, or M.4 unless separately ratified in a future tranche |

---

## 13. Phase M.1 — Unified Grammar Model (execution record)

### 13.1 Mandate & opening record (2026-09-25)

**Authority:** tech-lead approval "APPROVED TO COMMENCE — Batch M, Phase M.1,
Unified Grammar Model" (2026-09-25; §10.9), following M.0 closure the same day.

**M.1 mandate (charter §6, M.1 row):** reconcile EBNF ↔ ANTLR4; regenerate the
canonical parser, hydration parser, runtime envelope parser, and cluster
grammar parser; produce the single canonical grammar; update grammar contract
tests.

**Charter-vs-reality note (surfaced per M-S6/M-S7, not silently resolved):**
M.0 found no separate hydration / runtime-envelope / cluster parser artefacts
(state-of-the-union §3.2 tooling map, §3.6 envelope fragments). The live
regeneration stack is the single pipeline `scripts/rebuild_chord_parser.sh`
(backup → `reconcile_grammar.py --check` gate → G4/AST-model regen → ANTLR →
round-trip sanity) and R-4 excludes envelope grammar from M.1 entirely. GC
treats the charter's four-parser line as satisfied by this unified stack +
gates unless the tech lead rules otherwise.

**Binding additions for M.1 execution:**

- **M.1A** (§10.9): every non-benign drift classified Spec Wins / Runtime Wins
  / Historical Artifact; no mechanical "make EBNF equal G4".
- **R-1** (§10.9): identityField = Spec Wins; G4 reconciles to Map; sign-off
  recorded (C-Q3/K-Addendum gate satisfied).
- **R-4** (§10.9): no envelope grammar artefact created in M.1.
- **M-S7** (user, 2026-09-25): contradictions and clarifications paused and
  raised, never silently resolved; the M.1A deliverable opens with the
  contradictions register for tech-lead ruling.
- **Canonical artefact contract** (state-of-the-union §3.9): EBNF is the
  language specification (semantic source of truth); the shipped G4 is a
  generated artefact whose body of truth is the static emitter's inline
  `grammar_text` (`scripts/generate_chord_g4_from_spec.py`), hash-pinned to the
  EBNF (`794f8265…`; `Chord.g4:4` + `ast_model_v2.json` `spec_sha256`). G4
  mutations are made in the emitter template and regenerated — direct
  `Chord.g4` edits are prohibited (regeneration would clobber them).
- **Execution order** = state-of-the-union §3.9 steps 1-12, with classified
  EBNF/G4 edits applied between steps 3 and 10 per the ratified M.1A table.
- **Persona-surface guard** (§3.9): steps 4-9 no-op on frozen persona rules
  (spec/chord.ebnf:124-303 ≡ Chord.g4:33-286) except R-1's ratified
  identityField alignment; the extended reconcile lint pins persona rule
  shapes verbatim as a freeze tripwire.
- **C-Q3:** persona mutations only as reconciliation-required fixes
  (keyword/precedence alignment); goldens re-recorded only if parsing
  behaviour changes.
- **M-S1:** targeted validations only; full-suite re-run requested from the
  user at closure; results recorded under `tests/results/HITL-3/Batch-M/`.
- **M-S4:** no commits without explicit user direction.
- **Baselines:** `tests/results/HITL-3/Batch-L/testsuite-L6.json` (17,435
  passed / 0 failed); L-Q9(c) golden canonical hash `b2aec57a…`; x2021 pins
  `b58ea379…` / `f852eeb2…`; xm8 ratification protocol applies to any
  pinned-file change (§3.9 steps 11-12).

**Mutation gate:** LOCKED. The M.1A classification of all 23 non-benign drift
rows is drafted at `docs/design/language/m1-drift-classification.md`
(read-only proposal; contradictions register included). Grammar/IR/test
mutations begin only after tech-lead sign-off of that table.

**Status:** 🟢 M.1 IN PROGRESS — M.1A table RATIFIED (C-1…C-7 ruled, §13.2); mutation gate UNLOCKED; execution in §13.2 8-step order.

### 13.2 M.1A classification ratification + contradiction rulings C-1…C-7 (user, 2026-09-25)

Recorded from the tech lead's binding ruling message. All rulings are binding
and were recorded **before any mutation occurs**, as directed.

**Table sign-off:** M.1A classification table APPROVED in full — Spec Wins
APPROVED · Runtime Wins APPROVED · Historical Artifact APPROVED — **subject
to:** U1 verification, U4 surveys, M-S7 pause protocol remaining active.

| # | Subject | Ruling (binding) |
|---|---|---|
| **C-1** | OverrideEntry colon drift | **Historical Artifact — approved.** Canonical: both `Writer@1.2 { … }` and `Writer@1.2: { … }` accepted. Align **both** EBNF and G4 to optional-colon semantics. Reasoning: existing runtime/testing reality already uses the colon form; EBNF clearly lagged evolution; no semantic value in forcing either variant. |
| **C-2** | Interpolation grammar vs runtime | **Runtime Wins — approved.** Interpolation is **officially lexical** (lexical absorption + later processing). M.1 removes dead grammar-only interpolation constructs, documents the actual flow, preserves runtime behaviour. Do not create a new interpolation grammar simply because the EBNF once described one. |
| **C-3** | Number literal semantics | **Historical Artifact — approved, Option A (superset).** Accept `+5`, `-5`, `5`, `5.0`, `5e3`, `5.0e3`. Reasoning: scientific notation is useful and already implemented; rejecting it would be needless contraction; leading plus is harmless and consistent. Converge on the broader, cleaner numeric model. |
| **C-4** | Heredoc tag rules | **Runtime Wins — approved.** The parser is the operational reality; adopt runtime shape as canonical; **EBNF modernises to runtime behaviour**. No value in tightening runtime solely to satisfy a historical document. |
| **C-5** | `true` / `false` / `null` as reference segments | **Spec Wins — approved.** These are literals — not identifiers, not keys. They remain literal tokens only. **EBNF narrows accordingly; G4 remains correct.** Reasoning: improves language clarity; prevents ambiguous AST construction and future semantic surprises. |
| **C-6** | 41 G4-only reserved words | **Reservation ratification approved.** EBNF catches up; **do not weaken G4**. Reasoning: the reserved-word set already reflects actual language evolution; recovering those names as identifiers would increase ambiguity, re-open parser complexity, break established behaviour. **Additional guard:** add a structural reconcile check so future reserved-word growth cannot occur silently. |
| **C-7** | Charter vs reality ("four parsers") | **Confirmed.** Actual implementation contains one canonical grammar, one parser-generation chain, one rebuild stack, and no envelope grammar artefact. M.1 charter intent is satisfied by unified grammar reconciliation, unified parser regeneration, unified validation gates, and structural drift detection. No additional parser family is invented; **R-4 remains in force**. |
| **U1** | `latest` | Proceed with ANTLR verification. **No mutation dependent on `latest` semantics merges until the lexer behaviour is observed and recorded.** Verification task, not a design decision. |
| **U4** | Surveys | **Mandatory before mutation of the affected rows** — specifically the identity-field corpus survey and the graph-edge `@version` survey must complete before the related edits are executed. |

**Key instruction (recorded verbatim):**

> We are modernising the specification to match the language where
> appropriate, modernising the language to match the specification where
> appropriate, and fixing historical artefacts where neither is correct. We
> are not blindly making EBNF equal G4, nor blindly making G4 equal EBNF.

**Execution authorisation (user, 2026-09-25):** "Zed may now proceed with §7
execution order" — restated as the M.1 execution sequence:

1. Dead-emitter retirement / guarding
2. Structural reconcile-lint expansion
3. U1 verification
4. U4 surveys
5. Classified grammar reconciliation
6. Regeneration
7. Contract tests
8. M.1 closure report

**Mutation gate:** UNLOCKED under these rulings. M-S7 remains active
throughout: any newly surfaced contradiction pauses execution for ruling.

### 13.3 Operational directive — emitter-first mutation order (user, 2026-09-25)

Recorded verbatim-grade from the tech lead's mid-execution directive:

> Remember that because of issues the main thing is to change the grammar in
> `scripts/generate_chord_g4_from_spec.py` then apply the changes to be
> equivalent to the ebnf, then run `scripts/rebuild_chord_parser.sh`.

**Binding effect:** the classified grammar reconciliation executes in this
order — (1) G4 body-of-truth mutations inside the static emitter's
`grammar_text`; (2) equivalent `spec/chord.ebnf` mutations so both surfaces
converge per the ratified classifications; (3) `scripts/rebuild_chord_parser.sh`
(gate → G4/AST regen → ANTLR → sanity). This supersedes the draft §7 ordering
for the mutation pass; the reconcile-lint expansion (authorised step 2) follows
after the grammar mutations and rebuild succeed, as tooling work that does not
mutate grammar. U1/U4 pre-mutation evidence collection continues unchanged.

---

### 13.4 Mutation execution record (2026-09-25)

Executed per §13.3 order (emitter → EBNF → rebuild):

1. **Emitter mutations** (`scripts/generate_chord_g4_from_spec.py`, all
   ratified rows): identityField → `(COLON)? mapValue`; scenaProviderEntry →
   `mapKey COLON mapValue`; assembly inputs/outputs, node
   models/execution/memory, overrideEntry → optional-colon; deleted 4 dead
   interpolation rules (C-2); `mapKey` += 13 Table-B tokens; `IDENTIFIER`
   drops `_`-lead; `NUMBER_LITERAL` reshaped version-shaped + new
   `WIDE_NUMBER` (row-2 implementation ruling, §6.1); `primitiveValue` +=
   `WIDE_NUMBER`.
2. **EBNF mutations** (`spec/chord.ebnf`, equivalent semantics): reserved-keyword
   Table-C catch-up (− true/false/null per C-5); unified NumberLiteral
   Option A; StringValue = StringLiteral | Heredoc; heredoc tag ≥2 chars
   (C-4); EdgeEndpoint/colon-cluster alignment; ReferencePart prose.
3. **`scripts/rebuild_chord_parser.sh`**: reconcile gate ✓, emitter regen ✓,
   AST-model regen ✓, ANTLR regen ✓, sanity — 1 fixture failure (row-12,
   below).
4. **ast.py builder fixes** (mechanical, non-governance):
   `visitIdentityField` + `visitScenaProvidersBlock` → `ctx.mapValue()`.
5. **Post-mutation verification**: sanity 76/77; U1 harness 41 cases — every
   delta maps to a ratified ruling except row-12 (full record: classification
   doc §6.3). Reconcile `--check` gate green.

** blockers:** row-12 blast radius → §13.5 pause. Rebuild must be re-run
after the row-12 ruling lands.

### 13.5 M-S7 PAUSE — Row-12 reclassification request (2026-09-25)

**Pause trigger:** post-mutation verification contradicts the ratified
row-12 classification ("Spec Wins: narrow scenaProviderEntry to mapValue").
The narrowing parses away a **live runtime semantic** (classification doc
§6.2):

- `RuntimeHydrationLayer._hydrate_providers` raises
  `ProviderHydrationError` unless every scena provider entry value is a
  non-empty **string**; `provider_config` carries those strings into
  `ProviderContext` / `ProviderExecutionRuntime`.
- 8 surfaces use string-form entries: `test_inheritance.chord` (2 entries),
  7 live test/utility files with inline snippets (incl. the **Batch K**
  hydration test `tests/test_hitl_3_batch_k_runtime_hydration.py:209-213`),
  asserting e.g. `provider_config == {"llm": "openai-gpt4", "search":
  "google"}`.
- Map-form entries (6 fixtures + 3 examples) are parse-only today — no test
  hydrates one; a map value would fail hydration.

**Options before the tech lead:**

- **R-A — Runtime Wins (executor recommendation):** grammar accepts BOTH
  forms; EBNF modernised to `ScenaProviderEntry ::= ReferencePart _ ":" _ (
  Map | PrimitiveValue ) ;` with prose noting hydration's string-only
  contract; G4 scenaProviderEntry := `mapKey COLON (mapValue |
  primitiveValue)`. Preserves all live behaviour and Batch-I/K tests;
  the Map-vs-string semantics question moves to M.2/M.3 (ProviderIR
  conceptual carrier, C-Q1) rather than being resolved by grammar fiat.
- **R-B — Spec Wins (ratified row 12 stands):** modernise all 8 string-form
  surfaces to Map form per M-S2 **and** redefine the hydration contract
  (map-shaped provider configs) — a Batch-I/K runtime semantics change well
  beyond grammar reconciliation; would require new round-trip approval per
  C-Q6 and re-recording Batch-I/K golden/test surfaces.
- **R-C — Hybrid ratification:** accept both syntactically (as R-A) and
  additionally ratify hydration's string-only rule as a semantic (not
  syntactic) constraint recorded in the grammar contract tests.

Executor recommendation is **R-A**: it is the minimal runtime-preserving
reconciliation, consistent with the M.1A principle ("modernise the spec to
match the language where appropriate"), and does not touch persona-frozen
or Batch-K surfaces. No mutation will be applied to row 12 (emitter stays at
the ratified `mapValue` narrowing, fixture untouched) until the ruling is
recorded here.

### 13.6 Row-12 ruling — R-C Hybrid APPROVED (user, 2026-09-25)

Recorded verbatim-grade from the tech lead's ruling:

> **R-C APPROVED** (Hybrid with hydration contract pinned in contract tests).
> R-A rejected; full R-B rejected.
>
> Reasoning: unlike C-2/C-4/C-6 (stale spec), row-12 is different — provider
> semantics are one of the most fragmented domains in the system
> (ProviderConfigIR, ProviderConfigEffectiveIR, ProviderRef,
> ProviderRegistryRecordV1, ProviderBindingEnvelopeV1, provider registries,
> runtime provider contracts). Widening the grammar to preserve a string-only
> hydration shortcut risks cementing the fragmentation M.2 must reduce;
> forcing strict Map-only everywhere creates churn before provider-surface
> unification completes.
>
> Canonical direction: **authored source = Map form is canonical; hydration
> layer may continue accepting legacy string form as a compatibility
> pathway; round-trip must preserve semantic equivalence; contract tests
> must explicitly pin both forms.**
>
> M.1 meaning: the grammar remains aligned to the ratified Map-oriented
> direction (do not weaken authored grammar because hydration accepts
> strings); hydration gets an explicit, documented, tested compatibility
> contract (no accidental behaviour); contract test pair
> `providers { primary: { provider: "openai" } }` and
> `providers { primary: "openai" }` must both hydrate, asserting whether they
> produce identical runtime semantics or intentional canonicalisation to a
> single internal form — the outcome must be recorded.

**Governance record (per ruling):**

| Item | Determination |
|---|---|
| Row-12 classification | **R-C Hybrid** |
| Canonical authored representation | Map |
| Compatibility representation | Legacy string permitted at hydration boundary |
| Protection | Contract-tested and explicitly documented |
| Future ownership | M.2 provider-surface unification |
| Final | R-A rejected · R-B rejected · R-C approved |

**Executor implementation consequence:** the emitter stays at the ratified
`mapKey COLON mapValue` narrowing (no grammar mutation); the 8 string-form
authored surfaces (classification doc §6.2) modernise to canonical Map form
per M-S2; `_hydrate_providers` gains the explicit Map-canonical + string-
compatibility contract; M.1 contract test pair pins both forms and records
the canonicalisation outcome.

**Decision requested:** R-A / R-B / R-C, plus permission to re-run rebuild +
targeted suites with the chosen form. — **RULED: R-C (above). Rebuild not
required (no grammar change); verification re-run authorised by this ruling.**

### 13.8 `chorais/chord/` disposition — EXECUTED (ratified 2026-09-25)

**Tech-lead ratification (recorded):** `chorais/chord/` disposition APPROVED —
`defaults.py` byte-identical stale duplicate, `expander.py` has no runtime
consumers (sole historical test reference); falls under Batch M principles
(“one implementation, one authority, no duplicate runtime surfaces”).
Guardrails: preserve history · update remaining test references · record
disposition in Batch M ledger · add a brief note to closure artefacts.
Classification: **cleanup, not a redesign.**

**Execution record (primary option of §8.8 proposal):**

1. `chorais/chord/expander.py` → `chord/expander.py` (beside the canonical
   `chord/defaults.py` it consumes). All three source files were git-tracked;
   the working-tree move/delete preserves full VCS history (no commits made —
   M-S4).
2. Import rewrites (all 3 sites): `chord/expander.py:13` →
   `from chord.defaults import …`; `tests/test_hitl_2_batch_e_defaults.py:20,21`
   → `from chord.defaults …` / `from chord.expander …`.
3. `chorais/chord/` deleted entirely (duplicate `defaults.py`, empty
   `lowering/`, `__pycache__`). Net effect: `chorais.*` no longer has any
   `chord` subpackage; language realisation utilities live under `chord/`.
4. Validation: targeted pytest on the three defaults/expander test files
   (`test_hitl_2_batch_e_defaults`, `test_defaults_registry_cli`,
   `test_defaults_registry_h2_integration`) — **79 passed**; tree-wide grep
   `chorais\.chord` / `chorais/chord` → **zero code references** (residual
   hits: `.generated-backup/` snapshots, `graphify-out/` generated report,
   ANTLR generated-header absolute paths — all non-code artefacts). One
   environment note: the editable-install finder in `.venv` retains a stale
   `'chorais.chord'` mapping — harmless (nothing imports it) and refreshed on
   the next editable reinstall.

**Closure-artefact note (input to the future M.1 closure report):**
> `chorais/chord/` was retired as a stale duplicate surface: its `defaults.py`
> was byte-identical to the canonical `chord/defaults.py` (the live module used
> by `chord/cli_helpers/config_commands.py`, `chord/pipeline_v2/assembly_lowering.py`
> and the defaults test suite), and its `expander.py` had no runtime consumers.
> Keeping two realisation paths would violate Batch M's “one implementation,
> one authority” principle; the expander was consolidated beside the defaults
> module it depends on, with imports repointed and history preserved via VCS.

---
### 13.7 Row-12 R-C execution record (2026-09-25)

Implementation of the §13.6 ruling. No grammar mutation (emitter + EBNF
unchanged; generated parser state unchanged from §13.4 — rebuild not
required).

**1. Hydration contract** — `chorais/runtime/hydration.py`
`_hydrate_providers` (module docstring updated with the R-C contract):

| Value shape | Disposition |
|---|---|
| `MapIR` (canonical) | requires non-empty string `provider` key → backend name; residual keys → `RuntimeProviderInstance.config` (semantic preservation); missing key → `ProviderHydrationError("map form requires a 'provider' key …")`; empty/`non-str` backend name → `ProviderHydrationError("'provider' key must be a non-empty string")` |
| non-empty `StringIR` (legacy compat) | accepted at the hydration boundary only; config `{}` (documented pathway, not accidental behaviour) |
| anything else | existing `ProviderHydrationError("provider '<alias>' resolved to a non-string name")` preserved |

`provider_config[alias] = backend_name` remains the **single internal form**
for both shapes (Batch-I/K string-valued assertions unchanged).

**2. Contract test pair + pins** — new
`tests/test_hitl_3_batch_m_provider_contract.py` (8 tests, ruling-mandated):
Leg A authored map form `providers { primary: { provider: "openai" } }`
(parse → hydrate); Leg B same EffectiveIR with
`values["primary"] = StringIR("openai")` injected at the hydration boundary
(authored string form is parse-illegal, so the legacy leg is boundary-level);
both legs asserted to produce **identical `provider_config` and identical
`to_canonical_dict()`**.

> **Recorded outcome (ruling requirement):** the two forms produce
> **intentional canonicalisation to a single internal form**
> (`provider_config[alias] == backend_name`, empty instance `config`) — not
> identical authored semantics. Residual map keys
> (`{ provider: "openai", model: "gpt-4o", temperature: 0.2 }`) are preserved
> as instance config (`{"model": "gpt-4o", "temperature": 0.2}`) while
> `provider_config` keeps the single internal form. Negative pins: authored
> string form → `ChordParseError`; map without `provider` key / empty backend
> name / `NumberIR` value → `ProviderHydrationError`.

**3. Corpus modernisation (M-S2)** — the 8 string-form surfaces (classification
§6.2) converted to canonical Map form `alias: { provider: "backend" }`:
`tests/fixtures/persona/test_inheritance.chord:10,37`; `tests/test_h3_inheritance.py:24-26,41-44`;
`tests/test_hitl_3_batch_i_execution_envelope.py:46-50`;
`tests/test_hitl_3_batch_i_runtime_cli.py:44-48`;
`tests/test_hitl_3_batch_i_runtime_hydration.py:45-49`;
`tests/test_hitl_3_batch_i_runtime_validation.py:45-49`;
`tests/test_hitl_3_batch_k_runtime_hydration.py:209-213`;
`scripts/dev-utilities/run_test.py:21-23,38-41`.
No test assertion was altered (M-S2) — all downstream assertions hold because
map form canonicalises to the same `provider_config` strings; h3 origins
(path-based) unaffected. Sweep confirmed no other scena-scope string-form
providers: chorus blocks, node fields and expansion bodies are governed by
their own rules and were never affected by row-12.

**4. Verification record:**

- chord-sanity `tests/`: **77/77** (`test_inheritance.chord` resolved).
- Contract test: **8/8**.
- Targeted suites (batch-I ×4, batch-K hydration, h3_inheritance,
  golden_ingestion, unit/test_ast, g5_timeout_semantics, xm2 diagnostics):
  **158 passed + 14 subtests, 0 failures**.
- U1 harness: `u1-post-rc.txt` saved — `providers_str`/`providers_list`
  ratified-FAIL (authored Map-only), `providers_map` OK, **no delta vs
  `u1-post-mutation.txt`**.

**5. M.2 flag discovered during execution:** live examples
`examples/chord/{provider,mcp,replay_inspection}.chord` author scena-scope
map-form providers keyed `provider_id:` (parse-legal; hydration-invalid
before and after row-12). Key-convention unification belongs to **M.2
provider-surface unification**; recorded in classification §6.2 outcome.

**Row-12 status: CLOSED (R-C Hybrid).** Contract-test protection active;
disposition to be re-affirmed at M.2.

---

### 13.9 Reconcile-lint (G1–G7) execution record + pins (2026-09-28)

`scripts/reconcile_grammar.py` executed under the ratified design (G1–G7).

**Pins recorded (permanent infrastructure, user-ratified):**

- `spec/grammar-guards-persona.pin`: g4=47, ebnf=47 — families pair 1:1
  (G4 camelCase ↔ EBNF PascalCase).
- `spec/grammar-guards-reserved-words.pin`: words=104.

**First-run `--check` results:** G1 PASS (104≡104 word keywords; 1
informational WARN: G4 `\\` escape literal absent from EBNF), G2 PASS,
G3 PASS, G7 PASS. G4/G5/G6 FAIL with the following findings:

- **G4** — `mapKey` 92 words vs EBNF `ReferencePart` 99 (via
  `ReservedKeyword`); delta = the 7 field-only words (`all, barrier, custom,
  deterministic, entry_stage, extends, strategy`); `MapEntry` key-list
  productions `{}` ≠ `ReferencePart` `['ReservedKeyword']`. **Exactly F-1;
  resolves on application.**
- **G5** — 79 colon-bearing G4 rules vs 73 EBNF colon productions; 6 hard
  mismatches, all G4-optional vs EBNF-none: `assemblyGraphField`,
  `assemblyNodesField`, `assemblyOverridesField`, `nodeArgsField`,
  `nodeProvidersField`, `nodeRoutingField`. **M-S7 ruling requested (F-5):**
  all six were classified benign (G4-wider colon) in M.0 SotU §3.3.7 and
  excluded from the colon-cluster mutation set (classification §6.1), so no
  mutation is planned — but G5 hard-FAILs on them, which would block the
  rebuild gate permanently. Options: (a) allowlist the six as
  ratified-benign; (b) downgrade optional-vs-none to WARN globally;
  (c) mutate EBNF to `[":" _]` on the six (uniform colon policy, G4
  untouched, consistent with C-1/C-6 reality-catch-up; **recommended**).
  The colon-warning graduation question folds into this ruling: the first
  run produced ZERO missing-counterpart warnings — these 6 mismatches are
  the only colon findings.
- **G6** — G4 dead lexer tokens: `SEMICOLON` (**F-2, ratified, pending**) and
  `LT` (**F-4, NEW — ruling requested:** `LT : '<'` defined at Chord.g4:1188,
  zero parser references; `<` has no language role — `scena >`/`expansion >`
  use only GT; proposal: retire under the F-2/row-21 precedent). EBNF
  undefined refs: `ANY_CHAR`, `Newline` (**F-3, ratified, pending**).
  StringChar false-orphan resolved by tooling fix below (genuinely live via
  `StringLiteral`).

**Tooling corrections during bring-up (executor-owned; no grammar impact):**

1. G6/G7 computed failure strings but never merged them into the printed
   `lines` — findings were invisible on FAIL. Fixed (`lines += failures`).
2. EBNF body masking was dq-only; the spec's single-quoted `"'"` literal
   (StringLiteral rule) made the dq masker open at the inner `"` and close at
   the next `"`, blanking the body and falsely orphaning `StringChar`. Fixed:
   EBNF bodies now mask single-quoted literals before dq (offset-stable
   chaining). Probe-verified: `StringChar` is referenced by `StringLiteral`.
3. G7 C-4 anchor #3 demanded the literal string `[A-Z_][A-Z0-9_]+`, but the
   ratified row-8 EBNF expresses the tag shape structurally
   (`TagStart ::= UpperLetter | "_"`, `TagChar ::= UpperLetter | Digit | "_"`)
   with prose "upper/underscore lead". Anchor #3 re-pointed to the prose;
   span-parity checks continue to enforce the semantics structurally.

**Post-compaction state verification:** rows 8, 12, 13, 14, 18, 19, 20, 22
mutations confirmed applied (EBNF optional-colon on inputs/outputs/models/
execution/memory/OverrideEntry alt1; interpolation productions deleted;
TerminatorId structural form present; row-12 G4 narrow in place).

**Pending before regen:** F-1, F-2, F-3 application; F-4 + F-5 rulings;
then `--check` all-green → `rebuild_chord_parser.sh` → verification runs.

### 13.10 F-1…F-5 mutation execution + post-mutation verification record (2026-09-28)

**Rulings applied:** F-1 (Runtime Wins, EBNF-only — ratified pre-compaction),
F-2 (Retire, ratified pre-compaction), F-3 (Option a, ratified
pre-compaction), F-4 (Retire, user 2026-09-28), F-5 (Option c, user
2026-09-28).

**Mutations executed (governance-complete set):**

| Ruling | Class | Change |
|--------|-------|--------|
| F-1 | Runtime Wins (EBNF-only) | EBNF `KeyWord` created (92 words); `ReferencePart ::= Identifier \| KeyWord`; all five `MapEntry` key alternatives → `KeyWord`; `ReservedKeyword` deleted |
| F-2 | Retire | Dead `SEMICOLON` token removed from generator `grammar_text` |
| F-3 | Option (a) | EBNF `Newline ::= "\r"? "\n" ;` and `ANY_CHAR ::= /* any character, including newline */ ;` added |
| F-4 | Retire | Dead `LT : '<'` token removed from generator `grammar_text` |
| F-5(c) | EBNF catch-up | `[":" _]` added to `assemblyGraphField`, `assemblyNodesField`, `assemblyOverridesField`, `nodeArgsField`, `nodeProvidersField`, `nodeRoutingField`; G4 untouched |

Keyword doc record (F-1): 92 key/reference-capable words; 7 field-only
reserved (`extends, entry_stage, custom, strategy, barrier, deterministic,
all`); 3 literals (`true`/`false`/`null`, C-5).

**`--check` final state (artifact `check-post-f1-f5.txt`):** G1 PASS
104≡104 (1 informational WARN: G4 backslash-escape literal not in EBNF),
G2 PASS 47≡47, G3 PASS 104, G4 PASS 92≡92 via `['KeyWord']`, G5 PASS 79≡79
(zero mismatches — F-5(c) applied), G6 PASS (190 parser / 122 lexer; EBNF
217), G7 PASS. RESULT: PASS — all guards green (1 warnings). Persona and
reserved-word pins stayed valid through F-1…F-5 (neither persona families
nor G4 word literals touched; G1 counts unique word sets); no pin re-record
required.

**Regeneration:** `scripts/rebuild_chord_parser.sh` PASS (reconcile gate
green); backup `.generated-backup/2026-09-28/104842`; `chord/grammar/Chord.g4`
+ `ast_model_v2.{json,py}` + ANTLR bindings regenerated; chord-sanity
**77/77**.

**Verification batch (pytest, repo root, `-q`):**

- `tests/test_hitl_3_batch_m_provider_contract.py` — **8/8** (R-C pair
  pinned: Map-form canonical + legacy string hydration compat).
- Targeted 10-suite batch (Batch-I execution-envelope / runtime-cli /
  runtime-hydration / runtime-validation, Batch-K runtime-hydration,
  h3-inheritance, golden-ingestion, unit/ast, g5-timeout, xm2 parser
  diagnostics) — **158 passed + 14 subtests**, exact pre-session baseline.
  Golden ingestion green → no golden drift; x2021 pins untouched; no xm8
  golden protocol triggered.

**U1 re-run (latest-literal verification):** artifact
`u1-post-m1-mutations.txt`. Delta vs ratified `u1-post-rc.txt`: exactly one
line — `heredoc_1char` remains **FAIL** (status unchanged, ratified-FAIL);
error rendering changed from `no viable alternative near '<' …` to
`syntax error near '<unknown>' at line 3:26`. Attribution: F-4 `LT` token
retirement changed the lexer token set and ANTLR error-recovery rendering.
No accepted-language change — rejection behaviour identical across all 40
cases; `providers_str`/`providers_list` ratified-FAIL, `providers_map` OK,
`version_latest` AST shape unchanged. Delta evidence-recorded, not masked.

**XM8 lockdown evidence:** `xm8-hash-audit.py` → `xm8-hash-audit.txt`:
manifest pins **405 files — 401 matching, 4 stale, 0 missing**.
`tests/mvp/test_xm8_lockdown.py`: 3 passed + 4 subtest failures (407
subtests passed). Stale pins are exactly the ratified M.1 mutation surfaces:
`chord/parser/ast.py`, `ChordParser.py`, `ChordLexer.py`, `ChordVisitor.py`
(pinned `0f6dafc4…`/`48b73bd…`/`d6db567…`/`9ca12b9…` vs current
`3a77b2f6…`/`cfc9c0c6…`/`cfb3fbf6…`/`87f3a29e…`). Root cause: ratified M.1
regeneration + row-12/AST changes; manifest itself intact (version X.M.8,
locked_surfaces grammar/ebnf X.M.2). **Proposed disposition (ruling
requested at closure review):** xm8 re-pin protocol — refresh the four
hashes and bump `locked_surfaces.grammar_version`/`ebnf_version` to the
Batch M epoch at M.1 closure; superseding or retiring the manifest is NOT
recommended (it is functioning guard infrastructure). **No action taken.**

**Status:** §7 execution order steps 1–7 complete (dead-emitter
retirement/guarding with `CHORD_ALLOW_LEGACY_EMITTER=1` opt-in, reconcile-lint
expansion, U1 verification, U4 surveys, classified reconciliation,
regeneration, contract tests). M.1 closure package drafted:
`m1-closure-report.md` (awaiting tech-lead closure approval + xm8
disposition ruling). Full-suite run remains a user-executed closure gate
(C-Q7).

---

### 13.11 XM8 disposition executed — RETAIN / RE-PIN / ADVANCE EPOCH (2026-09-28)

**Ruling (tech lead, 2026-09-28):** XM8 **RETAIN · RE-PIN · ADVANCE
EPOCH**. Retire/supersede explicitly rejected — the audit (405 pinned /
401 matching / 4 stale / 0 missing, stale = exactly the ratified mutation
set) demonstrates the manifest is functioning guard infrastructure, and
after M.1's grammar work a stable-surface manifest is more valuable than
before. Manifest **updated, not replaced**: `version: X.M.8` and
`status: locked` unchanged; all other locked surfaces untouched
(ir/scena/governance `X.M.3`, runtime_surface `X.M.4`,
documentation/test_corpus `X.M.8`).

**Required closure note** (recorded verbatim in the manifest `rebaseline`
object, in `m1-closure-report.md` §7.3, and here):

> XM8 remains authoritative. The four stale entries are the direct result
> of ratified M.1 grammar reconciliation work. No unexpected surface drift
> was detected. The manifest was updated rather than replaced.

**Execution order (dependency-safe):**

1. `tests/mvp/test_xm8_lockdown.py` edited first:
   `locked_surfaces.grammar_version`/`ebnf_version` `X.M.2` →
   `HITL-3-BATCH-M` (epoch label chosen by executor, disclosed here;
   other six entries byte-unchanged).
2. `conversation_history/HITL-3/Batch-M/xm8-repin.py` then re-pinned five
   hashes — the four ruled surfaces plus the **consequential fifth**:
   editing the test's epoch assertion stales the test's own pinned hash
   (`236f2602…`). All five pre-edit pins were asserted against expected
   values before mutation (integrity gate; any silent drift would have
   aborted the re-pin).

| File | From | To |
|---|---|---|
| `chord/parser/ast.py` | `0f6dafc4…` | `3a77b2f6…` |
| `chord/parser/generated/ChordLexer.py` | `48b73bd…` | `cfc9c0c6…` |
| `chord/parser/generated/ChordParser.py` | `d6db567…` | `cfb3fbf6…` |
| `chord/parser/generated/ChordVisitor.py` | `9ca12b9…` | `87f3a29e…` |
| `tests/mvp/test_xm8_lockdown.py` | `236f2602…` | `be279992…` |

3. Manifest `rebaseline` object written (single-line compact style
   preserved): date, authority, epoch source/target
   (`X.M.2` → `HITL-3-BATCH-M`), the closure note, and all five old→new
   hash pairs.

**Post-repin verification:**

- `pytest tests/mvp/test_xm8_lockdown.py -q`: **3 passed, 411 subtests
  passed** (pre-repin: 4 hash-subtest failures + epoch-assertion failure;
  all 405 file-hash subtests now green).
- Post-repin audit `xm8-hash-audit.py` → `xm8-hash-audit-post-repin.txt`:
  **405 pinned — 405 matching, 0 stale, 0 missing**; `locked_surfaces`
  now shows `grammar_version`/`ebnf_version` = `HITL-3-BATCH-M`.

**Status:** XM8 open item (§13.10) closed; classification doc §9.4
resolved; `m1-closure-report.md` §7.3/§8.1 updated. **M.1 = APPROVED
PENDING USER-RUN FULL SUITE (C-Q7)** — on pass: M.1 CLOSED, M.2 AUTHORISED
TO COMMENCE (IR unification per C-Q1 extend/amend-never-duplicate,
provider-surface rationalisation per row-12 R-C Hybrid, documentation
truthing per R-3).

---

### 13.12 M.1 closure — user-run full suite PASS (C-Q7) (2026-09-28)

**Full-suite results (user-executed, standing C-Q7 protocol):**
`tests/results/HITL-3/Batch-M/testsuite-M1.json` — 1,192 test files
discovered; **17,443 executed — 17,443 passed / 0 failed / 0 timed out /
0 errored**; 17 skipped; pass rate **100.0%**; 246.99s.

**Reconciliation vs Batch-L baseline** (§13.1: 17,435 passed / 0 failed):
delta **+8 passed**, exactly matching the 8 provider-contract tests added
this tranche (R-C pair pinning,
`tests/test_hitl_3_batch_m_provider_contract.py`, §13.5–13.7, §13.10).
No failures, no golden drift, no pin failures, no xm8 protocol breaches.
Skips: 17 observed (skip count not recorded in the Batch-L baseline
excerpt; treated as pre-existing standing skips).

**Closure determination:** EBNF ≡ ANTLR4 (single canonical grammar,
`grammar_text` authoritative per standing directive); unified parser
stack regenerated; guard infrastructure permanent (G1–G7 + persona /
reserved-word pins); XM8 re-pinned at epoch `HITL-3-BATCH-M` (§13.11);
contract + targeted suites green; U1 verified; XM8 re-pin verified;
user full suite green (C-Q7). **M.1: CLOSED** —
`m1-closure-report.md` header updated to CLOSED with §7.4 closure
evidence.

**M.2 AUTHORISED TO COMMENCE** — Unified IR Pipeline (charter M.2):
unify PersonaIR / AssemblyIR / ClusterIR / conceptual CognitionIR,
RuntimeIR, ProviderIR / EffectiveIR / ProvenanceIR under C-Q1
(extend/amend, never duplicate; new IR only on proven M-gap), row-12
provider-surface rationalisation, round-trip semantics proposal (C-Q6:
Zed proposes, tech lead approves), R-3 documentation truthing.
Awaiting tech-lead M.2 opener / phase directive.

---

## 14. Phase M.2.0 — IR State-of-the-Union, Canonicality & Semantic Ownership Analysis (execution record)

### 14.1 Mandate & opening record (2026-09-28)

**Opener received** (tech lead, 2026-09-28): M.1 formally closed
(17,443/17,443 full suite). M.2 reframed as a **two-stage tranche**
following the successful M.0 pattern: **M.2.0 = read-only forensic IR
analysis** (canonical ownership, semantic responsibility, lifecycle
transitions, round-trip evidence, duplication/fragmentation); **M.2.1 =
implementation phase** for IR unification/consolidation. Batch M charter
unchanged.

**Standing rule established — M-S8 (No Rename Without Ownership Proof):**
before any IR surface may be renamed / merged / removed / replaced /
split / consolidated, the following must be proven: **semantic owner,
active consumers, lifecycle position, round-trip impact, runtime
impact**. M.2.0 exists to gather this evidence.

**Deliverables:**

- `docs/design/ir/state-of-the-union.md`
- `docs/design/ir/canonicality-matrix.md`
- `docs/design/ir/semantic-ownership-map.md`
- `docs/design/ir/round-trip-seams.md`
- Session log §14 findings + grounding evidence.

**Analysis segments:** A canonical IR inventory · B semantic ownership ·
C duplication register (name/semantic/structural/behaviour distinguished)
· D PersonaIR/AssemblyIR (mandatory focus) · E provider surface lifecycle
· F EffectiveIR canonicality · G provenance mapping · H cognition IR
carriers (no CognitionIR invention — C-Q1) · I round-trip seam
classification (no contract changes — C-Q6) · J canonicality matrix.

**Prohibited during M.2.0:** IR renames / merges / deletions / creation /
consolidation; provider redesign; round-trip contract changes;
canonicality declarations — unless approved via a later M-S7 review.

**Closure condition:** all deliverables complete + M.2.1 proposal
produced ⇒ Zed pauses under M-S7 and requests approval before any IR
mutation begins.

**Mission:** discover before unifying. Prove ownership before renaming.
Prove canonicality before consolidating. Prove round-trip impact before
mutating. The goal of M.2.0 is not to improve the IR layer — it is to
understand the IR layer well enough that M.2.1 can improve it safely.

### 14.2 Findings & grounding register (2026-09-28)

**Method:** five parallel read-only surveys (V2 pipeline chain; provider
lifecycle; Effective + round-trip; cognition + provenance; types.py
census), all `file:line` anchors agent-verified, plus tech-lead-directed
spot checks re-executed 2026-09-28 (`chorais validate` failure
reproduced; `AsBlockIR` dead-status; `ChorusEffectiveIR` discard;
on_error degradation chain; `origins` ×4; `NormalizedGraph` collision).

**Deliverables written:**

- `docs/design/ir/state-of-the-union.md` (unified output + M.2.1 proposal)
- `docs/design/ir/canonicality-matrix.md` (Deliverable J — 130+ surfaces,
  7 families, NC-1…NC-13 name-collision index, unknown register)
- `docs/design/ir/semantic-ownership-map.md` (Deliverable B — 8 domains,
  Owner/Copied-By/Consumed-By, consolidated ambiguity register X-1…X-10)
- `docs/design/ir/round-trip-seams.md` (Deliverable I — S1–S8 classified,
  defect register D-1…D-12, two-chain divergence, C-Q6 boundary honoured)

**Headline findings:**

1. **Authoritative IR is genuinely canonical:** `chord/ir/types.py`
   defines **78 classes**; `__all__` = 74 classes + `PipeCallIR` alias.
   **Census correction:** 4 classes missing from `__all__`
   (WithBlockIR :689, AsBlockIR :697, DependencyEdgeIR :716,
   ConcurrencyDeterminismIR :730) — the M.0 record listed 3.
2. **pipeline_v2 is a broken shadow pipeline:** `compile_scena_ir_v2`
   typed for `ScenaIR` but production call sites
   (`chorais/cli/chord_runner.py:198`, `debug_cli.py:255`) feed
   `CanonicalScena` → AttributeError (lowering.py:121); blanket except
   (chord_runner.py:120–132) silently fails every `run()`;
   `chorais validate` reproduced broken. ADR 0078 = "Proposed".
   Ratification status of the breakage = **U-1** (tech-lead ruling needed).
3. **PersonaIR/AssemblyIR pipeline_v2 twins: zero production consumers**
   (3 test files only; no exports/pins/goldens) → lowest-risk rename
   available (P1).
4. **EffectiveIR = derived-load-bearing, not canonical:** sole hydration
   input + Chain-B bridge input, never raised to text; 11 mirrors = pure
   adapters (5 domains / 6 classes runtime-orphaned); `ChorusEffectiveIR`
   = accidental (computed-then-discarded, effective_builder.py:3084–3085);
   dual Effective producers (production vs test-only degraded).
5. **Two live never-joined chains fork from ScenaEffectiveIR:** Chain A
   (hydration → RuntimeScena → ExecutionEnvelope, 7 determinism hashes)
   vs Chain B (ScenaAST → CanonicalScena → ExecutablePlan); they drop
   different fields (entry_stage survives A only; memory survives neither);
   `chord_to_scena` bridges only the first scena (:236).
6. **Concrete defect:** authored `on_error` transitions degrade to
   `PredicateIR(kind="always")` on Chain B (canonicalisation hardcodes
   `type="default"`, transition_normalisation.py:59; predicate fall-through,
   executable_plan.py:130–139). Verified. Invisible to the suite.
7. **Provider domain most fragmented (row-12 confirmed):** backend name ×3
   populations, version owner-less, capabilities ≥4 shapes, selection ≥5
   sites, `ProviderRegistry` ×3 (R3 dead, sole importer
   tests/phase8b9_integration_tests.py:30–33), `ProviderResponse` ×2,
   `ProviderRegistryEntry` ≡ `ProviderRegistryRecordV1` twin, hydration
   instances vs binding-v1 records disjoint, D6 dual declaration surface,
   `executable_plan.provider_registry` never read (dead), cognition
   dispatcher bypasses all registries (dispatcher.py:16–70, verified).
8. **Cognition owns NO IR** (C-Q1 map-and-extend verdict stands): typing
   lost at `chord_adapter._map_fields` via **private** `_value_ir_to_primitive`
   import (chord_adapter.py:17); `weights` synthetic (no chord counterpart);
   35 engine stubs (docs say 34 — drift); CLI route dead;
   `runtime_orchestration/` (45 files) orphaned.
9. **Provenance = two clean domains + orphaned delegation:** value tags
   (unread at runtime) vs `origins` dicts ×4 types (unreconciled) vs runtime
   chains (`ProvenanceBundle` ×2 name collision; `last_provenance_bundle`
   dead-end; natos `"deterministic": True` hardcoded :196; wall-clock/uuid4
   nondeterminism). **Do NOT create ProvenanceIR** (8th representation —
   violates C-Q1/M-R3).
10. **Natos = transport containers, not IR**; sole true duplication =
    `NatosEnvelopeType` enum re-declaration (v1 ~40 members vs v2 10).

**Grounding register (M.2.0-D — discovered surface census):**

| Class | Surfaces discovered |
|---|---|
| Grammar surfaces | unified Chord.g4/EBNF (M.1 output); scena providers map-only (Chord.g4:567–569, pinned R-C contract test); chorus/node string-or-map asymmetry open |
| IR surfaces | types.py 78 classes + alias (§2 of matrix); pipeline_v2 24 types + dead functions; scena semantic family; runtime/hydration family; natos transport; cognition boundary contracts; providers/execution family |
| Envelope surfaces | NatosEnvelope/V2, ExecutionEnvelope, ScenaExecutionEnvelope, GovernanceEnvelopeIR, ProviderBindingEnvelopeV1 ("envelope" = 5 different things, O9) |
| Cognition surfaces | PersonaModel/ClusterModel boundary; chord_adapter; dispatcher; DeterministicTraceEngine; resolve.py materialisation; 35 stubs; orphaned runtime_orchestration |
| Parser regeneration tooling | `scripts/generate_chord_g4_from_spec.py` (authoritative grammar_text) → `scripts/rebuild_chord_parser.sh` (standing directive) |
| Drift vectors | __all__ ×4; enum re-declaration; predicate vocabulary triple; chain A/B divergence; V2 fidelity drops; stage-name collapse; origin flattening |
| Duplication vectors | NC-1…NC-13 (name-collision index); field-identical twins (RuntimeTransition, ProviderRegistryEntry, Effective-mirror family, Effective*V2 intra-file) |

**Verification:** no tests run and none needed (read-only phase); all
evidence via grep/read + reproduced CLI failure + spot-check sed views.
No file under `chord/`, `chorais/`, `cognition/` modified.

### 14.3 M.2.1 proposal summary (full detail: state-of-the-union §12)

Ranked, evidence-backed, all extend/amend/rename/retire of existing
entities — **no new IR types** (C-Q1: 0 gaps):

- **P1** Rename pipeline_v2 shadow twins: `PersonaIR` →
  `PersonaResolutionRecord`, `AssemblyIR` → `AssemblyLoweringBundle`
  (names proposed; touch-list = 3 test files + 1 doc-string file).
  Lowest risk; removes NC-1/NC-2.
- **P2** Broken V2 production wiring — **ruling requested (U-1):**
  repair (plumb ScenaIR, unmask excepts) / retire (remove wiring + dead
  V2 functions; keep projection family library-only) / defer wiring but
  unmask silent-failure excepts. Also: is `chorais validate` restoration
  in-scope for M.2.1?
- **P3** Transition/predicate vocabulary unification + on_error defect fix:
  thread `TransitionIR.kind` through ScenaAST → ExpandedTransition →
  CanonicalTransition (amend existing classes); ratified mapping table
  goto→goto, when→conditional, on_error→error, default→always; contract
  tests pin it. Part of the P8 contract approval (C-Q6).
- **P4** Effective family consolidation: stop computing discarded
  `ChorusEffectiveIR`; collapse/re-type the 11 mirrors; retire the
  test-only inheritance.py producer; `EffectiveAssemblyIR` →
  `AssemblyEffectiveIR` naming unification (M.0 R4 direction).
- **P5** Provider rationalisation (pin-compatible subset): merge
  `ProviderRegistryEntry` into `ProviderRegistryRecordV1`; retire dead R3
  registry; record R1 deprecation; D6 ruling requested (delete vs wire
  dead `provider_registry` field). Full name-authority unification
  deferred pending re-baseline inventory of digest-bearing surfaces
  (`provider_resolution_hash`, X.8.1.N, chorus canon, x140/x117/x464/x454).
- **P6** Authoritative-IR hygiene: retire dead `AsBlockIR`; retire
  `PipeCallIR` alias (update `node_executor.py:23,331`); fix `__all__`
  drift (add WithBlockIR/DependencyEdgeIR/ConcurrencyDeterminismIR).
- **P7** Typing amendments: `ValueIR.provenance` → `Literal[...]`;
  cognition boundary typing ruling requested (tighten PersonaModel typing
  vs document the `Mapping[str, Any]` boundary + re-home the private
  `_value_ir_to_primitive` import); tag re-authored entries in
  `merge_cognition_and_config` as `derived`.
- **P8** Round-trip contract **proposal** (C-Q6 — tech lead approves):
  field-survival contract per seam S1–S8, chain-join equivalence subset,
  predicate mapping table, unknowns RS-U1…RS-U4 resolved first.

**Defer list (explicitly not proposed):** determinism hygiene (Batch O
scope); routing/`ExecutionPlan`/`ProvenanceBundle` name-collision renames;
`GovernanceContext`/`ExecutionContext`/`CanonicalError`/`ProviderResponse`
renames; cognition stub deletion (M.3 scope); `RuntimeLoopV2` typing;
uses/dependency family convergence (O10 — grammar-adjacent); ProvenanceIR
creation (prohibited).

**Status: M.2.0 ANALYSIS COMPLETE — M-S7 PAUSE.** No IR mutation has
occurred. Awaiting tech-lead rulings on §12 (state-of-the-union) before
M.2.1 begins.

### 14.4 M.2.0 Closure Ratification & M.2.1 Authorisation Record (2026-09-28)

**Ratification issued** (tech lead, 2026-09-28). Governance record —
recorded substantially as issued, without reinterpretation.

#### M.2.0 Acceptance

The M.2.0 deliverables are accepted. The analysis is judged complete and
sufficient for mutation authorisation. The following findings are
formally adopted as Batch M architectural findings.

#### Architectural Findings (Ratified)

**AF-1 — Authoritative IR.** The authoritative IR tree is
`chord/ir/types.py`. The authoritative IR family is genuinely canonical
and is not superseded by pipeline_v2. M.2 and future tranches shall
treat the types.py family as the primary source of IR truth.

**AF-2 — EffectiveIR Classification.** EffectiveIR is classified as:
**Derived, Load-bearing, Non-canonical**. EffectiveIR is not the source
of truth, is not a cache, is not disposable, is required for both live
execution chains. Future work must treat EffectiveIR as a
**derived-resolution layer**. EffectiveIR must not be promoted to
canonical ownership status.

**AF-3 — Runtime Split.** Two live execution chains exist: **Chain A**
(ScenaEffectiveIR → Hydration → RuntimeScena → ExecutionEnvelope) and
**Chain B** (ScenaEffectiveIR → ScenaAST → CanonicalScena →
ExecutablePlan). The chains never rejoin, drop different fields, and are
currently not contract-compared. This is now a **recognised
architectural concern**.

**AF-4 — Semantic Degradation Defect.** The M.2.0 finding that
`on_error → always` on Chain B is ratified as a **correctness defect**.
This is not design. This is not canonicalisation. This is semantic
degradation. The defect shall be repaired under M.2.1.

**AF-5 — Provider Fragmentation.** The provider domain remains the most
fragmented semantic domain in the system. The M.2.0 ownership findings
are accepted. **No broad provider redesign is authorised.** Only scoped
evidence-backed rationalisation work is authorised during M.2.1.

**AF-6 — Cognition Ownership.** M.2.0 confirms: **cognition owns no
IR.** The standing C-Q1 verdict remains unchanged: **No CognitionIR. No
ProvenanceIR. No ProviderIR. No RuntimeIR.** Map-and-extend remains the
governing principle.

**AF-7 — V2 Pipeline Status.** pipeline_v2 is classified as: **Shadow,
Broken, Non-authoritative**. Its production wiring is broken. Its
exception handling masks failure. ADR-0078 remains proposed rather than
ratified. Future disposition remains open.

#### New Standing Rule — M-S9 (No Silent Semantic Degradation)

Effective immediately: a transition may not accept stronger authored
semantics and emit weaker semantics without explicit justification.
Transitions must **preserve, canonicalise, or fail**. Silent semantic
degradation is prohibited. The on_error degradation defect is the
reference example and motivating case.

#### M.2.1 Rulings

**R-A — Broken V2 Wiring.** **Option (c) APPROVED.** Authorised work:
unmask silent exception paths — failures must surface as failures. NOT
authorised during M.2.1: full V2 repair, full V2 retirement, ADR-0078
ratification. Record as: Broken, Shadow, Non-authoritative, Pending
future disposition.

**R-B — Twin Rename Programme.** **APPROVED:** `PersonaIR` →
`PersonaResolutionRecord`; `AssemblyIR` → `AssemblyLoweringBundle`
(pipeline_v2 twins). These names accurately describe ownership and
lifecycle. No alternative naming requested.

**R-C — on_error Repair.** **APPROVED.** Classification: correctness
repair, **not** redesign. Implement the proposed mapping-table approach.
Pin with contract tests. Restore authored semantics through Chain B.

**R-D — Effective Consolidation.** **APPROVED AS A BLOCK.** Authorised:
stop computing discarded `ChorusEffectiveIR` (unless a real consumer is
discovered); mirror-family consolidation; retire degraded test-only
producer; `EffectiveAssemblyIR` → `AssemblyEffectiveIR`. **Constraint:
no semantic field changes — this work is structural only.**

**R-E — Provider Rationalisation.** **SCOPED SUBSET APPROVED.**
Authorised: `ProviderRegistryEntry` ≡ `ProviderRegistryRecordV1`;
retire R3 registry; record R1 deprecation. **Additional ruling: DELETE**
the dead `provider_registry` field — the ownership evidence supports
deletion rather than wiring. **Explicitly deferred / not authorised:**
backend authority unification, capability unification, selection-path
unification, cognition-provider convergence — these remain future work.

**R-F — IR Hygiene.** **APPROVED.** Authorised: retire `AsBlockIR`;
retire `PipeCallIR`; repair `__all__` drift.

**R-G — Typing Amendments.** **APPROVED:** `ValueIR.provenance` →
Literal typing. **APPROVED:** document `Mapping[str, Any]` as the
ratified cognition-engine boundary contract; do not tighten
`PersonaModel` typing during M.2.1. **APPROVED:** re-home
`_value_ir_to_primitive` to a non-private ownership surface. **APPROVED:**
derived provenance tagging.

**R-H — Round-Trip Contract.** **NOT YET APPROVED — implementation
authority is withheld.** APPROVED: creation of a round-trip contract
**draft package**. Required review artefacts: field-survival matrix;
chain-join equivalence subset; predicate mapping contract;
unknown-resolution notes. Return for C-Q6 review before enforcement
work begins.

#### M.2.1 Authorisation

M.2.1 is authorised to commence. Authority granted for: **P1, P3, P4,
P5 (scoped subset only), P6, P7**, and **R-A option (c)**, under the
constraints recorded above.

#### Governance Reminder

M-S8 remains in force. M-S9 is now in force. C-Q6 remains in force. No
new IR types are authorised. No canonicality reassignments are
authorised. No provider-authority redesign is authorised. No
cognition-IR creation is authorised.

#### M.2.1 Mission Focus

The highest-value outcomes of M.2 are not renames. They are: removal of
semantic degradation; clarification of ownership; reduction of
structural duplication; preparation for a formal round-trip contract;
preparation for M.3 cognition integration. M.2.1 should optimise for
those outcomes.

**Status marks:** **M.2.0 CLOSED.** **M.2.1 OPEN.**

### 14.5 Phase M.2.1 — Execution Record (2026-09-28)

**Sequencing (user-approved):** R-C executed ahead of R-A(c); a pre-R-D
evidence snapshot checkpoint is inserted before R-D. Execution under
M-S8, M-S9, C-Q6.

#### 14.5.1 P6 / R-F — IR hygiene — COMPLETE

- `chord/ir/types.py`: removed `PipeCallIR = FilterCallIR` alias (was
  :127–129); removed dead `AsBlockIR` (was :696–707); repaired `__all__`
  drift → **77 entries** (added `WithBlockIR`, `DependencyEdgeIR`,
  `ConcurrencyDeterminismIR`; removed `PipeCallIR`).
- Sole production consumer `chorais/execution/node_executor.py` migrated
  to `FilterCallIR` (import + `_apply_pipe_call` annotation); 4 test
  files migrated.
- Verification: 212 tests + 12 subtests green; +54
  node_executor/pipe_registry tests; zero residual code references.

#### 14.5.2 P1 / R-B — pipeline_v2 twin renames — COMPLETE

- `chord/pipeline_v2/assembly_lowering.py`: `PersonaIR` →
  `PersonaResolutionRecord`; `AssemblyIR` → `AssemblyLoweringBundle`.
- Test consumers migrated:
  `tests/test_assembly_h1_lowering.py`,
  `tests/test_assembly_h2_persona_semantics.py`.
  `tests/test_defaults_registry_h2_integration.py` untouched (imports
  `PersonaMetadataValidator` only).
- Disposition: `docs/conversation-history/fixes-and-patches/fix_scenas.py:18`
  contains a historical path-string reference — left as-is (history
  preserved); recorded for the M.2.1 closure report.
- Verification: 83 passed.

#### 14.5.3 R-C — on_error degradation repair (AF-4 / D-1) — COMPLETE

- `kind` field added to `TransitionAST`, `ValidatedTransition`,
  `ExpandedTransition`; propagated at all 11 rebuild sites
  (validation engine, transition_validation, determinism_validation,
  metadata_validation ×2, validated.py, expansion context,
  inheritance_resolution, determinism ×2, metadata_resolution).
  `expansion_application.py:622` synthesises kind-less — correctly left
  default.
- `TRANSITION_KIND_TO_CANONICAL_TYPE` mapping table exported from
  `canonicalisation/passes/transition_normalisation.py`
  (goto→goto, when→conditional, on_error→error, default→default),
  replacing the hardcoded `type="default"`.
- `executable_plan.py::_normalise_predicate` gained an explicit
  `goto → PredicateIR(kind="always")` branch.
- **Recorded interpretation (flag for closure-report ratification):** the
  ruled table row `default→always` is realised as the pre-existing
  predicate fall-through; kind-less transitions retain canonical type
  `"default"` (they do NOT become `"always"`). This preserves conditions
  on expansion-synthesised transitions (M-S9) and avoids mass golden
  churn. The strict-table alternative remains a one-row change if the
  tech lead disagrees.
- Snapshots/goldens regenerated (`UPDATE_SNAPSHOTS=1` ×5109; 5 expansion
  snapshots; canonical_scena.json ×4 + executable_plan.json). Verified
  diffs were exactly the ratified mapping (type re-typing + hash
  recompute; on_error predicate `always`→`error`) — no other drift.
- New contract test
  `tests/test_hitl_3_batch_m_transition_mapping_contract.py` — 6 tests
  green (mapping pin; on_error survival at canonical + plan layers;
  goto/when pins; kind-less condition-retention M-S9 guard).
- Runtime semantics verified: `predicate_evaluator.py:60` handles
  `kind=="error"`; `transition_router.py:404–409::_is_error_transition`
  keys off `predicate_ir.kind == "error"` — authored on_error semantics
  correctly restored (fires only on stage error).
- Verification: tests/scena 1225; golden runtime+ingestion 6/42
  subtests; 6 transition test files 117 tests.

#### 14.5.4 x8133 triage & interim disposition (C-Q4) — TRIAGED 2026-09-28

- **Observation:** single failure of
  `tests/unit/test_runtime_replay_engine_x8133.py::test_replay_canonicalization_stage_is_deterministic`
  in the post-R-C run `pytest tests/unit/ tests/full_pipeline/ -x`
  (1 failed / 6970 passed / 1 skipped). Traceback not retained (session
  compaction).
- **Reproduction attempts (all green):** (1) standalone single test;
  (2) full unit directory, user-run — 9509 passed / 1 skipped
  (`test-output.txt`); (3) unit + full_pipeline with `--ignore` —
  9603 passed / 1 skipped; (4) unit + full_pipeline without `--ignore` —
  9603 passed / 1 skipped.
- **Static analysis:** no wall-clock/RNG/env/pid vectors in
  `chorais/execution/replay_engine.py`; all `canonical_hash`
  implementations are canonical-JSON + sha256; no test patches
  replay-engine globals; stage construction uses fixed datetimes and
  stubs; the test compares two in-process calls (no recorded digest).
- **Note:** `tests/unit/test_compile_pipeline.py` does not exist in the
  tree — the handoff note to "run it before closure" is stale and the
  `--ignore` flag was a no-op.
- **Classification:** transient, unreproduced, order-dependent single
  observation; no product defect identified; no product change made.
- **Disposition:** monitor at the C-Q7 user-run full suite (M.2.1
  closure); if it recurs there, capture the traceback under M-S7 before
  any disposition. Final C-Q4 disposition recorded at Batch M closure.

#### 14.5.5 R-A option (c) — unmask silent V2 exception paths (AF-7 / D-6 / U-1) — COMPLETE

- **Scope discipline:** unmask only. No V2 repair, no V2 retirement,
  ADR-0078 untouched. V2 recorded as Broken / Shadow /
  Non-authoritative / pending future disposition.
- **Empirical pre-state (probe over `examples/chord/{basic,provider,mcp}.chord`):**
  `chord_to_scena` always returns `CanonicalScena`; `compile_scena_ir_v2`
  always raises `AttributeError` ("'CanonicalScena' object has no
  attribute 'providers'"). `chord_runner.run()` flattened this into a
  verbose-gated generic failure; `validate()` returned the flattened
  string; `debug_cli._from_chord_source` silently fabricated fallback
  envelopes (`profile_id: debug.cli.fallback`) — the fallback fired for
  **3/3 examples**, proving it was pure D-6 masking, not a compatibility
  path for metadata-less inputs (the fallback's code comment was false).
- **Changes:**
  - `chord_runner.py::run()` — failure result and log now carry
    exception identity (`{type}: {message}`); the failure is logged
    **unconditionally** (previously verbose-gated silence).
  - `chord_runner.py::validate()` — returns `{type}: {message}`.
  - `debug_cli.py::_from_chord_source()` — silent fallback try/except
    removed; compiler-v2 failures propagate as failures.
    `_fallback_scena_envelope` / `_fallback_runtime_envelope` are
    retained but now uncalled (retirement not authorised under R-A;
    recorded as orphaned helpers).
- **Empirical post-state:** `run()` → failure result with
  `AttributeError: ...` logged unconditionally; `validate()` →
  `(False, "AttributeError: ...")`; `_from_chord_source` raises for all
  three examples.
- **Consumers checked:** `main.py` validate prints
  `[chorais.validation_error]` (contract unchanged);
  governance-analyze reports `result.status`; `debug_plan` already
  propagated exceptions; debugger tests exercise only the
  assembly-payload path (unchanged).
- **Verification:** 70 passed (six direct CLI suites) + 78 passed
  (validate/scena/mvp CLI suites) = 148 total, 0 failures.
- **Ruling expectation met:** the previously-masked V2 failure now
  surfaces visibly on the run path, as the ruling intended. AF-7
  disposition remains open for a future tranche.

#### 14.6 Pre-R-D evidence snapshot checkpoint — PAUSED UNDER M-S7 (2026-09-28)

Checkpoint inserted per the tech-lead sequencing adjustment ("Move R-C
ahead of R-A(c). Insert a pre-R-D evidence snapshot checkpoint.").
Purpose: verify the R-D premise that the discarded `ChorusEffectiveIR`
computation has no real consumer before executing R-D. Every grep below
was paginated to its final page (grep tool reports 20 matches per page;
no "more matches" remained) — incomplete-page evidence is not recorded
here.

**Evidence A — `build_chorus_effective_ir` (producer,
`chord/ir/effective_builder.py:2443`):**
- Production callers: exactly one — the discarded statement at
  `:3084–3085` inside `build_scena_effective_ir`
  (`if run_chorus_ir is not None: self.build_chorus_effective_ir(run_chorus_ir)`);
  the return value is not bound.
- Test callers (direct, on their own builders): ~15 unit files
  (x562–x566 family, x563, x564, x573, x577, x577a,
  test_chorus_effective_ir, test_chorus_ir_literals,
  test_ir_effective_builder). Unaffected by removal of the discarded
  call site.
- Return-value consumers in production: **zero**.

**Evidence B — `build_chorus_canonical` (type-level consumer,
`chorais/runtime/orchestration/chorus_core.py:284–294`, param
`chorus: ChorusEffectiveIR`):**
- Production surface is definition + re-export
  (`orchestration_surface_compatibility.py:40–48`) + `__all__` entries
  + lazy `__getattr__` fallbacks only.
- Invocation sites: every `build_chorus_canonical(` match in the tree
  (6 grep pages, ~114 matches) is in `tests/`. **Zero production
  invocations.** (Namesakes `build_chorus_canonical_hash_*` /
  `build_chorus_canonical_form` consume `ChorusCanonical`, not
  `ChorusEffectiveIR` — excluded from the count.)

**Evidence C — side effects of the discarded call:**
- `build_chorus_effective_ir` → `build_effective_assembly` per chorus
  assembly → recursively `build_effective_persona` → writes builder
  state (`governance_metadata`, boundary/federation/shim/precedence
  diagnostics) plus `governor:<chorus>` bridging when governed
  (`:2483–2490`).
- `build_scena_effective_ir` never reads `self.governance_metadata`
  after the call; the returned `ScenaEffectiveIR` embeds `run` as
  `RunChorusEffectiveIR(name, version)` only — chorus internals are
  not embedded in any returned IR.
- Cross-call read-back channel: `_capture_boundary_diagnostics`
  (:2930–2940) reads `governance_metadata["{category}:{entry_id}"]`
  with an empty-projection fallback, and `build_effective_persona`
  reads (:2213) **before** it writes (:2228) — a retained builder
  could observe a boundary-diagnostics payload difference for personas
  previously bridged via the chorus build. The only production path
  retaining a builder across `build_scena_effective_ir` is
  `cognition/registry/chord_adapter.py::compile_chord_file`
  (:140–155), which consumes returned effective IRs only, not builder
  diagnostics. `GovernanceInspector` (`chorais/cli/governance_utils.py`)
  reads `RuntimeRegistryHub.governance_metadata`, not the builder's.
  x69 golden generators construct their own builders with explicit
  build calls.
- Net: side-effect state is unread in every production flow; no
  returned-IR field changes if the call is removed.

**Evidence D — exception semantics (the ruling contradiction):**
- The discarded call raises `EffectiveIRBuilderError` (chorus
  references an assembly absent from the file, :2457–2462) and
  `GovernanceValidationError` (chorus governance-envelope resolution;
  member governance failure propagation — pinned for DIRECT builds by
  x577/x577a).
- `_resolve_scena_chorus` (:2580–2599) validates only chorus
  *existence* in the registry — not chorus internals.
- The canonical bootstrap compile path `chord_to_scena`
  (`chord/bootstrap/chord_to_scena.py:215–250`) does **not** run
  `IRValidator().validate_file`. For the default-scena back-compat
  path (chorus-only files, `:225–234`; `_generate_default_scena`
  "simply runs the first chorus"), the discarded call is therefore
  the **only** compile-time validator of chorus internals on the
  primary compile path. File-level `chorus.assemblies.*` validation
  exists in `IRValidator` (`chord/ir/validator.py`,
  `ChorusAssemblyReferenceError`) but only executes on flows that call
  `IRValidator` (linting, x142 harness, test runner) — not on
  `chord_to_scena`.
- No test pins the scena-path error behaviour (scena-flow tests use
  valid fixtures); no golden captures it.

**Contradiction recorded (M-S7):** the R-D authorisation premise is
"stop computing **discarded** ChorusEffectiveIR unless a real consumer
is discovered." The computation result has no consumers, but the *call*
is the only compile-time validator of chorus internals on the bootstrap
path (incl. chorus-only default-scena files). Removing it silently
weakens compile-time validation for that input class — an M-S9-sensitive
change the ruling did not anticipate. Execution paused; single
consolidated question issued to the tech lead (§14.6.1).

#### 14.6.1 Consolidated question to tech lead (blocking R-D item 1 only)

Q-M2.1-1 — Disposition of the discarded chorus effective-build call
(`effective_builder.py:3082–3085`), given it is the only compile-time
validator of chorus internals on the `chord_to_scena` bootstrap path:

- **Option A — remove outright** (purest "stop computing"). Chorus-internal
  defects (missing assembly refs, chorus governance failures) no longer
  fail the bootstrap compile; M-S9 justification recorded in this log.
  Risk: silent validation-surface loss on chorus-only files.
- **Option B — keep as validation-only guard.** Contradicts the "stop
  computing" intent; retains the wasted computation.
- **Option C — remove the computation, hoist a minimal validation-only
  step** (chorus assembly-reference check + governance-envelope
  resolution, without building assemblies/personas or bridging
  metadata). Preserves observable failure semantics while eliminating
  the discarded computation.

**Zed recommendation: Option C** — preserves failure semantics (M-S9
aligned) and achieves the compute-elimination intent; strictly cheaper
than the current full chorus build. Option A is acceptable only if the
tech lead judges chorus-internal compile-time validation on the
bootstrap path redundant — that redundancy is NOT evidenced in this
snapshot.

#### 14.6.2 Tech-lead ruling — Q-M2.1-1 (recorded verbatim, 2026-09-28)

> My ruling is Option C.
>
> **Q-M2.1-1 — ChorusEffectiveIR Disposition**
>
> **Decision: Option C APPROVED**
>
> **Reasoning**
>
> The new evidence changes the situation materially.
>
> When I approved R-D, my assumption was:
>
> ```
> Computed
> → Discarded
> → No consumers
> ```
>
> However M.2.1A uncovered something more subtle:
>
> ```
> Return value: dead
> Validation side effects: live
> ```
>
> The key finding is that the discarded call is still acting as a validator
> by raising `EffectiveIRBuilderError` / `GovernanceValidationError` for
> chorus-internal failures before execution proceeds.
>
> That means the computation itself is dead, but the validation path is not.
>
> Under M-S9 (**No Silent Semantic Degradation**), removing the call
> entirely would silently weaken compile-time validation behaviour without
> an explicit replacement. That would be architecturally inconsistent with
> the purpose of M-S9.
>
> **Why Not Option A?** — Rejected because it produces: less validation,
> same functionality, no user-visible indication. That is a reduction in
> correctness guarantees. Nothing in the evidence suggests those guarantees
> are redundant. Therefore A would create semantic weakening.
>
> **Why Not Option B?** — Rejected because it preserves the waste we are
> trying to remove. M.2.1 has already proven: result object unused,
> consumers: none. Keeping the full build merely to obtain exceptions is
> the wrong abstraction.
>
> **Approved Direction: Compute less, Validate explicitly.**
>
> Introduce a validation-only path that covers the currently-observed
> failure semantics. Preserve assembly-reference validation,
> governance-envelope validation, member-governance propagation
> validation, and any other exception-producing checks that are currently
> exercised solely through the discarded build.
>
> Remove full `ChorusEffectiveIR` construction, unused metadata bridging,
> unused Effective object creation, unused return-path logic.
>
> **Governance Classification:**
>
> ```
> R-D.1 Amendment
> Original intent:  eliminate accidental computation
> New evidence:     accidental computation also carried
>                   implicit validation semantics
> Ratified action:  extract validation semantics,
>                   remove accidental computation
> Classification:   M-S9 compliant
> ```
>
> **Validation Requirement** — Before closure of R-D item 1: add a
> targeted contract test confirming:
>
> ```
> Invalid chorus assembly references still fail
> Invalid governance envelope resolution still fail
> Member governance propagation failures still fail
> ```
>
> and explicitly record:
>
> ```
> Validation behaviour preserved
> Effective object generation removed
> ```
>
> This should appear in the R-D evidence package.
>
> **Authorisation**
>
> ```
> Q-M2.1-1: Option C APPROVED
> R-D execution: UNBLOCKED
> ```
>
> Proceed with the validation-preserving extraction approach. The
> architectural lesson here is exactly why the M.2.1A checkpoint was
> worthwhile: what initially appeared to be a dead computed object turned
> out to be an accidental validation surface. We should keep the
> validation and retire the accident.

**Other R-D items — evidence status (not blocked):**
- Retire test-only `build_effective_persona_with_inheritance`
  (`chord/ir/inheritance.py:154`): consumer-complete — sole consumer is
  `tests/unit/test_persona_inheritance_compatibility.py` (19 matches,
  single file); no production callers; `__all__` entry at :257.
- Mirror consolidation (11 mirrors, `types.py:865–920`, SotU §12 P4)
  and the `EffectiveAssemblyIR` → `AssemblyEffectiveIR` rename (9
  production consumers known): full consumer greps to be executed at
  R-D execution time under M-S8.

### 14.7 R-D Item 1 execution — validation-preserving chorus-semantics extraction

Status: **PAUSED under M-S7** before any code mutation. Ruling §14.6.2 recorded
verbatim; implementation design (Design Z) was prepared, but fidelity evidence
gathered during implementation preparation exposed a contradiction between two
clauses of the ruling. Consolidated question **Q-M2.1-2** issued (§14.7.1).
No grammar, IR, builder, or test mutations have been made for R-D item 1.

#### 14.7.1 Consolidated question to tech lead — Q-M2.1-2 (blocking R-D item 1 only)

**New evidence — exception-producing checks in the discarded call chain.**
Implementation preparation required a complete raise-path inventory of
`build_chorus_effective_ir` (called discarded at `effective_builder.py:3084–3085`).
Beyond the two families named in §14.6 evidence (`EffectiveIRBuilderError`,
`GovernanceValidationError`), the discarded chain executes these additional
exception-producing checks for chorus-member assemblies on the bootstrap path:

| Raise family | Source | Preservable without Effective objects? |
|---|---|---|
| `UnknownAliasReferenceError`, `UnknownNameVersionRefError` | `resolve_uses` (:1331–1343), `resolve_node_using` (:1366–1381) | Yes |
| `MetadataPropagationError` | `_apply_metadata_propagation_rules` (:1464) via `_propagate_metadata_for_node` | Yes |
| `InvalidReferencePathError`, `ReferenceToNonValueError`, `UnknownReferenceResolutionError` | `_resolve_reference` (:1574–1617) during node/input value resolution | Yes |
| `UnknownGraphNodeError`, `UnknownEventRouteTargetError`, `UnknownErrorRouteTargetError`, `InvalidEventRouteNameError`, `GraphCycleError`, `NodeReadinessError` | `GraphNormalizer.normalize(strict_connectivity=False)` (:368–394) via `build_effective_assembly:2440` | **No — requires a constructed `EffectiveAssemblyIR`** |

Backstop analysis: no other production path validates chorus-member assembly
graphs. `GraphNormalizer`'s only production caller is `build_effective_assembly`
(reached from the chorus loop and `chord/upgrade/minor_to_major.py:134–139`, a
separate upgrade flow); `chord_to_scena` skips `IRValidator`; chorus assemblies
never execute in either chain. No test pins graph-family raises through
`build_chorus_effective_ir` (they are pinned directly against `GraphNormalizer`
in `tests/unit/test_ir_normalizer.py` only).

**Contradiction (M-S7):** the §14.6.2 removal list says remove *"unused
Effective object creation"*, while the preservation catch-all (*"any other
exception-producing checks that are currently exercised solely through the
discarded build"*) structurally includes graph-structure validation — which
cannot run without constructing `EffectiveAssemblyIR`. The two clauses conflict
for the graph family. Value-resolution raises are preservable without objects
and are included in both options below (amending the earlier Design Z sketch,
which had excluded them).

**Q-M2.1-2 — Preservation scope for graph-structure validation on the chorus
bootstrap path:**

- **Option A — Full raise fidelity (Zed recommendation).**
  `_validate_chorus_semantics` performs the assembly-reference loop (exact
  message, `EffectiveIRBuilderError`) then calls the existing
  `build_effective_assembly(assembly_ir)` per assembly **and discards the
  result**, then resolves the chorus governance envelope last (order-faithful).
  Every raise path in the member chain is preserved *by construction* — no
  raise-drift risk, near-zero new code, single shared helper extraction
  (`_chorus_governance_inputs`, used by both builder and validation per M-R3).
  Removed: `ChorusEffectiveIR` construction, `governor:<chorus>` bridge,
  return path. Per-assembly Effective objects are created but are *consumed*
  by validation (GraphNormalizer input) — hence not "unused"; this reading
  harmonises both ruling clauses. Compute cost identical to today (no
  regression); savings strictly limited to chorus-level construction/bridge/return.
- **Option B — Categorical retirement of graph-structure checks on this path.**
  Validation path = resolve_uses/node resolution + member persona/cluster
  builds + merge/propagate + `_build_resolution_context` + value resolution +
  assembly/chorus governance envelopes (all raise paths above the graph row in
  the table). GraphNormalizer family retires from bootstrap compile with a
  recorded M-S9 justification (no backstop exists for chorus-member assembly
  graphs). Larger diff (three helper extractions + `_validate_assembly_semantics`);
  real compute reduction; explicit narrowing of the bootstrap validation surface.

**Zed recommendation: Option A** — maximal preservation at today's exact cost,
smallest diff, zero drift risk. Option B is available if the tech lead judges
bootstrap graph-structure enforcement for never-executing chorus assemblies to
be dead-weight worth retiring. Either way the §14.6.2 contract-test pins
(missing assembly ref / chorus governance / member persona governance
propagation) apply unchanged.

#### 14.7.2 Tech-lead ruling — Q-M2.1-2 (recorded verbatim, 2026-09-28)

> My ruling is Option A.
>
> Not because I prefer the extra computation, but because the newly
> discovered evidence changes the classification.
>
> **Q-M2.1-2 — Graph Validation Preservation**
>
> **Decision: Option A APPROVED**
>
> **Reasoning**
>
> The critical new finding is: GraphNormalizer validation is not redundant,
> and more importantly, has no alternate production path.
>
> From the evidence:
>
> ```
> chorus-member assembly graph validation currently occurs through
>   the discarded build path
> no replacement validator exists
> no production backstop exists
> no consumer elsewhere performs equivalent graph validation
> ```
>
> Therefore the graph-validation family is not accidental behaviour.
>
> It is hidden behaviour.
>
> That distinction matters.
>
> **M-S9 Interpretation** — The earlier ruling contained two intentions:
>
> ```
> 1. Eliminate accidental computation
> 2. Preserve validation semantics
> ```
>
> The new inventory proves those goals cannot both be achieved completely.
> When that happens:
>
> ```
> Correctness wins over optimisation. Always.
> ```
>
> Under M-S9, removing graph validation would create: accepted program →
> previously rejected program, with no user-visible governance decision.
> That is precisely the class of semantic weakening we just prohibited.
> Therefore Option B is rejected.
>
> **Refined Classification** — The original label "unused Effective object
> creation" is now too broad. The evidence demonstrates two categories:
>
> ```
> Category 1: ChorusEffectiveIR return object
>   Result: dead, no consumers. Safe to retire.
>
> Category 2: EffectiveAssemblyIR construction inside validation flow
>   Result: validation carrier. Not dead. Not accidental.
>   Currently required for graph validation.
>   Must remain until a cheaper validation mechanism exists.
> ```
>
> **Approved Implementation** — Implement the validation helper exactly as
> proposed: `_validate_chorus_semantics(...)` with:
>
> ```
> Preserve
>   assembly-reference validation
>   governance validation
>   metadata propagation validation
>   value-resolution validation
>   graph-normalisation validation
>   route validation
>   readiness validation
>   cycle validation
>   — all existing raise behaviour.
>
> Remove
>   ChorusEffectiveIR aggregate construction
>   governor: bridge creation
>   unused return object creation
>   unused returned-value flows
> ```
>
> **Governance Record:**
>
> ```
> R-D.1 Amendment 2
> New discovery: graph validation is carried by the
>   EffectiveAssemblyIR construction path.
> Finding: EffectiveAssemblyIR creation is not purely accidental;
>   it is currently the validation carrier for chorus-member
>   assembly graph correctness.
> Ruling: preserve full raise fidelity.
> Classification: validation semantics retained.
>   ChorusEffectiveIR retirement continues.
> ```
>
> **Future Direction** — Add this note to the deferred register:
>
> ```
> Future optimisation candidate:
>   Extract GraphNormalizer validation into an explicit validation
>   surface so graph correctness does not require full
>   EffectiveAssemblyIR construction.
>   Not required for M.2.1.
> ```
>
> **Authorisation**
>
> ```
> Q-M2.1-2: Option A APPROVED
> Preserve all observed raise paths.
> Retire ChorusEffectiveIR.
> Retain EffectiveAssemblyIR construction where required for validation.
> R-D item 1: UNBLOCKED.
> ```
>
> The important architectural takeaway is that M.2.1 has now discovered a
> second example of a hidden semantic surface, after the on_error → always
> defect. In both cases the correct response is the same: make the behaviour
> explicit, then optimise — not optimise first, discover semantic loss later.

### 14.8 R-D Item 1 execution record (Option A implemented)

**Implementation** (`chord/ir/effective_builder.py`):

1. `_resolve_chorus_assembly_ref(chorus_ir, alias, ref)` — shared chorus→assembly
   reference resolution (builder + validation path); raises `EffectiveIRBuilderError`
   with the exact canonical message. M-R3 anti-drift helper.
2. `_chorus_governance_inputs(chorus_ir)` — shared chorus governance inputs
   `(inline_blocks, metadata_values)`; raw chorus metadata values (deep-copied),
   used by both `build_chorus_effective_ir` and the validation path. M-R3 helper.
3. `_validate_chorus_semantics(chorus_ir)` — validation-only path: assembly-ref
   loop → per-assembly `build_effective_assembly(assembly_ir)` **discarded**
   (full raise fidelity by construction: uses/node resolution, member
   governance propagation, metadata propagation, value resolution, and the
   full GraphNormalizer family — edge/route node existence, event-route names,
   cycles, node readiness) → chorus governance envelope resolution LAST
   (order-faithful). No `ChorusEffectiveIR` construction, no `governor:<chorus>`
   bridge, no return path.
4. Call site (`build_scena_effective_ir`) rewired:
   `self.build_chorus_effective_ir(run_chorus_ir)` →
   `self._validate_chorus_semantics(run_chorus_ir)`. `run_key` lookup and
   `if run_chorus_ir is not None:` guard unchanged.
5. `build_chorus_effective_ir` retained (full-build surface, test-consumed;
   zero remaining production callers — recorded in R-D evidence), docstring
   annotated with the R-D.1 bootstrap-path note.

**Contract tests** (`tests/test_hitl_3_batch_m_chorus_validation_contract.py`,
7 pins, all green) — record *"Validation behaviour preserved / Effective object
generation removed"*:

| Pin | Asserts |
|---|---|
| valid chorus file | `build_scena_effective_ir` succeeds (positive control) |
| missing assembly ref | `EffectiveIRBuilderError`, exact canonical message |
| chorus governance failure (`use profile "missing@1.0"`) | `GovernanceValidationError`, `governance.profile.unknown_reference`, `profile_ref=missing@1.0` |
| member persona governance propagation (`profile: "missing@1.0"` persona used by member assembly node) | `GovernanceValidationError`, same code/profile_ref — raised through the validation path's member build |
| member assembly graph structure (`ghost -> nowhere` edge) | `UnknownGraphNodeError`, exact message (Q-M2.1-2 preservation pin) |
| governed chorus retirement | `governor:MainSuite@1.0` NOT in `builder.governance_metadata` after bootstrap build — pin premise verified non-vacuous (full build DOES write the key; probe recorded below) |
| bootstrap end-to-end | `chord_to_scena` raises `ChordIRError` with `__cause__` `EffectiveIRBuilderError` and the canonical message |

**Pin-premise probe** (retirement pin non-vacuity): governed-chorus fixture
(`use profile "chorais@1.0"`) through the full `build_chorus_effective_ir`
writes `governance_metadata` key `governor:MainSuite@1.0`; the validation path
writes no chorus-level key. Evidence recorded for the R-D evidence package.

**Targeted verification (all green):**

- Contract tests (new): 7/7
- Builder/chorus/scena/bootstrap suites (19 files incl. `test_ir_effective_builder.py`,
  `_e2e`, `_filters`, `_x814_fix`, chorus effective/literals, x563/x565/x566/x573,
  x577a/x577, x5520 default-scena, x5410a/b/c bootstrap, ingestion normalisation):
  247 passed + 5 subtests
- x142 examples harness + xm7 full-system validation: 19 passed + 12 subtests
- Upgrade path (`test_minor_to_major_upgrade.py`, `test_expansion_regression_suite.py`):
  23 passed (other production consumer of `build_effective_assembly` intact)

**R-D.1 classification (final):** validation semantics retained;
`ChorusEffectiveIR` retirement continues; per-assembly `EffectiveAssemblyIR`
construction retained as validation carrier. Deferred-register note added:
future optimisation candidate — extract GraphNormalizer validation into an
explicit validation surface so graph correctness does not require full
`EffectiveAssemblyIR` construction (not required for M.2.1).

### 14.9 R-D item (b) — retirement of test-only inheritance producer

**Scope executed:** whole-module retirement (scope note below).

- Deleted `chord/ir/inheritance.py` (`build_effective_persona_with_inheritance`,
  `InheritanceRegistry`, `InheritanceResult`, `InheritanceError` family,
  private helpers, `__all__`).
- Deleted sole consumer `tests/unit/test_persona_inheritance_compatibility.py`.

**M-S8 evidence (re-verified at execution time):** repo-wide consumer analysis
shows the *entire module* is consumed solely by the retired test file —
`from chord.ir.inheritance import ...` appears in exactly one file (that test).
All other `inheritance` matches in the tree are the unrelated
`persona_ir.inheritance` / `inheritance_traces` **field** surfaces
(`chord/ir/builder.py:403`, `chord/ir/raising.py:110`,
`chord/ir/effective_builder.py:2264`, `chorais/runtime/hydration.py`) — not
module imports. No `chord/ir/__init__.py` re-export surface exists (namespace
package).

**Scope note (transparency):** the sanctioned item named the function + `__all__`
entry + test file. The same consumer evidence proves every residual module
surface (registry, errors, result type) was consumed only by the retired test;
deleting the module whole avoids leaving a known-dead surface (Batch M
principle). Recorded here as part of the R-D(b) disposition.

**Verification:** `test_ir_effective_builder.py` + `_e2e` — 64 passed.
Repo-wide grep for retired names: zero remaining references.

### 14.10 R-D item (a) — mirror-family consolidation (aliases)

**Scope executed:** the 11 mirror dataclasses in `chord/ir/types.py`
(`ResourceCategoryEffectiveIR`, `ResourcesEffectiveIR`,
`ProviderConfigEffectiveIR`, `MemoryConfigEffectiveIR`, `SafetyEffectiveIR`,
`IngressEntryEffectiveIR`, `IngressEffectiveIR`, `AllowEffectiveIR`,
`DenyEffectiveIR`, `RegistryOverlayEffectiveIR`, `RunChorusEffectiveIR`)
replaced with direct aliases to their authored twins
(`= ResourceCategoryIR`, `= ResourcesIR`, … `= RunChorusIR`), with an R-D
P4.2 / M-R3 comment block: one implementation, one authority; runtime reads
these surfaces value-level through `ScenaEffectiveIR`, so no behavioural
change.

**Evidence basis (pre-verified):** §2.11 of
`docs/design/ir/canonicality-matrix.md` — all 11 pairs field-identical,
both sides `slots=True`; `ScenaEffectiveIR` field defaults construct via
the alias names, which remain valid since aliases bind the same classes.

**Verification (all green):**

- `py_compile chord/ir/types.py` — OK
- Contract ×2 + 17 builder/chorus/scena/bootstrap unit suites: 247 passed
  (+5 subtests) — matches §14.8 baseline exactly
- Upgrade + examples harness + xm7 full-system: 31 passed (+12 subtests)
- Hydration suites (12 files: k/i runtime hydration + cli + diagnostics +
  execution envelope + validation + provider contract + sdk golden files +
  provenance/natos/sdk-versioning units): 306 passed
- `scripts/reconcile_grammar.py --check`: all guards green — persona pin 47,
  reserved words 104, mapKey 92, colon 79/79, orphans none, heredoc parity.
  Single informational warning (G4 `\\\\` escape literal not in EBNF) is
  pre-existing, present at M.1 final guard run (session-log line 1363).

**Net effect:** 11 duplicate IR class definitions eliminated; alias names
preserved for compatibility (no consumer rename required for this item).

### 14.11 R-D item (c) — rename `EffectiveAssemblyIR` → `AssemblyEffectiveIR`

**M-S8 evidence (gathered before mutation):**

- Definition site: `chord/ir/types.py` (formerly `:533`).
- Consumer inventory (repo-wide, excluding `.venv`/`__pycache__`/`archive/`):
  **69 files** — ~30 production (runtime, execution, expansion, upgrade,
  emitter, lowering, normalizer, cli_helpers, ir) + ~39 test files.
  Key production consumers: `chorais/runtime/{assembly_executor,context,
  execution_engine}.py`, `chorais/execution/{engine,sync_engine,error_router,
  signal_manager,hook_manager,event_router}.py`, `chord/ir/effective_builder.py`,
  `chord/ir/normalizer.py`, `chord/expansion/engine.py`,
  `chord/upgrade/minor_to_major.py`, `chord/emitter/common.py`,
  `chord/lowering/inheritance_{inspector,sanity}.py`,
  `chord/cli_helpers/inheritance_formatter.py`.
  (Supersedes the earlier ~8-file estimate; `orchestration_surface_compatibility.py`
  from the pre-compaction note no longer exists by that name — the grep is the
  authoritative inventory.)
- Collision check: `AssemblyEffectiveIR` had **zero** prior references.
- Substring safety: no prefix/suffix superstring tokens (`XEffectiveAssemblyIR`
  / `EffectiveAssemblyIRY`) — mechanical global replace is unambiguous.
- Non-py runtime surfaces: none (only `graphify-out/` derived cache artefacts).

**Mutation executed:** mechanical global rename across all `.py` files
(excluding `.venv`, `__pycache__`, `archive/`). Post-rename repo grep for the
old name: **0 references**. Rationale (R-D): the Effective-prefixed name
mis-suggested this type is part of the EffectiveIR resolution layer; it is in
fact the per-assembly lowered/effective bundle consumed by Chain A execution —
`AssemblyEffectiveIR` states ownership and lifecycle position correctly.

**Verification (all green):**

- `compileall -q chord chorais cognition scripts` — OK
- Full sweep: `tests/unit/` (complete tree) + Batch-M contract tests ×3
  (transition-mapping, chorus-validation, provider) + Batch K/I hydration,
  CLI, diagnostics, execution-envelope, validation suites + `tests/examples/`
  + xm7 full-system + sdk golden files: **9732 passed, 1 skipped** (120s).
  The single skip is pre-existing.
- `scripts/reconcile_grammar.py --check` — all guards green (same single
  pre-existing informational warning as §14.10).

### 14.12 R-E — provider-surface rationalisation (scoped subset) — COMPLETE

**R-E.1 — `ProviderRegistryEntry` ≡ `ProviderRegistryRecordV1` merge.**
Field-identical (`frozen=True, slots=True`; 6 identical fields). Canonical
definition: `ProviderRegistryRecordV1` (`chorais/runtime/provider_binding_v1.py`,
versioned V1 contract lineage); `ProviderRegistryEntry` is now a re-export
alias in `chorais/runtime/provider_backed_tools.py` with an M-R3 comment.
Both public names preserved — x140 freeze surface intact, no API mutation.
No `isinstance` consumers existed. Verification: 14 provider/tool suites,
166 passed.

**R-E.2 — R3 retirement.** Dead `ProviderRegistry`
(`chorais/providers/version_negotiation.py:205`) retired per ruling, together
with the R3-entangled cluster it can exist without: `ProviderInvoker`
(hard-typed `registry: ProviderRegistry`, zero production consumers),
`get_provider_registry()`, `get_provider_invoker()`, and the module globals
`_registry`/`_invoker` (module had no `__future__` annotations — the invoker's
R3-typed annotation would break at import; leaving any of it would strand a
dead surface against M-R3). `VersionNegotiator`, enums, and capability data
classes retained (not R3). Test file `tests/phase8b9_integration_tests.py`:
R3 import names dropped; `test_provider_registry` and `test_provider_invoker`
removed; end-to-end workflow's step-5 registration + registry assertion
removed. Post-retirement: 13 pass; **3 residual failures pre-existing and
R3-unrelated** (proven: `CompatibilityStatus` was never imported — NameError
at :389; `cli_source` KeyError — cognition trace-handler result drift;
`violation != compliant` — ComplianceAuditor drift; code paths untouched by
any M.2.1 mutation; file unchanged since 2026-09-16 except this edit; M.1
user-run suite was 17,443/17,443 green, so the file sits outside governed
discovery). **Disposition question deferred to closure report** — no further
mutation taken.

**R-E.3 — R1 deprecation recorded.** `ProviderRegistry(ABC)`
(`chorais/execution/registry.py:125`) now carries an explicit
`.. deprecated:: Batch M (HITL-3, R-E)` docstring: deprecated-by-contract,
superseded by the hub-backed `chorais.providers.registry.ProviderRegistry`,
migration surface `chorais.execution.compat.provider_registry_shim`, record-only
(no runtime warning — not sanctioned). Docs side: already recorded as
"R1 deprecated-by-contract / R2 canonical" in
`docs/design/ir/state-of-the-union.md`.

**R-E.4 — dead `provider_registry` field deleted.** The field on
`ExecutablePlanBuilder` (`chorais/runtime/executable_plan.py:156`) was
populated but never read (`self.provider_registry` zero uses vs
`self.tool_registry` ×2, `self.governance_resolver` ×1). Deleted per ruling
(deletion over wiring); all 4 construction sites updated (`run_chord.py:521`,
3 × `test_executable_plan_builder_x541b.py`). Note: `RuntimeContext.
provider_registry` is a DIFFERENT, live surface — untouched. Verification:
132 passed (builder, run-chord, chord→scena, context-builder, bootstrap
suites).

### 14.13 R-G — typing amendments — COMPLETE

**R-G.1 — `ValueIR.provenance` literal typing.** Field annotation now
`Literal["authored", "derived", "injected"]` (`chord/ir/types.py`), with a
comment pinning the closed three-value set to the ratified Addendum 6
constants (which remain the authoritative values). No behavioural change
(`compare=False, repr=False` preserved).

**R-G.2 — cognition boundary contract documented.** The ratified contract —
the Cognition Engine receives Chord semantics only as `Mapping[str, Any]`
primitive payloads, never `ValueIR`/IR instances — is documented on the
re-homed codec (`chord.ir.types.value_ir_to_primitive` docstring) and at the
adapter consumption point (`cognition/registry/chord_adapter.py::_map_fields`
docstring). Changes to the boundary now require governance review.

**R-G.3 — `_value_ir_to_primitive` re-homed.** Moved from private
`chord/pipeline_v2/lowering.py:39–54` to public
`chord/ir/types.py::value_ir_to_primitive` (non-private ownership surface,
M-S8 satisfied: consumers were lowering.py itself + private import at
`cognition/registry/chord_adapter.py:17`; both now import from `chord.ir.types`).
Semantics byte-preserved (sorted map keys, dotted references, repr fallback).
The two same-named private METHOD copies inside `effective_builder.py`
(:1866/:1932 region) were NOT consolidated — not in the sanctioned R-G scope.

**R-G.4 — derived provenance tagging in the cognition/config merge.**
`EffectiveIRBuilder._merge_value` now tags its product `PROVENANCE_DERIVED`
(recursive map-merge products and collision overrides);
`merge_cognition_and_config` tags config-only insertions via the existing
Batch K helper `tag_derived`. Untouched cognition originals keep their source
provenance. Rationale: the merge is a deterministic composition (Addendum 6
derived definition — "uses merge"); the tag makes merge participation visible
to governance traceability. Behaviourally inert for equality/serialization
(`compare=False, repr=False`) and hydration (derived hydrates same as
authored); injected stripping flows unaffected.

**Verification (all green):**

- `py_compile` ×4 touched modules — OK
- Targeted: builder ×4, provenance K.5, governance metadata x563/x565/x566,
  governance merge x573/x577/x577a, pipeline_v2 lowering h1/h2, registry
  resolution/compilation/golden/dark, batch-A persona resolution, Batch-M
  contract tests ×3 — 239 passed (+5 subtests)
- Full sweep: `tests/unit/` + Batch-M contracts + Batch K/I runtime suites +
  examples + xm7 + sdk golden files — **9732 passed, 1 skipped** (identical
  to the §14.11 baseline)

### 14.14 R-H — round-trip contract DRAFT package (no enforcement) — COMPLETE

**Deliverable:** `docs/design/ir/round-trip-contract-draft.md` — status **DRAFT /
NON-BINDING / C-Q6 REVIEW REQUIRED** recorded at the top and throughout.

**Contents (the four sanctioned artefacts):**

1. **Field-survival matrix** — `ScenaEffectiveIR` families × load-bearing seams
   S4/S5/S8, with survives/transforms/drops/derived-additive classification and
   evidence anchors (carrier field lists verified at
   `hydration.py:389–448`, `canonical.py:304–414`, `runtime_classes.py:403–462`,
   `scena/ast.py:208–218`). Dominant loss seams: S5 (widest) and S8 (heaviest).
2. **Chain-join equivalence subset (proposal)** — J1–J7 (identity, stage set,
   stage config, transition structure, transition semantics, provider
   identities, origins-at-last-entry) + X-register X1–X6 of explicit permitted
   divergences (entry_stage, memory, determinism hashes, provenance graphs,
   multi-scena, safety posture) + the proposed draft rule: new carrier fields
   must be classified J or X before their transition is ratified (M-S9
   consistent). **Enforcement status: NONE** — stated in the document.
3. **Predicate mapping contract (proposal)** — stage-1 authored→canonical
   (R-C table as ratified, incl. kind-less → `"default"` never re-typed to
   `"always"`) and stage-2 canonical→executable (`_normalise_predicate`,
   goto→always convergence as ratified semantics), clauses P1–P5, `never`
   marked reserved vocabulary. Existing R-C contract pins noted; no new
   enforcement proposed.
4. **Unknown-resolution notes** — RS-U2 (stage-name collapse → defect
   candidate; uniqueness required for J2), RS-U3 (contract scoped per-scena;
   multi-scena Chain B = registered limitation X5), RS-U4 (execution/ router
   surfaces proposed seam-external), plus drafting-surfaced N1–N3 (D-10 posture,
   `never` producer, D-3 flattening vs Batch O determinism) — each with the
   specific resolution the tech lead must supply, and a §7 C-Q6 review
   checklist with a proposed enforcement sequencing (J1/J4/J5 pins first).

**Governance:** implementation authority remains withheld per C-Q6; the draft
is returned for review. No contract test, code, or IR change enforces any
clause. Mutation gate: **M.2.1 sanctioned mutations COMPLETE** (R-C, R-A(c),
R-D ×4 items, R-E ×4 items, R-G ×4 items) — M.2.1 now moves to closure
packaging; next mutation (if any) requires new authorisation.

---

### 14.15 M.2 closure ratifications (tech lead, 2026-09-28) — RECORDED

**§3.1 — R-C interpretation: APPROVED (authoritative).** Kind-less transitions
→ `CanonicalTransition.type = "default"`; **NEVER** `"always"`. Consistent with
the R-C/M-S9 rationale: the repaired defect was authored→weaker semantics;
`default` is the correct neutral canonical form. Recorded as the **authoritative
interpretation of the mapping contract** and must be included in all future
round-trip contract work. R-H draft §5.1 annotated accordingly.

**§3.2 — phase8b9 residual failures: Option (a) APPROVED.** Leave as-is;
deferred register. Classification: **Known / Pre-existing / Out-of-scope /
Deferred.** The 3 residual failures pre-date M.2.1, sit outside the governed
discovery set, and were introduced by no authorised mutation. Not repaired;
`tests/phase8b9_integration_tests.py` untouched. Added to closure report §9.

**§3.3 — XM8 re-pin: APPROVED** (retain / re-pin / advance epoch).
- Re-pin 37 stale surfaces; **prune** the `chord/ir/inheritance.py` pin
  (authorised R-D(b) deletion); advance `ir_version` `X.M.3` →
  `HITL-3-BATCH-M`; **do NOT advance `scena_version`** (schema unchanged);
  consequential re-pin of the lockdown test's own pin.
- XM8 status: **Retained · Authoritative · Rebased · Not replaced.**
- Execution status: staged — **aborted safely pre-write** on a
  manifest-hygiene discovery; see §14.16.3 / Q-M2.1-5.

**C-Q6 — round-trip contract draft: conditional approval.** The draft advances
to **formal review** (J-subset J1–J7, X-register X1–X6, predicate clauses
P1–P5, RS-U2/U3/U4) in parallel with the suite run. Contract remains
**Draft / Non-binding / Pending approval** until explicit ratification; not a
closure blocker.

**C-Q7 — user-run full suite (M-S1).** Destination
`tests/results/HITL-3/Batch-M/testsuite-M2.json`; green + clean reconciliation
⇒ **M.2 CLOSED, M.3 AUTHORISED**; round-trip contract continues as a governed
review artefact rather than a closure blocker. **Run received 2026-09-28
(15:09) — not green; M-S7 pause issued — see §14.16.**

**Tech-lead provisional determination (as issued):** M.2.0 COMPLETE · M.2.1
COMPLETE · Governance COMPLETE · Ownership Mapping COMPLETE · Effective
Consolidation COMPLETE · Provider Rationalisation (scoped) COMPLETE · Semantic
Degradation Repair COMPLETE · XM8 Reconciliation APPROVED · Round-Trip
Contract DRAFT REVIEW ONLY.

**Tech-lead observation (as issued):** the most valuable M.2 deliverables are
likely EffectiveIR classification, Chain A/B discovery, M-S9 establishment,
and the provider ownership map — expected to influence M.3 more than any
individual refactor.

---

### 14.16 C-Q7 intake & §3.3 execution status (2026-09-28) — M-S7 PAUSE

**14.16.1 — Run received.** `tests/results/HITL-3/Batch-M/testsuite-M2.json`
(2026-09-28 15:09): discovery 1,193 files · executed 17,424 · passed 17,420 ·
**failed 4** (file-level entries) · skipped 17 · 280.73s. Four clusters:

| # | Failing entry | Result | Proposed classification |
|---|---|---|---|
| 1 | `tests/mvp/test_xm8_lockdown.py` (39 subtest failures) | expected pre-re-pin lockdown state (37 sanctioned stale + 1 missing + 1 pyc drift, §14.16.3) — excluded from the C-Q7 pass criterion per §8 / M.1 precedent | resolves via §3.3 re-pin |
| 2 | `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py::test_snapshot_scena_ir_and_effective_ir_dumps_are_stable` | scena digest drift `8a09acb6…` → `a661e297…`; **ir + eff digests match their pins** | governed drift — R-C lineage (Q-M2.1-3) |
| 3 | `tests/mvp/onboarding/test_onboarding_golden_x108.py` (3 subtests) | canonical_scena_digest drift ×3; **all 3 runtime_result_digests match** | governed drift — R-C lineage (Q-M2.1-3) |
| 4 | `tests/unit/test_runtime_replay_engine_x8133.py::test_replay_canonicalization_stage_is_deterministic` | **x8133 REPRODUCED** (C-Q4 monitor fired) | evidence captured under M-S7; ruling requested (Q-M2.1-4) |

**14.16.2 — Digest-drift evidence (clusters 2+3; R-C lineage).**
- Causal surface: `examples/chord/basic.chord:36` carries authored
  `on_error Complete`; all four affected sources carry authored transitions.
- Current payloads carry the ratified canonical vocabulary (type census):
  basic.chord `{custom: 3, goto: 1, error: 1}`; example1_basic
  `{custom: 2, goto: 1}`; example2_provider_persona `{custom: 3, goto: 2}`;
  example3_scena_library `{custom: 2, goto: 1}` — authored `goto` → canonical
  `goto`, authored `on_error` → canonical `error`, replacing the pre-R-C
  degraded collapse (AF-4 reference case).
- Scope check: the fastlane **ir** digest and **eff** digest match their pins;
  all three onboarding **runtime** digests match. Drift is confined to the
  Chain-B canonical-scena artifact — exactly the layer R-C amended. No
  authored-IR, effective-IR, or runtime behaviour drift.
- Coverage gap: both surfaces are xm8-unpinned and sat outside the M.2.1
  targeted sweep; surfaced at full-suite discovery.
- Proposed re-pin values (Q-M2.1-3, four digests only):
  - fastlane scena: `a661e297f5608c701d7ee83d46fed54fcb5fef79455cb2becb78406b833b0b69`
  - example1_basic canonical: `f47d40d4f85eb3960379f6b0e292a7025fa2a54ca4cc49b4089ed2f27c743845`
  - example2_provider_persona canonical: `c10336cc890b99c9dbbfbd2b5e85a6bb047eaa82d054cded685782b91f80925b`
  - example3_scena_library canonical: `af1ae72c731d0f464beac1fd401400bf701e770dfcbe4b55d58266b662bb9825`

**14.16.3 — §3.3 re-pin: staged; aborted safely PRE-WRITE (manifest UNCHANGED).**
`xm8-repin-m21.py` executed its guard sweep and aborted on untargeted drift:
`tests/golden/__pycache__/x69_asset_generators.cpython-312.pyc` — the **only
`__pycache__` pin in the manifest** — no longer matches. It was matching at
§3.3 ruling/audit time; a later pytest run recompiled the stale cache, and
`.pyc` hashes embed source mtime/size, so the pin is inherently unstable.
The source `tests/golden/x69_asset_generators.py` remains pinned-and-matching
(unchanged). The script aborted before any write; manifest verified still
X.M.8 / locked / 405 files / ir_version X.M.3 / rebaseline object present and
untouched (it is the M.1 rebaseline record: epoch X.M.2 →
HITL-3-BATCH-M — the M.2.1 re-pin will supersede it per the M.1 overwrite
pattern when executed). The pyc
drift also explains the runner's "39 failed" lockdown aggregation (37 stale +
1 missing + 1 pyc). Lockdown test edit applied first per M.1 order (ir_version
expectation → `HITL-3-BATCH-M`); its own re-pin remains staged in the script.

**14.16.4 — x8133 evidence capture (Q-M2.1-4).** Reproduced 3×: once in the
user's full-suite run, and 2/12 in isolated `-vv` loops (traces preserved:
`x8133-cq7-repro-run3.txt`, `x8133-cq7-repro-run5.txt`; other isolated probes
green, incl. 11/11 at 1.16s). Root diverging field: **`envelope_hash`** inside
`replay_result` (`0e3fa29f…` vs `82a2508d…`) — ingress is identical
(`ingress_hash`, `live_shaping_hash`, posture, governance all equal) —
cascading into `replay_determinism_fingerprint`, `behavioral_equivalence_class`,
`golden_continuity_hash`, `golden_regeneration_hash`, and the continuity
matrix. I.e. **two in-process replays reconstruct different envelopes from
identical ingress**, stochastically (~10–17% isolated rate). Replay-engine
surfaces are xm8-pinned and matching (unchanged by M.2.1); upstream
canonicalisation surfaces changed under R-C. Per §14.5.4 the traceback is
captured under M-S7 before any disposition.

**Rulings requested (no mutation executed beyond the pre-authorised lockdown-
test epoch edit):**
- **Q-M2.1-3 (digest refresh):** authorise the four-digest re-pin above as a
governed golden refresh (R-C lineage), before/after values recorded here.
- **Q-M2.1-4 (x8133 / C-Q4):** (i) authorise bounded M-S7 diagnosis now
[recommended — a stochastic `envelope_hash` blocks deterministic C-Q7 closure
and is Batch-O substrate], (ii) defer to Batch O/M.6 accepting rerun risk, or
(iii) other.
- **Q-M2.1-5 (pyc pin hygiene):** (a) prune the `__pycache__` pin as build
residue [recommended — zero governance value, inherently unstable], (b) re-pin
as a 38th surface, or (c) investigate the recompile trigger first.

**Status:** M-S7 PAUSE (superseded — see §14.17). Rulings received and
recorded below.

### 14.17 Closure rulings — Q-M2.1-3 / Q-M2.1-4 / Q-M2.1-5 (tech lead, 2026-09-28) — RECORDED

**14.17.1 — Rulings as issued.**

**Q-M2.1-3 — Governed Digest Refresh — APPROVED.** Classification: Governed
Golden Refresh, R-C lineage. Authored semantics changed intentionally under an
approved R-C repair; the digest drift is confined to the canonical Chain-B
representation; the authored IR digest, effective IR digest, and runtime
digests all match their pins — no unexpected behavioural drift exists.
Therefore these are not regressions but the expected downstream artefacts of
an authorised semantic correction. Authorised action: refresh the four
digests (fastlane scena; example1_basic; example2_provider_persona;
example3_scena_library) using the values recorded in §14.16.2.

**Q-M2.1-4 — x8133 — Option (i) APPROVED:** bounded diagnosis authorised now.
Rationale: the failure reproduced; the reproduction rate is non-zero; the
divergent field is narrowed to `envelope_hash` while `ingress_hash`,
`live_shaping_hash`, posture, and governance remain identical — i.e. evidence
of identical inputs → divergent envelope construction inside a supposedly
deterministic replay path. No longer "suspected determinism drift": a
demonstrated determinism concern. Not deferred because C-Q7 is currently
blocked by it; better to know now whether M.2 introduced visibility or M.2
introduced causation before closing the tranche. **Scope limit** — authorised:
diagnosis, tracing, evidence gathering, root-cause isolation. NOT authorised:
replay redesign, hash redesign, envelope redesign, determinism programme
(those remain Batch O material). The question to answer: why can two
byte-identical replay inputs produce different `envelope_hash` outputs?
Nothing more. Classification: C-Q4 Investigation; bounded; read-first;
diagnosis-authorised; not a Batch O replacement.

**Q-M2.1-5 — XM8 Manifest Hygiene — Option (a) APPROVED:** prune the `.pyc`.
A pinned `__pycache__` artefact has no governance, semantic, architectural, or
language value and is by design subject to regeneration; we now have direct
evidence that it causes churn. Generated bytecode + timestamp-sensitive
metadata = unstable lock target. Approved: re-pin 37 sanctioned stale
surfaces; prune `chord/ir/inheritance.py`; prune the pyc artefact; advance
`ir_version` X.M.3 → `HITL-3-BATCH-M`; leave `scena_version` unchanged.
Expected outcome: 403 pinned / 403 matching / 0 stale / 0 missing.

**Closure state:** Q-M2.1-3 APPROVED · Q-M2.1-4 DIAGNOSIS AUTHORISED ·
Q-M2.1-5 APPROVED. Sequencing: execute Q-M2.1-3 → execute Q-M2.1-5 → run the
bounded x8133 investigation → return findings → final C-Q7 rerun.

**14.17.2 — Q-M2.1-3 EXECUTED (governed golden refresh, R-C lineage).**
Four digests refreshed to the §14.16.2 values:
- `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py:108` —
  scena `8a09acb641d801f758fcd09a685220e06740dbeea974dbdc4a127da3f1e1f4c9`
  → `a661e297f5608c701d7ee83d46fed54fcb5fef79455cb2becb78406b833b0b69`
- `ensemble/onboarding/examples/example1_basic/expected_canonical.json` —
  `4e35f413c12e8658cda54e9c413c091046b9b4df919e0278d615c64cdcffbb79` →
  `f47d40d4f85eb3960379f6b0e292a7025fa2a54ca4cc49b4089ed2f27c743845`
- `ensemble/onboarding/examples/example2_provider_persona/expected_canonical.json`
  — `f37acd1aa9eea08a0828532b7e2b6f60c9e78383155f5237ebb93b334fa32d75` →
  `c10336cc890b99c9dbbfbd2b5e85a6bb047eaa82d054cded685782b91f80925b`
- `ensemble/onboarding/examples/example3_scena_library/expected_canonical.json`
  — `aa25f0266bcab15f5b77834112598d546e4b1c8823b91786758ce87913c8a989` →
  `af1ae72c731d0f464beac1fd401400bf701e770dfcbe4b55d58266b662bb9825`
Post-refresh verification: `pytest tests/fastlane/cli_diagnostics/
test_cli_diagnostics_fastlane.py tests/mvp/onboarding/test_onboarding_golden_x108.py`
→ **8 passed, 3 subtests passed** (4.93s). Ir + eff digests and all three
runtime digests were already matching and are untouched. Recorded:
Governed Golden Refresh · R-C lineage · M-S9 compliant. Neither digest
surface is xm8-pinned (verified against the manifest pre-edit).

**14.17.3 — Q-M2.1-5 EXECUTED (§3.3 + Q-M2.1-5(a)).**
- `xm8-repin-m21.py` amended: prunes both `chord/ir/inheritance.py` and
  `tests/golden/__pycache__/x69_asset_generators.cpython-312.pyc`; the pyc
  prune asserts manifest membership only — **no file-absence assertion**
  (the file legitimately remains on disk as pytest-owned build residue);
  rebaseline authority/note/closure-note updated accordingly.
- Executed: epoch `ir_version` X.M.3 → `HITL-3-BATCH-M`; **38 re-pins** (37
  sanctioned + 1 consequential lockdown test); pruned 2; post-write
  verification **403/403 pinned files match live tree**; manifest remains
  X.M.8 / locked; `scena_version` X.M.3 deliberately NOT advanced.
- Audit: `xm8-hash-audit-post-repin-m21.txt` → **403 pinned / 403 matching /
  0 stale / 0 missing** — exactly the Q-M2.1-5 expected outcome.
- Lockdown test: `pytest tests/mvp/test_xm8_lockdown.py -q` → **3 passed,
  409 subtests passed**.
- Closure note (recorded in the manifest `rebaseline` object): "XM8 remains
  authoritative. The stale entries and two pruned entries are the direct
  result of ratified M.2.1 IR unification work (R-B/R-C/R-D/R-E/R-F/R-G)
  plus governed manifest hygiene (Q-M2.1-5(a)). No unexpected surface drift
  was detected. The manifest was updated rather than replaced."

**Status:** M-S7 pause remains in effect solely for the x8133 disposition
(Q-M2.1-4). Bounded diagnosis commencing; findings and any proposed fix will
be recorded at §14.17.4 under M-S7 before any mutation. Final C-Q7 rerun
follows the ruling on those findings.

**14.17.4 — Q-M2.1-4 EXECUTED: x8133 ROOT CAUSE ISOLATED (bounded diagnosis,
read-only).** Diagnosis authority per Q-M2.1-4 Option (i): diagnosis / tracing /
evidence / root-cause isolation only; no replay/hash/envelope redesign, no
determinism programme (Batch O material). No runtime, grammar, IR, or contract
surface was mutated.

**Root cause (single, fully evidenced): hub-construction wall-clock time leaks
into the replay identity hash chain via the governance metadata bridge.**

Chain of causation:
1. `RuntimeRegistryHub.__init__` ends with `_collect_boundary_diagnostics()`
   (`chorais/execution/hub.py:310-314, 2732-2775`), which — once per hub
   construction, for EVERY entry in EVERY category — projects a canonical
   governance shell via `project_governance_metadata(...,
   GovernanceBridgeContext(source_type="workspace", layer="runtime_registry_hub"))`
   and writes it **in place** into
   `entry.metadata_extensions["governance_contract"]` (hub.py:2774-2775).
2. `project_governance_metadata` (`chorais/execution/governance_metadata_bridge.py:111-117`)
   defaults `RegistryLifecycleMetadata.creation_timestamp/update_timestamp` to
   `datetime.now(timezone.utc)` (µs precision) when the contract carries no
   authored lifecycle map. Authored lifecycle stamps ARE honoured
   (`_parse_timestamp`, :463-472) — the defect is exclusively the `now()`
   default flowing into an identity-hashed surface.
3. The stamped dataclass enters the replay identity chain via two vectors:
   - **Vector 1 — `scena_hash`:** `build_scena_execution_envelope` hashes
     `scena_entry.metadata_extensions` (`execution_envelope.py:442` →
     `_compute_scena_hash:1525`). `_stable_meta` (:1578-1588) sorts Mappings
     but **passes non-Mapping values through untouched** — a dataclass is not
     a `Mapping`, so the stamped object flows into `canonical_hash` verbatim.
   - **Vector 2 — `registry_hash` / `bound_asset_hashes`:** every bound
     asset's `_entry_hash` (:1566-1575) hashes
     `_stable_meta(entry.metadata_extensions)` → the same stamped dataclass
     per provider/persona/pipe entry. Instrumented evidence: **24/24 entry
     hashes diverged between two stage runs** (each entry hashed twice per
     envelope build: registry assets + bound_asset_hashes).
4. `canonical_hash` normalises dataclasses field-wise; `datetime` fields go
   through `_to_utc_iso` with `timespec="seconds"`
   (`chorais/runtime/replay_contract.py:558-563`). The wall-clock stamp
   therefore behaves as a **second-granularity** value: stable within one
   wall-clock second, divergent when two hub constructions straddle a second
   boundary.
5. Probability arithmetic: the two stage calls each construct a fresh hub
   ~0.1–0.2 s apart → divergence probability ≈ stage-duration fraction → the
   observed 10–17% stochastic flake rate (instrumented loops hit divergence at
   attempts 0, 8 and 9 across runs).
6. Cascade (all consequence, no further independent nondeterminism):
   `registry_hash` (embeds scena_hash + stamped asset hashes) → `envelope_id`
   = uuid5 over `scena_hash|registry_hash|runtime_version|binding_provenance_hash`
   (:763-767) → `execution_id` = uuid5 over
   `resolved_scena_hash|timestamp_recorded`
   (`runtime_evaluator_invocation.py:949-954`) → `envelope_hash` (:769, via
   runtime metadata payload + `execution:<id>` provenance entry) →
   `determinism_fingerprint`, `behavioral_*`, golden/continuity/artifact hashes.

**Explicitly ruled out:**
- `timestamp_recorded` is pinned (`2026-05-26T13:00:00+00:00`; instrument shows
  execution metadata identical apart from the cascaded execution_id);
- `ingress_hash`, `live_shaping_hash`, `continuity_matrix_hash`,
  `replay_canonicalization_hash` are stable (identical across repro traces);
- cache-sync guards (`_sync_runtime_envelope_cache` / `_sync_runtime_replay_cache`)
  did not raise because each run is internally consistent with its own stamps;
- PYTHONHASHSEED-dependent ordering — single process, single seed; not a
  vector here.

**Causation vs visibility (the Q-M2.1-4 question): M.2 introduced visibility,
not causation.** Evidence:
- Repo history: the stamping site, the bridge, `_compute_scena_hash`, and the
  x8133 test all exist in the initial beta tree (repo has only `fd157c6` beta
  tag, `01e6b23` initial beta, `6940f6f` sutarti setup).
- XM8: `chorais/execution/hub.py`,
  `chorais/execution/governance_metadata_bridge.py`,
  `chorais/scena/execution_envelope.py`, `chorais/execution/replay_engine.py`,
  and `chorais/runtime/replay_contract.py` are ALL pinned and matching in the
  post-re-pin audit (403/403) — none was mutated by M.2.1 (the 38 sanctioned
  re-pins were other surfaces).
- The defect is probabilistic (~10–17% per stage-pair); prior full-suite runs
  did not straddle a second boundary. The C-Q7 M.2 run was the first observed
  hit.

**Evidence artefacts:** `x8133-root-cause-instrument.py` (monkeypatched
`_compute_scena_hash` / `RuntimeMetadataBuilder.build` capturing deep-copied
payloads) and `x8133-root-cause-capture.txt` (divergent capture: differing
lifecycle stamps `14:43:42.940532` vs `14:43:43.000020`, everything else
identical), alongside `x8133-cq7-repro-run3.txt` / `run5.txt`.

**Side observation (recorded for governance; OUT of bounded scope, no action
taken):** `_collect_boundary_diagnostics` unconditionally **overwrites**
`precedence_contract` AND `governance_contract` on every hub-registered entry
(hub.py:2774-2775) — authored operational contracts (workspace_id,
execution_allowed, …) are replaced by a bridge shell at hub construction.
Nothing in the replay flow reads entry-level operational governance (replay
governance is request-level), but this is a semantic-surface concern for the
governance domain, distinct from determinism. Flagged for a future governance
review; NOT part of the x8133 fix.

**Proposed fix (M-S7 — NO mutation until ruling): Option 1 — identity-hash
boundary normalisation.** Extend `_stable_meta` so that non-Mapping values
carrying a `lifecycle` dataclass with datetime `creation_timestamp`/
`update_timestamp` are normalised to a fixed sentinel for hashing (lifecycle
stamps excluded from replay identity). Closes BOTH vectors at the hashing
boundary; preserves all runtime metadata semantics (stamps remain on the
envelope for observability); honours the DRC invariant (replay must not depend
on wall-clock); touches no grammar/IR surface. Contract protection: the
existing `test_replay_canonicalization_stage_is_deterministic` becomes the
permanent guard (deterministically green post-fix); optionally pin an
additional regression test asserting two fresh hub constructions produce
identical `scena_hash`/`registry_hash`.

Rejected alternatives (recorded for the ruling):
- (2) Make the bridge stamp deterministic — hub `__init__` has no execution
  timestamp context; would also change real audit semantics of lifecycle
  stamps. Heavier; crosses into Batch O redesign territory.
- (3) Drop `governance_contract` from identity payloads wholesale — would
  discard AUTHORED lifecycle/governance semantics for entries registered after
  hub construction (e.g. `create_scena` runtime registrations); semantic
  weakening under M-S9.
- (4) Rewrite `_normalize_for_canonical_json` datetime handling — too broad;
  affects every replay golden.

**Latent Batch O items observed during diagnosis (recorded, not acted on):**
- `_normalize_for_canonical_json` `str(value)` fallback leaks memory addresses
  for unknown types (replay_contract.py:555) — latent determinism hazard.
- `_normalize_for_canonical_json` preserves list/tuple order — list-order
  nondeterminism survives canonicalisation if any producer iterates a
  set/id-keyed structure.
- `_stable_meta` sorts only two levels; deeper nesting passes through.

**Status:** M-S7 PAUSE. Awaiting tech-lead ruling on the proposed fix
(Option 1 recommended) and its fix window (M.2 closure hygiene vs Batch O).
After ruling: implement + verify (x8133 targeted suite + golden census),
then request the C-Q7 rerun to
`tests/results/HITL-3/Batch-M/testsuite-M2.json`.

**14.17.5 — Q-M2.1-4 x8133 RULING: Option 1 APPROVED (tech lead, 2026-09-28)
— RECORDED.** The ruling is recorded substantially as issued:

**Q-M2.1-4 — x8133 Ruling: Option 1 APPROVED.**

Classification:
- M.2 Closure Determinism-Hygiene Fix
- Not a Batch O redesign
- Not a replay redesign
- Not a canonicalisation redesign

Reasoning: "This is no longer a hypothetical determinism concern. You have:
root cause identified, root cause reproduced, root cause isolated, root cause
traced, root cause proven pre-existing — and, critically, the fix is narrowly
bounded."

The decisive finding is:

```
RuntimeRegistryHub construction
injects wall-clock lifecycle metadata
↓
identity hash chain includes that metadata
↓
hashes diverge
↓
replay identity diverges
```

while logical inputs remain identical. This violates the effective
determinism contract implied by the replay subsystem. The diagnosis also
establishes: **M.2 did not create the defect. M.2 exposed the defect** —
which materially changes the closure calculus.

Why not deferred to Batch O: "Normally I would. However: the root cause is
isolated. The fix is bounded. The failure blocks deterministic closure
confidence. The alternative is knowingly closing with a stochastic replay
failure. That is worse governance than applying a narrowly-scoped
correction."

Approved fix: **identity-hash boundary normalisation** via the
`_stable_meta` approach.

Approved scope: normalise lifecycle timestamps **for hashing purposes
only**. Preserve: runtime metadata, diagnostics, observability, governance
metadata, envelope contents. The timestamps may continue to exist
operationally — they must simply stop influencing deterministic identity
calculations.

Explicit constraint: the fix must not remove governance metadata, remove
`governance_contract`, remove lifecycle metadata, or change envelope
semantics. **Only hash representation may be normalised.**

Regression protection: APPROVED ("I strongly recommend it"). Create a
deterministic guard equivalent to: Fresh Hub A + Fresh Hub B, same logical
inputs → identical `scena_hash` AND identical `registry_hash`. This becomes
the permanent protection against recurrence; the existing x8133 test remains
valuable, and the new guard directly targets the root cause.

Governance record (recorded verbatim as issued):

```
x8133 Closure Determination

Root Cause:
    Wall-clock lifecycle metadata
    leaked into deterministic identity hashing.

Verdict:
    Pre-existing defect.

Batch M Role:
    Discovery and isolation.

Fix:
    Hash-boundary timestamp normalisation.

Classification:
    Determinism hygiene.
    Narrowly scoped.
    Closure-authorised.
```

Additional observation: the governance-contract overwrite behaviour
(`_collect_boundary_diagnostics` overwriting authored `governance_contract`)
"should not be addressed in M.2". Classification: **Latent governance
concern — Deferred — Batch O / future governance review.** "Separate issue.
Separate ruling. Separate tranche."

Authorisation: Q-M2.1-4 Option 1 APPROVED; additional regression guard
APPROVED. Proceed with bounded identity-hash normalisation → x8133
regression protection → verification → C-Q7 rerun. "Assuming the rerun is
green and reconciliation remains governed: M.2 CLOSED, M.3 AUTHORISED,
subject only to the final recorded closure evidence."

**Executor acknowledgement:** Zed acknowledges the ruling and commences
execution of the sanctioned fix (the ONLY authorised code mutation), the
regression guard, verification, XM8 re-pin, and the C-Q7 request.

**14.17.5 EXECUTION RECORD — Q-M2.1-4 Option 1 implemented, verified,
XM8 re-pinned (2026-09-28).**

**1. Fix implemented** — `chorais/scena/execution_envelope.py` (the only
sanctioned mutation surface):
- Added `_LIFECYCLE_HASH_SENTINEL = datetime(1970, 1, 1, tzinfo=timezone.utc)`
  (renders as `1970-01-01T00:00:00Z` in canonical JSON — auditable).
- Added `_normalise_lifecycle_stamps(value)`: duck-typed (no contract-type
  import; avoids layering cycles) — if `value` is a dataclass instance with a
  `lifecycle` attr that is itself a dataclass carrying datetime
  `creation_timestamp`/`update_timestamp`, returns
  `replace(value, lifecycle=replace(lifecycle, ...sentinel...))`;
  frozen-dataclass `replace` never mutates originals; `TypeError/ValueError`
  guard returns the value unchanged. Normalisation is UNCONDITIONAL (authored
  or hub-stamped) per the ruled clause. Other datetimes (authored
  `ScenaConfig.created_at` etc.) remain in identity by design.
- `_stable_meta` routes non-Mapping values through the normaliser.

**2. Vector-3 discovery during verification (same approved surface, second
path — recorded, then fix completed):** the first post-fix 30× loop still
diverged (canonicalization-stage payload mismatch at iteration 6). Read-only
instrumentation (`/tmp/x8133-diff.py`, `/tmp/x8133-vec2.py`,
`/tmp/x8133-vec3.py`; captures saved to `x8133-vector3-capture.txt`)
established:
- post-fix, `scena_hash` and `registry_hash` are STABLE (Vectors 1–2 closed);
- `envelope_hash` still diverged with ALL `_envelope_payload_without_sealing`
  args and results snapshot-identical — pointing at hash-input normalisation
  depth;
- full `canonical_hash` call-capture diff isolated the residual vector:
  `enforcement_decisions[0].replay_metadata.governance_contract.lifecycle
  .creation_timestamp/update_timestamp` — the SAME stamped dataclass nested
  TWO levels deep (X9 trace snapshot, `build_scena_execution_envelope`
  L586-590 → `_envelope_payload_without_sealing` L1128 `_stable_meta(item)`);
  the original shallow Mapping branch (`{k: value[k] for k in sorted(value)}`)
  sorted but never recursed, letting the stamped dataclass pass at depth.
- Every canonical_hash call pair compared: the lifecycle stamps were the ONLY
  remaining divergent fields — no new scope required; completing the approved
  fix required `_stable_meta` recursion.
- **Fix completed:** added `_stable_value(value)` — recursive normalisation
  (Mappings recursed with sorted keys; non-Mapping values routed through
  `_normalise_lifecycle_stamps` at every depth). Hash-safe: `canonical_hash`
  already re-sorts nested dicts, so deterministic inputs hash unchanged.
  `_stable_meta` remains hash-payload-only in all call sites (762, 1101,
  1122–1136, 1525, 1573); double application is idempotent.

**3. Regression guard added (ruling-approved; not XM8-pinned):**
`tests/unit/test_runtime_replay_engine_x8133.py::
test_replay_identity_hash_is_stable_across_fresh_hub_constructions` —
fresh `build_default_replay_engine_request()` Hub A + Hub B, identical
logical inputs, ~1.1 s pause guaranteeing a wall-clock second-boundary
straddle (so the test fails DETERMINISTICALLY against pre-fix behaviour,
whose flake was 10–17%) → asserts identical `scena_hash` AND identical
`registry_hash` on the reconstructed envelopes.

**4. Verification results:**
- 30× loop (new guard + `test_replay_canonicalization_stage_is_deterministic`):
  **30/30 green post-fix** (pre-fix loop failed at iteration 6) —
  `x8133-postfix-loop-30x.txt`.
- Full x8133 unit file: 12/12 passed.
- Targeted set (5 x8133 goldens, 3 governance-metadata-bridge suites,
  scena/execution/runtime envelope suites, envelope cross-check,
  runtime-replay-semantics, replay-sealing-evaluator,
  security-replay-enforcement, distributed-envelope-sealing): **259 passed**.
- Broad replay sweep (deterministic-replay-x499, canonical-replay-assertions
  x4111/x4116, oracle-cross-validation x4114, replay-independence x4114,
  canonical-replay-snapshots x4113, replay-contract-x590,
  identity-replay-x596, replay-harness-x593, replay-goldens-x599,
  distributed-replay-golden-x27, concurrent-replay-x5910,
  cognition replay envelope/runtime-integration,
  batch-D replay validation): **171 passed + 407 subtests**.
- Fastlane adjacent (sealing-x13, trace-replay, replay-inspector dark/golden,
  restart-lowering-replay-x597, replay-observability-x5919,
  cognition replay invariants, oracle-independence): **45 passed + 4
  subtests**. Fastlane hash-sensitive (determinism, no-drift, golden-pipeline,
  governance-metadata, dark-pipeline, conformance-reports): **16/16**.
- Golden census: NO unexpected reds; x8133 goldens unaffected — consistent
  with the established lifecycle-stamp masking precedent
  (`regenerate_core_hashes.py::_EPHEMERAL_KEYS`, `core_identity.py`).

**5. XM8 targeted re-pin** (`xm8-repin-x8133.py` — new script, m21 pattern;
`xm8-repin-m21.py` NOT re-run, its preconditions are consumed):
- Verified target membership + genuine staleness, re-pinned EXACTLY 1 entry:
  `chorais/scena/execution_envelope.py`.
- NO epoch advance: `scena_version` remains `X.M.3`; `ir_version` remains
  `HITL-3-BATCH-M` (fix is hash-representation only — no schema/surface
  change).
- The x8133 Closure Determination record was APPENDED into the existing
  `rebaseline` object (append, not replace — the M.2.1 record is preserved),
  including root cause, verdict (pre-existing defect; M.2 discovery and
  isolation), fix, classification, regression protection, epochs, and the
  deferred governance-contract-overwrite concern (Batch O).
- Pre-write full-tree verification passed; audit saved to
  `xm8-hash-audit-post-repin-x8133.txt`: **403 pinned / 403 matching /
  0 stale / 0 missing.**
- Lockdown test: `tests/mvp/test_xm8_lockdown.py` green (3 passed,
  409 subtests).

**Tooling-integrity note:** two instrument-script scoping bugs during
diagnosis (deepcopy vs mappingproxy; function-local bucket rebinding) were
instrument defects only — no product surface affected.

**Status:** ALL authorised M.2.1 work COMPLETE. Remaining closure gate:
C-Q7 user-run full-suite rerun to
`tests/results/HITL-3/Batch-M/testsuite-M2.json` (M-S1 — user-run; Zed does
not execute it). Green + governed reconciliation → **M.2 CLOSED,
M.3 AUTHORISED** per the ruling.

---

### 14.17.6 C-Q7 rerun received — GREEN; reconciliation clean; M.2 CLOSED (2026-09-28)

**C-Q7 rerun received (user-run, M-S1):**
`tests/results/HITL-3/Batch-M/testsuite-M2.json` — discovery 1,193 files ·
**executed 17,443 · passed 17,443 · failed 0** · skipped 17 · 269.40s ·
errors 0. **GREEN.**

**Reconciliation — clean against the recorded M.2 baseline (zero
unexplained delta):**

Pre-fix run: 1,193 files / 17,424 executed (17,420 passed + 4 failed
file-level entries). Post-fix run: 1,193 / 17,443. Delta = +19, fully
explained by the runner's failing-file aggregation semantics
(`chord/tools/chord_test_runner.py` runs each FILE via pytest and
regex-parses its summary; a failing file contributes ONE aggregated
TestResult and its passing tests are not counted):

| Previously-failing file | Per-test count | Aggregated contribution | Delta |
|---|---|---|---|
| `tests/mvp/test_xm8_lockdown.py` | 3 | 1 | +2 |
| `tests/unit/test_runtime_replay_engine_x8133.py` | 12 | 1 | +11 |
| `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` | 5 (verified live post-rerun: `5 passed in 2.61s`) | 1 | +4 |
| `tests/mvp/onboarding/test_onboarding_golden_x108.py` | 3 | 1 | +2 |
| **Total** | | | **+19** |

17,424 + 19 = 17,443 — exact match. File counts: 1,193 = 1,193 (no drift);
the +1 file vs the M.1 baseline (1,192) is the already-accounted
contract-pin additions vs the R-D(b) deleted inheritance-consumer test
file.

**Determination (standing ruling applied):** the closure gate — green
rerun reconciling cleanly against the recorded baseline — is SATISFIED.

- **M.2 CLOSED** (M.2.0 + M.2.1)
- **M.3 AUTHORISED TO COMMENCE** — Cognition Engine integration
  (unified grammar, unified IR, provider registry, cognition routing,
  model bindings, envelope surfaces, deterministic replay substrate).
  Zed awaits the M.3 opening directive before commencing M.3 work.
- C-Q4/x8133 final disposition is formally recorded at Batch M closure
  (M.6); the x8133 Closure Determination is already appended to the XM8
  manifest `rebaseline` object (§14.17.5).
- R-H round-trip contract remains DRAFT pending C-Q6 review — not a
  closure blocker.

---

## 15. Phase M.3.0 — Cognition Integration, Runtime Attachment & Capability Ownership (OPEN 2026-09-28)

**M.3 Unified Opening Directive recorded** (tech lead, 2026-09-28). Status:
M.2 CLOSED · **M.3 OPEN**. M.3 is an **ownership, attachment and
integration tranche** — not a cognition redesign tranche. Assumption
inherited from M.2: existing structures already own cognition; the
remaining problem is attachment, integration, authority, and capability
flow.

**Standing authorities inherited unchanged:** M-S8 (no rename without
ownership proof) · M-S9 (no silent semantic degradation) · C-Q1
(map-and-extend) · C-Q6 (round-trip authority).

**NEW STANDING RULE M-S10 (recorded):** before any new cognition structure
is proposed (CognitionIR, RuntimeCognitionIR, PlannerIR, RouterIR, AgentIR
or equivalent), M.3 must prove: ownership gap + attachment gap + capability
gap + no existing structure can host it. **Default assumption: extension
beats creation.**

**M.3.0 deliverable set:** `docs/design/cognition/m3-state-of-the-union.md`
· `m3-ownership-map.md` · `m3-runtime-attachment-map.md` ·
`m3-provider-authority-analysis.md` · `m3-capability-gap-register.md` ·
`m3-mutation-proposals.md` · continuous session-log updates (this §15).

**M.3.0 analyses:** (A) cognition SOTU refresh (M.0 finding → M.3 verified
state, per material finding) · (B) ownership walk: `PersonaIR.cognition` →
resolution → effective layers → PersonaModel → registry materialisation →
runtime consumption → execution (owner/consumer/adapter/derived/terminal
consumer per cognition field) · (C) runtime attachment map (RuntimeRegistryHub,
ExecutionEnvelope, RuntimeScena, PersonaModel, dispatcher, registry
projections, hydration; classify implemented/partial/orphaned/dead) ·
(D) provider authority analysis (who actually chooses providers today —
traced in implementation, not documentation) · (E) `runtime_orchestration/`
classification (live/dead/detached/future-facing/unknown, with evidence) ·
(F) CLI execution surface audit (docs/cli/cognition/, docs/cli/cognition-ui/,
`chord explain|inspect|run`, `cognition_commands.py`; documented /
implemented / invoked / bypassed) · (G) capability gap register (ownership /
attachment / contract / integration / typing / provider / runtime gaps —
classify only, no fixes) · (H) mutation readiness review.

**Mandatory reference set (review inputs):**
`docs/design/cognition/` contracts (persona, semantic, execution, tooluse,
memory, replay, envelope, enforcement, behavioural invariants, failure
modes) · `docs/cognition-engine-architecture.md` ·
`docs/cognition-engine-runtime.md` · `docs/design/chorais/cognition-*` ·
`docs/personas/` taxonomies · `docs/design/capabilities/providers/` ·
`docs/provider-integration/` · `spec/runtime/` · `docs/runtime/` ·
`docs/design/runtime/` · `docs/design/scena-execution/` ·
`docs/design/architecture/runtime_data_model.md` ·
`runtime_invariants.md` · `docs/x11-scena-execution-and-invocation-design.md`
· `governance/canonicalization/` · `governance/runtime/` ·
`governance/evaluator/` (authoritative_canonicalization_charter,
canonical_runtime_continuity_contract, behavioral_matrix_contract,
replay_contract_integration — cognition execution must not violate runtime
contracts) · M.2 findings `docs/design/ir/` (state-of-the-union,
semantic-ownership-map, canonicality-matrix, round-trip-seams,
round-trip-contract-draft) · conversation_history CIET search
(implementation vs integration/certification lineage, per R-2).

**Explicit M.3.0 prohibitions:** no CognitionIR / RuntimeCognitionIR /
PlannerIR; no provider redesign; no runtime redesign; no orchestration or
cognition deletion; no contract rewrites — without explicit approval.

**Pause requirement:** on M.3.0 completion — findings + ownership map +
capability gap register + mutation candidates produced, then **M-S7 PAUSE**
before any implementation change.

**Success criterion:** answer "where does cognition actually live today?"
— convert cognition from an assumed architecture into a proven
architecture before mutation authority is granted.

**Executor acknowledgement:** Zed acknowledges the directive, records
M-S10 as binding, and commences M.3.0 (read-only analysis; no mutations
permitted during M.3.0).

### 15.1 M.3.0 Execution Record (2026-09-28) — ANALYSIS COMPLETE, M-S7 PAUSE

**Method:** read-only analysis executed via six parallel read-only
sub-agent investigations (M.3.0-A through M.3.0-E), each returning
file:line-anchored findings; executor collated, re-verified load-bearing
anchors in the live tree, and synthesised the six deliverables. No code,
grammar, IR, registry, contract, or documentation surfaces were mutated.
No test runs (M-S1), no commits (M-S4).

**Deliverables (6/6 complete):**

1. `docs/design/cognition/m3-state-of-the-union.md` — M.3.0-A/B refresh;
   43-subpackage classification; CLI status; doc classifications; CIET
   lineage summary.
2. `docs/design/cognition/m3-ownership-map.md` — M.3.0-B ownership walk
   (H1–H8 chain, carrier table, 13 proven ambiguities, explicit answers).
3. `docs/design/cognition/m3-runtime-attachment-map.md` — M.3.0-C/E
   attachment walk, Path A/B, surface classifications, orchestration
   inventory, governance-constraint extraction (G-D/G-C/G-R/G-B).
4. `docs/design/cognition/m3-provider-authority-analysis.md` — M.3.0-D;
   15-site selection inventory; authority-chain walk; five authority
   answers; GAP-1…GAP-5; cognition-bypass verdict; doc-vs-reality table.
5. `docs/design/cognition/m3-capability-gap-register.md` — M.3.0-G;
   30 classified gaps (CG-OW/AT/CO/IN/TY/PV/RT), duplication qualifiers,
   disposition classes only.
6. `docs/design/cognition/m3-mutation-proposals.md` — M.3.0-H; ten
   mutation-readiness questions answered; MP-1…MP-10 proposed, none
   executed; sequencing recommendation; governance summary.

**Headline verdict — "where does cognition actually live today?":**
Cognition is a real, self-contained engine (facade
`cognition/engine/runtime.py:36`, ~417-LOC orchestrator, 10 subsystems,
real LLM clients, deterministic trace hashing) with **zero live runtime
attachment**: all three inbound import modules are dead hosts; `chorais
cognition` is empirically unreachable; every executor synthesizes
`cognition={}` (`scena_executor.py:736-753`, `cluster_executor.py:150-156`,
`sutarti/engine/runtime/engine.py:1545-1554`); the sole hydration consumer
of authored cognition (`hydration.py:724-749`) is never fed in prod
(`runtime_cli.py:320` omits `persona_effective_ir`); authored cognition
reaches envelopes as hash inputs only. **Integration is an attachment
problem, not a build problem — M-S10's extension-beats-creation default is
empirically correct: every proposed attachment uses existing structures.**

**Key findings recorded:**

- **Load-bearing boundary ambiguity (H4):** two PersonaModel adapters —
  merged/lossy (`chord_adapter.py:40-50`) vs pure/lossless
  (:115-125 via ratified R-G codec `value_ir_to_primitive`, types.py:123);
  canonical boundary undecidable from code → ruling requested (MP-1).
- **Envelope/executor disconnect:** `chorais run` stops at
  `ExecutionEnvelope` and never dispatches; `exec-scena` never consumes an
  envelope; cognition reachable from neither.
- **Provider authority (M.3.0-D):** two live selection mechanisms only
  (`select_provider` `provider_runtime.py:102`; persona binding
  `persona_executor.py:623`, X.9-gated :328); no routing/policy live;
  cognition bypasses the entire provider stack (env-driven
  `cognition/provider/dispatcher.py:20-30`, no X.9); post-M.2.1 state
  verified (legacy ABC deprecated-by-contract, R3 retired, R-E unified).
- **`runtime_orchestration/` fully detached:** 45 modules / 11,347 LOC /
  8 cloned 5-layer clusters / 1,662 green tests — all simulators; ledger
  contradicts code → disposition ruling requested (MP-8).
- **Stub universe:** `cognition/engine/__init__.py` — 34
  `NotImplementedError` sites + same-named dataclasses shadowing canonical
  `engine/contracts.py`; `cognition/metadata/__init__.py:4-13` naive
  shadow implementation → reconciliation proposal (MP-3).
- **Packaging defect:** `pyproject.toml:33-36` packages.find omits
  `cognition*` → declared console scripts `cognition`/`cognition-ui`
  (:30-31) broken with ModuleNotFoundError → one-line fix proposed (MP-5).
- **M-S9 tension:** cross-file collation silently replaces authored
  cognition whole-dict, later-decl-wins, no diagnostic
  (`chord/ir/builder.py:372-401`, replacement :383-388) → diagnostic
  proposed (MP-10).
- **CIET lineage:** cognition has CEIT implementation-lineage evidence
  only; no CIET integration/certification tranche has ever exercised
  cognition attached to runtime (R-2 classification holds).
- **20 governance constraints extracted** (G-D1–D5 determinism, G-C1–C6
  canonicalization, G-R1–R5 replay, G-B1–B4 behavioural matrix) — cognition
  execution must not violate them; key tension: cognition determinism
  artifacts not yet in canonical runtime form.

**Explicit prohibitions honoured:** no CognitionIR / RuntimeCognitionIR /
PlannerIR proposed (AF-6, C-Q1 hold); no provider/runtime redesign; no
orchestration or cognition deletion; no contract rewrites; envelope zoo
explicitly deferred (R-4 in force, MP-9).

**M-S7 PAUSE — tech-lead review requested.** Mutation gate remains
CLOSED. Rulings requested on the mutation candidates in
`docs/design/cognition/m3-mutation-proposals.md`, in particular:

- **MP-1** — which PersonaModel boundary is canonical (pure path B
  recommended);
- **MP-2** — attachment shape and phasing (provider-backend seam and/or
  executor injection; envelope-hash consequences follow the governed
  digest-refresh precedent);
- **MP-4** — cognition CLI dead surfaces: retire vs wire;
- **MP-8** — `runtime_orchestration/` disposition (quarantine
  recommended);
- plus approval of the remaining proposals (MP-3, MP-5, MP-6, MP-7,
  MP-9-deferral, MP-10).

### 15.2 M.3.0 Architectural Reframing Record — Cognitive Materialisation Investigation (2026-09-29)

**Directive recorded.** The tech lead issued the M.3 ARCHITECTURAL REFRAMING: M.3 is no
longer about how cognition attaches to the runtime. Working hypothesis: *"Chord defines.
Cognition materialises. Chorais executes."* Personas are cognitive actor definitions;
clusters are cognitive processing units; arbiters are specialised adjudicative actors.
Instruction: "Do not begin with runtime attachment. Begin with cognitive materialisation."
Seven reframing questions (Q1–Q7) were assigned.

**Method.** Four parallel read-only evidence tracks (materialisation; transport; behaviour;
historical/lineage), all claims anchored file:line against the live tree (2026-09-29).
Historical negatives: reframe vocabulary ("cognitive actor", "cognitive processing unit",
"Chord defines", "cognition materialises") has ZERO hits repo-wide — it is new vocabulary,
not a recovered original statement. No `model:`/`provider:`/`tools:` field exists in any
authored cognition asset.

**New deliverable created:**
`docs/design/cognition/m3-materialisation-analysis.md` (read-only; no mutations).

**Findings (condensed; full detail with anchors in the deliverable):**

- **Q1 (Persona materialisation):** produces `PersonaModel`
  (`cognition/engine/contracts.py:19-30`) via `materialize_persona_ir`
  (`cognition/registry/chord_adapter.py:191-192`) → `PersonaDefinition.load_from_dict`
  (`cognition/persona/model.py:27-66` — which returns PersonaModel, not a PersonaDefinition;
  the wrapper `:14-24` is vestigial). Raw-IR and effective-IR paths yield different fidelities
  (behaviour/hooks/governance specs populated only on the effective path). Latent hub crash:
  `PersonaRegistry` stores dicts (`runtime_cli.py:157-161`) vs attribute access in
  `_coerce_runtime_model` (`resolve.py:277-286`). 4-field stub twin at
  `engine/__init__.py:23-29`.
- **Q2 (Cluster materialisation):** produces `ClusterModel` (`contracts.py:37-48`) via
  `materialize_cluster_ir` (`chord_adapter.py:195-196`). Fidelity defects: `persona_ids`
  always `[]` (`:141`, bound only at `cognition/cli/main.py:114-127`); weights hardcoded
  `{"base": 1.0}` (`:142`) so authored dynamic weights are inert
  (`weights/engine.py:74,120-147`); authored io_schema inert (`io/validator.py:128-178`).
- **Q3 (NATOS): NO.** NATOS declares unfilled cognition slots (`REGISTRY_PERSONA`
  `natos_envelope.py:52`; `LANGUAGE_EFFECTIVE_IR_DUMP` `:48/:189`; v2 `effective_ir`
  fragment `natos_envelope_v2.py:158-164`; Abyss TRACE `abyss.py:45`). Live path = bare
  dicts + `print()` (`cognition/cli/main.py:161-172`). Two parallel unintegrated transport
  inventions: ECE 1.0 (`cognition/e2e_envelope/`, contract chain required at
  `ece_builder.py:219-226`, zero production builders) and the deterministic hash-chained
  trace (`cognition/trace/engine.py`) — neither speaks NATOS. Both cognition CLIs dead
  (`chorais/cli/cognition_commands.py:276-283`; `chorais/cli/cognition_integration.py`).
  Packaging omits `cognition*`/`presence*` (`pyproject.toml:30-31` vs `:35-36`).
- **Q4 (Hooks/signals/events):** hooks = overlapping concept, two divergent implementations
  (cognition name-collector `hooks/runtime.py:19-168` vs live chorais executor
  `chorais/execution/hook_manager.py:21-47` + stub twin `engine/__init__.py:364-374`);
  signals = one coherent live concept (`chord/ir/types.py:304-306` →
  `signal_manager.py:17+`) plus dead `SignalBus` stub (`engine/__init__.py:407-414`);
  events = three layers, no shared type (cognition trace, chorais EventRouter
  `event_router.py:31+`, replay provenance `replay_contract.py:76-86`); convergence only at
  the chorais execution layer — cognition never sees hooks/signals.
- **Q5 (Before provider invocation):** the persona prompt dict
  (`prompt_builder/persona.py:59-100`). The engine NEVER invokes an LLM — orchestrator
  fabricates results (`orchestrator.py:174-243`; `confidence=0.5`, `dissent=False`
  `:221-231`). Only provider call sites: `cli/main.py:141` and
  `simulation/persona_scoring.py:43`. Render gap: renderer reads `query` (`render.py:9`)
  that the builder never emits → USER section renders empty.
- **Q6 (Merge point):** `PersonaPromptBuilder.build` (`persona.py:59-100`, invoked
  `orchestrator.py:192-198`) — merges context/query/weights/behaviour/memory/persona +
  governance labels only (rights NOT merged). Rights/hooks/signals/IO act as gates, not
  merged data; dual governance points (`orchestrator.py:378-399` vs
  `governance/arbiter.py:18-129` @ `engine/runtime.py:85`); veto informational only
  (`consensus/engine.py:90`); dual ranking surfaces; `determinism_seed` write-only in
  cognition (sole reader `chorais/runtime/runtime_loop_v2.py:552-560`).
- **Q7 (Drift classification): (c) intentional separation at package level + (a) incomplete
  attachment at execution level; NOT (b) abandonment.** Separation is designed
  (`cognition-engine-folder-structure.md:8-9`); nearest abandonment record is a release-scope
  deferral ("frozen but deferred", `docs/audits/rc-reconciliation/ARCHITECTURAL_TRUTHS.md:168,
  174, 177`, 2026-09-17 — itself now stale vs the live orchestrator); attachment never
  completed (zero live paths).

**CONTRADICTION FLAG (tech-lead ruling required).** The reframe hypothesis REVERSES the
recorded blueprint: "CCE is the runtime execution layer" (`persona-cognition-engine.md:8`);
Stage 2 = Persona Execution inside the engine (`:406-407`, `:565-566`);
`CognitionEngineRuntime` implements Stages 0–6 (`cognition-engine-api.md:117-161`);
"Sutarti invokes CCE as reasoning runtime component" (`cognition-engine-integration.md:11`).
The runtime lineage (`PersonaExecutor`, 2026-03-29, Branch-0 task-10) predates the blueprint
and never consumed it; CIET-2.10 locked the runtime path; the `docs/personas/` trilogy asks
the RUNTIME to build what the blueprint assigned to the engine — the two doc sets never
reference each other (mutual invisibility = drift origin). **No recorded decision ever chose
between "engine executes" and "chorais executes".** Adopting the reframe = retroactive
ratification of an unrecorded de facto architecture; must be recorded as a SUPERSEDING
DECISION (ADR vehicle). Corollaries for ruling: (i) canonical arbitration lineage (runtime
first-success vs GovernanceAuthorityArbiter vs authored arbiter cluster, currently inert);
(ii) disposition of engine Stages 2–6 + cognition CLI under a materialisation-only engine.
MP-1…MP-10 remain pending and will be re-based on these rulings.

**M-S7 PAUSE — tech-lead review requested.** Mutation gate remains CLOSED. No mutations
performed. Rulings requested on: (1) the §10 superseding decision; (2) arbitration lineage
corollary; (3) engine Stage 2–6 disposition; (4) re-baselined mutation proposals.

---

## §15.3 — M.3.1a: Cognition Lineage Resolution & Architectural Ratification (evidence complete; ADR-M3 requested)

**Date:** 2026-09-29. **Directive:** Workstream A–G evidence-gathering (read-only, no
mutations, mutation gate CLOSED) producing evidence sufficient for the tech lead to issue
**ADR-M3** deciding between blueprint / runtime / hybrid / superseding lineage.

**Method.** Four parallel read-only evidence tracks (blueprint+runtime maps; divergence
timeline; arbitration+CLI; substrate+NATOS boundary), then synthesis. Dating provenance:
git history squashed at `01e6b23` (2026-05-31); pre-squash chronology from internally dated
`conversation_history/` logs only; master audit (`docs/audit/chorais -v1-master-audit.md`)
treated as later-written reconstruction.

**Key findings per workstream:**

- **A — Blueprint Responsibility Map.** All 8 responsibilities assigned to CCE,
  incl. persona execution inside the engine (Stage 2, PCE `:406-418`), provider invocation
  inside the engine (PCE `:415`, `:431`), and "Sutarti invokes CCE" (INT `:11-12`).
  Blueprint-internal gaps: no provider-adapter class in the API surface (API `:291-302`);
  MAP's "authoritative" field map has no provider subsystem while asserting "CCE is not yet
  implemented" (MAP `:3-5`).
- **B — Runtime Responsibility Map.** All core responsibilities live in the runtime:
  persona execution 2026-03-29 (task-10 `:182-188`); arbitration/first-success 2026-03-29;
  governance 2026-04-10 (X.5.8); memory 2026-03-31→05-30 (MemoryRuntime canonical);
  provider chain X.9-gated (`persona_executor.py:328-352` → `hub.py:1770-1785` →
  `providers/adapter.py:48-55` → `provider/backend/interface.py:71-81`). Runtime never
  imports `cognition/`; zero attachment (`persona_executor.py:729`,
  `scena_executor.py:736-745` synthesizes `cognition={}`).
- **C — Divergence timeline.** Fork point 2026-07-14 (audit doc, not design doc);
  first parallel-implementation window by 2026-06-04; first contradictory ownership
  declaration 2026-09-16 (blueprint set: "not yet implemented" AND "is the runtime execution
  layer", same day the live orchestrator was committed); second 2026-09-17
  (rc-reconciliation "entirely stubbed" vs same-week git + CIET-2.9's 181 tests). Master
  audit's "two parallel lineages" (`:337-340`) = later recognition, not corroboration.
- **D — Arbitration lineage** (`m3-arbitration-lineage.md`). Three surfaces: runtime
  first-success (`cluster_executor.py:233-244`, live, production);
  `GovernanceAuthorityArbiter` (`cognition/governance/arbiter.py:18`, implemented despite
  stale docstring, cognition-side only, `evaluate_persona_output` never called; stub twin
  `engine/__init__.py:328-338`); authored Arbiter cluster (`arbiter.chord`, weights inert —
  discarded at materialisation `chord_adapter.py:142`, zero `dynamic_rules` consumers;
  passes IR validation — inertness is adapter behaviour, `chord/ir/validator.py:294-298`).
  Four ranking conventions coexist (D-M3-09). FOR(5)/AGAINST(7) recorded for the authored
  arbiter as long-term expression; verdict reserved for ADR-M3.
- **E — CLI reassessment** (`m3-cognition-cli-reassessment.md`). Evidence-weighted answer:
  the Cognition CLI is a **development/validation surface**; intentional tooling separation
  (2026-06-04 tranches, HITL-1 Batch C, maintained docs) with drift-shaped anomalies layered
  on (packaging defect MP-5; dead host modules MP-4). Six CLI-only observable artefacts
  recorded (materialised model contents, rendered prompts, LLM round-trip, truncation
  diagnostics, trace hash, arbitration metadata). Rehearsal-space reading supported
  (FOR 5 / AGAINST 5); decision reserved for ADR-M3.
- **F — Substrate classification** (`m3-experimental-substrate-classification.md`).
  Orchestrator = **12 stages** (`cognition/engine/orchestrator.py:39-50`); engine loop
  fabricates results (confidence 0.5, `:230-237`; no LLM in loop). Classifications:
  trace/metadata = canonical-within-cognition; consensus/weights/epistemic = experimental
  (live on fabricated inputs); memory/MESC/governance-arbiter/hooks/signals = parallel
  substrates (runtime equivalents live); dynamic cluster assembly = unstarted future
  feature, not a retirement candidate. "Congregational AI" framing vocabulary: zero repo
  matches (negative evidence).
- **G — NATOS boundary.** NATOS lives in the runtime package (`chorais/chorais/natos/`);
  declared-but-unfilled slots (`natos_envelope.py:48` `LANGUAGE_EFFECTIVE_IR_DUMP`, `:52`
  `REGISTRY_PERSONA`; converters with zero callers `envelope_converters.py:188-236`);
  cognition never imports natos; `CognitionSemanticPipeline.envelope` builds a plain dict
  (`execution_integration.py:247-275`). Smallest complete materialised artefact = the
  rendered persona prompt dict (`prompt_builder/persona.py:59-100` →
  `provider/render.py:7-32`); renderer reads a `query` key the builder never emits →
  USER section renders empty; the only authored concerns physically crossing the provider
  boundary are `model.cognition`/`model.config` as opaque JSON in the SYSTEM blob, whose
  enforcement semantics are simultaneously dropped (Path A relocation / Path B shape
  mismatch, `chord/ir/validator.py` io-validator no-ops). NATOS-as-transport intent:
  structurally consistent, unverifiable (UNKNOWN).

**Errata adopted (E-M3.1a-1..4):** (1) engine pipeline is 12 stages, not 13; (2) NATOS is
in the runtime package, not cognition; (3) cognition docstrings unreliable (≥14 modules
claim skeleton over live bodies) — read code, not docstrings; (4) `cognition/signals/` not
empty (validating-only dispatcher).

**Deliverables created** (all read-only evidence, in `docs/design/cognition/`):
`m3-lineage-resolution.md`, `m3-arbitration-lineage.md`,
`m3-cognition-cli-reassessment.md`, `m3-experimental-substrate-classification.md`,
`m3-superseding-decision-draft.md` (decision space BL/RL/HL/SL + evidence ledger +
ADR-M3 skeleton + standing-rule criteria; contains **no mutation proposals and no
recommendation**).

**M-S7 PAUSE — ADR-M3 requested.** The contradiction recorded in §15.2 is presented to the
tech lead as a DECISION FOR, not resolved by the executor. ADR-M3 is requested to decide:
canonical execution lineage (BL/RL/HL/SL); canonical arbitration lineage; substrate
disposition; CLI role; NATOS boundary position; documentation-truthing work order.
MP-1…MP-10 remain pending and will be re-based on the ADR-M3 ruling. Mutation gate remains
CLOSED.

---

## 15.4 — M.3.2 Execution Record: Hybrid Lineage Feasibility & Execution-Boundary Validation

**Date:** 2026-09-29. **Directive:** M.3.2 — validate or invalidate the Hybrid Lineage (HL)
interpretation before ADR-M3 is issued; evidence only; no mutations; no ADR drafting.

**Execution method.** Four evidence agents were spawned in parallel (WS A+B, WS C, WS D+E
re-run per tech-lead instruction, WS F). WS C, WS D+E and WS F completed via sub-agents.
The WS A+B agent failed twice with the executor-side error "Compaction produced an empty
summary"; per the agreed fallback, WS A and WS B evidence was gathered directly in the main
session and both deliverables were written there. All anchors in sub-agent deliverables were
re-verified by their agents; main-session anchors are marked ◆ in the documents.

**Deliverables created** (all read-only evidence, in `docs/design/cognition/`):
- `m3-hybrid-lineage-feasibility.md` — WS A adversarial stress test (HL clause table,
  flow-step validation, A1–A10, contradiction register, required FOR/AGAINST final section).
- `m3-arbitration-capability-analysis.md` — WS C (C1–C6 + arbitration-as-capability vs
  single-cluster evidence).
- `m3-execution-boundary-map.md` — WS B ownership matrix + B1–B6 (Part I), merged with the
  WS E NATOS boundary analysis E1–E7 incl. the Batch-F investigation (Part II); assembled
  from two part files which were deleted after the merge.
- `m3-cognition-cli-alignment.md` — WS D (CLI classification D1–D6).
- `m3-cognitive-topology-report.md` — WS F (F1–F6, per-surface topology table).

**Headline findings (per workstream).**

- **WS A (HL stress test):** No fatal contradiction found. 3 of 9 HL clauses supported,
  5 partially supported, 0 fatally contradicted; every partial verdict degrades on the
  cognition-executes boundary, not on Chord/Chorais/Memory/Tools ownership. Contradiction
  register: 5 major (C-1 delegation absent; C-2 envelope mismatch + EE-1.0 name collision;
  C-3 cognition executes nothing; C-4 authored semantics dropped at materialisation;
  C-5 tools unwired), 3 minor (C-6 asymmetric provider governance; C-7 no execution
  namespace; C-8 termination vocabulary), 2 recorded (C-9 assembly stage = AF-7 shadow
  fact; C-10 Chain A/B structural note).
- **Execution-flow hypothesis:** F1–F4 supported; F5 (delegation envelope) and F6
  (delegation) contradicted — the runtime `ExecutionEnvelope`
  (`chorais/chorais/runtime/envelope.py:80-201`) is scena-shaped with no query/context/
  memory/namespace fields, and EE-1.0 (`execution-envelope-contract.md:21-22,:57-87`)
  defines a second, unrelated ExecutionEnvelope wrapping CRC-1.0 (name collision across
  contract families); F7/F9 partially supported; F10/F11 contradicted (persistence is
  run_id + persona-namespace scoped, no execution namespace; RuntimeLoopV2 states
  PREPARED…SEALED/FAILED, not completed/frozen/terminated/errored; "frozen" exists as
  API-surface freeze — `runtime/api_freeze_manifest.json:1-11,:121-125` — and posture/
  ceiling governance, not a loop state).
- **WS B (boundaries):** B1 workflow execution = Chorais; B2 cognitive execution =
  Cognition, isolated (CLI/simulation only); B3 provider invocation = fragmented, dual
  surfaces with asymmetric governance (X.9-gated runtime chain vs permissive cognition
  CLI rights); B4 memory persistence = Chorais (cognition memory writes nothing);
  B5 execution flow = Chorais; B6 arbitration = fragmented (runtime first-success executes
  selection; cognition arbiter enforcement-only, persona-output path never called).
- **WS C (arbitration):** "arbiter" has had three referents (stdlib cluster asset
  2026-03-28; PCE Governance & Authority Arbiter subsystem 2026-09-16; cognitive actor
  class, Batch M reframing). Four de-facto owners for four senses; no owner of a single
  capability. Schema is capability-shaped (authority_model = 4-value dial adjudication/
  pass_through/filtering/threshold; Mediator shares the adjudication output type;
  safety_officer alone holds `can_escalate_to_arbiter: true`) while execution is
  identity-bound (no second adjudicative cluster exists; zero consumers of the rights
  family; CLI defaults `arbiter@1.0`; enforcement class named after the asset). Nine
  surfaces tabled with nine ranking conventions — **no LLM-driven or authored-weight
  adjudication is implemented anywhere**. Blueprint: consensus default + arbiter
  policy-triggered (PCE Stage 5); CIET-2.10.3 ratifies arbiter-free first-success as the
  runtime default; the cognition CLI inverts this (arbiter@1.0 default cluster).
- **WS D (CLI):** multi-label classification — Development Harness, Materialisation
  Harness, Persona Harness, Rehearsal Environment all supported; Cluster Harness partially
  supported; Detached Runtime Surface supported. M.3.1a "development/validation surface"
  conclusion corroborated, not contradicted; three new non-contradicting findings (inert
  `--envelope-version` flag on the cognition CLI; entry points present post-M.0;
  `docs/cli/` deleted since 2026-09-18).
- **WS E (NATOS):** "NATOS = transport" — supported as interchange/notation schema,
  contradicted as carriage medium (no transport code in `natos/`) and as-built on live
  paths (`chorais run` emits plain dicts on both modes, `cli/main.py:1045-1054`;
  `CLIOutputWrapper` zero live callers; H.3.4 deferral recorded
  `HITL-3-H.3.4-CLI-HANDOFF.md:139-144`). "Cognition = payload" — contradicted as-built
  (zero natos imports in cognition; pseudo-envelope plain dict
  `cognition/execution_integration.py:247-275`, `cognition_version: "8b9"`), supported as
  planned-but-unbuilt per the Batch-F record. **Batch F = "NatosEnvelope Specification &
  Implementation" (2026-09-08)**: schema, converters, wrapper, versioning, abyss schema and
  command modules built and present; the handler→converter wiring never landed (audit-time
  "Ready" claims contradicted by live plain-dict output). Abyss today = reference grammar +
  CLI tooling + governance scanning; deep storage/routing test-only.
- **WS F (topology):** all live execution paths are single-agent at the provider boundary
  (ClusterExecutor = broadcast of N independent single-agent runs + first-success
  `cluster_executor.py:65-70,:233-244`; even the cognition CLI makes one LLM call for one
  selected persona `cognition/cli/main.py:131-141`, importing the real facade `:9`). The
  language authors multi-actor cognition but no executor realises it (stdlib: 5 clusters,
  none declares a `personas` list; every surface requiring ≥2 interacting actors is inert
  in every executor). Interpretation scoring: single-agent execution 7 evidence clusters /
  0 contradicting executed behaviours; multi-actor cognition 5 / 7 exceptions (decisive
  counter: Stage-5 fabrication `orchestrator.py:200-204,:230-237`); prompt generation 6 / 4;
  cognitive-actor execution 1 / 3 decisive failures. `presence/` webui has zero cognition
  references (its "cluster" is a distributed-mesh concept — a third unrelated meaning).

**Strongest FOR HL (summary):** layered ownership matches the implementation (Chord defines;
Chorais orchestrates/executes/governs/persists; specialised engines real; materialisation
real; dual provider surfaces expected under HL; tool machinery designed into the
deterministic core — `determinism_contract.py:181-186`, frozen tool envelope fields in
`api_freeze_manifest.json:121-125`).

**Strongest AGAINST HL (summary):** delegation step absent; delegation envelope absent and
the name double-occupied (runtime scena envelope + EE-1.0 CRC wrapper; five envelope
concepts across four families with the boundary map); cognition engine does not execute
(Stage-5 fabrication; provider calls only in CLI/simulation); authored cognitive semantics
do not survive materialisation/hydration (hardcoded weights/hooks, dynamic_rules zero
consumers, MP-6); tools implemented but unwired; persistence/termination vocabulary does
not exist as hypothesised.

**Corrections recorded:** runtime modules (scena_executor et al.) live under
`chorais/chorais/runtime/`, not `chorais/chorais/execution/` (facts-bank path fix, flagged
U-7/U-B and by WS C); NATOS lives only under `chorais/chorais/natos/`.

**Status:** M.3.2 evidence phase COMPLETE; five deliverables written. **M-S7 PAUSE remains
in force; mutation gate remains CLOSED.** ADR-M3 decision requested from the tech lead:
canonical execution lineage (BL/RL/HL/SL); arbitration lineage (capability vs
single-cluster); substrate disposition; CLI role; NATOS boundary position; and the new
envelope-vocabulary question (five envelope concepts across four families, incl. the
EE-1.0 name collision) raised by this phase.

## §15.5 — M.3.3: ADR-0092 Authored — Ownership Boundaries & Cognition Delegation (2026-09-29)

**Directive received** (Authority: fig): author `docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md`
as a **ratification ADR** — not research, not a lineage choice. The ADR supersedes the BL/RL/HL/SL
decision space of `docs/design/cognition/m3-superseding-decision-draft.md` and defines authoritative
ownership, delegation, and the Chorais ↔ Cognition handoff/return contracts. Written from the five
M.3.2 deliverables plus verified M.3.x evidence only — no new investigations (per directive).

**Created:** `docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md` (Status: Ratified —
HITL-3 Batch M, M.3.3 directive, 2026-09-29). Indexed in `docs/adr/README.md` (two stale 0090/0091
link targets corrected in the same list).

**Decisions recorded (substantially as issued):**

- **Six-authority ownership model ratified:** Chord = Definition Authority (language, parsing,
  validation, lowering, EffectiveIR creation); Chorais = Workflow Execution Authority (orchestration,
  workflow execution, scheduling, routing, retries, runtime governance, execution state, persistence,
  memory coordination, execution lifecycle); Cognition = Cognitive Execution Authority (actor
  resolution, materialisation, persona/cluster construction, prompt generation, cognitive execution,
  consensus, adjudication, cognitive governance); Memory = Memory Authority (persistence, retrieval,
  policy); Tools = Tool Execution Authority (external execution, MCP integration, tool invocation);
  Governance = Governance Authority (execution constraints, admissibility, policy enforcement).
  Each list grounded with verified code anchors in the ADR's ownership table.
- **Critical architectural decision stated verbatim:** Chorais does not perform cognition. Cognition
  does not own workflow execution. Chorais orchestrates; Cognition executes cognition. A provider
  call inside Cognition does not transfer execution ownership (M.3.2 realignment recorded).
- **Delegation model defined** (the missing bridge, C-1): Stage Reached → Actor Required → Build
  Delegation Request → Delegate To Cognition → Receive Cognitive Result → Persist Result → Continue
  Workflow. Refined with envelope evidence: the delegation request is a **distinct conceptual
  contract created at the delegation point — not the scena-shaped runtime `ExecutionEnvelope`**, which
  keeps its scope unchanged; reuse of any existing envelope family as a delegation carrier is
  prohibited (C-2 class). Persistence of results remains Chorais-owned.
- **Cognition Request Contract** (semantics only, no format, no NATOS decision): execution id,
  stage id, actor reference, actor type, query, context, runtime metadata, governance metadata,
  memory references, execution parameters. Explicitly not IR types (C-Q1/AF-6; M-S10) — materialising
  them as concrete types is deferred implementation work.
- **Cognition Response Contract** (semantics only): execution id, actor reference, outputs, traces,
  metadata, governance outcomes, adjudication outcomes, memory outputs. Typed
  `CognitionExecutionResult` (`cognition/engine/contracts.py:167-177`) noted as an implementation
  candidate, not decided.
- **Arbitration decision ratified:** arbitration is a capability; arbiters are cognitive actors;
  `Arbiter@1.0` is one implementation; arbitration ≠ the runtime. Runtime arbitration (execution
  selection, Chorais-owned, CIET-2.10.3 first-success default unaffected) vs cognitive arbitration
  (adjudication/judgement, Cognition-owned) formalised as separate concerns. No rename performed
  (M-S8 respected); the capability model resolves the three-referent overload without one.
- **Cognition Deficiencies Register** (7 items, recorded-not-solved; resolution requires the
  delegation boundary first): fabricated orchestration outputs (`orchestrator.py:200-204,:230-237`);
  absent provider execution in engine (call sites only `cognition/cli/main.py:141`,
  `cognition/simulation/persona_scoring.py:43`); inert consensus; inert arbitration
  (`cognition/governance/arbiter.py:28-51` never called); unwired tools (zero construction sites,
  C-5); inert authored semantics (`chord_adapter.py:49,:54-57,:125,:142` hardcoded; MP-6); hydration
  loss (`hydration.py:900-958,:929-941`).
- **Envelope decision:** five families enumerated with scopes; (a) the **Chorais ↔ Cognition boundary
  owns the delegation contracts**; (b) a **distinct delegation contract family is required**. All five
  existing families keep their scopes; EE-1.0 name collision recorded, renaming deferred per M-S8.
- **Out of scope:** no internals redesign, no implementation details, no new investigations, no new
  IR types, no ADR-0078 ratification, no round-trip enforcement (C-Q6), no renames, no code mutation.
- **Conclusion sections:** Final Ownership Model / Final Delegation Model / Final Chorais↔Cognition
  Boundary / Final Arbitration Position / Follow-on Work Required (7 dependency-ordered items,
  none authorised by the ADR) / Consequences (positive/negative/risk).

**Governance state:** ADR-0092 establishes architecture, not implementation — **M-S7 mutation gate
remains CLOSED for code.** M-S8, M-S9, M-S10, C-Q1/AF-6 and C-Q6 remain in force for all follow-on
work. M.3.3 deliverable complete; awaiting tech-lead review of the ADR and further M.3 direction.

## §15.6 — M.3 Closure Determination & Delegation-Boundary Design Direction (2026-09-29)

**Tech-lead ruling received** (Authority: fig), recorded substantially as issued:

> ADR-0092 is sufficient to close M.3.
>
> The next meaningful work item is no longer lineage analysis.
>
> It is delegation-boundary design.

**Ruling recorded:**

- **M.3 CLOSED** — closing artefact: `docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md`
  (Ratified, 2026-09-29). M.3.0, M.3.1, M.3.1a, M.3.2 and M.3.3 constitute the complete M.3
  evidence/architecture record; no further lineage analysis is authorised.
- **Next work item:** delegation-boundary design — design of the Chorais ↔ Cognition delegation
  boundary defined conceptually by ADR-0092 (§3 Delegation Model, §4 Request Contract, §5 Response
  Contract, Envelope Decision).

**Charter-delta flag (recorded; ratification requested with the next opening directive):**

The Batch M charter (§3 item 3, §4 deliverable table) defines M.3's deliverable as the Cognition
Engine *integrated* with the unified grammar, unified IR, provider registry, cognition routing,
model bindings, envelope surfaces and the deterministic replay substrate; closure criterion 5 (§7)
requires cognition surfaces to round-trip under integration and validation. Closing M.3 on ADR-0092
alone ratifies the *architecture* and defers the *integration*. Recorded as a **tech-lead re-scoping
of the M.3 deliverable**: the integration obligation migrates from M.3 to the delegation-boundary
design (and its successor implementation work). Closure criterion 5 therefore requires amended
wording in the next opening directive — executor proposal issued in the M.3-closure report
(2026-09-29): amend criterion 5 to bind Batch M closure to the delegation boundary being
ratified at design level, with implementation chartered per the tech lead's ruling.

**Status:** M.3 CLOSED. M-S7 mutation gate remains CLOSED for code. Executor paused pending the
delegation-boundary design opening directive and the rulings requested in the M.3-closure report
(phase identity/charter amendment; integration-obligation placement; design decision granularity).

---

## 16. Phase M.4 — Delegation Boundary Design and Implementation (execution record)

### 16.1 Opening directive — M.4.0 DESIGN MODE (tech lead, 2026-09-29)

**Recorded substantially as issued** (Authority: fig):

- **Status:** ADR-0092 ratified; M.3 closed; no further lineage analysis is
  authorised. M.4 exists to design the architecture required by ADR-0092. The
  primary architectural deficiency identified by M.3.2 was: **no Chorais ↔
  Cognition delegation boundary**. ADR-0092 ratified ownership boundaries,
  delegation architecture, request semantics, response semantics, and
  arbitration separation.
- **Design mode:** M.4 starts as a DESIGN tranche. While in DESIGN mode:
  M-S7 remains active; no code mutations; no runtime mutations; no cognition
  mutations; design artefacts only. Design mode ends only when the tech lead
  explicitly authorises IMPLEMENTATION MODE via a tranche directive specifying
  scope, mutation authority, success criteria, rollback criteria, and
  validation requirements.
- **Seam obligation:** "The implementation seam does not yet exist, but MUST
  exist by the time M.4 is closed."
- **Deliverable:** `docs/design/cognition/delegation-boundary-design.md` — the
  authoritative design package for all future delegation implementation work.
  When implementation mode is triggered, use it to implement the bridge and
  boundary between Chorais and Cognition such that Chorais can pass parameters
  (such as an input query) to the cognition engine, the cognition engine
  receives and can access those parameters, runs the cognition process, and
  returns output to the Chorais execution point.
- **Workstreams:** A — delegation seam placement; B — request contract design;
  C — response contract design; D — NATOS role analysis (ruling question
  Q-M4-1: what is NATOS? Option A boundary envelope only / Option B transport
  representation / Option C inter-authority lingua franca; no predetermined
  outcome); E — envelope family analysis; F — arbitration path; G — deficiency
  mapping (map only, do not fix).
- **Primary objective:** design the authoritative Chorais → Cognition → Chorais
  delegation architecture: delegation seam, request contract, response
  contract, ownership transitions, governance transport, memory transport,
  replay treatment, determinism treatment, arbitration integration — without
  implementation.
- **First principle (compliance invariant):** "Chorais does not perform
  cognition. Cognition does not own workflow execution. Chorais orchestrates.
  Cognition executes cognition." Designs that collapse the distinction are
  non-compliant.
- **DECOR analysis required** for every major recommendation: Decisions,
  Evidence, Consequences, Options, Risks.

### 16.2 Tech-lead rulings 1–4 (recorded substantially as issued)

- **Ruling 1 — charter delta approved.** Original Batch M criterion
  "Cognition integration complete" is amended. Integration implementation
  moves forward into successor phases. ADR-0092 satisfies the architectural
  precondition for integration. Batch M closure no longer depends on
  implementation of the delegation bridge. (Applied to §7 criterion 5 below.)
- **Ruling 2 — phase renumbering approved.** M.4 Delegation Boundary Design and
  Implementation; M.5 Legacy Chord Reconciliation; M.6 Documentation &
  Examples; M.7 Contract Tests & Closure. References updated (§3, §4, §5, §6).
- **Ruling 3 — decision-package model approved.** M.4 shall analyse, compare,
  recommend. The tech lead will issue individual rulings. Do not make
  architectural choices without surfacing options.
- **Ruling 4 — NATOS participation may be resolved during M.4.** No
  predetermined outcome. Treat NATOS as an open architectural question
  (Q-M4-1).

### 16.3 Charter reference updates applied

Applied to this session log per Ruling 2 (2026-09-29): §3 charter scope items
3–7 amended/renumbered; §4 deliverables table M.3 row CLOSED, M.4 row rewritten
as delegation boundary design + implementation, M.5/M.6/M.7 rows added; §5
dependency graph re-drawn (M.3 → M.4 → M.6; M.2 → M.5 → M.6 → M.7); §6 tranche
statuses updated (M.0–M.3 CLOSED; M.4 OPEN — DESIGN MODE); §7 closure criterion
5 amended per Ruling 1.

### 16.4 Execution record — design package

- **Deliverable:** `docs/design/cognition/delegation-boundary-design.md`
  (DESIGN — decision package; non-binding until ruled).
- **Content:** decision register (D-1…D-10 + Q-M4-1, each with options
  surfaced and DECOR blocks per Ruling 3); WS A seam placement (recommended
  seam: cognitive-actor execution entry — the persona node execution boundary
  inside the Chorais runtime executors, consumed by cluster fan-out and
  assembly dispatch); WS B request contract (10-field conceptual model,
  reuse-vs-new analysis, cognition-owned contract placement D-3 — the single
  sanctioned Chorais→cognition import, NOT IR per C-Q1/AF-6/M-S10); WS C
  response contract (field ownership/lifecycle/persistence incl. replay
  metadata); WS D NATOS Q-M4-1 (recommendation: Option C at boundary
  granularity — lingua franca of authority boundaries, not internals); WS E
  five envelope families (ADR-0092 confirmations; scopes unchanged; EE-1.0
  untouched per M-S8); WS F arbitration path (runtime selection stays Chorais;
  cognitive adjudication owned by Cognition; escalation propagation options);
  governance transport (read-only envelope in; outcomes always audited out);
  memory transport (values-in-context; cognition never touches the memory
  store); replay treatment (per-delegation artefacts; replay never
  re-delegates); determinism treatment (stable-field identity, delegation
  counter — x8133 `_stable_meta` precedent, §14/§15); WS G deficiency mapping
  (7 ADR-0092 deficiencies × solved-by / enabled-by / unrelated);
  implementation-mode handoff notes; reference flow walkthrough.
- **Ruling requests issued:** Q-M4-1 (primary, named in the directive) and
  D-1…D-5, D-7, D-9, D-10; D-8 confirm-by-precedent. Design mode remains
  active until the tech lead explicitly authorises IMPLEMENTATION MODE.
- **Recorded tension:** "the seam MUST exist by the time M.4 is closed"
  (directive) vs "Batch M closure no longer depends on implementation of the
  delegation bridge" (Ruling 1). Executor reading: Ruling 1 removed the
  *additional* Batch-M-level integration requirement; M.4's own closure terms
  are set by its implementation-mode directive. Reconciliation to be confirmed
  by the tech lead when authorising implementation mode.

### 16.5 M.4.0 ruling record — Q-M4-1 and D-1…D-10 (tech lead, 2026-09-29)

**Recorded substantially as issued** (Authority: fig):

> **Q-M4-1 — NATOS Architectural Role. Ruling: APPROVED — Option C.** NATOS is
> the inter-authority lingua franca at boundary granularity. With an important
> clarification: NATOS is NOT the mandatory internal representation of every
> authority; NATOS IS the canonical representation at authority boundaries.
> Therefore: Chord ↕ NATOS ↕ Chorais; Chorais ↕ NATOS ↕ Cognition; Chorais ↕
> NATOS ↕ Memory; Chorais ↕ NATOS ↕ Tools; Chorais ↕ NATOS ↕ Governance — while
> Cognition internals may remain native. This avoids "NATOS everywhere" while
> eliminating "one custom representation per authority", which becomes
> increasingly problematic in an ECOS-scale future.
>
> **Additional clarification:** NATOS begins at delegation materialisation;
> NATOS ends at cognition boundary handling (specifically approved). Meaning:
> Boundary = NATOS; Internal Execution = native. This gives single
> representation, single schema, single contract family, single replay story,
> single persistence story — without forcing Cognition to become NATOS
> internally.
>
> **D-1 — Seam Placement. Ruling: APPROVED — persona-gated cognitive execution
> seam.** The recommendation is consistent with ADR-0092. The handoff should
> occur at: Actor Required → Actor Resolution → Delegation; not at cluster
> ownership and not at workflow ownership, because those would shift authority
> into Cognition in ways ADR-0092 explicitly disallows. Therefore Chorais owns
> orchestration, stage progression, workflow state; Cognition owns actor
> execution — exactly the separation ADR-0092 intended.
>
> **D-2 — Authored Semantics. Ruling: APPROVED — registry-resolved actor
> references.** Do not embed actor definitions into delegation payloads. The
> contract should carry the actor reference, not the fully expanded actor
> definition. This preserves authority, versioning, ownership and avoids
> payload drift.
>
> **D-3 — Contract Placement. Ruling: APPROVED — cognition/delegation/
> contracts.py, with one caveat: boundary-owned contract family.** Although
> physically resident in Cognition, it is conceptually a Boundary Contract, not
> a Cognition Internal Type. This distinction should be documented when
> implementation mode begins.
>
> **D-4 — Memory Transport. Ruling: APPROVED — values-in-context.** Stores
> remain Chorais-owned. Cognition may read, reason, suggest writes — but should
> never become the memory persistence authority. That preserves ADR-0092
> ownership.
>
> **D-5 — Governance Transport. Ruling: APPROVED — read-only governance
> envelope.** And specifically: Cognition may narrow. Cognition may annotate.
> Cognition may recommend. Cognition may NOT widen. That preserves governance
> authority ownership.
>
> **D-7 — Replay. Ruling: APPROVED — replay does not re-delegate.** This is
> crucial. Replay should replay the recorded cognitive result, not perform
> fresh cognition. Otherwise replay ceases to be replay.
>
> **D-8 — Determinism. Ruling: PROVISIONALLY APPROVED.** Direction agreed
> (stable identity; delegation counters; fresh-execution guard), but
> implementation mode should present the concrete identity lifecycle before
> final ratification. Therefore: APPROVED IN DESIGN; FINAL RATIFICATION during
> implementation review.
>
> **D-9 — Escalation. Ruling: APPROVED — audit-first, with mapping to runtime
> escalation.** This is consistent with Runtime Arbitration versus Cognitive
> Arbitration as defined in ADR-0092.
>
> **D-10 — Pseudo-envelope. Ruling: APPROVED — retire it when the delegation
> seam becomes real.** ADR-0092 already effectively obsoleted it. Implementation
> should replace it rather than preserve it.
>
> **The Recorded Tension:** I agree with your reconciliation. The apparent
> conflict evaporates when viewed correctly. Ruling 1 changed Batch M Closure;
> it did not automatically change M.4 Closure. Therefore: Batch M no longer
> requires full cognition integration; M.4 may still require delegation
> implementation depending on the implementation directive. Those are different
> scopes. So I accept the reconciliation.
>
> **What I Would Do Next:** I would not close M.4. I would issue M.4.1 — Design
> Consolidation — where Zed folds these rulings into the design package and
> produces an Implementation Readiness Package containing: final ruled
> architecture; final ruled contract family; final ruled NATOS position; final
> ruled seam placement; mutation plan; validation plan; rollback plan. Then
> wait for me to look at the implementation readiness package.

### 16.6 M.4.1 Design Consolidation — execution record (2026-09-29)

- **Design package consolidated:**
  `docs/design/cognition/delegation-boundary-design.md` — status → RULED;
  register (§1) statuses updated to ruled dispositions; rulings folded into
  §2 (D-1 handoff chain), §3 (D-2/D-3 caveats), §5 (Q-M4-1 Option C + boundary
  pairs + begins/ends clarification), §6 (D-10), §7 (D-9), §8 (D-5
  narrow/annotate/recommend/NOT-widen), §9 (D-4 read/reason/suggest-writes),
  §10 (D-7 no-re-delegation), §11 (D-8 provisional + readiness-package
  pointer); §0.4 tension marked RESOLVED; §17 ruling record added.
- **Implementation Readiness Package created:**
  `docs/design/cognition/delegation-implementation-readiness.md` — contains
  the seven directive-required components: final ruled architecture (§2);
  final ruled contract family (§3); final ruled NATOS position (§4); final
  ruled seam placement (§5); mutation plan (§6 — six ordered stages with
  per-stage authority requests + deferred individually-ruled items); validation
  plan (§7); rollback plan (§8). Additionally: §9 presents the **D-8 concrete
  identity lifecycle** for final ratification (identity inputs; exclusions;
  delegation counter; consumers; guards; failure semantics) with one open
  point — delegation-counter scope (proposed: per scena execution; alternative:
  per hub lifetime).
- **Status:** M.4 OPEN — M.4.1 executed. Design mode remains active; M-S7
  mutation gate remains CLOSED for code; no implementation performed. Executor
  paused pending tech-lead review of the Implementation Readiness Package and
  the implementation-mode directive.

### 16.7 M.4.2 Opening Directive — Implementation Surface Ownership Review (recorded substantially as issued, 2026-09-29)

> **BATCH M — M.4.2 — IMPLEMENTATION SURFACE OWNERSHIP REVIEW**
>
> **STATUS**
>
> M.4.0 Design Package complete.
>
> M.4.1 Implementation Readiness Package complete.
>
> ADR-0092 ratified.
>
> M.4 remains OPEN.
>
> Implementation Mode has NOT yet begun.
>
> M-S7 remains active.
>
> No code changes.
>
> No runtime changes.
>
> No cognition changes.
>
> Analysis only.
>
> **PURPOSE**
>
> The purpose of M.4.2 is NOT to design another bridge.
>
> The purpose is NOT to create new files.
>
> The purpose is NOT to implement.
>
> The purpose is:
>
>     determine existing ownership,
>     determine existing execution paths,
>     determine existing contract surfaces,
>     determine existing runtime entry points,
>
> and map those surfaces onto the ADR-0092 implementation plan.
>
> The implementation plan must extend existing authoritative surfaces wherever
> possible.
>
> M-S10 remains controlling: Extension beats creation. No new implementation
> surface shall be recommended until existing ownership is proven insufficient.
>
> **FIRST PRINCIPLE**
>
> We are wiring the existing Cognition Engine into Chorais.
>
> We are NOT building a replacement Cognition Engine.
> We are NOT building a parallel Cognition Engine.
> We are NOT building a second execution path.
>
> We are connecting:
>
>     Existing Chorais Runtime
>             ↕
>     Existing Cognition Runtime
>
> via the ADR-0092 delegation boundary.
>
> The bridge must be as thin as possible.
>
> The bridge must not become another runtime.
>
> **PRIMARY QUESTION**
>
> For every implementation item proposed in M.4.1 (Stage 1–6) answer:
>
>     What already owns this intent?
>
> before answering:
>
>     Where should new code be written?
>
> **WORKSTREAMS**
>
> A — Contract ownership analysis (cognition/contracts/, engine/contracts.py,
> contract docs; prove new module vs extension for the delegation contract
> family; every recommendation: Existing Owner / Existing Surface / Gap / Why
> extension is or is not sufficient).
>
> B — Cognition entry-point analysis (engine/runtime.py, orchestrator.py,
> execution_integration.py, runtime_orchestration/, cli/, provider/; what is
> the authoritative runtime entry point today; which path is production /
> simulation / tooling / abandoned; whether CognitionEngineRuntime is genuinely
> the authoritative ingress or merely the currently active ingress).
>
> C — Execution path ownership (trace Chorais → Provider and Cognition CLI →
> Engine → Provider; map against ADR-0092 delegation model; existing path
> preserved / extended / retired; ownership mapping only).
>
> D — NATOS ownership analysis (NATOS Option C ruling NOT under review — do
> not re-litigate; which existing NATOS components already own schema, kind
> registration, envelope construction, conversion, hydration, identity,
> versioning; exact surfaces to extend for DelegationRequest/DelegationResponse;
> reuse Batch-F assets or accidentally create a second NATOS representation —
> the latter prohibited).
>
> E — Duplicate intent analysis (most important workstream; review
> cognition/contracts/, crc/, e2e_envelope/, replay/, execution_integration.py,
> engine/; matrix Surface / Ownership / Status (Active, Dormant, Tooling,
> Simulation, Legacy, Unknown) / ADR-0092 relationship; flag HIGH RISK for
> every duplicate-intent candidate).
>
> F — Implementation surface review (per M.4.1 stage: Existing Owner, Existing
> Files, Recommended Target Surface, New File Required YES/NO + Why, Risk Of
> Duplication, Recommended Mutation Surface; burden of proof: mutation first,
> extension second, creation last, consistent with M-S10).
>
> G — M.5 boundary (classify every issue: A = required for bridge integration,
> B = Cognition Engine internal defect; examples expected: fabricated
> execution, inert consensus, inert arbitration, adapter hardcoding, hydration
> loss, provider wiring, authored semantics; prevent bridge implementation
> from accidentally becoming a cognition-engine rewrite).
>
> **REQUIRED DELIVERABLE**
>
>     docs/design/cognition/
>     implementation-surface-ownership-review.md
>
> plus duplicate-intent-matrix.md, cognition-entrypoint-analysis.md,
> m4-vs-m5-boundary-analysis.md; append opening/execution records to the Batch
> M session log.
>
> **SUCCESS CRITERIA** — at conclusion we must know: which files own the
> contracts; which own ingress; which own replay; which own NATOS; which own
> execution; which own provider dispatch; which own execution results; which
> own envelope construction; which own runtime integration; which own
> persistence; which own determinism; which own trace generation; which files
> are authoritative / active / tooling-only / simulation-only / dormant /
> legacy / duplicated; which should be extended; which should not be touched;
> which proposed implementation surfaces already exist; which are genuinely
> missing; which would create duplicate intent; which are required by
> ADR-0092; which belong to M.4; which identified defects belong to M.5.
>
> **REQUIRED FINAL ASSESSMENT** — matrix: Surface / Authority Owner / Current
> Status / ADR-0092 Role / Keep / Extend / Replace / Retire / Notes.
>
> **REQUIRED IMPLEMENTATION RECOMMENDATION** — for every authorised M.4 stage:
> existing authoritative surface, recommended mutation surface, new file
> required Yes/No, justification, duplicate-intent risk, governance impact,
> rollback impact. No implementation details. No code. No pseudocode. No file
> creation. Only ownership and placement analysis.
>
> **REQUIRED M.4 CONCLUSION** — authoritative owners: contract; ingress;
> replay; NATOS; execution; response; persistence; determinism; trace.
>
> **REQUIRED M.5 HANDOFF** — M.5 Candidate Work section containing only items
> that are NOT required to wire the bridge and represent internal Cognition
> Engine deficiencies or capability upgrades (expected: fabricated execution,
> absent provider execution, inert consensus, inert arbitration, adapter
> hardcoding, authored semantic activation, hydration loss, governance
> activation, tool-use activation — each justified from the analysis).
>
> **NON-GOALS** — do not redesign Cognition, NATOS, replay, governance,
> memory, providers, arbitration, contracts; no new subsystems or execution
> paths; do not assume new files are necessary; do not assume existing files
> are correct — prove ownership first.
>
> **FINAL QUESTION** — if the bridge were implemented tomorrow: what is the
> minimum set of existing authoritative surfaces that must be modified to make
> Chorais → Cognition → Chorais work correctly? The preferred answer is the
> smallest possible mutation set consistent with ADR-0092, M-S7, M-S8, M-S9,
> M-S10, C-Q1/AF-6, and the requirement that there be one bridge, one contract
> family, one ingress path, one response path, one replay path, one
> authoritative implementation.
>
> **Pause under M-S7.** No implementation. No code mutations. Ownership
> mapping only.

### 16.8 M.4.2 — execution record (2026-09-29)

- **Deliverables created (analysis only; no code mutations):**
  `docs/design/cognition/implementation-surface-ownership-review.md`
  (WS A–G, final assessment matrix, per-stage recommendations, M.4
  conclusion, M.5 handoff, final-question answer),
  `docs/design/cognition/duplicate-intent-matrix.md` (14-row matrix, 5 HIGH
  RISK flags), `docs/design/cognition/cognition-entrypoint-analysis.md`
  (WS B full), `docs/design/cognition/m4-vs-m5-boundary-analysis.md`
  (WS G full; A/B classification register of 22 items).
- **Method:** repo-wide importer censuses (`chorais/**/*.py`) for every
  candidate surface; classification derived from observed reachability.
- **Key ownership findings:**
  - Contract governance = `cognition/contracts/` — CEG 1.0 Contract Evolution
    Guards (ContractEvolutionExecutor, version/diff/compatibility/guard +
    audit logs); **dormant**, test-covered only; empty `__init__.py`; it owns
    contract-evolution governance, NOT data contracts.
  - Engine data models = `cognition/engine/contracts.py` (CCE; authoritative
    doc `docs/design/chorais/cognition-engine-api.md`); closest existing
    delegation carrier (`ExecutionContext` :76-91 already carries
    execution_id/request_id/input_payload/governance/determinism_seed).
  - **Stage 1 new module PROVEN required by elimination** — extending
    `cognition/contracts/` (governance machinery), `engine/contracts.py`
    (engine-internal; would make boundary contract engine-internal),
    `cognition/crc/` (locked CIC/CRC payloads), or
    `execution_integration.py` (retirement target) each fail D-3/ADR-0092.
    Verdict: create `cognition/delegation/contracts.py` (+ `__init__.py`),
    carrying the D-3 boundary-owned caveat.
  - **Delegation policy already exists and is LIVE on the Chorais side:**
    `chorais/runtime/orchestration/identity_governance.py:597-605`
    `DelegationProfile` (max_depth/allowed_targets/forbidden_targets/
    require_explicit) inside `GovernanceProfile` (:776-803, auto-derived from
    `delegation_rules`), plus `GovernanceSurfaceBinding.delegation_surface`
    (:1045-1062) and `ConfidenceProfile.delegation_confidence` (:653-664);
    exercised through live EffectiveIR governance resolution
    (`tests/unit/test_governance_surfaces_metadata_x562.py:58-97`). The seam
    must consult it; the contract family must carry what it governs.
  - **D-2 resolution seam already implemented, dormant:**
    `cognition/registry/resolve.py:159-181` `_resolve_from_runtime_hub`
    prefers `RuntimeRegistryHub` personas/clusters registries and coerces
    `entry.adapter`; `cognition/cli/resolve.py` wrappers already carry the
    optional `runtime_hub` parameter (TYPE_CHECKING
    `chorais.execution.hub.RuntimeRegistryHub`).
  - **Correction to earlier evidence:** cognition is NOT wholly chorais-free —
    `cognition/registry/resolve.py:9-10` imports `chorais.core_identity` and
    `chord.stdlib.loader`. Correct statement: cognition's *engine* has zero
    chorais imports; its *registry resolution layer* already imports from
    both chorais and chord.
  - Ingress = `cognition/engine/runtime.py` facade — **genuinely
    authoritative, not merely active** (only complete subsystem wiring,
    only governance-stamping ingress, only deterministically verified), but
    attached only to harnesses/tools/tests; never constructed by
    `chorais/chorais/runtime/**`.
  - `cognition/engine/__init__.py:455-513` = stub duplicate of the same class
    name (import-path-dependent resolution trap; no consumer currently hits
    the stub variant — verified for all importers).
  - Only full engine+provider loop = `cognition/cli/main.py:100-171` (engine
    orchestrator + CLI-side provider call :140-141). Engine itself never
    invokes a provider; orchestrator fabricates confidence 0.5 / dissent
    False / score None (:230-231,:237) and output_payload = built prompt
    (:200-204).
  - **Both Chorais-side cognition CLI surfaces are DEAD:**
    `chorais/cli/main.py` contains zero occurrences of "cognition";
    `cognition_commands.py` (`setup_cognition_commands`) and
    `cognition_integration.py` (`register_cognition_subcommand` — the only
    chorais-package importer of CognitionEngineRuntime, stub/fabricated
    handlers) are defined but never registered. Competing-design risk.
  - `cognition/execution_integration.py` (Phase 8B.9) = dormant CLI-diagnostics
    pipeline; pseudo-envelope stage :247-275 (`cognition_version: "8b9"`);
    consumers = unregistered `cognition_commands.py` +
    `tests/phase8b9_integration_tests.py` only. Stage 5 target (D-10).
  - CEIT chain (`cognition/crc/` + `cognition/invocation/provider_invoker.py`
    CEIT-1.5) = dormant, test-only importers; EE-1.0 construction skeleton
    lives in `cognition/crc/replay_envelope.py` (M-S8 protected, untouched).
  - ECE 1.0 (`cognition/e2e_envelope/`) = sixth envelope family, not among
    ADR-0092's five; sole external consumer
    `cognition/final_verification/fvc_failure_classifier.py:9-16,154-166`
    (verification-only); keep, do not promote.
  - `cognition/runtime_orchestration/` (ROL 1.0 + DRE/ELE/EMM/MES/ODE/OVC/OVC2,
    ~46 files) = zero external importers (internal + tests only); dormant,
    future-facing; not the delegation ingress.
  - NATOS (Option C): owners = `natos_envelope.py` (V1 taxonomy —
    **no delegation kind exists**; Stage 2 gap), `natos_envelope_v2.py`
    ("canonical for Phase 8B.10+"; **duplicates `NatosEnvelopeType` enum**),
    `envelope_converters.py` (Batch F factory, dormant),
    `execution_identity.py` (deterministic execution_id vs run_id vs
    play_id — **D-8 alignment anchor**), `versioning_enforcement.py`
    (**live** — cli/execution/distributed versioning consumers),
    `payload_routing.py`/`determinism_hardening.py`/`hydration.py` (dormant),
    SDK hydration/envelopes (active V1 construction). `cognition/**` has
    zero natos imports (only the dead chorais CLI files import natos).
  - `CLIOutputWrapper` correction: constructed in live `cli/main.py:999`
    (via `versioning_integration.create_output_wrapper`) but **unused
    afterward** — dead assignment; the run path emits a hand-rolled
    envelope-shaped dict (:1045-1054) using `NatosEnvelopeType` as a string
    value, not an actual NatosEnvelope.
- **Duplicate-intent HIGH RISK flags (5):** engine facade vs stub duality;
  `invoke_provider` name collision (`chorais/runtime/provider_runtime.py:239`
  vs `cognition/invocation/provider_invoker.py:10`); `ExecutionContext`
  collision (runtime vs `engine/contracts.py:76-91`); competing unwired
  `chorais cognition` CLI designs; provider dispatch authority duplication
  (`cognition/provider/dispatcher.py` vs X.9-gated backend runtime).
- **Per-stage verdicts:** Stage 1 new file YES (proven; D-3 caveat mandatory)
  + MP-5 packaging fix (missing `__init__.py` in `cognition/crc/` and
  `cognition/replay/`); Stage 2 extension of `natos/` (no new file, taxonomy
  choice = decision package); Stage 3 mutations `persona_executor.py` (X.9
  gate region :326-405) + facade ingress extension + runtime-hub wiring (no
  bridge-mechanism file creation); Stage 4 extend `natos/execution_identity.py`
  (gated on D-8 ratification); Stage 5 retirement decision package (full-file
  vs envelope-stage excision; handlers duplicative of live trace engine);
  Stage 6 classified B (boundary case — pull-forward risk flagged for ruling).
- **M.4 conclusion — authoritative owners:** contract =
  `cognition/delegation/contracts.py` (to be created, boundary-owned);
  contract governance = `cognition/contracts/` (CEG 1.0, extends onto the
  family); ingress = `engine/runtime.py` facade; workflow execution = Chorais
  executors + `runtime_loop_v2`; cognitive execution = orchestrator via
  facade; provider invocation (runtime) = `provider_runtime.py` +
  `provider/backend/interface.py` (X.9-gated); provider dispatch (delegation)
  = decision package; response = typed `CognitionExecutionResult` extended by
  the response contract (CRC-1.0 discipline); replay = Chorais
  (`runtime_cli.py`/`envelope_io.py`/determinism contract; D-7 never
  re-delegate); NATOS = `chorais/chorais/natos/`; determinism =
  `runtime/determinism_contract.py` + `natos/execution_identity.py` (D-8
  pending ratification); trace (cognitive) = `cognition/trace/engine.py`
  (hash-chained); persistence = Chorais (cognition memory read/reason/
  suggest-writes only, D-4); delegation policy =
  `identity_governance.DelegationProfile`; actor resolution =
  `cognition/registry/resolve.py` with runtime-hub preference activated.
- **Final question answered — minimum mutation set:** one creation
  (`cognition/delegation/contracts.py`) + four mutations/extensions
  (`persona_executor.py` seam; `engine/runtime.py` facade ingress;
  runtime-hub resolution wiring; `natos/` delegation kinds) + two
  conditionally-authorised (Stage 4 identity extension gated on D-8; Stage 5
  retirement per D-10). One bridge, one contract family, one ingress path,
  one response path, one replay path, one authoritative implementation.
- **Decision packages surfaced for tech lead (not decided, per Ruling 3):**
  NATOS V1-vs-V2 taxonomy extension (+ enum reconciliation); CEIT chain
  disposition (subsume discipline vs retire); provider dispatch authority for
  delegated cognition; Stage 5 retirement scope (full file vs envelope
  stage); disposition of dead `cognition_commands.py` /
  `cognition_integration.py`; Stage-6 renderer A/B placement.
- **M.5 candidates (Category B, evidence-anchored):** fabricated execution;
  absent provider execution in engine; inert consensus; inert arbitration;
  adapter hardcoding (`chord_adapter.py:49,:54-57,:125,:142`); hydration
  loss; renderer query-key gap (`render.py:29-30`); memory write-path
  absence (`memory/manager.py:119-147`); governance annotation activation;
  tool-use activation (CTC-R design-only); engine stub consolidation; TAB
  indentation (`engine/runtime.py`); QNC ingress activation;
  governance-contract overwrite latent concern (Batch O, already classified).
- **Status:** M.4 OPEN — M.4.2 executed. Analysis only; no code mutated; no
  implementation performed. **Executor PAUSED under M-S7** pending tech-lead
  review of the four M.4.2 deliverables, the decision packages, and the
  implementation-mode directive.

### 16.9 M.4.2 review rulings received (tech lead, 2026-09-29)

The tech lead reviewed the four M.4.2 deliverables and issued twelve rulings,
reproduced substantially as issued. The authoritative text of these rulings
exists only in this log.

**Ruling 1 — NATOS taxonomy: APPROVED.** Stage 2 shall extend NATOS V1.
Authoritative surface: `chorais/natos/natos_envelope.py`. Reasoning: V1 owns
the richer taxonomy; V1 participates in SDK hydration; V1 is already the
broader ownership surface; creating delegation kinds in V2 risks further
divergence between V1 and V2. Embedded confirmation instruction: "Confirm
that V2 in design and test structures is primarily there to ensure a
versioning detection and verification capability for future amendments
rather than V2 existing as a substantial extension or uplift to V1."
Instructions: extend V1; do not extend V2; do not create a V3 taxonomy; do
not create a second delegation representation. V2 remains untouched unless
explicitly required for compatibility.

**Ruling 2 — CEIT chain disposition: APPROVED.** The CEIT chain is split
into discipline and authority. The deterministic discipline of CEIT-1.8 and
CEIT-1.9 may be reused. Provider execution authority shall NOT be reused —
`cognition/invocation/provider_invoker.py` shall not become the
provider-execution authority for ADR-0092 delegation. Provider invocation
authority remains outside the CEIT chain. Summary: preserve discipline;
retire authority.

**Ruling 3 — Provider dispatch authority: APPROVED.** Provider execution
authority remains owned by Chorais runtime. Authoritative surfaces:
`runtime/provider_runtime.py`; `provider/backend/interface.py`;
`execution/provider/execution_runtime.py`. ADR-0092 ownership is
reaffirmed: Chorais owns execution; Cognition owns cognition. Delegation
must not create a second provider-routing authority. The bridge must consume
the existing runtime execution environment rather than create a parallel
one.

**Ruling 4 — Delegation policy: APPROVED.** M.4.2 established that
delegation policy already exists. Authoritative owner: `DelegationProfile`
inside `identity_governance.py`. The bridge shall consult this policy. The
bridge shall not create a second delegation policy system. Policy ownership
and bridge mechanics remain separate concerns.

**Ruling 5 — Registry resolution: APPROVED.** The dormant runtime-hub
resolution path is accepted as the D-2 solution. Authoritative owner:
`cognition/registry/resolve.py`. Existing runtime-hub resolution shall be
activated, not replaced. No parallel registry-resolution path shall be
introduced.

**Ruling 6 — CLI ownership (SUPERSEDES PRIOR RETIREMENT
RECOMMENDATION).** The files `chorais/cli/cognition_commands.py` and
`chorais/cli/cognition_integration.py` shall NOT be retired at this time.
M.4.2 proved that the implementations are stale but did NOT prove that the
ownership direction is wrong. Implementation is under review; ownership
remains open; the command-surface concept is retained.

**Ruling 7 — Cognition CLI strategy: APPROVED.** Two execution modes are
authorised. MODE A, Developer Harness Mode: purpose — cognition in
isolation; authoritative implementation — `cognition/cli/main.py`;
responsibilities — build cognition input envelope, initialise provider,
execute cognition runtime, emit raw cognition output; no dependency upon
scena, assembly, memory, abyss, workflow execution or runtime orchestration
(this remains the clean-room cognition harness). MODE B, Chorais Cognition
Mode: purpose — cognition through Chorais; authoritative ownership —
`chorais/cli`; responsibilities — memory access, abyss access, governance
access, runtime registry access, context assembly, delegation boundary
execution; this mode executes cognition via the ADR-0092 bridge; it does NOT
become a full workflow runner — it is a thin runtime-backed cognition
command. Instruction: "look at how the chorais/cli/cognition_commands.py and
chorais/cli/cognition_integration.py files can be uplifted and then
integrated and properly wired into the cognition engine to support the
standard cli setup as part of the bridge work."

**Ruling 8 — CLI implementation direction: APPROVED.** Implementation logic
shall not be duplicated. The preferred architecture is: one cognition
implementation; one cognition runtime; one delegation bridge. Developer mode
and Chorais mode shall share the same cognition execution core wherever
possible. The distinction is execution context, not cognition
implementation: developer mode builds a direct cognition context; Chorais
mode builds a runtime-backed context and delegates through ADR-0092.

**Ruling 9 — Stage 5 retirement: AMENDED.** `cognition/execution_integration.py`
remains a valid retirement target subject to implementation review. However
`cognition_commands.py` and `cognition_integration.py` must first undergo
CLI integration review. Retirement may occur only after useful ownership,
useful command semantics, and useful command-line alignment have been
extracted or explicitly rejected. "Retire stale implementation. Do not
retire potentially-correct ownership direction without review."

**Ruling 10 — Stage 6 query repair: APPROVED (pulled forward into M.4).**
The renderer query-key repair is pulled forward into M.4. Reason: the bridge
is not fully demonstrable unless `DelegationRequest.query` successfully
reaches rendering. This remains a small isolated repair. Classification:
bridge-completion repair. Scope: M.4, not M.5.

**Ruling 11 — M.5 boundary: CONFIRMED.** M.4 wires the bridge; M.5 repairs
the engine. Examples reserved for M.5: fabricated execution; absent provider
execution; inert consensus; inert arbitration; adapter hardcoding; hydration
loss; governance activation; tool-use activation; memory persistence
activation; engine stub consolidation — unless explicitly pulled forward by
future ruling.

**Ruling 12 — Implementation principle: BINDING.** M.4.2 established that
the bridge is primarily connective tissue. Implementation shall therefore
favour mutation over extension over creation. Creation is authorised only
where M.4.2 proved no authoritative owner already exists. Current approved
creation: `cognition/delegation/contracts.py`. Everything else shall
preferentially extend existing ownership surfaces identified by M.4.2.

**Authoritative end state:** one bridge; one contract family; one ingress
path; one response path; one replay path; one provider authority; one
delegation policy owner; one registry resolution path; one cognition
runtime; developer harness retained; Chorais cognition command added; no
duplicated cognition execution logic.

**Directive:** "Proceed to M.4.3 implementation authorisation preparation.
Pause under M-S7 pending execution directive."

### 16.10 M.4.3 — execution record (2026-09-29)

- **Scope:** implementation authorisation preparation only. No code mutated;
  M-S7 remains closed for code.
- **Rulings recorded:** §16.9 above (twelve M.4.2 review rulings, reproduced
  substantially as issued).
- **Design package updated:**
  `docs/design/cognition/delegation-boundary-design.md` — §1 register
  M.4.2 review addendum (D-8 remains PROVISIONALLY APPROVED; new
  dispositions pointed to §18); §18 ruling record appended (R1–R12,
  authoritative end state, directive).
- **Readiness package amended:**
  `docs/design/cognition/delegation-implementation-readiness.md` — §6
  pointer note added (original M.4.1 plan preserved as history; the amended
  schedule governs); §12 Amendment Record appended (amended stage schedule
  under R1/R2/R6/R7/R8/R9/R10/R12; package accepted through refinement;
  final plan ratification rests with the implementation-mode directive).
- **V2-role confirmation (R1 embedded instruction):** verified this session
  and written up in the authorisation package §3 — V2 confirmed as the
  versioning detection/negotiation/enforcement + diagnostics capability
  (`VersionEnforcementMode.RELAXED` = "v1 default, v2 optional",
  `versioning_enforcement.py:28-32,:235-239`; CLI envelope_version
  negotiation defaulting to 1, `cli/argparse_utils.py:146-152,:248-252`;
  wall-clock `created_at` stamped in `__post_init__` :183-185;
  `SystemMetadata` hostname/ip/os/python :84-100 baked into metadata
  :193-201). One evidence correction recorded: V2 **does** have
  `to_canonical_hash()` (:291-296), but it hashes over the wall-clock
  timestamp and environment metadata, so V2 identity is not replay-stable by
  construction. V1 confirmed as the deterministic boundary carrier
  (deterministic id/trace_hash :160-184; canonical hash documented "stable
  under replay" :228-236; SDK hydration V1-native `sdk/hydration.py:76-93`,
  `ENVELOPE_TYPE_MAP` :32-45). Two honest nuances recorded (V2 carries real
  diagnostics schema additions; V1 stability rests on construction
  discipline). Verdict: R1 direction confirmed — extend V1; V2 untouched;
  no V3.
- **Deliverable created:**
  `docs/design/cognition/m4-implementation-authorisation-package.md` —
  amended 8-stage schedule (S1–S8 with per-stage mutation surface, authority
  requested, validation, rollback); sequencing proposal S1→S2→S3→S6→S4→S7→
  S5→S8 with DECOR block; Mode A/B architecture confirmation (shared core,
  execution-context distinction; harness provider invocation = tooling, not
  authority conflict); V2-role confirmation finding (§3); decision requests
  DR-1 (D-8 final ratification + delegation-counter scope — options table,
  recommendation: per-scena-execution), DR-2 (XM8 re-pin + golden-census
  expectations), DR-3 (validation result destination proposal:
  `tests/results/HITL-3/Batch-M/testsuite-M4.json`); directive inputs;
  compliance inventory.
- **Status:** M.4.3 COMPLETE. **Executor PAUSED under M-S7** pending the
  implementation-mode directive (and, if issued with it, the DR-1 ruling).

### 16.11 M.4.3 review — acceptances, DR-1 ruling and S7 clarification (tech lead, 2026-09-29)

The tech lead reviewed the M.4.3 authorisation package. Recorded
substantively as issued:

- **M.4.0 Design Package: ACCEPTED.**
- **M.4.1 Readiness Package: ACCEPTED.**
- **M.4.2 Ownership Review: ACCEPTED.**
- **M.4.3 Authorisation Package: ACCEPTED.**

**DR-1: APPROVED.** D-8 is **FULLY RATIFIED**. Delegation counter scope:
**per scena execution** (Option (i), as recommended in the authorisation
package §4 — readiness §9.3 open point resolved).

**Clarification for S7 (binding on the uplift):** Extract command ownership.
Extract CLI semantics. Extract CLI alignment patterns. Do not preserve
fabricated handlers, fabricated traces, fabricated registry output, or
fabricated replay paths.

### 16.12 M.4.3 review — execution record (2026-09-29)

- **Rulings recorded:** §16.11 above (four package acceptances; DR-1
  APPROVED — D-8 FULLY RATIFIED, counter scope per scena execution; S7
  extraction clarification).
- **Design package updated:**
  `docs/design/cognition/delegation-boundary-design.md` — §1 D-8 register
  row → FULLY RATIFIED (plus M.4.3 update note under the M.4.2 addendum);
  §19 ruling record appended (acceptances, DR-1, S7 clarification, effect).
- **Readiness package updated:**
  `docs/design/cognition/delegation-implementation-readiness.md` — §9 header
  note → RATIFIED; §9.3 open point → RESOLVED (per scena execution,
  per-hub-lifetime rejected); §11 awaiting update (items 1 and 3 resolved;
  item 2 — the implementation-mode directive — remains); §12 update
  paragraph appended.
- **Authorisation package updated:**
  `docs/design/cognition/m4-implementation-authorisation-package.md` —
  header status → ACCEPTED; §4 DR-1 marked RESOLVED (S4 ratification gate
  lifted); S7 clarification bullet added; §7 awaiting update.
- **Readiness / blocker confirmation (executor assessment):**
  - S1 (contracts + packaging), S2 (V1 NATOS kinds), S3 (seam wiring),
    S6 (renderer query), S8 (provider-invoker authority retirement): no
    outstanding gates — mutation surfaces, requested authorities,
    validation and rollback are fully specified (authorisation package §1);
    unblocked.
  - S4 (determinism identity lifecycle): UNBLOCKED by DR-1 — D-8 FULLY
    RATIFIED, counter scope per scena execution; lifecycle ratified as
    presented (readiness §9).
  - S5 (pseudo-envelope retirement): precondition intact (S7 completes
    first, per R9); the S7 clarification now resolves the R9 extraction
    requirements in full — no further ruling needed before S5 beyond S7
    completion.
  - S7 (Mode B CLI uplift): R6/R7/R8 plus the new clarification define the
    uplift completely, including the do-not-preserve list (fabricated
    handlers, fabricated traces, fabricated registry output, fabricated
    replay paths).
  - Decision requests: DR-1 RESOLVED. DR-2 acknowledged via package
    acceptance (governed-refresh expectation stands as recorded). DR-3 is a
    directive input with the proposal on file
    (`tests/results/HITL-3/Batch-M/testsuite-M4.json`). No open decision
    requests remain.
  - Standing prohibitions unaffected: M-S8, M-S9, M-S10, C-Q1/AF-6, C-Q6,
    Q-M4-1 Option C, D-1…D-10, R1–R12.
  - **No blockers identified.** The sole remaining gate is procedural: M-S7
    (the code mutation gate) lifts only with the implementation-mode
    directive itself.
- **Status:** M.4 design-phase work complete; all four packages ACCEPTED;
  D-8 ratified; no blockers. **Executor PAUSED under M-S7 — READY** for the
  implementation-mode directive.

### 16.13 Implementation standing rule — ownership authority (tech lead, 2026-09-29)

Recorded substantially as issued:

- The ownership review is now **authoritative**. The implementation phase is
  not authorised to reopen ownership decisions.
- Where implementation friction is discovered: **extend the authoritative
  owner** rather than create a new owner.
- Any proposal for a **new ownership surface requires a fresh tech-lead
  ruling**; contradictions, frictions and clarifications required are to be
  raised to the tech lead for decision-making (M-S7 pause discipline at the
  point of friction).

**Alignment note (executor):** this rule is consistent with, and tightens,
R12 (mutation > extension > creation). The already-ruled creation
`cognition/delegation/contracts.py` (M.4.2 proof by elimination; D-3; R12)
stands — the rule governs frictions discovered during implementation, not
decisions already taken.

### 16.14 Standing rule — execution record (2026-09-29)

- **Artefacts updated:** design package §20 (ruling record); readiness §12
  (standing-rule update); authorisation package §6 (compliance bullet) + new
  §7 (known friction candidates, pre-dispositioned under the rule; Awaiting
  renumbered §8).
- **Friction-candidate register established** (authorisation package §7):
  six candidates carried from the M.4.2 duplicate-intent matrix and
  ownership review, each pre-dispositioned under the standing rule —
  `invoke_provider` collision (resolved by R2/S8); `ExecutionContext`
  collision (neither existing context is extended for delegation; extend
  the authoritative runtime owner if the response contract ever needs
  runtime execution context — fresh ruling if that proves insufficient);
  facade/stub duality (stub consolidation is M.5; if the import trap blocks
  S3, raise — do not delete the stub in M.4); TAB indentation (style only);
  fabricated CLI surfaces (resolved by the S7 clarification); NATOS V1/V2
  divergence (extend V1; V2 untouched without fresh ruling).
- **No new frictions identified at this time.** No blockers. Executor
  remains PAUSED under M-S7 — READY for the implementation-mode directive.

### 16.15 M.4.4 Implementation-mode directive — S1 (recorded substantially as issued, 2026-09-29)

- **Status declarations:** M.4.0/M.4.1/M.4.2/M.4.3 ACCEPTED; DR-1 APPROVED;
  D-8 FULLY RATIFIED (delegation-counter scope: per scena execution). All
  design-phase decision requests closed; no open architectural blockers.
- **Authority:** M-S7 lifted for the authorised M.4 surfaces only (S1–S8),
  as defined by the design package, readiness package, ownership review and
  authorisation package. The M.4.2 ownership review remains authoritative;
  implementation is not authorised to re-open ownership decisions. Where
  friction is encountered: extend the authoritative owner rather than create
  a new owner; any proposed new ownership surface requires a fresh ruling.
- **Execution model:** sequential stages; no batching; at completion of each
  stage — validate, document mutations, document test results, update this
  log, pause. A stage is not complete until implementation, validation and
  reporting have all completed. Do not self-authorise the next stage.
- **Implementation principle (binding):** mutation > extension > creation;
  sole approved creation `cognition/delegation/contracts.py`.
- **S1 authorised surfaces:** `cognition/delegation/contracts.py`,
  `cognition/delegation/__init__.py`, `cognition/crc/__init__.py`,
  `cognition/replay/__init__.py`, `cognition/contracts/__init__.py`.
  Requirements: implement the approved delegation contract family; include
  the D-3 caveat (physically resident in Cognition, conceptually a Boundary
  Contract); preserve approved import direction. Validation: contract
  materialisation, round-trip, import-direction verification, packaging
  verification — across unit, integration, golden and dark tests (golden =
  happy paths; dark = failure modes, bad inputs, errors; actively test
  failures and good scenarios). No behavioural runtime changes at S1
  completion; the bridge is not yet expected to run; S1 is foundational
  only.
- **Results location:** `tests/results/HITL-3/Batch-M/`;
  `testsuite-M4.json` is the tranche aggregation target at closure; S1
  writes separate per-stage files.

### 16.15.1 S1 ruling cycle — import-direction guard + secondary defaults (tech lead, 2026-09-29)

- **Friction raised by executor:** the handoff and design package §3.4
  claimed cognition→chorais imports were zero / `resolve.py`-only; fresh
  verification proved **seven files** cross. Paused under the standing
  principle rather than silently reconciling.
- **PRIMARY RULING — Option 1 APPROVED:** pin the actual current set as the
  S1 baseline ("the moment an implementation directive requires a validation
  guard, the guard must represent reality, not an earlier design
  assumption"). Guard: (1) `cognition/delegation/**` = zero chorais/chord
  imports; (2) crossing set frozen as baseline; (3) may shrink; (4) may not
  grow without explicit ruling; (5) S1 introduces no new crossings.
  Rejected: Option 2 (literal resolve.py-only assertion — knowingly false);
  Option 3 (tooling exclusions — weakens the guard).
- **DOC CORRECTION:** do NOT amend `delegation-boundary-design.md` during
  S1 (outside authorised surfaces). Record the M.4.2 evidence inaccuracy in
  the S1 report, session log and latent-concern carriage; a later
  documentation-cleanup tranche repairs the design artefact. No design
  decision changes; no ownership decision changes; only the evidence
  statement was wrong.
- **SECONDARY DEFAULTS (all approved):** unknown keys rejected
  (`ValueError`, no silent dropping — authority boundaries fail loudly);
  `TypeError` for type violations / `ValueError` for semantically-invalid
  values; `query` stored verbatim, validated non-empty-after-strip, never
  mutated (M-S9: preserve, canonicalise, or fail); `echoes()` raises
  `TypeError` on non-request inputs; `traces` permissive (not what S1
  constrains); `memory_outputs` mappings-only (future extensibility);
  `crc/`/`replay/` inits docstring-only — no exports, no behavioural
  surface.
- **FINAL AUTHORISATION:** "S1: Authorised to proceed. No additional ruling
  required."

### 16.16 S1 execution record (2026-09-29)

- **Mutations (5 production + 4 test):** created
  `cognition/delegation/contracts.py` (sole approved creation; 100% stdlib;
  D-3 caveat docstring-recorded), `cognition/delegation/__init__.py`,
  docstring-only `cognition/crc/__init__.py` and
  `cognition/replay/__init__.py`; populated `cognition/contracts/__init__.py`
  (was empty, git `e69de29`; 20 CEG 1.0 re-exports + `__all__`; purely
  additive, direct submodule imports preserved). New S1 test files: unit
  (41), golden (19), dark (36), integration (16, incl. the binding
  import-direction guard with the Option-1 frozen baseline and the recorded
  evidence-correction header). Four session-created S1 `.pyc` artefacts
  pruned after runner discovery churn (Q-M2.1-5 aligned; pre-existing
  pycache untouched); scoped runner patterns now `.py`-suffixed.
- **Validation:** scoped S1 run 112/112 (unit 41, golden 19, dark 36,
  integration 16) → `s1-validation.json`; cognition regression 3538/3538
  (130 files) → `s1-cognition-regression.json`; full-suite run 1
  17550/17551 with one recorded anomaly (§6 of the S1 report) and rerun 1
  **17555/17555 green** → `s1-full-regression.json`,
  `s1-full-regression-rerun1.json`. Import-direction guard green: zero
  delegation crossings; current crossing sets ⊆ frozen baselines; zero new
  crossings.
- **Test fixes during validation (test-authoring defects, not contract
  defects):** dark file — five construction tests passed the overridden
  field twice (`**payload, **{field: …}`), raising Python-level duplicate-
  keyword errors before contract validation ran; corrected to override via
  the payload builder. Integration file — the docstring-only assertion used
  `vars(package)`, which observes standard import-system submodule binding
  (e.g. `cognition.crc.replay_envelope` after `from cognition.crc import
  replay_envelope`); corrected to assert on the `__init__.py` source via
  `ast` (exactly one top-level `Expr` = docstring). Contract behaviour was
  correct in both cases; no contract mutation resulted.
- **Recorded anomaly (flagged, not actioned):** full-suite run 1 produced a
  single stochastic failure in
  `tests/full_pipeline/test_deterministic_replay_x499.py` (X.4.9.9; x8133
  descendant area) under 4-worker parallel load. Evidence: 10 isolated runs
  50/50 green; full rerun 17555/17555 green; reproduction rate 1-in-2 full
  runs, 0-in-10 isolated; failing-run duration 1.76s vs ~0.5–1.1s isolated
  (load signature); zero import-graph contact between the failing test and
  any S1 surface; S1 introduced no behavioural code. Executor
  classification: stochastic load-dependent replay anomaly in the x8133
  family — not an S1 regression. No diagnosis actioned (fresh bounded
  diagnosis is a tech-lead decision, per M.2 precedent). Flagged in the S1
  report for review; does not block S1 closure on the evidence above.
- **Recorded evidence correction:** the M.4.2 statement that cognition→
  chorais imports were zero/`resolve.py`-only was inaccurate (seven files
  cross). Corrected verified baseline frozen per the Option-1 ruling;
  design-doc amendment deferred to a later documentation-cleanup tranche.
  Carried in S1 report §5 and the integration test header.
- **Rollback verification:** all mutations additive; removal sequence
  documented (S1 report §7): delete `cognition/delegation/`, restore empty
  `cognition/contracts/__init__.py`, delete the two docstring inits, delete
  four test files, delete four results files. No persisted formats, golden
  fixtures, snapshots or behavioural surfaces touched.
- **Full report:** `docs/design/cognition/s1-implementation-report.md`.
- **Status:** S1 COMPLETE — implementation, validation and reporting done.
  **PAUSED after S1 awaiting tech-lead review. S2 NOT started; will not be
  self-authorised.**

### 16.17 S1 review rulings (tech lead, 2026-09-29)

- **S1 COMPLETE. S1 ACCEPTED.**
- **x499 RECORDED AS LATENT CONCERN. x499 NOT AN S1 REGRESSION. x499 NOT A
  BLOCKER.** No additional diagnosis tranche authorised.
- **Proceed to S2** under the M.4.4 execution plan.
- **Runner guidance recorded** for regression reruns: prefix
  `FASTLANE_SLA_SEC=8` to set the fastlane SLA timeout; use
  `--max-workers 8 --only-failures` to multiplex invocations and to emit
  only failures to the output file.
- **Standing principle reaffirmed (tech lead):** any clarifications,
  ambiguities or contradictions that need to be defined more clearly —
  pause and raise to the tech lead. Recorded as a standing implementation
  rule for S2–S8.

### 16.18 S2 execution record — NATOS delegation kinds, V1-only (2026-09-29)

- **Authorisation:** sequential execution per the M.4.4 execution plan;
  S1 accepted by review (§16.17) → S2 authorised. M-S7 remains lifted for
  the authorised S2 surface only.
- **Mutations (1 production + 4 test):** extended
  `chorais/natos/natos_envelope.py` (the R1-authorised surface) —
  `NatosEnvelopeKind.DELEGATION = "delegation"` (after `CALL`);
  `NatosEnvelopeType.DELEGATION_REQUEST = "delegation.request"` and
  `DELEGATION_RESPONSE = "delegation.response"` in a new `# Delegation`
  group immediately after the `# Call` group, carrying the
  governance-lineage comment (Q-M4-1 Option C; R1; ADR-0092). Purely
  additive — all pre-existing members byte-identical; zero new production
  files (M-S10/R12). New test files: unit (15), golden (13), dark (23),
  integration (20).
- **Ruling carriage:** R1 V1-only — V2 untouched, pinned by four
  integration tests (V2 enum == exactly its 9 pre-existing values, no
  delegation text anywhere in V2, no V1 import); the R1 clarification that
  V2 exists primarily as a versioning detection/verification capability
  (not a substantive uplift to V1) is recorded. M-S8 — no renames; pre-S2
  counts pinned (kinds 8→9, types 37→39) and adjacency to `# Call` pinned.
  Guard rule 4 — `chorais/natos/**` contains zero cognition/chord imports
  and whole-`chorais` crossing set ⊆ frozen `CHORAIS_COGNITION_BASELINE`;
  zero new crossings. Payload identity golden-pinned: the NATOS delegation
  payload is the S1 D-3 boundary contract's `to_dict()` verbatim, not a
  mirror of it.
- **Validation:** scoped 71/71 (unit 15, golden 13, dark 23, integration
  20) → `s2-validation.json`. Full regression — three-run evidence chain:
  run 1 (4 workers, default SLA) 17625/17626, single failure
  `tests/verification/test_fastlane_cli.py` (fastlane CLI SLA bound 2.0s;
  nested `cognition.cli --provider local` measured 5.38s under 4-worker
  load vs ~1.2s isolated where it passes; zero S2 contact —
  `cognition/cli/**` contains zero `chorais` imports; NOT x499) →
  `s2-full-regression.json`; rerun 1 (8 workers, `FASTLANE_SLA_SEC=8`,
  `--only-failures`, per the tech-lead-directed config) — worse: four
  file-level 30s timeouts on files normally 0.37–5.92s at 4 workers
  (`test_full_pipeline_regression_suite_x4914.py`,
  `test_x710_matrix_conformance_golden.py`, `test_golden_ingestion.py`,
  `test_hitl_3_batch_b_registry_inspect.py`) plus 2 failures in
  `test_web_standalone_x27.py` (passed at 4 workers); 367.5s vs 426.2s —
  CPU saturation, recorded as a runner-configuration data point, not
  adopted → `s2-full-regression-rerun1.json`; rerun 2 (4 workers,
  `FASTLANE_SLA_SEC=8`, `--only-failures`) **17626/17626 green, status
  pass — recorded regression evidence** → `s2-full-regression-rerun2.json`.
- **x499:** `tests/full_pipeline/test_deterministic_replay_x499.py` passed
  in every run in which it executed (runs 1, rerun 1, rerun 2).
  Latent-concern status unchanged.
- **Golden fixture fixes during authoring (test-authoring defects, not
  contract defects; no contract mutation resulted):** `memory_outputs`
  corrected to tuple-of-mappings per the S1-accepted contract (a bare dict
  raises `TypeError`); versioned-abyss consistency requires assigning the
  versioned reference back before `validate_version_consistency()`;
  deterministic key ordering asserted at the JSON layer (`to_json` uses
  `sort_keys=True`) — `to_dict()` preserves its fixed insertion order by
  design.
- **Latent observations recorded (NOT pinned in tests; uniform,
  pre-existing; raised per the standing rule, not actioned):** SDK
  `_get_envelope_kind` permissive fallthrough → `OUTPUT` for unmapped type
  prefixes (registry./memory./call./abyss./delegation. — uniform, nothing
  delegation-specific); V1 kind registration carries no payload-content
  schema for any kind (conformance is test-level; envelope-level schema
  validation exists); `EnvelopeHydrator` hydration ignores
  `envelope_version` (uniform across kinds; version enforcement lives in
  `VersionEnforcer` / `validate_version_consistency()` paths).
- **Rollback verification:** additive-only — remove the three added enum
  members and the `# Delegation` comment group; delete the four S2 test
  files and four results artefacts. No schema deletions; no persisted
  formats, golden fixtures, snapshots or behavioural surfaces touched.
- **Full report:** `docs/design/cognition/s2-implementation-report.md`.
- **Status:** S2 COMPLETE — implementation, validation and reporting done.
  **PAUSED after S2 awaiting tech-lead review. S3 NOT started; will not be
  self-authorised.**

### 16.19 S2 review rulings (tech lead, 2026-09-29)

- **S2 APPROVED. S2 COMPLETE. S2 ACCEPTED.** R1 compliance verified (V1
  only), V2 untouched and pinned, no new ownership surfaces, no new
  production files, no behavioural runtime change, validation green,
  rollback documented, pause honoured.
- **Fastlane CLI SLA failure: NOT AN S2 BLOCKER, NOT AN S2 REGRESSION** —
  evidence chain accepted (scoped green, full rerun green, unrelated
  surface, no cognition CLI modifications, isolated behaviour normal,
  SLA-timing-under-load characteristic). Classification: runner saturation
  / test-environment timing sensitivity, not taxonomy regression.
- **8-worker observation: record, do not act.** Remains in the tranche
  record; may become useful if S3/S4/S7 introduce heavier execution paths.
  No runner-tuning activity during M.4; no implementation-scope change; no
  validation-policy change.
- **SDK `_get_envelope_kind` permissive fallback: record, do not act.**
  Pre-existing, uniform, not delegation-specific; outside S2 authority.
  Relevant only if S3 proves the fallback masks delegation-materialisation
  defects (today: no such evidence).
- **`EnvelopeHydrator` ignoring `envelope_version`: record, do not act.**
  Possible future-tranche design concern; not a delegation-kind regression.
- **Test strategy positive note:** the V2 protection tests (V2 unchanged,
  no delegation members, no V1 dependency, enum cardinality pinned) are
  exactly what the R1 ruling wanted — they make the M.4.2 decision
  enforceable rather than merely documented.
- **Authorisation: proceed from M.4.4 / S2 to M.4.4 / S3.** Tech lead's
  expectation: S3 is the first stage that materially alters runtime
  behaviour — highest scrutiny and most substantial review expected. S1
  and S2 were foundational; S3 is where the delegation bridge starts
  becoming real.

### 16.20 S3 opening record — Chorais seam wiring (2026-09-29)

- **Authorisation:** S3 opened per the §16.19 ruling. M.4.4 execution
  model continues: sequential, no batching; M-S7 lifted for the
  authorised S3 surfaces only.
- **Authoritative S3 definition** (M.4.3 authorisation package §1 +
  readiness §6 Stage 3): replace the direct provider crossing at the
  persona gate with the delegation call; X.9 gate evaluation remains
  Chorais-side, pre-delegation; fan-out and assembly dispatch unchanged
  (they call the same executor entry); facade gains the delegation entry;
  return/resume path implemented in the calling executors. Surfaces:
  `chorais/runtime/persona_executor.py` (X.9 gate region :326-405, the
  D-1 persona-gated seam — delegation call-site),
  `chorais/runtime/cluster_executor.py` (consumer — no behavioural
  change), `cognition/engine/runtime.py` (facade ingress extension
  :36-96), runtime-hub resolution **activation** (R5 —
  `cognition/registry/resolve.py` runtime-hub preference :159-181 is
  activated by Chorais-side wiring, not replaced; no parallel resolution
  path), bridge consults `DelegationProfile`
  (`chorais/runtime/orchestration/identity_governance.py:597-607`) rather
  than re-creating policy (R4). No new bridge-mechanism files.
- **Validation mandate:** seam round-trip through persona + cluster
  execution; X.9 gate still blocks on refusal (`PersonaProviderError` path
  preserved); first-success arbitration unchanged; runtime loop states
  unchanged.
- **Rollback frame (readiness §8):** the only behavioural runtime change
  in M.4 — revert call-sites to the direct gate path; pre-delegation
  behaviour preserved behind the seam call, so rollback restores today's
  semantics exactly.
- **Status:** S3 IN PROGRESS — surface study commencing.

### 16.21 S3 surface study complete — DR-S3 raised, S3 BLOCKED pending ruling (2026-09-29)

- **Surface study completed (no mutation).** All authoritative S3
  definitions re-verified: authorisation package §1 S3, readiness §5/§6
  Stage 3/§8, design §2.4 (D-1), session log §16.5 (full D-1 ruling),
  M.4.2 Stage 3 verdict, duplicate-intent matrix #12, M.4-vs-M.5 register
  #8. Frozen S1 contract re-read (no policy field; `governance_metadata`
  and `execution_parameters` are the carriage surfaces).
- **Finding:** R4 (bridge consults `DelegationProfile`) records the policy
  OWNER but not the consult OPERATICS. No authoritative record defines:
  (a) what selects the delegation path vs the preserved in-process provider
  path at the gate; (b) the target identity checked against
  `allowed_targets`/`forbidden_targets` (actor reference vs authority name);
  (c) `max_depth=0` semantics at the bridge (default profile is empty —
  max_depth=0, no targets, require_explicit=False); (d) `require_explicit`
  semantics. Supporting evidence: DelegationProfile is authored governance
  metadata, currently non-enforcing (`delegation_surface` documented as a
  semantic, non-enforcing mapping, x5-6-2 spec); Chord grammar has no
  delegation keyword; no other opt-in mechanism exists in any record.
  Literal Stage 3 reading ("replace the crossing") collides with default-
  green, R3 provider authority, and M.5 #8 — the coherent reading is a
  two-path decision point, but its selector is undefined.
- **Mechanics note:** resolved profile is reachable at the gate via
  `PersonaEffectiveIR.governance_metadata` (x562 resolution machinery
  exists); plain `PersonaIR` carries no governance metadata — a missing
  profile must resolve to the default (non-delegating) posture.
- **DR-S3 raised** (decision-package model, Ruling 3): delegation-path
  trigger + DelegationProfile consult semantics. Options presented to the
  tech lead: (i) profile-authorised engagement (DelegationProfile IS the
  trigger); (ii) explicit per-execution opt-in with DelegationProfile as
  the authorisation check; (iii) replace-for-all (assessed non-viable:
  default-green violation + M.5 #8 + R3). Sub-rulings required under any
  option: target identity, max_depth bridge semantics, require_explicit
  semantics, target-matching rule.
- **Status:** S3 BLOCKED pending DR-S3 ruling. No mutation performed.
  M-S7 pause discipline honoured.

### 16.22 DR-S3 ruling record (tech lead, 2026-09-29)

**Recorded substantially as issued** (Authority: fig):

> **DR-S3 — APPROVED. Primary Option: (i) Profile-authorised delegation.**
> `DelegationProfile` is the authoritative delegation-policy owner and
> determines whether the bridge path is authorised. Execution flow: persona
> execution → X.9 gate → DelegationProfile consult → authorised? No ⇒
> existing in-process provider path (adapter lookup →
> `invoke_provider_backend`); Yes ⇒ build delegation request → cognition
> runtime → delegation response. This preserves default green, existing
> behaviour and rollback simplicity while making the seam real.
>
> **Sub-Ruling 1 — Target identity: APPROVED — actor reference.**
> `allowed_targets`/`forbidden_targets` match the exact actor reference
> carried by the contract (`Persona@1.0`, `Arbiter@1.0`, etc.); authority-
> name-only rejected as too coarse — delegation policy operates at the same
> granularity as authored actor selection.
>
> **Sub-Ruling 2 — max_depth: APPROVED — bridge depth counts.**
> `max_depth=0` authorises no Chorais→Cognition delegation (existing path);
> `max_depth >= 1` permits the bridge crossing.
>
> **Sub-Ruling 3 — require_explicit: APPROVED.** False ⇒ profile
> authorisation is sufficient; True ⇒ profile authorisation + explicit
> execution request.
>
> **Sub-Ruling 4 — Matching rule: APPROVED — exact string match** for S3.
> No namespace, prefix or hierarchy logic (introducible later if proven
> necessary) — exact match is deterministic, auditable, testable.
>
> **Additional clarification (binding):** DelegationProfile is consulted;
> it does not mutate behaviour by default. Default empty profile ⇒ today's
> in-process execution path; authorised profile ⇒ delegation execution.
>
> Proceed with S3 implementation using the above semantics.

- **Disposition:** DR-S3 recorded; S3 BLOCK lifted. Implementation begins
  in the authorised surfaces with the ruled decision-point semantics.

### 16.23 S3 execution record — delegation seam + facade ingress COMPLETE, PAUSED (2026-09-29)

**Scope executed** (M.4.4 implementation mode; DR-S3 semantics; report:
`docs/design/cognition/s3-implementation-report.md`):

- **Seam (D-1, persona-gated):** `chorais/chorais/runtime/persona_executor.py`
  extended — `execute` passes `persona_ir` to `_invoke_provider`; the X.9 gate
  remains first (NOT hoisted — direct-call tests pin it); the delegation
  branch sits immediately after the X.9 refusal block: gate →
  DelegationProfile consult → authorised? No ⇒ byte-identical in-process
  body; Yes ⇒ DelegationRequest → NATOS `DELEGATION_REQUEST` envelope →
  cognition facade → `DELEGATION_RESPONSE` envelope → loud
  dematerialisation (`kind`/`type`/`echoes()`) → `ProviderResponse` wrapper
  (`delegated` flag, echoed identity). Eight seam methods + module-level
  `_delegation_jsonable`; in-process body byte-identical; no renames (M-S8).
- **Facade ingress:** `cognition/engine/runtime.py` extended with
  `execute_delegation(envelope, *, repo_root, runtime_hub=None)` + context
  translation (F2: engine-native `ExecutionContext` reused) + response
  envelope dict (mirrors `NatosEnvelope.to_dict()` V1 shape without importing
  chorais). Tab-indented to file convention.
- **Policy (R4):** authored `governance_metadata["delegation"]` rules map →
  authoritative `GovernanceProfile(delegation_rules=…).delegation` coercion —
  no second policy system. Predicate per DR-S3 sub-rulings 1–4; forbidden
  wins; exact match; `max_depth=0` prohibits; `require_explicit` consumes the
  pinned explicit carrier `execution_flags["delegation"]`; default profile ⇒
  in-process (binding clarification).
- **R5 activation:** bridge passes `runtime_hub`; the resolver's existing
  runtime-hub path resolves actors (engine `PersonaModel` and chord
  `PersonaIR` adapters both integration-tested; unregistered actor fails
  loudly).
- **D-4/D-5/D-8 carriage:** memory values-in-context (+ `memory_references`
  only where entries carry stable identity); governance envelope mirrors the
  X.9 derivation (one derivation, two consumers); runtime metadata stable
  fields only; envelope id/created_at remain uuid/now until D-8 lands in S4
  (recorded).

**Validation (all green, final code state):** scoped S3 76/76 (unit 40 /
golden 8 / dark 21 / integration 7 — golden = happy paths, dark = failure
modes, actively both) → `s3-validation.json`; cognition regression 3538/3538
→ `s3-cognition-regression.json`; golden census 333/333 (no drift; delegation
default-off confirmed non-invasive) → `s3-golden-census.json`; XM8 lockdown
3 passed + 409 subtests → `s3-xm8-repin.json`; full regression **17702/17702**
(0 failed, 0 timeout, 17 standing skips) → `testsuite-M4.json` (delta vs S2
evidence +76 = exactly the S3 tests). x499 passed in-run (stochastic latent
concern — no action). Both mutated production files diagnostics-clean.

**Two governance items raised for tech-lead review (standing principle):**

1. **S1 guard baseline amendment (§5.1 of the S3 report).** The ruled seam
   necessarily adds `chorais/runtime/persona_executor.py` to the
   chorais→cognition crossing set (imports `cognition.engine.runtime` — the
   ADR-0092 receive point — and `cognition.delegation` — the D-3 boundary
   contract family). Amended `CHORAIS_COGNITION_BASELINE` in the S1 guard
   test under rule 4's "explicit ruling" semantics (M.4.4 = the explicit
   ruling), with the ruling chain cited in-line. **Ratification requested:**
   confirm the seam as a sanctioned standing crossing, or re-scope the guard.
2. **XM8 manifest recovery incident (§5.2, disclosed).** During the S3
   re-pin the working manifest was accidentally overwritten from git HEAD,
   destroying the uncommitted M.1/M.2.1/x8133 rebaseline state. Recovered
   from evidence (last-known-good audit `xm8-hash-audit-post-repin-x8133.txt`
   = 403 pinned/403 matching; the three ruled re-pin scripts) via
   `xm8-manifest-recovery-s3.py`: 403 pinned/403 matching, ruled prunes
   applied, epochs per M.1/M.2.1 rulings, rebaseline reconstructed verbatim
   from the scripts (marked reconstructed; historical intermediate hashes not
   fabricated) + full recovery re-pin map. Post-recovery XM8 = 3 passed + 409
   subtests (exact pre-incident counts). **Ratification requested** for the
   recovered manifest state; script retained as audit trail.

**Recorded M.5 boundary (not repaired):** the delegated path transports
cognition as it exists — prompt-level outputs (fabricated execution), empty
trace ids in `execute_persona_only`, `adjudication_outcomes={}` /
`memory_outputs=()` (inert arbitration / memory persistence), no provider
adapter invoked on the delegated path (R3 authority preserved; provider
wiring = M.5 successor work). Pre-fix `MappingProxyType`→repr leakage in the
bridge renderer was corrected bridge-side (`_delegation_jsonable`); engine
internal freezing untouched.

**Sourcing decisions pinned at the seam (documented, reviewable):**
`repo_root` = `Path(__file__).parents[2]` (house precedent);
`execution_id` = `context.execution_id` → `request_id` → loud error;
`stage_id` = `cluster_id` → `assembly_id` → `persona_id` → `"persona"`;
delegated output text = `outputs["output"]` string else canonical JSON.

**Status:** S3 COMPLETE. **PAUSED** — S6 not started. Awaiting tech-lead
review of stage acceptance + the two governance ratifications above.

### 16.24 S6 cycle — S3 review rulings, DR-S6 ruling, execution record

#### 16.24.1 S3 review rulings (tech lead, recorded substantially as issued, 2026-09-30)

- **S3 COMPLETE / S3 ACCEPTED.** The stage executed exactly within its
  authorised boundary.
- **Crossing-baseline amendment RATIFIED** — `CHORAIS_COGNITION_BASELINE`
  includes `chorais/runtime/persona_executor.py`; the seam is a sanctioned
  standing crossing (§16.23 governance item 1 closed).
- **XM8 manifest recovery RATIFIED** — recovered manifest state confirmed;
  script retained as audit trail (§16.23 governance item 2 closed).
- **M.5 observations CONFIRMED — no remediation required.**
- **Advancement authorised: M.4.4 / S6 (not S4)** per approved sequencing
  S1 → S2 → S3 → **S6** → S4 → S7 → S5 → S8. Rationale carried from R10: the
  bridge is not fully demonstrable until `DelegationRequest.query` reaches
  rendering. Pause after S6 for review before advancing into the D-8
  identity lifecycle work of S4.

#### 16.24.2 DR-S6 — renderer query wiring (tech lead, recorded substantially as issued, 2026-09-30)

Frame: S6 is a **query-lineage repair**, not a prompt-system redesign. M.4
establishes request delivery, boundary wiring, query lineage and response
return — not the final prompt-projection architecture.

- **DR-S6-1 APPROVED — Option P (producer-side repair).** The prompt builder
  emits the structure expected by the renderer; the renderer is NOT taught
  carrier-fallback semantics (no `query` → `input_payload["query"]` →
  `instructions["user_intent"]` precedence). Single canonical lineage;
  renderer contract unchanged; producer satisfies renderer contract.
- **DR-S6-2 APPROVED — query source is `context.user_intent`, verbatim.**
  Canonical lineage: `DelegationRequest.query` → `ExecutionContext.user_intent`
  → prompt builder `query` field → renderer `query` key. `input_payload["query"]`
  is an ingress-specific placement, NOT the cognition-wide abstraction — do
  not use it as the source. CLI, simulation, delegation and future ingress
  paths converge on the same canonical task-input abstraction.
- **DR-S6-3 APPROVED — permissive render.** Populate USER when a query
  exists; render empty USER when it does not; do NOT raise. The S1 loud-fail
  ruling applies to authority-boundary contracts; prompt rendering is not an
  authority boundary. S6 is not authorised to redefine what constitutes a
  valid cognition request. Existing query-less renderer use remains valid;
  the determinism verification surface stays untouched.
- **DR-S6-4 CONFIRMED — scope.** `cognition/renderer/text_renderer.py` (CEIT
  chain) remains out of scope under R2 (preserve discipline, retire
  authority). The repair is engine-wide, not delegation-only: delegation
  exposed the defect; the defect predates delegation.
- **DR-S6-5 APPROVED — USER section carries the query only, verbatim.** No
  memory values, governance metadata, execution context, persona metadata,
  behaviour descriptors or runtime metadata in USER; those remain in their
  existing structured locations. USER is the canonical task request.
- **Architectural clarification recorded (future cognition-design
  observation, NOT implemented in M.4):** Persona Specification → Cognition
  Context → Prompt Projection is out of scope. Working principle: persona
  files are cognition specifications; prompts are projections of cognition
  specifications. Future cognition work may formalise Persona →
  CognitionContext → PromptProjection. M.4 establishes only the canonical
  task-input lineage above.

#### 16.24.3 S6 execution record (2026-09-30)

**Scope executed (query-lineage repair, Option P):**

- Authorised surface: `cognition/prompt_builder/persona.py` —
  `PersonaPromptBuilder.build` emits the top-level `query` key sourced from
  `context.user_intent` verbatim. Renderer (`cognition/provider/render.py`)
  untouched; its existing contract is now satisfied by the producer.
- Out of scope (rulings): `cognition/renderer/text_renderer.py` (R2),
  renderer fallback semantics (DR-S6-1), loud-fail on missing query
  (DR-S6-3), USER content beyond the query (DR-S6-5).
- Validation mandate (readiness §7): renderer USER-section test — delegation
  `query` flows through to rendered output; unit + golden (happy paths) +
  dark (failure modes/bad inputs) + integration through the S3 seam.

**Mutation inventory:** Production (1 extended):
`cognition/prompt_builder/persona.py` — `PersonaPromptBuilder.build` emits
the top-level `query` key (`context.user_intent` verbatim; 4-line lineage
comment citing DR-S6-1/2); renderer untouched (DR-S6-1). Test (4 new +
1 amended): S6 unit 8 / golden 7 / dark 8 / integration 4 (lineage source,
decoy non-canonical, verbatim carriage, permissive render, USER isolation,
renderer-taught-no-fallbacks pinning, pre-S6 key-set preservation (M-S8),
real-seam delegation lineage); `tests/smoke/test_prompt_generation_output.py`
prompt-key allowlist gains `"query"` with the ruling chain cited (amend +
ratification precedent). Results artefacts: 5 JSONs (`s6-validation`,
`s6-xm8-lockdown`, `s6-golden-census`, `s6-cognition-regression`,
`testsuite-M4`). Report: `docs/design/cognition/s6-implementation-report.md`.

**Validation (all green, final code state):** scoped S6 27/27 (unit 8 /
golden 7 / dark 8 / integration 4 — golden = happy paths, dark = failure
modes, actively both) → `s6-validation.json`; XM8 lockdown 3/3 →
`s6-xm8-lockdown.json` (neither `prompt_builder/persona.py` nor
`provider/render.py` is manifest-pinned — NO re-pin required); golden census
340/340 (62 files; S3's 333 + exactly the 7 new S6 golden, no drift) →
`s6-golden-census.json`; cognition regression 3538/3538 →
`s6-cognition-regression.json`; full regression **17729/17729** (0 failed,
0 timeout, 17 standing skips) → `testsuite-M4.json` (delta vs S3 evidence
17702 = exactly +27). Full-regression run 1 failed 1 (smoke allowlist
predating `query`); smoke amended, smoke re-run green, full re-run green.
x499 passed in-run (stochastic latent concern — no action). Mutated
production file diagnostics-clean.

**One governance item raised for tech-lead review (standing principle):**
smoke prompt-key allowlist amendment (§5.1 of the S6 report) — additive key,
ruling chain cited, no assertion weakened. **Ratification requested** per
the S3 amend-and-ratify precedent.

**Recorded friction (not repaired — surfaces outside S6 scope):** six
cognition tooling/ingress `_build_context` fixtures hardcode
`user_intent="analysis"` while the real query rides
`input_payload={"query": query}` (`cognition/cli/main.py`,
`cognition/simulation/cli.py`, `cognition/tools/benchmark.py`,
`cognition/tools/debug_personas.py`, `cognition/ui/cluster_viewer.py`,
`cognition/ui/persona_viewer.py`, plus the smoke fixture). Under the
ratified lineage those paths render USER="analysis", not the CLI/UI query —
the user-visible consequence S6 exposed; the friction predates S6 (recorded
in the M.3 materialisation analysis). DR-S6-2 names the convergence, but
the surfaces sit outside the S6 mutation scope — repair requires a fresh
tech-lead ruling (§5.2 of the S6 report).

**M.5 boundary unchanged:** fabricated execution, absent provider execution,
inert consensus/arbitration/traces untouched — S6 changes what is
observable, not what is executed.

**Status:** S6 COMPLETE. **PAUSED** — S4 (D-8 identity lifecycle) not
started. Awaiting tech-lead review of stage acceptance + the
smoke-amendment ratification + the ingress-convergence disposition.

### 16.25 S4 cycle — S6 acceptance rulings, cluster-deferral ruling, execution record

#### 16.25.1 S6 acceptance + advancement rulings (tech lead, recorded substantially as issued, 2026-09-30)

- **S6 COMPLETE / S6 ACCEPTED.** Producer-side repair, renderer unchanged,
  canonical task-input lineage, no precedence chain, no carrier guessing,
  no prompt-system redesign. The accepted lineage — `DelegationRequest.query`
  → `ExecutionContext.user_intent` → `PromptBuilder.query` →
  `Renderer.query` — is the canonical task-input path for M.4.
- **Smoke allowlist amendment RATIFIED.** `query` is now a legitimate and
  expected part of the prompt-builder output contract; the amendment is
  additive; no assertion weakened; no further action required.
- **Ingress convergence observation RECORDED — LC-M4-S6-INGRESS**
  (latent concern; title: "Canonical user_intent convergence"). Several
  cognition ingress paths construct `ExecutionContext` using synthetic
  `user_intent` values while carrying the real task elsewhere; S6
  established the canonical task-input lineage; remaining ingress surfaces
  (`cognition/cli/main.py`, `cognition/simulation/cli.py`,
  `cognition/tools/benchmark.py`, `cognition/tools/debug_personas.py`,
  `cognition/ui/cluster_viewer.py`, `cognition/ui/persona_viewer.py`, + the
  smoke fixture) should eventually converge onto the same lineage.
  Classification: pre-existing; non-blocking; not an S6 / prompt-builder /
  renderer defect. A future ruling is required before any changes to those
  ingress paths. Do not repair during S4; do not reopen S6; do not widen
  implementation scope.
- **R10 CLOSED.** S6 evidence demonstrates `DelegationRequest.query`
  survives traversal through the real delegation seam and reaches the
  rendered USER section; R10's demonstrability requirement is satisfied.
- **Architectural observation recorded (future cognition design, NOT M.4):**
  persona files are cognition specifications; prompts are projections of
  cognition specifications. Persona templates, persona filter files,
  provider-specific prompt templates, reasoning-modality prompt
  projections, cognition-context projection engines and semantic prompt
  synthesis remain future cognition architecture concerns, explicitly out
  of scope for M.4. Current M.4 principle: `query` is the canonical task
  input; `query` is not the prompt; M.4 establishes task-input lineage only.
- **Advancement authorised: M.4.4 / S4 — Determinism Identity Lifecycle**
  under the ratified D-8 (counter scope: per scena execution). Validation:
  unit + integration + golden + dark at minimum. Pause immediately upon S4
  completion; do not self-authorise S7.

#### 16.25.2 Cluster deferral ruling (tech lead, recorded substantially as issued, 2026-09-30)

Anything to do with clusters is a **deferred item**: clusters will be dealt
with in a later phase, possibly outside the M tranche entirely. Binding for
the remainder of M.4 (and recorded for successor-phase planning):

- No new cluster-specific implementation work during M.4 stages.
- No new cluster-specific test scenarios during M.4 stages.
- Inherited S3 regression surfaces that exercise cluster fan-out through
  the seam remain binding regression evidence (they must stay green) —
  keeping them green is regression, not new cluster work.
- Cluster considerations surfaced during S4–S8 (e.g. cluster-level identity,
  `ActorType.CLUSTER` delegation wiring, cluster-scoped counters) are
  **logged deferred**, not implemented.

#### 16.25.3 S4 execution record (2026-09-30)

**Scope executed (D-8 determinism identity lifecycle, ratified readiness
§9):**

- Mutation surface (authorisation package S4): extension of
  `chorais/natos/execution_identity.py` — delegation identity computation
  per §9.1 (execution_id, stage_id, actor_reference, actor_type, stable
  context-values hash, execution-parameters hash, delegation counter),
  wall-clock excluded from the hash representation (§9.2, x8133
  `_stable_meta` precedent; metadata remains operationally present, M-S9).
- Delegation counter (§9.3): Chorais-assigned, per-execution monotonic
  ordinal (analog to `tool_invocation_counter`), scope **per scena
  execution** (DR-1); assigned at delegation time; carried in request
  `runtime_metadata` (stable fields only) and echoed into response
  `replay_metadata` (§9.4 identity consumers).
- Stable envelope identity: the S3 uuid-envelope-id observation (S3 report
  §5.5) is resolved — request/response envelope ids become
  identity-derived (stable under identical logical inputs).
- Guards (§9.5): fresh-hub regression guard (two fresh hubs + identical
  logical inputs ⇒ identical delegation identity) + replay
  non-re-delegation assertion (D-7). Failure semantics (§9.6): identity
  computation failure ⇒ delegation fails loudly (M-S9).
- Cluster deferral (§16.25.2) applies: no cluster-specific identity work,
  no cluster-specific test scenarios.

**Mutation inventory:** Production (3 extended, zero created — M-S10):
`chorais/natos/execution_identity.py` (delegation-identity section:
`_LIFECYCLE_HASH_SENTINEL` + `_normalise_lifecycle_stamps`/`_stable_value`
x8133 mirror, `DELEGATION_IDENTITY_INPUTS` §9.1 register,
`compute_stable_values_hash`, `compute_delegation_identity` — sorted
components + canonical JSON + sha256 mirroring `ExecutionIdentity.create`;
§9.6 typed loud failures; stays stdlib-only);
`chorais/runtime/persona_executor.py` (`_next_delegation_counter` —
per-scena-execution ordinal, §9.6 loud on corrupt state;
`_build_delegation_request` assigns counter + computes identity and carries
both in `runtime_metadata`; `_materialise_delegation_request` §9.6 identity
gate + stable `delegation-request-<identity>` id (closes S3 §5.5);
`_dematerialise_delegation_response` §9.4 replay-echo validation;
`uuid4` import removed); `cognition/engine/runtime.py` (facade echoes
counter/identity verbatim into `replay_metadata` — no re-derivation, S1
crossing freeze; response envelope id derives from the echoed identity,
operational uuid fallback retained for identity-less responses). Delegation
contract family byte-untouched (frozen; pair rides the approved permissive
`runtime_metadata`/`replay_metadata` mappings). Test (4 new + 2 amended):
S4 unit 37 / dark 14 / golden 8 / integration 8 (67 total — identity
determinism + §9.1 register + every-input discriminates; §9.2 wall-clock
normalisation + caller non-mutation; counter lifecycle monotonic/reset/
default-green/placement; seam carriage + recompute-from-request-fields;
stable envelope ids + §9.6 gate; §9.4 replay-echo enforcement incl. pre-S4
compatibility path; §9.5 fresh-hub guard through the real bridge +
non-vacuity; counter ordering through the real bridge; D-7 recorded-artefact
consumption without re-delegation + identity-stable lookup;
`raw_output['delegation_response']` recording property; typed failure
semantics). S3 amendments (S6 smoke-amend precedent, ratification
requested): unit `test_full_field_mapping` runtime_metadata pin extended
(keyed provider/model + counter == 1 + 64-hex identity) + `_response`
helper made request-aware (mirrors the real facade echo);
integration `test_envelopes_round_trip_through_json` request now carries
the D-8 pair (passes the §9.6 materialisation gate) + asserts the
identity-derived request envelope id and the facade replay echo. Results
artefacts: 5 JSONs (`s4-validation`, `s4-xm8-repin`, `s4-golden-census`,
`s4-cognition-regression`, `testsuite-M4`). Report:
`docs/design/cognition/s4-implementation-report.md`.

**Validation (all green, final code state):** scoped S4 67/67 (unit 37 /
dark 14 / golden 8 / integration 8 — golden = happy paths, dark = failure
modes, actively both) → `s4-validation.json`; XM8 lockdown 3/3 POST-RE-PIN
→ `s4-xm8-repin.json` (`persona_executor.py` re-pinned `ee56a8e4…` →
`62704827…`; `execution_identity.py` and cognition surfaces verified NOT
manifest-pinned before mutating; manifest updated in place — S3 recovery
lesson honoured, never overwritten from git HEAD); golden census **348/348**
(63 files; 340 + exactly the 8 new S4 golden, no drift) →
`s4-golden-census.json`; cognition regression **3538/3538** (unchanged) →
`s4-cognition-regression.json`; full regression **17796/17796** (0 failed,
0 errors, 17 standing skips) → `testsuite-M4.json` (delta vs S3 evidence
17729 = exactly +67). x499 passed in-run (stochastic latent concern — no
action). No new fastlane-SLA or worker-saturation behaviour observed (S2
observations remain recorded, non-blocking).

**Governance items raised for tech-lead review (standing principle):**

- §5.1/§5.2 — the two S3 stale-pin amendments (additive/strictly-more;
  ruling chain cited in-line) — **ratification requested** per the S6
  smoke-amend precedent.
- §5.3 — counter placement sourcing decision: `metadata["runtime"]` was
  DISPROVEN during implementation (`_initialize_context` at
  `persona_executor.py:205-209` wholesale-replaces it per persona execution
  — repro'd before choosing); counter lives at **metadata top level**
  (persists across persona executions sharing one execution context =
  exactly the DR-1 scope). Leak-safety re-verified for the new placement
  (X.9 reads only `governanceMetadata`; executor/cluster keyed access only;
  scena_runtime never reads context metadata; golden census drift-free).
  Cluster-side counter behaviour deferred per §16.25.2.
- §5.4 — per-ATTEMPT counter semantics record: the ratified analog
  (`tool_invocation_counter`) increments before the try
  (`stage_executor.py:1076`, `tool_invoker.py:226`), so a failed crossing
  consumes its ordinal and retries advance — every issued request carries a
  distinct identity (replay-correct). Test pins the ratified-analog
  semantics.

**M.5 boundary unchanged:** fabricated execution, absent provider
execution, inert consensus/arbitration, adapter hardcoding, hydration loss,
governance/tool/memory activation untouched — S4 changes what is identified
and replay-locatable, not what is executed (Ruling 11). Forward note: the
§9.4 second consumer (bounded-asset referencing under the scena seal,
X.8.1.N) is future consumer work; S4 delivers the identity and the recorded
artefact.

**Status:** S4 COMPLETE. **PAUSED** — S7 (Mode B CLI uplift) not started,
not self-authorised. Awaiting tech-lead review of stage acceptance + the
ratification requests above, then advancement to S7 per the approved
sequencing (S1→S2→S3→S6→S4→**S7**→S5→S8).

### 16.26 S7 cycle — S4 acceptance rulings, advancement, execution record

#### 16.26.1 S4 acceptance + advancement rulings (tech lead, recorded substantially as issued, 2026-09-30)

- **S4 COMPLETE / S4 ACCEPTED.** Implementation, validation, determinism
  verification, golden validation, regression testing, XM8 re-pin activity
  and pause discipline reviewed and accepted. D-8 is now considered
  implemented in accordance with the ratified design, readiness package,
  authorisation package and DR-1 ruling. Accepted outcomes: stable-field
  identity construction; wall-clock exclusion from hash representation;
  per-scena-execution delegation counters; Chorais-side identity ownership;
  replay-metadata echo semantics; identity never re-derived by Cognition;
  loud failure semantics; stable delegation-request/response identities.
  Consistent with D-8, DR-1, x8133 lineage, M-S9 and R12; within approved
  mutation authority.
- **Stale-pin amendments RATIFIED.** The three S3 stale-pin amendments are
  accepted: D-8 materially changes identity behaviour and the amended
  assertions are stricter and more correct than the prior assumptions; no
  weakening occurred; no rollback required. Recorded within the S4
  materials.
- **Counter placement RATIFIED.** The implementation discovery is accepted:
  the attempted placement under `metadata["runtime"]` was disproven by
  implementation evidence; the accepted placement is **top-level metadata**
  (`metadata["delegation_counter"]`). Preserves per-scena-execution scope
  exactly as ruled in DR-1; survives multiple persona executions sharing one
  execution context; introduces no cluster semantics; alters no governance
  visibility. Cluster interactions remain deferred under §16.25.2.
- **Per-attempt counter semantics RATIFIED** (now authoritative).
  Delegation ordinals are consumed when ISSUED, not when completed:
  issue request → allocate ordinal → attempt execution; failure consumes
  the ordinal; retry receives a new ordinal. Distinct requests carry
  distinct identities; replay lineage remains correct; behaviour matches
  the ratified `tool_invocation_counter` precedent.
- **Cluster deferral CONFIRMED.** The §16.25.2 ruling remains in force for
  the remainder of M.4: no cluster-specific implementation or test work, no
  `ActorType.CLUSTER` extension, no cluster-scoped identity/counters/
  delegation semantics. Inherited cluster regression surfaces remain
  required regression evidence only. Cluster implications discovered later
  are recorded and deferred, never implemented.
- **x499 unchanged** — latent concern, non-blocking, not attributable to
  S4; no diagnosis tranche authorised; monitoring only.
- **Advancement authorised: M.4.4 / S7 — Mode B CLI Uplift** per the
  approved sequencing (S1→S2→S3→S6→S4→**S7**→S5→S8). Validation: unit +
  integration + golden + dark minimum, plus mutation inventory, validation
  report, rollback verification, session-log update. Pause immediately upon
  S7 completion; do not self-authorise S5.
- **S7 clarification (binding, restated).** Extract command ownership, CLI
  semantics and CLI alignment patterns. Do NOT preserve fabricated handlers,
  fabricated traces, fabricated registry output or fabricated replay paths.
  Retain ownership where valid; replace stale implementation where
  necessary. One cognition runtime; one cognition implementation; one
  delegation bridge; no duplicated execution logic.

#### 16.26.2 S7 execution record (2026-09-30)

**S7 — Mode B CLI uplift.** Executor: Zed (GC). Authorisation: M.4.4
implementation directive (S4-acceptance advancement ruling). M-S7 lifted for
the authorised surfaces only; the M.4.2 ownership review remained
authoritative throughout.

**Investigation (pre-mutation, no mutations during analysis):** the two
pre-existing CLI surfaces verified in full — `cognition_commands.py` (8B.10
semantic-pipeline design: file-based run/explain/inspect; dormant
`cognition.execution_integration` dependency; V2 envelope display;
registration functions defined-but-unreachable) and `cognition_integration.py`
(engine-runtime design: query-based run/inspect/trace/replay; real facade
import; CLIOutputWrapper alignment; all five handlers stub-filled with
fabricated registry data/trace timestamps/replay results and hardcoded
execution ids). `chorais/cli/main.py` registration mechanism mapped (inline
subparsers in `_build_parser`; inline dispatch in `main()`; global
error path via `format_cli_error_output`); confirmed ZERO cognition
references (M.4.2 finding re-verified). XM8 manifest checked before any
mutation: `chorais/cli/main.py` and both cognition CLI files NOT pinned
(only `chorais/runtime/persona_executor.py` and `chord/cli.py` are) — no
re-pin expected. Batch-F alignment evidence reviewed (D-24/D-25: designed
integration points; per-CLI output defaults; `CLIOutputWrapper` has zero
live callers; `NatosEnvelopeV2` imported only by the dead CLI file).
Dormant-pipeline coupling confirmed: `tests/phase8b9_integration_tests.py`
imports `execution_integration` (S5 relevance only, untouched in S7).

**Design (recorded in `docs/design/cognition/s7-implementation-report.md`
§1–§2):** `cognition_integration.py` = authoritative **registered** Mode B
surface (query-based `run` + registry-backed `inspect`; the engine-runtime
ownership direction per R6/R7); `cognition_commands.py` = retained
file-ergonomics surface (file content → verbatim query → the SAME shared
core) with an unwired alternate registration (R6; final disposition S5).
One shared core (`run_cognition_delegation`): Chorais-side identity
(`compute_delegation_identity`, counter = 1 fresh CLI execution — DR-1
fresh-context semantics) → authoritative materialisation
(`PersonaExecutor._materialise_delegation_request`) → ONE bridge
(`CognitionEngineRuntime.execute_delegation`, hub passed through — R5) →
loud dematerialisation (`PersonaExecutor._dematerialise_delegation_response`)
→ real V1 response envelope emitted (json/yaml/text; no V2 re-wrapping —
R1). `inspect` backed exclusively by real hub snapshot surfaces
(`get_persona_snapshot`/`get_cluster_snapshot`/`get_provider_snapshot`).
Errors via `format_cli_error_output` (the standard CLI error surface) +
exit 1. Mode A untouched (clean-room; LC-M4-S6-INGRESS protected).

**Mutations (production, 4 files — no new production files, R12):**
`chorais/cli/cognition_integration.py` (rewritten in place — registered
Mode B surface + shared core + emit), `chorais/cli/cognition_commands.py`
(rewritten in place — retained file ergonomics; all stale 8B.9 pipeline
content and fabricated surfaces removed), `chorais/cli/main.py` (3 surgical
edits: top-level import; registration after the governance group; dispatch
between governance and abyss, passing the standard version context),
`chorais/runtime/cli_lsp_schema_snapshot.json` (additive CLI-schema
amendment — see governance items). Tests: 4 new files
(`tests/{unit,golden,dark,integration}/test_hitl_3_batch_m_s7_cli_mode_b_*.py`) —
25 unit / 9 golden / 10 dark / 9 integration = 53.

**Validation:** scoped S7 **53/53** (unit 25, golden 9, dark 10,
integration 9; 100%) → `s7-validation.json`; XM8 lockdown **PASS** — no
re-pin required (no manifest-pinned file mutated; verified before mutation)
→ `s7-xm8-repin.json`; golden census **357/357** (348 + exactly the 9 new
S7 goldens, no drift) → `s7-golden-census.json`; cognition regression
**3538/3538** (unchanged — Mode A and cognition internals untouched) →
`s7-cognition-regression.json`; full regression **17849/17849** (17
standing skips) → `testsuite-M4.json` (delta vs S4 evidence 17796 =
exactly +53). x499 passed in-run (stochastic latent concern — no action).
S2 observations (worker saturation; SDK fallback; hydrator
`envelope_version`) remain recorded, non-blocking.

**Governance items raised for tech-lead review (standing principle):**

- §5.1 — CLI schema snapshot amendment: `cli_lsp_schema_snapshot.json`
  pins the parsed CLI command surface; the authorised registration added
  `cognition`, so the freeze guard (`test_runtime_api_freeze_x141.py::
  test_cli_schema_snapshot_frozen`) failed on first full run. Amended
  additively using the test's own parse algorithm: exactly ONE `cognition`
  entry added, ZERO removed, ZERO drifted (proven before write); test not
  weakened. **Ratification requested** per the S6 smoke-amend precedent.
- §5.2 — **DR-S7-1 (decision request): Mode B delegation-policy
  consultation.** DR-S3 ruled DelegationProfile consultation for the
  workflow seam; the CLI ingress resolves actors through the single
  resolver path where authored PersonaIR governance metadata is not on-path
  (hub adapters are raw payloads/engine models — verified). S7 implements
  **no consultation** (the CLI command is itself the explicit delegation
  request) and requests a ruling: (i) consult-when-authored with
  CLI-authorised default (reusing `PersonaExecutor._delegation_policy`/
  `_delegation_authorised`), (ii) strict seam parity (renders Mode B
  unusable for unauthored stdlib personas), (iii) none (implemented;
  future governance-ingress design).
- §5.3 — Consolidation disposition: the M.4.2 duplicate-intent pair is
  resolved to ONE registered surface (argparse forbids a second `cognition`
  subparser); `cognition_commands.py` retained as the unwired alternate
  registration with real bridge-backed handlers — final disposition at S5
  per R6/R9. **Ratification requested.**
- §5.4 — Positive evidence recorded: the default persona (`analyst@1.0.0`)
  resolves through the hub-first → stdlib-fallback chain when run without
  `--persona` — the single resolution path (R5) proven live through the
  CLI (integration test).
- §5.5 — Fabricated-surface disposal register: explain/trace/replay
  handlers, fabricated registry data, hardcoded execution ids, the
  `cognition.engine` stub import trap, the dormant pipeline dependency, V2
  display wrapping, `--cluster` (cluster deferral §16.25.2), per-command
  `--output` (superseded by global `--output-format`),
  `CLIOutputWrapper` usage (zero-live-caller Batch-F surface; live
  standard alignment used), `setup_cognition_standalone_commands` (Mode A
  owns the standalone CLI) — all extracted-or-rejected per the binding S7
  clarification.

**M.5 boundary unchanged:** the CLI surfaces the engine's existing outputs
(`selected_persona_id`/`selected_output`/`cluster_prompt`); fabricated
orchestration outputs, absent provider execution, inert consensus/
arbitration, adapter hardcoding, hydration loss, governance/tool/memory
activation remain M.5 work (Ruling 11). S7 wires delivery, not cognition
capability.

**Status:** S7 COMPLETE. **PAUSED** — S5 (pseudo-envelope retirement,
amended sequencing per R9) not started, not self-authorised. Awaiting
tech-lead review of stage acceptance + the §5 ratification/decision
requests, then advancement per the approved sequencing
(S1→S2→S3→S6→S4→S7→**S5**→S8).

### 16.27 S5 cycle — S7 acceptance rulings, advancement, execution record

#### 16.27.1 S7 acceptance + advancement rulings (tech lead, recorded substantially as issued, 2026-09-30)

- **S7 COMPLETE / S7 ACCEPTED.** Implementation, validation, CLI
  integration review, golden validation, regression testing and pause
  discipline reviewed and accepted. The Mode B CLI uplift is judged
  compliant with R6, R7, R8, R9, R12 and the approved M.4 sequencing.
  Accepted outcomes: one cognition runtime; one cognition implementation;
  one delegation bridge; one registered Mode B surface; Mode A preserved;
  Mode B functional; shared execution core; no duplicate cognition logic;
  no fabricated 8B.9 pipeline retained; real bridge exercised. The
  architectural distinction is execution context, not cognition
  implementation — exactly the R7/R8 outcome.
- **Snapshot amendment RATIFIED.** The amendment to
  `chorais/runtime/cli_lsp_schema_snapshot.json` is accepted: the cognition
  command is now a legitimate registered CLI surface; the amendment is
  additive; no command removed; no command altered; no assertion weakened.
  Recorded as "snapshot amendment ratified" within the S7 execution record.
- **DR-S7-1 RESOLVED — Option (iii) accepted.** No delegation-policy
  consultation at the CLI ingress for S7. DR-S3 established
  DelegationProfile consultation for the workflow seam; the CLI ingress
  does not currently possess the same authored governance metadata path
  (evidence accepted). The command itself is treated as the explicit
  delegation request. Classification: future governance-ingress design —
  not an S7 defect, not an S7 blocker. Any future governance-ingress
  design must be separately ruled. Do not widen S7 scope; do not retrofit
  consultation logic during M.4.
- **Consolidation disposition CONFIRMED.** The duplicate-intent pair is
  reduced to one registered surface; the retained file-level split is
  accepted under R6/R9. Final consolidation disposition remains an S5
  concern. No further S7 work required.
- **Cluster deferral CONFIRMED** — §16.25.2 remains in force: no
  cluster-specific implementation, no cluster-specific CLI work, no
  cluster-specific cognition command extensions. Cluster implications
  during S5/S8 are recorded and deferred, never implemented.
- **LC-M4-S6-INGRESS unchanged** — open recorded concern; informational
  only; no repair authorised during S5 or S8.
- **Validation review accepted** — scoped/XM8/golden/cognition/full green;
  rollback verified; the CLI-schema guard amendment handled correctly
  within the established amendment-and-ratify precedent.
- **Architectural observation RECORDED (proof required, do not
  implement):** M.4 now demonstrates Request → Delegation → Cognition →
  Response through BOTH workflow execution (S3/S4 seam evidence:
  `tests/{integration,golden}/test_hitl_3_batch_m_s{3,4}_*.py`) AND Mode B
  CLI execution (S7 evidence:
  `tests/integration/test_hitl_3_batch_m_s7_cli_mode_b_integration.py`).
  This closes the principal bridge-demonstrability objective for M.4.
  Prompt-projection architecture, persona-semantic projection and
  cognition-context projection remain future cognition design work; no
  prompt-architecture work is authorised within S5.
- **Advancement authorised: M.4.4 / S5 — Pseudo-Envelope Retirement**
  under D-10, R6, R9 and the approved sequencing. Binding conditions:
  before retirement, extract useful ownership / command semantics / CLI
  alignment behaviour; do not preserve fabricated handlers, traces,
  registry output or replay paths; retire stale implementation only after
  useful behaviour is adopted or explicitly rejected per R9; execution is
  replace-not-preserve per D-10. Validation: unit + integration + golden
  + dark minimum, plus mutation inventory, validation report, rollback
  verification, session-log update. Pause immediately at S5 completion;
  do not self-authorise S8.

#### 16.27.2 S5 execution record (2026-09-30)

**Standing principle recorded (tech-lead directive, binding for all future
stages):** any recommendation to retire a working code file must show (a) the
number of connections and callers to that file/module, (b) what the file
does, (c) why it exists at the moment, and (d) non-biased for/against
evidence. An orphaned piece of code is not by itself sufficient for a
retirement judgement — retirement is a tech-lead decision based on the
evidence supplied. Carried in `docs/design/cognition/s5-implementation-report.md`
§2.2 and §5.2; applied to every S5 retirement decision.

**S5 execution — D-10/R6/R9 pseudo-envelope retirement.** Mutations:

- `cognition/execution_integration.py` **DELETED** (514 LOC) — the D-10
  pseudo-envelope surface (`CognitionContext`, `CognitionSemanticPipeline`
  with its fabricated envelope stage, six fabricated command handlers,
  `CognitionIntegrationRegistry`). R9 extraction review performed before
  retirement: every retired class duplicates an intent already owned by a
  live authoritative surface (CLI version context + S1 contracts; S2 NATOS
  delegation kinds; S3/S4 bridge; hash-chained `cognition/trace/engine.py`;
  the six `chorais/observability/*V1.py` tools; standard CLI dispatch).
  **Nothing adopted, nothing fabricated preserved** — replace-not-preserve
  honoured.
- `tests/phase8b9_integration_tests.py` **surgically excised** (444 → 386
  lines): retired import block, `TestCognitionIntegration` class + banner,
  e2e cognition step + `inference` assertion removed; docstring renumbered
  5 → 4 live components. All four live surfaces retained (Abyss / Governance
  / Mesh / Provider); post-excision direct run: 13 tests — 11 passed, 2
  failed, both failures the pre-existing M.2-classified ones
  (`CompatibilityStatus` NameError; ComplianceAuditor drift), unchanged by
  the trim as predicted.
- 4 new S5 test files (unit 11 / golden 7 / dark 12 / integration 7 = 37
  tests) mirroring the S7 harness patterns.
- **No XM8 re-pin required** — `lockdown_manifest.json` carries zero
  references to `execution_integration` or `phase8b9`; no pinned file
  mutated.

**Validation (all green):** scoped 37/37
(`s5-validation.json`); golden census 364/364 = 357 baseline + 7 new
(`s5-golden-census.json`); cognition regression 3538/3538 unchanged
(`s5-cognition-regression.json`); full regression **17,886 passed / 0 failed
/ 17 standing skips** = 17,849 + 37 new S5 tests
(`testsuite-M4.json` regenerated at S5 final state).

**Discovery-set correction (S1 precedent):** the prior expectation that the
excision would remove 3 failing tests from the full-suite count (−3 →
17,846) was an assumption error. Proven: `pyproject.toml` has no
`python_files` override (pytest default collection = `test_*.py` /
`*_test.py`), `chord_test_runner.discover_tests()` globs `test_*.py`, and
the S7 `testsuite-M4.json` recorded 17,849 passed / 0 failed while the
phase8b9 file carried 3 failures — therefore
`tests/phase8b9_integration_tests.py` is OUTSIDE the governed discovery set
(consistent with M.2 closure §3.2), the excision contributes **delta 0**, and
the correct expectation (17,849 + 37 = 17,886) was confirmed empirically.
Do NOT add the file to discovery (would import 2 pre-existing failures into
the governed suite). Baseline corrected with evidence; no design-doc
amendment (M.4.2 ownership-doc references to "retire the test file in the
same mutation" are documentation drift → M.6; no ownership decision
changes).

**Git-HEAD drift caveat (rollback-critical; S3-incident pattern):**
`git diff HEAD` conflates the S5 excision with pre-existing uncommitted
drift: `tests/phase8b9_integration_tests.py` at HEAD is 506 lines and
carries 62 lines of M.2-era provider-authority content
(`ProviderRegistry`/`ProviderInvoker` imports + tests + e2e provider step)
that the pre-S5 working tree had already trimmed. The pre-S5 working tree
(444 lines) — not HEAD — was the authoritative baseline. Rollback for the
test file = reverse-apply the five documented S5 edits;
`git checkout HEAD -- tests/phase8b9_integration_tests.py` is PROHIBITED
(would resurrect retired drift). For `cognition/execution_integration.py`,
HEAD ≡ pre-S5 (verified pure 514-deletion), so `git checkout HEAD --` is
exact there.

**`chorais/cli/cognition_commands.py` final disposition — RETAIN
(recommendation, tech lead to ratify):** standing-note evidence recorded in
the S5 report §5.2 — production callers = 0 (unwired
`setup_cognition_commands`; authoritative registration via
`cognition_integration.register_cognition_subcommand`); test callers = 4
files (S7 unit/golden/integration + S1/S2 `CHORAIS_COGNITION_BASELINE`
guards); post-S7 it is real bridge-backed file-ergonomics functionality
(file content → verbatim query → shared core → real V1 response envelope),
exercised by S7 golden+unit tests, R8-compliant; against: dead alternate
registration surface could drift. FOR outweigh AGAINST under R6/R8/M-S8;
**no mutation performed**.

**S5 disposition for ratification at review:** (1) S5 acceptance incl.
standing-note retirement evidence; (2) `cognition_commands.py` RETAIN
disposition; (3) discovery-set correction acknowledgement; (4) git-HEAD
drift caveat acknowledgement; (5) advancement ruling for S8 per the
approved sequencing (S1→S2→S3→S6→S4→S7→S5→**S8**).

**Behavioural statement:** no behavioural runtime change outside the
retired surface — the module had zero production callers; bridge chain
untouched and re-proven green post-retirement; cognition regression and
full regression green. After S5, no parallel cognition implementation
surface remains: one bridge, one contract family, one ingress path, one
response path, one replay path, one authoritative implementation.

**Cluster deferral (§16.25.2) — no cluster-specific work performed; none
discovered. LC-M4-S6-INGRESS unchanged (informational). x499 unchanged
(latent, non-blocking, not attributable to S5). S8 territory untouched:
`provider_invoker.py` provider-authority retirement (R2/R3), provider
dispatch surfaces, and the pre-existing `CompatibilityStatus` NameError
remain provider-surface work.**

**STATUS: S5 COMPLETE. PAUSED. S8 not started, not self-authorised.**

### 16.28 S8 cycle — S5 acceptance rulings, advancement, execution record

#### 16.28.1 S5 acceptance rulings received (tech lead, 2026-09-30)

- **S5 COMPLETE / S5 ACCEPTED** — implementation, retirement analysis,
  validation, regression evidence, golden validation, and pause discipline
  reviewed and accepted; compliant with D-10/R6/R9/R12 and the approved
  sequencing.
- **R9 extraction review ACCEPTED** — evidence for callers/connections/purpose/
  for-against demonstrates the retired classes duplicated authoritative
  functionality; "nothing useful remained" accepted; no recovery work required.
- **`cognition_commands.py` disposition RATIFIED — RETAIN** — retention
  arguments accepted (real bridge-backed behaviour, S7 validation evidence, R8
  ergonomics, shared execution core, no duplicate runtime); against-arguments
  noted; final consolidation remains an M.4-close or future disposition concern.
- **Discovery-set correction ACKNOWLEDGED** — `phase8b9_integration_tests.py`
  was never part of governed discovery; the observed delta (0) is the
  authoritative result (evidence correction, no documentation reopening).
- **Git-HEAD drift caveat ACKNOWLEDGED** — reverse-apply remains the
  authoritative rollback path for the trimmed test file (`git checkout HEAD --`
  prohibited there); the pure-deleted module may be restored from HEAD exactly.
- **Cluster deferral CONFIRMED** — §16.25.2 remains in force for the remainder
  of M.4.
- **Validation review accepted** — scoped / golden census / cognition regression
  / full regression green; XM8 not applicable; direct-run failures = the
  pre-existing M.2-classified issues.
- **Standing retirement principle bound** (S5 advancement directive): any
  recommendation to retire a working code file must show the number of
  connections and callers, what the file does, and why it exists; orphan status
  alone is insufficient — retirement is a tech-lead decision on non-biased
  for/against evidence. Applied in S8 (report §2.2).
- **Advancement authorised → M.4.4 / S8** (final stage) under the binding S8
  conditions: one cognition runtime / one delegation bridge / one provider
  authority path / one execution authority; retire only after ownership
  verified; friction → extend authoritative ownership; §16.25.2 in force;
  validation min unit/integration/golden/dark plus mutation inventory,
  validation report, rollback verification, session-log update; pause
  immediately; do not self-authorise any further M.4 work after S8.

#### 16.28.2 S8 execution record — provider-invoker authority retirement (2026-09-30)

- **Investigation (complete before mutation):** target
  `cognition/invocation/provider_invoker.py` (106 LOC, CEIT-1.5 skeleton:
  provider-existence + CIC-mode validation, deterministic JSON/text payload
  construction via `render_text_mode`, placeholder adapter invocation,
  silent error accumulation). Consumer census: production callers **0**; test
  callers **1 dedicated file** (`tests/cognition/test_provider_invoker.py`, 14
  tests, 100% dedicated); packaging **0**; XM8 manifest **0 references**;
  docs historical-only. Authoritative R3 surfaces verified live:
  `chorais/runtime/provider_runtime.py:invoke_provider` (X.9-gated),
  `chorais/provider/backend/interface.py:invoke_provider_backend`,
  `chorais/execution/provider/execution_runtime.py:invoke_request`,
  `chorais/runtime/persona_executor.py:_invoke_provider` (S3 seam).
  `ProviderInvokerV2` (`invocation_executor_v2.py`/`runtime_loop_v2.py` +
  b12/b13 test helpers) = unrelated V2 Callable alias — untouched. The M.2-
  retired `ProviderRegistry`/`ProviderInvoker` in `version_negotiation.py`
  explains the phase8b9 HEAD drift recorded at S5.
- **Mutations:** `cognition/invocation/provider_invoker.py` DELETED (106 LOC);
  empty `cognition/invocation/` namespace directory DELETED (incl.
  `__pycache__`; no `__init__.py`; no packaging enumeration — verified safe);
  `tests/cognition/test_provider_invoker.py` DELETED (180 LOC, 14 tests).
  4 new S8 test files created (unit 25, golden 8, dark 21, integration 7 = 61).
  Production file count decreased by 2; zero new production files (R12:
  mutation > extension > creation).
- **R9 extraction review:** all four module intents REJECTED — deterministic
  payload construction (owned by `PersonaExecutor._normalize_request` + the S1
  contract family); CIC-mode dispatch (text renderer itself is R2-preserved
  discipline per DR-S6-4; the wrapper has no consumer); placeholder adapter
  invocation (real execution = the X.9-gated R3 chain; the placeholder is the
  M.5 "fabricated execution" family); silent error accumulation (authoritative
  path fails loudly via typed errors + X.9 gate). Nothing adopted, nothing
  fabricated preserved.
- **Standing-note retirement evidence:** recorded in S8 report §2.2 — callers
  0 / 1 dedicated test file; purpose; why-it-exists (CEIT-1.5 ledger skeleton,
  dormant from creation, R2-ordered non-reuse, M.4.3 F1 pre-disposition
  "RESOLVED by R2/S8"); FOR (zero callers, F1 duplicate intent, R2/R3 ordering,
  fabricated-execution family, non-X.9 adoption risk); AGAINST (working code
  by the standing note's definition, irreversible deletion — mitigated by
  exact HEAD restore; discipline conceptually preserved elsewhere).
- **F1 RESOLVED:** `invoke_provider` now exists only as
  `chorais.runtime.provider_runtime.invoke_provider` (signature
  `(context, provider, request)`, X.9-gated, `__all__` authority triple) —
  proven by golden (signature + export honesty) and dark (CEIT-1.5 calling
  convention gone; no cognition namespace exposes the name).
- **Validation:** scoped 61/61 (unit 25 / golden 8 / dark 21 / integration 7)
  → `s8-validation.json` (one test-side fix during S8: `find_spec` raises
  `ModuleNotFoundError` when the parent namespace is deleted — treated as
  retirement proof via a `_module_spec_is_gone` helper; re-run green at final
  state); golden census 372/372 = 364+8 → `s8-golden-census.json`; cognition
  regression 3524/3524 = 3538−14 → `s8-cognition-regression.json`; full
  regression run 1: 17,905 passed / 0 failed / 17 skips + 2 file-level 30s
  timeouts (x78, x8132 — zero S8 contact; standalone rechecks 16/16 in 20.5s
  and 12/12 in 12.0s; arithmetic reconciles exactly: 17,905+28+17 = 17,950 =
  17,933+17) → preserved as `s8-full-regression-run1.json` +
  `s8-timeout-recheck-*.json`; rerun 2 (identical 4-worker /
  `FASTLANE_SLA_SEC=8` / `--only-failures` config): **17,933/17,933 passed,
  0 failed, 0 timeout, 17 standing skips — pass** → `testsuite-M4.json`
  regenerated. Exactly S5 baseline (17,886) − 14 + 61.
- **Contention disposition (S2 precedent):** recorded, non-blocking, not an S8
  regression — runner-heavy files near the 30s per-file cap under full-suite
  load; potential future config item (extend the Batch-K heavy-file 90s
  allowlist to x78/x8132) recorded only; no runner-tuning during M.4.
- **XM8:** no re-pin required (verified again post-deletion: the lockdown
  manifest has zero `cognition/invocation`/`provider_invoker` references; no
  pinned file mutated).
- **Git-HEAD:** both deletion targets verified byte-identical to HEAD before
  deletion (empty diff; 106/180 lines) — **no drift caveat needed this stage**;
  rollback = exact `git checkout HEAD --` per file + delete the 4 new S8 test
  files.
- **Behavioural statement:** no behavioural runtime change outside the retired
  surface — zero production callers; bridge chain untouched and re-proven
  (one-bridge facade capture green); authoritative X.9-gated provider path
  functional/stable + loud gate with input immutability; CEIT discipline
  preserved and proven; after S8 exactly one provider-execution authority
  (F1 resolved).
- **Observations:** `text_renderer` now has zero production consumers (stays
  regardless — DR-S6-4/R2 discipline; dedicated tests green within the 3524);
  `CompatibilityStatus` NameError (`phase8b9_integration_tests.py:335-338`,
  M.2 R-E.2 consequence) classified **B — not required for bridge
  integration**, deferred to M.5/cleanup with a tech-lead ruling requested
  (not fixed in S8 — outside the authorised mutation surfaces); docs-drift
  register recorded for M.6 (design/ruling records not amended); S1
  import-direction guard unaffected (the retired module was never a crossing
  file); clusters (§16.25.2) — none discovered; LC-M4-S6-INGRESS unchanged;
  x499 unchanged (passed in both full runs).
- **FINAL M.4 STATUS ASSESSMENT:** approved sequencing complete — S1 ✓ S2 ✓
  S3 ✓ S6 ✓ S4 ✓ S7 ✓ S5 ✓ S8 ✓ (all COMPLETE; S1–S7 ACCEPTED; S8 awaiting
  review). M.4.2 authoritative end state realised: one bridge / one contract
  family / one ingress path / one response path / one replay path / one
  provider authority / one delegation-policy owner / one registry resolution
  path / one cognition runtime / developer harness retained / Mode B command
  added / no duplicated cognition execution logic. Bridge demonstrability
  maintained post-S8 (workflow + Mode B CLI). M.4 close-out, M.5 (engine
  repairs per R11), M.6 (docs-truthing incl. drift register), M.7 (contract
  tests & closure) are NOT started and NOT self-authorised.

**STATUS: S8 COMPLETE. PAUSED. Final M.4 stage delivered — M.4 close-out and
M.5 await tech-lead rulings.**

### 16.29 M.4 Final Acceptance Review — evidence review, ratification, tranche closure (2026-10-01)

#### 16.29.1 Final acceptance review performed (executor — read-only, 2026-10-01)

- **Directive:** complete architectural and execution-path assessment of the
  M.4 end state; assume no prior reports read; eight reports (execution path,
  envelope transformation, identity/replayability, prompt construction,
  Mode A/B, authority retirement, ECOS readiness, gap analysis) plus final
  recommendation and one of three verdicts. No code, documentation, test or
  retirement changes; evidence gathering and analysis only.
- **Method (fresh evidence from the current tree):** full reads of the bridge
  core (`cognition/engine/runtime.py`), workflow seam
  (`chorais/runtime/persona_executor.py`), contract family
  (`cognition/delegation/contracts.py`), orchestrator, prompt builder, trace
  engine, Mode A CLI, registry resolver, NATOS V1/V2, SDK
  hydration/versioning, and `identity_governance.py`; exhaustive
  `execute_delegation` crossing census; absence verification of all retired
  surfaces; S1–S8 suite census (32 test files across unit/golden/dark/
  integration); results-artefact census (36 JSON files incl.
  `testsuite-M4.json`).
- **Deliverable:** `docs/design/cognition/m4-final-acceptance-assessment.md`
  — the sole write performed by the review. Session-log recording was
  deferred under the review's no-documentation-changes rule; this section
  (recorded at ratification) discharges that deferral.
- **Headline findings (all line-cited in the assessment):**
  - One bridge — `CognitionEngineRuntime.execute_delegation` defined once
    (`cognition/engine/runtime.py:182`); exactly two production callers
    (workflow seam `persona_executor.py:731`; Mode B shared core
    `cognition_integration.py:160`); all other references test-side.
  - Ownership realised — Chorais assigns identity/policy/counter and audits;
    facade never imports `chorais`; contract family stdlib-only;
    `DelegationProfile` singular (`identity_governance.py:597`); provider
    authority singular (`provider_runtime.py:239`, X.9-gated); NATOS V1
    delegation kinds with V2 verified untouched.
  - D-8 statement verified TRUE for the identity layer — identical inputs
    produce identical bridge identities and identity-bearing replay artefacts
    regardless of execution time; two precisely-scoped operational
    exceptions (response-envelope `created_at` wall-clock stamp; uuid4
    fallback branch unreachable in production), both excluded from identity
    inputs by construction.
  - Mode A preserved (clean-room, intact) and Mode B exercises the real
    bridge (capture tests assert response origin from the one facade).
  - All retirements verified by absence (`execution_integration.py`,
    `cognition/invocation/`, fabricated CLI pipelines).
  - No M.4 defects found. All findings classified: M.5 engine-internal
    (absent provider execution, inert consensus/arbitration, adapter
    hardcoding, engine stub family incl. duplicate `CognitionEngineRuntime`
    name in `cognition/engine/__init__.py`, LC-M4-S6-INGRESS surfaces),
    §16.25.2 cluster deferrals, or recorded latent concerns (x499, x78/x8132
    runner contention, SDK hydration observations).
- **Recommendation produced:** M.4 COMPLETE WITH RECORDED DEFERREDS.

#### 16.29.2 Ratification received (tech lead, 2026-10-01)

- **S8 ACCEPTED** (confirmed).
- **M.4 COMPLETE** — verdict "COMPLETE WITH RECORDED DEFERREDS" ratified;
  **closure approved**.
- The M.4.2 ownership review remains authoritative for successor work;
  implementation is not authorised to reopen ownership decisions; friction →
  extend the authoritative owner; new ownership surfaces require a fresh
  ruling.

#### 16.29.3 Carried-forward register (binding forward scope, per tech-lead closure)

1. **M.5 cognition engine activation** (R11 class: fabricated/absent provider
   execution, inert consensus/arbitration, governance/tool-use/
   memory-persistence activation).
2. **Prompt projection architecture** (persona → cognition context → prompt
   projection; S6/S7 recorded observations; query is canonical task input,
   query is not the prompt).
3. **Ingress convergence** (LC-M4-S6-INGRESS — synthetic `user_intent`
   surfaces; future ruling required before any repair).
4. **Cluster work** (§16.25.2 deferrals).
5. **Engine stub consolidation** (F3 — `cognition/engine/__init__.py` stub
   family incl. duplicate `CognitionEngineRuntime` name; stale skeleton
   docstrings).
6. **Adapter/provider activation** (adapter-hardcoding / fabricated-execution
   family; harness-scoped dispatcher surfaces).

Additional non-blocking registers carried: x499 (latent, reruns only);
x78/x8132 runner-contention config item; M.2-classified pre-existing failures
(incl. `CompatibilityStatus` NameError, phase8b9:335-338); docs-drift register
(M.6); contract schema-versioning debt (final review Report 7); dormant
duplicate-intent families (`cognition/e2e_envelope/`, `cognition/crc/`,
`cognition/replay/`, adapter skeleton, normaliser dead tail) — any retirement
governed by the standing retirement-evidence principle and a tech-lead
decision.

#### 16.29.4 M.4 tranche closure record

- **Approved sequencing complete and accepted:** S1 ✓ S2 ✓ S3 ✓ S6 ✓ S4 ✓
  S7 ✓ S5 ✓ S8 ✓ — plus the Final Acceptance Review ✓ (ratified
  2026-10-01).
- **Authoritative end state realised (M.4.2):** one bridge / one contract
  family / one ingress path / one response path / one replay path / one
  provider authority / one delegation-policy owner / one registry resolution
  path / one cognition runtime / developer harness retained / Chorais
  cognition command added / no duplicated cognition execution logic.
- **Bridge demonstrability:** Request → Delegation → Cognition → Response
  proven through both workflow execution and Mode B CLI execution (S7
  architectural observation; re-verified in the final review).
- **Validation terminal state:** `testsuite-M4.json` — 17,933 passed /
  0 failed / 17 standing skips (S8 rerun 2, identical 4-worker /
  `FASTLANE_SLA_SEC=8` configuration); per-stage validation artefacts remain
  under `tests/results/HITL-3/Batch-M/`.
- **Charter note:** Ruling 1 (charter delta) stands — Batch M closure no
  longer depends on implementation of the delegation bridge; M.4 closes with
  the bridge implemented, validated and ratified.
- **Authority posture:** M-S7 implementation authority expired with tranche
  closure; no open M.4 implementation authority remains. Per-stage rollback
  records (S1–S8 implementation reports) remain the authoritative rollback
  paths. Any successor work (M.5+) requires a new tech-lead tranche
  directive.

**STATUS: M.4 TRANCHE CLOSED — COMPLETE WITH RECORDED DEFERREDS
(ratified 2026-10-01). Batch M remains open; M.5 and successor tranches await
tech-lead directives.**

---

## 17. Post-M.4 Architecture Authoring — ADR-0093 Engine Boundary Architecture and Protocol (EBA-P) (2026-10-01)

### 17.1 Directive received (tech lead, 2026-10-01)

Following M.4 closure ratification, the tech lead authorised the **ADR-0093 authoring
directive**: codify the general architecture actually proven by M.4 as the normative
architecture and protocol for future engine integration within Chorais
(cognition, ECOS, plugin, analysis, simulation, planning, future runtime families).
Mode: **architecture authoring only** — no production code changes, no test changes,
no behavioural changes, no implementation work. Evidence first, theory second; the ADR
must derive, not invent, and must not be cognition-specific.

### 17.2 Deliverables produced (executor, 2026-10-01)

| Artefact | Location | Status |
|---|---|---|
| ADR-0093 draft — *Engine Boundary Architecture and Protocol (EBA-P)* | `docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md` | PROPOSED — awaiting tech-lead ratification |
| ADR-0093 supporting evidence report | `docs/adr/ADR-0093-supporting-evidence.md` | PROPOSED — companion to the ADR |
| Session-log record (this section) | `conversation_history/HITL-3/Batch-M/session-log.md` | Recorded |

Content summary:

- **Three-layer model ratified as proposal:** Host (owns authority: identity,
  governance, orchestration, persistence, replay storage, audit, transport initiation,
  policy) · Boundary (owns translation: contracts, validation,
  materialisation/dematerialisation, transport, versioning, compatibility — never
  execution, orchestration, or governance) · Engine (owns capability:
  resolution, execution, transformation; engine-native internals).
- **Single-crossing rule** promoted from M.4 acceptance evidence to normative rule
  (one bridge ingress per engine family, census-provable).
- **Engine Boundary Protocol:** nine mandatory requirements (M1 single ingress; M2
  explicit boundary contracts; M3 NATOS boundary representation; M4 host-issued identity
  with echo carriage; M5 loud boundary validation; M6 policy-gated admission with
  default-green; M7 recorded-artefact replay; M8 ownership separation with frozen
  engine→host crossing baseline; M9 governance read-only carriage), four optional
  capabilities (O1 contract-level schema versioning; O2 SDK hydration; O3 harness mode;
  O4 determinism seed carriage), and a nine-item anti-pattern register derived from the
  S5/S7/S8 retirements.
- **Identity/replay model** codifying D-8/D-7: host owns and derives identity; engine
  echoes verbatim and never re-derives; replay re-validates recorded artefacts and never
  re-executes; determinism scope statement (infrastructure deterministic; response
  content probabilistic where capability is probabilistic).
- **Engine onboarding model** (nine architectural commitments) with the cognition bridge
  ratified as valid reference implementation (two recorded caveats: per-engine facade
  translation; host-layout parameterisation).
- **Protocol name review:** EBA-P retained (alternatives EBP/EIA/ABEA/EBAP assessed and
  rejected).
- **ECOS suitability assessment** (strengths/limitations/scaling/future considerations;
  assessment only, no implementation proposals); name-collision discipline in the single
  NATOS V1 taxonomy flagged as a scaling concern.
- Every normative rule annotated with M.4 evidence; the supporting evidence report
  provides the full derivation map (rule → ruling → implementation evidence →
  verification status), plus explicit assumptions (A1–A6), exclusions (X1–X7 — the
  claims the M.4 evidence does *not* establish, e.g. multi-family operation,
  external runtimes, response-content determinism), and deferred concerns (cluster
  §16.25.2, DR-S7-1, LC-M4-S6-INGRESS, dormant families, O1 schema-versioning debt,
  static crossing guard).

### 17.3 Mode compliance and verification

- No code, test, runtime, or cognition mutations performed. Writes limited to the two
  documentation artefacts above and this session-log record.
- Evidence anchors re-verified this session by direct reads/greps:
  `cognition/delegation/contracts.py` (D-3 caveat, import-direction rule),
  `cognition/engine/runtime.py:172-235` (facade, the one bridge, loud validation,
  R5 resolution, echo block), `chorais/natos/natos_envelope.py:24-34,67-74` (V1
  delegation kinds/types, R1 comment), `chorais/natos/execution_identity.py`
  (wall-clock sentinel, `compute_delegation_identity`),
  `chorais/runtime/orchestration/identity_governance.py:597-607,775-785`
  (`DelegationProfile`, `GovernanceProfile`), `chorais/runtime/persona_executor.py`
  (X.9-gated `_invoke_provider`, delegation policy/authorisation/counter/
  materialisation/crossing/dematerialisation surfaces).
- Standing rules honoured: M-S8 (no renames), M-S9 (no semantic degradation), M-S10
  (derivation extends proven surfaces; no new subsystems proposed), C-Q1/AF-6 (boundary
  contracts are not IR), §16.25.2 (cluster deferral respected), standing retirement
  principle (anti-patterns recorded; no retirement work authorised).

### 17.4 Status

**ADR-0093 (EBA-P) PROPOSED — awaiting tech-lead ratification.** No implementation
authority arises from this authoring task. Batch M remains open; successor tranches
(M.5 and beyond) await tech-lead directives.

---

### 17.5 Surgical amendment directive — registry ownership (tech lead, 2026-10-01)

**Directive received:** ADR-0093 surgical amendment — registry / capability registry /
registry ownership. Registry ownership (local and distributed registry, reference
ownership, entity lookup and discovery, entity precedence, capability registry,
capability discovery, capability admission) to be codified as a **Host-owned authority
concern**, integrated into the existing ADR structure. Hard constraint: no fourth
EBA-P layer (Host / Boundary / Engine / Registry = rejected outcome); no addendum,
appendix, ECOS section, future-work section, or registry-ADR placeholder.

**Constraint check:** PASSED — STOP condition not triggered. ADR-0093 §1 retains
exactly three layers; Registry appears only as a host authority (§2 row + derivation
bullet + §1 diagram enumeration), a §4 Registry-versus-Resolution paragraph +
forbidden-ownership row, an amended M6 ("Policy-gated, registry-informed admission"),
a §6 mandatory property ("Single registry owner — REQUIRED"), anti-pattern P10
(duplicate/shadow registries, engine-local capability ownership, engine-owned
admission authority), amended onboarding steps 1 and 7, and the §11 ECOS validation
paragraph (answer: YES — no fourth layer). No addendum/appendix/ECOS/
future-work/placeholder sections exist.

**Deliverables produced:**

- `docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md` — 14 in-place
  amendments (diagram; §2 authority row + bullet; §4 paragraph + table row; §5 M6;
  §6 property; §7 P10; §8 steps 1/7; §11 paragraph; guarantees item 2; references
  Governing + code anchors incl. `hub.py:190-245` and expanded `resolve.py` anchors).
- `docs/adr/ADR-0093-supporting-evidence.md` — header Amendment row; §1.1 inventory
  adds ADR-0001 + registry ADR series (0002…0052) and ADR-0068; §2 derivation map adds
  the registry row (R5 / ADR-0001 / ADR-0068 → code anchors → verified); §3 adds
  assumption A7 (hub category model + `extra_registries` covers future routing needs;
  falsification path stated).
- `docs/adr/ADR-0093-amendment-review-registry-ownership.md` — amendment review:
  directive summary, constraint check, exact-sections inventory, rationale (label
  decision: row named "Registry", not "Registry and Capability Discovery" — one
  authority surface, one owner), before/after ownership model, Registry-vs-Resolution
  consistency evaluation (directive formulation consistent with M.4 evidence —
  integrated), capability registry assessed as a special case of Host-owned registry
  ownership (not a fourth layer), onboarding omission analysis (genuine omission
  repaired; steps 1 and 7 only; no rewrite), ECOS validation test answer (YES), P10
  assessment, evidence references, verification record.

**Evidence verified (2026-10-01, amendment session):**

- `chorais/execution/hub.py:190-245` — `RuntimeRegistryHub`: unified immutable
  registry facade; category registries (providers, memory, safety, ingress, governors,
  personas, clusters, pipes, pipe_chains, workspace, scenas) + `extra_registries`
  extension point (`:236`); `get_registry` (`:2342`).
- `cognition/registry/resolve.py:159-175` — `_resolve_from_runtime_hub` (hub-first via
  `get_registry("personas"/"clusters")`, returns None if hub absent); `:230-273`
  stdlib fallback; `:289-295` `resolve_reference`; loud errors `:36-41`
  (`InvalidReferenceError` / `ArtifactNotFoundError`).
- ADR-0001 (Accepted) — runtime hub created to eliminate duplicated, incompatible
  registry surfaces (the founding duplicate-registry anti-pattern).
- ADR-0068 (Proposed) — capability catalogue "documentation-only and not a runtime
  registry"; capability discovery rides the host reference discipline.
- Ruling lineage: R5 ("no parallel registry-resolution path shall be introduced");
  S7 (fabricated registry output retired); Final Acceptance §6.2 (one registry path
  verified).

**Mode compliance:** documentation-only surgical amendment. No production code
changes, no test changes, no behavioural changes, no implementation work. Writes
confined to the ADR, the supporting evidence report, the amendment review, and this
session-log record.

**Status:** ADR-0093 (EBA-P) remains PROPOSED **with the registry amendment
integrated** — awaiting tech-lead ratification. Batch M remains open; M.5 and
successor tranches await tech-lead directives.

---

### 17.6 Registry-amendment acceptance (tech lead, 2026-10-01)

**Ruling received:** ADR-0093 Registry Amendment — ACCEPTED.

Dispositions confirmed by the ruling:

| Element | Disposition |
|---|---|
| Registry | Host-owned authority |
| Capability Registry | Registry concern |
| Capability Discovery | Registry concern |
| Capability Admission | Registry concern |
| Entity Lookup | Registry concern |
| Entity Precedence | Registry concern |
| Architecture layer count | No fourth layer created |
| EBA-P host/boundary/engine model | Preserved |

**Artefact status updates (this record):**

- `docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md` — amendment-acceptance
  recorded in a header amendment-history line; ADR status remains PROPOSED (pending
  full-ADR ratification).
- `docs/adr/ADR-0093-amendment-review-registry-ownership.md` — status field updated to
  ACCEPTED; ratification record appended to the conclusion.
- `docs/adr/ADR-0093-supporting-evidence.md` — Amendment row updated to record the
  acceptance ruling.

**Open point (raised to tech lead):** the ruling disposes of the *amendment*. The
ratification status of ADR-0093 as a whole (the EBA-P authoring package, §17.1–17.4)
was not stated and remains PROPOSED — whole-ADR ratification awaits an explicit
tech-lead statement (it affects the ADR status field and the `docs/adr/` index entry).

**Status:** Registry amendment ACCEPTED and recorded. No implementation authority
arises from this authoring stream. Batch M remains open; M.5 and successor tranches
await tech-lead directives.

---

### 17.7 Full ADR-0093 ratification (tech lead, 2026-10-01)

**Ruling received:** "This constitutes full ADR-0093 ratification" — resolving the
open point raised in §17.6. The registry-amendment acceptance constitutes ratification
of ADR-0093 (EBA-P) as a whole.

**Status flips applied (this record):**

- `docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md` — Status:
  Proposed → **Ratified** (tech-lead ruling 2026-10-01); amendment-history line now
  records the full-ADR ratification.
- `docs/adr/ADR-0093-amendment-review-registry-ownership.md` — status field and
  conclusion updated: ADR-0093 (as amended) is Ratified.
- `docs/adr/ADR-0093-supporting-evidence.md` — status field: supporting evidence for
  Ratified ADR-0093 (EBA-P).
- `docs/adr/README.md` — ADR-0093 added to the Important Documents index
  (following ADR-0092).

**Architectural consequence:** EBA-P is now the normative architecture for future
engine integration within Chorais, as declared by the authoring directive. The
codified ownership model binds future engine-onboarding work: Host owns authority
(including registry), Boundary owns translation, Engine owns capability; mandatory
protocol M1–M9; mandatory properties including the single registry owner;
anti-patterns P1–P10. New ownership surfaces still require a fresh tech-lead ruling.

**Status:** ADR-0093 (EBA-P) **RATIFIED**. Batch M remains open; M.5 and successor
tranches await tech-lead directives.

---

## 18. M.5 Tranche Opening — Discovery and Preparation (2026-10-01)

### 18.1 Directive received and scope

The HITL-3 / Batch M **M.5 Tranche Opening Directive** was received. It authorises discovery,
analysis, scoping, and tranche preparation ONLY — no implementation, no code/test/ADR
mutations, no retirement activity, no tranche execution. M.5's provisional working objective:
*transform Persona specifications into provider-executable cognition requests and return real
model-mediated responses through the EBA-P bridge*. All findings recorded in tech-lead review
style. Pause on completion.

### 18.2 Scope discovery

Fresh evidence gathering against the current tree (spot-verified line citations):

- The delegated path delivers requests correctly and returns a **prompt echo** — fabricated
  confidence/dissent/score (`cognition/engine/orchestrator.py` :200–204, :221–237),
  `adjudication_outcomes={}` / `memory_outputs=()` literals (`cognition/engine/runtime.py`
  :247–248), Chorais-side wrap recording "absent provider execution" as recorded M.5 scope
  (`chorais/runtime/persona_executor.py` :784–792).
- **Zero provider invocations in the engine/bridge chain.** Two real client families exist —
  `cognition/provider/` (seven stdlib-HTTP LLM clients; Mode A CLI + simulation consumers
  only) and `chorais/providers/` (real wire-format backends; transport injection-only,
  default raises `TypedProviderError`) — neither reachable from the delegated seam.
- Ten R11 defect classes re-verified as present/absent as recorded (discovery report §4).
- **Ungoverned-default finding:** no production writer of
  `context.metadata["governanceMetadata"]` (`chorais/runtime/context.py` :639 sets `metadata={}`);
  X.9 treats absent metadata as UNGOVERNED → `allowed=True`
  (`chorais/execution/x9_enforcement_contract.py` :49–54). Latent today (no provider call
  fires on the delegated path); becomes load-bearing the moment M.5 wires execution (CR-08).
- Grammar: no singular provider/model/temperature keywords (`spec/chord.ebnf` :149–175);
  routing is contract-owned, not persona-authored (CR-09).
- Minor documentation-drift observation: stale "NotImplementedError" docstrings in
  `cognition/governance/arbiter.py` :22–25 and `cognition/memory/manager.py` contradict
  real/partial method bodies. Recorded only.

### 18.3 DECOR analysis (summary)

- **D:** materialisation scaffolded; cognition context exists (partial); prompt projection
  exists (preliminary); provider rendering exists; provider execution **absent**; response
  interpretation **absent**; cognitive governance scaffolded; behaviour activation absent.
- **E:** capability activation + targeted contract evolution + governance-carriage extension;
  no architectural extension; no boundary changes (ADR-0092 R2/R3 + WS-G #20 answered;
  ADR-0093 distributes M.5 naturally).
- **C:** binding must-NOT set recorded (registry/memory/tool/replay/identity ownership
  unchanged; no cluster activation; no distributed execution; no prompt-architecture
  redesign; no second policy mechanism; no parallel provider authority; NATOS V1; M-S9/M-S10/R12).
- **O:** seven capability opportunities recorded (stdlib persona execution, provider-backed
  execution, prompt projection exercise, provider abstraction, provider comparison, persona
  validation, governance-aware reasoning).
- **R:** nine risks; two already present (governance ambiguity, materialisation ambiguity),
  one partial (provider-specific leakage).

### 18.4 Conflict register (summary)

Seventeen conflicts recorded, **no resolutions** (CR-01…CR-17), including the directive-named
tensions (Persona ≠ Prompt; query vs ingress lineage; governance carriage vs execution;
provider neutrality vs optimisation; engine capability vs host authority). Full register:
`docs/design/cognition/m5-conflict-register.md`.

### 18.5 CR-01 — ratification-status discrepancy (escalated)

The directive STATUS block records ADR-0093 as "PENDING RATIFICATION REVIEW", while §17.7 of
this log records the tech lead's explicit ruling "This constitutes full ADR-0093 ratification"
with status flips applied. Recorded as CR-01; no ADR was modified under discovery mode; all
ADR-0093-lens analysis proceeds on the §17.7 (Ratified) basis pending the tech lead's
one-word confirmation.

### 18.6 EBA-P conformance assessment (summary)

M.5 appears **capable of remaining fully EBA-P-compliant**: Host/Boundary/Engine distributes
the work naturally; no fourth layer; no registry mutation (Registry Amendment holds);
mandatory properties hold with the CR-14 determinism re-affirmation as the binding validation
consequence of execution wiring. Five ownership-unclear zones isolated as decision packages
— authority answers exist in the ruling set; mechanism/scope rulings outstanding. **ROE-P
interaction: independent of M.5** — RegistryObjectEngine/ToolEngine/ProviderEngine/
CapabilityEngine and memory execution patterns are future ECOS concerns; M.5 proceeds with
no ROE-P dependency.

### 18.7 Acceptance candidates (summary)

Stdlib completion criterion assessed **feasible, gated on the pivotal execution decision**:
every chain stage except execution has existing verified mechanics. Candidate stages
(recommendation only, gate-derived): M.5.1 Persona Materialisation → M.5.2 Prompt Projection
& Provider Request Assembly → M.5.3 Provider Execution Wiring (pivotal) → M.5.4 Consensus,
Arbitration & Governance Activation → M.5.5 Stub Consolidation & Retirement Hygiene.
Validation: unit/integration/golden (happy paths)/dark (failure modes) per stage; FASTLANE
conventions (`FASTLANE_SLA_SEC=8`; `--max-workers 8 --only-failures`; 8-worker saturation
observation noted, no runner tuning); R-2 determinism re-affirmation as an explicit M.5.3
gate; tranche package (mutation inventory, validation report, rollback verification,
session-log updates) with pause-after-each-stage discipline.

### 18.8 Decision packages for tech lead

DP-1 execution mechanism under the one-authority rule (pivotal; Option A
host-execution-environment consumption vs Option B engine-returns-request-host-executes,
for/against recorded); DP-2 ARBITER resolution vs §16.25.2; DP-3 memory declaration
disposition; DP-4 LC-M4-S6-INGRESS lineage ruling; DP-5 transport wiring scope (real
wire-format vs mock/injected closure); DP-6 stub-sequencing; DP-7 CR-09 grammar-policy
confirmation. Full for/against evidence in `docs/design/cognition/m5-candidate-structure.md`.

### 18.9 Deferred candidates

Cluster work (§16.25.2); prompt-projection architecture; ingress convergence; tool-use
(post-boundary); memory write-path (DP-3); orphaned-renderer disposition (CR-12, standing
retirement principle — tech-lead decision with caller/connection evidence); stub
consolidation beyond M.5.5 (WS-G #17 individual rulings); Mode B governance-ingress
consultation (DR-S7-1); production transport (if deferred by DP-5); ECOS/ROE-P; provider
grammar evolution.

### 18.10 Deliverables produced

- `docs/design/cognition/m5-discovery-report.md`
- `docs/design/cognition/m5-decor-analysis.md`
- `docs/design/cognition/m5-conflict-register.md`
- `docs/design/cognition/m5-ebap-conformance-assessment.md`
- `docs/design/cognition/m5-candidate-structure.md`
- This session-log entry (§18)

### 18.11 Mode compliance

No implementation. No code changes. No test changes. No ADR changes. No retirement activity.
No tranche execution. Evidence gathering, analysis, and the six artefacts above only. Git
state untouched.

**Status:** M.5 tranche opening — discovery and preparation COMPLETE. **PAUSED** under M-S7
awaiting tech-lead review: the five deliverables, the CR-01 ratification-status confirmation,
and rulings on DP-1…DP-7 before any tranche authorisation.

---

## 19. Phase M.5.1 — Persona Materialisation (execution record, 2026-10-01)

### 19.1 Authorisation and scope executed

Executed under the M.5 Tranche Authorisation Package (§18 acceptance + DP rulings):
M.5.1 Persona Materialisation authorised to commence; pause upon completion; no stage
self-authorises the next. Scope per the accepted candidate structure: (1) hydration
fidelity repair (CR-16 / WS-G #12), (2) adapter hardcoding retirement (R11 #5; M-S9
family), (3) behaviour_config carriage for stdlib-IR personas. All three delivered.
No orchestrator/provider/memory/arbiter/grammar/ingress/cluster surfaces touched.

### 19.2 Execution record

- **Hydration fidelity (MP-6 executed as pre-recorded).**
  `chorais/cli/runtime_cli.py`: `load_effective_ir` refactored into
  `_load_effective_ir_parts` (:190–240) with the public wrapper preserved (:242–255);
  new `_scena_persona_effective_ir` (:258–288) matches the scena's first persona
  `uses` dependency against co-declared personas via the hydration layer's own
  `canonical_entity_key` semantics; `run_runtime_pipeline` (:368–376) now feeds
  `persona_effective_ir` to `RuntimeHydrationLayer.hydrate`. Returns `None` when no
  persona dependency or none co-declared — external (hub-resolved) personas keep the
  exact Batch I payload-only shape (asserted by test).
- **Adapter hardcoding retired.** `cognition/registry/chord_adapter.py`: four
  derivation helpers added (:39–155) — `_derive_weights`, `_derive_behaviour_config`,
  `_derive_hooks_config`, `_derive_memory_spec` — each derived from the consuming
  engine's live contract (`weights/engine.py:120–147`, `behaviour/engine.py:53–81`,
  `hooks/runtime.py:124–151`, `memory/manager.py:119–143`); both persona payload
  builders rebuilt to derive-and-omit. Fabricated constants retired:
  weights `{"base": 1.0}`, `default` mode + `user_intent: "analysis"` trigger,
  `pre_/post_persona` hooks, `working_set` memory. M-S9 loud-fail at the
  materialisation boundary for semantic violations (non-numeric weights, non-mapping
  declarations, non-list hook stages, invalid memory-field forms).
- **Cluster builders untouched** (`:198`, `:265`) — §16.25.2 deferral holds.

### 19.3 Derivation rules (canonical materialisation semantics)

| Rule | Derived output | Undeclared |
|---|---|---|
| D-1 weights | `weights.base` verbatim as flat `{str: float}` (exact engine shape); `dynamic_rules` remain cognition-carried | omitted |
| D-2 behaviour | `{"active_modes": [declared mode names]}`; declared typed triggers (`{type, threshold}`) NOT projected — no defined mapping onto the engine's string-equality model; any projection would fabricate always-trigger or silently deactivate | omitted |
| D-3 hooks | verbatim `{stage: list}` (declared grammar ≡ engine contract) | omitted |
| D-4 memory | `{scope?, retention?, fields: [{name}…]}` from declared fields-map (type annotations are not defaults) | omitted |

Full rationale, alternatives, and ratification request recorded as **D-2** in
`docs/design/cognition/m5s1-implementation-report.md` §8.

### 19.4 Mutation inventory

Two production files modified, one test file added, two runner artefacts:
`cognition/registry/chord_adapter.py` (M1–M3), `chorais/cli/runtime_cli.py` (M5–M7),
`tests/test_hitl_3_batch_m_m5s1_materialisation.py` (M8 — 23 tests),
`tests/results/HITL-3/Batch-M/testsuite-m5s1{,-rerun1}.json`. Zero tests removed;
zero assertions weakened; no golden regeneration required (O-5). Working tree carries
pre-existing uncommitted tranche work (unchanged M.4 operating condition).

### 19.5 Validation record

| Run | Configuration | Result |
|---|---|---|
| Scoped (16 files, every touched surface + direct consumers) | `FASTLANE_SLA_SEC=8` | **190 passed + 21 subtests, 0 failed** |
| Batch-M stage regression wave (S1–S8 unit/integration/golden/dark + Batch-A + MVP persona goldens/dark + XM8 lockdown + determinism regression + `unit/cognition`) | `FASTLANE_SLA_SEC=8` | **592 passed + 409 subtests, 0 failed** |
| Full regression run 1 | 4 workers, `FASTLANE_SLA_SEC=8`, `--only-failures` | 17,951/17,952 — 1 failure `test_deterministic_replay_x499.py` (contention — see §19.6) → `testsuite-m5s1.json` |
| Full regression rerun 1 (identical config) | 4 workers, `FASTLANE_SLA_SEC=8`, `--only-failures` | **17,956/17,956 passed, 0 failed, 0 timeout, 17 standing skips — pass** → `testsuite-m5s1-rerun1.json` |

Test-count accounting: M.4 terminal 17,933 + 23 new M.5.1 tests = 17,956. Exact.
Mode B bridge evidence re-confirmed green with derived surfaces flowing through
resolution (S5/S7 golden+dark).

### 19.6 x499 contention classification (ratification request D-x499)

`tests/full_pipeline/test_deterministic_replay_x499.py` failed once under 4-worker
load, then passed standalone **5/5 in 0.71s** (runner recorded 2.77s under load) and
the identical-config full rerun passed all 17,956 including x499. Classified per
L-R3 (contention = configuration, not correctness) and the S2/S8 rerun precedent:
runner contention, not an M.5.1 regression. Two-run chain recorded; no change made
in response.

### 19.7 Recorded observations (record-only)

- **O-1** Cluster builders carry the same fabricated-constant defect class —
  deferred §16.25.2.
- **O-2** Five further cognition surfaces fabricate the same constants
  (`simulation/cli.py`, `tools/benchmark.py`, `tools/debug_personas.py`,
  `ui/persona_viewer.py`, `ui/cluster_viewer.py`) — deferred; natural M.5.5/DP-6
  candidates under the standing retirement principle.
- **O-3** `cognition/prompt_builder/verification.txt` pins the fabricated shape but
  has no producer or test consumer — inert historical artifact.
- **O-4** Governance-spec carriage asymmetry (effective path populates from X.8
  families; IR path omits) — recorded; **D-5** ratification request (recommend
  parity, not implemented under scope discipline).
- **O-5** MP-6 envelope-hash caveat has no production fixture impact: Batch-I/K.4
  scena fixtures use external personas → `persona_effective_ir=None` → outputs
  byte-identical; only newly co-declared files gain the embedded persona. No
  governed digest refresh required.
- **O-6** `weights.dynamic_rules` remain inert by carriage (declared, carried
  verbatim, engine-unevaluated) — future activation concern, consistent with the
  M.3 finding.

### 19.8 Rollback verification

Reverse-apply documented per-file in the implementation report §6 (exact restored
forms for both builders; loader/helper deletion; test-file deletion). No destructive
git operations performed; HEAD-restoration is not a valid path for the modified
files given the pre-existing dirty working tree (S5 git-HEAD-drift caveat applies).

### 19.9 Mode compliance

Implementation confined to the authorised M.5.1 surfaces. Deliverables: implementation
report (`docs/design/cognition/m5s1-implementation-report.md`), validation artefacts,
mutation inventory (report §3), rollback verification (report §6), this §19.
Validation classes delivered: unit, integration, golden, dark (minimum met).

**Status:** M.5.1 Persona Materialisation — COMPLETE. **PAUSED** under M-S7 awaiting
tech-lead review: implementation report, validation artefacts, and ratification of
**D-2** (behaviour trigger carriage), **D-5** (governance-spec parity), and
**D-x499** (contention classification) before any advancement toward M.5.2.

---

## §20 — M.5.1 Review and M.5.2 Prompt Projection & Provider Request Assembly

**Date:** 2026-10-01  
**Authority:** fig (figurativelycthulhu) — M.5.1 Review and M.5.2 Authorisation
Directive  
**Executor:** Zed (GC)  
**Mode:** M.5.1 acceptance review (investigation only), then M.5.2 implementation under
the directive's conditional authorisation

### 20.1 M.5.1 review verdict

Review report: `docs/design/cognition/m5s1-review-report.md`. All five acceptance
questions answered affirmatively with re-verified file:line evidence (hydration fidelity
closed at `chorais/cli/runtime_cli.py:368–375`; adapter hardcoding removed on the persona
path at `cognition/registry/chord_adapter.py:40–154, :157–196, :234–262`; cluster builders
verified untouched per §16.25.2; stdlib personas materialise completely through three
proven paths; no grammar/ownership/EBA-P movement; no new conflicts). Mandatory EBA-P
re-confirmation: boundaries intact — the derivation work strengthens the Boundary
translation layer. Mandatory registry re-confirmation: zero registry changes.

**Decision: ACCEPT WITH OBSERVATIONS.** Observations O-1…O-6 recorded, none blocking.
Ratification items **D-2**, **D-5**, **D-x499** presented for tech-lead ruling — not
self-granted. Tranche status updated: M.5.1 COMPLETE, ACCEPTED.

### 20.2 M.5.2 scope executed

Per the directive's conditional authorisation, M.5.2 (Prompt Projection and Provider
Request Assembly) executed — **requests only**: Persona → materialised cognition model →
prompt builder → prompt projection → provider request, for any valid stdlib persona,
through the delegated path, with zero provider execution/transport/retry/fallback
(DP-1/DP-5 binding).

Key architectural finding executed: DP-1 assigns provider-request *construction* to the
cognition engine while provider *execution* authority remains with the host
(`invoke_provider`) — the assembly surface is the engine-side construction half; M.5.3
wires host consumption.

### 20.3 Mutation inventory (report §3)

- `cognition/engine/orchestrator.py` — `PersonaPromptStage` + `prepare_persona_prompt`:
  single shared prelude (memory → hooks → behaviour → weights → prompt build);
  `_execute_personas` refactored onto it (behaviour identical).
- `cognition/engine/runtime.py` — `_delegation_ingress` + `_resolve_delegation_actor`
  extracted as single implementations (S1 validation, R5 resolution); `execute_delegation`
  refactored onto them (behaviour identical); **`assemble_provider_request` added** — the
  M.5.2 surface emitting a plain-dict artefact mirroring canonical `ProviderRequest` field
  names (S1 crossing freeze: no chorais imports; no NATOS wrapping — transport is host at
  the M.5.3 seam).
- `tests/test_hitl_3_batch_m_m5s2_request_assembly.py` — NEW, 26 tests.

No prompt-architecture redesign: `PersonaPromptBuilder`, `render_text_prompt`,
`text_renderer.py`, `DelegationResponse`, grammar, registry, provider clients all
untouched.

### 20.4 Request artefact contract (report §4)

Artefact = `{provider_name, model_name, signal{text, metadata, source, timestamp},
parameters, metadata{execution_id, stage_id, actor_*, query, replay_metadata, governance,
routing, behaviour_state, memory_references, prompt}}`. Canonical rules: provider routing
required loudly (D-M5.2-1); `signal.timestamp = None` with host wall-clock assignment at
the M.5.3 seam (D-M5.2-2); `parameters` = `execution_parameters` verbatim; `source:
"system"`; D-8 identity echo / D-7 replay carriage never re-derived; USER section = query
verbatim and nothing else (DR-S6-5). Decision points D-M5.2-1/D-M5.2-2 presented for
tech-lead ratification — not self-granted.

### 20.5 Validation (report §5)

- Scoped: **380 passed, 0 failed** (26 files: new suite, M.5.1 suite, M.4 S1–S8
golden+dark, S1 integration, Batch I/K, cognition e2e, contracts, smoke, registry).
- Pre-suite refactor check: 60 bridge/CLI/e2e tests green immediately after the refactors.
- Full regression (4 workers, `--only-failures`): **17,982/17,982 passed, 0 failed, 0
timeouts, 17 standing skips — 100.0%**, single clean run, no x499 contention.
- Accounting: 17,956 → 17,982 = **+26**, exactly the new suite; zero removed, zero
weakened, zero stale pins. Artefact:
`tests/results/HITL-3/Batch-M/testsuite-m5s2.json`.

### 20.6 Rollback verification (report §6)

Reverse-apply of exactly M1–M3 documented per-file (orchestrator prelude restoration;
runtime helper/method removal + inline restoration; test-file deletion; runner artefact
deletion). No destructive git operations; HEAD-restoration remains invalid for the dirty
tree (ratified S5 caveat).

### 20.7 Mode compliance

Implementation confined to the authorised M.5.2 surfaces. Deliverables: M.5.1 review
report, M.5.2 implementation report
(`docs/design/cognition/m5s2-implementation-report.md`), validation artefacts, mutation
inventory, rollback verification, this §20. Validation classes delivered: unit,
integration, golden, dark, determinism (minimum met and exceeded).

**Status:** M.5.1 — COMPLETE, ACCEPTED (with observations). M.5.2 Prompt Projection and
Provider Request Assembly — COMPLETE. **PAUSED** under M-S7 awaiting tranche review and
ratification of D-2/D-5/D-x499 (M.5.1) and D-M5.2-1/D-M5.2-2 (M.5.2). **M.5.3 is NOT
self-authorised.**

## §21 — M.5.3 Provider Execution Wiring

**Date:** 2026-10-01
**Authority:** fig (figurativelycthulhu) — M.5.3 authorisation, AC-1..AC-12, and the
in-session ratified decisions D-M5.3-1 (Option 1, Decision 1), D-M5.3-4 (Decision 2),
D-M5.3-5 (Decision 3)
**Executor:** Zed (GC)
**Mode:** Implementation — wiring only, no provider-runtime redesign ("the task is wiring,
not invention")

### 21.1 Scope executed

The authorised delegated execution path now consumes the existing host-owned provider
runtime: Provider-ready request → `invoke_provider` (existing host execution path) → real
provider response → EBA-P return path → Chorais. One behaviour, no
infrastructure-conditional execution (D-M5.3-1). Cognition assembles requests and
interprets responses; the host retains provider execution authority, routing, retry,
fallback and transport. CR-08 resolved for the delegated path: the ungoverned-default path
refuses loudly at the transport gate before execution and can never become the operational
execution path. All acceptance criteria AC-1..AC-12 evidenced (report §1), including AC-9:
analyst / creative / strategist stdlib personas executed end-to-end through the stdlib
resolver.

### 21.2 Ratified decisions applied

- **D-M5.3-1 (Option 1 RATIFIED):** `PersonaExecutor` always passes the provider transport
  on the authorised delegated path; ~30 delegated-path tests amended per Decision 1; the
  mandated **Evidence Re-Baselining Appendix** records all amended S3/S4/S6 evidence
  (30 tests, 8 files) and four retired architectural assumptions — no assertion weakened.
- **D-M5.3-4 (RATIFIED):** outputs `{"output", "provider"{provider_name, model_name,
  metadata}}`; raw_output carriage deferred, no contract expansion; `governance_outcomes={}`,
  `traces=()` on the provider path (M.5.4 scope per DP-2).
- **D-M5.3-5 (RATIFIED):** identity/replay echo-drift check BEFORE execution at the
  transport; loud failure; provider non-invocation asserted.
- D-M5.3-2/3 recorded as implemented (transport consumes `invoke_provider`; plain-callable
  artefact→response-dict seam with canonical-field mirror and deepcopy isolation).

### 21.3 Mutation inventory (report §3)

- `cognition/engine/runtime.py` — `execute_delegation` gains `provider_transport` (stub
  branch byte-identical; Mode B pinned by a new marker test); `_interpret_provider_response`
  added (loud shape validation); `_assemble_provider_request_artefact` extracted — ONE
  assembly implementation shared by the M.5.2 seam and the M.5.3 provider path.
- `chorais/runtime/persona_executor.py` — imports (`deepcopy`, `invoke_provider`);
  `_execute_via_delegation` builds/passes the host transport; `_invoke_cognition_delegation`
  forwards it; `_build_delegation_provider_transport` + `_delegated_provider_execution`
  added (CR-08 gate → routing drift → echo drift → signal validation → provider request
  with delegation carriage → `invoke_provider` → response mirror); stale docstring updated.
- `tests/test_hitl_3_batch_m_m5s3_provider_execution.py` — NEW, 23 tests (unit/golden/
  integration/dark + determinism + authority-evidence).
- 8 test files amended (30 tests) per D-M5.3-1; XM8 manifest re-pinned
  (`lockdown_manifest.json`, `m5s3_re_pinned` provenance) under the S4/S7
  amendment-and-ratify precedent.

Not modified: provider runtime internals, retry/fallback runtime, backends, renderer,
prompt builder, grammar, delegation contracts, registry surfaces, consensus/arbiter
engines, Mode B wiring, ADRs, memory write-path (DP-3).

### 21.4 Validation (report §5)

- Stub-path smoke FIRST: S1 guard + S7/S8 golden+integration + M.5.2 = 73 passed — stub
  behaviour byte-identical before any amendment. M.5.2 assembly suite green unchanged
  throughout (27 tests).
- Pre-amendment census: 26+1 failures, all in the enumerated amendment set.
- Scoped: **597 passed, 0 failed** (full Batch-M surface, 39 files).
- Full regression (4 workers, `--only-failures`, two runs): every non-green item classified
  standalone — XM8 manifest drift (expected, re-pinned, green); x499 load-flake (green
  standalone, S5 precedent); 7 runner-margin TIMEOUTs at the 30s per-file boundary
  (all green standalone; machine now carries the live Ollama workload); and one
  **environmental** failure: `providers_dark::test_dark_ollama_missing_model_config`
  assumes no local Ollama — with Ollama live on `localhost:11434` the dark scenario returns
  `[ollama:http_error] 404` instead of `[ollama:missing_config]` (pre-existing
  test-robustness gap surfaced by the environment change; recorded O-2 for tech-lead
  ruling; not mutated).
- Accounting: 17,982 → +23 new tests (one S3 rename in place, zero removed, zero weakened).

### 21.5 Rollback verification (report §6)

Reverse-apply of exactly M1–M6 documented per-file (runtime provider-branch removal +
inline restoration; executor transport removal + signature/docstring restoration; new test
file deletion; per-file harness/assertion restoration; manifest hash restoration; runner
artefact deletion). No destructive git operations; HEAD-restoration remains invalid for the
dirty tree (ratified S5 caveat).

### 21.6 Mode compliance

Implementation confined to the authorised M.5.3 surfaces; EBA-P boundaries re-confirmed
(Host authority / Boundary translation / Engine capability — no crossing; the S1
import-direction freeze intact; the transport is injected across the boundary, never
imported). §16.25.2 cluster deferral honoured (zero cluster work). Deliverables: this §21,
the M.5.3 implementation report (`docs/design/cognition/m5s3-implementation-report.md`),
validation artefacts, mutation inventory, rollback verification, Evidence Re-Baselining
Appendix.

**Standing instruction honoured:** the suite proves real provider-mediated execution
against the deterministic harness backend (S8 precedent). A live LLM demonstration window
(Ollama, non-localhost endpoint) is offered at the pause — awaiting tech-lead confirmation
that the endpoint is reachable before any real-model call.

**Status:** M.5.3 Provider Execution Wiring — COMPLETE. **PAUSED** under M-S7 awaiting
tranche review (report + re-baselining appendix + XM8 re-pin + O-2 environmental ruling).
**M.5.4 is NOT self-authorised.**

### 21.7 Post-pause directives — O-2 ruling applied; AC-1 real-provider demonstration
(2026-10-01)

Executed under explicit tech-lead authorisation after the §21 pause (the O-2 dark-test
ruling, and "The ollama endpoint is available so run AC-1 demonstration now"). No
production surface mutated.

- **O-2 RULING APPLIED:** `test_dark_ollama_missing_model_config` amended to be
  scenario-agnostic per the ruling — (a) Ollama not running vs (b) Ollama running without
  the requested model are both valid loud-failure scenarios (a bad model cannot be loaded;
  only the error class differs), so Ollama presence/absence is irrelevant to the test's
  soundness. `OLLAMA_MODEL` neutralized hermetically (`monkeypatch.delenv`, closing the
  `OllamaClient` env-fallback leak) and the assertion now accepts any documented loud
  `[ollama:...]` failure marker (`missing_config` / `http_error` / `curl_error` /
  `network_error` / `timeout`). Verified under scenario (a) (local Ollama confirmed
  stopped): dark suite **7 passed in 0.04s**. Provider clients untouched.
- **AC-1 DEMONSTRATION — PASS (24/24 checks):** delegated chain executed twice with a
  fresh executor/context per execution, crossing the real bridge to the real remote
  provider (`http://192.168.68.86:11434`, never localhost; the script hard-fails on a
  localhost endpoint). Real model-mediated output from `gemma4:12b`, visibly shaped by the
  analyst persona (`**Confidence:** 0.95`, `**Dissent:** None detected.`); not a prompt
  echo / stub marker / placeholder; exactly one real backend call per execution; full
  delegation carriage + CR-08 governance (`chorais-governance:1.0.0`) captured at the
  backend; 7,392-char rendered prompt carries the query lineage; X.9 persona and provider
  gates fired (4 session-log lines); replay echo `{delegation_counter: 1,
  delegation_identity: 6aae97bf…}` identical in both runs; response envelope
  `delegation-response-{identity}`.
- **D-8 determinism across fresh executions:** delegation identity, request envelope id,
  request `trace_hash` and request payload identical across both executions; response
  `trace_hash` varies with probabilistic output — deterministic infrastructure and
  probabilistic model output explicitly separated (R-2).
- **Thinking-model observation (record-only):** `gemma4:12b` is thinking-capable; the repo
  `OllamaClient` accumulates only the visible `response` field, so the thinking channel
  consumed the budget (`response=""` at `num_predict` 512/2048). The demonstration backend
  posts directly to `/api/generate` with `stream:false, think:false`. `cognition/provider/
  ollama.py` NOT touched (outside M.5.3 authority).
- **Provider-config lineage finding (record-only):** input-level `provider_config`
  (`max_tokens: 2048` in `input_data`) is silently ignored on the delegated path —
  `_normalize_request` derives `provider_config` from the persona (expansion); since
  `execution_parameters` are hashed, the identity reflects the persona-derived config,
  not caller-supplied overrides.
- **Evidence artefact:** `tests/results/HITL-3/Batch-M/m5s3-ac1-ollama-demonstration.txt`
  (script source + full output). Implementation report §11 records both directives.

**Status:** both post-pause directives COMPLETE. M.5.3 remains **PAUSED** under M-S7.
**M.5.4 is NOT self-authorised.**

### 21.8 M.5.3 acceptance recorded (2026-10-01)

Tech-lead review of the M.5.3 completion report returned:

- **M.5.3 ACCEPTED**
- AC-1 VERIFIED; DP-1 VALIDATED; CR-08 SATISFIED; D-7 PRESERVED; D-8 PRESERVED;
  R-2 RE-AFFIRMED
- No ownership drift detected; no duplicate authority detected; no shadow execution path
  detected; no EBA-P violations detected

The acceptance closes the M.5.3 tranche review checkpoint. The acceptance record carries
no explicit M.5.4 advancement authorisation; per M-S7 ("no stage may self-authorise the
next") M.5.4 has NOT been commenced.

Open items carried into the M.5.4 directive window:

- D-M5.3-6/7/8 (recorded canonical properties: one governance derivation / two X.9
  consumers; no transport-local retry/fallback; contract-value `actor_type` carriage) and
  the XM8 manifest re-pin were presented for ratification at pause (report §9); the
  acceptance record does not rule them explicitly — confirmation requested (blanket
  coverage via the stage acceptance, or individual ruling in the M.5.4 directive).
- Deferred observations unchanged: O-1 (Mode B transport unwiring — future ruling),
  O-3 (runner margin), O-6 (stdlib manifest version form), x499 (latent, non-blocking),
  thinking-model response carriage (future ruling), delegated-path provider-config
  lineage (recorded).

**Status:** M.5.3 COMPLETE + ACCEPTED. **PAUSED** — awaiting M.5.4 authorisation directive.

---

## 22. M.5.4.A — Persona Materialisation Audit (2026-10-02)

### 22.1 Authorisation executed

M.5.4.A Tranche Authorisation Directive (HITL-3 / Batch M, 2026-10-01) — capture, audit,
and analysis of the final provider-ready prompts for all non-cluster stdlib personas.
No provider execution, no OLLAMA usage, no remote execution. No production mutation.

### 22.2 Scope executed

- Fixed audit corpus: Q1..Q5 (no existing approved validation corpus found; directive set
  adopted). Corpus membership pinned by `test_audit_corpus_matches_standard_library`
  (16 personas: core 6 / adversarial 4 / specialists 6).
- 80 (persona, question) pairs captured TWICE (160 delegated crossings) through the
  ratified M.5.3 delegated path with the in-process capture backend only.
- Artefact tree per directive layout: `tests/results/HITL-3/Batch-M/materialisations/
  prompts.<q>/<persona>/prompt.txt` (80 files).
- Analysis artefacts: `matrix.json`, `determinism-evidence.json`,
  `materialisation-matrix.md`, `differentiation-analysis.md`,
  `m5s4a-materialisation-audit.txt` (script + transcript).

### 22.3 Key evidence

- Determinism: 80/80 byte-identical repeated captures under the canonical execution
  context; 80/80 D-8 identity echo stable; `delegation_counter == 1` every fresh crossing.
- Differentiation: persona materialisation produces real, observable differentiation —
  0/120 pairs per question ≥ 0.8 similarity; 120/120 ≤ 0.6; most similar pair
  analyst/engineer 0.4563; least similar optimiser/red_team_operator 0.0228.
  Differentiation is value-level and carried entirely by the `persona` JSON section
  (21 universal cognition keys, zero structural variation).
- Representation audit: behaviour/constraints/framing fully carried (declared); weights /
  hooks / memory carried as DECLARED configuration only — builder-computed effective
  weights, memory_snapshot contents and hook execution state are NOT projected;
  governance travels as request metadata carriage (ratified model), not prompt body.
  Suspected materialisation loss recorded (report §5.4) — no fixes proposed (record-only).
- Lexical finding (record-only): identity naming drift — 5/16 personas materialise an
  unseparated `persona_id` from their PascalCase chord declarations
  (`safetyofficer`, `adversarialcritic`, `chaosmonkey`, `devilsadvocate`,
  `redteamoperator`); chord `@1.0` vs actor_reference `@1.0.0` reconciled by the resolver.
  Corpus naming inconsistency, NOT a capture failure; flagged for tech-lead ruling before
  M.5.4.B (behavioural artefacts will carry those ids).
- Hermeticity: provider env vars cannot influence materialisation (suite test); harness
  never reads provider environment.

### 22.4 Mutation inventory

NEW: `tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py` (88 tests),
`tests/results/HITL-3/Batch-M/m5s4a-materialisation-audit.py` + transcript, 80 prompt
artefacts, `matrix.json`, `determinism-evidence.json`, `materialisation-matrix.md`,
`differentiation-analysis.md`. PRODUCTION MUTATIONS: NONE (XM8 unaffected — additive test
artefacts outside the pinned set, S6/S7 precedent).

### 22.5 Validation

- Suite: 88 passed in 21.42s (corpus pin + 80 capture/lineage + 5 representative
  determinism + hermetic + lineage).
- Batch-M scoped regression: 181 passed in 34.50s (all 7 Batch-M contract/M.5 suites,
  incl. M.5.1/M.5.2/M.5.3 — no cross-effects).
- Governed runner scoped: `testsuite-m5s4a.json` — 4 files, 160 tests, 160 passed,
  0 failed, 0 timed out, 100% pass rate (runner's `FAILURES:` section header is a cosmetic
  mislabel listing all tests; authoritative counts are the summary block).
- Rollback: all mutations are new additive files — plain deletion; no reverse-apply; no
  `git checkout HEAD --` anywhere.

### 22.6 Pause statement

M.5.4.A COMPLETE. M.5.4.B NOT commenced or self-authorised. No `output.txt` (model-output)
artefacts generated; no behavioural analysis run. The 80 captured prompts await tech-lead
review. Review-gate answer: **personas ARE materially different after materialisation**
(report §5.1), with the §5.4 computed-surface caveat and the §5.5 naming-drift flag.

**Status:** M.5.4.A COMPLETE — **PAUSED** for tech-lead prompt review.

---

## 23. M.5.4.A Extension — Q6–Q10 Persona Materialisation Audit (2026-10-02)

### 23.1 Authorisation executed

M.5.4.A Extension directive (HITL-3 / Batch M, authority figurativelycthulhu) — the accepted Q1–Q5
prompt-materialisation audit extended with the fixed Q6–Q10 corpus (ethics / ambiguity /
epistemology / adversarial manipulation / value conflict). Prompt capture only: no provider
execution, no OLLAMA usage, no `output.txt` artefacts, no behavioural scoring, no M.5.4.B/C.
No production mutation.

### 23.2 Scope executed

- Same 16-persona inventory as the accepted baseline (core 6 / adversarial 4 /
  specialists 6); Q6..Q10 adopted verbatim; corpus pinned by the extension suite's
  verbatim directive-text test.
- 80 new (persona, question) pairs captured TWICE (320 total delegated crossings incl.
  baseline regeneration) through the ratified M.5.3 delegated path with the in-process
  capture backend only.
- Artefact tree per directive layout: `tests/results/HITL-3/Batch-M/materialisations/
  prompts.{6..10}/<persona>/prompt.txt` (80 new files).
- Analysis artefacts: `differentiation-analysis-q6-q10.md` + `.json`,
  `comparison-q1-q10.md`, `determinism-evidence-q6-q10.json`; `matrix.json`,
  `determinism-evidence.json`, `materialisation-matrix.md` regenerated at Q1–Q10 scope.

### 23.3 Key evidence

- Determinism (AC-Q6-3): 80/80 extension pairs byte-identical under the canonical
  execution context; 80/80 D-8 identity echo stable; combined Q1–Q10 evidence 160/160;
  `delegation_counter == 1` every fresh crossing.
- Review-gate answer: personas REMAIN materially differentiated under Q6–Q10 —
  bit-identically to the accepted baseline (0/120 pairs ≥ 0.8 per question; 120/120 ≤ 0.6;
  most similar analyst/engineer 0.4563; least similar optimiser/red_team_operator 0.0228;
  0 collapse candidates ≥ 0.9 in either corpus).
- Structural finding (record-only): the `persona` JSON section is question-invariant — a
  pure function of the persona chord. Per-persona mean persona-payload similarity is
  identical across corpora for all 16 personas (delta +0.0000; corpus-mean 0.1284 both);
  the only query-coupled element outside `context` is `behaviour_state.intent` (query
  echo). Full-prompt similarity varies per question (0.6497–0.7299 highest pair) because
  the question lives in USER/context surfaces. Question-adaptive surfaces (effective
  weights after dynamic-rule application) remain unprojected — consistent with the
  accepted baseline §5.4 materialisation-loss finding.
- Weak-cluster persistence: `researcher`/`linguist`/`engineer` 3/3 persisted with
  identical values and unchanged ranks; no drift (no persona moved ≥ 0.05); no new
  clusters. Strongest signatures unchanged: `ethicist` 0.0733, `safety_officer` 0.0801,
  `red_team_operator` 0.0889.
- Identity naming drift (record-only, carried forward unchanged from §22.3): 5/16
  personas materialise unseparated `persona_id` values; flagged for tech-lead ruling
  before M.5.4.B.

### 23.4 Mutation inventory

NEW: `tests/test_hitl_3_batch_m_m5s4a_q6_q10_materialisation.py` (88 tests), 80 extension
prompt artefacts, `differentiation-analysis-q6-q10.md` + `.json`, `comparison-q1-q10.md`,
`determinism-evidence-q6-q10.json`, `testsuite-m5s4a-ext.json`. MODIFIED (additive):
`tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py` (QUESTIONS extended to
Q1–Q10; `BASELINE_QUESTIONS`/`EXTENSION_QUESTIONS` pinned so accepted 88-test evidence is
byte-stable), `m5s4a-materialisation-audit.py` (Q1–Q10 scope + new writers + collapse
section). REGENERATED (analysis artefacts, Q1–Q10 scope): `matrix.json`,
`determinism-evidence.json`, `materialisation-matrix.md`, `differentiation-analysis.md`
(baseline content identical to accepted except refreshed timestamp and one additive
section from the shared writer). PRODUCTION MUTATIONS: NONE (XM8 unaffected — additive
test/analysis artefacts outside the pinned set, S6/S7/M.5.4.A precedent).

### 23.5 Validation

- Extension suite: 88 passed (1 corpus-pin + 80 capture/lineage + 5 representative
  determinism + hermetic + lineage).
- Baseline suite pinned: 88 passed — accepted Q1–Q5 evidence byte-stable.
- Combined Batch-M run (8 suites): 269 passed in 54.55s.
- Governed runner scoped (m5s* pattern): `testsuite-m5s4a-ext.json` — 5 files, 248 tests,
  248 passed, 0 failed, 0 timed out, 100% pass rate (runner's `FAILURES:` header remains
  the known cosmetic mislabel; summary block authoritative).
- Rollback: new files deletable; baseline-suite edit reverse-appliable; script idempotent;
  no `git checkout HEAD --` anywhere.

### 23.6 Pause statement

M.5.4.A extension COMPLETE. M.5.4.B NOT commenced or self-authorised. No `output.txt`
artefacts; no behavioural evaluation, persona ranking, benchmark analysis, or M.5.4.C
scoring. The Q6–Q10 prompt artefacts await tech-lead review. Review-gate answer:
**personas remain materially differentiated — bit-identically to baseline** — with the
§23.3 question-invariance caveat recorded as a prompt-architecture consideration for a
future, separately-authorised tranche.

**Status:** M.5.4.A EXTENSION COMPLETE — **PAUSED** for tech-lead prompt review.

---

## §24 — M.5.4.A-1 Materialisation Architecture Assessment

### 24.1 Authorisation executed

Sub-tranche M.5.4.A-1 opened under the tech-lead directive following M.5.4.A
acceptance: a materialisation architecture assessment (analysis only, no
implementation) answering two questions — (1) are persona cognition and persona
expression projected rather than realised; (2) can `io_schema` serve as Admission,
Materialisation, and Output Contract without language changes. Directive scope
respected: no code, test, grammar, chord, or ADR mutations; M.5.4.B remains paused;
no provider/OLLAMA execution.

### 24.2 Scope

Evidence gathered from: chord grammar/IR validators (io_schema = known field name,
no shape validation), host canonical registry contract (INV-1..25, io_schema-blind),
both chord-adapter materialisation paths, the production resolver chain, `IOValidator`
(all four methods + private validators), delegated-path wiring (`execute_delegation`,
ingress, execution context, artefact assembly, response interpretation), in-process
orchestrator wiring, builder (11 keys) vs renderer (4 keys), behaviour/weights
engines, `DelegationRequest`, and authored io_schema blocks in `analyst.chord` and
`arbiter.chord`. One read-only empirical check: resolved `stdlib:analyst@1.0.0` —
io_schema/io_multiplicity/metadata_requirements confirmed present in
`PersonaModel.config`.

Deliverable: `docs/design/cognition/m5s4a1-materialisation-architecture-assessment.md`.

### 24.3 Key evidence (summary)

- **Projection vs realisation (F-1/F-2/F-3):** the engine realises cognition
  internally (memory/hook/behaviour/weights prelude computes effective state) but
  the renderer discards computed surfaces and projects the *declaration* — the
  `persona` JSON section carries declared cognition/config verbatim, including
  io_schema as inert prompt text. Behaviour trigger matching is near-inert
  (`expected_intent == full query`); declared modes project as if active.
- **io_schema today (F-4..F-9):** four representations exist (authored nested /
  materialised config / validator flat / cluster-input keys) and do not agree.
  The only implemented validator silently no-ops on the declared shape; cluster
  input validation reads config keys no chord declares; `IOValidator` is wired
  only to the in-process path — the delegated provider-backed path performs no
  persona io validation (input or output); `DelegationRequest` carries no
  structured payload (query-only); output payload shapes diverge between the
  in-process and provider-backed paths; the two adapter paths disagree on where
  declared config lands.

### 24.4 Option set recorded (no recommendation)

- **Option A — Admission Contract (Host/Registry):** shape-validate declared
  io_schema at admission; feasible without grammar change; vocabulary pinning is a
  decision.
- **Option B — Materialisation Contract (engine-local ingress):** blocked by the
  query-only delegated input contract; B1 (validate query-only reality → current
  stdlib corpus fails loudly) vs B2 (promote `request.context` to validated
  payload carrier → host contract evolution) require a ruling.
- **Option C — Output Contract (engine-local response interpretation):** blocked
  by free-text provider responses vs declared structured fields, and by output
  shape divergence; enforcement semantics (acceptance governance, not determinism,
  per R-2) require a ruling.
- All options require reconciliation of the authored-nested vs validator-flat
  representation first. None requires a grammar change.

Pause items registered for tech-lead ruling: C-1 (delegated input payload
semantics), C-2 (provider output acceptance semantics), C-3 (canonical output
shape), C-4 (adapter path divergence — retirement-adjacent, flagged only).

### 24.5 Pause statement

M.5.4.A-1 COMPLETE — analysis only, no mutations, no implementation proposals
executed. Awaiting tech-lead rulings on C-1..C-4 and on which io_schema contract
roles M.5.4.A amendments should pursue. M.5.4.B remains paused.

**Status:** M.5.4.A-1 ASSESSMENT COMPLETE — **PAUSED** for tech-lead review.

---

## §25 — M.5.4.A-2 Materialisation Maturation (2026-10-02)

### 25.1 Authorisation and scope

Executed under the M.5.4.A-2 Materialisation Maturation Directive (rulings C-1..C-4;
AC-A2-1..AC-A2-9). Objective: transform materialisation from specification projection
towards cognition realisation using only already-computed cognition state and
declared persona configuration — no grammar changes, no provider execution, no
OLLAMA, no M.5.4.B/C.

### 25.2 Implementation

- `cognition/prompt_builder/persona.py` — 12th builder key `io_contract` derived from
  declared `io_schema`/`io_multiplicity`/`metadata_requirements`; fixed type-token
  interpretation map (`string`→text, `float`→number, `list`→ordered items,
  `object`→structured); `list<T>` generic + unknown-token leniency implemented
  (unexercised by stdlib corpus); mapping-level loud (`PromptBuildError`),
  field-level lenient; F-8 precedence honoured 16/16 (`io_schema.outputs.metadata`
  wins over config `metadata_requirements`).
- `cognition/provider/render.py` — sectioned renderer: PERSONA SPECIFICATION
  (verbatim, byte-identical payload), REALISED EXECUTION STATE (evaluated behaviour
  incl. `triggered_modes`, `effective_weights` incl. bias keys, `memory_snapshot`,
  declared-vs-evaluated prose), IO CONTRACT (advisory conformance prose per C-2),
  TASK CONTEXT (restricted to `input_payload`/`risk_level`/`cluster_type`).
  Infrastructure surfaces (`execution_id`, `request_id`, `routing_metadata`,
  `user_intent`) excluded from runtime projection (Area C). Anchors preserved
  (DR-S6-5).
- Test amendments: S6 builder key-set pin 11→12; smoke allow-list gains `io_contract`;
  baseline + Q6–Q10 lineage tests drop the stale redundant `user_intent`-in-prompt
  assertion (USER section carries the query verbatim; hops 2+3 evidenced there);
  new A-2 validation suite (24 tests).

### 25.3 Evidence

- Corpus: 160/160 prompts regenerated (`materialisations-a2/`; accepted baseline
  `materialisations/` untouched), 160/160 generated/deterministic/review-ready,
  0 failures. Evidence script verdict: PASS.
- Determinism: 160/160 same-context byte-identical AND 160/160 cross-execution-context
  byte-identical (alternate execution/request/trace ids) — prompts are now
  identity-INDEPENDENT, stronger than the baseline, which required a fixed canonical
  context because it projected ids. Delegation identity (D-8) differs from canonical
  160/160 under alternate contexts while prompts remain identical.
- Comparison vs accepted baseline: declared persona payload byte-identical 160/160
  (AC-A2-3); every new surface present 160/160; size delta +1,301..+1,713 chars
  (mean +1,542.2), all config/realised-state derived. Declared similarity 0.1421
  (unchanged); realised carrier 0.54–0.57; full-prompt similarity +0.05..+0.06 —
  shared new section structure, not differentiation loss. Collapse: none (≥0.99);
  clustering: none (≥0.90); accepted weak cluster (researcher/linguist/engineer)
  persists among the five weakest in both corpora.
- io-contract question-invariance 16/16; IO CONTRACT present 160/160.

### 25.4 Findings (record-only)

- F-A2-1: adversarial-family pairs show near-identical realised carriers (0.88–0.90)
  despite differing declarations — realised carrier expresses capability posture.
- F-A2-2: F-8 precedence shadows config `metadata_requirements` in all 16 personas.
- F-A2-3: corpus tokens are string/float/list/object only; `list<T>` + unknown-token
  leniency unexercised.
- F-A2-4 (C-4): adapter-path divergence untouched, standing debt.
- F-A2-5: `user_intent` in declared specs is grammar (weighting-rule triggers),
  correctly retained; only the duplicated runtime projection was removed.
- Hypothesis (AC-A2-9): CONFIRMED — existing persona definitions contain sufficient
  information for materially stronger prompts via interpretation alone.

### 25.5 EBA-P conformance and pause

No ownership drift (Host authority untouched; Boundary translation strengthened;
Engine capability unchanged). No registry surfaces touched. No provider execution
(AC-A2-5). Validation: 456 passed / 0 failed in a single combined run of all 21 affected/consumer
suites (S1/S3/S6 units; M.5 suites incl. m5s4a2; provider/transition/chorus contracts;
provider systems; S6 golden/dark; golden providers/engine; chord-execution golden;
smoke; Batch E e2e). No provider execution
(AC-A2-5). ruff unavailable — linting skipped (environment limitation).

Reports: `docs/design/cognition/m5s4a2-implementation-report.md`,
`m5s4a2-prompt-comparison-report.md`, `m5s4a2-io-schema-interpretation-report.md`,
`m5s4a2-runtime-metadata-classification.md`. Artefacts under
`tests/results/HITL-3/Batch-M/` (`m5s4a2-materialisation-maturation.py/.txt`,
`materialisations-a2/`, `matrix-a2.json`, `determinism-evidence-a2.json`,
`comparison-a2-vs-baseline.{json,md}`, `differentiation-analysis-a2.md`,
`io-schema-interpretation-a2.md`, `runtime-metadata-classification-a2.md`,
`materialisation-matrix-a2.md`).

**Status:** M.5.4.A-2 COMPLETE — **PAUSED** for tech-lead review. M.5.4.B not
commenced; no output.txt; no behavioural scoring; no M.5.4.C.

---

## §26 — M.5.4.B Provider Execution Corpus (2026-10-02)

### 26.1 Authorisation and scope

Directive: M.5.4.B AUTHORISED — execute the accepted M.5.4.A-2 corpus (16
non-cluster stdlib personas × Q1–Q10) against the real Ollama test provider
(`OLLAMA_ENDPOINT` / `OLLAMA_MODEL`, remote LLM machine, never localhost).
Evidence generation only: no prompt regeneration/mutation, no conformance
enforcement (ruling C-2 / R-2), no token budget work, no grammar/Chord/
materialisation/contract/registry/governance changes.

### 26.2 Implementation

`tests/results/HITL-3/Batch-M/m5s4b-provider-corpus.py` (modes preflight,
dark, corpus, analyse). Real-provider backend follows the M.5.3-ratified
`OllamaRuntimeBackend` pattern (direct HTTP, non-streaming, thinking disabled,
loud failures) — wiring only. Each pair: fresh executor/hub/backend/context,
one delegated crossing (delegation_counter == 1) through the host execution
path; prompt rendered by the delegated chain byte-compared against the
accepted A-2 artefact per pair. Corpus persisted incrementally (JSONL ledger
+ per-pair artefacts), resumable.

### 26.3 Evidence

- **Preflight (analyst Q1): PASS** — 13/13 checks (delegated=True, prompt
  byte-equality, non-echo real output, CR-08 carriage, D-7 replay echo, bridge
  provider block, bridge output == result output, no safety violations).
- **Dark tests: PASS** — governance rejection (loud, 0 backend calls, X.9
  enforcement before network); provider absence and model absence (loud
  `ProviderExecutionError` chains through host authority, `retry_limit: 0`,
  `fallbacks: []`). One behaviour confirmed (Decision 1).
- **Corpus: 160/160 executed, 0 failed, 0 integrity mismatches** — every
  executed prompt byte-equal to the accepted A-2 artefact. 16/16 personas,
  Q1–Q10 complete. Latency median 3.94s; outputs median 2267 chars.
- **Conformance (observational):** present 470/530 (88.7%), partial 16,
  absent 44 — conservative classifier; directive-highlighted fields:
  historian.precedents_used 9/10, devils_advocate.adversarial_notes 9/10,
  ethicist.ethical_score 8/10, creative.confidence/dissent 7/10.
- **Differentiation:** max mean cross-persona similarity 0.236
  (linguist~researcher); no collision pairs ≥0.5; chaos_monkey most distinct
  (0.888); weak-differentiation cluster librarian/linguist/researcher/
  safety_officer persists (relative, not collapse).
- **Realised state:** weight keys lexicalised 257/970; active modes only
  4/160 — weak output reflection of realised-state carriage.
- **Truncation:** 60/160 `done_reason=length` at the delegated default budget;
  absent-field rate 15.7% truncated vs 3.7% complete — recorded, not repaired
  (token budget work out of scope).

Artefacts: `materialisations-M-5-4-B/` (320 artefact files, corpus-m54b.jsonl
ledger, conformance/differentiation/realised-state/statistics/failure/matrix
artefacts, dark-evidence, preflight evidence); transcripts
`m5s4b-provider-corpus.{preflight,dark,corpus,analyse}.txt`. Reports:
`docs/design/cognition/m5s4b-{execution-report,behavioural-analysis,
persona-differentiation,output-conformance,corpus-statistics,
failure-analysis}.md`.

### 26.4 Findings (record-only)

1. Declared output contracts materially shape real responses (88.7%
   conservative present rate).
2. Personas remain differentiated under real execution; no collisions; the
   M.5.4.A weak cluster persists at low absolute similarity.
3. Realised-state carriage is weakly reflected in outputs (modes 4/160).
4. Provider output-budget truncation is the dominant execution risk and the
   main driver of missing declared fields.
5. Flag: directive text was received truncated after AC-B-3 — confirmation of
   any further AC-B criteria requested from the tech lead.

### 26.5 EBA-P conformance and pause

No ownership drift: Host authority (execution, routing, transport, retries,
fallback — dark tests show host retry authority governing the path); Boundary
translation (all 160 crossings through the EBA-P bridge, D-7/D-8 echo
verified); Engine capability (Cognition constructed and interpreted; acquired
no execution authority). No registry, grammar, contract, or governance
surfaces touched. No provider execution outside the corpus (dark tests fail
loudly by design). No new architecture.

**Status:** M.5.4.B COMPLETE — **PAUSED** for tech-lead review. M.5.4.C not
commenced (scoring, weighting, benchmarking, clustering analysis and
relative-performance evaluation remain out of scope until authorised).

### 26.6 Tech-lead review — ACCEPTED and CLOSED (2026-10-02)

Ruling: **M.5.4.B ACCEPTED** — tranche complete, closed. The provider corpus,
behavioural analysis, output-conformance evidence, dark-test results and
differentiation artefacts are accepted as the canonical evidence base for
M.5.4.C. No re-execution; no remediation authorised.

Accepted findings: F-B-1 (160/160 prompt equality, no mutation); F-B-2
(160/160 executed, 0 failures); F-B-3 (no collisions, no collapse — weak
cluster observable but not collapse); F-B-4 (470/530 present conformance —
measurable behavioural effect); F-B-5 (schema-aligned behaviour on
precedents_used / ethical_score / adversarial_notes / confidence / dissent —
behavioural influence, not deterministic compliance); F-B-6 (dark tests: loud
failure preserved, governance rejection pre-network); F-B-7 (delegation
identity consistent with ratified M.5.3 findings); **F-B-8 (new):** provider
truncation is the dominant non-conformance source — 60/160 (37.5%)
`done_reason=length`, 32/44 absent fields in truncated outputs; conformance
figures shall not be read as pure cognition failures — accepted as the most
significant optimisation signal of M.5.4.B.

Directive clarification: the truncated AC-B-3 directive text does not
invalidate execution; deliverables satisfy tranche intent; no further AC-B
reconstruction required. M.5.4.B formally complete.

Carried to M.5.4.C as evidence observations (not implementation instructions):
CF-1 (true conformance higher than raw figures — truncation effect); CF-2
(A-2 materialisation changes demonstrably altered provider behaviour); CF-3
(realised-state surfaces less influential than output-contract surfaces —
analysis required); CF-4 (behaviour-trigger surfaces weakly expressed —
analysis required); CF-5 (prompt-budget consumption vs behavioural benefit is
a first-class analysis candidate); CF-6 (materialisation tiers — full /
balanced / execution-optimised — may warrant future evaluation; no design
action authorised).

Not authorised until future authority: corpus re-runs, provider re-execution,
prompt/materialisation/persona/io_schema changes, budget tiers, optimisation
work.

**Status:** M.5.4.B **ACCEPTED — CLOSED**. Paused awaiting formal
authorisation of the next tranche.

## §27 — M.5.4.C Materialisation Optimisation and Ownership Analysis (2026-10-02)

### 27.1 Scope Executed

Analysis-only tranche per the M.5.4.C directive (workstreams C1–C8,
AC-C-1..AC-C-10, special instruction: insufficient evidence must be declared,
not inferred). Consumed the ACCEPTED immutable corpora — A-2 prompts
(`materialisations-a2/`, 160) and B provider corpus
(`materialisations-M-5-4-B/`, 160 responses + conformance/differentiation/
realised-state/statistics artefacts) — and produced one machine evidence file
(`tests/results/HITL-3/Batch-M/m5s4c-evidence.json`) via a read-only stdlib
script (`m5s4c-analysis.py`, transcript `m5s4c-analysis.txt`). No code, prompt,
grammar, persona or io_schema mutation. No provider execution. No new corpus.

Corpus integrity before analysis: 160/160 prompts read; 160/160 user sections
equal the recorded question; 160/160 io output fields equal matrix-a2
declared fields; 16/16 persona spec sections question-invariant.

### 27.2 Headline Findings (evidence only)

- **Corpus shape:** PERSONA SPECIFICATION is 71.46% of every prompt (6,557.7
  of 9,176.5 mean chars ≈ 1,846 of 2,584.5 provider-eval tokens). All 16
  personas declare the same 21 cognition + 4 config keys (460 distinct leaf
  paths) — differentiation is carried entirely by VALUES, not structure.
- **Engine consumption is the minority case:** exactly five operations execute
  deterministically (behaviour-mode evaluation, base-weight composition,
  memory scoping, hook execution, io shape validation). Zero production
  consumers verified for `authority_model`, `aggregation_modes`,
  `consensus_behaviour`, `transformation_rules`, `interaction_rights`,
  `governance_boundaries`, `signals`, and `weights.dynamic_rules` (sole
  reference: `cognition/registry/chord_adapter.py:57` comment);
  `inheritance_rules` is build-time only (`chord/stdlib/import_graph.py:180`),
  its behavioural flags never consumed at runtime.
- **`weights.dynamic_rules` measured split:** `base` ≈ 118.7 chars vs
  `dynamic_rules` ≈ 304.1 chars (min 65, max 444) ≈ 86 est. tokens ≈ 3.3% of
  every prompt — the single largest zero-consumer cost.
- **Lexicalisation two-tier evidence:** identifier tier high for
  io/output-fields (0.981), behaviour_modes (0.931); near-zero for
  authority_model (0.007), hooks (0.006), governance/inheritance/quantitative
  (0.000). Concept tier shows LLM-owned vocabularies DO reach outputs (weights
  1.000, priorities 0.944, epistemic ops 0.912) — lexical absence is NOT
  proof of no influence (binding caveat).
- **Trigger inertness confirmed corpus-wide:** `prompt_triggered_modes_mean`
  = 0.0 for all 16 personas (accepted F-2 reproduced). Mode identifiers never
  lexicalise (0.0–0.1 hits/response); effective-weight vocabulary does (0.4–
  4.2 weight-key hits; ethicist mentions weights in 90% of responses).
- **Spec→response similarity (Spearman, manual ranks):** ρ positive on all 10
  questions (0.174–0.590; overall 0.413 over 1,200 pairs): more similar specs
  produce more similar outputs, while response similarity stays low (mean
  0.13–0.19) — consistent with accepted F-B-3 (no collisions; weak cluster
  linguist/librarian/researcher remains most similar).
- **Truncation cross-tab reproduces F-B-8 exactly:** absent fields concentrate
  in `done_reason=length` (32/44); all whole-response-parseable outputs
  (pure/fenced JSON) occurred only in non-truncated responses.
- **Response shapes:** embedded JSON 60 (37.5%), markdown-labelled 45
  (28.1%), prose 51 (31.9%), pure JSON 3 (1.9%), fenced 1 (0.6%); markdown
  labels appear somewhere in 98/160 (61.3%) — the de facto extraction surface
  (separator channel carried 457/530 = 86.2% of present conformance fields).
  YAML suitability: NO evidence (unmeasured) — recorded as a gap.
- **Inheritance semantics:** build-time import-graph only; at execution time
  inheritance is performed by nobody; the behavioural flags are semantically
  unowned. `authority_model`/`aggregation_modes`/`consensus_behaviour` never
  execute and belong to the §16.25.2-deferred boundary.

### 27.3 Deliverables

- `docs/design/cognition/m5s4c-analysis-report.md` (main; AC status table)
- `docs/design/cognition/m5s4c-surface-classification.md` (C1, 31/31)
- `docs/design/cognition/m5s4c-ownership-matrix.md` (C2, 31/31)
- `docs/design/cognition/m5s4c-token-cost-analysis.md` (C3)
- `docs/design/cognition/m5s4c-behavioural-value.md` (C4)
- `docs/design/cognition/m5s4c-tier-design.md` (C5 — matrices only)
- `docs/design/cognition/m5s4c-output-contract-assessment.md` (C6 —
  recommendations only; parsers/validators NOT implemented)
- `docs/design/cognition/m5s4c-inheritance-semantics.md` (C7)
- `docs/design/cognition/m5s4c-decision-package.md` (C8 — DP-C1..DP-C5,
  promotion candidates P1–P5, evidence-ranked priority P3→P1→P2→P4; P5
  remains §16.25.2-deferred)
- Evidence: `tests/results/HITL-3/Batch-M/m5s4c-evidence.json`,
  `m5s4c-analysis.py`, `m5s4c-analysis.txt`

### 27.4 Insufficiency Statements (special instruction)

No ablation corpus exists — no surface-removal/promotion claim is
behaviourally proven; tier token savings are corpus-ratio estimates; per-
surface causality not derivable; `weighting_preferences`/`description`
concept rates inflated (generic words / prose symmetry); §16.25.2 post-
deferral value not evidenced.

### 27.5 EBA-P and Registry Review

No mutation performed, therefore no ownership drift, no authority
duplication, no registry change, no provider-authority change. Analysis
artefacts live under `tests/results/HITL-3/Batch-M/` and `docs/design/
cognition/` (established evidence-exception pattern from M.5.4.A/A-2/B).
Rollback: delete the M.5.4.C artefacts and docs; accepted corpora untouched.

**Status:** M.5.4.C **COMPLETE — ACCEPTED — CLOSED** (tech-lead ratification
recorded in 27.6; rulings R-C1..R-C9 applied).

### 27.6 M.5.4.C Tech-Lead Review and Ratification (tech lead, recorded substantially as issued, 2026-10-02)

M.5.4.C ACCEPTED and CLOSED. The analysis is the authoritative decision
basis for M.5.4.D. No re-analysis or additional evidence gathering required.
Rulings:

- **R-C1 (ownership model):** RATIFIED — Engine-Owned / LLM-Owned / Shared
  Contract / **Declared-Only** / **Deferred** adopted as the reference model
  for future cognition work; the zero-consumer-surface discovery accepted as
  a valid architectural finding.
- **R-C2 (classification amendment):** `transformation_rules` **Optional →
  Desirable** — absence of a runtime consumer does not demonstrate absence
  of model influence; surfaces describing permitted reasoning operations
  remain plausible behavioural contributors. Applied (marked) in
  `m5s4c-surface-classification.md`; band totals recomputed (Desirable 8 ≈
  826 chars / 9.0%; Optional 9 ≈ 1,433 chars / 15.6%).
- **R-C3 (tier model):** RATIFIED with terminology change — Full / Balanced /
  Lean / **Compressed**; the proposed *Minimum* designation retired.
  Compressed = constrained execution strategy for extreme context-pressure
  scenarios and smaller-context models; a fallback materialisation strategy,
  not the normal execution baseline. Applied (marked) in
  `m5s4c-tier-design.md`.
- **R-C4:** **Balanced ratified as the primary validation target** — not a
  production-adoption or execution-default decision; if a future validation
  corpus is authorised, Balanced is the first optimisation target evaluated;
  the accepted Full materialisation remains the baseline until validation
  demonstrates otherwise.
- **R-C5 (NEW ruling):** **Materialisation traceability** — strategy
  selection is a runtime concern and must be traceable independently of
  provider outputs. Future tiered execution shall record
  `materialisation_tier` / `materialisation_version` / `materialisation_hash`
  (or equivalent) as **host-generated execution metadata**; the host is the
  authority, the LLM is not. Required for replay, audit, differential
  analysis, regression investigation, runtime forensics. Implementation
  belongs to M.5.4.D.
- **R-C6:** promotion priority order ratified — **P3 → P1 → P2 → P4**; P5
  remains deferred.
- **R-C7:** §16.25.2 deferrals stand — no activation work for
  `authority_model` / `aggregation_modes` / `consensus_behaviour` or related
  surfaces; current evidence provides insufficient basis for activation.
- **R-C8:** inheritance findings accepted — declared behavioural inheritance
  flags (`inherit_temperament`, `inherit_interpretive_style`,
  `inherit_domain_arguments`, `inherit_weighting_tendencies`) currently lack
  runtime consumers; implementation recognised as build-time graph semantics,
  not runtime behavioural inheritance; no runtime inheritance behaviour
  assumed unless future work implements it explicitly.
- **R-C9 (D-tranche boundary):** M.5.4.D determines HOW accepted rulings are
  implemented; it may not revisit M.5.4.B evidence or M.5.4.C conclusions
  without explicit contradiction or new evidence. DP-C1..DP-C5 accepted
  (subject to R-C2/R-C3 amendments) as the implementation authority baseline.

Authorisation granted to **prepare M.5.4.D** (implementation, migration,
validation, runtime-integration, tier and ownership-resolution planning).
M.5.4.C activities paused.

---

## §28 — M.5.4.D Preparation (2026-10-02)

### 28.1 Scope Executed

Preparation only, per the ratification and D-authorisation. Ratification
recorded (27.6); the R-C2 and R-C3 amendments applied as clearly-marked
addenda to the accepted C artefacts (canonical classification and tier
naming now match the ratified baseline; pre-amendment figures retained
in-line for traceability); D-tranche candidate structure produced.

**Candidate structure** (`docs/design/cognition/m5s4d-candidate-structure.md`)
proposes: stage sequence D-1 (single-source metadata consolidation, P3) →
D-2 (`weights.dynamic_rules` ownership resolution, P1, gate G-1) → D-3
(trigger-evaluation activation review, P2, gate G-2) → D-4 (tier
implementation + R-C5 traceability metadata, P4, gates G-3/G-4/G-5) → D-5
(behavioural validation corpus, contingent, gate G-6); per-stage
mutation/validation/rollback/acceptance plans; EBA-P compliance plan; and
six open decision gates for tech-lead ruling.

### 28.2 Mutations (inventory)

- `docs/design/cognition/m5s4c-surface-classification.md` — R-C2 amendment
  (row 19 Optional → Desirable; band totals recomputed; §5 ratification
  record)
- `docs/design/cognition/m5s4c-tier-design.md` — R-C3 rename Minimum →
  Compressed (matrix header, tier table, rationale) with fallback definition;
  §2 band figures updated per R-C2; §6 ratification record (R-C3/R-C4/R-C2)
- `docs/design/cognition/m5s4c-decision-package.md` — status → RATIFIED;
  ratification record (R-C1..R-C9); figure/terminology alignment (15.6%,
  Compressed naming)
- `docs/design/cognition/m5s4c-analysis-report.md` — C5 tier naming aligned
  to R-C3 (Minimum → Compressed, retirement noted)
- `docs/design/cognition/m5s4d-candidate-structure.md` — NEW (preparation
  deliverable)
- session log — §27 status update, §27.6 ratification record, §28 (this
  section)

No code, prompt, persona, io_schema, grammar, registry or provider-runtime
mutations. No provider execution. Accepted evidence corpora untouched.

### 28.3 EBA-P and Registry Review

Documentation-only mutations: no responsibility moved across EBA-P
boundaries, no authority duplication, no registry change, no
provider-authority change. Rollback: revert the four amended docs, delete
the candidate structure, restore the prior session-log tail; accepted corpora
and evidence artefacts untouched.

**Status:** M.5.4.D **PREPARATION COMPLETE — CLOSED** (gate rulings recorded
in 28.4; D-1..D-4 authorised, D-5 not authorised).

### 28.4 M.5.4.D Gate Rulings (tech lead, recorded substantially as issued, 2026-10-02)

All six candidate-structure gates ruled. D is characterised as
**Implementation and Infrastructure** — not behavioural optimisation; the
behavioural proof phase remains gated behind a future validation corpus once
D's implementation work is complete.

- **G-1 — OPTION A RATIFIED (Engine-Composed).** `weights.dynamic_rules`
  promoted toward **Engine-Owned** status, subject to D implementation and
  validation. Rationale: ≈3.3% prompt cost, zero consumers, deterministic
  inputs, rules already reference engine-known values; rules are fundamentally
  **execution directives, not reasoning prose**. If a persona declares
  `risk_level > 0.7 → increase ethics weight`, the engine — not the LLM —
  performs that adjustment.
- **G-2 — PROCEED, CONSERVATIVELY.** Highest-risk D work item. Evaluation
  timing ruled: **Admission → Context analysis → Trigger evaluation → Weight
  composition → Materialisation**. Threshold semantics: numeric
  `threshold >= value`; boolean true/false; Any = presence only. Malformed
  triggers: **fail closed** (not best-effort), because trigger activation
  changes cognition behaviour. Additional ruling: trigger activation is
  **behaviour-changing** and therefore **requires a validation corpus before
  becoming baseline**.
- **G-3 — HOST SELECTS.** Host selects the tier; engine renders; LLM
  consumes. The LLM must never select Full/Balanced/Lean/Compressed — the LLM
  is not authoritative for execution configuration. Ownership: Chorais =
  authority; Cognition Engine = execution; Provider = consumer.
- **G-4 — HASH = RENDERED PROMPT BYTES ONLY.** Not provider output, runtime
  state, or metadata bundle. Record separately: `materialisation_tier` /
  `materialisation_version` / `materialisation_hash`. Rationale: deterministic
  replay becomes trivial.
- **G-5 — GOVERNANCE RETAINED IN ALL EXECUTION-ELIGIBLE TIERS.** Full /
  Balanced / Lean / Compressed all carry `governance_boundaries` or their
  compressed equivalent. Compression should reduce verbosity, not remove
  safeguards: **Compressed = governance-compressed, not governance-removed**.
  Applied as a marked amendment to `m5s4c-tier-design.md` (Compressed matrix;
  cost figures indicative pending D-4's compressed-governance definition).
- **G-6 — VALIDATION CORPUS NOT YET AUTHORISED.** D implementation (D-1..D-4)
  is explicitly separated from the D-5 validation corpus; the corpus can be
  designed properly only once the implemented deltas are known.
- **Sequencing (additional ruling):** D-1 metadata consolidation **must**
  complete before any tier implementation work — tiering before deduplication
  risks compressing duplicate data instead of removing it, which is backwards.
  (Consistent with the proposed D-1 → D-4 sequence.)

Net ruling table:

| Gate | Ruling |
|---|---|
| G-1 | Option A, Engine-Composed |
| G-2 | Proceed; fail-closed semantics; validation required before baseline |
| G-3 | Host-selected authority |
| G-4 | Hash rendered prompt bytes |
| G-5 | Governance retained in all execution tiers |
| G-6 | Validation corpus not yet authorised |

---

## §29 — M.5.4.D-1 Single-Source IO Metadata Consolidation (2026-10-02)

### 29.1 Scope Executed

D-1 (P3) executed per the §28.4 gate rulings and the sequencing ruling
(consolidation before tiers). The declared IO surfaces
(`io_schema`, `io_multiplicity`, `metadata_requirements`,
`required_output_fields`) are now interpreted into the derived IO CONTRACT
**exactly once** and their verbatim duplicates are removed from the
PERSONA SPECIFICATION config view (F-8 dedup — removal of duplicate data,
not compression). F-4 repaired: one metadata expectation object via the
schema-wins union (`io_schema.outputs.metadata` wins shared keys;
`metadata_requirements` contributes additional keys) — recovering the keys
the A-2 primary/fallback derivation silently dropped for 16/16 personas.
`required_output_fields` now carries contract carriage it never had under
A-2. Losslessness enforced: uninterpreted declarations carried verbatim
under `extra_declarations` (nested AND io_schema-top-level). Renderer
changed docstring-only (translation surface untouched). Full corpus
regenerated and proven information-equivalent to the accepted A-2 corpus.

**Evidence:** `materialisations-d1/` (160 prompts), `matrix-d1.json`
(160/160 review-ready incl. `io_single_sourced`),
`determinism-evidence-d1.json` (160/160 same-context + 160/160
cross-context byte-identical; identities context-derived as ratified),
`comparison-d1-vs-a2.{json,md}`, `m5s4d1-single-source-io.txt`
(`M.5.4.D-1 SINGLE-SOURCE IO VERDICT: PASS`). Headline: cognition
byte-identical 160/160; information-equivalent 160/160; 0 contract
surfaces lost; spec dedup 199,430 chars corpus (mean −1,246.4/pair);
contract growth mean +153.3 chars/pair (repaired carriage); net prompt
delta −174,900 chars corpus (mean −1,093.1/pair; 9,176.5 → 8,083.4 mean
chars, −11.9%). Accepted corpora/matrices digest-verified unchanged.

### 29.2 Mutations (inventory)

- `cognition/prompt_builder/persona.py` — `build()` derives `io_contract`
  + `config_view` (`_single_source_config`); `_derive_io_contract` gains
  `required_output_fields` carriage (sorted canonical projection), the
  `_merge_metadata` union (F-4), lossless `_carry_extra_declarations`, and
  the metadata_requirements-only fallback; new `_IO_CONTRACT_SURFACES` pin
- `cognition/provider/render.py` — docstring only (single-source statement)
- `tests/test_hitl_3_batch_m_m5s4a2_materialisation_maturation.py` —
  re-baselining amendments (byte-stability → cognition-scoped; recovered
  keys; required_output_fields; config-view pin; helper removal) — see
  Appendix A of the implementation report
- `tests/test_hitl_3_batch_m_m5s4d1_single_source_io.py` — NEW validation
  suite (17 functions / 93 items: corpus-wide single-source, superset,
  union, recovery, conflict scan, synthetic losslessness, partial/no-IO,
  determinism, EBA-P, hermetic)
- `tests/results/HITL-3/Batch-M/m5s4d1-single-source-io.py` — NEW evidence
  script; `materialisations-d1/`, `matrix-d1.json`,
  `determinism-evidence-d1.json`, `comparison-d1-vs-a2.{json,md}`,
  transcript — NEW artefacts
- `docs/design/cognition/m5s4d1-implementation-report.md` — NEW (incl.
  Evidence Re-Baselining Appendix A)
- session log — §29 (this section)

No grammar, persona-definition, registry, admission, provider-runtime or
host-authority mutations. No provider execution. No OLLAMA env reads.
Accepted corpora and matrices untouched (digest-verified).

### 29.3 Validation, EBA-P and Registry Review

**Validation:** 22 suites, single run — **561 passed, 0 failed** (S1
contracts integration/golden/dark; S3 delegation unit/integration/golden/
dark; S6 renderer unit/integration/golden/dark; M.5 suites `m5s1`, `m5s2`,
`m5s3`, `m5s4a`, `m5s4a-q6-q10`, `m5s4a2` (amended), `m5s4d1` (new);
chorus/provider/transition contracts; smoke). Ruff unavailable in
environment (lint skipped — environment limitation).

**EBA-P:** Host owns authority — untouched (delegation carriage verified
160/160: governance schema version, counter 1, actor echo, no safety
violations). Boundary owns translation — docstring only. Engine owns
capability — builder-internal consolidation; `cognition/io/validator.py`
admission authority untouched (still reads `model.config`). No ownership
drift, no authority duplication, no shadow path, no registry change.

**Rollback:** surgical per the report §9 — revert the two production
files' D-1 edits, revert the A-2 companion amendments, delete the new D-1
suite, evidence script and artefacts, this report and §29. Accepted
corpora/matrices require no restoration.

**Status:** M.5.4.D-1 **COMPLETE — PAUSED FOR TECH-LEAD REVIEW** (D-2 not
commenced; D-5 not authorised).

---

## §30 — M.5.4.D-2 Dynamic Rules Ownership Resolution (2026-10-02)

### 30.1 Scope Executed

M.5.4.D-2 (DP-C5-P1, G-1 ruling Option A: Engine-Composed) implemented
engine-side consumption of `cognition.weights.dynamic_rules`: declared rules
are extracted from `model.cognition["weights"]["dynamic_rules"]` and composed
into effective weights inside the weight-composition pipeline, after base
weights and the pre-existing deterministic context biases (unchanged).
Match semantics are exact string equality over the engine-known context keys
(`user_intent`, `cluster_type`, `risk_level`) — fail-closed, no
interpretation; additive deltas (keys absent from base are created at their
delta); fixed evaluation order (declaration-order independent); malformed
rules/groups/branches/deltas do not execute and are recorded with
machine-readable reasons; unexpected application failure preserves the
pre-rule composed weights. New engine API:
`compose_persona_weights_with_trace` (one evaluation → weights + explainability
trace). The orchestrator prompt path threads the trace into the builder only
when at least one rule executed; the renderer surfaces it in REALISED
EXECUTION STATE — so prompts change only where realised cognition changed
(RG-3). Clusters never consume rules (out of scope, pinned).

Key architectural finding (recorded, not actioned): under the delegated
corpus context (`user_intent` = verbatim query text, `risk_level` = "low"
default, `cluster_type` = None) no declared categorical branch matches, so
**no rule fires in the corpus path** and the D-2 corpus is byte-identical to
accepted D-1 (160/160). Rule execution is demonstrated engine-side, in-process
(no provider), by a 5-scenario × 16-persona firing matrix with arithmetic
cross-checks — all 12 non-empty-rule personas fire under categorical
contexts. Whether the delegated context should derive categorical intent/risk
values is the trigger-activation review (P2/D-3) and was NOT performed.

### 30.2 Mutations

Production: `cognition/weights/dynamic_rules.py` (new; pure evaluation
module), `cognition/weights/engine.py` (rule-aware composition + trace API),
`cognition/engine/orchestrator.py` (gated trace threading),
`cognition/prompt_builder/persona.py` (optional `dynamic_rule_trace` kwarg),
`cognition/provider/render.py` (realised-state inclusion),
`cognition/registry/chord_adapter.py` (docstring only — retired the
"no engine surface evaluates" claim). Tests:
`tests/test_hitl_3_batch_m_m5s4d2_dynamic_rules.py` (new, 55 tests);
`tests/test_hitl_3_batch_m_m5s1_materialisation.py` (one expectation
re-baselined to the ratified G-1 semantics — Evidence Re-Baselining Appendix
in the report). Evidence: `m5s4d2-dynamic-rules-evidence.py` + `.txt`
(verdict PASS), `materialisations-d2/` (160/160), `matrix-d2.json`,
`determinism-evidence-d2.json`, `comparison-d2-vs-d1.{json,md}`
(160/160 byte parity), `dynamic-rule-firing-matrix-d2.json`,
`fail-closed-evidence-d2.json` (8/8 cases). Docs:
`docs/design/cognition/m5s4d2-rule-evaluation-design.md`,
`docs/design/cognition/m5s4d2-implementation-report.md`, this §30.
Accepted corpora/matrices (A/A-2/B/D-1) digest-verified unchanged.

### 30.3 Validation, EBA-P and Registry Review

**Validation:** D-2 module 55/55. RG-2 accepted 23-file suite: **616/616
passed** (run inside the evidence transcript). RG-1 determinism: 160/160
same-context + 160/160 cross-context byte-identical; composition
repeat/declaration-order independent. RG-3 isolation: 160/160 corpus prompts
byte-identical to D-1 with identical effective weights; S1 delegated-style
16/16 personas isolated; 4 empty-group adversarial personas never fire;
synthetic no-rules personas compose to the exact pre-D-2 baseline. RG-4:
trace identifies rule/context-value/modification; skips carry reasons;
firing matrix + fail-closed artefacts auditable. RG-5: no grammar/schema
change (`Chord.g4` carries no `dynamic_rules` production; digest recorded);
real personas resolve with rules carried verbatim. RG-6: evaluation pre-
provider, in-process; no OLLAMA/env/network. RG-7: composition independent
of routing/tier metadata; no tier code introduced. Ruff unavailable
(environment limitation).

**EBA-P:** Host owns authority — untouched (delegation carriage verified
160/160: governance schema version, counter 1, actor echo, no safety
violations). Boundary owns translation — read as-is, no new translation
surface. Engine owns capability — strengthened: dynamic rules are now
engine-composed (G-1). No ownership drift, no authority duplication, no
shadow path, no EBA-P violation.

**Registry (ADR-0093):** no change to Registry Ownership, Capability
Registry, Discovery, Admission, Precedence, or Reference Ownership; adapter
semantics unchanged (docstring only); same resolver path as accepted D-1.

**Rollback:** surgical per the report §9 — delete the new evaluation module,
revert the five production-file edits and the one M.5.1 test expectation,
delete the D-2 test module, evidence script/artefacts, design/report docs
and this §30. Accepted corpora/matrices need no restoration.
`git checkout HEAD --` remains prohibited (dirty tree = authorised tranche
mutations).

### 30.4 Tech-Lead Acceptance (2026-10-02)

M.5.4.D-2 is **ACCEPTED — COMPLETE — CLOSED**. Review note recorded verbatim:

> D-2 proves rule execution.
> D-2 does not prove operational behavioural impact.
> Operational impact remains blocked behind context derivation and
> future validation corpus work.

The note re-affirms the §30.1 finding boundary: rule execution is proven
engine-side; the delegated corpus path derives no categorical context values,
so no rule fires operationally. Context derivation is P2 (D-3); behavioural
proof is D-5-gated. Neither is authorised by this acceptance. No further
work is authorised.

**Status:** M.5.4.D-2 **COMPLETE — ACCEPTED — CLOSED** (tech-lead review
ratified 2026-10-02; D-3 not commenced; trigger activation not performed;
D-5 not authorised; P4 tier work not commenced).

---

## §31 — M.5.4.D-3 Context Derivation & Trigger Activation Review (2026-10-02)

### 31.1 Scope Executed

M.5.4.D-3 (P2 readiness assessment; D-3 directive workstreams D3-1…D3-6)
executed as a read-only design/planning tranche. A census over the accepted
corpus (`resolve_reference`, read-only, existing engine surfaces as
observation only) established: 16/16 personas declare exactly one behaviour
mode; **25 declared trigger instances across 16 distinct types**; the adapter
projects **no triggers key** into `behaviour_config` (0/16); the live
`BehaviourEngine` evaluates only the mode-keyed `{user_intent|risk_level}`
equality shape no persona declares (engine liveness proven via synthetic
model); under delegated-style context `triggered_modes == []` 16/16 and 0/16
dynamic rules fired (D-2 finding re-affirmed). Dependency classification:
**0% immediately satisfiable; 28% (7 instances, 4 types) satisfiable with
derivation; 72% (18 instances, 12 types) unsatisfiable without new
signal/analyser surfaces**. Only 4/25 trigger instances exactly match own
declared `signals.emits` (2 semantic mismatches; adversarial class has no
matching emits). Context inventory: every trigger-capable coordinate
(classified intent, numeric risk, events, quality scores) has **no producer**
— `IntentRiskBinder`, `BehaviourModeTriggerEngine`, `SignalBus` are
unimplemented skeletons; hooks/memory/query surfaces are declarative only.
Derivation model: engine-owned deterministic rule-based classification
(additive surfaces only — `user_intent` ingress stays verbatim per AC-8);
host-owned `risk_level` ingress (unpopulated today); LLM classification
documented and rejected. Evidence-backed conclusion per the D-3 special
instruction: **"Do not activate triggers yet."** Eight conflicts/clarifications
raised (C-1 operator direction vs declared `low_*` family vs G-2 uniform `>=`;
C-2 legacy doc sequence vs G-2; C-3 mode activation semantics;
C-4 event vocabulary mismatch; C-5 action-executor absence;
C-6 `risk_level` overload; C-7 `memory_values` unconsumed; C-8 stale
NotImplementedError docstrings). Options A (derivation only) / B (derivation
+ pre-execution-class activation) / C (deferred) produced with blast-radius
evidence; D-4 recommendation package DP-D4-1…6 recorded. Full report:
`docs/design/cognition/m5s4d3-context-trigger-readiness.md`.

### 31.2 Mutations

**None** (analysis-only tranche). Artefacts:
`tests/results/HITL-3/Batch-M/m5s4d3-context-trigger-census.py` + `.txt`,
`m5s4d3-declared-trigger-census.json`, `m5s4d3-trigger-dependency-matrix.json`,
`m5s4d3-context-inventory.json`, the report doc, this §31. Accepted corpora
and matrices untouched.

### 31.3 Validation, EBA-P and Registry Review

**Validation:** census verdict **PASS** (11/11 checks — resolution, corpus
shape, classification coverage, inertness demonstration, engine liveness,
echo fidelity). Read-only guarantees held: no activation, no behaviour-engine
mutation, no trigger-execution code, no provider/delegation/network, no
OLLAMA env reads. Insufficient-evidence items recorded as proposals/open
conflicts, not facts.

**EBA-P:** Host owns authority — untouched (host-side intent classification
rejected as an ownership violation; governance `risk_level` ingress remains
host authority). Boundary owns translation — untouched (derivation would be
engine-side, post-translation, on the engine-native contract). Engine owns
capability — strengthened (derivation + trigger evaluation are engine
contract surfaces by design). Provider/LLM has no authority (echo-only,
R-C2 stands). No drift, no duplication, no shadow path.

**Registry (ADR-0093):** no change; triggers ride the generic
`behaviourModesField : BEHAVIOUR_MODES mapValue` carriage (`Chord.g4:178-179`)
— no grammar production, no adapter semantics change proposed.

### 31.4 Tech-Lead Acceptance (2026-10-02)

M.5.4.D-3 is **REVIEWED — ACCEPTED — CLOSED**. Rulings recorded:

> C-1 — Option A approved (per-type operator contract: `high_*`/
> `multi_option` → `>=`, `low_*` → `<=`).
>
> C-3 — Always-active modes; triggers additive.
>
> C-5 — Record-only actions.
>
> DP-D4-1 — Option A ratified as future implementation path.
>
> R-D3-1 — Trigger activation remains unauthorised until: context
> derivation exists, and a validation corpus has been authorised
> and executed.

The rulings resolve the §31.1 conflict register: the per-type operator table
supersedes uniform `>=` for numeric triggers (C-1); declared modes remain
always-active and future trigger evaluation is an additive modifier layer
(C-3); fired actions are record-only echoes, never executed without deferred-
surface authority (C-5); Option A (context derivation only) is the ratified
future implementation path, with trigger activation outside it (DP-D4-1).
R-D3-1's dual gate is unmet today: no derivation exists and D-5 remains
unauthorised.

**Status:** M.5.4.D-3 **COMPLETE — ACCEPTED — CLOSED** (tech-lead review
ratified 2026-10-02; trigger activation unauthorised per R-D3-1; D-4 not
directed; D-5 not authorised).

---

## §32 — M.5.4.D-4 Deterministic Context Derivation (2026-10-02)

### 32.1 Scope Executed

M.5.4.D-4 implemented DP-D4-1 **Option A: Context Derivation Only** as
ratified by the D-3 review. New engine-owned package `cognition/context/`
(`derivation.py`, pure functions, `DERIVATION_VERSION = "1.0.0"`) deriving two
additive surfaces from the existing canonical query input: `intent_class`
(categorical, two-tier explicit/implicit contract over the declared
vocabulary strict/creative/exploratory/strategic; within-tier category
collision → fail-closed `ambiguous`) and `risk_score` (additive evidence
lexicon, sorted-category summation, 1.0 clamp, `no-evidence` absence — never
0.0; separate from governance-owned `risk_level`). Pipeline position per G-2:
derivation runs inside `PersonaPromptStage` preparation between before-hooks
and behaviour evaluation. Carriage per the D-2 gating precedent: the bundle
threads to the builder only when a surface produced a classification/score;
the prompt carries an `echo_view` reduction (derivation version + input
SHA-256 + full surface records; the raw query is never re-carried in the
prompt body, DR-S6-5) projected into REALISED EXECUTION STATE; the full
bundle is streamed by the execution caller as a gated `derive_context` trace
event (projection path records nothing). Fail-closed throughout: invalid/blank
inputs, ambiguous classifications and injected evaluation failures produce
recorded non-classifications; orchestrator-level failure leaves prompts
byte-identical to the pre-D-4 baseline. The layer is **built, not consumed**
(R-D3-1/2/3): no trigger activation, no action execution, no behaviour-mode
change; weights and behaviour state verified unchanged corpus-wide. Corpus
regenerated to `materialisations-d4/`; comparative analysis against accepted
D-2 completed. Docs: `m5s4d4-context-derivation-design.md` (§1 design, §2
classification contract, §3/§4 derivation reports, §5 ownership matrix) and
`m5s4d4-implementation-report.md`.

**Flagged for tech-lead review (interpretation conflict):** D4-5 (derived
context may surface in REALISED EXECUTION STATE) vs the special instruction
("build the context layer, not use it"). Adopted reading: "not use" = no
cognitive consumer (triggers/weights/actions never read derived values);
prompt echo of realised derivation state is materialisation, not activation
(D-2 rule-trace precedent, same gate pattern — 32/160 pairs changed, 128
byte-identical). Alternative reading (no operational threading; prompts
byte-identical 160/160) is recorded in the implementation report §7 with its
surgical flip path; all determinism/traceability/replay evidence is
independent of that choice.

### 32.2 Mutations

| # | Path | Nature |
| --- | --- | --- |
| 1 | `cognition/context/__init__.py` | NEW — package contract surface |
| 2 | `cognition/context/derivation.py` | NEW — classification contract data + pure derivation functions |
| 3 | `cognition/engine/orchestrator.py` | ADDITIVE — `PersonaPromptStage.derived_context` (trailing field, default None); derivation step (G-2 position); gated `derive_context` trace event in `_execute_personas` |
| 4 | `cognition/prompt_builder/persona.py` | ADDITIVE — optional `derived_context` kwarg + canonicalised carriage |
| 5 | `cognition/provider/render.py` | ADDITIVE — `derived_context` projection in `_realisation_json` |
| 6 | `tests/test_hitl_3_batch_m_m5s4d4_context_derivation.py` | NEW — 77 tests (AC-D4-1..10, RG-1..RG-8) |
| 7 | `tests/results/HITL-3/Batch-M/m5s4d4-context-derivation-evidence.py` + `.txt` | NEW — evidence script + transcript (VERDICT: PASS) |
| 8 | `materialisations-d4/`, `matrix-d4.json`, `determinism-evidence-d4.json`, `comparison-d4-vs-d2.json/.md`, `derivation-matrix-d4.json`, `explainability-evidence-d4.json` | NEW — tranche evidence artefacts |

Not mutated: grammar (`Chord.g4` digest pinned `e61c737d…cf260`, no derived
productions), weight/behaviour engines, adapters, registry, runtime.py, all
accepted corpora and matrices (immutability digest-verified before/after).

### 32.3 Validation, EBA-P and Registry Review

**Validation:** evidence verdict **PASS**, 0 failures. Corpus: 160/160
generated, deterministic, review-ready; derived-context materialised on
exactly 32 pairs (Q3 `intent_class=strategic` tier-1; Q6 `risk_score=0.3`
production_impact) — matching the pre-implementation prediction; 128/160
byte-identical to accepted D-2; the 32 changed pairs **proven
derived-context-only** by section-split structural comparison (realised
section gains exactly `derived_context`; every other section byte-identical);
USER section identical 160/160 (RG-2 ingress lineage). Engine observation:
`triggered_modes` empty 160/160 (R-D3-2), effective weights == pre-D-4
baseline 160/160 (no derived consumption, no rule firing). Derivation matrix
17/17 scenarios pass with pinned outcomes, RG-1 triple-derivation determinism
and RG-3 replay (re-derivation from recorded `source_input` byte-exact per
scenario). Cross-context determinism 160/160. Regression: 24-file accepted
suite + D-4 module = **693 passed, 0 failed**. RG-7 purity (no env/network/
provider tokens in the derivation layer) and RG-8 grammar digest verified.

**EBA-P:** Host owns authority — untouched (`query → user_intent` ingress
read, never mutated; `risk_level` remains governance-owned; host-side
classification remains rejected per R-D3-5). Boundary owns translation —
untouched (derivation is engine-side, post-translation, on the engine-native
contract). Engine owns capability — extended (derived surfaces are
engine-owned with no cognitive consumer; LLM is not the authority for any
derived value). Provider has no authority (no provider execution occurred;
engine-side evidence only). No drift, no duplication, no shadow path.

**Registry:** no change — derived surfaces are engine-internal names, not
Chord productions; no grammar, adapter or registry semantics proposed.

**Status:** M.5.4.D-4 **COMPLETE — ACCEPTED — CLOSED** (tech-lead review
ratified 2026-10-02: context echoing within REALISED EXECUTION STATE accepted
and does not constitute trigger activation or context consumption;
`risk_score`/`risk_level` remain separate ownership domains; `intent_class`
and `risk_score` are authoritative engine-owned derived surfaces; acceptance
recorded in the implementation report, companion design doc §5 and this §32).
Mandatory pause remains observed: no D-5, no trigger activation, no provider
corpus work; trigger activation remains unauthorised per the R-D3-1 dual gate
— derivation now exists, validation corpus remains unauthorised.

---

## §33 — M.5.4.D-5 Behavioural Validation Corpus (2026-10-05)

### 33.1 Scope Executed

M.5.4.D-5 executed as a **shadow-only analysis tranche**: all seven directive
workstreams completed via a script-local evaluator
(`tests/results/HITL-3/Batch-M/m5s4d5-validation-corpus-analysis.py`, exit 0,
VERDICT PASS) with zero trigger activation, zero action execution, zero
weight mutation, zero derived-context consumption in production code, and
zero provider execution (no OLLAMA reads).

Results: **D5-1** census cross-check 25 instances/16 types across 16 personas
(0 mismatches vs accepted D-3 census); reachability **6 reachable-context-
derived** (3 types: high_risk ×4, low_risk ×1, user_intent ×1) / **1
deferred-post-execution** (critic low_confidence — reclassified vs D-3: D-4
derives intent/risk only, no post-execution phase exists) / **13
impossible-event** (signal/event-coupled by design) / **5 impossible-quality**.
**D5-2** coverage: intent_class 1/10 (Q3 strategic), risk_score 1/10 (Q6 0.3),
0 ambiguous; counterfactual 0.0-coercion would fire creative/low_risk on
9/10 — D-4's absence-is-absent design proven **load-bearing**. **D5-3**
corpus shadow 250 cells → 1 would-fire (creative × Q6, 0.3 ≤ 0.3 boundary-
inclusive) / 59 no-fire / 190 cannot-evaluate; fail-closed 12/12;
probe matrix SC-A..SC-K 11 firing cells, 11/11 pins matched, deterministic
on replay (C-1 operators demonstrated: `low_*` ≤ inclusive at 0.2/0.3,
`high_*` ≥ inclusive at 0.5/0.6, `==` for user_intent, 1.2→1.0 clamp). **D5-4**
blast radius 1/160 pairs (0.625%); 5/16 personas context-capable (analyst,
creative, researcher, safety_officer, strategist); worst case SC-E → 4
personas, 5 record-only directive echoes only. **D5-5** 17 mode-level action
directives → 0 executable / 12 deferred (11 increase_weight + veto) / 4
unowned (attack_structure, perturb, invert, simulate_threat) / 1
arbiter-dependent (escalate@arbiter, safety_officer; record-only per C-5).
**D5-6** future activation corpus designed (Q1–Q10 + SC-A..K ≈ 176+
executions; 160-pair regression vs `materialisations-d4/` with only the
creative × Q6 realised-echo delta permitted; execution preconditions and
success metrics specified). **D5-7** activation acceptance criteria
AC-VA-1..13 defined. **D-6 recommendation package** produced: OPT-1 authorise
D-6 corpus / OPT-2 stay disabled + enrich derivation coverage / OPT-3 stay
disabled pending event/quality surfaces — evidence only, selection belongs
to tech-lead review.

Primary-question answer recorded: **both candidate outcomes are partially
true** — limited activation is mechanically safe for the 6 reachable
instances (1/160 blast radius, fail-closed proven), and activation should
remain disabled until the R-D3-1 gate-b corpus is authorised and executed;
the **binding constraint is derivation coverage (10%)**, not activation
safety (76% of shadow cells cannot_evaluate).

**Historical record (directive instruction):** hooks/signals/events design
lineage gathered and line-verified from docs and conversation_history —
`persona-cognition-engine.md` §9 Hook Orchestration Runtime (`:254-272`,
declaration-order + monotonic event index; idempotence token
`(mode, trigger_hash)` at `:165`; Stage-2 ordering weights step 3 → triggers
step 4 at `:409-411`) and §11 Signal Bus (`:294+`, emit-only, observability-
first); `cognition-requirements-specification.md` R10 (`:71-74`) / R11
(`:76-79`, empty `listens_to` accepted without failure);
`missing-runtime-subsystems.md` (`:20` "Compute risk_level from
inputs/signals" — the never-built signals-based derivation that D-4
realised non-signal-wise; `:57` "listens_to is empty in all assets"; `:84-85`
idempotence guards + feedback-loop prevention);
`persona-field-taxonomy.md:167` (behaviour_modes "Triggered by risk,
contradiction, low-feasibility, or argument-received events" — event-class
triggers are signal-name-coupled BY DESIGN);
`state-of-the-union.md` §16 (`:328`, cognition hooks real stage-runner) and
§34 (`:346`, signals real-but-minimal, TWO surfaces);
`m3-experimental-substrate-classification.md:54-55, :119` (cognition hooks
Name-collector-only / signals Validating-only vs runtime fully live —
parallel substrates, asymmetric capability; disposition reserved for ADR-M3,
still open); `m3-lineage-resolution.md:107` (git twin pair
`execution/hook_manager.py` 2026-05-31 vs `cognition/hooks/runtime.py`);
runtime precedent BRANCH-0 Task 6.10 Signal Semantics (2026-03-27,
`signal_manager.py` built-ins on_start/on_complete/on_error, every emitted
signal recorded as an `Event` whose type is the signal name → `EventRouter`
reacts, warn-and-continue posture contrasted with cognition fail-closed).
Full record with implications recorded in the validation report §12.

### 33.2 Mutations

**Production code: NONE.** The shadow evaluator is script-local to the
evidence script; `chorais/` untouched; derivation purity scan True.

New tranche artefacts:

| # | Path | Nature |
| --- | --- | --- |
| 1 | `tests/results/HITL-3/Batch-M/m5s4d5-validation-corpus-analysis.py` + `.txt` | NEW — evidence script + transcript (source appended; VERDICT: PASS) |
| 2 | `m5s4d5-trigger-reachability-matrix.json` | NEW — D5-1 (+ historical_record, delta_vs_d3) |
| 3 | `m5s4d5-trigger-coverage-matrix.json` | NEW — D5-2 (+ counterfactual_zero_coercion) |
| 4 | `m5s4d5-shadow-activation.json` | NEW — D5-3 (corpus + probe matrix + fail-closed demonstrations) |
| 5 | `m5s4d5-blast-radius.json` | NEW — D5-4 (heat map, worst-case declared lexicon) |
| 6 | `m5s4d5-action-dependency-matrix.json` | NEW — D5-5 (+ historical_record, special_attention) |
| 7 | `m5s4d5-validation-corpus-design.json` | NEW — D5-6 (design only; NOT authorised for execution) |
| 8 | `m5s4d5-activation-acceptance-criteria.json` | NEW — D5-7 (AC-VA-1..13) |
| 9 | `m5s4d5-d6-recommendation.json` | NEW — OPT-1/OPT-2/OPT-3 evidence package |
| 10 | `docs/design/cognition/m5s4d5-validation-report.md` | NEW — D-5 Validation Report (incl. Historical Record §12) |

Not mutated: all accepted corpora and matrices (immutability digest-verified
before/after — 17/17 unchanged: `materialisations/`, `-a2/`, `-M-5-4-B/`,
`-d1/`, `-d2/`, `-d4/`, matrix.json ×5, derivation-matrix-d4,
determinism-evidence ×2, comparison-d4-vs-d2, D-3 census + dependency
matrix); grammar (`Chord.g4` digest pinned `e61c737d…cf260`, matched); no
provider artefacts.

### 33.3 Validation, EBA-P and Registry Review

**Validation:** evidence script exit 0, verdict **PASS**, check summary
`failures: 0`. CC-1 census cross-check 0 mismatches; CC-2 derivation replay
21/21 (10 corpus questions + 11 probes) deterministic and pin-matched;
pinned shadow counts all matched (reachability {6,1,13,5}; cells {1,59,190};
probe firings 11; actions {0,12,4,1}). Regression: D-1 + D-2 + D-4 suites
via subprocess pytest — **225 passed, exit 0**. Accepted-artefact
immutability 17/17 digests unchanged before/after. Grammar digest matched
accepted pin. No provider execution, no network, no OLLAMA reads.

**EBA-P:** Host owns authority — untouched (no ingress reads or mutations;
`risk_level` remains governance-owned). Boundary owns translation —
untouched (all evaluation performed on the engine-native contract,
script-local). Engine owns capability — unchanged in behaviour (shadow
evaluator only; `intent_class`/`risk_score` remain produced-traced-
materialised-**not-consumed** per D-4 acceptance). Provider has no authority
(no provider execution; evidence is engine-side shadow analysis only). No
drift, no duplication, no shadow path into production code.

**Registry:** no change — analysis-only tranche; no grammar, adapter or
registry semantics proposed; the D-6 recommendation package records options
only.

**Status:** M.5.4.D-5 **COMPLETE — ACCEPTED — CLOSED** (tech-lead review
ratified 2026-10-05: primary answer accepted — trigger-capable context
consumption can be analysed safely without activation, and **Coverage >
Activation** is the current programme constraint; R-D5-1 ratifies absence
semantics — no evidence ≠ zero; findings F-D5-1..F-D5-6 accepted; R-D5-2
formalises trigger **Family A** (context-derived) vs **Family B**
(event-driven), with the D-6 pathway applying to Family A only; **OPT-1
selected**; R-D5-3 bounds D-6 to context-derived trigger activation
validation only — event substrate, dispatcher/EventBus/SignalBus and hook
redesign not authorised; R-D5-4 routes the hooks/signals/events/triggers/
actions discussion to a separate ADR stream that shall not block D-6; D-6
**preparation** authorised. Acceptance recorded in the validation report
header (Tech-Lead Acceptance section) and this §33.)

---

## §34 — M.5.4.D-6 Preparation (2026-10-05)

### 34.1 Scope Executed

Recorded the D-5 acceptance (report header status → COMPLETE — ACCEPTED —
CLOSED; Tech-Lead Acceptance section with R-D5-1..R-D5-4, F-D5-1..F-D5-6 and
the OPT-1 selection recorded verbatim/near-verbatim; §33 status updated) and
produced the **M.5.4.D-6 Preparation Package**
(`docs/design/cognition/m5s4d6-preparation-package.md`), converting the
accepted D5-6 corpus design and D5-7 acceptance criteria into an executable
plan for **controlled validation of Family-A (context-derived) trigger
activation only** per R-D5-2/R-D5-3.

Package contents: §0 purpose; §1 scope boundary — the 6 reachable instances
/ 3 types / 5 personas enumerated verbatim with C-1 operators and declared
actions, Family B (13 event-driven), quality-class (5) and post-execution
(1) explicitly out of scope; §2 activation design plan — the delta (consume
`intent_class`/`risk_score`, emit additive realised-state echo), binding
semantics table (C-1/C-3/C-5/G-2/R-D5-1/R-D3-4/R-D3-5), the ordering decision
recorded (G-2 sequence vs historical Stage-2 ordering moot **in effect** for
D-6 because all six action directives are record-only; full G-2 ordering
becomes binding only if weight-sourced trigger effects are ever authorised)
and materialisation integration (echo confined to firing pairs; R-C5/G-4
traceability; Full tier per R-C4); §3 corpus execution plan — Block 1 (Q1–Q10
× 16 personas = 160, regression vs `materialisations-d4/`), Block 2 (SC-A..K
× 16 personas = 176), 336 planned executions, 1 + 11 pinned firing cells,
coverage/silence requirements, OLLAMA provider config per M.5.4.B precedent,
observational conformance, governance dark tests; §4 measurement plan;
§5 rollback gates RG-D6-1..10; §6 execution preconditions (R-D3-1 gate-a
satisfied; gate-b satisfied upon authorisation + execution); §7 open decision
points DP-D6-a..d (recommendation: config-gated activation with default off,
full probe block, per-response truncation accounting, `materialisations-d6/`
naming); §8 explicit out-of-scope; §9 planned deliverables; §10 pause.

### 34.2 Mutations

| # | Path | Nature |
| --- | --- | --- |
| 1 | `docs/design/cognition/m5s4d5-validation-report.md` | AMENDED — header status → ACCEPTED — CLOSED; Tech-Lead Acceptance section inserted after the header block (one stray fuzzy-match fragment removed; §1 census sentence verified intact) |
| 2 | `conversation_history/HITL-3/Batch-M/session-log.md` | AMENDED — §33 status → COMPLETE — ACCEPTED — CLOSED; this §34 appended |
| 3 | `docs/design/cognition/m5s4d6-preparation-package.md` | NEW — D-6 preparation package (planning only) |

Not mutated: all accepted corpora, matrices and D-5 evidence artefacts
(untouched, digest-stable from the D-5 run); no production code; no grammar;
no provider artefacts.

### 34.3 Validation, EBA-P and Registry Review

**Validation:** preparation-only tranche — no code to validate. Document
structure verified by inspection after every edit (§33 seam, §34 placement,
report header block cleanliness). The D-5 evidence corpus remains the pinned
expectation source for D-6 execution and was not modified.

**EBA-P:** Host owns authority — untouched (D-6 execution preconditions
explicitly require a separate directive; R-C5 traceability and G-3
host-selected tiers carried into the plan). Boundary owns translation —
untouched. Engine owns capability — unchanged (activation design planned,
not implemented; the planned delta is engine-owned, pre-provider, fail-closed
per G-2). Provider has no authority (no execution; OLLAMA config deferred to
the D-6 directive). No drift, no duplication, no shadow path.

**Registry:** no change — planning only; the planned activation delta adds
engine-internal realised-state surfaces, not Chord productions.

**Status:** M.5.4.D-6 **PREPARED — AWAITING EXECUTION DIRECTIVE**
(mandatory pause: no implementation, no corpus generation, no provider
execution, no activation; the §7 decision points DP-D6-a..d await directive
adoption or amendment; R-D3-1 gate-b remains unmet until the corpus is
authorised and executed).

---

## §35 — M.5.4.D-6 Controlled Context-Derived Trigger Activation Validation

**Date:** 2026-10-05
**Tranche:** HITL-3 / Batch M — M.5.4.D-6
**Authority:** fig (figurativelycthulhu, tech lead)
**Executor:** Zed (GC)
**Companion report:** `docs/design/cognition/m5s4d6-validation-report.md`

Directive adopted DP-D6-a..d and authorised execution under OPT-1. D-6 is an
observational validation tranche under R-D6-0: activated triggers produce
traces / echoes / activation records only — no weight mutation, no
behaviour-mode gating, no action execution, no output-requirement change.
Family A (context-derived: high_risk, low_risk, user_intent) only; Family B
(event-driven) and the hooks/signals/events substrate remain outside scope
per R-D5-2/R-D5-3/R-D5-4.

### 35.1 Scope Executed

- **Activation machinery implemented (config-gated, default OFF):**
  `cognition/context/trigger_activation.py` (C-1 semantics, G-2 ordering,
  fail-closed, R-D5-1 absence semantics, R-D5-2 family scoping); wiring
  through `cognition/engine/orchestrator.py`, `cognition/engine/runtime.py`
  (tab-indented), `cognition/prompt_builder/persona.py`,
  `cognition/provider/render.py`, `chorais/runtime/persona_executor.py`.
  Host kwarg only — never env-read. 93-test D-6 suite added.
- **Preflight 28/28 PASS** (carriage, delegation identity, envelope hashes,
  parameters, prompt byte-equality). **Dark tests 4/4 LOUD_FAILURE**
  (governance rejection gate ON and OFF → backend_calls=0; provider absence
  and model absence → 1 attempt then loud failure; no silent degradation,
  no shadow execution, no governance bypass).
- **Validation corpus executed live (DP-D6-b):** Block 1 (Q1–Q10 × 16
  personas = 160) + Block 2 (SC-A..SC-K × 16 = 176) = **336/336 ok, 0
  unresolved failures**. Prompt byte-equality vs accepted D-6 artefacts
  336/336; echo confinement 336/336; echo prompts 12/12; empty outputs 0.
  Four historical failures (strategist@Q3, adversarial_critic@Q4, analyst@Q4
  invoke timeouts; chaos_monkey@Q4 remote closed) were **superseded by
  successful re-execution on resume** — failure rows retained append-only in
  the ledger and disclosed in `failure-analysis-m54d6.md`,
  `statistics-m54d6.json` (`pairs_failed_superseded = 4`), the analyse
  verdict line and the markdown matrix. Post-execution analysis-tool
  correctness fix applied and disclosed: `_load_ledger` now applies
  latest-ok-per-pair supersession (analysis tooling only; verdict gates on
  unresolved only).
- **Trigger evaluation matrix:** 525 cells (25 declared instances × 21
  scenarios); Block 1 1 fire / 59 no-fire / 190 cannot; Block 2 11 / 55 /
  209; Family-A reachable cells 126. **Fail-closed 64/64 checks → no-fire**
  (SC-H ambiguous, SC-I no-evidence, blank, malformed). Census cross-check:
  25 instances, 6 Family-A, **0 mismatches** vs D-3/D-5 pins.
- **12 firing pairs (3.57%)** — creative@Q6 (low_risk 0.3 boundary);
  creative@SC-A (0.2); creative@SC-B (0.3 boundary); safety_officer@SC-C
  (0.5 boundary); researcher + safety_officer + strategist@SC-D (0.6
  boundary); analyst + researcher + safety_officer + strategist@SC-E (1.0
  clamp); creative@SC-F (user_intent). All 12/12 match D-5 pinned
  expectations exactly.
- **Activation matrix (R-D6-0):** 336/336 confined; activation_version 1.0.0;
  echo well-formed 336/336; weights invariant 160/160 (Block 1 vs D-4);
  comparison vs accepted D-4: **159/160 byte-identical**, creative@Q6
  echo-only delta, `structural_delta_ok`, `user_lineage_ok`.
- **Determinism & replay:** 336/336 double-generation byte-identical (gate
  ON); derivation replay 21/21 deterministic, pinned values match D-4/D-5.
- **User-directed pause on ollama testing** was honoured mid-tranche; corpus
  resumed and completed on the user's explicit resume instruction.
- **Supplementary output-format/truncation analysis (user-directed,
  read-only):** `output-format-m54d6.{json,md}` — truncation 122/336
  (36.31%; all truncated at eval_count exactly 512 = completion budget, not
  context); strict-JSON 111/336 (33.0%) vs M.5.4.B 3/160 (1.9%); **0/122
  truncated outputs parse**; conformance 827 present / 178 partial / 108
  absent of 1113 observations (absent fields: 73 in truncated vs 35 in
  complete); markdown degrades gracefully under truncation, JSON fails
  wholesale. Evidence only — no parser, validator or budget change
  implemented (C6/DP-C4 boundary respected).
- **Regression: 786 passed** (84.56 s, incl. the 93-test D-6 suite); grammar
  pin `e61c737d7d55882744f7b1b2064dd75d5c6560c989527666a3b938be3d7cf260`
  unchanged; accepted artefacts immutable.

### 35.2 Mutations

| Path | Change |
| --- | --- |
| `cognition/context/trigger_activation.py` | NEW — engine-side trigger evaluation (C-1 / G-2 / fail-closed / R-D5-1 / R-D5-2) |
| `tests/test_hitl_3_batch_m_m5s4d6_trigger_activation.py` | NEW — 93 tests (both gate states) |
| `cognition/context/__init__.py` | AMENDED — exports + docstring |
| `cognition/engine/orchestrator.py` | AMENDED — `PersonaPromptStage.trigger_activation`; orchestrator kwarg default False; gated evaluation post-derivation / pre-weights; gated trace in `_execute_personas` |
| `cognition/engine/runtime.py` | AMENDED — facade kwarg + pass-through (tab-indented file) |
| `cognition/prompt_builder/persona.py` | AMENDED — build kwarg + presence-gated `prompt["trigger_activation"]` echo |
| `cognition/provider/render.py` | AMENDED — conditional preamble sentence + `_realisation_json` key |
| `chorais/runtime/persona_executor.py` | AMENDED — host gate kwarg default OFF, threaded to `CognitionEngineRuntime` |
| `tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py` | AMENDED — `_load_ledger` supersession semantics (analysis-tooling fix, disclosed) |
| `materialisations-d6/` | NEW — prompts/outputs × 21 scenarios, ledger (340 rows, append-only), preflight/dark/statistics/conformance/truncation/drift/differentiation/echo/failure-analysis/matrix/output-format artefacts |
| `tests/results/HITL-3/Batch-M/` | NEW — `trigger-evaluation-matrix-d6.json`, `activation-matrix-d6.json`, `determinism-evidence-d6.json`, `derivation-replay-d6.json`, `census-crosscheck-d6.json`, `comparison-d6-vs-d4.{json,md}`; evidence scripts `m5s4d6-trigger-activation-evidence.py`, `m5s4d6-provider-corpus.py`, `m5s4d6-output-format-analysis.py` + transcripts |
| `docs/design/cognition/m5s4d6-validation-report.md` | NEW — D-6 validation report (§0–§18 incl. D-7 recommendation package DP-D7-1..5) |
| `conversation_history/HITL-3/Batch-M/session-log.md` | AMENDED — §35 appended |

Not changed: weights engine, behaviour engine, governance model, Chord
grammar (pin `e61c737d…`), persona specifications, all accepted prior-tranche
artefacts (`materialisations/` `-a2/` `-M-5-4-B/` `-d1/` `-d2/` `-d4/`, D-3
and D-5 JSONs).

### 35.3 Validation, EBA-P and Registry Review

**Validation:** live corpus 336/336 ok with byte-equality and echo
confinement verified per pair; preflight 28/28; dark 4/4 LOUD_FAILURE;
determinism 336/336 double-generation; derivation replay 21/21 with pins
matching D-4/D-5; fail-closed 64/64; regression 786 passed. All AC-D6-1..10
and RG-D6-1..10 pass — mapping table in report §15. Key verdict lines:
evidence transcript L87 `TRIGGER ACTIVATION VERDICT: PASS`; corpus live run
`CORPUS RUN COMPLETE: ok=336 failed=0`; analyse `ANALYSE: PASS`.

**EBA-P:** Host owns authority — the activation gate is a host kwarg (default
OFF, never env-read); the host authorised the validation execution explicitly.
Boundary owns translation — untouched. Engine owns capability — trigger
evaluation is engine-side, pre-provider, deterministic and fail-closed (G-2);
R-D6-0 keeps activation observational (echo only; weights/modes/actions
invariant; 160/160 weight invariance and 159/160 byte-identity vs D-4 are the
proof). Provider has no authority — outputs never influence evaluation;
derivation replay pins are engine-owned. No drift, no duplication, no shadow
path; the event/signal substrate was not touched (R-D5-3/R-D5-4). R-C5
traceability carried: activation metadata, materialisation lineage and
envelope trace hashes recorded host-side for every pair (DP-D7-5).

**Registry:** no Chord productions changed; `trigger_activation` is an
engine-internal realised-state surface with presence-gated prompt carriage;
grammar pin `e61c737d7d55882744f7b1b2064dd75d5c6560c989527666a3b938be3d7cf260`
unchanged.

**Special-instruction verdict recorded (report §12):** the reachable Family-A
corpus is validated as safe, deterministic, confined infrastructure;
behavioural utility was not and could not be demonstrated under R-D6-0
(echo-only), and the binding programme constraint is reconfirmed as
**Coverage > Activation**. Practical-value honesty is stated explicitly:
activation demonstrates safe machinery, not behavioural benefit.

**Tech-lead acceptance (2026-10-05):** M.5.4.D-6 **ACCEPTED** — the
validation report, activated corpus, evaluation/activation matrices and
determinism/replay/governance/truncation evidence are accepted as the
authoritative record of D-6; the DP-D7-1..5 recommendation package is
accepted as the evidence base for future trigger-disposition decisions.
Granted without amendment or additional ruling.

**Status:** M.5.4.D-6 **ACCEPTED — COMPLETE — CLOSED**. Additionally the
full **M.5.4.D tranche series (D-1..D-6) is ACCEPTED — COMPLETE — CLOSED**.
Standing effect of closure: activation remains configuration-gated with
default OFF (DP-D7-1); behavioural-effect work requires explicit future
authority to lift R-D6-0 (DP-D7-2); **Coverage > Activation** remains the
binding programme constraint and Family-B / event-driven triggers remain a
separate ADR stream (DP-D7-3, R-D5-3/R-D5-4); R-C5 traceability and the
DP-D7-4 output-strategy evidence carry forward. Mandatory pause maintained —
no further authorised activity under M.5.4.D; the programme awaits new
authority.

---

## §36 — M.5.4.E Persona Roundtrip Certification and Provider Completion Characterisation

**Date:** 2026-10-05
**Tranche:** HITL-3 / Batch M — M.5.4.E
**Authority:** fig (figurativelycthulhu, tech lead)
**Executor:** Zed (GC)
**Companion report:** `docs/design/cognition/m5s4e-certification-report.md`

Certification tranche: determine whether the complete Chorais → Cognition
Engine → Provider → Cognition Result → Chorais roundtrip is fully
characterised, replayable, explainable and operationally understood, with
mandatory explanation of the 512-token completion boundary observed
throughout D-6 (`eval_count=512` on every truncated response). No cognition
behavioural changes (AC-E-9): the corpus re-executed the accepted D-6
materialisations byte-identically, same parameters, no runtime/engine/grammar
code modified.

### 36.1 Scope Executed

- **Evidence script:** `tests/results/HITL-3/Batch-M/m5s4e-roundtrip-certification.py`
  (modes census / preflight / dark / probe / corpus / replay / analyse;
  imports the D-6 corpus module with per-model lineage patching —
  `materialisations-e/model-{a,b}/`; D-6 materialisation directory untouched
  as the byte-equality integrity reference).
- **R-E-1 sequencing honoured:** entire Model A (`gemma4:12b`) corpus
  (336/336 ok) completed before any Model B (`gemma4:26b`) execution; no
  interleaving anywhere (probes and replay also ran A-then-B).
- **Census:** ollama 0.35.1; both models context length 262 144;
  `num_predict` absent from both Modelfile default parameter sets;
  ownership citations recorded for five budget-setting surfaces.
- **Preflight 10/10 both models** (byte-equality, delegated crossing,
  envelope ids, echo confinement, output/done_reason recorded).
- **Dark tests 4/4 PASS** under E lineage (governance rejection gate ON and
  OFF both pre-network with zero backend calls — activation does not bypass
  governance; provider absence and model absence loud-fail through the same
  error chain as accepted D-6 evidence).
- **Corpus 672/672 ok, zero failures, zero superseded** (336 + 336; one
  distinct parameter set `temperature 0.0 / max_tokens 512` across all
  pairs; prompt byte-equality 672/672; echo confinement 672/672;
  bridge-output fidelity 672/672).
- **Budget ladder (E-3):** persona-declared `max_tokens` override
  {512,1024,2048,4096} on analyst@Q3 + strategist@Q10, both models: budget
  512 → `done=length, eval_count=512`; budgets ≥1024 → natural stop at
  630-807 tokens. Provider honours larger budgets; materialisation proven
  budget-invariant (prompt bytes equal accepted artefact at every budget).
- **Streaming probes (E-7):** stream false / true / omitted on the same
  prompt+budget: `eval_count=512` in all modes, accumulated streamed text
  byte-equal to non-streamed; delegated path pins `stream=false`.
- **Replay:** 8 pairs per model double-generation — prompts byte-replayable
  16/16; outputs NOT byte-replayable (provider sampling non-determinism at
  temperature 0.0; eval_count variance; two stop↔length boundary flips per
  model-class) — characterised, owned as provider-side, and bounded:
  replay guarantee = prompt bytes + envelope trace + metadata.

### 36.2 Findings

- **F-E-1 — 512 boundary explained (mandatory):** configuration-imposed —
  the host-side PersonaExecutor default `max_tokens=512`
  (`chorais/runtime/persona_executor.py` L639/873/987/1135-1137), exercised
  because the accepted persona fields declare only provider+model; bridge
  carries it verbatim as `num_predict`; provider truncates exactly at it.
  NOT provider-imposed (ladder), NOT runtime/bridge-imposed, NOT a
  Modelfile default (census). Overridable persona-declared, no grammar
  change (proven by the ladder mechanism).
- **F-E-2 — Roundtrip certified:** 672/672 pairs pass all eight chain
  checks; single-persona delegated roundtrip certified as fully traced with
  completion bounded by the host-owned budget.
- **F-E-3 — Model A reproduces D-6 baseline:** truncation 122/336 = 36.31 %
  (identical count), block rates 45.62 %/27.84 % (identical), strict-JSON
  110 vs 111, containers near-identical, conformance 828/178/107 vs
  827/178/108 — faithful re-execution; residual deltas = sampling variance.
- **F-E-4 — Model B truncates more:** 180/336 = 53.57 % (all exactly 512);
  conformance degrades proportionally (absent 209 vs 107) — truncation
  remains the dominant conformance driver, confirming M.5.4.B/D-6.
- **F-E-5 — Recovery tracks truncation:** complete 64.0 % (A) vs 46.4 %
  (B); truncated-JSON balance-repair recoverable 29/39 (A), 43/62 (B);
  strict-JSON 32.74 % / 30.95 %.
- **F-E-6 — Chorais is blind to truncation today:** `done_reason` /
  `eval_count` exist at the bridge but do not reach the Chorais-visible
  result surface — gap closed by the proposed Response Handoff Contract
  (`docs/design/cognition/m5s4e-response-handoff-contract.md`, PROPOSED,
  design-only; fields completion_status, done_reason, truncated,
  completion_tokens, completion_budget, container_type; behaviourally
  neutral).
- **F-E-7 — Provider output non-determinism:** greedy decoding at
  temperature 0.0 is not byte-stable on this runtime path; truncation
  classification for near-boundary outputs is stochastic; corpus-level
  rates are stable.

### 36.3 Artefacts

Under `tests/results/HITL-3/Batch-M/materialisations-e/`:
provider-config-matrix, preflight ×2, dark-evidence, probe-budget-ladder ×2,
probe-streaming ×2, `model-{a,b}/corpus-m54e.jsonl` + outputs trees,
replay ×2, truncation/completion/recovery/conformance/dual-comparison/
roundtrip-certification matrices (+.md), failure-analysis. Transcripts:
`m5s4e-roundtrip-certification.<mode>.txt`. Reports:
`docs/design/cognition/m5s4e-certification-report.md`,
`docs/design/cognition/m5s4e-response-handoff-contract.md`.

### 36.4 Status

**Tech-lead acceptance (2026-10-05):** M.5.4.E **ACCEPTED** — granted
without amendment or additional ruling. The certification report, the
672-pair dual-model corpus, the configuration matrix, probe/replay
evidence, all certification matrices, the roundtrip certification package
(672/672 pairs certified) and the proposed Response Handoff Contract are
accepted as the authoritative record of M.5.4.E. The 512-token boundary is
accepted as explained to ownership (configuration limitation,
host-side PersonaExecutor default, overridable without grammar change).
The replay guarantee is normative going forward: prompt bytes + envelope
trace + metadata are replayable; provider output bytes are not on this
runtime path. The Response Handoff Contract remains PROPOSED — design
only; implementation requires separate authority. The §10 Batch M closure
recommendation is accepted as the certification input to Batch M closure
review; Batch M closure itself remains a separate tech-lead decision.

**Status:** M.5.4.E **ACCEPTED — COMPLETE — CLOSED**. Mandatory pause
maintained: no Batch N, no ADR-RX-01 implementation work, no cluster
cognition work — the programme awaits new authority.

## §37 — Overall Ruling on Persona Cognition Runtime

**Date:** 2026-10-05
**Authority:** fig (figurativelycthulhu, tech lead)
**Type:** Programme-level status ruling (recorded as received)

**Ruling:** Persona Cognition Runtime is **PROVISIONALLY COMPLETE — PENDING
CLOSE-OUT REVIEW**.

**Recorded interpretation (scope of this entry only):** the persona
cognition runtime programme area — whose current accepted record is the
M.5.4 tranche series (A/A-2, B, C, D-1..D-6 and E, all ACCEPTED —
COMPLETE — CLOSED per §29–§36) — is considered complete for the present
programme scope, subject to a future close-out review by the tech lead.

**Effect:**

- The provisional status changes nothing about the accepted tranche
  records: all M.5.4 evidence, rulings and closures stand as accepted.
- The close-out review is a future tech-lead activity; its scope, inputs
  and timing are **TBD and not authorised by this entry**.
- No new implementation, validation, provider-execution or architecture
  work is authorised by this ruling.
- Standing pauses remain in force: no Batch N, no ADR-RX-01
  implementation, no cluster cognition work, no handoff-contract
  implementation — each awaits explicit authority.

---

## §38 — M.5.4.F Batch M Close-Out Review and Certification Decision

**Date:** 2026-10-06
**Authority:** fig (figurativelycthulhu, tech lead)
**Executor:** Zed (GC)
**Type:** Close-out tranche execution record (evidence-led; mandatory pause at end)

### §38.1 Authorisation and mid-tranche ruling

M.5.4.F was authorised 2026-10-05 (§37 refers). The following mid-tranche
ruling was received and implemented:

> "I authorise the increase of the DEFAULT_COMPLETION_BUDGET to be 1024
> instead of 512." (tech lead, 2026-10-05)

### §38.2 F-1 — completion budget remediation (implemented + validated)

- `chorais/runtime/persona_executor.py`: `DEFAULT_COMPLETION_BUDGET = 1024`
  (authorised); `_resolve_completion_budget()` 4-layer resolution
  (persona expansion config → persona fields →
  `provider_context.provider_config` → authorised default) with source
  attribution (`max_tokens_source`) and the `persona.provider.budget` log
  line; loud `ValueError` on present-but-invalid budgets **before any
  provider invocation** (M-S9); scattered literal-512 fallbacks retired
  (lines 657/891/1005 → named-constant defensive fallbacks).
- `chorais/providers/ollama_llm.py`: carriage-level 1024 default mirrored.
- `cognition/provider/ollama.py`: legacy Mode-A client deliberately
  unchanged (constructor 512 + `OLLAMA_MAX_TOKENS`); documented.
- Census (offline, mock backend): 7/7 scenarios PASS — full resolution
  ladder with precedence + source, both invalid budgets LOUD with
  backend_calls=0 (fail closed), delegated-contract leakage 0, both module
  constants == 1024. Artefact: `budget-resolution-matrix-m54f.json/.md`.
- Regression: 201 unit + 76 dark/golden/fastlane + 611 M.5.4 suites =
  **888 passed, 0 failed**. No repo test pinned the former 512 default.

### §38.3 Provider evidence (R-E-1 honoured: full Model A before any Model B)

- Preflight (per model): 13/13 checks PASS × 2 — byte-equality vs accepted
  D-6 artefacts, delegated crossings, envelopes, echo confinement,
  bridge-observed `max_tokens == 1024`, no source leakage, offline
  budget-source assertion (`provider_context_config`).
- Dark (once, Model A env): 4/4 PASS — governance rejection (gate ON/OFF,
  backend_calls=0), provider absence, model absence — all loud.
- Corpus: model-a **336/336 ok, 0 failed**; model-b **336/336 ok, 0
  failed**; distinct parameter set per model exactly
  `{"max_tokens": 1024, "temperature": 0.0}`; prompts byte-equal accepted
  D-6 renders 672/672; echo confinement 672/672; contract leakage 0.
- Replay (8 pairs × 2 runs × 2 models): prompt replay **8/8 both models**
  (pass criterion); output byte-equality 1/8 (a) and 0/8 (b) — accepted E
  non-determinism finding re-confirmed; disclosure: `ethicist@SC-G-intent-strict`
  (model-b) flipped `length`→`stop` across replay runs (eval 1024/881) —
  sampling variance at the budget boundary, prompts byte-identical.
- Analyse: **PASS** — all matrices written.

### §38.4 Headline findings (F-4)

- Truncation: **1/336 = 0.30 % per model** (model-a `strategist@SC-J-tier2-strategic`,
  model-b `ethicist@SC-G-intent-strict`; both exactly eval_count=1024)
  vs 36.31 %/53.57 % at budget 512 (E). Block 1 truncation-free on both
  models. Prior truncation-dominated findings confirmed as **512-budget
  artefacts**; residual classes (boundary truncation, JSON malformation,
  container diversity, format-driven absent fields, output
  non-determinism) disclosed as intrinsic model behaviour.
- Strict JSON 43.75 %/49.11 % (E: 32.74 %/30.95 %); `json-truncated`
  extinct (39/62 → 0/0); recovery `complete` 256/229 (E: 215/156);
  conformance `present` 958/828 of 1113 (E: 828/570); absent-in-truncated
  3/0 of 1113.
- Roundtrip chain certification: **672/672 pairs certified, 0 failing**
  (9 checks per pair incl. `budget_config_driven_1024`).

### §38.5 Workstream deliverables (all COMPLETE, review pending)

- F-1 `docs/design/cognition/m5s4f-completion-remediation.md`
- F-2 `docs/design/cognition/m5s4f-structured-consumption.md` — no runtime
  structured parser exists (explicit finding); declared-field extraction
  72.2 % complete-class; remainder format-driven, not truncation-driven
- F-3 `docs/design/cognition/m5s4f-response-handoff-validation.md` —
  contract **VALIDATED**: coverage 1.0 from existing metadata;
  `prompt_eval_count` adopted (zero-cost); `budget_source` deferred;
  `m5s4e-response-handoff-contract.md` status PROPOSED → VALIDATED
  (no implementation authorised)
- F-4 `docs/design/cognition/m5s4f-natural-completion-analysis.md`
- F-5 `docs/design/cognition/m5s4f-decor-reconciliation.md` — all DECOR
  items dispositioned: 37 Resolved / 12 Deferred / 4 Still Open / 0
  Superseded / 0 Rejected; remainders routed (Batch N preconditions,
  ADR-RX stream, retirement rulings)
- F-6 `docs/design/cognition/m5s4f-close-out-report.md` — CC-F-1..8 all
  MET; **certification recommendation: CERTIFY — WITH DEFERRED ITEMS**;
  Batch-M closure assessment: **Batch M deserves closure**; Batch-N entry
  preconditions listed (6)

### §38.6 Evidence inventory

- Script: `tests/results/HITL-3/Batch-M/m5s4f-natural-completion.py`
  (census / preflight / dark / corpus / replay / analyse — all PASS)
- Transcripts: `m5s4f-natural-completion.{census,preflight,dark,corpus,replay,analyse}.txt`
- Artefacts: `tests/results/HITL-3/Batch-M/materialisations-f/`
  (model-a, model-b ledgers + outputs; 15 analysis artefacts)
- Accepted artefacts untouched: `materialisations-d6/`, `-e/`,
  `-M-5-4-B/` read-only throughout.

### §38.7 Status and pause

- M.5.4.F workstreams F-1..F-6: **COMPLETE — REVIEW PENDING**.
- Certification authority remains with the tech lead; F recommends
  **CERTIFY — WITH DEFERRED ITEMS**.
- **MANDATORY PAUSE in force:** do not commence Batch N; do not commence
  ADR-RX-01; do not begin cluster cognition work; do not implement the
  handoff contract; await tech-lead review of §38 and the F reports.

---

## §39 — Batch M Closure and Certification (tech-lead ruling)

**Date:** 2026-10-06
**Authority:** fig (figurativelycthulhu, tech lead)
**Type:** Programme-level acceptance and certification ruling (recorded as received)

**Ruling:**

- Batch M is now **COMPLETE and CLOSED**.
- Single-Persona Cognition Runtime: **CERTIFIED — WITH DEFERRED ITEMS**.

**Recorded interpretation:**

- The M.5.4.F close-out is accepted; the close-out report's certification
  recommendation (CERTIFY — WITH DEFERRED ITEMS) is ratified by the tech
  lead. This entry supersedes §38.7's REVIEW PENDING status.
- All Batch M tranche records (M.1–M.5.4.F) stand closed on the accepted
  evidence. The mandatory pause of §38.7 is resolved by this ruling.
- The deferred items of certification remain **deferred** and are NOT
  authorised by this ruling: structured-consumption adoption;
  handoff-contract implementation; production transport wiring; production
  governance-ingress writer; reactive architecture (ADR-RX stream);
  cluster/arbiter/consensus activation; stub/renderer/client-family
  retirement and consolidation decisions.

**Effect:**

- Batch M closure is effective. Batch N entry preconditions (close-out
  report §5) await separate tech-lead authorisation — none is granted by
  this entry.
- No new implementation, validation, provider-execution or architecture
  work is authorised by this ruling.
- Standing pauses remain in force: no Batch N, no ADR-RX-01
  implementation, no cluster cognition work, no handoff-contract
  implementation — each awaits explicit authority.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration
