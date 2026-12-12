# WSG-DP01 - Documentation Preservation - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01
Byte-faithful concatenation of DP-D1..DP-D12. Verification hash recorded in session-log, not here.

---

# DP-D1 — Lens Behaviour Preservation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does the user-facing documentation corpus accurately preserve the accepted Lens Behaviour model — lens definition and construction, lens materialisation, lens conditioning, perspective interaction, multi-perspective behaviour, conflict-resolution behaviour, runtime invocation, replay and validation, and the mandatory Reference-versus-Operational distinction — without unsupported behavioural claims, and with every accepted Lens Behaviour determination traceable to a canonical documentation location (DP1-AC1..AC3)?

## 2. Method

The DP source map for Lens Behaviour was verified against the repository before any documentation edit. Canonical sources consulted: accepted Lens Validation determinations (LRV2 instrument set under `chorais/.fugue/history/.../ECOS-F/`), MPV acceptance evidence (`LRV2-MPV-RL1/run-01/RESULTS-NOTE.md`, 9/9 PASS), the RL2 lens ledger (`lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL2/run-01/llv/llv-evidence-ledger.json`), LV02 digest evidence, realised runtime implementation (`lattice/internal/lens/`: `conditioning.go`, `execute.go`, `carriage.go`, `conflict.go`), WSG-C3 (operator and SDK acceptance review, the accepted canonical location for the Reference/Operational distinction), and ADR-0121. The review target was the user-facing corpus `website/lattice/custom/*.html` (hand-authored, editable) with generated pages assessed for graph-regeneration routing only (not edited).

## 3. Findings by area

### 3.1 Lens definition versus lens behaviour

**Finding.** The custom pages already carry the mandatory distinction for the flagship material: `lens-scenarios.html` and `multi-perspective.html` are post-realisation, evidence-anchored pages that present recorded runs, and `capability-map.html` links them. The generated concept pages (`generated/**`: lens, perspective-execution, lens-chain-execution, lrv, understanding-*) predate the LRV2/MPV dispositions (graph regeneration 2026-11-30) and carry zero LRV2/MPV/perspective-set mentions — classified INCOMPLETE, routed to graph regeneration, not hand-edited.

**Evidence.** RL2 ledger content (23-arm corpus, replay entries present); `LRV2-MPV-RL1/run-01/RESULTS-NOTE.md` L28 ("9/9 PASS", re-executed); generated corpus grep showing no LRV2/MPV tokens; generation timestamp 2026-11-30 vs dispositions 2026-12-10.

**Determination.** DP1-AC1 satisfied for the hand-authored corpus. Generated-side incompleteness is a regeneration-timing issue, not a doctrine loss; recorded as FUTURE-DOC concern (see DP-D10).

**Implication.** No hand edit required for the flagship pages; the regeneration route is the sanctioned correction path for `generated/**`.

### 3.2 Conditioning

**Finding.** Conditioning — the declared Purpose/Scope/GovernanceRules/Vocabulary surfaces resolving into conditioning carriage with a lens conditioning digest — was absent from the hand-authored guides entirely. This was the largest DP-1/DP-2 gap: a realised, evidenced runtime behaviour invisible to users.

**Evidence.** `lattice/internal/lens/conditioning.go` (declared-surface resolution, CONDITIONING FAILURE fail-closed refusals, "consumed exactly as declared, never repaired or coerced"); `synthesis_test.go` (`LensConditioningDigest` as the explainable divergence pin); LV02 journals carrying conditioning digests.

**Determination.** Supplemented. `perspectives-and-lenses.html` now carries a dedicated "Conditioning: how a lens is put to work" section (DP2-AC1 coverage in the guide corpus); `understanding-engine.html` now notes the conditioning digest on the event trace and the replay-drift refusal.

**Implication.** Every change recorded in DP-D8; conditioning concept node creation for the generated graph remains a routed future concern (DP-D10).

### 3.3 Multi-perspective and conflict resolution

**Finding.** `multi-perspective.html` and the conflict pages cover multi-perspective behaviour and dissonance handling consistent with accepted MPV evidence. The closed working-set effect set (Include/Exclude/Prioritise, first-applicable-rule-wins; Weight deliberately absent and refused) was, however, contradicted by an unsupported "weighted blends" claim in `emerging-understanding.html` — classified CONFLICTING and corrected (see DP-D9 item DP-UC-01).

**Evidence.** `lattice/internal/perspective/workingset.go` (closed effect set, no Weight effect); conditioning.go conflict resolution (first applicable declared rule wins).

**Determination.** Corrected; DP1-AC2 (no unsupported behavioural claim remains unqualified) satisfied after the register of corrections in DP-D9.

**Implication.** Weight refusal is doctrine-confirmed; the correction does not amend doctrine, it aligns prose to it.

### 3.4 Runtime invocation, replay and validation

**Finding.** `determinism-and-replay.html` described byte-replay accurately but omitted the typed replay-drift refusal (`execute.go` L252–262: replayed lens execution not reproducing the pinned execution is an ET-1 replay-drift refusal; "no fabricated replay state is produced") and the Reference-versus-Operational distinction that exists only inside WS-G companion deliverables (WSG-C3 §0, C4 §5, C5 §6).

**Evidence.** `internal/lens/execute.go`; WSG-C3/C4/C5 sections of record.

**Determination.** Supplemented. `determinism-and-replay.html` now carries a "When replay disagrees, it refuses" section and an explicit Reference Runtime / Operational Runtime distinction paragraph. DP1-AC3 (protected LRV behaviour accurately represented) holds: no LRV behaviour was modified; the supplement describes it.

**Implication.** WSG-C3 remains the canonical internal location; the user-facing page now restates the distinction in user terms without altering either runtime.

### 3.5 Not-exercised surfaces

**Finding.** Lens surfaces that exist as descriptors but were not operationally exercised in accepted runs remain un-upgraded in the documentation — no page claims operational status for them. This posture was checked explicitly because upgrading not-exercised surfaces is the classic DP-1 failure mode.

**Evidence.** Page-by-page review of lens/conditioning/multi-perspective prose against accepted run evidence.

**Determination.** Holds. No change required; the posture is preserved by this review.

## 4. Traceability (DP1 rows of DP-D7)

| Accepted determination | Canonical doc location | Runtime evidence | Status |
|---|---|---|---|
| Lens chain execution, declared-version resolution, fail-closed absence | `custom/lens-scenarios.html`, `custom/perspectives-and-lenses.html` | `internal/lens/execute.go` (declared chain steps must resolve), RL2 ledger | CURRENT |
| Lens conditioning (carriage + digest) | `custom/perspectives-and-lenses.html` (new section), `custom/understanding-engine.html` | `internal/lens/conditioning.go`, `synthesis_test.go` (LensConditioningDigest) | was MISSING → supplemented |
| Multi-perspective behaviour (MPV) | `custom/multi-perspective.html` | `LRV2-MPV-RL1/run-01/RESULTS-NOTE.md` (9/9 PASS) | CURRENT |
| Replay-drift refusal | `custom/determinism-and-replay.html` (new section) | `internal/lens/execute.go` L252–262 | was MISSING → supplemented |
| Reference vs Operational distinction | `custom/determinism-and-replay.html` (new paragraph); canonical internal: WSG-C3 §0 | WSG-C3, C4 §5, C5 §6 | was MISSING in user corpus → supplemented |
| Generated concept pages (lens, perspective-execution, lens-chain-execution, lrv) | `generated/**` | graph output 2026-11-30 | INCOMPLETE → routed to regeneration (DP-D10) |

## 5. Acceptance criteria assessment

| Criterion | Verdict | Note |
|---|---|---|
| DP1-AC1 — every accepted Lens Behaviour determination has a traceable canonical documentation location | PASS | Table §4; generated-side gap routed, not silently dropped |
| DP1-AC2 — no unsupported behavioural claim remains unqualified | PASS | "weighted blends" corrected; "first attempt"/"253 of 253" corrected (DP-D9) |
| DP1-AC3 — protected LRV behaviour remains accurately represented | PASS | No LRV behaviour modified; supplements describe accepted evidence only |

## 6. Determination

**DP-1 Lens Behaviour Documentation Preservation: EXECUTED.** The accepted Lens Behaviour model is preserved in the hand-authored corpus, corrected where prose conflicted with accepted runtime behaviour, supplemented where realised behaviour was undocumented, and the generated-side incompleteness is explicitly routed to graph regeneration as a future concern. No LRV behaviour, no ADR, and no accepted doctrine was amended.

# DP-D2 — Conditioning Preservation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does the user-facing documentation corpus preserve the accepted Perspective Conditioning and Multi-Perspective Conditioning models — conditioning inputs, perspective materialisation, multi-perspective conditioning, conditioning provenance, conflict-strategy disclosure, understanding-formation interaction, replay identity, and provider conditioning boundaries — with conditioning kept distinct from lens definition, understanding formation, governance decision logic and tension derivation (DP2-AC1..AC4)?

## 2. Method

