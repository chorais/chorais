# WS6-C Design-Readiness Assessment Evidence — WS6C-DR-01

- Programme: CHORAIS-MVP-ER / Tranche CHORAIS-MVP-ER-01 / Workstream WS-6 / Phase WS6-C (design readiness only)
- Controlling instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS6CD-SCOPE-ALIGNMENT-ALIAS-BINDING-AND-WS6C-DESIGN-READINESS-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/`)
- Predecessor evidence: WS6C0-ARCHITECTURAL-ASSESSMENT-EVIDENCE-01.md including Addendum 01
- Repository HEAD at assessment: `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged)
- Cycle: one bounded read-only FM-M7 Fugue-Fast assessment cycle, 2026-12-17
- Behavioural implementation: NONE (DR-C15). No commits. No remote push. No `.fugue/work/` population.

---

## WS6C-DR-D01: Scope Amendment Reconciliation

The amendment governs where it modifies the two-phase ratification. Reconciliation of the C0 decision set (C0-D13) against this instrument:

| C0-D13 decision | Instrument determination | Status after amendment |
|---|---|---|
| D1 Arbiter conditional | §4.1: CI-10 NOT TRIGGERED, REMOVED from WS6-C, transferred to WS6-D design | RESOLVED |
| D2 O-R10 activation authority | §11: reserved for the implementation commission | RESERVED |
| D3 R-28 Option R | §11: preferred, design direction | DESIGN DIRECTION (reconfirmed §WS6C-DR-D06) |
| D4 Certified surfaces | §11: tiered approval required | RESERVED (schedule updated, D09) |
| D5 Pause #1 exception | §11: proposed | RESERVED |
| D6 Authored procedures carriage-key | §11: preferred, design direction | DESIGN DIRECTION |
| D7 WS-3 multiple-output binding | §7/§11: indexed, alias-aware; SUBJECT TO VERIFICATION | VERIFIED THIS CYCLE (D05) |
| D8 R-29/R-30 posture | §11: propagate-where-evidenced | DESIGN DIRECTION |

Deliverable allocation §10 reconciled: CI-01..CI-08, CI-11 RETAINED in WS6-C (CI-03/CI-08 non-privileged, no Chairman); CI-09 COMPLETE (WS6-C0); CI-10 TRANSFERRED to WS6-D (not authorised for implementation); CI-19 (authored alias identity) and CI-20 (alias-indexed multiple-output binding) ADDED to WS6-C; CI-12..CI-17 RETAINED in WS6-D; CI-18 outside current commitment. Acceptance population C-ALIAS01..C-ALIAS12 added (§9). No conflict between amendment and C0 evidence was found; the amendment narrows and extends, never contradicts.

## WS6C-DR-D02: Arbiter/Chairman Phase-Boundary Confirmation

WS6-C is confirmed Chairman-free and non-privileged (D-2/D-3). WS6-C SHALL NOT introduce: Chairman facet, default Chairman, implicit Arbiter, privileged cluster Arbiter, policy-triggered Arbiter invocation, Arbiter override/escalation, institutional decision authority, weighted institutional voting, blocking institutional veto, multi-round institutional deliberation, consensus-engine wiring. A persona named Arbiter acquires no runtime authority through identity. The WS6-C0 finding set (no Chairman facet; no cluster Arbiter mechanism; no fallback; arbiter-free default deliberate; Arbiter@1.0 ordinary persona; consensus engine unwired; arbiter rights carriage-only) is preserved as the binding boundary baseline. Layer 1 (arbiter-free first_non_empty) preserved in WS6-C; Layer 2 (authored capability surface) reconciliation allocated to WS6-D institutional design; no implicit reconciliation permitted.

## WS6C-DR-D03: Authored `as` Syntax and Identity Trace (ALIAS-A01..A10)

Full line-referenced trace at HEAD `6217047b…`. Headline: **member aliasing does not exist in the Chord language today.** The alias exists only as `uses`-block lookup sugar that is resolved to canonical form and discarded. Every finding below distinguishes implemented behaviour from inferred intent.

### ALIAS-A01 — `using ... as ...` grammar: IMPLEMENTED for uses blocks; NOT FOUND for cluster member entries

- `chord/grammar/Chord.g4` L830–832: `usesEntry : (PERSONA | CLUSTER) nameWithVersion AS IDENTIFIER ;` — mandatory alias in chorus/scena/assembly `uses` blocks (consumed by `chorusUsesField` L401–403, `scenaUsesField` L645–649, `assemblyUsesField` ~L819).
- `expansionUseEntry` L708–712: optional alias for expansion entries.
- `AS` token L1140: `AS : 'as'` (case-sensitive).
- Cluster member entries: `scenaStageItem` L519–524 → `scenaInvocationStmt` **L542–544**: `scenaInvocationStmt : (scenaTypeAnchor)? IDENTIFIER scenaInvocationArgs? ;` — **no `AS` alternative**. The adjacent `scenaAsBlock : AS scenaTypeAnchor scenaAsBody` (L526–528) is a type-scoping block, not an alias. `nodeDecl : NODE IDENTIFIER USING …` (L857–861) is a node reference.
- Gap: member alias is unrepresentable at grammar level. Smallest compatible design: add `(AS IDENTIFIER)?` to the member-invocation production and regenerate parser. Candidate surfaces: `chord/grammar/Chord.g4` (NOT XM8-pinned), `chord/parser/generated/ChordParser.py` + `ChordLexer.py` (PINNED `dbaaa60f…`/`cfc9c0c6…`).

