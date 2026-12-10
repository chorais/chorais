# LRV2-D1 — Operational Understanding Descriptor Set

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation (sister programme to LRV)
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-COMMISSION-01 + ADDENDUM-01
**Deliverable:** LRV2-D1 (Commission-01 §10)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-09

---

## 1. Purpose & Authority Basis

This descriptor set defines what **operational understanding** means for LRV2:
the descriptors against which every scenario, run and analysis in this
programme is evaluated. It is the successor to the descriptor discipline used
throughout LRV (EX-L1..L6, S11-LIVE-1..4), extended to the operational
conditions LRV2 introduces.

Authority basis (verbatim anchors):

- Commission-01 §3: LRV2 validates **Proof Of Utility** — "Can realised
  understanding continue to explain, govern, trace, recover, evolve and
  remain useful under operational conditions?"
- Commission-01 §4 Core Principle: "**The environment changes. The
  architecture does not.**" Evaluation question: "Can operational change be
  explained?" — not "Can operational change be prevented?"
- Commission-01 §14 Explicit Constraint: the objective is "**Explain
  Reality**", not "Eliminate Reality". No descriptor may define success as
  making the operational environment resemble the clean-room.
- LRV2-CHARTER-01 §8 success criterion: the Tranche-15 understanding model
  "continues to function, continues to explain, continues to govern, and
  continues to evolve under operational conditions."

## 2. Scope Crosswalk (ADDENDUM-01 §2)

### 2.1 LRV-proven foundations — accepted, NOT re-proven

The following twelve are accepted foundations under R-16-1 and the ADDENDUM
crosswalk. Descriptors below **use** them; no scenario re-proves them.

| # | Foundation | Descriptor usage |
|---|---|---|
| 1 | Perspective Conditioning | observed operating, not re-validated (AC-LRV2-1) |
| 2 | Confidence Families | consumed by descriptor evaluation; no family redefinition |
| 3 | Knowledge Evolution Model | exercised against changing data, model unchanged |
| 4 | Interpretation Vocabulary | carried verbatim; operational descriptors expressed in it |
| 5 | Contradiction Preservation | must survive persistence/exchange unchanged |
| 6 | Fallacy Detection | gate behaviour observed under provider variance |
| 7 | Decision Support | exercised over persisted state |
| 8 | Replay Doctrine | must survive operationalisation (AC-LRV2-4) |
| 9 | Recovery Doctrine | must survive operationalisation (AC-LRV2-14) |
| 10 | Governance Principles | must survive operationalisation (AC-LRV2-5) |
| 11 | Traceability | must survive operationalisation (AC-LRV2-3) |
| 12 | Evidence Lineage | must survive persistence, exchange and drift (AC-LRV2-6) |

### 2.2 WS-F-defined environment inputs — accepted design foundations, NOT redesigned

LRV2 operates **inside** the WS-F environment ("WS-F defines the
environment. LRV2 validates behaviour within the environment" — COMMISSION-01
§6; DISPOSITION-01 §8): Service Inventory (WSF-D1) · Stewardship Matrix
(WSF-D2) · Distributed Fabric Model (WSF-D3) · Knowledge Exchange Matrix
(WSF-D4) · Operational Governance Model (WSF-D5) · Cross-Service Replay &
Recovery Analysis (WSF-D6). These are inputs of record; LRV2 does not
redesign them — it exercises them (AC-LRV2-11..13, ADDENDUM AC-16..20).

### 2.3 LRV2-validated questions (Commission-01 §5 crosswalk)

Real Providers · Persistence · Long-Lived State · Service Boundaries ·
Knowledge Mutation · Operational Change. Everything else is environment or
foundation.

## 3. Operational Understanding Descriptor Model

Eight evaluation domains (Commission-01 §7), each with a descriptor of
record. Each descriptor states: what is observed, what counts as PASS, what
counts as explainable variance (not failure — Core Principle), and what
counts as failure.

### OD-1 Operational Understanding

- **Observed:** the understanding chain (intake → conditioning →
  interpretation → formation → decision support) operating against live
  provider transport rather than the deterministic echo path.
- **PASS:** every understanding artefact produced under live transport is
  traceable to its evidence and to its provider/run context.
- **Explainable variance (not failure):** provider lexical/behavioural
  variance, refusal-and-recovery cycles, bounded salt usage — provided each
  is recorded and explained (F:15 S11-LIVE and DEC-O2 posture carries
  forward).
- **Failure:** an understanding artefact whose provenance cannot be
  explained, or a capability proven in LRV that disappears without
  explanation (AC-LRV2-9).