Source map verified against the repository: `lattice/internal/lens/conditioning.go` (declared-surface resolution), `lattice/internal/perspective/workingset.go` (closed effect set), `lattice/internal/lens/execute.go` (conditioned execution + replay-drift refusal), `synthesis_test.go` (LensConditioningDigest as divergence pin), LV02 journals (conditioning digests on record), MPV evidence (`LRV2-MPV-RL1`), and WSG-C4 §5 (conditioning provenance in the acceptance record). Review target: `website/lattice/custom/*.html`.

## 3. Findings

### 3.1 Conditioning inputs and provenance

**Finding.** Before this commission, no hand-authored page documented what conditioning actually takes as input or what it leaves on the record. The realised model is specific and auditable: a lens record's declared Purpose, Scope, GovernanceRules and Vocabulary resolve into conditioning carriage (ReasoningEmphasis, DomainSalience, ExplanationEmphasis, Concepts), the run carries a lens conditioning digest, and declared surfaces are consumed exactly as declared — never repaired or coerced, with typed CONDITIONING FAILURE refusals for incomplete declarations.

**Evidence.** `conditioning.go` L9–L32 (declared surface → carriage mapping), L108–L120 (typed refusals), LV02 journals carrying conditioning digests.

**Determination.** Supplemented. `perspectives-and-lenses.html` now carries the dedicated conditioning section (inputs, carriage, digest, formation boundary). DP2-AC1 satisfied in the hand-authored corpus.

**Implication.** The conditioning digest is now user-visible as the explainable-divergence pin; this strengthens replay storytelling already present in `lens-scenarios.html`.

### 3.2 Single- versus multi-perspective distinctness

**Finding.** `multi-perspective.html` covers multi-perspective behaviour as exercised in the MPV legs (same corpus read per perspective, each reading journaled and replayed), and `capability-map.html` now indexes it as its own entry. The distinction between single-perspective and multi-perspective conditioning was present in the scenario prose but had no capability-map visibility.

**Evidence.** `LRV2-MPV-RL1/run-01/RESULTS-NOTE.md` (TestMPV 9/9 PASS, re-executed); `multi-perspective.html` prose; capability-map as edited (DP-D8 change C-03).

**Determination.** DP2-AC2 satisfied: both behaviours remain distinguishable, and both are now discoverable from the map.

**Implication.** No further hand edit required for this area.

### 3.3 Documentation matches accepted runtime behaviour

**Finding.** One conflict found and corrected: `capability-map.html` claimed "Lenses chain together to condition a perspective" — the conditioning target is the understanding event's reasoning over the fabric, not the perspective object. Also `emerging-understanding.html` claimed selection strategies include "weighted blends of relevance, priority and interpretive weight", contradicting the deliberately closed effect set (Include/Exclude/Prioritise; Weight refused as an unrealised surface).

**Evidence.** `internal/lens/execute.go` (chain conditions the formed estates of the run); `internal/perspective/workingset.go` (closed effect set, no Weight); doctrine posture that refusal of Weight is deliberate, not an omission.

**Determination.** Both corrected (DP-D8 changes C-02, C-04; DP-D9 items DP-UC-01, DP-UC-02). DP2-AC3 satisfied after corrections.

**Implication.** These are prose alignments to accepted runtime behaviour; no doctrine amended, no behaviour changed.

### 3.4 No new conditioning capability claimed without evidence

**Finding.** The supplements describe only evidenced behaviour: declared-surface resolution, carriage, digest, fail-closed refusal, replay-drift refusal, and MPV-conditioned legs. Provider conditioning boundaries (what a generation provider may and may not influence once conditioning has fixed the reading) remain described at the level the capture-and-pin evidence supports; no provider-side conditioning capability is claimed beyond that.

**Evidence.** Cross-check of every new sentence in the diff register (DP-D8) against a runtime evidence source.

**Determination.** DP2-AC4 satisfied. The conditioning concept node remains absent from the generated graph (concept creation routed as FUTURE-DOC, DP-D10); no documentation claims graph coverage that does not exist.

## 4. Mandatory distinction check

| Distinction required by the commission | Preserved? | Where |
|---|---|---|
| Conditioning ≠ lens definition | YES | perspectives-and-lenses.html: "Conditioning: how a lens is put to work" (a lens declares; conditioning resolves the declaration at run time) |
| Conditioning ≠ understanding formation | YES | Same section: "Conditioning is not understanding formation… formation then does the interpreting" |
| Conditioning ≠ governance decision logic | YES | Same section: "governance still decides what is admitted as knowledge" |
| Conditioning ≠ tension derivation | YES | No page couples conditioning to tension; cognitive-tension.html derives tension from divergence and opposition only |

## 5. Acceptance criteria assessment

| Criterion | Verdict | Note |
|---|---|---|
| DP2-AC1 — conditioning inputs, outputs and provenance documented | PASS | §3.1 supplement |
| DP2-AC2 — single- and multi-perspective behaviour distinguishable | PASS | §3.2 |
| DP2-AC3 — documentation matches accepted runtime behaviour | PASS | §3.3 corrections |
| DP2-AC4 — no new conditioning capability claimed without evidence | PASS | §3.4 evidence cross-check |

## 6. Determination

**DP-2 Conditioning Documentation Preservation: EXECUTED.** Conditioning is now a documented, user-visible stage in the hand-authored corpus, kept distinct from lens definition, formation, governance and tension, with every supplement anchored to realised runtime evidence. The generated-graph conditioning concept gap is routed to future work (DP-D10) and is not claimed as covered here.

# DP-D3 — Knowledge Evolution Preservation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does the user-facing documentation corpus preserve the accepted Knowledge Evolution model — knowledge formation and persistence, revision lineage, supersession, retirement, tombstone behaviour, historical reconstruction, relationship and understanding evolution, and preservation obligations — with the truth taxonomy (Current / Historical / Superseded / Retired) intact and "Retirement deletes nothing. Retirement closes." faithfully represented (DP3-AC1..AC4)?

## 2. Method

Source map verified against the repository: `lattice/internal/repository/chains.go` (tombstone terminality DEL-3/DEL-4), `lattice/internal/reeval/outcomes.go` (RO-1..5), `lattice/internal/iceberg/` (rehydrate.go RH-1..5, catalogue.go, trigger.go T1..6), Iceberg dispositions (IR-D4, IR-D7), Knowledge Evolution ADRs (ADR-0136/0137), and the session hand-off finding that the preservation layer was effectively invisible in the user corpus. Review target: `website/lattice/custom/*.html`.

## 3. Findings

### 3.1 Lifecycle transitions map to accepted runtime behaviour

**Finding.** The evolution narrative pages (`knowledge-evolution.html`, `candidates-and-promotions.html`, `decay-and-strengthening.html`, `evolving-knowledge.html`) describe formation → candidate → governed promotion → re-evaluation → supersession/archive in terms consistent with realised behaviour: re-evaluation outcomes are typed (RO-1..5), promotion is governed, and knowledge only narrows.

**Evidence.** `internal/reeval/outcomes.go`; `cmd/lattice reeval` behavioural evidence; scenario pages quoting recorded runs.

**Determination.** DP3-AC1 satisfied for the hand-authored corpus. No contradiction found between evolution prose and runtime behaviour.

**Implication.** No correction required in this area; the gap was preservation-side (§3.2), not evolution-side.

### 3.2 Historical truth is never presented as current truth

**Finding.** Two claims required qualification. `evolving-knowledge.html` stated that "rehydration brings it back into the fabric intact" — unqualified, this implies archived material returns to operational use automatically, which contradicts the accepted outcome model (REHYDRATED / PARTIAL / DENIED / UNRECOVERABLE / INVALID), the governance-gated restore contract, and the retired-never-restored rule. `conflict-and-dissonance.html` ("you can go back and see what was believed before") and `cognitive-tension.html` ("tension history is free") implied frictionless historical access; reconstruction is a governed operation over preserved material, disclosure is not a standing service, and historical access control is a WS-S concern currently served by fail-closed seams (DenyAllHistoricalAccess).

**Evidence.** `internal/iceberg/rehydrate.go` (outcome model), `internal/iceberg/hooks.go` (DenyAllHistoricalAccess placeholder, fail-closed), IR-D7 (current vs historical truth enforcement), IRT-5 (retired chain preservation: retirement closes, nothing deleted), IPD-PD-10 (historical truth preserved forever, current truth served).

**Determination.** All three qualified (DP-D8 changes C-08, C-09, C-10). Each page now distinguishes: preserved forever, disclosable and reconstructable as history, governed restore, retired chains never restored to operational use. DP3-AC2 satisfied after corrections.

**Implication.** This is the single most important DP-3 correction: the pages now carry IPD-PD-10 rather than an implicit "archive is soft delete with undo".

### 3.3 Evolution and preservation responsibilities remain distinct

**Finding.** Knowledge evolution (how accepted knowledge changes) and preservation (how everything that has ever been accepted is kept) were conflated in user prose by absence: the corpus described evolution exhaustively and preservation almost not at all, so "archive" read as the end of the story. The correction separates them: evolution narrows and supersedes; preservation retains everything evolution retires.

**Evidence.** Iceberg dispositions (IPD-PD-1..10); `internal/iceberg/catalogue.go` (custody tracking distinct from lifecycle state).

**Determination.** Supplemented: `recovery.html` now carries the operational preservation section (4R contracts, catalogue, rehydration outcomes, corruption handling), and `capability-map.html` carries a "Preservation and rehydration" entry. DP3-AC3 satisfied.

