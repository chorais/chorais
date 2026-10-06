# M.5.4.F Close-Out Report — Batch M Closure and Certification Decision

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-06 |
| Tranche | HITL-3 / Batch M — M.5.4.F (close-out) |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead close-out review 2026-10-06; Batch M closed; Single-Persona Cognition Runtime CERTIFIED — WITH DEFERRED ITEMS) |
| Mode | Evidence-led close-out (no architecture, cluster, or reactive-runtime work) |
| Mid-tranche ruling | "I authorise the increase of the DEFAULT_COMPLETION_BUDGET to be 1024 instead of 512." (tech lead, 2026-10-05; recorded session log §38) |
| Evidence script | `tests/results/HITL-3/Batch-M/m5s4f-natural-completion.py` — census PASS, preflight 13/13 × 2, dark 4/4, corpus 336/336 × 2, replay prompt 8/8 × 2, analyse PASS |
| Provider executions this tranche | 708 real HTTP (672 corpus + 32 replay + 4 preflight) + 2 dark failure attempts; census offline |

Authoritative inputs: the F directive; all accepted Batch M evidence
(M.1–M.5.4.E including D-6 findings); Batch-M DECOR and opening records;
session logs §1–§37; the mid-tranche 1024 ruling. R-E-1 remained binding
(full Model A corpus + replay before any Model B execution).

## Tech-Lead Acceptance (2026-10-06)

| Field | Value |
| --- | --- |
| M.5.4.F | **COMPLETE — ACCEPTED — CLOSED** |
| Batch M | **COMPLETE — CLOSED** (M.1–M.5.4.F) |
| Single-Persona Cognition Runtime | **CERTIFIED — WITH DEFERRED ITEMS** |

**Ruling (recorded, session log §39):** Batch M is now COMPLETE and CLOSED.
The Single-Persona Cognition Runtime is certified with deferred items. The
certification recommendation of §3 is ratified. The deferred items remain
deferred — their implementation is not authorised by the certification
ruling and remains subject to the Batch-N entry preconditions (§5) and
separate streams (ADR-RX; retirement/consolidation rulings).

---

## 1. Workstream outcomes

| Workstream | Deliverable | Outcome |
| --- | --- | --- |
| F-1 Completion Budget Remediation | `m5s4f-completion-remediation.md` | 512 execution path retired; config-driven resolution (4-layer ladder, loud failure, source attribution); 888 regression tests pass; census PASS |
| F-2 Roundtrip Consumption Validation | `m5s4f-structured-consumption.md` | Consumption path fully characterised; strict JSON 43.75 %/49.11 %; recovery classes quantified; declared-field extraction 72.2 % complete-class; no runtime parser exists (explicit finding) |
| F-3 Response Handoff Validation | `m5s4f-response-handoff-validation.md` | Contract VALIDATED: coverage 1.0 from existing metadata; `prompt_eval_count` adopted as zero-cost addition; `budget_source` deferred; E contract doc status updated |
| F-4 Natural Completion Analysis | `m5s4f-natural-completion-analysis.md` | Truncation 36.31 %/53.57 % → **0.30 %/0.30 %**; prior truncation findings confirmed as 512-budget artefacts; prompts byte-identical 672/672; residual classes disclosed |
| F-5 DECOR Reconciliation | `m5s4f-decor-reconciliation.md` | All DECOR items dispositioned (37 Resolved / 12 Deferred / 4 Still Open / 0 Superseded / 0 Rejected); intended-vs-actual stated |
| F-6 Programme Close-Out | this report | Closure assessment, certification recommendation, Batch-N entry preconditions |

## 2. Certification criteria (CC-F-1..CC-F-8)

