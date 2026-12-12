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