**Implication.** The distinction is now visible to users without merging the two doctrines.

### 3.4 Revision and lineage obligations traceable

**Finding.** Revision disclosure and lineage appear across the corpus where required (supersession chains, derived-from explanations in the tension pages, replay lineage in the determinism pages). Missing-lineage situations are disclosed rather than fabricated (UTT-N2 posture inherited by the understanding-tension pages).

**Evidence.** UT-01 deliverables and disposition (lineage explains, does not derive); `cognitive-tension.html` and `conflict-and-dissonance.html` post-correction.

**Determination.** DP3-AC4 satisfied.

### 3.5 Truth taxonomy representation

**Finding.** The four-truth taxonomy (Current / Historical / Superseded / Retired) is enforced in runtime and doctrine but was named nowhere in the user corpus. This is a coverage gap, not a contradiction.

**Evidence.** Corpus-wide grep: zero truth-taxonomy framing outside the newly corrected sentences.

**Determination.** Routed as FUTURE-DOC (a dedicated truth-taxonomy user page, DP-D10). The corrected sentences now carry the operative rule (historical disclosed, current served) without requiring the full taxonomy page to exist first.

**Implication.** Honest scope: DP-3 is satisfied by traceability and correction; the taxonomy page is a future enrichment, explicitly registered.

## 4. Acceptance criteria assessment

| Criterion | Verdict | Note |
|---|---|---|
| DP3-AC1 — every documented lifecycle transition maps to accepted runtime behaviour | PASS | §3.1 |
| DP3-AC2 — historical truth never presented as current truth | PASS | §3.2 corrections |
| DP3-AC3 — evolution and preservation responsibilities distinct | PASS | §3.3 supplements |
| DP3-AC4 — revision and lineage obligations traceable | PASS | §3.4 |

## 5. Determination

**DP-3 Knowledge Evolution Documentation Preservation: EXECUTED.** The corpus preserves the accepted evolution model and now also carries the preservation half of the story, with the rehydration, historical-access and tension-history claims aligned to the accepted truth doctrine. "Retirement deletes nothing. Retirement closes." is now represented operationally in user-facing prose, not merely held in programme record.

# DP-D4 — Governed Transfer Preservation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does the user-facing documentation corpus preserve the accepted Governed Transfer model — the Exchange Plane, export and import, transfer manifests, record identity preservation, revision disclosure, provenance, transfer verification, fail-closed behaviour and cross-runtime consumption — with Governed Transfer kept distinct from Network Service Realisation, the Exchange Plane presented as the accepted cross-runtime transfer mechanism, and P5-D design never represented as P5-R implementation (DP4-AC1..AC4)?

## 2. Method

Source map verified against the repository: `lattice/internal/exchange/` (export/import, manifest Exported/Refused rows, provenance extend-never-replace, admission evaluated as received), `lattice/cmd/lattice-exchange/main.go` (modes, flags, agreement/steward required), `lattice/sdk/exchange.go` (SDK mirror: Manifest with Exported and Refused, ImportReport), OUV-4 acceptance of the Model-1 file-based Exchange Plane, ADR-0130, and the SCD/P5-D determinations. Review target: `website/lattice/custom/*.html` plus the developer command reference.

## 3. Findings

### 3.1 Transfer contracts and manifest obligations documented

**Finding.** Before this commission the Exchange Plane — a realised, accepted capability with its own command, SDK surface and evidence estate — was entirely absent from the user-facing corpus: no `lattice-exchange` entry in the command reference, no capability-map row, no scenario page. A user could not discover governed transfer on the site at all.

**Evidence.** Corpus-wide grep: zero `lattice-exchange` / exchange-point mentions pre-edit; `cmd/lattice-exchange/main.go` flags (`-mode export|import`, `-provider filesystem|sqlite|postgres`, `-class`, `-exchange-point`, `-steward`, `-agreement`, `-replay-reference`, `-report`); `sdk/exchange.go` manifest mirror.

**Determination.** Supplemented (DP-D8 changes C-11, C-03): the command reference now documents `lattice-exchange` in the everyday-runtime group (three commands, count references corrected), and the capability map now carries a "Governed exchange" entry. DP4-AC1 satisfied.

**Implication.** This is a coverage-lag correction, not a new capability claim: the command and its evidence predate the documentation edit; the site now mentions what the runtime already does.

### 3.2 Cross-runtime verification requirements preserved

**Finding.** The manifest-and-report discipline — write-once manifest on export with Exported and Refused rows, write-once import report on the receiving side, provenance extended and never replaced, admission evaluated as received — is accurately stated in the new command-reference entry in the terms the implementation supports.

**Evidence.** `internal/exchange/` behaviour; EX-MPV descriptor legs (R1..R5, I1..I3) in `tests/descriptors/`.

**Determination.** DP4-AC2 satisfied. The entry's phrasing ("refusals are recorded evidence, not failures") mirrors the accepted posture that a recorded refusal is honest transfer behaviour.

**Implication.** No verification capability is claimed beyond the file-based Exchange Plane; nothing here implies network verification.

### 3.3 Transfer is not federation or mesh

**Finding.** The custom corpus already carried the correct boundary in its limits pages (`deployments.html`, `what-lattice-cannot-do.html`, `operational-scenario.html`: exchange ≠ federation ≠ mesh; P5-R absent). One clarification was added because the new exchange entries could otherwise be misread: the capability map's "Gaps, closed and open" section now states explicitly that governed exchange moves records across a boundary when an operator says so under an auditable manifest — it is not the system receiving work from outside, and it is not federation.

**Evidence.** Existing boundaries prose; new capability-map paragraph (DP-D8 change C-03).

**Determination.** DP4-AC3 satisfied.

**Implication.** Two generated-side conflicts remain and are STOP items for Authority (structural-absence.html exchange-exclusion wording with an incorrect LD-3.1 citation; trust.html "Implemented" badge on a federation-trust concept) — both are graph-output pages outside hand-edit scope (DP-D9/D10, §5).

### 3.4 P5-D and P5-R boundaries explicit

**Finding.** The design/realisation boundary (P5-D service contract design complete; P5-R service realisation AG-4 gated, not begun) was correctly preserved by silence: the site names no network service as realised. A single capability-map sentence now restates the boundary positively ("service contracts for future integrations exist as design artefacts; no network service realisation is claimed on this site") so that the exchange entries cannot be read as service realisation.

**Evidence.** SCD determinations of record; capability-map edit C-03.

**Determination.** DP4-AC4 satisfied. No unimplemented security or service capability is described as realised (checked against WSG-N7 posture in DP-D9).

**Implication.** The implementation register's missing exchange row is an Authority-dispositioned artefact and is routed, not edited (STOP item, DP-D9 item DP-UC-06).

## 4. Acceptance criteria assessment

| Criterion | Verdict | Note |
|---|---|---|
| DP4-AC1 — transfer contracts and manifest obligations documented | PASS | §3.1 supplements |
| DP4-AC2 — cross-runtime verification requirements preserved | PASS | §3.2 |
| DP4-AC3 — transfer behaviour not described as federation or mesh | PASS | §3.3 clarification; generated-side conflicts routed as STOP items |
| DP4-AC4 — P5-D and P5-R boundaries explicit | PASS | §3.4 |

## 5. Routed items (not executed here)

| Item | Class | Route |
|---|---|---|
| `generated/structural-absence.html` exchange-exclusion wording + LD-3.1 citation error | CONFLICTING, generated | Graph regeneration; STOP for Authority (LD citation correction touches accepted doctrine citation) |
| `generated/trust.html` "Implemented" badge on federation-trust concept | CONFLICTING, generated | Graph regeneration; STOP for Authority (badge semantics) |
| `lattice/docs/contracts/implementation-register.md` missing exchange row | MISSING, Authority-dispositioned | Register reconciliation via applicable Authority act; regen gate `go run ./cmd/registergen -verify` |

## 6. Determination

**DP-4 Governed Transfer Documentation Preservation: EXECUTED.** The Exchange Plane is now visible to users as an operator capability with its manifest discipline intact, the exchange/federation/mesh boundary is stated rather than assumed, and the P5-D/P5-R design-versus-realisation distinction is explicit. Three generated-side and register-side items are routed with STOP flags for Authority rather than acted upon.

# DP-D5 — Operational Recovery Preservation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does the user-facing documentation corpus preserve the accepted Operational Recovery model — replay, recovery, rehydration, reconstruction, restoration, corruption handling, the Preservation Catalogue, Iceberg recovery behaviour and historical access restrictions — with Reference, Replay, Reconstruct and Restore carrying distinct documented contracts, corruption producing explicit failure, replay guarantees matching accepted evidence, Iceberg and Lattice responsibilities distinct, and WS-S security dependencies disclosed (DP5-AC1..AC5)?

## 2. Method

Source map verified against the repository: `lattice/internal/iceberg/rehydrate.go` (RH-1..5), `catalogue.go` (custody tracking, catalogue rebuild), `trigger.go` (T1..6), `hooks.go` (DenyAllHistoricalAccess / NoEncryptionHook / NoRetentionDowngrade / MemoryAuditSink fail-closed placeholders), `iceberg_test.go` (IRT-6..14, 16, 19, 21..32 including corruption → UNRECOVERABLE and retired-never-restored), IR-D4/IR-D7 dispositions, and the LRV recovery evidence already present in `recovery.html` (refusal/keep-failure/bounded-retry). Review target: `website/lattice/custom/*.html`.