### OD-2 Persistent Understanding

- **Observed:** understanding artefacts and knowledge surviving beyond a
  single runtime execution via a real persistence backend.
- **PASS:** after stop and reload, the reloaded estate is explainable —
  lineage intact, artefacts attributable, continuation coherent.
- **Explainable variance:** backend-specific storage effects (e.g.
  serialisation differences) when disclosed and lineage-neutral.
- **Failure:** lineage break on persistence round-trip (TD-LRV2-4), or
  persisted knowledge unexplainable after reload (AC-LRV2-6).

### OD-3 Knowledge Evolution

- **Observed:** knowledge mutating against changing data (new evidence,
  revised evidence) over a long-lived estate.
- **PASS:** every mutation has a recorded evolution record (version history,
  evolution trace); conclusions update without orphaning prior understanding
  (TD-LRV2-3 = 0).
- **Explainable variance:** evolution outcomes that differ from what a
  clean-room replay would produce, when the delta is itself recorded and
  explained (drift is data; F12-OQ5 drift detection is pulled into LRV2).
- **Failure:** an unexplained mutation, or silent overwrite of superseded
  knowledge.

### OD-4 Cross-Service Understanding

- **Observed:** understanding crossing a service boundary via governed
  exchange between two participants (Model-1 reference fabric, WSF-D3/D4).
- **PASS:** lineage preserved end-to-end across export → governance gate →
  import; stewardship transfer visible; understanding survives the boundary
  (AC-WSF-9 continuity; AC-LRV2-11..13).
- **Explainable variance:** exchange-level normalisation performed by the
  exchange record, when the exchange record itself declares it.
- **Failure:** service fusion (knowledge exchange requiring fused state —
  ADDENDUM AC-19), lineage break across the boundary, governance bypass at
  import.

### OD-5 Operational Governance

- **Observed:** governance decisions (admission, gate, refusal, acceptance)
  taken against operational conditions and persisted.
- **PASS:** 100% of governance decisions attributable (TD-LRV2-2); 0
  governance bypasses (TD-LRV2-5); governance events visible in a long-lived
  run (AC-LRV2-5, AC-LRV2-10).
- **Explainable variance:** governance outcomes that differ across
  providers/runs when the decision record explains the difference.
- **Failure:** any governance decision without an attributable record, or
  any bypass of the authoritytrust gate.

### OD-6 Operational Replay

- **Observed:** replay doctrine applied to operational runs (captured
  estates of live-provider executions; interrupted and recovered runs).
- **PASS:** replay of an operational run reproduces the recorded evidence
  under the declared conditions; Known-As-At-Creation preserved; capture
  dirs write-once (F:15 replay doctrine of record, FRA-1/FRA-3).
- **Explainable variance:** non-identical replay attributable to declared
  salt or declared provider variance, recorded per run.
- **Failure:** an operational run that cannot be replayed or whose replay
  diverges unexplained (AC-LRV2-4).

### OD-7 Operational Recovery

- **Observed:** failure injection (provider failure, mid-execution
  interruption) and recovery via the bounded recovery machinery.
- **PASS:** recovery attributable — what failed, why, how recovered, at
  which attempt, under which salt (AC-LRV2-14); no unexplained unrecoverable
  state transition (TD-LRV2-6).
- **Explainable variance:** recovery depth differing by failure class, when
  the recovery record explains the class.
- **Failure:** unrecoverable state without explanation, or recovery that
  corrupts lineage.

### OD-8 Operational Traceability

- **Observed:** the full lineage chain (operational artefact → exchange /
  evolution / recovery event → accepted Tranche-15 foundation → realisation
  evidence) assembled per run.
- **PASS:** 100% of operational scenarios lineage-traceable (TD-LRV2-1);
  an independent reviewer can connect Operational Understanding → Tranche-15
  Understanding → Realisation Evidence without ambiguity (AC-LRV2-8) and
  answer what changed / why / how / what remained stable without reviewing
  implementation (AC-LRV2-15).

## 4. Machinery-of-Record Map (implementation honesty of record)

Grounded in a verified survey of the realisation repository (`lattice/`,
2026-12-09). This table separates what **exists** from what **must be
realised** during LRV2. No pack may claim a capability beyond its column.