| Criterion | Verdict | Evidence |
| --- | --- | --- |
| CC-F-1 Natural completion behaviour understood | **MET** | F-4: completion length configuration-owned (census ladder + corpus `provider_context_config` 672/672); eval distributions characterised |
| CC-F-2 512-token limitation resolved as certification concern | **MET** | F-1: remediated under the 1024 ruling; E ownership model implemented (host-owned, overridable, loud on invalid) |
| CC-F-3 Provider outputs safely consumed by Chorais | **MET** | F-2 §5: loud shape validation (M-S9), opaque-text carriage, 0 empty outputs, safety path preserved (dark 4/4) |
| CC-F-4 Response parsing behaviour characterised | **MET** | F-2 §3: container taxonomy, strict-JSON rates, malformation-vs-truncation separation |
| CC-F-5 Response recovery behaviour characterised | **MET** | F-2 §3.2: recovery classes 256/1/74/5 (a), 229/0/95/12 (b); truncated-JSON class extinct |
| CC-F-6 Response handoff contract validated | **MET** | F-3: coverage 1.0, sufficiency assessed, amendments recorded |
| CC-F-7 All DECOR items have a final disposition | **MET** | F-5: 55 items dispositioned, none hidden |
| CC-F-8 No unresolved Batch-M critical findings hidden | **MET** | 0 unresolved corpus failures; all remainders named with destinations (F-5 §9) |

## 3. Certification recommendation

**CERTIFY — WITH DEFERRED ITEMS.**

The single-persona cognition roundtrip (Chorais → Persona Resolution →
Materialisation → Cognition Engine → Provider → Provider Response → Cognition
Result → Chorais) is **operationally complete and fully characterised** on
the evidence of M.5.4.A–F:

- every corpus pair executed a certified delegated crossing (672/672 chain
  checks incl. prompt byte-equality, envelope identity, echo confinement,
  governance carriage, config-driven budget);
- completion behaviour is configuration-owned and understood (F-1/F-4);
- consumption and recovery behaviour are characterised (F-2);
- the response handoff contract is validated (F-3);
- replayability holds where it is structurally required — prompt bytes —
  with output sampling non-determinism explicitly accepted and bounded
  (E + F replay evidence).

**Deferred items (certification qualifiers — none blocking single-persona
operation):**

1. Structured consumption adoption (`answer`/`confidence`/
   `reasoning_summary`) — Chorais-side packaging; empirical base delivered
   (F-2).
2. Handoff-contract implementation as a first-class response surface —
   explicitly paused (session log §37); validated design ready (F-3).
3. Production transport wiring and production governance-ingress writer —
   Batch N entry preconditions (F-5 §9).
4. Output byte non-determinism at temperature 0.0 — accepted provider
   behaviour, disclosed (not a defect).
5. Reactive architecture (ADR-RX), cluster/arbiter/consensus activation,
   stub/renderer/client-family retirements — separate streams, tech-lead
   authority.

Certification authority remains with the tech lead; this tranche recommends
only.

## 4. Batch-M closure assessment (F-6)

**Batch M deserves closure.**

- Objectives: the M.5 absent cores were supplied where Batch M's scope
  reached (execution, materialisation, behaviour activation, carriage) and
  the remainder is explicitly dispositioned rather than lost (F-5).
- Evidence: every tranche M.1–M.5.4.E accepted; F adds certification-grade
  natural-completion and close-out evidence.
- Rulings: all honoured — including R-D3..R-D6 series, R-E-1 sequencing, and
  the mid-tranche 1024 ruling.
- Risks: no critical finding remains hidden; R5/R8/CR-12/CR-13 remainders
  are owned, named, and routed.
- Integrity: grammar pin, V1 pin, ownership boundaries, and
  no-behavioural-mutation constraints held across the entire batch.

**What Batch M actually solved** (vs intent) is stated in F-5 §1: real
execution, accepted materialisation, engine-composed behaviour surfaces,
validated config-gated triggers, characterised completion and consumption —
with production wiring, production governance ingress, structured
consumption, and the reactive architecture correctly identified as separate
future work.

## 5. Batch-N entry preconditions