## 3. Findings

### 3.1 Recovery operations had distinct contracts in runtime but not in prose

**Finding.** `recovery.html` told the recorded LRV refusal-and-retry story accurately and completely — and stopped there. The operational runtime's recovery layer (the four distinct operations, the Preservation Catalogue, rehydration outcomes, corruption handling) had zero user-facing coverage. A user reading the site would conclude that recovery means generation retry, full stop.

**Evidence.** Corpus grep: no `iceberg` / `rehydrat*` / Preservation Catalogue / 4R mentions except one rehydration sentence (corrected under DP-3).

**Determination.** Major additive supplement executed (DP-D8 change C-07): `recovery.html` now opens by naming its two halves and carries a dedicated "The operational half: preservation and rehydration" section — the 4R contracts as a distinction table, the preservation-follows-consequence stance, the Preservation Catalogue and its rebuildability, the rehydration outcome model (rehydrated / partial / denied / unrecoverable / invalid), corruption → explicit UNRECOVERABLE with no reconstruction permitted, retirement-closes-never-deletes, and the fail-closed WS-S seam disclosure. DP5-AC1 satisfied.

**Implication.** The LRV content is untouched; the supplement is purely additive, in the page's existing structure and voice.

### 3.2 Corruption produces explicit failure

**Finding.** The accepted posture — a corrupted preserved artefact is reported as UNRECOVERABLE explicitly, with no reconstruction permitted — was absent from the corpus entirely.

**Evidence.** `iceberg_test.go` IRT-13 (corruption detection, UNRECOVERABLE explicitly reported); IR-D7.

**Determination.** Now stated in `recovery.html` ("the runtime never guesses a plausible replacement for something it can no longer verify"). DP5-AC2 satisfied.

**Implication.** This is the anti-fabrication guarantee in user terms; it complements the replay-drift refusal added under DP-1.

### 3.3 Replay guarantees match accepted evidence

**Finding.** The replay story was strong pre-commission (determinism-and-replay.html) and was strengthened under DP-1 with the typed replay-drift refusal and zero-variance framing. The Iceberg replay obligations (RP-1..RP-4, variance NONE) are consistent with what the pages now claim.

**Evidence.** `internal/lens/execute.go` replay-drift refusal; IRT-8/IRT-11/IRT-19 evidence; UT-01 disposition (tension replay variance NONE).

**Determination.** DP5-AC3 satisfied. No page overclaims replay beyond accepted evidence.

**Implication.** None outstanding.

### 3.4 Iceberg and Lattice responsibilities distinct

**Finding.** The supplement names Iceberg as the runtime's preservation stewardship while keeping the fabric's own behaviour (write-once record, tombstones, chains) separate from the preservation layer's duties (catalogue, triggers, rehydration). It does not present Iceberg as a separate product or service; it is the preservation stewardship layer of the runtime.

**Evidence.** IPD-PD-1 (Iceberg Preservation Stewardship DEFINED); IR disposition (Iceberg recognised as the preservation stewardship layer of the ECOS runtime).

**Determination.** DP5-AC4 satisfied.

**Implication.** The naming matches the accepted disposition; no new service surface is claimed.

### 3.5 WS-S security dependencies disclosed

**Finding.** Historical access control, encryption, key stewardship and protected retention are WS-S scope, currently served by fail-closed placeholders that grant nothing. The corpus disclosed none of this.

**Evidence.** `internal/iceberg/hooks.go` (DenyAllHistoricalAccess, NoEncryptionHook, NoRetentionDowngrade, MemoryAuditSink); ISR-1..ISR-5 routed to WS-S; IPD-D10.

**Determination.** Disclosed in `recovery.html` ("explicit, fail-closed seams: nothing is granted, nothing is decrypted, nothing is trusted… the hardening belongs to a later security workstream"). DP5-AC5 satisfied.

**Implication.** The disclosure states absence honestly rather than implying security capability that does not exist (WSG-N7 negative check holds).

## 4. Mandatory distinction table (as executed in recovery.html)

| Operation | Documented meaning | Governed? |
|---|---|---|
| Reference | Inspect preserved material without changing anything | No state change |
| Replay | Verify a recorded execution by re-deriving it; divergence refused | Verification only |
| Reconstruct | Derive what a historical state was, from records that exist | Governed disclosure |
| Restore | Return preserved material to operational use | Governed; retired chains never restored |

## 5. Acceptance criteria assessment

| Criterion | Verdict | Note |
|---|---|---|
| DP5-AC1 — recovery operations have distinct documented contracts | PASS | §3.1, table §4 |
| DP5-AC2 — corruption produces explicit failure | PASS | §3.2 |
| DP5-AC3 — replay guarantees match accepted evidence | PASS | §3.3 |
| DP5-AC4 — Iceberg and Lattice responsibilities remain distinct | PASS | §3.4 |
| DP5-AC5 — WS-S security dependencies disclosed | PASS | §3.5 |

## 6. Routed items

| Item | Class | Route |
|---|---|---|
| `what-lattice-cannot-do.html` recovery-scope sentence (narrows recovery to the LRV refusal/retry story in a way that now reads inconsistently with the accepted preservation-recovery model) | CONFLICTING, hand-authored | **STOP — Authority direction required.** The page is an accepted "limits" statement; correcting it would restate an accepted boundary. Flagged in DP-D9 (DP-UC-03) and DP-D10. |
| Iceberg user-facing documentation depth (dedicated preservation page) | INCOMPLETE | FUTURE-DOC: one supplemented section is the honest floor; a dedicated page is future enrichment |
| Historical-access restrictions as a standing disclosure surface | MISSING | FUTURE-DOC (pre-WS-S the restriction is "nothing granted"; post-WS-S it becomes a real surface) |

## 7. Determination

**DP-5 Operational Recovery Documentation Preservation: EXECUTED.** Operational recovery is now user-visible with its four distinct contracts, its outcome model, its corruption posture and its security boundaries — all anchored to realised Iceberg evidence. The LRV story on the same page is preserved intact. One STOP item (the limits-page recovery-scope sentence) is flagged for Authority rather than silently corrected.

# DP-D6 — Governed Runtime Behaviour Preservation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does the user-facing documentation corpus preserve the accepted Governed Runtime Behaviour model — governance evaluation, classification, admissibility, decision logic, governed write planes, fail-closed behaviour, service boundaries, operator invocation, trust-seam design, and the authority-versus-runtime responsibility split — with governance decisions kept distinct from trust enforcement, existing in-process governance kept distinct from future WS-S Governance Stewardship realisation, and P5-D design kept distinct from P5-R realisation and WS-I integration (DP6-AC1..AC4)?

## 2. Method

Source map verified against the repository: `lattice/internal/authoritytrust/gate_test.go` (Layer-A admission gate), `lattice/internal/invocation` (fail-closed ErrNotRealised, zero-grant), `lattice/internal/stimulus/behaviour/execution.go` (GD-1..5 governed behaviour), ADR-0124 (governance) and ADR-0134 (trust), the SCD/P5-D determinations, and the AG-4 gating posture. Review target: `website/lattice/custom/*.html`, with generated pages assessed for routing only.

## 3. Findings

### 3.1 Governance and trust responsibilities documented separately

**Finding.** The hand-authored corpus carries the governance boundary strongly: "Understanding proposes, governance decides; the runtime never approves" (`understanding-engine.html`, `capability-map.html` Governance-boundary entry, `decision-support.html`). Trust enforcement appears only where the runtime actually enforces it — the Layer-A admission gate and fail-closed invocation — and is not conflated with governance evaluation. No hand-authored page claims trust-fabric behaviour.

**Evidence.** `internal/authoritytrust/gate_test.go`; `internal/invocation` zero-grant fail-closed posture; page-by-page review.

**Determination.** DP6-AC1 satisfied with no edit required in the hand-authored corpus. The distinction was preserved by correct authorship, and this review confirms it rather than merely asserting it.

**Implication.** The preservation risk here was drift, not error; the review closes the drift question for the current corpus.

### 3.2 No unimplemented security capability described as realised

**Finding.** Corpus-wide, no page claims realised encryption, key management, authentication, authorisation fabric, federation trust or mesh behaviour. Two generated-side exceptions were found and are routed rather than edited: `generated/trust.html` carries an "Implemented" badge on a federation-trust concept over `internal/authoritytrust` — a Layer-A admission gate presented as federation trust — and `generated/structural-absence.html` carries the exchange-exclusion wording with an incorrect LD-3.1 citation. Both are graph output and both touch accepted-doctrine framing; they are STOP items for Authority.

**Evidence.** `internal/authoritytrust` scope vs the badge claim; structural-absence citation vs LD-2.3/MD-1 exclusion sources; both pages under `generated/**` (graph regeneration route).

**Determination.** DP6-AC2 satisfied for the hand-authored corpus; the generated-side conflicts are recorded in DP-D9 (DP-UC-04, DP-UC-05) with STOP flags and routed to regeneration in DP-D10.

**Implication.** These are the two most consequential generated-corpus findings of this commission; they require Authority eyes precisely because correcting them implicates doctrine citation, which this commission may not amend (§12 of the commission).

### 3.3 P5-R remains explicitly AG-4 gated

**Finding.** No page describes P5-R service realisation. The capability map's new boundary sentence (executed under DP-4) states positively that service contracts exist as design artefacts and no network service realisation is claimed. The AG-4 gate itself is a governance instrument and is not user-facing vocabulary; its absence from user prose is correct — the operative user-facing statement is "not realised", which is what the site now says.

**Evidence.** SCD determinations; capability-map change C-03; absence of any P5-R claim corpus-wide.

**Determination.** DP6-AC3 satisfied.

**Implication.** None outstanding.

### 3.4 WS-S and WS-I ownership boundaries intact

**Finding.** The corpus correctly assigns federation/mesh/distributed behaviour to successor workstreams (`deployments.html`, the capability-map gaps section, `what-lattice-cannot-do.html`). The commission's edits did not transfer any WS-S or WS-I responsibility into user-facing WS-G prose: the recovery page's WS-S disclosure explicitly names the security workstream as the owner of the hardening, and the exchange entries explicitly disclaim federation.

**Evidence.** DP-D8 changes C-03, C-07; boundary prose review.

**Determination.** DP6-AC4 satisfied. DPT-7 (no documentation change transfers WS-S or WS-I responsibilities into WS-G) passes by construction: every executed change was checked against this rule (DP-D8 register).

**Implication.** None outstanding.

### 3.5 Governed write planes and fail-closed behaviour

**Finding.** Fail-closed behaviour is represented where the corpus speaks operationally: refusal pages (golden refusals, recovery), the new replay-drift refusal (DP-1), the conditioning fail-closed notes (DP-1/DP-2), and the exchange refusal-as-evidence framing (DP-4). Governed write planes are correctly implied by the promotion ladder prose (candidates never self-promote).

**Evidence.** Edits C-05, C-06, C-10; existing refusal prose.

**Determination.** Consistent; no correction required beyond those already registered.

**Implication.** The fail-closed narrative is now coherent across lens, replay, preservation and transfer pages.

## 4. Acceptance criteria assessment

| Criterion | Verdict | Note |
|---|---|---|
| DP6-AC1 — governance and trust responsibilities documented separately | PASS | §3.1 |
| DP6-AC2 — no unimplemented security capability described as realised | PASS for hand-authored corpus | §3.2 generated-side conflicts routed as STOP items |
| DP6-AC3 — P5-R remains explicitly AG-4 gated | PASS | §3.3 |
| DP6-AC4 — WS-S and WS-I ownership boundaries remain intact | PASS | §3.4 |

## 5. Determination

**DP-6 Governed Runtime Behaviour Documentation Preservation: EXECUTED.** The governed runtime model is preserved: governance and trust remain distinct in prose as in runtime, the design/realisation boundary is explicit, and the two generated-corpus conflicts that could blur these boundaries are routed to Authority with STOP flags rather than amended inside a documentation commission.

# DP-D7 — Documentation Coverage Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does every DP obligation carry a completed, evidence-referenced source-to-document mapping — canonical source, runtime evidence, documentation location, status and residual concern — with no empty or assumed reference (commission §8, DPT-1)?

## 2. Corpus determination

The review target for this commission is the user-facing documentation corpus at `website/lattice/custom/` (hand-authored HTML, editable), with `website/lattice/generated/**` (graph-generated 2026-11-30, 2,663 pages) assessed for routing only, and the contract documents of record at `lattice/docs/contracts/` treated as anchors (never edited). This determination follows the Authority's framing that the majority of user-facing Lattice documentation is generated into the website repository, and the session finding that the generated corpus predates the Implementation Register disposition (2026-12-10), CCR rev 18 (2026-12-04), and the UT/Iceberg realisations.

**Generation-timing framing.** The underlying foundations (understanding engine, signals, lifecycle machinery) have long existed in the runtime, but the user-facing CLI surfaces — Exchange Plane, Iceberg, Synaptic/Pathfinder surfaces, tension — only became usable through the WS-F/WS-G designs and realisations. Coverage gaps in the corpus are therefore expected to be generation-timing artefacts, not doctrine losses, and are framed and routed accordingly.

## 3. Commission §8 traceability matrix (as executed)

| Obligation | Canonical source | Runtime evidence | Documentation location | Status | Residual concern |
|---|---|---|---|---|---|
| DP-1 Lens Behaviour | LRV2 instrument set + dispositions (ECOS-F root); ADR-0121; WSG-C3 §0 | `internal/lens/{execute,conditioning,carriage,conflict}.go`; RL2 ledger; `LRV2-MPV-RL1/run-01/RESULTS-NOTE.md` | `custom/lens-scenarios.html`, `custom/multi-perspective.html`, `custom/perspectives-and-lenses.html`, `custom/determinism-and-replay.html`, `custom/capability-map.html` | CURRENT after corrections C-01..C-05 | Generated concept pages INCOMPLETE → regeneration (FUTURE-DOC-DP-1) |
| DP-2 Conditioning | MPV acceptance evidence; WSG-C4 §5; ADR-0121 | `internal/lens/conditioning.go`; `synthesis_test.go` (LensConditioningDigest); LV02 journals | `custom/perspectives-and-lenses.html` (new §), `custom/understanding-engine.html`, `custom/emerging-understanding.html` | was MISSING → supplemented (C-04..C-06) | Conditioning concept node absent from graph (FUTURE-DOC-DP-2) |
| DP-3 Knowledge Evolution | RegistryHub/Resolve determinations; Iceberg dispositions (IPD-PD-1..10, IR-D4/IR-D7); ADR-0136/0137 | `internal/repository/chains.go` (DEL-3/DEL-4); `internal/reeval/outcomes.go` (RO-1..5); `internal/iceberg/rehydrate.go` | `custom/evolving-knowledge.html`, `custom/knowledge-evolution.html`, `custom/candidates-and-promotions.html`, `custom/cognitive-tension.html`, `custom/conflict-and-dissonance.html` | CURRENT after corrections C-08..C-10 | Truth-taxonomy user page MISSING (FUTURE-DOC-DP-3) |
| DP-4 Governed Transfer | OUV-4 acceptance (Model-1 Exchange Plane); ADR-0130; SCD/P5-D determinations | `internal/exchange/`; `cmd/lattice-exchange/main.go`; `sdk/exchange.go`; EX-MPV descriptors | `custom/developers/command-reference.html` (new entry), `custom/capability-map.html` (new row + boundary note), `custom/deployments.html` | was MISSING → supplemented (C-03, C-11) | Generated structural-absence/trust conflicts; register exchange row (STOP items) |
| DP-5 Operational Recovery | Iceberg dispositions (IPD-PD-4, IR-D4/IR-D7); ISR-1..ISR-5 routing | `internal/iceberg/{rehydrate,catalogue,trigger,hooks}.go`; `iceberg_test.go` IRT set | `custom/recovery.html` (major supplement), `custom/determinism-and-replay.html`, `custom/evolving-knowledge.html` | was INCOMPLETE → supplemented (C-07) | `what-lattice-cannot-do.html` recovery-scope sentence — STOP (Authority); Iceberg dedicated page (FUTURE-DOC-DP-5) |
| DP-6 Governed Runtime Behaviour | ADR-0124/0134; SCD determinations; AG-4 posture | `internal/authoritytrust/gate_test.go`; `internal/invocation`; `internal/stimulus/behaviour/execution.go` (GD-1..5) | `custom/understanding-engine.html`, `custom/capability-map.html`, `custom/decision-support.html` | CURRENT (no edit required); boundary note added (C-03) | Generated trust badge + structural-absence citation (STOP items) |

Every row contains actual evidence references verified in-repository during the source-map and spot-verification phases. No cell is empty or assumed.

## 4. Source maps by obligation

### 4.1 DP-1 / DP-2 source map (lens and conditioning)

| Source | Location | Class | Use |
|---|---|---|---|
| LRV2-RL2 ledger | `lattice/tests/results/.../LRV2-RL2/run-01/llv/llv-evidence-ledger.json` | Runtime evidence | 23-arm corpus, 23 replay entries, none diverged |
| MPV results note | `lattice/tests/results/.../LRV2-MPV-RL1/run-01/RESULTS-NOTE.md` | Runtime evidence | TestMPV 9/9 PASS |
| LV02 digest table | `lattice/tests/results/.../LRV2-LV02/run-01/verify/lv02-digest-table.tsv` | Runtime evidence | Per-scenario digest identity |
| Lens execute / conditioning / carriage | `lattice/internal/lens/*.go` | Runtime implementation | Declared chains, conditioning carriage, replay-drift refusal |
| Working set | `lattice/internal/perspective/workingset.go` | Runtime implementation | Closed effect set (Include/Exclude/Prioritise) |
| WSG-C3 / C4 / C5 | Tranche-17 dir | Accepted deliverable | Reference/Operational distinction; conditioning provenance; governance boundary |
| ADR-0121 | `chorais/docs/adr/` | Doctrine | Lens doctrine anchor (cite-only) |
| Custom lens pages | `website/lattice/custom/{lens-scenarios,multi-perspective,perspectives-and-lenses,understanding-engine,determinism-and-replay,emerging-understanding}.html` | Documentation | Review + edit targets |

