# WSG-PFR2 — Pathfinder Realisation Acceptance & Traceability

> Commission: AUTHORITY-ECOS-F-17-WS-G-PATHFINDER-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01)
> Evidence basis: executable battery under `/tmp/pfr-evidence/` (verbatim excerpts reproduced in WSG-PFR3) plus the code of record (`internal/pathfinder/`, `cmd/lattice/pathfinder.go`, `internal/behaviour/visibility.go`) and the green `go build ./... && go vet ./... && go test ./...` run.

## 1. Primary acceptance gates (commission §3)

| Gate | Requirement | Posture | Evidence |
|---|---|---|---|
| PF-DI1 vs PF-DI2 executable | discovery differential executable | **SATISFIED** | `20-diff-discovery.txt`: both arms executed end-to-end, understanding formed on both (result digests `11eb8b42…` identical) |
| PF-RI1 vs PF-RI2 executable | relationship differential executable | **SATISFIED** | `21-diff-relationship.txt`: both arms executed end-to-end, understanding formed on both (result digests differ `11eb8b42…` vs `17e326cb…`) |

## 2. Command acceptance criteria (AC-PFR-1..8)

| AC | Criterion | Posture | Evidence |
|---|---|---|---|
| AC-PFR-1 | Traversal replayable | **SATISFIED** | deterministic order (sorted refs, visited closure); full battery re-executed byte-identically against the pristine estate copy (`31/32` ≡ `20/21`, harness label line only); every hop carries its reason |
| AC-PFR-2 | Relationship vocabulary explicit | **SATISFIED** | PF-RIV-1 rendered on every output; out-of-vocabulary stored type refused-and-reported (`04`, rel-104); out-of-vocabulary filter PF-E101 (`15`, `17`) |
| AC-PFR-3 | Goal-oriented discovery operational | **SATISFIED** | `02`: goal "governance" ranks over the statement surface (score 1 vs 0), never filters; declared-goal line rendered |
| AC-PFR-4 | Membership-level collection filtering operational | **SATISFIED** | `01` (PF-SV-1 membership with member classes/types), `02` (constraint narrows governed set; exclusions disclosed as curation), `06` (boundary narrows traversal), `16` (PF-E107 start outside boundary refused) |
| AC-PFR-5 | Discovery explanations operational | **SATISFIED** | `11-explain.txt`: reconstructed from the record alone, VIS-EVAL-AT-ACCESS discipline, counts content-free |
| AC-PFR-6 | Version identities visible | **SATISFIED** | six identities (PF-DV-1/RV-1/TR-1/RIV-1/SV-1/EV-1) + register revision 18 on every command; VR-1..VR-4 discharged (VR-4 explicit in `11`) |
| AC-PFR-7 | Error classifications explicit | **SATISFIED** | PF-E100/101/102/105/107/109 observed typed with exit 1 (`12–18`, `30`); PF-E103/104/106/108 implemented in code paths; PF-NR1..NR4 no-result contract implemented, NR2/NR3 observed (`05`) |
| AC-PFR-8 | Fail-closed semantics preserved | **SATISFIED** | every refusal exit 1, typed, never silent; B-7 denials counted content-free; identity collision PF-E109 fail-closed (`30`) |

## 3. Influence acceptance criteria (AC-PFR-9..14)