### ALIAS-A02 — Aliases in cluster-member declarations: NOT FOUND

- Zero `as`-alias usages across `standard_library/clusters/**/*.chord` (stdlib clusters are `cluster > cognition` behavioural specs; membership is authored per-stage inside scena stage bodies).
- Grammar denies member aliasing (A01). Cluster fixtures author bare canonical names: `tests/fixtures/cluster/ws6b_cluster_live.chord` L98–99 (`persona Summariser(question: …)`).
- Uses-block aliases appear only in non-member positions: `tests/fixtures/scena/full.chord:65` (`persona Researcher@1.0 as researcher` in `uses`); `tests/testdata/assembly_full_test.chord` L14–19 (assembly `uses`).

### ALIAS-A03 — Alias identifier rules: IMPLEMENTED (lexical only)

- `Chord.g4` L1194–1197: `IDENTIFIER : [a-zA-Z] [a-zA-Z0-9_-]* ;` — alias must start with a letter; letters/digits/`_`/`-` allowed. No alias-specific semantic validation, no reservation list, no canonical-name cross-check (A05).

### ALIAS-A04 — Multiple instances of the same canonical persona: CONFLICTING EVIDENCE across surfaces

- Uses blocks: **permitted** — resolution keyed by alias (`chord/ir/effective_builder.py` `resolve_uses` L1386–1412); duplicate *alias* is the only rejection; `Reviewer@1.0.0 as RevA` + `Reviewer@1.0.0 as RevB` would validate.
- Chorus assemblies: **rejected** — `chord/ir/validator.py` `validate_chorus` L2723–2736 and L2755–2759: `seen_targets` keyed by `name@version` raises `chorus.assemblies.duplicate_name` even under distinct aliases.
- Cluster stage member rows: aliasing impossible (A01); two rows targeting the same persona ARE permitted and disambiguated at runtime by `target#index` keys (A10), not merged.
- Gap: three surfaces, three policies. The intended §8 contract (two aliased instances, one canonical definition, independent identities) is consistent only with the uses-block policy. Remediation: uniform multi-instance policy encoded in member-row validation once aliases exist. Candidate surfaces: `chord/ir/validator.py` (PINNED `d892b2cc…`), `chord/ir/effective_builder.py` (PINNED `30c55efe…`).

### ALIAS-A05 — Duplicate-alias and collision behaviour: IMPLEMENTED (duplicate alias) / NOT FOUND (alias↔canonical collision)

- `assembly.uses.duplicate_alias` — `chord/ir/validator.py` `_validate_assembly_uses_in_file` L575–583; pinned by `tests/unit/test_ir_validator.py::test_validate_file_use_duplicate_alias_raises` (L1480–1499).
- `scena.uses.duplicate_name` — `validate_scena` L2010–2016.
- `chorus.assemblies.duplicate_name` — `validate_chorus` L2755–2759; duplicate alias L2723–2736.
- `chord/ir/effective_builder.py` `resolve_uses` L1406–1410: `AliasResolutionError("Duplicate alias encountered during use resolution: '<alias>'")`; `UnknownNameVersionRefError` L1392–1400; `UnknownAliasReferenceError` (`resolve_node_using` L1427–1430; class L264–265).
- Alias equal to a canonical persona name: **no validation anywhere** — the alias namespace is disjoint from canonical names during uses resolution. No collision rule exists to reuse for member aliases.
- Gap: alias↔canonical collision rule must be authored (supports C-ALIAS07/C-ALIAS09). Candidate surface: `chord/ir/validator.py`.

### ALIAS-A06 — Alias through parsing: IMPLEMENTED for uses/assembly nodes; NOT FOUND for stage invocations

- `DependencyAST` `chord/parser/ast.py` L389–400: fields `dependency_type, name, version, alias`; `to_dict` emits `'as': self.alias`. Built by `_dependency_ast_from_uses_entry` L1259–1266 (`alias=ctx.IDENTIFIER().getText()`).
- `visitExpansionUseEntry` L1246–1254: optional alias.
- `AssemblyRef` L336–345 (`alias, name, version`; `to_dict` emits `'as'`); `visitChorusAssemblyEntry` L1703–1711 (`alias=ctx.IDENTIFIER().getText()`).
- **`InvocationAST` L675–689 has NO alias field** (`target, kind, arguments, source_order`). `visitScenaInvocationStmt` L1599–1618 (L1601: `target = ctx.IDENTIFIER().getText()`) — no `AS` handling.
- Gap: member alias dies at the parser boundary. Remediation: `alias: Optional[str]` on `InvocationAST`; parse `AS IDENTIFIER` in `visitScenaInvocationStmt`. Candidate surface: `chord/parser/ast.py` (PINNED `33b2fe43…`).

