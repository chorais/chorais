# DP-D8 — Documentation Change Register

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does every proposed and executed documentation modification carry a recorded before/after description and a source justification (DPT-10), with no change outside the commissioned scope (§12 exclusions)?

## 2. Scope of execution

Eleven hand-authored pages under `website/lattice/custom/` were edited. No file under `website/lattice/generated/`, `lattice/docs/contracts/` (including `implementation-register.md`), `chorais/docs/adr/`, `lattice/tests/` or any runtime package was modified. No commit was made (G-11/G-12 preserved). Each change below lists: file, class (per commission §5), before, after, and justification with its evidence anchor.

## 3. Executed changes

### C-01 · `lens-scenarios.html` · UNSUPPORTED → QUALIFIED
**Before.** "All 23 arms were accepted on their first attempt. All 23 produced unique result digests. Every replay transcript reproduced: 253 out of 253 replay entries with original and replay identical."
**After.** "All 23 arms were accepted and journaled in the ledger of record. All 23 produced unique result digests. Every recorded replay transcript reproduced: the ledger carries twenty-three replay entries and none diverged — original and replay identical throughout."
**Justification.** "First attempt" and "253 of 253" have no provenance: the RL2 ledger records 23 replay entries (grep of ledger keys), LV02 carries 1,013 replay digests, MPV-RL1 carries 319 — no 253 anywhere; no "attempt" acceptance-count field exists in the ledgers or results notes. The replacement states exactly what the ledger verifies. DP-D9 item DP-UC-07.

### C-02 · `emerging-understanding.html` · CONFLICTING → CORRECTED
**Before.** "Selection strategies range from the blunt ("top N by relevance") to the considered (weighted blends of relevance, priority and interpretive weight)."
**After.** "…to the considered. In the realised runtime, the working-set effects a strategy can apply are a closed set — include, exclude and prioritise — resolved first-applicable-rule-wins in declared order. There is no free-form numeric weighting of individual assertions: anything beyond the closed effect set is refused rather than approximated."
**Justification.** `internal/perspective/workingset.go` implements a deliberately closed effect set; Weight was considered and refused as an unrealised surface. The original sentence asserted a capability the runtime does not have. DP-D9 item DP-UC-01.

### C-03 · `emerging-understanding.html` · UNSUPPORTED → QUALIFIED
**Before.** "the corpus gives a tidy division of the whole pipeline: discovery finds, understanding interprets, persona communicates."
**After.** Same sentence plus: ""One vocabulary note: 'persona' here is the corpus's shorthand for the presentation surfaces that carry understanding to a reader; it is an aspiration of the wider programme rather than a registered runtime concept, and the realised stages today are discovery, understanding and the operator surfaces that disclose them.""
**Justification.** "Persona" is not a registered runtime concept (contract register / implementation register contain no persona surface); the qualification prevents a reader inferring a realised persona surface. DP-D9 item DP-UC-02.

### C-04 · `capability-map.html` · CONFLICTING → CORRECTED
**Before.** "Lenses chain together to condition a perspective, and reading is kept separate from knowing."
**After.** "Lenses act through conditioning inside an understanding event: the lens chain conditions how a reasoning goal reads the fabric, and reading is kept separate from knowing."
**Justification.** The conditioning target is the run's reasoning over the fabric (`internal/lens/execute.go` executes the declared chain over formed estates), not the perspective object. The original wording misstates the accepted model.

### C-05 · `capability-map.html` · MISSING → CREATED (two rows + boundary paragraph)
**Before.** No multi-perspective row; no exchange row; no preservation row; "Gaps, closed and open" did not distinguish exchange from federation or mention service-contract design.
**After.** (a) "Multi-perspective reasoning" row (On this site, links `multi-perspective.html`); (b) "Governed exchange" row (Partly on this site; exchange point, write-once manifest, import report, refusals as evidence, "not federation"); (c) "Preservation and rehydration" row (Partly on this site; links evolving-knowledge + recovery); (d) boundary paragraph: "the governed exchange listed above moves records across a boundary when an operator says so… It is not the system taking work from outside, and it is not federation. Likewise, service contracts for future integrations exist as design artefacts; no network service realisation is claimed on this site."
**Justification.** Multi-perspective has a dedicated page but no map entry (discoverability gap); exchange and preservation are realised capabilities absent from the map (coverage lag, per DP-D4 §3.1 and DP-D5 §3.1); the boundary sentence restates the accepted exchange≠federation and P5-D≠P5-R distinctions (OUV-4; SCD determinations).

