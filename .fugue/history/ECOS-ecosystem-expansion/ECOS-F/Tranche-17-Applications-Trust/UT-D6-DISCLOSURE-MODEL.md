# UT-D6 — Disclosure Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

How is Understanding Tension disclosed — as read-only advisory output — without decision routing, automatic escalation or governance action?

## 2. Disclosure surfaces of record

### 2.1 CLI surface (primary; UT-5)

`lattice synthesis tension -location <estate> [-witness]` (`cmd/lattice/synthesis.go` `runSynthesisTension`, usage line added to the `lattice` usage block). Output grammar per assessment:

```
UNDERSTANDING TENSION (advisory disclosure — informational only, never a decision input; ADR-0160 / UT-5 / TDI-PD-5)
scope: <scope identity>                       (formation scope ECOS-UNDERSTANDING-SCOPE:<goal> or pair scope)
assessment: <band> (score <score>)            (accepted BandFor ladder; e.g. HIGH (score 0.6))
identity: <assessment identity digest>
driver: understanding-divergence              (sole driver on the understanding axis)
contributor: <class>/<id> side=<divergence digest> digest=<record digest> weight=0.6
lineage <id>: declared Derived From: <class>/<id> (declared reference of record; resolution not asserted)
lineage <id>: none disclosed                  (when no lineage is declared — never fabricated, UTT-N2)
replay: identity/score/band matched — variance NONE (R1; TIT-3)   (or FAILED CLOSED / DIVERGENCE lines)
[tension-witness ...]                          (with -witness only)
advisory status: informational only
estate writes: none — the Synthesis Service wrote nothing to the estate (TD-SYN-5; ENG-4/ENG-5: persistence is Lattice's, preservation Iceberg's)
```

Empty estate: `understanding tension: empty (disclosed absence — no understanding tension assessment stands over the estate's understanding graph; nothing is fabricated)` plus the estate-writes footer. Disclosed absence is the posture of record — an unpopulated estate is never fabricated into a posture.

Exit discipline matches the established CLI posture: exit 0 on disclosure (including disclosed absence), exit 1 with typed stderr on operational failure (missing `-location`, estate open failure, derivation refusal), exit 2 on usage error.

### 2.2 Witness disclosure (optional)

`-witness` appends the R2 witnessed disclosure per assessment via `tension.Witness` — the same witness engine the relationship axis already accepted (TI-D3). The witness interleaves per assessment (after each replay line); it extends, never replaces, the base disclosure.

### 2.3 Replay disclosure

R1 deterministic recompute rides every assessment disclosure: the assessment is replayed before it is printed. Variance NONE, FAILED CLOSED and DIVERGENCE are the three disclosed postures — a divergence is disclosed, never repaired.

### 2.4 Existing surfaces untouched

`synthesis run -tension` (TI-5A relationship-tension advisory block) is byte-preserved — `TestTIT15AdvisoryContextDisclosure` remains green, and the new `tension` subcommand is additive to `synthesisUsage` only.

## 3. Prohibited behaviours (UT-5)

| Prohibited | Status |
|---|---|
| Decision routing | absent — disclosure writes nothing, returns advisory text only |
| Automatic escalation | absent — no governance pathway is reachable from the disclosure |
| Governance actions | absent — `estate writes: none` is asserted in every disclosure and proven by estate-hash write-freedom evidence (UT-D7, UTT-7) |
| SDK tension surface | **deferred, not rejected** — no tension SDK surface exists; the standing P3-D3 deferral posture governs and no deferral justification changes here |

## 4. Acceptance evidence (UT-G5)

Required gate evidence — CLI disclosure, replay disclosure, with the pass condition *tension visible, explainable, traceable*:

- `TestSynthesisTensionDisclosure` (`cmd/lattice/synthesis_test.go`): asserts the header line, formation-scope and pair scopes, `assessment: HIGH (score 0.6)`, the `understanding-divergence` driver, contributor lines, verbatim declared lineage with "resolution not asserted", the R1 variance-NONE replay line, the advisory-status and estate-writes footers; proves `-witness` extends the disclosure line-for-line; proves purity (two identical invocations byte-identical); proves disclosed absence on an empty estate; proves the typed `-location` refusal. **PASS.**
- Replay disclosure evidence: the same test asserts `replay: identity/score/band matched — variance NONE (R1; TIT-3)` on every assessment.
- SDK disclosure: skipped by design under the standing SDK deferral posture (recorded above; not a parity failure under the P3-D6 "zero silent gaps" doctrine — the deferral is disclosed, justified and doctrinally grounded).

## 5. Finding / Evidence / Determination / Implication

- **Finding**: Understanding Tension is disclosed through one read-only CLI surface with witness and replay disclosure, fail-closed refusals and disclosed absence; no prohibited behaviour is reachable.
- **Evidence**: `runSynthesisTension` and the usage block in `cmd/lattice/synthesis.go`; `TestSynthesisTensionDisclosure` PASS; `TestTIT15AdvisoryContextDisclosure` PASS (existing surface untouched).
- **Determination**: the disclosure model of record is complete — tension visible, explainable, traceable, advisory-only.
- **Implication**: operators can now interrogate understanding-level opposing influence at the terminal without any write authority; a standalone SDK tension surface remains available to a future Authority consideration.

## 6. Determination

The disclosure model of record is realised as specified: read-only CLI disclosure with witness, replay and disclosed-absence postures, no decision routing, no escalation, no governance action, no estate writes.