### ALIAS-A07 — Alias through effective IR: NOT FOUND on stage rows; IMPLEMENTED as droppable lookup sugar for uses

- `resolve_uses` L1386–1412 maps alias→`NameVersionRef`; duplicate alias raises (L1406–1410).
- `_build_resolution_context` L2062–2103 builds `alias_fields` (alias→effective fields).
- `_resolve_reference` L1632–1678: an `alias.field` reference **rewrites its head to canonical form** `f"{target.name}@{target.version}"` (L1674–1676) — the alias is consumed and discarded at resolution.
- `build_chorus_effective_ir` L2527–2531 keys `chorus_ir.assemblies` by alias.
- Stage invocations are name-only: `_copy_scena_stages` L3311–3430 copies `InvocationIR(kind, target, dsl_name, …)` verbatim — **`InvocationIR` has no alias field**.
- Carriage resolution `_ws5a_persona_carriage_arguments` L3432–3505 matches `inv.target` against authored personas **by canonical name only** (L3474–3478); zero matches → `PersonaCarriageError` (L3479–3483); the code states the contract explicitly at L3484–3492 ("stage invocation rows are name-only and must resolve to exactly one persona"). Carriage payload (L3495–3505) carries canonical `name`/`version` + cognition/config under `AUTHORED_PERSONA_ARGUMENT_KEY = "__authored_persona__"` (L149); cluster analogue `AUTHORED_CLUSTER_ARGUMENT_KEY = "__authored_cluster__"` (L157), `_ws6a_cluster_carriage_arguments` L3509+, `ClusterCarriageError` L160–170.
- Gap (the crux): even with an AST alias, the IR has nowhere to put it and carriage resolution would not use it. Remediation: alias field on `InvocationIR`, threaded through `_copy_scena_stages`; carriage resolves alias→canonical via the resolution context and carries the alias in the payload. Candidate surfaces: `chord/ir/builder.py` (`_build_stage_invocations` L1353–1416; PINNED `ec025cb0…`), `chord/ir/effective_builder.py` (PINNED `30c55efe…`), `chord/ir/validator.py` (PINNED `d892b2cc…`). `chord/ir/types.py` (PINNED `1bf01268…`) may be implicated by the `InvocationIR` field addition.

### ALIAS-A08 — Alias through assembly lowering: IMPLEMENTED as provenance-only for nodes; GAP for stages

- `chord/bootstrap/assembly_lowering.py` `_lower_node` L190–206: `persona_alias = str(node.using) if node.using else None`; provenance records **both** `"persona_alias"` and canonical `"persona"` — dual identity exists for assembly nodes. `_persona_name` L232–244 resolves alias via `assembly.uses`.
- Cluster/scena stage lowering has no alias to preserve: `lower_cluster_stages` (L522+) writes `member_targets` bare into `cluster_lowering` metadata.
- Remediation: extend node-style dual-identity provenance to member dispatch records once stage aliases exist. Candidate surface: `chord/bootstrap/assembly_lowering.py` (PINNED `26187b5d…`).

### ALIAS-A09 — Alias through canonical cluster dispatch: NOT FOUND — dispatch is canonical-name-only

- `chorais/runtime/stage_executor.py` `_execute_stage` L572–573 routes `"cluster"` → `_execute_cluster_stage` (L2357–2998). Member rows from `config["invocations"]` (L2401–2419); exactly-one cluster row enforced (L2443–2461, `runtime.stage.authored_cluster_invocation_ambiguous`); ≥1 persona row required (L2462–2477, `runtime.stage.authored_cluster_membership_missing`).
- Members dispatched by canonical identity carried in `__authored_persona__`; `selected.persona` read from carriage L2861–2886; missing → `runtime.stage.cluster_selected_member_identity_missing`.
- `chorais/runtime/persona_executor.py`: `_initialize_context` sets `metadata["persona"] = {"name": persona_ir.name, "version": persona_ir.version, "profile": …}` (L234–238) — canonical only. No alias concept exists in the persona executor (the L788–790 stage_executor comment about "literal alias is never passed as a provider identity" refers to provider aliases, not persona aliases).
- Remediation: propagate alias from the carriage payload into member dispatch records and persona metadata. Candidate surfaces: `chorais/runtime/persona_executor.py` (PINNED `ad752a54…`), `chorais/runtime/stage_executor.py` (PINNED `905321e1…`), `chord/ir/effective_builder.py`.

### ALIAS-A10 — Actual runtime participant-key derivation: IMPLEMENTED — canonical name + positional index; NOT the alias; pinned by certified tests