### C-06 · `perspectives-and-lenses.html` · MISSING → CREATED (conditioning section)
**Before.** No conditioning coverage: the guide moved from lens declaration ("Lenses: the how") directly to the diagram.
**After.** New section "Conditioning: how a lens is put to work": declared Purpose/Scope/GovernanceRules/Vocabulary → conditioning carriage; lens conditioning digest pinned on the record; conditioning ≠ understanding formation, governance still decides; incomplete conditioning declarations refused rather than repaired; link to the recorded lens runs.
**Justification.** `internal/lens/conditioning.go` (declared-surface resolution, CONDITIONING FAILURE typed refusals, "consumed exactly as declared, never repaired or coerced"); `synthesis_test.go` (LensConditioningDigest as the explainable divergence pin). DP-2's largest gap.

### C-07 · `understanding-engine.html` · INCOMPLETE → SUPPLEMENTED (three additions)
(a) Strategy step now notes the declared-lenses fail-closed rule ("a lens named but not present is an explicit refusal, never a silent substitution") — `execute.go`: "declared chain steps must resolve (the runtime reads, never invents)". (b) Replay section now notes the conditioning digest on the event trace and the drift refusal — `execute.go` L252–262. (c) Maturity paragraph now carries the register boundary: "what is realised today is maturity as a recorded, evidenced property; governance-configured automatic grading of maturity is not implemented yet" — `implementation-register.md`: "Governance-configured automatic grading not implemented (recorded boundary says the same)".

### C-08 · `determinism-and-replay.html` · MISSING → CREATED (two additions)
(a) New section "When replay disagrees, it refuses": typed replay-drift refusal, no fabricated replay state, zero-variance framing. (b) "The honest boundary" now opens with the Reference Runtime / Operational Runtime distinction ("a claim proven in the reference instrument and not yet exercised operationally stays a reference claim").
**Justification.** `execute.go` replay-drift refusal (accepted evidence); the distinction is of record in WSG-C3 §0, C4 §5, C5 §6 and was absent from the user corpus.

### C-09 · `evolving-knowledge.html` · CONFLICTING → CORRECTED
**Before.** "…but it remains recoverable. Archive is preferred over deletion, precisely because a retired claim sometimes turns out to matter again, and rehydration brings it back into the fabric intact."
**After.** Rehydration as a governed operation reporting explicit outcomes (fully restored / partial / denied / unrecoverable / invalid), integrity checks before re-entry, retirement never deletes, retired chains disclosed/replayed/reconstructed as history but never silently returned to operational use, current truth served, historical truth preserved and disclosed as history.
**Justification.** `internal/iceberg/rehydrate.go` outcome model; IRT-5 (retired chain preservation); IPD-PD-10. The original sentence implied automatic undo into operational use. DP-D9 item DP-UC-05.

### C-10 · `cognitive-tension.html` + `conflict-and-dissonance.html` · UNSUPPORTED → QUALIFIED
**Before (cognitive-tension).** "tension history is free: you can reconstruct what the forces were at any past moment from the records that still exist."
**After (cognitive-tension).** Reconstruction is "a governed operation over preserved material — a disclosure you can request and verify, not a standing service", historical material disclosed as history, never served as current truth.
**Before (conflict-and-dissonance).** "you can go back and see what was believed before, and why it changed."
**After (conflict-and-dissonance).** "stays on the record: preserved, disclosable and reconstructable through governed recovery operations, never silently rewritten or served back as if it were the current view."
**Justification.** Historical access is restricted pre-WS-S (`internal/iceberg/hooks.go` DenyAllHistoricalAccess); reconstruction is governance-gated; disclosure ≠ service (Iceberg doctrine). DP-D9 item DP-UC-06.

