# F14-D4-D11 — Understanding Capability Matrix

Deliverable: F14-D4-D11 (F:14:4 estate — requested by AUTHORITY-ECOS-F-14-4-DECISION-01 §5)
Purpose: the authoritative bridge between **F:14 Infrastructure Realisation** and **F:15 Understanding Realisation**; prerequisite artefact for any future F:14 closure recommendation or F:15 opening commission (AD §8).

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY REVIEW

Execution date: 2026-12-02 · Lattice HEAD `4cc637f` · Chorais HEAD `074b1877` · Register Revision 14
Evidence bases: F:14:4 execution estate (`ECOS-F-14-4-scenarios.log`, d1–d10 matrices) and the ECOS-F-14-DS corpus estate (`ECOS-F-14-DS-scenarios.log`, `ECOS-F-14-DS-modeA-tests.log`, `tests/scenarios_test.go` TestLS1..TestLS7), all executable.

---

## 1. Column Semantics and Status Legend

| Column | Meaning | Evidence standard |
|---|---|---|
| Defined | A declared contract class / ratified surface defines the capability | `contracts/families/*.yaml` class entries (all `status: field-level-implemented, generation: active` under Register Revision 14) + regeneration gates |
| Stored | The artefact can be persisted through a certified provider path and retrieved | CLI create/enumerate/show transcripts, or demonstrator ADMIT/INSPECT lines |
| Addressable | Canonical address assignment + resolution + verification through the addressing system | `address://` outputs, `ADDRESS: VERIFY PASS`, DM-1 chain resolution |
| Discoverable | Locatable through the discovery estate (DM-1 chain / registry queries) with outcome appropriate to visibility gates | `discover`/`query` transcripts, ordering digests, content-free denials |
| Executable | Participates in an executable process producing behaviour (record lifecycle, or production/execution machinery) | exit-coded commands, typed refusals, demonstrator run lines, test assertions |
| Evolvable | Can change over time through recorded, typed evolution | SUPERSEDED successor chains, UPS-9 refusals, confidence evolution |

Status values (AD §5): **IMPLEMENTED / PARTIAL / MISSING / DEFERRED**.
**DEFERRED** is used only where the absent capability is explicitly named in the F:15
provisional boundary (AD-14-UL-3) — i.e. routed by the Authority, not merely absent.
All other absences are **MISSING** with the executable negative evidence cited.

Standing instruction honoured: cells are graded by executed evidence only; absence
evidence (typed refusals, digest invariance, scope denials) is cited with the same
rigour as positive evidence.

## 2. The Matrix