| # | Precondition | Source |
| --- | --- | --- |
| 1 | Tech-lead certification decision on this report (CERTIFY / CERTIFY WITH DEFERRED ITEMS / DO NOT CERTIFY) | F-6 §3 |
| 2 | Production transport wiring decision (bridge → real provider in production path, M.5.3 O-1 / CR-07) | F-5 §9 |
| 3 | Production governance-ingress writer decision (`governanceMetadata` on production contexts, R5 / CR-08) | F-5 §9 |
| 4 | Handoff-contract implementation authority (design validated; currently paused) | F-3; session log §37 |
| 5 | Structured-consumption design decision (parser/extraction posture against F-2 empirical base) | F-2 |
| 6 | ADR-RX stream separation honoured (hooks/signals/events must not block cluster cognition work) | R-D5-4 |

## 6. Rollback assessment (tranche-level)

- F-1 code changes are confined to budget resolution (2 files + 1 documented
  legacy non-change); revert path trivial; 888 regression tests green.
- No cognition behavioural change: prompts byte-identical to accepted D-6
  artefacts across 672 corpus pairs; trigger/behaviour surfaces untouched;
  activation gate state unchanged (corpus harness True per accepted gate
  state; production default OFF).
- No accepted artefact mutated: `materialisations-d6/`, `-e/`,
  `-M-5-4-B/` read-only throughout; F artefacts isolated under
  `materialisations-f/`.

## 7. Success criteria (AC-F-1..AC-F-6)

| Criterion | Verdict |
| --- | --- |
| AC-F-1 Natural completion path validated | **MET** (F-1 + F-4) |
| AC-F-2 Response consumption path validated | **MET** (F-2) |
| AC-F-3 Response handoff contract validated | **MET** (F-3) |
| AC-F-4 DECOR reconciliation completed | **MET** (F-5) |
| AC-F-5 Batch-M closure recommendation produced | **MET** (§4: deserves closure) |
| AC-F-6 Certification recommendation produced | **MET** (§3: CERTIFY WITH DEFERRED ITEMS) |

## 8. Evidence artefact index

**Evidence script & transcripts** (`tests/results/HITL-3/Batch-M/`):
`m5s4f-natural-completion.py`; transcripts `m5s4f-natural-completion.{census,preflight,dark,corpus,replay,analyse}.txt`.

**F evidence artefacts** (`tests/results/HITL-3/Batch-M/materialisations-f/`):
`budget-resolution-matrix-m54f.json/.md`; `preflight-m54f-{a,b}.json`;
`dark-evidence-m54f.json`; `model-{a,b}/corpus-m54f.jsonl` +
`model-{a,b}/outputs.<scenario>/<persona>/{prompt,response}.txt`;
`replay-m54f-{a,b}.json`; `truncation-matrix-m54f.json/.md`;
`completion-matrix-m54f.json/.md`; `recovery-matrix-m54f.json/.md`;
`conformance-m54f.json/.md`; `structured-consumption-m54f.json/.md`;
`handoff-contract-validation-m54f.json/.md`;
`natural-completion-analysis-m54f.json/.md`;
`dual-model-comparison-m54f.json/.md`; `roundtrip-chain-m54f.json/.md`;
`failure-analysis-m54f.md`.

**Reports** (`docs/design/cognition/`): this report;
`m5s4f-completion-remediation.md`; `m5s4f-structured-consumption.md`;
`m5s4f-response-handoff-validation.md`; `m5s4f-natural-completion-analysis.md`;
`m5s4f-decor-reconciliation.md`; `m5s4e-response-handoff-contract.md`
(status → VALIDATED).

**Validation runs this tranche:** 201 unit + 76 dark/golden/fastlane + 611
M.5.4 regression tests = **888 passed, 0 failed** (post-F-1 remediation).

## 9. Session log

Session log §38 records: the mid-tranche 1024 ruling; F-1 implementation and
test evidence; corpus/replay/analyse results; all six deliverables; the
mandatory pause.

---

## MANDATORY PAUSE — RESOLVED BY ACCEPTANCE

The pause was honoured. Tech-lead review ruled (2026-10-06, session log
§39): Batch M COMPLETE and CLOSED; Single-Persona Cognition Runtime
CERTIFIED — WITH DEFERRED ITEMS. No Batch N work, no ADR-RX-01
implementation, no cluster cognition work and no handoff-contract
implementation is commenced or authorised by this record; all remainders
await explicit authority.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration