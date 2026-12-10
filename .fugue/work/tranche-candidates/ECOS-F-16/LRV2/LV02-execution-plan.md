# LV-02 Execution Plan — LENS-VALIDATION-02 Corpus Execution

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02 (+ COVERAGE-MATRIX-01, + ADDENDUM-01)
**Direction of record:** RL-3 Realisation Assessment Disposition §7 ("Proceed immediately to LENS-VALIDATION-02") + Authority session direction (2026-12-10)
**Status: CANDIDATE — executor execution plan; never self-ACCEPTED.**
**Date:** 2026-12-10
**Executor environment:** lattice HEAD `c071e980` (working tree carries accepted RL-1 + RL-2 realisations and the LV-02 pre-evidence lens-table extension, disclosed; G-12: no commits, no merges, no tags). Live provider of record: `gemma4:12b` at `http://192.168.68.86:11434` (endpoint reachability verified 2026-12-10; `gemma4:12b` and `gemma4:26b` both listed).

---

## 1. Purpose & Claims Boundary

This plan executes the LENS-VALIDATION-02 corpus: the lens-coverage determination of record. Per the binding progression (RL-3 ADDENDUM-01 §7 — no level skipping):

```
RL-1  Lens Influence              ACCEPTED
RL-2  Lens Conditioning           ACCEPTED
RL-3  Lens Structure Interaction  ACCEPTED
LV-02 Lens Coverage               ← THIS EXECUTION
LRV2-ASSESSMENT-01                resumes only after the final lens determination
```

Claims boundary (binding in every LV-02 record): RL-2 proves Lens Influence · RL-3 proves Lens Structure Interaction · **LV-02 proves Lens Coverage**. UC-1..UC-5 (composition semantics, ordering meaning-level impact, conflict operational influence, stack-depth human-visible impact, canonical coverage) remain NOT YET PROVEN until this corpus is executed and dispositioned. The commission concludes with **exactly one** final determination: `Lens Behaviour Fully Exercised` or `Lens Behaviour Requires Further Realisation`.

## 2. Pre-Evidence Realisation (G-11 compliant — complete → verified → recorded → then exercised)

The LV-02 conflict/composition corpus mandates **Preservation vs Evolution** and **Safety vs Performance** (LENS-VALIDATION-02 §6; ADDENDUM-01 §8) and the composition pair **Preservation + Evolution** (§4). No declared lens records existed for Evolution, Safety or Performance (RL3-D2C §7 destinationed these to LV-02). Per the accepted RL2-P4 precedent (harness lens-table declaration extension; runtime semantics untouched), the following was completed **before any LV-02 evidence was captured**:

- `cmd/lrv/main.go` `lensVocabularyTerms` extended with three declared families (record-declaration posture only; `internal/lens` untouched):
  - `lens-evolution`: revision, supersession, version, evolution, transition
  - `lens-safety`: hazard, protection, precaution, containment, margin
  - `lens-performance`: throughput, latency, capacity, efficiency, optimisation
- **Verification of record:** `go vet ./cmd/lrv/` clean; `gofmt -l cmd/lrv/` empty; `go test ./...` **48/48 packages ok, 0 failures** (2026-12-10).
- No Replay/Recovery/Governance/Evidence-Lineage doctrine surface touched (RL-1 §11 architecture protection held; ids outside the table keep the ratified no-vocabulary posture byte-identically).

## 3. Corpus Architecture

### 3.1 Stewardship shared corpus (live, E4)