- `stage_executor.py` L2656–2659: `member_targets = [str(row.get("target") or "") for row in persona_rows]` + `target_counts`.
- L2689–2692: `output_key = target if target_counts[target] == 1 else f"{target}#{index}"`.
- L2712–2716: `participant_key = f"persona:{target}#{index}"`.
- L2723 `pid_by_participant_key`; L2787–2803 `members[output_key] = entry` (entry carries `participant_key` L2791 and canonical `persona` provenance L2861–2886).
- Arbitration L2807–2827 sorts by participant_key; `selected_participant`/`selected_output_key` L2888–2889; selected evidence L2986–2994.
- Test pins: `tests/unit/test_ws6a_cluster_dispatch.py::test_clu_a02_cluster_and_member_identity_preserved` L264–274 asserts `members["Analyst"]["participant_key"] == "persona:Analyst#0"` with canonical `outputs["persona"]`; `tests/unit/test_ws6b_collective_results.py::test_bg03_member_contributions_attributable` L223–236 asserts `persona:Alpha#1`/`persona:Mid#2`/`persona:Zeta#0`; `test_bg06_non_selected_contributions_preserved` L241–249 asserts `selected["output_key"] == "Alpha"`.
- Conclusion: the `members` key is the canonical name (`#index` on duplicates); `participant_key` is `persona:<canonical>#<index>`. The alias cannot be used because it never reaches runtime (A01/A06/A07). The same convention applies to parallel-block stages (`_execute_parallel_block_stage` L1870–1939: `tool:<target>#<index>`/`persona:<target>#<index>`).
- Remediation: participant key/`members` key prefer the authored alias (e.g. `persona:<alias>#<index>` or `persona:<alias>` with alias-uniqueness validation), canonical identity in member provenance for separate attribution; certified conformance tests updated in the same authorised change.

## WS6C-DR-D04: Alias Collision and Duplicate-Instance Assessment (§8)

Intended shape `Reviewer@1.0.0 as RevA` + `Reviewer@1.0.0 as RevB` with independent references `…members.RevA…` / `…members.RevB…`:

- **Today**: representable only as two bare member rows targeting the same persona, disambiguated `Reviewer#0`/`Reviewer#1` at runtime (A10); the `as` alias form is ungrammatical for member rows (A01) and, even in `uses` blocks, the alias is discarded at resolution (A07).
- **Duplicate-alias rejection exists** and is reusable (`assembly.uses.duplicate_alias`; `AliasResolutionError`) — C-ALIAS09's fail-closed duplicate-alias behaviour has an implemented precedent, but no member-row equivalent.
- **Alias↔canonical collision rule does not exist** (A05) — must be authored for C-ALIAS07/C-ALIAS09.
- **Chorus-assembly divergence** (`chorus.assemblies.duplicate_name` rejects same-canonical multi-instance even under distinct aliases) must not be silently generalised; a uniform policy decision is required.
- Smallest compatible design (per §8): member-row `(AS IDENTIFIER)?` grammar production; alias-uniqueness validation per stage; alias↔canonical collision validation; runtime keying `persona:<alias>#<index>` (or `persona:<alias>` under uniqueness); canonical `name`/`version` retained in member provenance and carriage. No frozen identity contract change is required to *represent* two instances of one canonical persona (already supported); the change is additive grammar/IR carriage plus key-space substitution.

## WS6C-DR-D05: Alias-Indexed Multiple-Output Binding Proposal (ALIAS-A11..A15, §7)

- **A11 — members map key space**: `members` keyed by canonical-name output keys; `selected.participant_key` = `persona:<canonical>#<index>` (A10). Alias NOT FOUND. Remediation: alias becomes the single source for both `output_key` and `participant_key`, keeping the two-space envelope shape while changing the value space.
- **A12 — WS-3 resolution**: `_ws3a_resolve_reference` (L4321–4460; roots L144–145 `{"inputs","stages","joins","memory","error"}`) → `stages` branch L4410–4424 → `_ws3b_resolve_stage_outputs` L4541–4568 (exact accumulated-outputs key match authoritative; `stage_<authored>` mapping; **no silent fallback**) → `_lookup_path` L5135–5144: exact dict-key traversal (`current.get(segment)` on `Mapping`, else `None`). The resolver is **key-space agnostic**: once members are alias-keyed, `members.<alias>…` resolves with **zero resolver change**.
- **A13 — canonical fallback**: NOT FOUND anywhere (`_ws3a_resolve_reference`, `_ws3b_resolve_stage_outputs`, `_ws3b_resolve_join_reference` L4570–4762, `_lookup_path` all exact-match; misses → `binding.reference.unresolved_path` / `binding.reference.unknown_participant`). **Favourable**: the contract's no-silent-fallback requirement is structurally satisfied today and must merely be preserved when re-keying. §7.3 conflict clause: not triggered — canonical names resolve today only because keys ARE canonical names; after re-keying they will fail explicitly by design.
- **A14 — indexed addressing**: no per-member `outputs` collection exists (R-28 fail-closed gate L2567–2646 rejects any non-single multiplicity with `runtime.stage.authored_cluster_output_multiplicity_unsupported`; evidence always `single_output_materialisation` L2963–2972). `_lookup_path` traverses `Mapping` only — numeric segments parse as opaque strings today but cannot traverse. **Smallest compatible extension: teach `_lookup_path` to interpret an all-digit segment as a sequence index when `current` is a `Sequence`.** No second binding resolver is required (stop-condition §16 clause not triggered); the R-28 gate replacement and per-member `outputs` sequence materialisation are the heavier, determination-level changes (Option R compatibility below). Zero-based indexing: no existing code biases either direction — convention is free to freeze as proposed.
- **A15 — stability through joins/selected**: join completion `_ws3b_record_join_results` L2033–2094 keys `selected`/`winner_pid` by output_key; collective envelope carries BOTH `participant_key` (`persona:<target>#<index>`) and `output_key` (`<target>[#index]`) — two key spaces, both derived from the same canonical target, so no mismatch breaks resolution today. Join-reference resolution `_ws3b_resolve_join_reference` L4570–4762 exact `participants[pid]` lookup. The join machinery is key-opaque (`parallel_coordinator.py` treats `participant.key` as an opaque string throughout, L494–768) — **no coordinator change required**. Remediation: substitute the alias in BOTH key derivations or `joins.<id>.selected.<pid>` and `stages.X.selected.output_key` diverge from `members.<alias>`.

