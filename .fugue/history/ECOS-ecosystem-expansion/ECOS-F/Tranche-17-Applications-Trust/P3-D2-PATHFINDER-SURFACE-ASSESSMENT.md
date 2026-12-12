# P3-D2 — Pathfinder Surface Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Do the Pathfinder operator surfaces of record (Discover, Traverse, Explore, Differential, Explain, Collections, Relationships) preserve the discovery doctrine of record — **Discovery Influence NOT ESTABLISHED** — without amendment (P3-2, P3T-6), and are any surface gaps disclosed rather than silently present?

## 2. Surfaces assessed

Assessed against `cmd/lattice/pathfinder.go` and the new SDK closure `sdk/pathfinder.go` (this commission).

| P3-2 surface | Command surface | SDK surface | Assessment |
|---|---|---|---|
| Discover | `pathfinder discover` | — (deliberate) | Discovery execution is a governance-adjacent materialisation act producing FD-DISCOVERY-RESULT-RECORDS; it remains a CLI stewardship surface. SDK read-plane consumption of the *result* is provided via Explain. |
| Collections | `pathfinder collections` | `Pathfinder.Collections()` | **Closed by this commission** (was SDK parity gap) |
| Traverse | `pathfinder traverse` | `Pathfinder.Traverse()` | **Closed by this commission**; depth bound required 1..8, unbounded refused fail-closed on both surfaces |
| Explore | `pathfinder explore` | `Pathfinder.Explore()` | **Closed by this commission**; depth-0 defaulting to 2 is disclosed on both surfaces, never silent |
| Relationships (survey) | `pathfinder relationships` | `Pathfinder.SurveyRelationships()` | **Closed by this commission**; outside-vocabulary filter values refused fail-closed on both |
| Explain | `pathfinder explain` | `Pathfinder.Explain()` | **Closed by this commission**; VR-4 posture preserved — record never rewritten |
| Differential | `pathfinder differential` | — (justified absence) | The differential evidence harness is a comparator instrument operated by the operator, not a read-plane capability; see P3-D6 §Differential |

## 3. Discovery doctrine verification

- **F2.1** Every SDK Pathfinder method wraps the identical internal functions the command surface wraps (`pathfinder.ListCollections`, `Traverse`, `Explore`, `SurveyRelationships`, `Explain`) over the same store and the same `VisibilitySession` of record. Divergence between surfaces is structurally impossible without diverging the internals.
- **F2.2** Denied and uncharted relationship records are disclosed content-free through the SDK mirrors exactly as the command surface discloses them (`Denied`, `Uncharted` carriers); nothing is silently dropped.
- **F2.3** Filtered survey results are disclosed through the `TotalCount`/`ShownCount` delta on both surfaces — the filtered-out is counted, never hidden.
- **F2.4** No SDK surface searches, expands, recommends, infers or discovers beyond accepted Pathfinder semantics. Resolution (RegistryHub) and Discovery (Pathfinder) remain distinct capability classes (RR-PD-4, RR-PD-9 preserved). **Discovery Influence remains NOT ESTABLISHED, without qualification.**

## 4. Gaps requiring closure

The five read-plane SDK gaps (Collections, Traverse, Explore, SurveyRelationships, Explain) were **closed by this commission** via `sdk/pathfinder.go` with CLI-parity acceptance tests (`sdk/pathfinder_test.go`). The two remaining absences (Discover execution, Differential harness) are disclosed and justified in P3-D6 — they are not silent gaps.

## 5. Determination

Pathfinder operator surfaces: **COMPLETE — doctrine preserved, read-plane SDK parity closed.**