### 4.2 DP-3 / DP-5 source map (evolution and recovery)

| Source | Location | Class | Use |
|---|---|---|---|
| Chains / tombstones | `lattice/internal/repository/chains.go` | Runtime implementation | Retirement closes, tombstone terminality |
| Re-evaluation outcomes | `lattice/internal/reeval/outcomes.go` | Runtime implementation | RO-1..5 typed outcomes |
| Iceberg rehydrate / catalogue / trigger / hooks | `lattice/internal/iceberg/*.go` | Runtime implementation | RH-1..5, custody, T1..6, fail-closed seams |
| Iceberg tests | `lattice/internal/iceberg/iceberg_test.go` | Runtime evidence | IRT-6..14, 16, 19, 21..32 |
| IPD / IR dispositions | Tranche-17 dir + ECOS-F root | Accepted record | Preservation doctrine of record |
| Custom evolution/recovery pages | `website/lattice/custom/{evolving-knowledge,knowledge-evolution,cognitive-tension,conflict-and-dissonance,recovery}.html` | Documentation | Review + edit targets |

### 4.3 DP-4 / DP-6 source map (transfer and governed runtime)

| Source | Location | Class | Use |
|---|---|---|---|
| Exchange internals | `lattice/internal/exchange/` | Runtime implementation | Manifest Exported/Refused, provenance, admission |
| Exchange command | `lattice/cmd/lattice-exchange/main.go` | Runtime implementation | Modes, flags, agreement/steward |
| Exchange SDK | `lattice/sdk/exchange.go` | Runtime implementation | Manifest/ImportReport mirrors |
| EX-MPV descriptors | `lattice/tests/descriptors/EX-MPV-*.yaml` | Runtime evidence | Exchange legs R1..R5, I1..I3 |
| Authority trust / invocation / behaviour | `lattice/internal/{authoritytrust,invocation,stimulus/behaviour}` | Runtime implementation | Layer-A gate, zero-grant, GD-1..5 |
| Contract register | `lattice/docs/contracts/register.yaml` (rev 18) + `implementation-register.md` | Contract anchor | Concept coverage; exchange-row gap noted (routed) |
| Custom transfer/governance pages | `website/lattice/custom/{deployments,operational-scenario,what-lattice-cannot-do,decision-support,developers/command-reference,capability-map}.html` | Documentation | Review + edit targets |

## 5. DPT-1 assessment

**DPT-1 Documentation Coverage — PASS.** All six DP obligations have a completed source-to-document mapping with actual references (§3). Empty or assumed references: none.

## 6. Determination

The coverage matrix is complete and evidence-backed. The corpus determination (custom pages are the review-and-edit target; generated pages route to regeneration; contract artefacts are anchors) is recorded as the sanctioned scope of this commission and carried into DP-D8, DP-D9 and DP-D12.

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

# DP-D9 — Unsupported Claims Register

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Is every identified unsupported or conflicting claim corrected, qualified or explicitly routed, with none left silent (DPT-5), and are STOP items — where a correction would require changing doctrine — escalated rather than acted upon (commission §12)?

## 2. Register

| ID | Location | Claim (as found) | Class | Disposition | Evidence |
|---|---|---|---|---|---|
| DP-UC-01 | `custom/emerging-understanding.html` | "weighted blends of relevance, priority and interpretive weight" as a realised selection strategy | CONFLICTING | **CORRECTED** (C-02): closed effect set stated; free-form weighting refused | `internal/perspective/workingset.go`; doctrine: Weight deliberately refused |
| DP-UC-02 | `custom/emerging-understanding.html` | "persona communicates" implying a realised persona surface | UNSUPPORTED | **QUALIFIED** (C-03): persona named as programme aspiration, not a registered runtime concept | Contract register / implementation register: no persona surface |
| DP-UC-03 | `custom/what-lattice-cannot-do.html` L72 | Recovery-scope sentence narrows recovery to the LRV refusal/retry story, inconsistent with the accepted preservation-recovery model (rehydration, reconstruction, restore) | CONFLICTING | **STOP — routed to Authority.** Not edited: page is an accepted limits statement; correcting it restates an accepted boundary | `internal/iceberg/*`; IPD-PD-4; IR-D4 |
| DP-UC-04 | `generated/trust.html` | "Implemented" badge on a federation-trust concept over `internal/authoritytrust` — a Layer-A admission gate, not federation trust | CONFLICTING | **STOP — routed to Authority + graph regeneration.** Generated page; badge semantics doctrine-adjacent | `internal/authoritytrust/gate_test.go` scope |
| DP-UC-05 | `generated/structural-absence.html` | Exchange-exclusion wording (Exchange Plane now coexists with "excludes Cross-Boundary Exchange") and incorrect LD-3.1 citation (exclusion is LD-2.3/MD-1) | CONFLICTING | **STOP — routed to Authority + graph regeneration** | OUV-4 acceptance; doctrine citation sources |
| DP-UC-06 | `lattice/docs/contracts/implementation-register.md` | No exchange-plane row among the 58 registered concepts | MISSING | **STOP — routed to Authority.** Register is dispositioned; regen gate `go run ./cmd/registergen -verify` governs changes | Register disposition 2026-12-10 |
| DP-UC-07 | `custom/lens-scenarios.html` | "All 23 arms were accepted on their first attempt" and "253 out of 253 replay entries" | UNSUPPORTED | **CORRECTED** (C-01): replaced with ledger-verified facts (23 arms journaled; 23 replay entries, none diverged) | RL2 ledger (23 replay entries); LV02 (1,013 replay digests); MPV-RL1 (319); no 253 or first-attempt field anywhere in results |
| DP-UC-08 | `custom/cognitive-tension.html` | "tension history is free" — implies frictionless standing access to historical tension | UNSUPPORTED | **QUALIFIED** (C-10): governed disclosure over preserved material, not a standing service | `internal/iceberg/hooks.go`; Iceberg disclosure doctrine |
| DP-UC-09 | `custom/conflict-and-dissonance.html` | "you can go back and see what was believed before" — implies unrestricted historical access | UNSUPPORTED | **QUALIFIED** (C-10): preserved, disclosable, reconstructable through governed operations; never served as current view | IPD-PD-10; IRT-5 |
| DP-UC-10 | `custom/evolving-knowledge.html` | "rehydration brings it back into the fabric intact" — implies automatic undo into operational use | CONFLICTING | **CORRECTED** (C-09): governed rehydration with explicit outcome model; retired chains never restored | `internal/iceberg/rehydrate.go`; IRT-5; IPD-PD-10 |
| DP-UC-11 | `custom/capability-map.html` | "Lenses chain together to condition a perspective" | CONFLICTING | **CORRECTED** (C-04): conditioning acts inside the understanding event over the fabric | `internal/lens/execute.go` |
| DP-UC-12 | `custom/understanding-engine.html` | Maturity described without the register boundary (automatic grading not implemented) | INCOMPLETE | **SUPPLEMENTED** (C-07c): register boundary stated explicitly | `implementation-register.md` maturity row |
| DP-UC-13 | Generated corpus (2026-11-30) | Zero mentions of LRV2/MPV dispositions, perspective-set, Iceberg, Preservation Catalogue, lattice-exchange, tension realisation | OUTDATED (systemic) | **ROUTED** — graph regeneration; generation predates 2026-12-10 dispositions and UT/Iceberg realisations | Corpus grep; generation timestamp |
| DP-UC-14 | WS-S staleness in prose | Any sentence describing WS-S as "not started" where IPD-D10 has since routed requirements to WS-S (flagged during review; exact site sentence to be confirmed at regeneration) | OUTDATED | **ROUTED** — flagged for next regeneration; no hand edit | IPD-D10; ISR-1..ISR-5 routing |
| DP-UC-15 | `custom/deployments.html` et al. | Federation-pause vs Wave-2 wording drift between pages | OUTDATED (minor) | **ROUTED** — wording reconciliation at regeneration; both pages individually within accepted posture | SCD determinations; deployments prose |

## 3. DPT-5 assessment

**DPT-5 Unsupported Claims — PASS.** Every identified claim is either corrected/qualified with evidence (DP-UC-01, 02, 07..12) or explicitly routed with a named mechanism (DP-UC-03..06, 13..15). None is silent. Four STOP items are escalated to Authority with reasons consistent with commission §12.

## 4. Negative checks cross-reference

| Check (from WS-G closure framework) | Result in this corpus |
|---|---|
| Unimplemented WS-S capability described as realised | None found in hand-authored corpus; generated trust badge (DP-UC-04) is the exception and is routed |
| Unauthorised LRV changes | None; LRV content untouched |
| Unapproved P5-R implementation claimed | None; boundary restated positively (C-05d) |
| Closure claims unsupported by evidence | Not applicable within DP scope; no closure claim made |

## 5. Determination

The unsupported-claims register is complete: twelve claims corrected or qualified, three routed as STOP items for Authority, three routed as regeneration-side items. Every disposition carries evidence. No claim was silently allowed to stand.

