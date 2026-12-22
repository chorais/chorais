# CHORD-PROGRAMME-AND-RC-ROADMAP-01

Commission: AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01 (D5)
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Classification: Phase-gated roadmap for Authority ratification — **NOT RATIFIED, NOT IMPLEMENTED**
Baseline: HEAD `38945003`
Date: 2026-12-22

**Status preamble.** This roadmap sequences *proposals*, nothing more. No phase is authorised by this document; each phase requires a separate commission with its own gates. The roadmap separates three explicitly distinct work classes (commission §5): **RC design work** (contracts, schemas, ratification drafting), **RC candidate code work** (the minimal Python-first computational slice), and **post-RC distributed runtime work** (everything needing infrastructure that does not exist today). The RC slice is the computational core **only** — no durability substrate, no communication primitives, no distributed semantics are RC deliverables (commission §5: "Do not imply all candidate features are RC deliverables").

Roadmap shape per the assessment report's D8 (Phase 0-5) and the transcript's sequencing intent (core first, distributed substrate beneath, "start local → agentic → distributed without a different language", L2818-2834).

---

## Phase 0 — Consolidation (design work; no product change)

**Objective:** clear the known debt that every later phase stands on.

| Item | Content | Dependency status |
|---|---|---|
| P0-1 | **NATOS v1/v2 consolidation** — deduplicate the duplicated serialiser logic (`hardening.py` / `determinism_hardening.py`), draft the formalised envelope schema covering both v1 (`natos_envelope.py:192`, "1.0.0") and v2 (`natos_envelope_v2.py`, "2.0", 9-type enum); resolve the one-way v2→v1-only converter situation (`envelope_converters.py` imports only `natos_envelope` — **no bridge**) | Prerequisite for AD-09 and Phase 3 |
| P0-2 | **Blueprint regeneration** (R-32 P2; 58/58 ecosystem blueprints unparseable, zero evolved-language adoption in 220 non-fixture files) — **requires separate Authority**; restores an honest ecosystem baseline before new language content lands | R-32 ratification |
| P0-3 | **BLOCK-SCOPE P1 sequencing decision** — the goto/implicit-next sequencing-default successor decision from R-32 (P1) | R-32 ratification |
| P0-4 | **WS-LE closure** — LE-M5 evidence acceptance, the mandatory pre-closure preservation commission, Authority closure decision (D7 crosswalk) | Reserved to Authority |

**Prerequisites:** none. **Blast radius:** records/contracts only. **Test obligations:** none new. **Rollback:** n/a (no product change). **Acceptance evidence:** consolidated schema drafts, closure records. **Decision gate:** Authority ratifies Phase 0 items individually.

---

## Phase 1 — Python-first minimal computational slice (THE RC entry candidate)

**Objective:** the smallest credible increment that makes Chord computationally useful while proving the whole pipeline discipline end-to-end. This is the recommended **first RC implementation commission** (see §7).

### In scope

| Capability | Notes | Evidence basis |
|---|---|---|
| Arithmetic operators on numeric literals/values | Today absent (`Chord.g4:1045`, `ast.py:2481`); the most basic gap | Assessment D4; transcript computational-core table L2730-2746 |
| String operations | Minimal, deterministic set | Same |
| Expression-position collection constructors | Arrays/maps usable *inside expressions*; no mutation (arrays/maps were classified PARTIAL in the gap matrix) | Assessment D2/D4 |
| Functions with declared effects | The transcript's "Functions compute. Scenas orchestrate." (L2460-2490); effect-annotated signatures (L3043-3129); six-class taxonomy mapped per D3 §4 | Transcript §8 |
| Modules: import/export, multi-file resolution | Module identity per D3 §3; imports remain distinct from persona-composition (`ast.py:1309`) | Transcript §8 |
| Multiple named returns + typed errors | Separate `throws` channel; WS-7 mapping mandatory (D3 §8); exhaustive handling | Transcript §10; WS-7 |
| Structs / interfaces (immutable records) | No classes, no inheritance (transcript L2741; assessment AD-02 posture) | Both sources |
| Declaration-before-execution | Static symbol resolution: "every reference must resolve unambiguously to a declared symbol before execution" (transcript L3223-3245 — declaration-before-**execution**, not exact source ordering) | Transcript §9 |

### Explicitly NOT in Phase 1

`let mut`/versioned state; callbacks/events/signals/hooks; checkpoint/restart; mesh/fabric/distributed anything; NATOS changes beyond Phase 0 drafting; second backend; `try/catch/finally` (DX/RC successor, reserved per LE-M4).

### Blast radius (estimate)

- Grammar: expression rules + function/module/struct/interface productions; parser regeneration under the existing epoch/pin discipline (`reconcile_grammar.py` guards; three-source reconciliation as performed in LE-M1..M4).
- Reserved-word growth: bounded (arithmetic adds none; function/module/struct/interface/throws add a small fixed set) — graduation requires the established fixture/acceptance process.
- AST, FileIR/EffectiveIR node kinds, lowering, evaluator slice — **no second evaluator**; the existing single evaluator gains node kinds.
- Predicate carriage: ExpressionIR typed nodes emitted for the new expression space; `PredicateIR.expression` string field retained in the compatibility window (D3 §1.2 rule 4).
- Scale estimate: comparable to the cumulative LE-M1..M4 implementation surface (each milestone touched grammar→AST→IR→lowering→evaluator→tests through the full pipeline).

### Test obligations

FM-M9 discipline as executed in LE-M1..M4 and LE-M5: golden/dark/integration fixture populations per capability, fixture-corpus module in the canonical corpus, documentation-matrix mapping (EVIDENCE-PENDING until separately accepted), full-unit sweep once per milestone with every failure attributed (LE-M5 policy), XM8 drift attribution zero unexplained.

### Rollback

Grammar-epoch pins + pre-M1-style preservation anchor before first implementation commit; XM8 re-freeze only per the established graduation process (never silently).

### Acceptance evidence

Per-milestone acceptance instruments in the LE-M1..M4 pattern; entry gates verified not inferred.

### Decision gate

**Authority ratifies Phase 1 scope, sequencing (P0-2/P0-3 first), and the reserved-word graduation.** One open sequencing question for the Authority: whether arithmetic lands as one milestone with the rest of the core, or as a preliminary milestone of its own (D6 ND-8).

---

## Phase 2 — Contract freeze (design + acceptance; minimal code)

**Objective:** freeze the portability contracts before any second backend exists.

| Item | Content |
|---|---|
| F-1 | **Typed ExpressionIR** — replaces string predicate carriage as authoritative after a frozen-serialisation acceptance (D3 §1, §9); compatibility window closes by separate authority act |
| F-2 | **Canonical Scena serialisation + identity freeze** — conditions C-1/C-2 of D3 §2; byte-stable golden vectors |
| F-3 | **Capability manifests ratified** — programme + host manifest schemas (D3 §5-§6); three admission gates as separate, ordered, independent gates (D3 §7) |
| F-4 | **NATOS schema formalisation completed** (from P0-1) — precondition for AD-09 and the Go kernel |
| F-5 | **Conformance-vector methodology ratified** — golden/dark/serialisation/replay parity per backend (D3 §9.2) |

**Prerequisites:** Phase 1 accepted. **Blast radius:** serialisation layers + validator additions; manifest infrastructure new code (no certified-surface change without separate authority). **Test obligations:** byte-stability golden vectors; conformance-vector dry run against the Python reference backend. **Rollback:** versioned schemas; window-based cutover. **Decision gate:** this freeze is AD-06/AD-08/AD-09's enabling condition — nothing in Phase 3 starts without it.

---

## Phase 3 — Go kernel (first alternative backend)

**Objective:** prove the frozen contracts by consuming them. Go per AD-08 (preferred, gated, not immediate); Rust/.NET/WASM/native remain future candidates, not simultaneous deliverables.

- ANTLR Go target / canonical-IR-driven codegen per the assessment's architecture comparison (Option B over C; "avoid per-backend lowerers from AST" — transcript L2159-2165; "I would not assume the existing Chord IR is ready" L2196 — Phase 2 exists because of that sentence).
- Scope: computational core + execution of the frozen IR; **not** the Chorais platform (portable kernel, not a Chorais port — D1 identity).
- Conformance via the Phase 2 vectors; conformance failure is a Phase 3 blocker, never a silent approximation (transcript L3968-3986).
- **Prerequisites:** Phase 2 freeze; NATOS schema (F-4). **Decision gate:** separate commission; cross-runtime checkpoint migration explicitly NOT in scope (transcript L3892-3927).

---

## Phase 4 — Durability substrate + communication primitives

**Objective:** make invariants I-1..I-8 real; then, only after durable journal exists, introduce communication.

Sequence is strict:

1. **Durable journal (S-2 promotion)** — requires separate Authority + Pause #12 disposition. Until this lands, restart/resume cannot exist (D4 §1 gap column).
2. **Attempt evidence + reconciliation** (D4 §3, §5) — built with the substrate, not after.
3. **Then** `event`/`signal`/`hook` (and `callback` if ratified) — communication primitives land **after** durable execution, because emission/delivery/admission semantics (D4 §4) presuppose journalled admission. Introducing them before the substrate would create a second class of unreplayable behaviour.
4. **Checkpoint/resume** remains prohibited until a separate Pause #12 disposition explicitly authorises it — even in Phase 4.

**Prerequisites:** Phase 2; separate durability commission; GOV direction on hook admission and resumption (ND-4). **Decision gate:** Pause #12 disposition is a distinct Authority act, never bundled.

---

## Phase 5 — Distributed substrate (only if demonstrated)

**Objective:** real multi-node execution — which does not exist today (in-process Sutarti bridge `chorais/execution/sutarti_bridge.py`; in-memory transport `sutarti/engine/communication/transport.py:8-17`; unbuilt multi-node transport; no current v1/v2 bridge).

- Mesh-as-context + composable qualifiers per the transcript's hybrid Option C (L419-459); `dispatch`/`gather` strongest new candidates (L459); `reconcile` deferred by the transcript itself ("worth designing now, but not necessarily implementing", L415-417).
- Quorum discipline preserved: execution quorum never silently becomes governance/decision quorum (transcript L306-316, L340); replication variants stay separate (five types, L357-364); snapshot membership default (L529-535); local execution remains a valid mesh realisation (P5, L609-611).
- Capability abstraction across persona/cluster/function/programme/remote-runtime/foreign-adapter per D3/D6 layering (Registry discovers/selects; Sutarti transports/routes; NATOS carries envelopes; Chord IR defines semantics; Chorais/kernel executes; GOV authorises; Lattice independent — L4013-4043).
- Foreign adapters only under the three-trap cautions (transcript L1779-1811) and with disclosed weaker guarantees.

**Prerequisites:** Phases 2-4; demonstrated requirement (AD-10: runtime-first until explicit language requirements are demonstrated). **Decision gate:** separate programme-level commission.

---

## Work-class separation (commission requirement)

| Class | Phases | Character |
|---|---|---|
| **RC design work** | P0 contracts, F-1..F-5 drafting, GOV/DX successor scoping | Documents, schemas, ratification requests |
| **RC candidate code work** | Phase 1 (+ its supporting slice of F-1) | The minimal Python-first computational slice — the only implementation recommended for the first RC commission |
| **Post-RC distributed runtime work** | Phases 3-5 + durability substrate | Requires contracts frozen (P2), durable journal (P4), multi-node transport (P5) — none exist today |

---

## Dependency summary

```mermaid
graph TD
    P0[Phase 0 Consolidation<br/>NATOS dedup / blueprints R-32 / sequencing P1 / WS-LE closure] --> P1[Phase 1<br/>Python-first computational slice<br/>RC ENTRY]
    P1 --> P2[Phase 2 Contract freeze<br/>ExpressionIR / Scena serialisation+identity / manifests / NATOS schema]
    P2 --> P3[Phase 3 Go kernel]
    P2 --> P4[Phase 4 Durability substrate<br/>S-2 + attempt evidence + reconciliation<br/>THEN event/signal/hook]
    P3 --> P5[Phase 5 Distributed substrate<br/>mesh context + qualifiers, only if demonstrated]
    P4 --> P5
    P4 --> G12[Pause 12 disposition<br/>separate Authority act]
    G12 -.-> P4
```

Every arrow into a phase is also a decision gate requiring separate Authority ratification. No phase is released by this document.

**STOP at Authority review.**

---

End of D5.

CHORD-PROGRAMME-AND-RC-ROADMAP-01