| Capability | Defined | Stored | Addressable | Discoverable | Executable | Evolvable |
|---|---|---|---|---|---|---|
| **Assertion** (FA-ASSERTION) | IMPLEMENTED — `contracts/families/fa-knowledge.yaml:33` (field-level-implemented; Contradictions, PCP, Canonical Confidence); regeneration gates pass | IMPLEMENTED — `registry create -payload` across Filesystem/SQLite/Postgres (F:14-3 provider gates); round-trip import/export (AC-B3-6); ET-1 duplicate refusal fail-closed | IMPLEMENTED — `assertion://<id>`; `ADDRESS: VERIFY PASS`; DM-1 chain resolution; 45-class object mapping (F:14-2B) | IMPLEMENTED — `discover -class FA-ASSERTION` returns candidates; persisted discovery records; monotonic narrowing (LS-1/3/7) | IMPLEMENTED — full CLI lifecycle create/update/retire/import/export/verify (F:14-3B gates); UPS-2 succession | IMPLEMENTED — UPS-2 successor chains, tip authority, retained history (LS-2/LS-5; `TestLS5KnowledgeEvolution` PASS) |
| **Perspective** (FA-PERSPECTIVE) | IMPLEMENTED — `fa-knowledge.yaml:594` (field-level-implemented) | IMPLEMENTED — created with payload + Perspective Confidence Profiles + `-confidence` (LS-1/4/7 estates); immutable (UPS-9) | IMPLEMENTED — `perspective://<id>`; verify ACTIVE | PARTIAL — registry-enumerable, but **excluded from the ratified discovery scope set** (content-free ECOS-F:6 denial) and B-7 content-withheld (G-1/G-7) | **DEFERRED** — no perspective execution machinery; proven non-influencing by identical ordering digests (LS-1 `9d8dd600…`, LS-3 `e929d81a…`, LS-7 `4c12e5f7…`) → **Perspective Execution** is in the F:15 boundary (AD-14-UL-3) | MISSING — `perspective update` → typed UPS-9 refusal (LS-5; `TestLS5KnowledgeEvolution`); evolution not authorised under current law; routing accompanies F:15 scoping |
| **Lens** (FA-LENS) | IMPLEMENTED — `fa-knowledge.yaml:714` (field-level-implemented) | IMPLEMENTED — created with `-confidence` (LS-1/3 estates) | IMPLEMENTED — `lens://<id>`; verify ACTIVE | PARTIAL — same scope-set exclusion and B-7 withholding (G-1/G-7); `discover` exposes **no lens input surface** (F:14:4 D-3 transcript) | **DEFERRED** — no lens execution; discover offers no lens input → **Lens Execution** in F:15 boundary (AD-14-UL-3) | MISSING — UPS-9 typed refusal on update |
| **Understanding** (ECOS-UNDERSTANDING) | IMPLEMENTED — `contracts/families/f-ecos-understanding.yaml:56` (field-level-implemented); UD-1..UD-3 doctrine now fixed by AD §4 | PARTIAL — ECOS-UNDERSTANDING artefact admitted and retrieved through the certified admission pipeline via the demonstration path (`cmd/understanding` → `ADMIT:`/`INSPECT:` lines; evidence package `ECOS-F-14-DS-understanding-evidence/evidence-package.yaml`); **no operator CLI surface** demonstrated for understanding artefacts | PARTIAL — deterministic identity + Canonical Production Digest carried and verified on retrieval (`INSPECT:` digest line); not exercised through the general addressing CLI (`resolve`/`verify`) | MISSING — no discovery participation demonstrated; interpretive discovery absent (G-1) | PARTIAL — admit/retrieve/class-resolve (RG-1, Rev 14)/trust-at-use/replay all execute (`TRUST:`, `REPLAY:` lines; RP-1..RP-6); **production reasoning is an echo producer** (IA-05, WTW-8); no operator-invokable generation surface (G-2) → **Understanding Generation / Understanding Services** in F:15 boundary | **DEFERRED** — replay re-executes pinned inputs only; no re-evaluation loop (UD-3 machinery absent) → **Re-Evaluation** in F:15 boundary |
| **Engram** (FA-ENGRAM) | PARTIAL — contract `fa-knowledge.yaml:848` (field-level-implemented) covers Source Knowledge (assertions/relationships/prior engrams), Perspective Identity/Contributors, Understanding Event, Provenance, Attribution, Engram Confidence, Acceptance/Authority/Approval, Preservation Mode, Materialisation, Reconstructability, Validity, Lineage (Derived/Evolved/Expanded/Reconstructed From); **AD-14-ENGRAM-1 coverage gap: no Derived Assertions, Lenses or Evidence References as engram fields**; AD-14-ENGRAM-2: partial realisation of "storage form of accumulated understanding" | IMPLEMENTED — created, ACTIVE, verified in LS-1/6/7 estates (`ENGRAM: CREATED`, verify PASS); content withheld on read (B-7) — storage itself demonstrated | IMPLEMENTED — `engram://<id>` resolved and verified in the DM-1 chain | PARTIAL — enumerated (`discovery 1 enumerated`), then content-free B-7 denial (G-7) | PARTIAL — **production is operator craft** over the placeholder `fa-understanding-event-000` (`internal/operator/craft.go:296`; G-2); no maturity machinery (AD-14-UL-1) → **Engram Production / Engram Maturity** in F:15 boundary | **DEFERRED** — UPS-9 on update; no maturity/decay/re-evaluation → **Engram Maturity / Re-Evaluation** in F:15 boundary |
| **Relationship** (FA-RELATIONSHIP, FA-RELATIONSHIP-AGGREGATE) | IMPLEMENTED — `fa-knowledge.yaml:164/:347` (field-level-implemented); typed `Contradictions` on FA-ASSERTION (ADR-0118 D-6) | IMPLEMENTED — pairwise typed Contradictions persisted within assertion payloads (LS-1/3/4 estates; `registry validate` PASS) | PARTIAL — declared class in the 45-class mapping; relationships exercised as embedded RecordReferences within owning records; no standalone relationship-record lifecycle demonstrated | MISSING — no relationship-driven discovery demonstrated; contradictory records coexist and discovery remains digest-invariant (G-1) | PARTIAL — typed admission/validation executable (registry create/validate transcripts); no relationship machinery beyond storage and validation | MISSING — no relationship evolution demonstrated (succession binds to the owning record) |
| **Derived Assertion** | PARTIAL — doctrine-defined (UD-2 output; AD-14-UL-3); no dedicated record class in Register Revision 14; carried structurally as Understanding Results/Candidates in the ECOS-UNDERSTANDING artefact (`internal/understanding/admission.go:314-316`) | MISSING — no derived-assertion record materialised in any executed demonstration | MISSING | MISSING | **DEFERRED** — echo producer returns pinned results only (`cmd/understanding/main.go` `echoProducer`); no generation machinery → **Derived Assertions** in F:15 boundary | **DEFERRED** — AD-14-UL-3 |
| **Confidence** (Canonical Confidence, PCP, Engram Confidence) | IMPLEMENTED — `ConfidenceValue` carriage across FA-* contracts; PCP mapping (fa-knowledge.yaml); Engram Confidence (ADR-0122 D-5) | IMPLEMENTED — stored values verified in documents (`TestLS4FamilyMemory` asserts CC 0.55/0.80; PCP cross-recorded LS-7) | PARTIAL — a field on addressable records, accessed via record addresses; not independently addressable | MISSING — **discovery is confidence-invariant** (G-5; digest evidence LS-4/LS-7); "highest-confidence retrieval" not operable → **Confidence-Aware Retrieval** in F:15 boundary | PARTIAL — recorded and validated at admission; trust-at-use evaluation executes in the demonstrator (`TRUST:` line); no retrieval operator | PARTIAL — confidence evolves through UPS-2 successor chains (0.60→0.72→0.84, LS-5); evidence-driven confidence change (UD-3) → **Re-Evaluation** in F:15 boundary |
| **Discovery Request** (FD-DISCOVERY-* classes, DM-1 chain) | IMPLEMENTED — `contracts/families/fd-discovery-exchange.yaml` (RESULT/CONTEXT/RANKING-SELECTION/DISTRIBUTED/EXCHANGE/RE-EVALUATION-TRIGGER-AND-OUTCOME records, all field-level-implemented) | IMPLEMENTED — discovery requests persisted as records (e.g. `ls6-chorais-request`) and resolved across fresh estates | IMPLEMENTED — chain addresses resolve through the addressing system (RunChain; `RESOLVED` counts matching CLI) | IMPLEMENTED — the DM-1 chain Governance→Visibility→Discovery→Addressing/Resolution executes end-to-end and deterministically (all TestLS* chains; monotonic narrowing) | IMPLEMENTED — 6-stage chain executed in every scenario estate; **fail-closed on estate inconsistency** (LS-2 intended failure; `TestLS2CorporateReorganisation` asserts the error) | PARTIAL — requests immutable; interpretive/evolved discovery (perspective/lens inputs) absent (G-1); FD-RE-EVALUATION-TRIGGER class declared with no executable loop → **Interpretive Discovery / Re-Evaluation** in F:15 boundary |
| **Re-Evaluation Session** (FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS; FF-EVOLUTION-STATE/EVIDENCE/CANDIDATE) | IMPLEMENTED (contract surface) — class declared `field-level-implemented` (`fd-discovery-exchange.yaml:1195`; `ff-evolution-maturity-dissonance.yaml:28/:178/:307`); UD-3 doctrine fixed by AD §4 | MISSING — no re-evaluation session record materialised in any executed demonstration | MISSING | MISSING | MISSING — no executable re-evaluation loop exists (F:14:4 d2 "Re-evaluation loop" MISSING; no CLI surface) → **Re-Evaluation** in F:15 boundary | **DEFERRED** — AD-14-UL-3 |
| *(additional)* **Understanding Event** (FA-UNDERSTANDING-EVENT) | IMPLEMENTED — `fa-knowledge.yaml:1067` (field-level-implemented); contract-required typed target on FA-ENGRAM `Understanding Event` (`fa-knowledge.yaml:914-920`) | MISSING — no FA-UNDERSTANDING-EVENT record materialised in executed demonstrations; engrams reference the placeholder `fa-understanding-event-000` (`craft.go:296`; G-2) | MISSING | MISSING | PARTIAL — typed-reference validation executes at engram admission (engram creation succeeds with the reference); production of the event does not → **Understanding Generation** in F:15 boundary | **DEFERRED** — AD-14-UL-3 |

## 3. Authority Questions Answered

**UCM-1 — What can currently be stored?**
Assertions (full lifecycle, all three providers), Perspectives, Lenses and Engrams as
first-class records; typed Relationships within records; Confidence values (Canonical,
PCP, Engram); persisted Discovery Requests; and the ECOS-UNDERSTANDING artefact through
the certified understanding path (demonstration surface). Not storable through any
executed surface: Derived Assertion records and FA-UNDERSTANDING-EVENT records
(contract-declared, no materialisation demonstrated).

**UCM-2 — What can currently be executed?**
The record lifecycle (create/update/retire/import/export/verify) for assertions across
providers; the DM-1 discovery chain end-to-end, deterministically and fail-closed;
registry query/lookup/validate/reconcile/audit; and the understanding path's
admit/retrieve/resolve/trust-at-use/replay — with production reasoning currently an
echo producer. **Not executable:** perspective execution, lens execution, understanding
generation as an operator surface, engram production (operator craft only), engram
maturity, re-evaluation, confidence-aware retrieval, derived-assertion generation.

**UCM-3 — What can currently evolve?**
Assertions (UPS-2 successor chains with tip authority, retained history and rising
confidence — the only evolvable record class demonstrated). Confidence evolves
alongside assertion succession. Perspectives, lenses, engrams and relationships are
immutable under UPS-9. Nothing demonstrated evolves through evidence-driven
re-evaluation (UD-3 machinery absent).

