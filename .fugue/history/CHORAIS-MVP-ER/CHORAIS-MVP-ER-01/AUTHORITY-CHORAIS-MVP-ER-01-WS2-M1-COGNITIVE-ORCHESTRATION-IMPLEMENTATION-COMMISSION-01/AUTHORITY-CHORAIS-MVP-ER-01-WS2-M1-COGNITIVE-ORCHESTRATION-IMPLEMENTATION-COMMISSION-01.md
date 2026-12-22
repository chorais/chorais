# AUTHORITY COMMISSION — WS-2 COGNITIVE ORCHESTRATION REALISATION, W2-M1

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01`
**Authority:** `figurativelycthulhu`
**Executor:** Zed (FM-M7 Fugue-Fast)
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2`
**Disposition:** **AUTHORISE W2-M1 ONLY / IMPLEMENTATION-GATED / STOP AT MILESTONE RETURN**

## 1. Authority determinations and entry

**WS-LE closure acceptance:** Gate A `2fa5c70b`, Gate B `26d67d1f`; WS-LE **CLOSED / GREEN WITH CARRIED QUALIFICATIONS**. All C-1..C-9 successor concerns remain carried, not remediated by closure.

**D-REG-1 ADJUDICATED:** WS-2's governing remit is **Cognitive Orchestration Realisation**, as originally defined in MVP assessment §D3 and rebased in WS2-D1..D7 (assessment commit `ebbde6d9`). The later phrase **Plugin and Tool Execution Realisation** and WS3-C "tool execution failures → WS-2" are retired **as WS-2 ownership claims**; preserve historical instruments and record this as a dated Authority supersession. Tool/plugin implementation remains with separately governed RC-I11-1, RC-P4-1, RC-WS5A-TOOL-BINDING-01, RC-WS3C-3 and ECOS-J successor decisions. This does not activate those destinations.

**W2-M1 released:** Cognition preservation on the managed execution path and actual managed cluster-stage executability only (WS2-D4 INC-1/INC-2; WS2-D5 W2-M1). W2-M2 fan-out, W2-M3 strategy metadata, W2-M4 final integration, and INC-5 communication remain **NOT RELEASED**. This commission does not close WS-2 or the MVP programme.

Before edits, verify current HEAD, WS-LE closure recording, D-REG-1 scope, WS2-D1..D7 evidence, x140 frozen API list, protected-surface membership, baseline test populations, and pre-existing scratch. If any binding precondition materially conflicts, STOP and return rather than guessing.

## 2. W2-M1 implementation scope

**M1-A — Preserve declared cognition and configuration** through existing managed-path reconstruction without inventing values:
- `chorais/runtime/cluster_executor.py` Registry-routed persona reconstruction (assessment line 159).
- `chorais/runtime/assembly_executor.py` persona-node and cluster-node reconstruction (assessment lines 463 and 486). Distinguish NodeIR's absent cognition field from declared cognition of the referenced entity; do not fabricate node cognition.
- `chorais/runtime/scena_executor.py` persona and cluster stage dispatch (assessment lines 776–796), which currently reconstructs cognition/config as empty from bare target references.

Resolve actual declarations through the **existing authorised Registry/IR/context sources** and preserve provenance, selected identity, version, cognition/config and established collision precedence. `merge_cognition_and_config` semantics, including config overriding cognition on collisions where already defined, remain binding. Do not silently substitute synthetic cognition or hard-coded identity for a declared entity.

**M1-B — Real managed cluster-stage behaviour.** The managed Scena cluster route must resolve declared members through the existing execution contracts and execute them, **or** fail with a precise, canonical, documented typed unsupported/unresolvable-target disposition when the host lacks the required declaration/bindings. The reproduced `ClusterRoutingError: Cluster routing resolved zero personas` for a bare synthetic ClusterIR must not be disguised as successful execution. No fake executor may stand in for the real route in the new integration acceptance test.

**M1-C — Preserve existing engines and contracts.** Reuse current Registry, PersonaIR/ClusterIR, ClusterExecutor, AssemblyExecutor, ScenaExecutor and canonical error facilities. No new resolver, scheduler, evaluator, engine or runtime module. Do not alter the accepted canonical Chord authored-identity carriage, WS6-C/D agreement/decision semantics, or WS-4 ParallelCoordinator. Do not introduce new consensus, weights, parallel fan-out or CLE communication syntax.

## 3. Exclusions

