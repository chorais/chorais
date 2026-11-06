# ECOS-E — Contract Evolution Delta Ledger

## 1. Identification

| Field | Value |
|---|---|
| Programme | ECOS (ECOS-ecosystem-expansion) |
| Tranche | ECOS-E — Provider Expansion: Cognition & Memory |
| Artefact | Contract Evolution Delta Ledger (MANDATORY per amendment E-A4; ruling E-R4) |
| Established | 2026-11-05 (seeded by ECOS-E:1) |
| Status | ACTIVE — maintained tranche-level |
| ECOS-I Input | REQUIRED (this ledger is a mandatory ECOS-I input per E-A4) |

## 2. Purpose

The ledger records observed pressure on the accepted platform contracts arising
from tranche execution: observed pressure, missing metadata, missing traits,
missing capabilities, escalations, and deferred architecture questions. It
records **pressure, not decisions** — no entry in this ledger constitutes a
contract change, a declaration-format decision, or an architecture act.
Architecture-impacting resolutions remain ADR matters routed through the
escalation path (E-R8).

## 3. Entry Model

| Field | Meaning |
|---|---|
| ID | Stable entry identifier (`CED-n`) |
| Work Unit | Originating work unit |
| Observed Pressure | What contract-relevant reality was observed |
| Type | Pressure classification (missing metadata / missing traits / missing capabilities / escalation / deferred question) |
| Evidence | Where the pressure was recorded |
| Disposition | OPEN → carried; ROUTED → escalated to a recorded destination; RESOLVED-WITHIN-BASELINE → accepted baseline already covers it (with citation); DISPOSITIONED BY AUTHORITY → authority act reference |
| Stream | Owning stream (A–F) or Cross-Stream |