## WS6C-DR-D06: R-28 Option R Compatibility Assessment

Option R (runtime-local multi-document materialisation) remains compatible with the amended scope. Interaction with the alias contract:

- Indexed addressing REQUIRES lifting the R-28 fail-closed gate and materialising a per-member `outputs` sequence — these are the same surfaces Option R already targets: `chorais/runtime/accepted_output_journal.py` (UNPINNED), `chorais/runtime/structured_consumption.py` (UNPINNED), plus the pinned pair `replay_contract.py` (`cf42c385…`)/`replay_harness.py` (`21e5a3af…`) and `stage_executor.py` (`905321e1…`).
- The Option R recommendation is STRENGTHENED by the alias finding: Option T (typed-IR promotion) would additionally touch `chord/ir/types.py` (`1bf01268…`), which the alias contract also implicates via `InvocationIR` — Option R confines the change surface.
- Journal/replay identity extension (below) is required for replay fidelity regardless of Option R vs T.

## WS6C-DR-D07: Decision-Procedure and O-R10 Boundary Reconciliation

Bounded agreement (`unanimous_agreement`, `majority_agreement`) over aliased, typed, eligible contributions remains O-R10-compliant when implemented as runtime-local deterministic procedures: they operate on already-materialised structured contributions, require no consensus-engine import, no cognitive arbitration, no privileged member (D-2). The two-prohibition analysis (C0-D03) is preserved: (1) wiring prohibition — runtime-local procedures avoid it; (2) activation-authority requirement — the WS6-C implementation commission must record its own authority act; this assessment does not discharge it. `first_non_empty` retained as compatibility default, classified `deterministic_minimal_arbitration`, never represented as consensus/arbitration-judgement (§3.1). Agreement operates over explicitly comparable structured decisions; natural-language similarity SHALL NOT substitute (ratification §4.3). No Chairman/Arbiter authority is necessary for WS6-C agreement (stop-condition clause not triggered).

## WS6C-DR-D08: Collective Provenance and EMR Identity Requirements (ALIAS-A16..A19)

- **A16 — provenance**: provenance dict (L2829–2834, finalised L2974–2978) records canonical name+version for the SELECTED member only (`selected_persona`); non-selected members attributed only by participant keys (`members_considered`/`failed_members`/`refused_members`) and `member_statuses` (output_key→status). No alias field anywhere. Gap vs contract: non-selected members lack canonical name+version attribution entirely, and nobody has an alias. Remediation: per-member identity block (alias → canonical name+version); key `member_statuses` and arbitration lists by alias. Provenance is journalled/golden-asserted — field additions are a schema-version event for the collective-result surface.
- **A17 — journal**: `AcceptedOutputRecord` (`chorais/runtime/accepted_output_journal.py` L112–154) identity group: `execution_id, stage_id, invocation_index, persona_name, persona_version, input_hash, schema_identity`; `_identity_tuple` L157–172; `build_accepted_output_record` L377–437; conflict semantics `record()` L199–248 (same identity+digest idempotent; same identity+different digest `JournalConflictError`); write site `_emr_journal_accepted_output` (`stage_executor.py` L980–1042) passes canonical `persona_name`/`persona_version` — alias-free. Canonical attribution is preserved (good); the alias as reference key is absent, so journal entries cannot be addressed as `members.<alias>`. Remediation: optional alias field, joining the identity tuple if it becomes reference-authoritative. Journal is EMR-I certified (module docstring L1–61) — record-schema change requires a determination addendum; identity-tuple change affects the duplicate/conflict contract.
- **A18 — replay**: `AcceptedOutputSelection` (`chorais/runtime/replay_contract.py` L207–223) mirrors the identity tuple minus `execution_id`; `replay_harness.py::_run_journal_backed_replay` (L535+) performs exact identity-tuple `lookup` (L593–601); absence classified fail-explicit (`_classify_journal_absence` L602+) with `expected_selection` echoed (L623–629). Replay does not reconstruct members-map identity; it reuses one accepted output by canonical identity tuple. Gap: alias has no representation in replay selection. Remediation: extend `AcceptedOutputSelection` + `lookup` when the journal gains alias/index dimensions. EMR-II-A certified shape — determination-level change.
- **A19 — output-index dimension**: NOT FOUND. Journal keyed per member-invocation with single `value` (consistent only because R-28 enforces single output). Alias-indexed multiple outputs require: `output_index` in the record identity tuple (extension preferred over list-valued records — preserves digest-per-value integrity and conflict semantics), `output_index` in `AcceptedOutputSelection` + `lookup()` signature, and absence classification distinguishing "no such member" from "no such output index".