- **No** plugin/tool/provider identity or execution remediation; no RC-WS5A tool-binding change, post-WS-3 triage, ECOS-J opening or foreign adapter implementation.
- **No** W2-M2 bounded parallelisation, W2-M3 arbitration metadata or W2-M4 full integration milestone release.
- **No** new Chord grammar, callbacks/events/signals/hooks, NATOS schema, blueprint, mutable state or checkpoint/restart.
- **No** unapproved certified-surface or pin edits. If the minimal change necessarily touches a protected file, stop for explicit surface-authority review **before** changing it; low expected risk is not permission.
- Preserve WS-7 canonical error identity, attribution, accepted-output journal and zero-call replay; WS6-C/D arbitration vs consensus; existing governance refusal precedence; Pause #12 and all thirteen pauses; XM8 digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 / LOCKED; parser pins `8602cb31`, `ab94d675`, `f1bf628f`, reserved-word pin 118; M7 and FCQR states.
- CLE `CHORD-LANGUAGE-EXTENSIONS` remains **OPEN / DESIGNED / RATIFIED / NOT STARTED**. WS-2 does not activate CLE.

## 4. Implementation sequence and milestone pauses

**W2-M1.0 — Entry baseline and design:** Inspect current source and records; trace actual declaration sources, payload schemas and ownership; specify smallest additive carriage changes and dark-failure behaviour. Return a short entry/impact note before product edits if source assumptions differ from assessment.

**W2-M1.1 — Cognition carriage:** Implement minimal changes in the existing managed-path files; preserve identity/config precedence; add focused unit tests for each of the four identified loss points, including missing/ambiguous references.

**W2-M1.2 — Real cluster-stage execution:** Add real managed-path Scena integration fixtures, including one successful declared cluster with actual members and one dark missing/unresolvable cluster; no injected fake executor. Validate typed failures, provenance and governance.

**W2-M1.3 — Regression and preservation:** Execute targeted managed-path, canonical Chord, Registry, WS-7, WS6-C/D and x140 API-surface tests; use FM-M9 golden/dark/integration methodology. A full-unit sweep is required at the final milestone gate if the governing regression policy or touched surfaces require it; otherwise document an evidenced targeted-sweep decision and any separately required full regression. Attribute every failure and skip. Never repin or weaken tests to obtain GREEN.

Each substage is subject to a checkpoint; Zed may complete the bounded M1 work under this commission, but must STOP on a material protected-surface, governance, semantic or regression conflict. No progression to W2-M2 without separate Authority release.

## 5. Acceptance criteria

**AC-01** All four managed-path cognition/config loss points addressed with source-grounded carriage and no fabricated values.
**AC-02** Registry, assembly and Scena routes preserve declared identity/version/provenance and established config precedence.
**AC-03** Real managed Scena cluster-stage integration succeeds with declared members without fake executor injection.
**AC-04** Missing, ambiguous or unsupported targets fail explicitly and canonically, never as fabricated success.
**AC-05** Canonical Chord execution path, WS6-C/D and WS-7 semantics unchanged.
**AC-06** No second engine/evaluator/resolver/scheduler; no new runtime module or CLE grammar.
**AC-07** x140 and XM8/M7/parser/certified surfaces unchanged or explicit Authority STOP before protected modification.
**AC-08** Golden/dark/integration tests and regression evidence with all failures/skips attributed.
**AC-09** No plugin/tool execution scope creep or successor ownership change.
**AC-10** Exact baseline, diff, local commit(s), scratch preservation, no remote push and GREEN/AMBER/RED milestone return.

## 6. Deliverables

**W2-M1-D1:** Entry evidence, current-path/ownership map and impact ledger.
**W2-M1-D2:** Minimal implementation diff and cognition-carriage trace.
**W2-M1-D3:** Real-route golden/dark/integration fixture and execution evidence.
**W2-M1-D4:** Typed failure, provenance, governance and replay compatibility evidence.
**W2-M1-D5:** Regression, protected-surface and drift ledger.
**W2-M1-D6:** Milestone acceptance report, outstanding concerns and W2-M2 recommendation (NOT RELEASED).
**W2-M1-D7:** Fugue recording evidence, commits, file paths, no-push and scratch status.

## 7. Recording and STOP

Use governing Fugue agent skills and current MVP programme records, not a presumed CLI. Record D-REG-1 as a dated Authority remit determination; preserve the original WS3-C triage text and attach its supersession pointer. Open/record WS-2 under the correct MVP workstream history if the Fugue procedure requires a separate opening gate; **if opening cannot be performed under this issued implementation commission, STOP for Authority rather than fabricating an active state**. Stage exact paths only, local commits, no remote push; preserve all pre-existing untracked scratch.

**Final milestone return:** `W2-M1 GREEN / AMBER / RED`, with exact evidence and remaining concerns. **STOP at Authority review.** No W2-M2..M4, plugin/tool implementation, CLE activation or MVP closure is authorised.

**Signed:** `figurativelycthulhu`