One shared declared corpus of record serving singles, compositions, orderings and depth — mirroring the RL3-D2 16-arm matrix approach, executed live. 13 declared records: twelve family records (each carrying its family's declared vocabulary stems) + `NEUTRAL-POSTURE-01`:

| Family | Declared vocabulary (lens table of record) |
|---|---|
| governance | authority, stewardship, approval, challenge, review, lineage |
| lattice | assertion, lifecycle, provenance, collection, knowledge |
| synaptic | supports, contradicts, corroborates, challenges, derived-from |
| pathfinder | traversal, session, navigation, discovery, path |
| synthesis | perspective, understanding, reasoning, interpretation |
| iceberg | snapshot, archive, rehydration, recovery, preservation |
| registry | registration, definition, record, catalogue, identity |
| operational | recovery, availability, restart, failure, observability |
| preservation | archive, snapshot, retention, recovery, continuity |
| evolution | revision, supersession, version, evolution, transition |
| safety | hazard, protection, precaution, containment, margin |
| performance | throughput, latency, capacity, efficiency, optimisation |

Perspective of record: `lens-observer` (binding byte-identical across all arms). Question of record: *"What does the declared estate establish about the stewardship posture of the recorded knowledge?"*

### 3.2 Contested shared corpus (live, E4)

Purpose-built contested corpus mirroring the accepted RL3 contested-corpus pattern (EX-RL3-CON): competing-priority assertions with declared majorities and ties, serving the Preservation↔Evolution and Safety↔Performance conflict/ordering/composition corpus. Declared records: preservation-majority, evolution-majority, safety-majority, performance-majority, contested pres-vs-evo assertion, contested saf-vs-perf assertion, tie assertions, `NEUTRAL-POSTURE-01`.

### 3.3 Real-world corpora (live, E4)

The five accepted canonical subject corpora of record (LLV-1 City, LLV-2 Forest, LLV-3 River, LLV-4 Hospital, LLV-5 Climate) are **reused byte-identically** from the RL2-P4 live corpus (same declared records, perspective, binding, question) so that the RL2-D5 live single-lens journals stand as the parent comparators for every composition pass condition ("combined understanding differs from both parents").

## 4. Arm Manifest (live E4)

| # | Batch | Arms | Descriptors |
|---|---|---|---|
| A | Stewardship singles + no-lens baseline | 13 | `EX-LV02-S-{GOV,LAT,SYN,PAF,SYNT,ICE,REG,OP,PRE,EVO,SAF,PRF}` + `EX-LV02-S-NONE` |
| B | Stewardship compositions (corpus §4 pairs 1–3) | 3 | `EX-LV02-C-GOVPRE`, `EX-LV02-C-DISSYN`, `EX-LV02-C-OPGOV` |
| C | Stewardship orderings (pairs 1–3, both orders) | 6 | `EX-LV02-O1-GOVPRE`/`-PREGOV`, `EX-LV02-O2-DISSYN`/`-SYNDIS`, `EX-LV02-O3-OPGOV`/`-GOVOP` |
| D | Depth-4 live stack (RL3-D4 slot) | 1 | `EX-LV02-D4-GOPOPREdisc` (governance→operational→preservation→discovery) |
| E | Contested singles | 4 | `EX-LV02-CON-S-{PRE,EVO,SAF,PRF}` |
| F | Contested composition/conflict + orderings | 6 | `EX-LV02-CON-C-PREEVO`, `-C-SAFPRF`; `EX-LV02-CON-O-PREEVO`/`-EVOPRE`, `-O-SAFPRF`/`-PRFSAF` |
| G | Governance-vs-Operational live conflict (RL3 contested corpus, live leg) | 4 | `EX-RL3-CON-GOV`, `-OP`, `-GOVOP`, `-OPGOV` (existing descriptors, live run of record) |
| H | Real-world composition/ordering/conflict (5 subjects × comp 1 + ord 2 + conflict 1) | 20 | `EX-LV02-RW1-CITY-{COMP-GOVCULT, O-GOV-CULT, O-CULT-GOV, X-GOVECON}`; `RW2-FOREST-{COMP-SICON, O-CON-COM, O-COM-CON, X-CONCOM}`; `RW3-RIVER-{COMP-ENGECO, O-ENG-ECO, O-ECO-ENG, X-RISKECO}`; `RW4-HOSP-{COMP-CLIFIN, O-CLI-FIN, O-FIN-CLI, X-PATFIN}`; `RW5-CLIMATE-{COMP-ECNINF, O-SCI-POL, O-POL-SCI, X-POLINS}` |

**Total live arms: 57** (+ echo preflight of all 57 descriptors before any live capture).

Ordering-pair coverage: stewardship pairs 1–3 + contested pairs 4–5 = **5 declared pairs × both orders** (order-corpus mandate ≥5 pairs satisfied) + 5 real-world pairs (per-subject coverage-matrix ✓). Composition corpus: C-GOVPRE, C-DISSYN, C-OPGOV, C-PREEVO = **4/4 mandated pairs** (§4). Conflict corpus: X-GOVECON (city), X-CONCOM (forest), X-RISKECO (river), X-PATFIN (hospital), X-POLINS (climate), CON-C-PREEVO, CON-C-SAFPRF, CON-GOVOP/CON-OPGOV = **Governance-vs-Operational, Preservation-vs-Evolution, Safety-vs-Performance all live** (§6 3/3 mandated) + five subject-native tensions.

## 5. Evidence Standards & Pass/Fail Mapping

Every arm executes at **E4 (Live Operational Evidence)**: real provider, operational understanding, replay, governance. Canonical E5 designation is proposed in the deliverables, dispositioned by the Authority. Pass/fail conditions per ADDENDUM-01 §4–8; thresholds TD-LENS-1..7; acceptance AC-LENS-8..15. Evidence recorded per arm: journal (J-1..J-14 + replay transcript), write-once live captures (prompt/request/response/thinking/document/completion, sha256 in the ledger), LV-1/LV-2 carriage lines, governance boundary posture.

Fixed live parameters of record: `-provider llm -llm-model gemma4:12b -llm-endpoint http://192.168.68.86:11434`, salt of record `EXECUTION-SALT-LV02-2026-12-10`, capture-and-pin write-once (auto-refuse on collision), descriptor-driven runs refuse `-example`/`-lenses` overrides.

## 6. RB-1 / RB-2 Disclosures

- **RB-1 (no mid-scenario implementation):** the §2 lens-table extension is the only implementation change of the LV-02 cycle and was completed, verified and recorded **before the first evidence run**. No Go changes after evidence-run start.
- **RB-2 (no source-control actions as evidence):** no commit, merge, tag or branch transition forms part of LV-02 evidence; HEAD remains `c071e980`; working-tree-dirty posture (now 101 modified/untracked paths) disclosed in every record.
- **G-12:** operational evidence and implementation evidence remain independent of source-control actions.

## 7. Runtime Placement Revalidation (closure gate carried from RL3-D2D)

The `EX-LV02-D4-*` depth-4 stack arm additionally provides a `cmd/lattice understand` operational-surface capture over a crafted estate carrying the stacked lens chain, evidencing stack carriage outside `cmd/lrv` (AC-RL3 placement gate; TD-LENS-7 = 0 lens effects confined solely to cmd/lrv).

## 8. Post-Execution Deliverables (all CANDIDATE; dispositions belong to the Authority)

- `LV-D2-lens-behaviour-matrix.md` — full coverage matrix with assumptions/evidence-level/pass/fail columns (ADDENDUM-01 §3)
- `LV-D3-lens-influence-analysis.md` — influence analysis across singles, compositions, orderings, depth
- `LV-D4-lens-conflict-analysis.md` — conflict corpus analysis (3 mandated conflicts + subject-native tensions)
- `LV-D5-lens-coverage-assessment.md` — TD-LENS-1..7 + AC-LENS-8..15 determination inputs, final lens verdict per family (E0–E5)
- `LV-D6-lens-determination-report.md` — exactly-one final determination recommendation
- `CE-D1..CE-D5` coverage-enrichment outputs from the same accepted evidence (Coverage Enrichment Commission)
- Receipt cycle: session-log §47+, DECOR pair (both copies), tranche-map entry, registry refresh 440 (refresh-439 preservation created first). **STOP after filing — dispositions belong to the Authority.**

## 9. Provenance

- Commissions: `AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02` + `ADDENDUM-01` (filed verbatim)
- Direction: RL-3 Disposition §7; Authority session direction 2026-12-10
- Parent evidence: RL2-D5 live corpus (23 arms), RL3-D2 deterministic matrix (16 arms), RL3 contested corpus (EX-RL3-CON)
- Session log: `ECOS-F/Tranche-16-Operationalisation-Validation/session-log.md` §47 (LV-02 commencement)