| AC | Criterion | Posture | Evidence |
|---|---|---|---|
| AC-PFR-9 | Discovery influence classified | **SATISFIED** (classification rendered; value honest) | `20`: DISCOVERY influence **NOT ESTABLISHED** — no differential observed in either evidence class; neither asserted nor assumed |
| AC-PFR-10 | Relationship influence classified | **SATISFIED** | `21`: RELATIONSHIP influence **DEMONSTRATED VIA UNDERSTANDING QUALITY** — result digests differ over identical declared inputs, candidate set the only variable |
| AC-PFR-11 | Influence evidence traceable | **SATISFIED** | SHA-256 candidate digests (`61f3e70e…` blind ≡ enabled; `61f3e70e…` vs `1d59e5f8…` blind vs aware) + understanding working-set/result/document digests per arm, all in WSG-PFR3 |
| AC-PFR-12 | Influence evidence replayable | **SATISFIED** | `31`/`32` byte-identical re-execution on the pristine copy; `30` = typed PF-E109 on the post-estate copy (identity discipline of record) |
| AC-PFR-13 | No silent influence claims | **SATISFIED** | every classification line carries its criterion and "(AC-PFR-13)"; NOT ESTABLISHED rendered where no differential was observed; governance-visibility class explicitly labelled "never itself an influence finding" |
| AC-PFR-14 | Independent reviewer can explain why understanding changed | **SATISFIED** | `21`: the one-hop expansion added exactly one candidate (the engram via rel-107, admissible under B-3 + PF-RIV-1); the understanding working set grew 5 → 6 items and the result/document digests changed; the chain is reconstructible from the rendered evidence alone |

## 4. G-1..G-9 traceability

| Goal | Realised in | Battery evidence |
|---|---|---|
| G-1 commands | `cmd/lattice/pathfinder.go` + `main.go` wiring; 7 subcommands | `01–11`, `12–18`, `20–22`, `30–32` |
| G-2 relationship traversal | `internal/pathfinder/traversal.go` (hopAdmissible; B-3 rank/lifecycle/vocabulary; closure) | `04`, `05`, `06`, `07`, `08` |
| G-3 participation vocabulary | PF-RIV-1 (strategy ∪ lens vocabulary, canonicalised) | `04` (rel-104 refusal), `15`, `17` |
| G-4 goal-oriented discovery | ranking over statement surface, never filtering | `02`, `03` |
| G-5 membership-level constraints | PF-SV-1 `Members` {Class, Id, Membership Type}; B-4 validation | `01`, `02`, `06`, `16` |
| G-6 versioning identities | PF-DV-1/RV-1/TR-1/RIV-1/SV-1/EV-1 + revision 18 | every output header; VR-4 in `11` |
| G-7 error codes | PF-E100..E109 implemented; PF-NR1..NR4 valid completions | `12–18`, `05`, `30` |
| G-8 explanation surface | `explain` from record alone; VIS-EVAL-AT-ACCESS | `11` |
| G-9 differential execution | `internal/pathfinder/arms.go` + `cmd/lattice/understand.go` core chain | `20`, `21`, `22` |

## 5. Thresholds (evidence-backed)

- **100% of gated goals G-1..G-9 realised** — table §4.
- **100% of the exercised battery classified** — 7/7 refusal cases typed (PF-E*), 3/3 differentials executed with all three evidence classes rendered, 2/2 pristine replays byte-identical, 1/1 post-estate replay typed PF-E109. Zero unclassified outcomes observed.
- **0 silent influence claims** — all classifications criterion-stamped (AC-PFR-13 on output).
- **0 governance bypasses** — every read rode the visibility session; every governed write (differential discovery records) rode the DM-1 chain through admission; the blind arms persist nothing and say so.

## 6. Carry-forwards raised by realisation (for Authority disposition)

1. **CF-PFR-1 (candidate): FA-RELATIONSHIP / FA-ENGRAM ACCESS chartering** — the behaviour-surface charter covers FA-ASSERTION/FA-COLLECTION only; realisation used the composed uncharted posture (consumed under own B-3 instruments, disclosed). Future workstream decision: charter the surfaces or ratify the composed posture as doctrine.
2. **CF-PFR-2 (candidate): discovery-influence differential over a narrowing estate** — on this estate the discovery-enabled chain produced candidates identical to blind enumeration (both 5, same digest), so DISCOVERY influence is honestly **NOT ESTABLISHED** here. The differential instrument exists and is replayable; a larger estate with material visibility/classification diversity would let the instrument decide the question with evidence rather than absence of evidence.
3. **CF-PFR-3 (candidate): `internal/record` vacant-package follow-up** — inherited from SDK-SEAM-01; unchanged by this commission (non-blocking).