## WS6C-DR-D09: Updated Certified-Surface Schedule (PROPOSAL ONLY — nothing approved)

All pin statuses independently verified against the locked manifest at HEAD `6217047b…` this cycle; every pinned digest byte-exact (zero drift).

| # | Surface | Pin status (verified) | Alias-contract rationale |
|---|---|---|---|
| S1 | `chorais/runtime/stage_executor.py` | PINNED `905321e1…` | members keying (L2692/2715/2802), provenance identity blocks, `_lookup_path` numeric-segment traversal (L5135–5144), journal write site (L980–1042), R-28 gate (L2567–2646) |
| S2 | `chorais/runtime/accepted_output_journal.py` | UNPINNED (not a member) | record schema + `_identity_tuple` + `lookup()` alias/index fields |
| S3 | `chorais/runtime/structured_consumption.py` | UNPINNED | multiple-output typed materialisation (Option R) |
| S4 | `chorais/runtime/replay_contract.py` | PINNED `cf42c385…` | `AcceptedOutputSelection` dimension extension |
| S5 | `chorais/runtime/replay_harness.py` | PINNED `21e5a3af…` | lookup call, `expected_selection`, absence classification |
| S6 | `chord/ir/effective_builder.py` | PINNED `30c55efe…` | carriage alias (`_ws5a_persona_carriage_arguments`); `uses` alias machinery must not be conflated |
| S7 | `chord/ir/builder.py` | PINNED `ec025cb0…` | member-row `InvocationIR` alias field (`_build_stage_invocations`) |
| S8 | `chord/ir/validator.py` | PINNED `d892b2cc…` | member alias uniqueness; alias↔canonical collision; uniform multi-instance policy |
| S9 | `chord/parser/ast.py` | PINNED `33b2fe43…` | `InvocationAST.alias`; `visitScenaInvocationStmt` `AS` handling |
| S10 | `chord/parser/generated/ChordParser.py` + `ChordLexer.py` | PINNED `dbaaa60f…`/`cfc9c0c6…` | regenerated from grammar extension |
| S11 | `chord/grammar/Chord.g4` | UNPINNED (not a member) | member-invocation `(AS IDENTIFIER)?` production — **new, previously unauthorised surface class** |
| S12 | `chord/ir/types.py` | PINNED `1bf01268…` | `InvocationIR` field addition (verify whether builder-local; confirm at design) |
| S13 | `chord/bootstrap/assembly_lowering.py` | PINNED `26187b5d…` | member metadata alias capture (`lower_cluster_stages` L522+) |
| S14 | `chorais/runtime/persona_executor.py` | PINNED `ad752a54…` | member metadata alias carriage (possibly optional — confirm at design) |
| — | `chorais/runtime/parallel_coordinator.py` | UNPINNED | **NO CHANGE REQUIRED** — key-opaque throughout (L494–768) |
| — | `cognition/consensus/engine.py` | — | MUST REMAIN UNTOUCHED (O-R10) |

New observation vs the C0-D09 schedule: the alias contract adds a **language-surface class** (grammar + generated parser + AST + IR builder/types/validator) that the C0 schedule did not include. Five of the implicated files were already in the C0 schedule (S1–S6 equivalents); the language surfaces are additive. Conformance-test updates (`test_ws6a_cluster_dispatch.py`, `test_ws6b_collective_results.py`, `test_ir_validator.py`) are part of any authorised key-space change.

## WS6C-DR-D10: Standing-Pause and Exception Requirements

All thirteen standing pauses remain in force; no exception is granted by this cycle. Proposed requirements for the WS6-C implementation commission (mirror of C0-D09, updated):

- Pause #1 (cluster cognition and handoff): narrow WS6-C exception proposed covering governed collective agreement, typed collective-result carriage, alias-identity carriage, indexed multiple-output materialisation, dissent/abstention preservation, journalling and replay. Expires on WS6-C closure.
- Pause #2 (cluster activation/unfencing): continuing-use permission as per the WS6-B precedent, scoped to WS6-C's authorised validation.
- Pause #5 / O-R10: binding; runtime-local deterministic procedures only; activation-authority act required (decision D2, reserved).
- Certified-surface permissions: tiered approval required (D4, reserved) across S1–S14 above, including the new language-surface class (S9–S12) — grammar/parser modification was a WS6-B/WS6-C0 prohibited activity and requires explicit authorisation.
- No other pause exception is required by the amended scope.

## WS6C-DR-D11: Amended WS6-C Acceptance Matrix

Existing populations remain binding (B0/CSB/CRB-class planning populations from WS6-C0 §4–§8; C-GOV, C-MUL, C-DEC, C-PROV, C-EMR; LIVE-C plan per C0-D11). Added population C-ALIAS01..C-ALIAS12 adopted verbatim (§9). Feasibility classification per gate (evidence-based, not implementation):

| Gate | Feasibility basis |
|---|---|
| C-ALIAS01 syntax verified | A01 — requires grammar extension; verifiable once authorised |
| C-ALIAS02 parse + effective IR | A06/A07 — additive carriage |
| C-ALIAS03 assembly lowering | A08 — dual-identity precedent exists in `_lower_node` |
| C-ALIAS04 participant key = alias | A10 — key derivation substitution |
| C-ALIAS05 members map = alias | A11 — same substitution |
| C-ALIAS06 alias-indexed reference resolves | A12/A14 — resolver key-agnostic + `_lookup_path` numeric segments + `outputs` sequence |
| C-ALIAS07 no silent canonical fallback | A13 — already structural; preserve |
| C-ALIAS08 duplicate instances distinguishable | A10/#index precedent + alias keys |
| C-ALIAS09 duplicate alias / ambiguous fail closed | A05 — implemented precedent (`duplicate_alias`, `AliasResolutionError`); member-row rules to be authored |
| C-ALIAS10 provenance dual identity | A16 + `_lower_node` precedent |
| C-ALIAS11 journalling/replay alias-indexed identity | A17–A19 — identity-tuple extension |
| C-ALIAS12 single-output alias compatibility | A12 — resolver unchanged; key substitution only |

Negative-path population (§9): unknown alias, duplicate alias, alias/canonical collision, invalid index, missing output, invalid typed field, ambiguous participant identity, replay identity mismatch — all have fail-explicit precedents or clear implementation paths (A05/A12–A14/A18–A19). No negative path requires a semantic expansion.

## WS6C-DR-D12: WS6-D Successor Interface Update