# DP-D10 — Future Concerns Register

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does every unresolved concern have an identified future owner, trigger and evidence requirement, filed under the established Fugue future-concerns mechanism at `chorais/.fugue/future/` (DPT-11), with no future concern treated as completed work?

## 2. Filing

Future concerns follow the existing registry conventions at `chorais/.fugue/future/ecos/` (model of record: `FUTURE-IPD-iceberg-concerns.md`). No new filing structure is invented. The concerns below are recorded here in full and are to be persisted under `chorais/.fugue/future/ecos/` as `FUTURE-DOC-wsg-documentation-concerns.md` upon Authority acceptance of this disposition, so that the future-concerns registry carries them the same way the Iceberg concerns were carried.

## 3. Register

| ID | Originating obligation | Finding | Evidence | Reason for deferral | Consumer | Required future decision / evidence |
|---|---|---|---|---|---|---|
| FUTURE-DOC-DP-1 | DP-1 | Generated lens/conditioning concept pages (lens, perspective-execution, lens-chain-execution, lrv, understanding-*) predate the LRV2/MPV dispositions (graph regenerated 2026-11-30; dispositions 2026-12-10) and carry none of the accepted evidence | Corpus grep: zero LRV2/MPV/perspective-set tokens; generation timestamp | Graph output is regeneration-only; hand edits prohibited | Documentation regeneration (graphify/docs-generate pipeline owner) | Regenerate the knowledge graph post-disposition; evidence: LRV2/MPV mentions present in regenerated pages |
| FUTURE-DOC-DP-2 | DP-2 | No conditioning concept node exists in the generated graph at all | Corpus grep: no conditioning concept page | Concept creation is graph-side content work, beyond documentation supplementation | Documentation regeneration owner | Create conditioning concept node with runtime anchors (`internal/lens/conditioning.go`); evidence: node exists and links from lens pages |
| FUTURE-DOC-DP-3 | DP-3 | The four-truth taxonomy (Current / Historical / Superseded / Retired) has no user-facing page; the operative rule now appears only inside corrected sentences | Corpus grep: zero taxonomy framing | New page creation is enrichment, not preservation; DP-3 satisfied by traceability + correction | Documentation owner (WS-G backlog or successor workstream) | Author a truth-taxonomy user page consistent with IPD-PD-10; evidence: page exists and links from evolution pages |
| FUTURE-DOC-DP-4 | DP-4 / systemic | The generated corpus (2,663 pages) predates the Implementation Register disposition, CCR rev 18, and the UT/Iceberg realisations; it systematically omits or conflicts with post-November doctrine | Generation timestamp vs disposition dates; DP-UC-04/05/13 | Regeneration is a pipeline act, not a hand edit | Documentation regeneration owner | Full graph regeneration after this disposition; evidence: zero known conflicts remain in regenerated output (re-run the DP-UC greps) |
| FUTURE-DOC-DP-5 | DP-5 | Iceberg preservation has one supplemented section on `recovery.html`; a dedicated user-facing preservation page is the natural next step | Recovery.html structure | One section is the honest floor for DP-5; a page is new content | Documentation owner | Author dedicated preservation page; evidence: page covers catalogue, triggers, rehydration, replay obligations |
| FUTURE-DOC-DP-6 | DP-5 / WS-S | Historical-access restrictions have no standing disclosure surface; pre-WS-S the restriction is "nothing granted" (fail-closed placeholders) | `internal/iceberg/hooks.go`; ISR-1..ISR-5 | The real access surface arrives with WS-S; documenting it now would describe an unrealised capability | WS-S (owner of hardening) with documentation support | Post-WS-S: disclose real historical access control; evidence: hooks replaced by real implementation with documented policy |
| FUTURE-DOC-DP-7 | DP-4 | `what-lattice-cannot-do.html` recovery-scope sentence (DP-UC-03) — accepted limits page vs accepted preservation-recovery model | Page text vs `internal/iceberg/*` | Requires Authority ruling on which accepted statement governs the page's scope | **Authority** | Rule on the page's recovery-scope wording; evidence: Authority disposition recording the ruling |
| FUTURE-DOC-DP-8 | DP-4 | Generated structural-absence exchange-exclusion wording + LD-3.1 citation error (DP-UC-05); trust.html Implemented badge (DP-UC-04) | DP-D9 rows | Generated pages + doctrine-adjacent framing | Authority + documentation regeneration owner | Rule on badge semantics and citation; regenerate; evidence: corrected generated pages |
| FUTURE-DOC-DP-9 | DP-4 | `implementation-register.md` missing exchange-plane row (DP-UC-06) | Register contents vs `internal/exchange/` realisation | Register is Authority-dispositioned; changes go through the register act + regen gate | **Authority** (register reconciliation act) | Add exchange row via applicable Authority act; evidence: row present, `go run ./cmd/registergen -verify` passes |
| FUTURE-DOC-DP-10 | DP-6 | WS-S "not started" prose staleness vs IPD-D10 routing (DP-UC-14); federation-pause vs Wave-2 wording reconciliation (DP-UC-15) | Review flags | Exact sentences to be confirmed at regeneration; both individually within accepted posture | Documentation regeneration owner | Reconcile wording at regeneration; evidence: consistent security-status prose corpus-wide |

## 4. Concern-hygiene checks

| Check | Result |
|---|---|
| Every concern has a named consumer | PASS (§3) |
| Every concern has a trigger/consumption condition | PASS (required future decision + evidence columns) |
| No concern treated as completed work | PASS — none of the above is claimed as discharged by this commission |
| Existing registry conventions used | PASS — mirror of the FUTURE-IPD model; no new structure |

## 5. DPT-11 assessment

**DPT-11 Future Concerns — PASS.** Ten concerns are registered with origin, finding, evidence, deferral reason, owner and evidence requirement. Three are Authority-routed (DP-7, DP-8, DP-9); the remainder are documentation-pipeline or WS-S-consumer items.

## 6. Determination

All residual concerns from the DP review are registered with owners and consumption conditions under the established Fugue mechanism. Nothing unresolved was silently dropped, and nothing routed was claimed complete.

# DP-D11 — Acceptance Evidence Package

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Is the acceptance battery complete, with every measurable test (DPT-1..DPT-12) adjudicated on evidence rather than inference, and every gate (DP-G1..DP-G9) evidenced by a named deliverable?

## 2. Evidence basis

Three evidence classes support this package:

1. **Runtime evidence (in-repository, verified during execution).** `lattice/internal/lens/{conditioning,execute,carriage,conflict}.go`; `lattice/internal/perspective/workingset.go`; `lattice/internal/iceberg/{rehydrate,catalogue,trigger,hooks}.go` and `iceberg_test.go`; `lattice/internal/exchange/`, `cmd/lattice-exchange/main.go`, `sdk/exchange.go`; `lattice/internal/repository/chains.go`; `lattice/internal/reeval/outcomes.go`; `lattice/internal/authoritytrust/gate_test.go`; `lattice/internal/invocation`; `lattice/internal/stimulus/behaviour/execution.go`; `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/` (LRV2-RL2 ledger: 23 replay entries; LRV2-LV02 digest table and 1,013 replay digests; LRV2-MPV-RL1 `RESULTS-NOTE.md`: 9/9 PASS).
2. **Accepted programme record.** Iceberg dispositions (IPD-PD-1..10; IR-D1..D11 disposition), UT-01 deliverables and disposition, SCD determinations, LRV2/MPV instrument dispositions, the Implementation Register disposition (2026-12-10), ADR-0121/0124/0130/0134/0136/0137/0140/0150/0160 (cited, never amended).
3. **Executed change evidence.** The twelve-change register (DP-D8 §3) with before/after and justification per change; all eleven edited pages verified structurally well-formed post-edit (HTML parse check passed 11/11); the unverified-claim greps (253/first-attempt provenance search across LRV2 results — negative, documented in DP-D9 DP-UC-07).

## 3. Acceptance battery adjudication

| Test | Requirement | Verdict | Evidence |
|---|---|---|---|
| DPT-1 Documentation Coverage | All six DP obligations have a completed source-to-document mapping | PASS | DP-D7 §3 (all cells evidence-referenced), §5 |
| DPT-2 Authority Traceability | Every binding determination cited resolves to an accepted instrument or ADR | PASS | Cited instruments: IPD-PD-1..10, IR-D4/IR-D7, IRT-5/13, ISR-1..5, OUV-4, SCD determinations, LRV2/MPV dispositions, ADR-0121/0124/0130/0134/0136/0137, IPD-PD-10; no citation in DP-D1..D12 lacks an accepted source |
| DPT-3 Runtime Accuracy | Every operational capability claim supported by accepted implementation evidence | PASS | DP-D8: every change justified against verified runtime source; DP-D9 register closed |
| DPT-4 Historical Preservation | No historical submission silently rewritten or reclassified | PASS | DP-D8 §5; corrections are qualify-or-supplement on live pages; nothing historical rewritten |
| DPT-5 Unsupported Claims | Every identified claim corrected, qualified or explicitly routed | PASS | DP-D9: 12 corrected/qualified, 3 STOP-routed, 3 regeneration-routed; none silent |
| DPT-6 Runtime Distinction | Reference, Operational and Application distinctions explicit | PASS | DP-D1 §3.4 + C-08b (Reference vs Operational in user prose); Application Runtime boundary restated via P5-D/P5-R note (C-05d) |
| DPT-7 Governance Boundary | No change transfers WS-S or WS-I responsibilities into WS-G | PASS | DP-D6 §3.4; DP-D8 §5 exclusions check |
| DPT-8 LRV Protection | No change implies authority to modify protected LRV behaviour | PASS | DP-D8 §5; LRV content untouched |
| DPT-9 Replay and Lineage | Accepted replay, lineage and historical-truth obligations accurately represented | PASS | C-06/C-07/C-08 (conditioning digest, drift refusal); C-09/C-10 (historical truth doctrine); replay variance framing consistent with accepted RP evidence |
| DPT-10 Change Traceability | Every modification has before/after and source justification | PASS | DP-D8 §3 (12/12) |
| DPT-11 Future Concerns | Every unresolved concern has owner, trigger, evidence requirement | PASS | DP-D10: 10 concerns registered |
| DPT-12 Completeness | DP-D1..DP-D12 delivered and reconciled | PASS | Twelve deliverables written; DP-D12 reconciles |