**UCM-4 — What remains infrastructure only?**
The entire substrate enumerated in AD-14-UL-2 (registry, addressing, topology,
discovery, resolution, lifecycle, verification, provider abstraction, operator surface,
CLI operability) — realised and certified-conformant. The Understanding Layer's
concepts (perspectives, lenses, understanding, engrams) exist **as infrastructure
objects** — defined, stored, addressable — while their **interpretive behaviour**
(execution, production, evolution) is absent or deferred.

**UCM-5 — What belongs within the F:15 boundary?**
Exactly the DEFERRED cells of this matrix, matching AD-14-UL-3 item-for-item:
Perspective Execution · Lens Execution · Understanding Generation · Understanding
Services · Engram Production · Engram Maturity · Re-Evaluation · Derived Assertions ·
Confidence-Aware Retrieval · Interpretive Discovery. Each is evidenced above by the
executable negative that bounds it (digest invariance, UPS-9, scope denials, echo
producer, placeholder understanding-event).

## 4. Alignment with AD-14-ENGRAM-1

| AD-14-ENGRAM-1 element | FA-ENGRAM contract coverage | Evidence |
|---|---|---|
| Source Assertions | Covered — `Source Knowledge` typed to FA-ASSERTION | `fa-knowledge.yaml:905-913` |
| Derived Assertions | **Not covered** — no engram field | AD-14-UL-3 routes to F:15 |
| Relationships | Covered — `Source Knowledge` typed to FA-RELATIONSHIP | `fa-knowledge.yaml:909` |
| Perspectives | Covered — `Perspective Identity` / `Perspective Contributors` | `fa-knowledge.yaml:889-904` |
| Lenses | **Not covered** — contributors typed to FA-PERSPECTIVE only | `fa-knowledge.yaml:902` |
| Prior Engrams | Covered — `Source Knowledge` typed to FA-ENGRAM | `fa-knowledge.yaml:909` |
| Evidence References | **Not covered** as an engram field | routed with F:15 production work |
| Understanding Outputs | Covered — `Understanding Event` (FA-UNDERSTANDING-EVENT) | `fa-knowledge.yaml:914-920` |
| Provenance | Covered — `Provenance`, `Attribution` | `fa-knowledge.yaml:921-937` |
| Confidence Information | Covered — `Engram Confidence`, Acceptance/Authority/Approval states | `fa-knowledge.yaml:938-967` |

Contract status remains `field-level-implemented, generation: active` — consistent with
AD-14-ENGRAM-2 ("partial realisation"): the storage form is contract-defined; the
understanding process that fills it is not yet executable.

## 5. Reading Guidance for F:14 Closure and F:15 Opening

- **F:14 closure posture (AD §7):** every IMPLEMENTED cell above is infrastructure
  realisation evidence; no PARTIAL/MISSING/DEFERRED cell in this matrix is an F:14
  failure. F:14 Closure ≠ Lattice Programme Completion.
- **F:15 opening posture:** this matrix is the backlog seed. Each DEFERRED cell carries
  its bounding executable negative; each MISSING cell carries its absence evidence. No
  cell required for F:15 was silently marked IMPLEMENTED, and no F:14 capability was
  inflated.

*End of F14-D4-D11.*