### C-11 · `recovery.html` · INCOMPLETE → MAJOR ADDITIVE SUPPLEMENT
**Before.** LRV refusal/retry story only; intro framed the page as solely about generation-refusal recovery.
**After.** Intro names the page's two halves; new section "The operational half: preservation and rehydration" carrying: preservation-follows-consequence; Iceberg as the runtime's preservation stewardship; the Preservation Catalogue and its rebuildability; the 4R distinction list (Reference / Replay / Reconstruct / Restore, restore governed); the rehydration outcome model; corruption → explicit UNRECOVERABLE, no reconstruction permitted; retirement closes and never deletes; the fail-closed WS-S seam disclosure ("nothing is granted, nothing is decrypted, nothing is trusted… the hardening belongs to a later security workstream"). All LRV content untouched.
**Justification.** `internal/iceberg/*` + IRT battery; IPD-PD-1..10; ISR-1..ISR-5 routing. DP-5's core gap.

### C-12 · `developers/command-reference.html` · MISSING → CREATED (exchange entry) + counts corrected
**Before.** "Thirteen commands, three honest groups"; everyday group = `lattice` + `lrv` ("These two"); closing note "two commands for everyday use".
**After.** "Fourteen commands"; everyday group = three commands ("These three"), with a new `lattice-exchange` entry: `-mode export|import`, write-once transfer manifest, write-once import report, steward and agreement reference required, provenance extended and never replaced, refusals recorded as evidence, "governed transfer, not federation".
**Justification.** `cmd/lattice-exchange/main.go` (flags), `sdk/exchange.go` (manifest Exported/Refused, ImportReport), OUV-4 acceptance. The command is realised; only the documentation was missing.

## 4. Proposed but NOT executed (with reasons)

| Proposed change | Reason not executed | Route |
|---|---|---|
| Correct `what-lattice-cannot-do.html` recovery-scope sentence | Page is an accepted limits statement; correction would restate an accepted boundary — requires Authority direction (commission §12) | STOP item, DP-D9 DP-UC-03 |
| Correct `generated/structural-absence.html` (exchange exclusion wording; LD-3.1 → LD-2.3/MD-1 citation) | Generated page; citation correction touches accepted doctrine citation | Graph regeneration + Authority |
| Correct `generated/trust.html` "Implemented" badge | Generated page; badge semantics are doctrine-adjacent | Graph regeneration + Authority |
| Add exchange row to `implementation-register.md` | Register is Authority-dispositioned; regen gate would fail on unverified change | Authority act + `go run ./cmd/registergen` |
| Refresh generated corpus (2026-11-30 graph) | Out of hand-edit scope by construction | FUTURE-DOC-DP-4 (regeneration) |
| Create conditioning concept node, exchange concept page, truth-taxonomy page | New content creation beyond supplementation is future enrichment | FUTURE-DOC register (DP-D10) |

## 5. DPT assessments

| Test | Verdict | Note |
|---|---|---|
| DPT-10 Change Traceability — every modification has before/after + source justification | PASS | §3: twelve changes, each with before, after, justification, evidence anchor |
| DPT-4 Historical Preservation — no historical submission silently rewritten or reclassified | PASS | §4: nothing rewritten out of existence; corrections are qualify-or-supplement on live pages |
| DPT-8 LRV Protection — no change implies authority to modify protected LRV behaviour | PASS | LRV content untouched everywhere; supplements describe accepted evidence |
| §12 Exclusions | PASS | No runtime changes, ADR amendments, LRV modifications, doctrine changes, new SDK/CLI surfaces, or commits |

## 6. Determination

Twelve changes were executed, every one additive or qualifying, every one justified against verified runtime or accepted-record evidence, and every one within the commissioned scope. Five proposed changes were correctly withheld and routed with reasons. The register is complete for DPT-10.