Entries are **never silently carried** (E-A6 posture applies to routed items
and to this ledger's dispositions alike).

## 4. Entries

### 4.1 ECOS-E:1 — AI Provider Landscape Assessment (Stream A, 2026-11-05)

Evidence basis: `ECOS-E-1-EVIDENCE-A.md`, `ECOS-E-1-EVIDENCE-B.md`,
`ECOS-E-1-AI-PROVIDER-CLASSIFICATION-REPORT.md` (§7 deficiencies D-1…D-6,
§10 escalations AE-1…AE-5, §11 entries).

| ID | Work Unit | Observed Pressure | Type | Evidence | Disposition | Stream |
|---|---|---|---|---|---|---|
| CED-1 | ECOS-E:1 | Streaming transport/encoding (SSE vs NDJSON vs named-event) is selection-relevant metadata with no declared home in capability/trait/resource concepts | Missing metadata | Report §5.3, §7.2 D-1 | POSITION RECORDED by ECOS-E:2 (surface `encodings` attribute) — ROUTED — ECOS-I-CR-001; retirement candidate pending ECOS-E:6 | A |
| CED-2 | ECOS-E:1 | Auth requirement posture (none/Bearer/opt-in/unauthenticated gap) is contract-relevant metadata with no accepted declaration concept | Missing metadata | Report §5.3, §7.2 D-5 | POSITION RECORDED by ECOS-E:2 (per-surface `auth-posture`, descriptive) — ROUTED — ECOS-I-CR-005 (trust reserved, BC-3) | A |
| CED-3 | ECOS-E:1 | Embedding gating structure (any-model / pooling-config / model-class / absent / training-only) exceeds a boolean capability declaration | Missing capability structure | Report §6, §7.2 D-2 | RESOLVED-WITHIN-BASELINE by ECOS-E:2 (condition scopes: model/configuration/deployment) — AI-side; cross-family aspect stays ROUTED — ECOS-I-CR-002 | A |
| CED-4 | ECOS-E:1 | Model-owned vs provider-owned resource split (context window, embedding dimensionality) needs an ownership concept in provider metadata | Missing metadata | Report §5.4, §7.2 D-4 | RESOLVED — MODELLING POSITION ADOPTED by ECOS-E:2 (three ownership scopes: environment/provider/model; §4.5) | A |
| CED-5 | ECOS-E:1 | Reranking, image-generation, audio-in/audio-out, and fine-tuning appear as landscape capabilities outside any observed AI-provider capability vocabulary | Missing capabilities | Report §5.1 | ASSESSED by ECOS-E:2 — provisional capability vocabulary extended; standardisation deferred to validation | A |
| CED-6 | ECOS-E:1 | Mesh-capability (zenoh join gates, cluster identity) and training-method granularity (LoRA/QLoRA/DPO/GRPO) suggest trait-space pressure | Missing traits | Report §5.2 | ASSESSED by ECOS-E:2 — fits extensible trait model with attributes; no machinery change | A |
| CED-7 | ECOS-E:1 | One provider object may expose multiple protocol shapes simultaneously; declaration granularity (per-provider vs per-protocol-surface) may be wrong for ADR-0101 manifests/identity | Escalation (deferred question) | Report §5.3, §7.2 D-3 | POSITION RECORDED by ECOS-E:2 (per-provider identity, per-surface declarations; within ADR-0101) — ROUTED — ECOS-I-CR-003; retirement candidate pending ECOS-E:6 | A |
| CED-8 | ECOS-E:1 | Deployment-gated capabilities (env-flag default-off; model-class gating) blur declared capability vs runtime availability — question whether ADR-0103 §9 availability states suffice | Deferred question | Report §7.2 D-6 | RESOLVED-WITHIN-BASELINE by ECOS-E:2 (AE-4 confirmation: baseline sufficient with declaration-level conditions) — ROUTED — ECOS-I-CR-004; retirement candidate pending ECOS-E:6 | A |
| CED-9 | ECOS-E:1 | Dependency-declaration concerns DE-2/DE-3 adopted at opening (A3-6) as ledger items; no declaration-format decision authorised | Deferred question (inherited) | Session-log §5 A3-6 | OPEN — inherited from opening; untouched by ECOS-E:1 | Tranche |

### 4.2 ECOS-E:3 — AI Provider Engine Assessment (Stream C, 2026-11-05)

Evidence basis: `ECOS-E-3-AI-PROVIDER-ENGINE-ASSESSMENT-REPORT.md`
(§4 MA-1…MA-7, §5 mapping matrix, §7 Pressure Register PR-1…PR-3,
§10 escalation register update). Assessment-class work unit; no contract
or architecture decision contained in any entry.

| ID | Work Unit | Observed Pressure | Type | Evidence | Disposition | Stream |
|---|---|---|---|---|---|---|
| CED-10 | ECOS-E:3 | ADR-0102 §11 matching vocabulary lacks a condition-evaluation / nested-declaration concept; evaluation locus for conditional capabilities unnamed | Escalation (deferred question) | E-3 Report MA-3, PR-1 | VALIDATED by ECOS-E:6 — REMAIN OPEN (new evidence: only condition vocabulary in provider path is fallback error-type conditions, `retry_fallback_runtime.py:156-170`; capability/selection path has none) — not escalated; no architectural strain demonstrated | C |
| CED-11 | ECOS-E:3 | No named consumption pattern for matching/selection over nested declaration facts (model profiles within provider declarations) | Escalation (deferred question) | E-3 Report MA-5, PR-2 | VALIDATED by ECOS-E:6 — REMAIN OPEN; **escalation-candidate status RETAINED for authority, evidence strengthened**: declaration inertness live-demonstrated (model outside declared `supported_models` accepted through selection→invocation→observation; harness `test_selection_does_not_match_capabilities_or_models`) | C |
| CED-12 | ECOS-E:3 | Per-surface capability reachability requires surface-annotated candidate production; candidate granularity unnamed in §11→§12 flow | Escalation (deferred question) | E-3 Report PR-3 | VALIDATED by ECOS-E:6 — REMAIN OPEN (new evidence: streaming gate operates on single adapter-level boolean while reachability is transport-surface-specific — production transport forces `stream:false` vs adapter `supports_streaming: true`, live-observed) | C |

### 4.3 ECOS-E:4 — Memory Provider Landscape Assessment (Stream B, 2026-11-05)

Evidence basis: `ECOS-E-4-EVIDENCE-A.md`, `ECOS-E-4-EVIDENCE-B.md`,
`ECOS-E-4-MEMORY-PROVIDER-CLASSIFICATION-REPORT.md` (§7 deficiencies
M-D1…M-D5, §10 escalations AE-6/AE-7, §11 entries). Discovery-class work
unit; no contract or architecture decision contained in any entry.
CR-002 evidence was recorded but the concern was NOT resolved (R4).

| ID | Work Unit | Observed Pressure | Type | Evidence | Disposition | Stream |
|---|---|---|---|---|---|---|
| CED-13 | ECOS-E:4 | Persistence is deployment-condition-gated with quantified loss bounds (Redis spans ephemeral→durable by configuration; S3 strong read-after-write; Qdrant tiering) — exceeds categorical ephemeral/restart-persistent/durable trait set | Missing traits | E-4 Report §5.2, M-D1 | POSITION RECORDED by ECOS-E:5 (persistence trait class + loss-bound attributes + configuration/deployment conditions; recovery-model attribute) — resolved-within-baseline proposed; standardisation deferred to validation | B |
| CED-14 | ECOS-E:4 | Memory-space identity level (namespace/collection/partition/bucket/user-scope) is a declared identity and scope carrier (L3 of the observed four-level ladder) absent from the platform model | Missing metadata | E-4 Report §5.3, §6, M-D2, AE-6 | POSITION RECORDED by ECOS-E:5 (Spaces slot — provider-owned declaration, no independent identity; ladder = 1 registry identity + 2 declaration levels + 1 observation subject, within ADR-0101 §5.3) — ROUTED — AE-6; retirement candidate pending ECOS-E:7 | B |
| CED-15 | ECOS-E:4 | Approximate retrieval produces condition-bearing result sets (index state, scan strategy, shared-index tenant interference) vs the platform protocol's determinism requirement and the Replay Principle | Missing capabilities | E-4 Report §5.4, M-D5, AE-7 | POSITION RECORDED by ECOS-E:5 (fidelity conditions as declaration content: kind reachability\|fidelity, scope incl. state) — representation resolved; **protocol-vocabulary question remains ROUTED — AE-7 pending ECOS-E:7 validation** | B |
| CED-16 | ECOS-E:4 | Mutation–persistence metadata interaction (TTL clearing/transfer, DEL synthesis on expiry, policy-driven expiration, versioned overwrite) is observable provider behaviour with no representation | Missing metadata | E-4 Report §5.5, M-D3 | POSITION RECORDED by ECOS-E:5 (capability semantics attributes: ttl-interaction, ttl-transfer, expiry-propagation, overwrite-semantics, ordering, atomicity; Space lifecycle-policy for policy-driven expiration) — resolved-within-baseline proposed | B |
| CED-17 | ECOS-E:4 | Embedding ownership postures (internal-deterministic / injected-configured / external-supplied) plus storage-side vector-native drift (S3 vector buckets) cross the family boundary | Escalation (existing CR-002 evidence) | Evidence B §11, M-D4 | ROUTED — POSITION RECORDED by ECOS-E:5 (Embedding Participation slot: postures A/B/C declared; no capability-token claim; no protocol-placement decision) — CR-002 remains ROUTED / Remain Open; ownership untouched | B / Cross-Stream |

### 4.4 ECOS-E:6 — Reference AI Providers (Streams A+C, 2026-11-05)

Evidence basis: `ECOS-E-6-REFERENCE-AI-PROVIDER-VALIDATION-REPORT.md`
(§4 Phase-1 runtime evidence — harness `tests/unit/test_ecose6_reference_ai_provider_validation.py`, evidence pair `tests/results/ECOS/ECOS-E/ECOS-E-6-reference-ai-provider-validation.{log,xml}` (13 passed, incl. live Ollama invocation), live evidence pack `ECOS-E-6-live-invocation-evidence.json`; §5 Enforcement Surface Inventory + ADR-0068 disposition; §6 FC-001 findings + Appendix A matrix; §7 PR/CR dispositions). Validation/implementation-class work unit (implementation authority LIMITED); no contract or architecture decision contained in any entry.

| ID | Work Unit | Observed Pressure | Type | Evidence | Disposition | Stream |
|---|---|---|---|---|---|---|
| CED-18 | ECOS-E:6 | Registry entry version is hardcoded `"1.0.0"` (`providers/registry.py:258-262`); a provider's declared version is not consumable through registration/admission; two registration paths (`register` vs `register_backend`) carry different enforcement depth | Missing metadata | E-6 Report §5, §7 (CR-003) | OPEN — consumption gap; CR-003 Retirement Candidate Confirmed; no architecture change | A |
| CED-19 | ECOS-E:6 | Capability declarations are inert at selection/invocation: `supported_models` unchecked (live-verified — model outside declared set accepted end-to-end); `supports_tools` ungated (`tool_governance.py:116` — diagnostic-only); streaming gate fail-open on capability lookup failure (`provider_runtime.py:272-274`); certification engine implemented but unwired from admission | Missing consumption vocabulary | E-6 Report §4 DV-2/DV-3/DV-4, §5 DV-6, §7 PR-1/PR-2 | OPEN — PR-1 REMAIN OPEN; PR-2 REMAIN OPEN with escalation-candidate status retained for authority (declaration inertness live-demonstrated) | A / C |
| CED-20 | ECOS-E:6 | Declarative bundle discovery (`ensemble/providers/loader.py`, canonical; `chorais/x10/providers/` forwarding shim with unmigrated duplicate schema) is disjoint from the runtime invocation registry; bundle `persona_compatibility`/`governance_compatibility` schema-validated at load but stripped at hub ingestion (`execution/discovery.py:1807-1814`) — dead data at runtime | Missing integration | E-6 Report §4 DV-1, §5 DV-6 | OPEN — recorded pressure; no self-created concern record; consumer ECOS-E:7+ / authority | A |
| CED-21 | ECOS-E:6 | Provider configuration has no platform channel: env vars / constructor args are the only working mechanisms (`cognition/provider/dispatcher.py:23`, `ollama.py:24-28`, `providers/external_adapter.py:20-33`); chord providers block is a free-form map (`chord/grammar/Chord.g4:383-385`, `mapValue` ~:940-943) but values are unconsumed on the scena AST path; bundle schema carries no config/secret fields; no secret channel exists (`runtime/trace_governance.py:106-125` is post-hoc key-name detection only) | Missing declaration + validation mechanism | E-6 Report §6 (FC-001 findings + Appendix A matrix) | OPEN — FC-001 answered: C2/C6 SUPPORTED WITH PRESSURE; chord burden met (existing syntax sufficient); decision reserved to authority | A / Cross-Stream |

## 5. ECOS-I Routing Summary

Five escalation candidates graduated to explicit **ECOS-I Concern Records**
(authority-directed 2026-11-05), tied to the Architecture Escalation Register
(Classification Report §10). **ECOS-E:2 reviewed all five (2026-11-05)** —
outcomes recorded in each record and summarised:

| Concern Record | Concern | Source | ECOS-E:2 Outcome |
|---|---|---|---|
| `ECOS-I-CR-001-transport-encoding-declaration.md` | Transport / encoding declaration | AE-1 (D-1) | Position recorded (surface `encodings`); retirement candidate pending ECOS-E:6 |
| `ECOS-I-CR-002-embedding-boundary.md` | Embedding boundary (AI/Memory/Knowledge) | AE-2 (D-2) | AI-side represented (condition scopes + model profiles); **cross-family question remains ROUTED** |
| `ECOS-I-CR-003-provider-identity-granularity.md` | Provider identity granularity | AE-3 (D-3) | Position recorded (per-provider identity, per-surface declarations, within ADR-0101); retirement candidate pending ECOS-E:6 |
| `ECOS-I-CR-004-deployment-gated-capability-semantics.md` | Deployment-gated capability semantics | AE-4 (D-6) | **AE-4 CONFIRMATION COMPLETED** — baseline sufficient with declaration-level conditions; retirement candidate pending ECOS-E:6 |
| `ECOS-I-CR-005-authentication-posture-metadata.md` | Authentication posture metadata | AE-5 (D-5) | Declaration home recorded (descriptive); **remains ROUTED** — contract adoption is ECOS-I/ECOS-H disposition |

CED-9 (DE-2/DE-3, inherited from opening A3-6) remains OPEN — untouched by
ECOS-E:1, ECOS-E:2 and ECOS-E:3; no declaration-format decision authorised.

ECOS-E:3 (2026-11-05) added no new ECOS-I concern records: no pressure
reached ARCHITECTURAL CONCERN level. PR-1/CED-10 and PR-3/CED-12 are
recorded as consumption-guidance questions owned by ECOS-E:6. PR-2/CED-11
is an **escalation candidate held for authority** — it graduates to an
ECOS-I concern record only if ECOS-E:6 validation shows architectural
strain in model-profile matching/selection. Full detail:
`ECOS-E-3-AI-PROVIDER-ENGINE-ASSESSMENT-REPORT.md` §7, §10.

**Authority disposition — ECOS-E:2 closure (2026-11-05,
`ECOS-E-2-AUTHORITY-CLOSURE-STATEMENT.md`):** CED-1/3/4/8 accepted as
**resolved through modelling position**; CED-5/6 accepted as **assessed
within the baseline**; CED-2/7 **remain routed** (CR-005 / CR-003
respectively; CR-003 is a retirement candidate pending ECOS-E:6). "No
ledger entry resulted in an authorised architecture modification."
Object Model v1 promoted to the **official ECOS-E declaration baseline**
for successor work units within the tranche.

**Authority disposition — ECOS-E:3 closure (2026-11-05,
`ECOS-E-3-AUTHORITY-CLOSURE-STATEMENT.md`):** PR-1/PR-3 dispositions
accepted — OPEN, consumer ECOS-E:6, **no escalation authorised**. PR-2
accepted as OPEN, consumer ECOS-E:6, and recorded by authority as "the
strongest escalation candidate identified by ECOS-E:3" — no ECOS-I concern
record authorised at this stage; validation remains required. PR-1…PR-3
are "validation questions … not presently architecture questions."
ECOS-E:6 inherits validation of CED-10/11/12 and the ADR-0102 §13
obligations (Enforcement Surface Inventory; ADR-0068 Disposition).

ECOS-E:4 (2026-11-05) created no new ECOS-I concern records and resolved
no concerns. Two escalation candidates were recorded and held for
ECOS-E:5 validation: **AE-6** (memory-space identity level — expected to
be absorbed as object-model content, mirroring the D-4/CED-4 pattern)
and **AE-7** (retrieval fidelity vs deterministic replay — the tranche's
second-strongest candidate, mirroring the PR-2 handling posture). No
pressure reached ARCHITECTURAL CONCERN. Embedding-posture evidence was
recorded into **ECOS-I-CR-002** (which remains ROUTED / Remain Open;
not resolved). Full detail:
`ECOS-E-4-MEMORY-PROVIDER-CLASSIFICATION-REPORT.md` §7, §10.

ECOS-E:5 (2026-11-05) reviewed AE-6 and AE-7 as mandatory and created no
new ECOS-I concern records (self-creation prohibited; escalation remains
an authority act). **AE-6**: Resolved Within Baseline — position recorded
(ladder = one registry identity, three declaration/observation levels,
no new identity machinery, within ADR-0101 §5.3); retirement candidate
pending ECOS-E:7, mirroring the AI track's CR-003 shape. **AE-7**:
Position Recorded — remains escalation candidate pending ECOS-E:7
validation (the runtime-protocol determinism question is not resolvable
at object-model level; PR-2 posture). **CR-002**: memory-side
representation now recorded (Embedding Participation slot, postures
A/B/C); disposition unchanged — ROUTED / Remain Open. Full detail:
`ECOS-E-5-MEMORY-PROVIDER-OBJECT-MODEL-V1.md` §9, §11.

**Authority disposition — ECOS-E:4 closure (2026-11-05,
`ECOS-E-4-AUTHORITY-CLOSURE-STATEMENT.md`):** CLOSED — SUCCESSFUL. The
work unit "identified a universal identity ladder, condition-bearing
persistence, replay-oriented recovery models, retrieval-fidelity
conditions, and three embedding ownership postures. No concern records
were resolved. All escalation candidates remain appropriately routed."
CED-13…17 stand as recorded pressure. AE-6 and AE-7 held for ECOS-E:5
validation (ECOS-I routed candidates only if strain emerges there);
CED-17/CR-002 remains ROUTED / Remain Open with evidence delivered. "The
resulting evidence base is sufficient to support ECOS-E:5 Memory
Provider Object Model Discovery."

**Authority directive — ECOS-E-FC-001 (2026-11-05):** Future Concern,
Provider Configuration / Admissibility / Configuration Ownership, consumer
ECOS-E:6. Recorded as a routing input, not a pressure entry — no CED
created. Full record:
`ECOS-E-FC-001-provider-configuration-admissibility-and-configuration-ownership.md`
(DQ-C1…DQ-C6; hypothesis validation or falsification; explicit
non-decisions: no new Chord/Scenario syntax, no ADRs, no architecture,
configuration or trust changes — discovery and validation only).

**Authority disposition — ECOS-E:5 closure (2026-11-05,
`ECOS-E-5-AUTHORITY-CLOSURE-STATEMENT.md`):** CLOSED — SUCCESSFUL. Memory
Provider Object Model v1 "faithfully represents the memory-provider
landscape observed during ECOS-E:4" and is **PROMOTED to the Current
Memory Declaration Baseline** for successor Memory-track work. AE-6:
**RESOLVED WITHIN BASELINE** — provider retains registry identity; store
and space remain provider-owned declarations; content remains an
observation subject; "no new identity machinery is authorised" —
retirement candidate pending ECOS-E:7 validation. AE-7: **OPEN** —
fidelity/reachability distinction "accepted for modelling purposes";
"whether runtime consumption requires fidelity vocabulary remains
unresolved" — consumer ECOS-E:7; "the strongest Memory-track escalation
candidate; no ECOS-I concern record is authorised." CR-002:
disposition unchanged — ROUTED / Remain Open; "no concern-state change
authorised." Coverage PASS accepted; unknowns preserved; "no evidence
was excluded."

**Authority directive — ECOS-E-FC-002 (2026-11-05):** Future Concern,
Abyss / Memory Boundary Assessment, primary consumers **ECOS-E:7 and
ECOS-E:8** (explicitly not ECOS-E:6, which already carries Reference AI
Providers, ADR-0102 §13, ADR-0068, PR-1…3, CED-10…12, and FC-001).
Determine whether Abyss is a Memory Provider / Composite Memory System /
Knowledge Substrate / Distinct Provider Family / other — comparison and
classification only, no redesign. Recorded as a routing input, not a
pressure entry — no CED created. Full record:
`ECOS-E-FC-002-abyss-memory-boundary-assessment.md` (DQ-A1…A5;
explicit non-decisions: no Abyss architecture, no memory architecture
changes, no new provider families, no ADR modifications, no concern
resolution; closure condition: explain whether Abyss belongs inside /
above / beside / or outside the Memory Provider family, with evidence).
Sequencing recommendation recorded by authority: close ECOS-E:5 →
commission ECOS-E:7 → carry FC-002 as an inherited future concern →
evaluate FC-002 after ECOS-E:7 and before final Memory-track validation.

**ECOS-E:6 validation record (2026-11-05):** PR-1/CED-10 **REMAIN OPEN**
(new evidence: only condition vocabulary in the provider path is
fallback error-type conditions; no architectural strain demonstrated).
PR-2/CED-11 **REMAIN OPEN — escalation-candidate status RETAINED for
authority, evidence materially strengthened**: declaration inertness was
live-demonstrated (a model outside the adapter's declared
`supported_models` was accepted through selection→invocation→observation
with no gate consulting the declaration). Whether that constitutes
architectural strain is reserved to authority; no concern record was
self-created. PR-3/CED-12 **REMAIN OPEN** (new evidence: streaming gate
consumes a single adapter-level boolean while reachability is
transport-surface-specific — production transport forces `stream:false`
vs adapter `supports_streaming: true`, live-observed).
CR-001/CR-003/CR-004 reviewed — **Retirement Candidate Confirmed** for
all three (outcomes recorded in the Validation Report §7; concern-record
closure remains an authority act). ADR-0102 §13 obligations completed:
Enforcement Surface Inventory recorded with per-surface CONSUME
dispositions (six minimum surfaces, none superseded); **ADR-0068
disposition: SUPERSEDED — confirmed**, corroborating the CORE-D2 record
(docs-layer catalogue never ratified; documentation-only by its own
Decision; no live register; ECOS-E:6 introduces no new catalogue).
FC-001 answered with the completed Appendix A matrix: C2/C6 **SUPPORTED
WITH PRESSURE**; existing Chord syntax sufficient for configuration
value carriage (burden "prove existing Chord insufficient" NOT met); CED-18…21
recorded in §4.4. Full detail:
`ECOS-E-6-REFERENCE-AI-PROVIDER-VALIDATION-REPORT.md` §4–§8.

**Authority disposition — ECOS-E:6 closure (2026-11-05,
`ECOS-E-6-AUTHORITY-CLOSURE-STATEMENT.md`):** disposition **CLOSED —
SUCCESSFUL**; primary question answered YES accepted — recorded
consumption-vocabulary pressures and not recorded architecture
failures. ADR-0068 **SUPERSEDED** accepted, no replacement catalogue
authorised. PR-2 **REMAIN OPEN — strongest AI-track escalation
candidate**: declaration inertness accepted as live-demonstrated and
evidence materially strengthened, but architecture strain has not yet
been demonstrated; no ECOS-I concern record authorised; consumer Future
Validation Work. CR-001/CR-003/CR-004 retirement candidates confirmed
by authority (closure remains an authority act). CED-18…21 accepted as
valid observations describing consumption pressure rather than
architecture failure; no architecture modification authorised. ECOS-E:6
findings (Validation Report, FC-001 Matrix, Enforcement Surface
Inventory, ADR-0068 Disposition, PR-1/2/3 validation outcomes,
CED-18…21, concern-review outcomes) promoted to the mandatory inherited
evidence set for ECOS-E:7 and ECOS-E:8.

**ECOS-E:7 assessment record (2026-11-05):** assessment-class work
unit; no new CED entries created — no novel pressure beyond the
recorded set was observed. CED-13 **RESOLVED WITHIN BASELINE
(proposed)** — persistence trait attributes + conditions consume as
designed (MA-M4); standardisation deferred to ECOS-E:8. CED-14
**RESOLVED WITHIN BASELINE (proposed)** — Spaces slot absorbs the L3
level; no new identity machinery needed (MA-M1/MA-M3); AE-6 retirement
candidate confirmed by assessment. CED-15 **REMAIN OPEN** —
representation resolved; protocol-vocabulary question remains routed
to AE-7, now BASELINE PRESSURE with escalation-candidate status
retained for authority. CED-16 **RESOLVED WITHIN BASELINE (proposed)**
— capability semantics attributes + Space lifecycle-policy +
observations (MA-M6). CED-17 **REMAIN OPEN — CR-002 unchanged** —
Embedding Participation consumed as declaration; ownership untouched
(MA-M8). Primary question answered **YES** with recorded
consumption-vocabulary pressures; the Memory track reconfirms the
ECOS-E:6 finding that the baseline gap pattern is declaration
consumption, not architecture. FC-002 boundary assessment produced:
Abyss sits **BESIDE** the Memory Provider family (assessment-level
determination; final disposition reserved to authority). Full detail:
`ECOS-E-7-MEMORY-PROVIDER-ENGINE-ASSESSMENT-REPORT.md` §4–§10.

**Authority disposition — ECOS-E:7 closure (2026-11-05,
`ECOS-E-7-AUTHORITY-CLOSURE-STATEMENT.md`):** disposition **CLOSED —
SUCCESSFUL**; primary question answered YES accepted — recorded
consumption-vocabulary pressures and not architecture failures;
Memory track independently reproduces the AI track's pressure family
(declaration content → declaration consumption → runtime consumption,
rather than architecture insufficiency) — accepted as significant
evidence for future validation work. Sufficiency classifications
accepted: 2 SUFFICIENT / 6 SUFFICIENT WITH GUIDANCE / 1 PRESSURE /
0 DEFICIENCY / 0 ARCHITECTURAL CONCERN. **AE-6 RESOLVED WITHIN
BASELINE — RETIRED; AE-6 is hereby closed.** AE-7 REMAIN OPEN —
escalation candidate retained, consumer ECOS-E:8, no ECOS-I concern
record authorised. CED-13/14/16 Resolved Within Baseline (accepted);
CED-15/17 Remain Open (retained pending future validation evidence).
FC-001 transferability accepted; no configuration-standardisation act
authorised; findings mandatory inherited inputs to ECOS-E:8.

**Authority disposition — ECOS-E-FC-002 (2026-11-05,
`ECOS-E-FC-002-DISPOSITION-AND-SUCCESSOR-ROUTING.md`):** disposition
**BOUNDED — CLOSED FOR ECOS-E**; assessment finding accepted that
Abyss sits **BESIDE** the Memory Provider family (overlap at
persistence/storage substrates/replay adjacency insufficient for
inclusion). No further Memory-track work required. Successor routing:
future concern **DX-FC-ABYSS-001 — Abyss Provider Expansion** created
at `.fugue/future/dx/DX-FC-ABYSS-001-abyss-provider-expansion.md`
under the DX / Knowledge / Content lineage (explicit non-scope:
memory providers, memory retrieval, similarity search, vector recall,
memory object models). Programme intent: Abyss remains a distinct
provider family; its future evolution is not Memory Provider
Expansion.

**FC-003A executed (directive recorded verbatim at
`ECOS-E-FC-003A-provider-configuration-consumption-assessment.md`; outcome
`ECOS-E-FC-003A-PROVIDER-CONFIGURATION-CONSUMPTION-MODEL-V1.md`; session
log §30):** Provider Configuration Consumption Model v1 produced. Closure
answer: configuration is **not yet consumable end-to-end, but the gap is
WIRING, not missing baseline capability** — two bounded hops: G-1 admission
validation (mechanism absent, seam present:
`providers/registry.py:294-342` + config snapshot
`registry_entry_boundary_adapter.py:486-494`) and G-2 hydration→runtime
consumption (mechanism present, wiring absent:
`runtime/hydration.py:821-897` produces `RuntimeProviderInstance.config`
consumed by nothing; invocation uses `provider_runtime.py:137-141`).
Hydration confirmed **present but unwired**; pattern identical across AI
and Memory families (DQ-CA-6). CED-21 evidence **refined without
disposition change** (the ledger's core claim — no platform channel to
admission/invocation — stands; refinement: scena providers values are
consumed at hydration, unconsumed only downstream). FC-003B recommended as
justified, wiring-scoped; typed configuration schemas remain ADR-0101 §5.3
reserved; secret channel remains CR-005/ECOS-H. FC-003A disposition awaits
authority review.

**FC-003A disposition recorded verbatim
(`ECOS-E-FC-003A-AUTHORITY-DISPOSITION.md`):** **CLOSED — SUCCESSFUL.**
Configuration Consumption Model v1 adopted with the validated ownership
model. G-1 and G-2 both **BOUNDED — IMPLEMENTATION JUSTIFIED**. Typed
configuration schemas, secret channels, credential/trust architecture, and
ADR modifications explicitly not determined. **FC-003B authorised**, limited
to Configuration Consumption Implementation within the already identified
seams; no architecture redesign authorised.

**FC-003B executed (`ECOS-E-FC-003B-provider-configuration-consumption-implementation.md`;
outcome `ECOS-E-FC-003B-CONFIGURATION-CONSUMPTION-IMPLEMENTATION-REPORT.md`;
session log §32):** both bounded hops implemented within the identified seams
— no architecture, ADR, Chord grammar, manifest-schema, or scenario change.
**G-1 admission validation closed**: opt-in registration-seam hook (base
registry no-op; provider + memory registry overrides) validating declared
`configuration_requirements` — required missing rejects
(`ProviderMetadataError` / `MemoryMetadataError`), undeclared supplied values
warn (`X7402` / `X7A02`), redacted `configuration_admission` metadata domain
recorded (key names only, `redacted: True`). **G-2 hydration → runtime
consumption closed for both families**: canonical declaration carriage on the
runtime context, hydration bridge from chord `providers` map-form values,
AI-side merge with deterministic precedence request > declaration > context
(selection declaration-blind, unchanged) with declared `max_tokens: 77`
reaching the Ollama wire as `options.num_predict`; memory-side declaration
config consumed by `memory_retrieve` for the resolved backend (durable SQLite
e2e demonstrated). **I-1 provenance closed**: `configuration_provenance`
per-key origin (`context` / `declaration:<alias>` / `request`) + memory
`config_source` log line — key names only; secret non-exposure test-asserted.
Validation: 16/16 FC-003B suite; full `tests/unit` 9858 passed, 4 skipped;
touched suites green. Honest findings recorded, not repaired: F-1 pre-existing
no-declaration memory retrieval positional gap (baseline evidence, supports
FC-003A finding); F-2 declaration config beyond `temperature`/`max_tokens` has
no backend carriage today (consumption-vocabulary pressure, consistent with
CED-21 / PR-2 — the platform can now carry configuration end-to-end; which
keys each backend consumes remains provider-backend contract surface).
**CED-21 candidate disposition *Resolved Within Baseline* PROPOSED for
authority — not applied.** FC-003B disposition awaits authority; ECOS-E:8
remains uncommissioned.

**FC-003B directed validation review executed (authority validation
request `ECOS-E-FC-003B-AUTHORITY-VALIDATION-DISPOSITION.md` —
IMPLEMENTATION COMPLETE, validation REQUIRED; report
`ECOS-E-FC-003B-VALIDATION-REVIEW-REPORT.md`; session log §33):** live
production-path evidence — no synthetic-only proof. **V-1 (AI):** declared
`max_tokens` (chord-authored) altered live provider execution on a real
Ollama endpoint (llama3.1:8b): max_tokens=5 → 3 words vs max_tokens=120 →
60 words, identical prompt/model/provider; negative admission
live-demonstrated on the production backend family. **V-2 (Memory):**
declared `top_k` altered durable SQLite retrieval behaviour (1 vs 3
entries) with durability proven by reopening the store from disk; negative
admission live-demonstrated. **V-3:** all five trace surfaces surfaced
(requirement/value origin, redacted admission, hydration, consumption);
I-1 redaction holds. **V-4:** consumed — AI `max_tokens` (wire
`num_predict`), memory `top_k` (retrieval behaviour); **carried only** —
AI `mirostat` (live confirmation of the consumption-vocabulary pressure
family, F-2/CED-21/PR-2); construction-channel — memory `db_path`
(deployment channel + admission; declaration channel reaches operation,
not construction — recorded boundary). Success condition MET:
Configuration → Consumption → Behavioural Effect for both families.
**ECOS-E:8 inherits a VALIDATED consumption path.** CED-21 candidate
disposition *Resolved Within Baseline* remains PROPOSED for authority —
now with live behavioural-effect evidence. FC-003B closure awaits
authority disposition.

**Authority directive — ECOS-E-FC-004 (2026-11-05):** Future directive,
Provider Configuration Governance (Governance · Documentation · Validation
Preparation; consumers ECOS-E:8, Provider Documentation, future provider
families; origin FC-001/FC-003A/FC-003B). Governance expectations for
consumed vs carried configuration: O-1 consumed-configuration documentation
(DQ-O1-1…3), O-2 unknown-configuration handling (Ignore / Warn / Reject;
DQ-O2-1…3, enforcement ownership). Explicit non-decisions: configuration
architecture, schema systems, secret channels, trust architecture, ADR
modifications, provider runtime changes. Authority note (verbatim): FC-004
is governance-only and must not reopen FC-001 or FC-003 decisions — the
configuration path is established; FC-004 governs its use. Recorded as a
routing input, not a pressure entry — no CED created. Mandatory inputs:
FC-003B Validation Review, PR-2, CED-21. Tranche map updated: FC-004
inserted after FC-003B, before ECOS-E:8. Full record:
`ECOS-E-FC-004-provider-configuration-governance.md`.

**Authority directive update — ECOS-E-FC-004 (2026-11-05,
`ECOS-E-FC-004-DIRECTIVE-UPDATE.md`):** Scope Expansion / Clarification.
A fourth candidate governance posture — **Filtered** (unknown configuration
keys removed prior to provider execution; provider receives only recognised
settings) — added to workstream O-2, alongside Ignore / Warn / Reject. New
discovery question **DQ-O2-4**: whether Filtered is a distinct posture
(transparency, safety, determinism, admission complexity, provider
simplicity, debuggability, future families). Explicit guidance: Ignored and
Filtered make different guarantees and shall not be treated as equivalent
unless evidence demonstrates functional indistinguishability. No governance
decision authorised; illustrative example does not authorise
implementation. Recorded as a routing refinement — no CED created.

**Authority commission — ECOS-E-FC-004 (2026-11-05,
`ECOS-E-FC-004-provider-configuration-governance-commission.md`):**
Status **COMMISSIONED** (Governance · Documentation · Validation
Guidance; consumers ECOS-E:8, ECOS-E:9, future provider families). The
commission supersedes the OPEN directive and directive-update in
*content only* (all three remain recorded). Primary question reframed:
how should provider configuration be **documented, validated,
disclosed, and governed** once configuration consumption exists — FC-001
answered where configuration lives, FC-003 how it is consumed, FC-004
how it is governed. O-1 expanded to DQ-O1-1…4 (disclosure obligation;
8-field minimum documentation structure incl. Filtered and Behavioural
Effect; publication surfaces; documentation audience and repo
placement). O-2 evaluates four postures **Ignore / Warn / Reject /
Filtered** (DQ-O2-1…4) with Governance Clarification definitions —
Ignored = unknown configuration reaches the provider and may be
silently unused; Filtered = removed before provider consumption; the
postures shall not be treated as equivalent unless evidence
demonstrates functional indistinguishability; no preferred outcome
authorised. Binding: governance-only — no architecture, Chord,
Scenario, secret-channel, trust-model, typed-schema, or ADR changes;
shall not re-open FC-001, FC-003A, or FC-003B; no implementation.
Recorded as a routing input, not a pressure entry — no CED created.

**FC-004 executed (`ECOS-E-FC-004-PROVIDER-CONFIGURATION-GOVERNANCE-REPORT.md`;
session log §36):** governance findings only — no implementation, no
FC-001/FC-003 decision reopened. **Platform expectation (DQ-O2-2):
consumed-or-disclosed** — silent-and-undisclosed configuration
inertness is the only prohibited state (governing evidence: live
`mirostat` carried-only observation, PR-2 declaration-inertness
hazard). **Postures:** Reject **ADOPTED** (implemented; bounded to
missing-required/malformed — unknown keys NOT rejected, live evidence
shows unknown keys are the normal surface of family evolution); Warn
**ADOPTED** (implemented; X7402/X7A02 admission warnings); Ignore
**PERMITTED** conditional on disclosure; **Filtered RESERVED** —
DQ-O2-4 confirms it is a **distinct posture** (removal before provider
consumption vs silent carriage; different guarantees from Ignored),
adoption deferred pending a machine-readable consumed-configuration
surface and a hydration→runtime enforcement seam (both exceed FC-004
scope; future home identified between hydration and provider runtime).
**Enforcement ownership (DQ-O2-3, no architecture change):** admission
owns reject/warn conformance (implemented); provider implementation
owns consumption; provider runtime owns carriage/precedence/provenance
(implemented); provider families own disclosure. **Documentation
(DQ-O1-1…4):** providers shall disclose Consumed / Carried / Required /
Optional configuration; 8-field structure + family Consumption Surface;
recommended placement **`docs/providers/configuration.md`**
(operator/deployment-author audience; beside existing
`docs/providers/capabilities.md` and `docs/providers/provider_binding_v1.md`;
`docs/guides/configuration.md` is platform configuration — different
concern, should link); machine-readable source of truth = registry
`configuration_requirements` + redacted `configuration_admission`
(already implemented); NOT routed through certification (ADR-0068
SUPERSEDED, no replacement authorised); equal obligations across AI /
Memory / future families. Doc page **NOT authored** — recommendation
only, authoring offered for authority approval. **CED-21 candidate
disposition *Resolved Within Baseline (governance-bounded)* PROPOSED
only — not applied.** PR-2 untouched (strongest AI-track escalation
candidate, retained for authority); CR-005 unchanged (key names only);
CR-001/003/004 retirement candidates confirmed (closure remains an
authority act). FC-004 disposition awaits authority review; ECOS-E:8
remains uncommissioned.

**Authority dispositions — FC-003B and FC-004 closure (2026-11-05,
`ECOS-E-FC-003B-AUTHORITY-CLOSURE-STATEMENT.md`,
`ECOS-E-FC-004-AUTHORITY-CLOSURE-STATEMENT.md`):** recorded in sequence
by authority to keep the record clean — FC-003B closed before FC-004,
and FC-004 closed before its implementation commission, so FC-004B does
not read as a continuation of unresolved governance work.

FC-003B **CLOSED — SUCCESSFUL**: G-1/G-2/I-1 closed; live validation
accepted for both provider families; provider configuration is now
**Declared → Carried → Validated → Hydrated → Consumed → Observed**
within the accepted baseline. **CED-21: RESOLVED WITHIN BASELINE — the
concern is hereby closed** (the §4.4 row stands as the original
observation record; this disposition is the closing act). The F-2
carriage-vs-consumption per-key surface remains provider-family
contract surface, now governed under FC-004 outcomes.

FC-004 **CLOSED — SUCCESSFUL**: governance determinations adopted —
**Reject ADOPTED** (missing required values, malformed declarations);
**Warn ADOPTED** (unknown/undeclared configuration at admission);
**Ignore PERMITTED** only when disclosed, documented, and observable
under the consumed-or-disclosed principle; **Filtered RECOGNISED /
DISTINCT / RESERVED** (not authorised for implementation under FC-004).
**Consumed-Or-Disclosed adopted as the platform expectation — silent
and undisclosed inert configuration is prohibited.** Provider
families must expose Required / Optional / Consumed / Ignored /
Defaulted configuration surfaces in both operator-visible and
machine-readable forms.

**Authority commission — ECOS-E-FC-004B (2026-11-05,
`ECOS-E-FC-004B-provider-configuration-governance-implementation.md`):**
Provider Configuration Governance Implementation, **COMMISSIONED**
(Implementation · Documentation · Provider Governance; consumers
ECOS-E:8, future provider families, future engine families; origin
FC-004). Implement the FC-004 governance outcomes as reusable standards:
GI-1 canonical reference `docs/providers/configuration.md`; GI-2
provider configuration blueprint; GI-3 machine-readable alignment with
`configuration_requirements` / `configuration_admission` registry
metadata; GI-4 engine-admissibility documentation (provider vs engine
configuration); GI-5 future-family onboarding template. Addenda: A1
acceptance matrix (DOC/MR/CON/GOV validations), A2 provider blueprint
(normative template), A3 engine blueprint (providers consume
configuration, engines govern configuration — now normative following
FC-001/FC-003A/FC-003B). Additional acceptance criterion: FC-004B is
not complete until at least one AI provider and one memory provider
are documented using the canonical provider template and at least one
engine surface is documented using the engine template. Explicit
exclusions: Filtered enforcement, schema introduction, secret channels,
trust-model changes, ADR modifications, provider runtime changes. No
further governance discovery is authorised. Recorded as an execution
commission — no CED created.

**Authority disposition — ECOS-E-FC-004B (2026-11-05,
`ECOS-E-FC-004B-AUTHORITY-CLOSURE-STATEMENT.md`):** disposition
**CLOSED — SUCCESSFUL**; closure question answered **YES** — provider
and engine configuration governance implemented as reusable, documented
standards without architecture modification. GI-1…GI-5 all **COMPLETE**:
canonical reference (`docs/providers/configuration.md`), provider
blueprint (normative starting point for future provider-family work),
machine-readable alignment accepted, engine blueprint ("providers
consume configuration; engines govern configuration" accepted as an
**authoritative programme position**), future-family onboarding template
(future ECOS families inherit governance/documentation/admission/
validation expectations through it rather than re-discovering FC-001
through FC-004). Acceptance matrix DOC/MR/CON/GOV all PASS accepted;
additional acceptance criterion satisfied (one AI provider ✓, one memory
provider ✓, one engine surface ✓). Filtered review: distinct,
recognised, reserved; **Filtered ≠ Ignore**; adoption deferred pending
future authority action — no implementation authorised. Programme
progression recorded: FC-001 (where configuration lives) → FC-003 (how
it is consumed) → FC-004 (how it is governed) → FC-004B (how it is
documented, standardised, and transferred) — **the Provider
Configuration workstream is complete.** Successor inheritance:
ECOS-E:8 and all future provider/engine families inherit configuration
ownership, consumption, governance, documentation, provider blueprint,
engine blueprint, and family onboarding template as **mandatory
inherited inputs**. Configuration governance now exists as operational
programme assets (documentation), no longer dependent exclusively on
tranche history or governance reports.

Full escalation detail: Classification Report §10; object-model outcomes:
`ECOS-E-2-AI-PROVIDER-OBJECT-MODEL-V1.md` §11; memory object-model
outcomes: `ECOS-E-5-MEMORY-PROVIDER-OBJECT-MODEL-V1.md` §9, §11.

*This ledger is maintained tranche-level. Subsequent work units append
entries in §4 with their own subsection. Nothing here amends the accepted
baseline.*