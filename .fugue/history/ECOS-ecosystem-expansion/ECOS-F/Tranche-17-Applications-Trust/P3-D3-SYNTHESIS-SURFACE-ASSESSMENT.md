# P3-D3 — Synthesis Surface Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Do the Synthesis operator surfaces of record (Run, Compare, Explain, Refresh, Understand) provide the replay visibility, input disclosure and formation transparency the commission requires (P3-3), and does any surface require authorised completion under P3 scope?

## 2. Surfaces assessed

Assessed against `cmd/lattice/synthesis.go` (command surface) and the realised SDK surfaces (`sdk/understand.go`).

| P3-3 surface | Command surface | SDK surface | Assessment |
|---|---|---|---|
| Run | `synthesis run` | — (justified absence, see §3) | Formation act with full conditioning disclosure (`perspective-weights`, `perspective-explanations`, `conflict-strategy` disclosures at invocation) |
| Compare | `synthesis compare` | — (justified absence) | Differential formation comparison instrument |
| Explain | `synthesis explain` | — (justified absence) | Formation explanation surface |
| Refresh | `synthesis refresh` | — (justified absence) | Refresh/revision posture |
| Understand | `lattice understand` | `sdk.Understand()` | Realised and parity-accepted under the SDK Foundation Realisation (AT-1 battery, `sdk/understand_test.go`) |

## 3. Formation-act posture (justified SDK absence)

Synthesis Run, Compare, Explain and Refresh are **formation-act surfaces**, not read-plane surfaces: each invocation forms understanding artefacts under perspective conditioning, conflict strategy and declared evidence. The accepted programme doctrine (repo precedent — the un-commissioned-surface posture of record) refuses SDK mirrors of formation acts pending wire-stabilised conditioning disclosure; the same reasoning the Authority accepted when it deferred the Formulate contract family (SCD-PD-7: *Formulate remains deferred, owned by future contract design, not rejected* — FD-1..FD-4).

Consequently:

- **F3.1** No SDK synthesis-run mirror is created by this commission. Creating one unilaterally would amend formation disclosure doctrine without authority. This absence is recorded as a **justified deferral** and is carried to the Authority as a recommendation in P3-D8 §5.
- **F3.2** Replay visibility, input disclosure and formation transparency are assessed as complete on the command surface of record: `synthesis run` discloses perspective conditioning, conflict strategy, declared evidence and the formed understanding provenance at invocation time; replay of a formed understanding is exercised through the accepted understanding surfaces.
- **F3.3** The `Understand` capability (understanding derivation) is realised in both surfaces with accepted parity evidence.

## 4. Gaps requiring closure

None requiring execution under P3 scope. The synthesis formation-act SDK mirror is a candidate future surface, routed as a recommendation (P3-D8 §5), consistent with SCD-PD-7 sequencing expectation (post-WS-S, post-trust fabric, pre-service realisation).

## 5. Determination

Synthesis operator surfaces: **COMPLETE at command level; SDK formation-act mirror deliberately deferred and disclosed** — no un-disclosed gap exists.