| Machinery | Status | LRV2 role |
|---|---|---|
| `cmd/lrv` (1,389 lines + recovery.go + provider_llm.go) | EXISTS — clean-room harness with live-transport flags (`-llm-endpoint/-llm-model/-llm-num-ctx/-llm-num-predict/-llm-max-attempts/-llm-salt`, provider `ollama`), bounded recovery loop, write-once capture dirs, echo path byte-identical | primary run harness for OUV-1..6 |
| `internal/store` — fs / sqlite / **postgres** backends (each with tests) | EXISTS — postgres **running locally on :5432** at survey time | OUV-1/OUV-6 persistent storage |
| `internal/restart` (determination/enumeration/query/discovery/foundation + restart tests) | EXISTS | OUV-1 reload/continuation; OUV-5 recovery |
| `internal/evolution` (foundation/execute/record/outcome) | EXISTS | OUV-2 knowledge evolution |
| `internal/authoritytrust` gate (+ gate tests); `internal/behaviour/trust` | EXISTS | governance gate for all scenarios; OUV-6 |
| `internal/fabric` (deterministic DOT from real store surfaces, fail-closed) | EXISTS | fabric visualisation evidence |
| Live provider estate | EXISTS — ollama @ localhost:11434 with `gemma4:e4b` (posture model of record), `llama3.1:8b`, `qwen3.5:latest`, `granite4.1:8b`, `starcoder2:7b`, `qwen2.5-coder:latest`, `nomic-embed-text:latest` | OUV-3 provider variation |
| Cross-service exchange / mesh machinery | **DOES NOT EXIST** — no exchange package in the repository (verified by search) | **must be realised under WSF-D7-OD1** for OUV-4: minimal Model-1 two-participant export/import with governance gate and provenance extension per WSF-D3 §4.2 / WSF-D4 exchange-record composition |

**Realisation mandate:** WSF-D7-OD1 = IMPLEMENT IN LATTICE (DISPOSITION-01
§5 — "Implementation shall occur under LRV2"). The exchange realisation is
the principal engineering task of LRV2-P2 and is scoped to the minimum the
Model-1 fabric requires; it is not general mesh construction (ADDENDUM-01
§8 — operational flexibility, not architectural uniformity).

## 5. Deferred-Item Incorporation

| Item | Disposition | LRV2 treatment |
|---|---|---|
| X-1 Persisted Knowledge Lifecycle | → LRV2 | OUV-1/OUV-6 |
| X-2 RS-1/RS-16 validation | → LRV2 | exercised via restart machinery (OUV-1/OUV-5) |
| X-3 discovery over persisted knowledge | → LRV2 | restart discovery over a persisted estate (OUV-1) |
| X-4 governance decision execution over persisted artefacts | → LRV2 | authoritytrust gate over postgres-persisted artefacts (OUV-6) |
| F12-OQ5 engram drift detection | → LRV2 | drift observed and explained in OUV-2/OUV-3 (drift is data) |
| WSF-D7-OD1 executable realisation | IMPLEMENT IN LATTICE | exchange realisation (§4) exercised in OUV-4 |

## 6. Lineage Continuity Model (AC-LRV2-8 / AC-LRV2-15)

Every LRV2 evidence estate must support the reviewer chain of record:

```
Operational Understanding (LRV2 run evidence)
        ↓  (estate locator + run manifest + descriptor evaluation)
Accepted Understanding (Tranche-15 accepted packs, byte-exact)
        ↓  (CEM-D1..D3 lineage matrix)
Realisation Evidence (F:15 estates, machinery of record)
```

Concretely: every run journal names its scenario (OUV-n), its descriptor
domains (OD-1..OD-8), its provider/store configuration, and its governing
acts; the comparative pack (LRV2-D7) closes the chain to the LRV estates by
locator, never by paraphrase.

## 7. Open Decisions Surfaced by This Pack

- **LRV2-D1-OD1 — exchange-realisation depth.** This pack scopes the OUV-4
  realisation to the minimum Model-1 requirement (two participants,
  governance-gated exchange, provenance extension). Whether broader
  WSF-D4 exchange modes (alignment levels 0–3, agreements, events) enter
  scope is an Authority call; default is minimum-scope.
- **LRV2-D1-OD2 — provider matrix size for OUV-3.** Four text models of
  record proposed (gemma4:e4b posture + llama3.1:8b + qwen3.5:latest +
  granite4.1:8b). Authority may widen or narrow; failure evidence from any
  model is evidence either way (Explain Reality).

Neither blocks pack disposition; both default to the conservative reading.

## 8. Traceability

Commission-01 §7 (eight domains) → OD-1..OD-8 → exercised by LRV2-D2
scenarios OUV-1..6 → evaluated per AC-LRV2-1..20 / TD-LRV2-1..6 (coverage
matrix in LRV2-D2 §3). ADDENDUM-01 §2 crosswalk consumed at §2; deferred
items at §5; WSF-D7-OD1 realisation mandate at §4.
