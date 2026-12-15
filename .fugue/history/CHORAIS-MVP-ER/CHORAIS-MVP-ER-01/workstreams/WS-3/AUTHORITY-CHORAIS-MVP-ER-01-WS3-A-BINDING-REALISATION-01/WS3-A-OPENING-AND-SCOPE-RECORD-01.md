# WS3-A-OPENING-AND-SCOPE-RECORD-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-3A, Binding and Reference Resolution
**Authority:** figurativelycthulhu
**Executor:** Zed
**Deliverable:** D1 — Opening Baseline and Authority Scope Record (mandatory opening gate, commission §3)
**Classification:** Read-only verification and scope declaration; no behavioural implementation performed
**Date:** 2026-12-14

**Status: GATE WS3-A0 SATISFIED. All ten §3 opening items verified. Pre-issue governance safeguard VERIFIED — PASSED, no stop condition triggered. Behavioural implementation NOT begun pending formal issue.**

---

## 0. Scope of This Record

This record discharges the mandatory opening gate at commission §3, which prohibits any production-code modification until the opening record establishes that all proposed changes remain within the issued authority. Every verification below was executed read-only in this session against the current repository state. Verified facts, interpretation and status are distinguished throughout per commission §13 D1 requirements.

**Issue-status interpretation (recorded explicitly, decision reserved to the Authority):** the commission is headed *DRAFT FOR AUTHORITY ISSUE* with implementation authority *"Effective upon formal issue, subject to opening gates"*. The attached pre-issue governance safeguard has been verified as satisfied (§11). The Executor interprets the current state as: **opening gate complete, behavioural implementation authorised in principle by the commission's scope, but formal issue remains the Authority's act.** No pinned-surface modification has occurred or will occur before formal issue is confirmed (or the Authority directs that the transmittal itself constitutes issue). This is a discipline boundary, not a scope finding.

---

## 1. §3.1 — Repository HEAD and Working-Tree State

**Verified facts (fresh in this session):**

- HEAD of `main`: **`53a34c38`** — *"evidence(WS3A): MVP-GOV1-01 adjudicated (APPROVE WITH CONDITIONS, GC1–GC8, GOV1-01..10) and recorded verbatim; GOV-1→MVP-GOV1-01 identifier mapping recorded; WS3-A Stage-1 commission ISSUED (C8A-01..10 + SP-A1..A4 + GOV1-01..10); decision register and draft supersession notes additive; design state updated; no push"*.
- Working tree: **clean of modifications to tracked files**. Untracked entries are exactly two:
  1. `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.md` — the commission recorded verbatim (this session; will be committed with this opening record).
  2. `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/ER-01-RC-FCP-01-AGGREGATE-STRATEGY-ALL.md` — the previously adjudicated stray file, **deliberately left untracked** per standing instruction; never committed.

**Interpretation:** the repository is at the expected pre-implementation baseline. No prior session's implementation work is present. Nothing in the tree requires resolution before the gate.

---

## 2. §3.2 — Accepted WS-3 Design Baseline

**Verified facts:**

| Instrument | Commit | Content |
|---|---|---|
| WS-3 design package D1–D14 + consolidated digest | `9932b613` | Complete design evidence, accepted with conditions |
| Ratification disposition (AD-1..AD-17) | `de8b85b0` | Option C hybrid, phased realisation ratified; five qualified roots; loud resolution; recorded with §16 precondition record `WS3A-COMMISSIONING-PRECONDITIONS-RECORD-01.md` (all ten preconditions satisfied) |
| MVP-GOV1-01 adjudication + GOV-1→MVP-GOV1-01 mapping + first Stage-1 commission | `53a34c38` | GOV-1 resolution-locus determination APPROVE WITH CONDITIONS (GC1–GC8, GOV1-01..10) |
| Commission recorded verbatim | working tree (uncommitted) | `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.md`, full instrument + attached safeguard transcribed verbatim; relationship note recorded that the earlier `AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01.md` remains on record and the MVP-GOV1-01 determination carries forward |

**Interpretation:** the design baseline accepted by the Authority at ratification §2 is intact and unmodified (ratification §18 — no D1–D14 alteration). This commission's AD-1/AD-2 implementations are compatible with that baseline (confirmed by the safeguard analysis, §11).

---

## 3. §3.3 — Interim XM8 Drift Ledger Reconciliation

**Verified facts (recomputed fresh in this session):**

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json`, digest **`c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`** — unchanged from the ratification-baseline value. The manifest has NOT been modified.
- Membership: **397** entries (`files` key), unchanged.
- All nine ledger rows in `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` recomputed by SHA-256 and matched exactly:

| # | Path | Current digest (16-char prefix) | Ledger match |
|---|---|---|---|
| 1 | `chorais/runtime/runtime_loop.py` | `0b4dacd9c5dfb838` | ✓ |
| 2 | `chord/ir/builder.py` | `2bf83b4210f45335` | ✓ |
| 3 | `chord/parser/ast.py` | `5dab9f084915dd1e` | ✓ |
| 4 | `chord/parser/generated/ChordParser.py` | `9d5ba6c27bd777b5` | ✓ |
| 5 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `9f26bc989de675b1` | ✓ |
| 6 | `tests/golden/errors/ir_error.chord` | `89c15117bd5e87b4` | ✓ |
| 7 | `tests/golden/errors/ir_error.json` | `d87032f0e0d00c69` | ✓ |
| 8 | `tests/golden/errors/validation_error.chord` | `583ab00952dbcdc3` | ✓ |
| 9 | `tests/golden/errors/validation_error.json` | `1fb006164381ff98` | ✓ |

- XM8 lockdown run (fresh, read-only): **9 failed / 3 passed / 394 subtests passed**. Failing paths extracted via the `SUBFAILED(path='…')` marker format and reconciled **one-to-one** against ledger rows 1–9. **Zero unexplained drift.**

**Interpretation:** the interim ledger is current and exact. The deferral posture (WS-3 transition disposition §5–§6; ratification §14) is correctly represented: a known mismatch is not a waiver; every failure is attributed. The manifest and ledger must remain unchanged until the consolidated post-WS-3 re-freeze act.

---

## 4. §3.4 — Binding Producer and Consumer Interfaces (Inspection)

**Verified facts (fresh citation-verified in this session):**

**Producer channel — `chord/bootstrap/assembly_lowering.py`:**

- `:208` — `"input_bindings": {}` — the canonical stage `config` declares an `input_bindings` key, always empty. The producer channel is effectively **empty**: no Chord-authored value currently populates it. This matches the design assessment finding (an existing binding consumer with an empty producer channel). Preferred implementation surface per commission §4.1: populate this existing structure; no second binding representation.

**Consumer loci — `chorais/runtime/stage_executor.py`:**

- `:271–283` — prompt stage: `bindings = self._resolve_bindings(...)`; `binding_error = self._extract_binding_error(bindings)`; `state.stage_locals["inputs"] = bindings`; `rendered_prompt = self._render_prompt(template, bindings)`.
- `:426–441` — tool stage: `raw_bindings = config.get("input_bindings", {})`; `tool_bindings = raw_bindings.get(tool_id, raw_bindings) if isinstance(raw_bindings, Mapping) else {}`; resolved bindings override authored args per the recorded precedence comment; binding error produces a tool-stage error.
- `:662–678` — parallel tool rows: same per-target pattern (`raw_bindings.get(target, raw_bindings)`).
- `:995–1038` — additional resolution loci (outputs/fallback paths) using the same `_resolve_bindings`/`_extract_binding_error` pair.

**Resolver internals:**

- `_resolve_bindings` `:1059`; `_resolve_binding` `:1081–1114` — unknown source returns the binding **verbatim** (the silent-carriage behaviour AD-2 supersedes for this pathway).
- `_lookup_path` `:1897–1906`; `_extract_binding_error` `:1908–1919` — `__binding_error__` marker convention (`CanonicalError`).
- `_effective_governance_metadata` `:1718` — the adjudicated MVP-GOV1-01 enforcement locus (consumption of existing governance metadata).

**Hosted-input channel (verified during §16 precondition work, cited for scope):** `chord/bootstrap/run_chord.py` `_to_persona_runtime_context` (`:473–518`) → `initial_payload` with canonical-schema governance (`:138–148`) → resolver consumption (`stage_executor.py:1096–1097`).

**Interpretation:** the architecture is as the design found — one existing resolver, multiple consumers, an empty producer, and a governance-metadata locus at `_effective_governance_metadata`. WS3-A wires the producer and tightens loudness at the resolver and the two serialisation surfaces; it does not introduce a competing mechanism. This satisfies §3.4.

---

## 5. §3.5 — Proposed Implementation Files

**Verified facts — all proposed files, with classification rationale (classification in §6):**

| File | Role in WS3-A |
|---|---|
| `chord/bootstrap/assembly_lowering.py` | Populate `input_bindings` from Chord-authored bindings (producer activation) |
| `chorais/runtime/stage_executor.py` | Resolver loudness (unknown source / missing value diagnostics), provenance recording, governance consumption, reserved-key filtering at author-facing surfaces |
| `chorais/scena/ast.py` | Silent-serialisation surface 1 (AD-2): distinguish references from literals |
| `chorais/runtime/hydration.py` | Silent-serialisation surface 2 (AD-2): consistent treatment |
| `chorais/runtime/runtime_classes.py` | Binding-environment/provenance carriage structures (existing classes; additive fields where required) |
| `chorais/runtime/runtime_loop.py` | Extension of interim ledger row 1 only where binding-environment threading requires it |
| `chorais/runtime/context_builder.py` | Context construction carrying the binding environment to consumers |
| New test modules + new `.chord` fixtures | C8A-01..10, SP-A1..A4, GOV1-01..10, authoring examples (§9) — additive only |

**Interpretation:** no proposed file lies outside the commission's Permitted list (§5). Every behavioural change lands on an enumerated surface; tests and fixtures are additive.

---

## 6. §3.6 — File Classification: Pinned / Unpinned / Excluded

| Classification | Files | Preservation treatment |
|---|---|---|
| **Pinned** (XM8 manifest surfaces or ledger-attributed drift rows) | `chorais/runtime/stage_executor.py` (pending: new interim ledger row on first modification); `chorais/scena/ast.py` (pending: new interim row — manifest-frozen via `chord/parser/ast.py` lineage? No: `chorais/scena/ast.py` is itself a protected surface per D12 §3); `chorais/runtime/runtime_classes.py` (pending: new interim row); `chorais/runtime/runtime_loop.py` (extends existing ledger row 1 `0b4dacd9…`); `chorais/runtime/context_builder.py` (pending: new interim row) | New interim-ledger rows (original digest, current digest, authorising commission = this instrument, exact modification, acceptance tests, resulting digest) recorded at first modification; manifest untouched |
| **Unpinned** | `chorais/runtime/hydration.py`; `chord/bootstrap/assembly_lowering.py`; new test modules; new `.chord` fixtures; authoring-guidance documentation | Standard regression coverage; ledger rows not required unless later pinned |
| **Excluded** (never touched in WS3-A) | Grammar/EBNF, `chord/parser/ast.py`, `chord/parser/generated/ChordParser.py`, `ChordVisitor.py`, `ChordLexer.py`, AST/EffectiveIR schemas; `chorais/runtime/parallel_coordinator.py` (new coordinator behaviour is an explicit Exclusion); `distributions/chorais-probe/**` (System Probe modifications excluded); XM8 manifest; WS-4 join/coordination semantics; memory backends; persona/cluster execution surfaces | Untouched; lockdown rows 2–4 must remain at their ledger digests unless a later authorised act changes them |

**Interpretation:** the classification honours commission §5 (Excluded list), ratification §17, and D12 §3/§4. Note the manifest-frozen parser surfaces (`chord/parser/ast.py`, `ChordParser.py`) are ledger rows 2–4; they are excluded from WS3-A and their digests are expected to remain exactly as recorded — any deviation is an unexplained-drift stop condition.

---

## 7. §3.7 — System Probe Distribution Verification

**Verified facts:**

- Distribution present and intact: `distributions/chorais-probe/src/chorais_probe/`.
- `operations.py:42` — `OPERATIONS = ("system_name", "greet", "read_fixture", "delayed_echo")` — exactly the four existing operations; **no extension present or authorised**.
- Fail-closed adapter confirmed (`adapter.py:95–120`: non-empty operation string validated against `OPERATIONS`; unknown operations refused).
- `plugin_manifest.yaml` and `data/probe_fixture.txt` present.

**Interpretation:** the primary conformance instrument is intact and will be consumed unmodified. SP-A1..A4 operate through the existing plugin; the commission's Exclusion on plugin modification is respected. SP-X2 remains reserved to a separate bounded commission (AD-10) and is not required for WS3-A.

---

## 8. §3.8 — Chord Sanity Baseline

**Verified facts (fresh in this session):**

- `scripts/chord-sanity tests` executed twice (fresh): **"All files passed sanity checks!"** on both invocations.
- Grep count of pass markers: 108 `✓` lines = **106 fixtures + 2 summary lines**, matching the accepted baseline of **106/106**.

**Interpretation:** the sanity corpus is at the accepted baseline. WS3-A must preserve 106/106 plus any additively added fixtures (new fixtures are additive; they must pass sanity, and the accepted-baseline count grows only by recorded additive fixtures).

---

## 9. §3.9 — Regression Baseline

**Verified facts:**

- **Targeted suites (fresh this session):** `pytest tests/unit/test_c7a_named_aggregate.py tests/unit/test_aggregate_strategy.py tests/unit/test_ws1_probe_adapter.py tests/unit/test_ws4_probe_conformance.py -q` → **116 passed, 17 subtests** (C-7a, aggregate-strategy, WS-1 probe conformance, WS-4 probe conformance families).
- **Full unit suite:** **NOT re-run** (standing instruction from the Authority; previously recorded accepted baseline from the WS-3 transition session): **10,262 passed / 12 skipped / 0 failed**. Recorded with provenance — accepted transition-session evidence, not fresh measurement. This baseline is the ratification §13/§16 regression reference.

**Interpretation:** the targeted conformance families relevant to WS3-A's invariants (C-7a loud refusals, aggregate strategy, WS-1 invocation fidelity, WS-4 concurrency conformance) are green at the opening point. The full-suite baseline stands by record.

---

## 10. §3.10 — Standing Pauses Confirmation

**Verified facts:** all thirteen standing pauses reviewed (unchanged from the §16 precondition review at `de8b85b0`): **none prohibits** the WS3-A work as scoped. Specifically: the language-evolution pause is untouched (no grammar/parser change proposed); the WS-4 closure pause is untouched (no coordinator modification); the XM8 manifest pause is untouched (manifest unmodified; interim ledger governs drift); the System Probe pause is untouched (plugin unmodified). The remote-push prohibition stands.

**Interpretation:** no standing-pause conflict. This satisfies §3.10.

---

## 11. Pre-Issue Governance Safeguard Verification

The Authority's attached safeguard directed: *verify that the AD-1/AD-2 determinations in this commission are compatible with the existing governance and certified-surface restrictions before behavioural changes begin; if MVP-GOV1-01 requires new enforcement rather than consumption of existing governance, stop for a narrow Authority decision rather than silently treating it as implemented.*

**Verification result: PASSED — no stop required.** Evidence:

1. **MVP-GOV1-01 is implementable as consumption of existing governance.** The adjudicated determination (recorded at `53a34c38`) approves the existing resolution locus as host of binding-source eligibility enforcement, consuming `_effective_governance_metadata` (`stage_executor.py:1718`), subject to GC1–GC8. The binding-source eligibility check requires **no new enforcement authority** — it evaluates existing governance metadata at the existing locus before returning a resolved value, per GC5 (prohibited references fail before the dependent operation executes) and GC6 (refusal evidence identifies source root, path, consuming stage, governing decision).
2. **AD-1 compatibility.** The five qualified roots (`inputs.`/`stages.`/`joins.`/`memory.`/`error.`) map onto the resolver's existing source vocabulary; they are logical author-facing namespaces over existing runtime structures, not new runtime-state objects. `joins.` and `memory.` are vocabulary-only in WS3-A (populated at WS3-B/WS3-D). PF-MEM-002 and the "scopes, not namespaces" execution-memory determination are untouched.
3. **AD-2 compatibility.** The loudness correction is confined to the two identified serialisation surfaces (`chorais/scena/ast.py`, `chorais/runtime/hydration.py`) plus resolver loudness for the WS3-A reference-resolution pathway — all within the commission's permitted surfaces and the interim-ledger authority. The WS-1 silent-carriage disposition is superseded only for this narrowly scoped pathway (ratification §4.3), which the safeguard-compatible EBC-1A re-disposition already records.
4. **Certified-surface restrictions.** The governance loci that remain authoritative (memory-operation preflight `:1244–1270`; tool-invocation governance `:164–170`) are preserved unmodified in behaviour; WS3-A wires around them, never through them (GC2–GC4). Reserved runtime keys (GC7) are addressed by §4.4 B-G-1 protection, and missing governance context fails closed (GC8).

**Conclusion:** MVP-GOV1-01 does **not** require new enforcement; the stop condition does not fire. The safeguard is discharged with this record.

---

## 12. Gate Determination

**GATE WS3-A0 — SATISFIED.**

All ten §3 items are verified:

| § | Item | Status |
|---|---|---|
| 3.1 | HEAD and working-tree state verified | ✓ §1 |
| 3.2 | Accepted design baseline confirmed | ✓ §2 |
| 3.3 | Interim XM8 ledger reconciled (9/9 exact; zero unexplained) | ✓ §3 |
| 3.4 | Binding producer/consumer interfaces inspected | ✓ §4 |
| 3.5 | All proposed implementation files identified | ✓ §5 |
| 3.6 | Files classified pinned/unpinned/excluded | ✓ §6 |
| 3.7 | System Probe distribution verified (4 operations, unmodified) | ✓ §7 |
| 3.8 | Chord sanity baseline run (106/106, twice) | ✓ §8 |
| 3.9 | Regression baseline recorded (targeted fresh 116; full-unit accepted 10,262/12) | ✓ §9 |
| 3.10 | Standing pauses confirmed non-prohibitive | ✓ §10 |

Pre-issue safeguard: **PASSED** (§11). Opening deliverable `WS3-A-OPENING-AND-SCOPE-RECORD-01.md` produced.

**Implementation posture:** NO behavioural implementation has begun. The Executor awaits formal-issue confirmation (or the Authority's direction that the transmittal constitutes issue) before the first pinned-surface modification. On issue, the first pinned-surface edit SHALL be preceded by interim-ledger row creation and followed by the §10 gate suite (sanity, WS3-A conformance, WS-1, WS-4, aggregate-strategy, full unit, XM8 lockdown with exact path-and-digest reconciliation).

---

## 13. Authority Decision Inputs

1. **Formal issue.** Confirm formal issue of AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01 (or direct that the transmitted instrument constitutes issue), authorising behavioural implementation against the scope table in §5/§6 of this record.
2. **Baseline acceptance.** The Authority may accept this opening record as the D1 baseline for all subsequent WS3-A gates and deliverables.
3. No other decisions are requested. No stop condition has fired. WS3-B/C/D remain uncommissioned; WS-5 remains unopened; the six-entry re-freeze remains suspended; the consolidated re-freeze remains deferred until WS-3 completion (separate Authority act).

---

*End of WS3-A-OPENING-AND-SCOPE-RECORD-01.md*