- CI-10 transferred to WS6-D architectural design (not authorised for implementation). WS6-D inherits the complete Layer-2 reconciliation obligation (C0-D02 + Addendum 01 + this cycle's A01–A10 trace).
- Interface preservation obligations for WS6-D: WS6-C's alias-authoritative members map, participant keys, provenance identity blocks, journal identity tuple, and replay selection dimensions become the foundation WS6-D's institutional identity (Chairman/Arbiter appointment, escalation attribution) must consume without breaking (ratification §2.3 / amendment §3.2).
- The uses-block alias machinery (resolve-and-discard) and the member alias contract are DIFFERENT features sharing vocabulary; WS6-D design must not conflate them (A07 evidence).
- WS6-D also inherits the uniform multi-instance policy question (A04) — institutional roles will intensify it.

## WS6C-DR-D13: Remaining Authority Decision Register

Resolved this cycle: D1 (Arbiter, per amendment). Reserved for the implementation commission: D2 (O-R10 authority act), D4 (tiered certified-surface approval), D5 (pause #1 exception). Design directions confirmed feasible: D3 (R-28 Option R — strengthened), D6 (carriage-key route — confirmed as the natural alias channel via `__authored_persona__`), D8 (R-29/R-30 posture — unchanged). D7 verified feasible with conditions (numeric-segment traversal; zero-based indexing unbiased).

New decisions arising from this cycle (smallest form):

1. **N-A1 — Grammar extension authorisation**: member-row aliasing requires the language-surface class (Chord.g4 + regenerated parser + `InvocationAST`/`InvocationIR` + validator). No alias production exists today (A01). This is the single largest new surface and cannot be avoided by any carriage-only design (the alias does not exist to carriage).
2. **N-A2 — Key-space re-keying**: `members`/`participant_key`/`output_key`/`selected` evidence switch from canonical to alias-authoritative values — a breaking certified-surface change to the WS6-A/B collective-result envelope value space (shape preserved), requiring the conformance-test population to be updated in the same authorised change.
3. **N-A3 — Uniform multi-instance policy**: uses blocks permit same-canonical multi-instance; chorus assemblies reject it; cluster rows permit duplicates via `#index`. One policy must be selected.
4. **N-A4 — Alias↔canonical collision rule**: author validation (reserve canonical namespace or reject shadowing) supporting C-ALIAS07/C-ALIAS09.
5. **N-A5 — EMR identity-tuple extension**: alias + `output_index` fields in `AcceptedOutputRecord`/`AcceptedOutputSelection`/`lookup()` — determination-level (EMR-I addendum + EMR-II-A shape change), with absence-classification precision requirement.

## WS6C-DR-D14: XM8 Baseline Verification

- Manifest `tests/fixtures/mvp/lockdown_manifest.json` recomputed this cycle: SHA-256 `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081`, membership **399**, status `locked`, version X.M.8 — exact match to the accepted WS6-B baseline.
- Every surface cited in this assessment with a recorded pin was independently verified byte-exact against the manifest (S1, S4–S10, S12–S14 above; `parallel_coordinator.py`, `accepted_output_journal.py`, `structured_consumption.py`, `Chord.g4` confirmed NOT members). Zero drift. No manifest modification undertaken or authorised.

## WS6C-DR-D15: Design-Readiness Recommendation

**PASS WITH CONDITIONS** — ready for the WS6-C scoped design commission, subject to the explicit unresolved decisions and conditions below. Not ready for implementation: behavioural implementation remains unauthorised; the language-surface class (N-A1) and the re-keying determination (N-A2) require Authority acts before any edit.

Conditions:

1. N-A1..N-A5 (D13) must be determined in or alongside the scoped design commission.
2. D2 (O-R10 authority act), D4 (certified-surface tiered approval), D5 (pause #1 exception) remain reserved to the implementation commission.
3. The scoped design SHALL NOT conflate uses-block alias sugar with member alias identity (A07).
4. The fail-explicit binding property (A13) SHALL be preserved as an invariant through design and implementation.
5. The uniform multi-instance policy (N-A3) SHALL be decided before member-alias grammar design is finalised, since it constrains validation codes and runtime keying.
6. Grammar/parser modification remains prohibited until separately authorised (S9–S12 are new-surface-class approvals).

No foundational contract conflict was found that would force RETURN FOR ARCHITECTURAL ADJUDICATION: the intended alias contract does not conflict with existing alias semantics (disjoint features), duplicate persona instances are representable without changing a frozen identity contract, indexed addressing requires no second binding resolver, and the index convention is unbiased. All stop-condition clauses of the controlling instrument §16 were evaluated and none fired.

## Design-Readiness Gates

| Gate | Result | Basis |
|---|---|---|
| DR-C01 WS6-C/D scope amendment reconciled | PASS | D01 |
| DR-C02 Arbiter/Chairman boundary confirmed | PASS | D02 |
| DR-C03 C0 findings preserved | PASS | D01/D02; C0 evidence + Addendum 01 preserved verbatim |
| DR-C04 ALIAS-A01..A20 completed | PASS | D03/D04/D05/D08 — all twenty answered, line-referenced |
| DR-C05 Alias identity contract proposed | PASS | D03/D04 — smallest compatible design proposed; N-A1/N-A2/N-A3/N-A4 conditions recorded |
| DR-C06 Indexed output binding feasibility established | PASS | D05 — single-resolver extension; zero-based indexing unbiased |
| DR-C07 Duplicate persona-instance behaviour assessed | PASS | D04 |
| DR-C08 R-28 Option R compatibility assessed | PASS | D06 — strengthened |
| DR-C09 O-R10 boundaries preserved | PASS | D07 — two prohibitions intact; activation authority reserved |
| DR-C10 Certified-surface schedule updated | PASS | D09 — 14 surfaces + 2 no-change, pin-verified |
| DR-C11 Standing-pause requirements identified | PASS | D10 |
| DR-C12 Provenance and EMR dependencies reconciled | PASS | D08 |
| DR-C13 WS6-D handover updated | PASS | D12 |
| DR-C14 Remaining decisions identified | PASS | D13 — N-A1..N-A5 |
| DR-C15 No behavioural implementation undertaken | PASS | Read-only cycle; zero modifications; HEAD unchanged |
| DR-C16 XM8 baseline unchanged and verified | PASS | D14 — digest/membership/lock exact; all pins byte-exact |

**DR-C01..DR-C16: 16/16 PASS.**

## Concern and Qualification Preservation

- R-17, R-27, R-28, R-29, R-30: OPEN — none closed, merged, or reassigned. R-28's full materialisation remains WS6-C scope (CI-02), now entangled with alias-indexed addressing (CI-20) by design.
- WS6-B qualifications (Q1 model attribution, Q2 refusal granularity, Q3 live environment), the seven WS6-A qualifications, and the §5 stale-prose deferral remain preserved.
- The C0-D03 consensus-engine conflicts disclosure and O-R10 two-prohibition analysis remain binding records.
- WS6-A CLOSED; WS6-B CLOSED with recorded qualifications; WS6-C mandatory, design-readiness-only; WS6-D committed successor, NOT OPENED; WS-7 unopened.

End of WS6-C Design-Readiness Assessment Evidence — WS6C-DR-01.
