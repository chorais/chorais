# WS3-A D11: Residual Concerns and Successor Dependencies

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Executor: Zed · Date: 2026-12-14

## 1. Residual concerns (carried, not blocking WS3-A gates)

### RC-WS3A-1: Author-facing stage identity uses plan ids

`stages.` references resolve against `accumulated_outputs` keys of the form
`stage_<Name>` (e.g. `stages.stage_Name.system_name.output_text`). Internal-key
dialect mapping to a more author-friendly identity model is deferred per AD-1
R3/R5 ("internal runtime key formats SHALL be mapped to author-facing identities";
key preservation in provenance). Candidate for refinement in WS3-B, which builds the
result-binding contract on the same root.

### RC-WS3A-2: `binding_root_permissions` authoring syntax undefined

Governance propagation reads `binding_root_permissions` from the effective governance
mapping. There is **no ratified Chord syntax** yet for declaring it in a governance
block; it is currently supplied via the governance dictionary (tests use explicit
governance metadata). Defining the authored surface is a language-surface decision
that belongs with the Authority / a separate language instrument. Absent declaration,
ungoverned contexts remain default-open (GOV1-10).

### RC-WS3A-3: Optional-absence and escape syntax deferred

Per AD-3/AD-4: no optional-absence operator, no literal-marker escape. Missing
references are loud by default; C8A-07 pins this behaviour until the Authority
authorises otherwise.

### RC-WS3A-4: `{{...}}` marker scope

`{{...}}` is treated as a reference only on executor resolution surfaces (invocation
arguments, prompt-stage model prompts), not globally. If the Authority intends
global `{{...}}` semantics, that requires a separate determination (AD-2 scope).

### RC-WS3A-5: No new `.chord` corpus fixtures in WS3-A

Authoring examples are canonical Chord sources inside the SP-A test suite; the sanity
baseline remains 106/106. D9 discloses this; fixture additions are an optional
additive follow-up.

### RC-WS3A-6: `assembly_lowering.py` producer finding

The design package's "empty producer channel" finding was resolved by establishing
that v1 lowering already carries authored markers verbatim (D2 §1). No producer wiring
was implemented or needed. The unedited `assembly_lowering.py` remains recorded in the
ledger's unpinned planned table as "no change required" evidence.

## 2. Successor dependencies

| Successor | Dependency on WS3-A |
|---|---|
| **WS3-B (join-result binding)** | Reuses: five-root vocabulary, resolution locus, governance check, provenance events. Must operationalise the `joins.` root (currently vocabulary-only refusal) and define `stages.`↔`joins.` identity ergonomics (RC-WS3A-1). |
| **WS3-C (interpolators)** | Reuses the resolution locus; must remove the `filter_deferred` refusal and replace it with runtime filter evaluation (INT-01..08). |
| **WS3-D (memory)** | Must operationalise the `memory.` root through existing governed memory operations; MEM tests are independently gated (MEM-03 conditional on SP-X3). |
| **Consolidated XM8 re-freeze** | Rows 10–12 plus schema mirrors join the post-WS-3 preservation package with original attribution. |

## 3. C-8a status

C-8a acceptance evidence is complete (C8A-01..10 + SP-A1..A4 + GOV1 matrix).
**C-8a closure remains Authority-reserved** — the Executor makes no closure claim
(commission §14).