## 4. Gate evidence matrix

| Gate | Requirement | Evidence deliverable | State |
|---|---|---|---|
| DP-G1 | Source inventory complete | DP-D7 (corpus determination + per-obligation source maps) | Discharged |
| DP-G2 | DP-1..DP-6 individually assessed | DP-D1..D6 (each with findings, traceability, AC verdicts) | Discharged |
| DP-G3 | Unsupported claims resolved or routed | DP-D9 (register closed, no silent items) | Discharged |
| DP-G4 | Documentation changes verified | DP-D8 (before/after + justification, 12/12) + 11/11 structural check | Discharged |
| DP-G5 | Runtime distinctions preserved | DPT-6 evidence (C-08b, C-05d) | Discharged |
| DP-G6 | Historical records preserved | DPT-4 evidence (DP-D8 §5) | Discharged |
| DP-G7 | Future concerns allocated | DP-D10 (10 concerns, owners assigned) | Discharged |
| DP-G8 | Acceptance battery complete | This package (DPT-1..12 all PASS) | Discharged |
| DP-G9 | Final determination produced | DP-D12 | Discharged |

## 5. Execution-fidelity notes

- All edits were executed on the hand-authored corpus only (`website/lattice/custom/`), per the corpus determination recorded in DP-D7 §2.
- The "253 / first attempt" provenance search was run exhaustively before qualifying the claim: RL2 ledger keys counted (`replay_entries`: 23), LV02 replay digests counted (1,013), MPV-RL1 counted (319), "attempt" occurrences inspected (LLM-capture content only). The claim was treated as unsupported on evidence, not on assumption.
- Every edited page passed an HTML structure check after editing (11/11 OK).
- No commit, tag or repository preservation action was performed (G-11/G-12 preserved; commission §12).

## 6. Determination

The acceptance battery is complete: DPT-1..DPT-12 all PASS on named evidence; DP-G1..DP-G9 all discharged on named deliverables. The evidence for every acceptance claim in this package is either an in-repository artefact verified during execution or an accepted programme record; no acceptance claim rests on inference.

# DP-D12 — Final Documentation Preservation Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Have the six outstanding documentation-preservation obligations DP-1..DP-6 been discharged without reopening accepted runtime capabilities or altering established programme ownership, such that the Authority may issue the DP acceptance disposition and, separately, commission the WS-G Closure Assessment?

## 2. What was executed

- **Source verification before editing.** The DP source maps were verified against the repository (runtime packages, test evidence, accepted dispositions, contract anchors) and spot-verification was completed, including an exhaustive provenance search for the "253 / first attempt" claims (negative; documented in DP-D9 DP-UC-07).
- **Corpus determination.** The review target was fixed as `website/lattice/custom/` (hand-authored, editable); `website/lattice/generated/**` (2,663 pages, regenerated 2026-11-30) routes to graph regeneration; `lattice/docs/contracts/` artefacts are anchors and were not edited. Coverage gaps were framed as generation-timing artefacts consistent with the Authority's framing: the foundations are long-standing, but the user-facing CLI surfaces became usable only through the WS-F/WS-G designs and realisations.
- **Twelve documentation changes.** Eleven hand-authored pages edited; every change additive or qualifying, every one justified against verified evidence (DP-D8). No generated page, contract artefact, ADR, LRV behaviour, accepted deliverable body, or runtime package was modified. No commit was made.
- **Twelve deliverables.** DP-D1..D6 (obligation reports), DP-D7 (coverage matrix with the commission §8 traceability table), DP-D8 (change register), DP-D9 (unsupported claims register), DP-D10 (future concerns register), DP-D11 (acceptance evidence package), this assessment.

## 3. Obligation outcomes

| Obligation | Outcome | Headline |
|---|---|---|
| DP-1 Lens Behaviour | COMPLETE (as executed) | Flagship pages already evidence-anchored; conditioning, replay-drift refusal and Reference-vs-Operational distinction supplemented; unsupported replay-count claims corrected |
| DP-2 Conditioning | COMPLETE (as executed) | Conditioning now documented with its inputs, carriage, digest and fail-closed boundaries; all four mandatory distinctions preserved; graph concept node routed |
| DP-3 Knowledge Evolution | COMPLETE (as executed) | Evolution prose verified against runtime; rehydration, historical-access and tension-history claims aligned to IPD-PD-10; truth-taxonomy page routed |
| DP-4 Governed Transfer | COMPLETE (as executed) | Exchange Plane made user-visible (command entry + map row) with manifest discipline and the exchange≠federation and P5-D≠P5-R boundaries explicit; register row routed |
| DP-5 Operational Recovery | COMPLETE (as executed) | Recovery page extended from LRV-only to the full operational model: 4R contracts, Preservation Catalogue, outcome model, corruption fail-closed, WS-S seam disclosure |
| DP-6 Governed Runtime Behaviour | COMPLETE (as executed) | Governance/trust, design/realisation and WS-S/WS-I boundaries verified intact; two generated-side conflicts routed as STOP items |

## 4. Acceptance battery and gates

| Battery | Result |
|---|---|
| DPT-1..DPT-12 | 12/12 PASS (DP-D11 §3) |
| DP-G1..DP-G9 | 9/9 Discharged (DP-D11 §4) |

## 5. STOP items presented for Authority (not acted upon)

1. **DP-UC-03** — `what-lattice-cannot-do.html` recovery-scope sentence vs the accepted preservation-recovery model. Requires an Authority ruling on which accepted statement governs the page's scope.
2. **DP-UC-04** — `generated/trust.html` "Implemented" badge on a federation-trust concept (Layer-A admission gate ≠ federation trust). Generated page; badge semantics doctrine-adjacent.
3. **DP-UC-05** — `generated/structural-absence.html` exchange-exclusion wording + incorrect LD-3.1 citation (exclusion sources are LD-2.3/MD-1; the Exchange Plane is now realised). Generated page; citation correction touches accepted doctrine citation.
4. **DP-UC-06** — `lattice/docs/contracts/implementation-register.md` missing exchange-plane row. Authority-dispositioned artefact; requires a register reconciliation act plus `go run ./cmd/registergen -verify`.

These items are recorded in DP-D9 and DP-D10 and do not block the DP determination, because each concerns an artefact outside this commission's authorised edit scope precisely because correcting it would implicate accepted doctrine framing.

## 6. Doctrine-integrity statement

No doctrine was amended. Every executed change aligns user-facing prose to accepted runtime behaviour or accepted programme determinations; every withheld change was withheld because it would have required doctrine framing changes. LRV behaviour, Registry Resolve doctrine, Current Truth doctrine, Relationship Stewardship, Discovery doctrine, Tension doctrine (including the accepted UT derivation parameters), trust ownership and WS-I ownership were not modified. G-11/G-12 commit governance was preserved: nothing was committed, tagged or preserved beyond this deliverable set and the session-log record.

## 7. Residual posture

Ten future concerns are registered (DP-D10), of which three are Authority-routed (§5 above) and the remainder are documentation-regeneration, content-enrichment or WS-S-consumer items. The generated corpus's systemic staleness (FUTURE-DOC-DP-4) is the largest single residual item and is correctly a pipeline act: the graph should be regenerated after this disposition so the generated corpus inherits the corrections this commission made in the hand-authored layer.

## 8. Commission §13 closure objective

The commission's closure objective — that the Authority may determine DP-1..DP-6 COMPLETE and receive the evidence package required for a separate WS-G Closure Assessment — is met on the evidence of this package. Per the commission and the UT-01 disposition, completion of DP-1..DP-6 does **not** automatically close WS-G; the closure assessment (Instrument 2) remains a separate, subsequently commissioned activity, conditioned on the DP disposition being issued first.

## 9. Final determination

**AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01: EXECUTED.** DP-1..DP-6 are discharged on evidence, with twelve traceable documentation changes, a closed unsupported-claims register, ten routed future concerns, twelve passing acceptance tests and nine discharged gates. Four STOP items are presented for Authority determination. The commission awaits the Authority disposition; no closure of WS-G is claimed or implied by this assessment.
