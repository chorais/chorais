# AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01

<!-- RETIREMENT METADATA (ADDENDUM-03 §5 — additive only, content unaltered) -->
<!-- Status: HISTORICAL-CANDIDATE (CA-15-1: ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE) -->
<!-- Superseded By: Tranche-15-Understanding-Realisation/AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01.md (Authoritative Planning Baseline) -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-03; ratified per ADDENDUM-02 RC-15-1 -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Authority status: PROVENANCE ONLY — do not use as authoritative reference -->

**Authority:** ECOS Authority
**Status:** COMMISSIONED — Planning Reconciliation (Pre-Opening Validation)
**Classification:** Planning Reconciliation
**Programme / Tranche:** ECOS-ecosystem-expansion / ECOS-F — preparing **ECOS-F:15 — Understanding Realisation**
**Deliverable:** A defensible, evidence-backed F:15 programme plan (F15-PR-D1 … D6). **Not implementation.**

---

## 0. Provenance and Baselines

| Item | Value |
|---|---|
| Lattice repository | HEAD `4cc637f` (Go) |
| Chorais repository | HEAD `074b1877` |
| Register Revision | 14 |
| Provider estate | Filesystem / SQLite / Postgres (config-only switching) |
| Register classes | 45-class registry mapping |
| Deterministic chain | DM-1 six-stage chain |
| Scenario estate | Mode A 7/7 scenario tests passing (`lattice/tests/scenarios_test.go`) |
| Index hygiene | Next INDEX entry is **166** (per COND-CLOSE-4 / WS-14-C) |

**Mandatory source manifest** (all consulted; none ignored on grounds of lateness):

- F14-RC-D1 … F14-RC-D6 (`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/`)
- F14-D4-D11 (`F14-D4-D11-understanding-capability-matrix.md`), F14-D4-D12 (`F14-D4-D12-interpretive-behaviour-matrix.md`)
- WTW-1 through WTW-10 (`ECOS-F-14-4-d10-lattice-walk-the-walk-report.md` and its WTW-1..10 sections)
- ECOS-F-14-4 review and disposition estates; ECOS-F-14-DS scenario corpus (`ECOS-F-14-DS-d1-scenario-corpus.md` …)
- `shared-understanding/`, `implementation-architecture/`, `platform-decisions/` corpora
- ADR-0145 through ADR-0150
- ImplementationGaps-01, ImplementationGaps-02 (`chorais/design-concerns/`)
- Interview corpus: `lattice/design-concerns/` (Draft/candidate testimony — **not authority**; AUTH-HOLD-01 remains active)
- Authority acts: `AUTHORITY-ECOS-F-14-CLOSURE-DISPOSITION-01.md`, `AUTHORITY-ECOS-F-14-CLOSURE-REVIEW-01.md`, `AUTHORITY-ECOS-F-14-5-REVIEW-DISPOSITION-01.md`, `AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-DISPOSITION-01.md`

**Evidence hierarchy applied:** ratified ADRs > ACAs > Implementation Architecture contracts > PSU (advisory) > shared-understanding models > future concerns / interview testimony. Tranche authority acts record acceptance.

---

## 1. Reconciliation Caveats (recorded before any planning)

These caveats are part of the deliverable. They must travel into
`AUTHORITY-ECOS-F-15-OPENING-COMMISSION-01`.

**C-1 — F:13 vs F:15 sequencing tension (flagged, not resolved).**
ADR-0145 through ADR-0150 name **F:13 (Integration, Hardening and Certification)** as their
successor tranche, and F:13's entry condition is recorded as SATISFIED with D-1 EMPTY — yet
F:13 never opened, and the ECOS-F:14 closure disposition (§9) names **ECOS-F:15 opening** as
the next authorised activity. Note also the numbering collision: ECOS-F:15 (ECOS-F programme
tranche numbering) is *not* the ADR-lineage "F:13/F:15" of the ADR estate. The F:15 mandate
derives solely from the **later Tranche-14 closure acts**; ADR-0145..0150 grant it nothing.
This tension is recorded for Authority disposition; it is not resolved here.

**C-2 — ADR-0145..0150 impose no F:15 mandate.**
Verified by corpus search: these five ADRs contain zero F:15 references and introduce no new
doctrine. They are F:12 convergence publications. Any F:15 justification citing them must
cite the Tranche-14 closure acts instead.

**C-3 — RC matrix status discharged.**
F14-RC-D1..D6 were REVIEW-READY and INEFFECTIVE prior to `AUTHORITY-ECOS-F-14-5-REVIEW-01`;
the closure disposition's adoption of them discharges that status. They are treated here as
accepted evidence.

**C-4 — Commission-letter scope omissions reinstated.**
The commission letter's "Additional Routed Concerns" list omits two F14-RC-D6 rows:
**row 17 (perspective/lens/engram content-visibility confirmation, G-7/B-7)** and
**row 19 (perspective/lens/engram mutability law, UPS-9 disposition, G-6)**.
Under COND-CLOSE-2 the F:15 boundary is the F14-RC-D6 boundary, item-for-item; no item may be
silently dropped. Both rows are reinstated in D1 below (rows 17 and 19).

**C-5 — No effort estimates exist in the corpus.**
No tranche record contains effort or sizing estimates. All complexity ratings in D1 are
**analyst inference**, labelled as such, derived from contract maturity and boundary evidence —
never from recorded estimates. None should be read as corpus truth.

**C-6 — Non-authoritative testimony.**
Interview findings (`lattice/design-concerns/`) are Draft/candidate testimony. AUTH-HOLD-01
remains active: role bindings may only be conferred via AUTH commission. Where this document
relies on interview material, it is labelled `interview, candidate-grade`.

**C-7 — Inference labels.**
Two recommendations below rest on inference rather than recorded disposition:
(i) Signal → System-Initiated invocation mapping (§2.1, §7); (ii) all D1 complexity ratings.
Both are marked inline.

---

## 2. Analysis Responses to Commission Areas 1–6

### 2.1 Area 1 — Understanding Runtime Model

**What invokes Understanding?** The corpus answer is the invocation taxonomy of
**ADR-0123 D-6** (elevated provisionally to contract grade for F:15 planning):

| Invocation class | Origin | Recorded? |
|---|---|---|
| Human Initiated | ADR-0123 D-6 | Yes |
| System Initiated | ADR-0123 D-6 | Yes |
| Persona Requested | ADR-0123 D-6 | Yes |
| Replay | ADR-0123 D-6 | Yes |
| Re-evaluation initiated | ADR-0123 D-10 (event-driven) | Yes — distinct event-driven path |
| Signal initiated | *inference* — maps onto System Initiated | **Not recorded; requires explicit disposition** |

Signal-initiated understanding is best modelled as a **System Initiated** invocation whose
trigger is a stimulus; it does not need a fifth taxonomy class. If adopted, the mapping must
be recorded as a decision, not silently assumed (*C-7(i)*).

**What constitutes an Understanding Event?** Established in prior reconciliation:

- Understanding is a **process, not an artefact** (DD-1; OC-1 rejected). The Understanding
  Event is the **execution artefact** with **first-class identity** (OC-3 rejected implicit
  events).
- `FA-UNDERSTANDING-EVENT` is declared in the register
  (`lattice/contracts/families/fa-knowledge.yaml:1065-1069`, status `field-level-implemented`)
  but has **never been materialised**; every existing engram references the placeholder
  `fa-understanding-event-000`. The Engram contract requires exactly one Understanding Event
  reference per engram (`fa-knowledge.yaml:914-920`, `cardinality: exactly-one`, `required: true`).
- Provenance for "which understanding engine produced this" lives **on the Event**
  (Strategy + Provider + determinism profile) — not on the process.

**Runtime posture.** IA-05 (`implementation-architecture/IA-05-understanding-and-evaluation-contract.md`)
already specifies the runtime at contract grade; see D3 (§5). Key boundary:
**"Understanding generates. Lattice persists."** (IA-05 §17). Understanding never mutates
knowledge (Non-Mutation Principle); Signals describe utilisation only; candidates are
proposals until Engram Construction persists them.

### 2.2 Area 2 — Perspective Semantics

**What a Perspective affects (recorded):**

1. **Primary discriminator.** The Perspective establishes the first appraisal applied to an
   understanding action: it selects/amends the initial working set and **amends canonical
   confidence into perspective-weighted confidence** for that action. Perspectives **do not
   interpret or rewrite content** — they provide confidence so Understanding can rank which
   assertions matter *to that perspective*.
2. **Vocabulary.** Perspective influences the wording/vocabulary of the understanding
   (explanatory subjective position — the "box in shade from two sides" model): mutually
   exclusive assertions can both be true relative to their vantage. Lens vocabulary is kept
   separate to preserve responsibility boundaries.
3. **Event provenance.** The driving Perspective and Perspective Contributors are recorded on
   the Understanding Event (ADR-0123 D-2; register edges FA-UNDERSTANDING-EVENT →
   FA-PERSPECTIVE).

**What is prohibited:** any mutation of stored knowledge; any reinterpretation that rewrites
assertion content; authority over Lens weights (Lenses modify within the subjectivity the
Perspective establishes — they are modifiers, not the authority).

**Whether Perspective Confidence Profiles remain sufficient:** partially. The amendment of
canonical confidence by perspective is recorded; what is **not** formalised is how perspective
confidence interacts with the undefined **Confidence Behaviour / Conflict Behaviour strategy
fields** (F6-OQ2) and with confidence-aware retrieval (row 9). F:15 must formalise this
interaction (D1 row 9 dependency); no recorded mechanism exists beyond the profile concept —
no further knowledge found in corpus.

### 2.3 Area 3 — Lens Execution Semantics

Established two-plane model (user-concurred in reconciliation dialogue):

1. **Deterministic modification plane — the Interpretive Eligibility Set (IES).** Lenses
   accumulate per-lens, in **order-sensitive serial fashion**, operating "select never modify":
   each lens promotes/demotes/filters the working set, producing the Reattributed Understanding
   Working Set. The user's original "earlier goal wins" rule was **discarded** in favour of
   richer recorded conflict semantics: **Override is later-wins** (F:4.10); **Least Privilege**
   is most-restrictive with ratified threshold semantics; conflict modes are per-lens /
   composition / strategy configuration.
2. **Provider derivation plane.** The lens chain (identities + goals) is passed to the
   Provider, which applies lens goals in derivation. Goals are applied by the LLM, not by the
   deterministic plane.

**Flow types** (Strategy flow-type binding, F:4.11): **Serial**, **Parallel**,
**Federated**, **Rehydration**.
- IES design implications: per-lens accumulation is order-sensitive, which constrains
  Parallel execution (parallel lenses must merge under recorded conflict modes, not free
  accumulation).
- Federated / Rehydration: the IES or lens state must be serialisable for rehydration before
  federated execution can be realised; mesh/federation machinery itself is outside F:15 scope
  (F14-RC-D6 §4) — F:15 should define the **rehydration contract** without activating federation.
- **Lens inputs:** wider than assertions — Assertions, Relationships, Relationship Assertions,
  and Engrams, with **Opaque / Partial / Full** unpacking.
- **Boundary guardrail (binding):** no lens input surface on Discovery
  (ADR-0126 D10; F:14:4 D-3). Discovery remains confidence-invariant until row 9 is realised.

### 2.4 Area 4 — Confidence Behaviour

The Authority's assessment ("insufficiently formalised") is **confirmed by the corpus**.

**What confidence influences (recorded):**
- Thresholds **select, never modify** (binding doctrine).
- Confidence does **not** pre-assign Fact Status (ADR-0118 D-9 ¶4).
- Confidence is distinct from **Trust** (ADR-0134/0157), from **Visibility** (ADR-0133), and
  from **Acceptance** (ADR-0124).
- Retrieval and discovery ordering are currently **confidence-invariant** (G-5; F14-RC-D6
  row 9 digest evidence) — Confidence-Aware Retrieval is exactly the F:15 capability that
  changes this.

**What confidence does not influence (recorded):** fact status assignment; acceptance;
trust; visibility gating.

**Unformalised and requiring F:15 work:** the **Confidence Behaviour** and **Conflict
Behaviour** strategy-field semantics are undefined (F6-OQ2). The corpus contains **no recorded
mechanism for confidence lifecycle, decay, promotion, or evolution** — no knowledge found in
corpus. F:15 must either formalise these or record their absence as an explicit gap. The
Perspective × Confidence interaction (§2.2) is part of the same formalisation.

### 2.5 Area 5 — Signal and Stimulus Unification

Four distinct signal/stimulus families exist in the estate (ImplementationGaps-01 §16):

| Family | Origin | Status |
|---|---|---|
| IA-06 **Observation stimuli** | IA-06 contract — 23 acceptance criteria | Contracted; **zero implementation** anywhere in `lattice/` |
| Tranche-9 **Trigger stimuli** | ST-9-1..7 lineage | Implemented and validated (`lattice/internal/lifecycle/stimulus.go`) |
| **Understanding Signals** | IA-05 — describe utilisation only | Carriage-only |
| **Reinforcement / Memory Telemetry** | ED-31 / ED-32 | Conceptual; convergence dispositions outstanding |

**ADR-0150 C-12 reclassification** (binding planning constraint): the **fidelity contract
between lossy stimulus delivery (IA-06) and evidence-derived maturity (IA-08) must be
specified at realisation grade before the planes it bridges are realised**. This makes
signal/stimulus specification an **F:15 precondition**, not an F:15 nicety.

**Recommendation (D5, §7):** a **two-family unified model** — Observation stimuli (IA-06
lineage, the perceptual surface) and Trigger stimuli (ST-9 lineage, the operational surface)
— carried over one carriage contract, with a single **Signal Class register disposition**
(row 15, IR-1: `UNRESOLVED` — `lattice lookup -class SIGNAL`). Ownership split: IA-06 owns
observation stimuli; IA-07 owns evolution triggers; **IA-08 owns maturity** (ACA-07 D-2 —
not IA-07); policy decides reinforcement/telemetry. ED-31/ED-32 need explicit convergence
dispositions.

### 2.6 Area 6 — Identity Model Completion

Grounding: **PSU-004** (advisory blueprint) — three layers: **Identity → Access Control →
Governance**; no anonymous mutation; attribution carries **Who / What / When / Where**;
Record Identity = `{ContractType, RecordId}`; **"Authentication does not imply authority."**
Admin-plane AUTH-1..9 exists; record-path identity does not (anonymous mutation via
`store.Persist([]byte)`). COND-A: non-blocking for F:14, **blocking for a future multi-actor
understanding platform** — which is what F:15's Understanding Realisation creates pressure
toward.

**Entity-by-entity identity posture:**

| Entity | Identity posture |
|---|---|
| Understanding (the process) | **No identity** — process, not artefact (DD-1). Engine provenance recorded on the Event. |
| Understanding Event | **First-class identity required** — FA-UNDERSTANDING-EVENT already in register; must be materialised with own `{FA-UNDERSTANDING-EVENT, id}`; carries Strategy/Provider/determinism provenance. |
| Engram | Identity exists; obligations complete **except** contract gaps (AD-14-ENGRAM-1: Derived Assertions, Lenses, Evidence References fields missing). |
| Derived Assertions | **Encapsulated, not independently addressed** — structural fields only (`lattice/internal/understanding/admission.go:314-316`); no record ever materialised. Recommended posture: derived assertions exist **within** the engram whose inputs make them derivable; promotion to standalone record class requires an Authority Register revision (row 8 / F14-RC-D6 row 8). |
| Roles / Permissions | **No knowledge in corpus of role or permission models** (G-8). Roles/permissions are GOV-owned (FT-4; ADR-0148). Role bindings only via AUTH commission — AUTH-HOLD-01 active. |
| Identity issuance | **GA-1 issuance is D-3 future-programme** in the ADR estate; requires new programme authority. F:15 scope must be **record-path identity / attribution / principals**, not issuance — stated this way to avoid contradicting ADR-0146 AA-3/AA-4 and ADR-0147 REG-3.7. |

---

## 3. F15-PR-D1 — Capability Reconciliation Matrix

Boundary source: **F14-RC-D6** (binding via COND-CLOSE-2 — no item silently dropped or added).
Complexity: **analyst inference** (C-5). Priority bands: Critical / High / Medium / Low.
Tranche relevance references the D6 workstreams (§8).

### 3.1 Interpretive layer (rows 1–10; origin AD-14-UL-3 / COND-B)

| # | Capability | Source | Bounding evidence (F14-RC-D6) | Dependency | Priority | Complexity (inference) | WS |
|---|---|---|---|---|---|---|---|
| 1 | Perspective Execution | AD-14-UL-3 / WTW-10-B | Identical ordering digests with perspectives present (LS-1/3/7); UPS-9 immutability | I-01 identity, UE materialisation; mutability law (WS-A) | **Critical** | Medium | WS-C |
| 2 | Lens Execution | AD-14-UL-3 / WTW-10-B | No lens input surface on `discover` | Perspective Execution; IES model (F:4.7) | **Critical** | High | WS-C |
| 3 | Interpretive Discovery | AD-14-UL-3 / WTW-10-B | FA-PERSPECTIVE/FA-LENS outside ratified scope set (content-free ECOS-F:6 denial); digest invariance; **includes WTW-4 scope-set decision** | Lens Execution; COND-DS-C corpus review act | High | Medium | WS-E |
| 4 | Understanding Generation | AD-14-UL-3 / WTW-10-B | Echo producer (`cmd/understanding`, IA-05/WTW-8); placeholder `fa-understanding-event-000` | UE materialisation; Provider model; UD-2 decision (WS-A) | **Critical** | High | WS-D |
| 5 | Understanding Services | AD-14-UL-3 / WTW-10-B | No operator-invokable generation/service surface (G-2); named per RV-2 | Understanding Generation | Medium | Medium | WS-F |
| 6 | Engram Production | AD-14-UL-3 / WTW-10-B | Engram creation is operator craft (`internal/operator/craft.go:296`) | Understanding Generation; Engram Contract Completion | **Critical** | Medium | WS-D |
| 7 | Engram Maturity | AD-14-UL-3 / WTW-10-B | Preservation Mode declares Mutable-with-history; no executable maturity/decay machinery (IL-5; AD-14-ENGRAM-2) | Engram Production; **maturity owned by IA-08**; C-12 fidelity contract (WS-A) | High | High | WS-E |
| 8 | Derived Assertions | AD-14-UL-3 / WTW-10-B | Structural fields only (`internal/understanding/admission.go:314-316`); no record materialised; **Register revision by Authority disposition** | Engram Production; Derived-Assertions register decision (WS-A) | High | Medium | WS-E |
| 9 | Confidence-Aware Retrieval | AD-14-UL-3 / WTW-10-B | Confidence-invariant retrieval/discovery ordering (G-5, digest evidence) | Confidence formalisation (F6-OQ2); lens/perspective execution | High | High | WS-E |
| 10 | Re-Evaluation | AD-14-UL-3 / WTW-10-B | FD-RE-EVALUATION-* declared, `re_evaluation_executed: false`, zero sessions; FF-EVOLUTION-* surface exists unexecuted; **UD-3 machinery**; IA-09 deployment model open (F10-OQ3) | Engram Maturity; signal/stimulus fidelity contract | High | High | WS-E |

### 3.2 Identity layer (rows 11–14; origin COND-A / commission §11)

| # | Capability | Source | Evidence | Dependency | Priority | Complexity (inference) | WS |
|---|---|---|---|---|---|---|---|
| 11 | Identity (record-path identity, principals, attribution plumbing) | COND-A / §11 | Anonymous mutation (`store.Persist([]byte)`); admin-plane AUTH-1..9 exists; PSU-004 blueprint | none — foundation | **Critical** | Medium | WS-B |
| 12 | Roles | COND-A / §11 | No role model (d9; G-8); GOV-owned (FT-4, ADR-0148); **AUTH-HOLD-01** | Identity (row 11); role candidates are recommendation-grade only | Medium | Medium | WS-B |
| 13 | Permissions | COND-A / §11 | No permission model; classification gates only (G-8) | Identity; Roles | Medium | Medium | WS-B |
| 14 | Attribution | COND-A / §11 | No record-path attribution (G-9); PSU-004 Who/What/When/Where | Identity | **Critical** | Low | WS-B |

### 3.3 Evidence-supported additions (rows 15–20) and one promoted sub-item

| # | Capability | Source | Evidence | Dependency | Priority | Complexity (inference) | WS |
|---|---|---|---|---|---|---|---|
| 15 | **Signal Class disposition** (IR-1) | WTW-10-R3; corpus G-4 | `lattice lookup -class SIGNAL` → `UNRESOLVED (IR-1)`; signals enter as operator-captured assertions | Authority register decision → Signal/stimulus fidelity contract | **Critical (gate)** | Low (decision) / Medium (implementation) | WS-A → WS-D |
| 16 | Retired Content Plane | WTW-10-R3; corpus G-3 | Retired chains located but content withheld; post-retirement discovery fail-closed | Authority posture (G-3); discovery surface | Medium | Low | WS-A (posture) / WS-F (surface) |
| 17 | Perspective/Lens/Engram **content-visibility confirmation** (G-7) | WTW-3 / WTW-10-R3; corpus G-7 | B-7 fail-closed withholding across all CLI surfaces | Authority posture | High | Low | WS-A |
| 18 | Programmatic Integration Surface | WTW-5 / WTW-10-R3 | CLI-only boundary (F:14:4 d9: "ABSENT — CLI-only boundary") | Understanding Services | Medium | Medium | WS-F |
| 19 | Perspective/Lens/Engram **mutability law** (UPS-9 disposition, G-6) | D11/D12 evolution columns; G-6 | Typed refusals on update; evolution beyond assertions undeclared in law | Authority decision | **Critical (gate)** | Low (decision) | WS-A |
| 20 | **Understanding Event materialisation** | D11 additional row | Declared (`fa-knowledge.yaml:1065-1069`), never materialised; engrams reference placeholder `fa-understanding-event-000`; engram requires exactly-one reference (`fa-knowledge.yaml:914-920`) | none — foundation | **Critical** | Low–Medium | WS-B |
| 21 | **Engram Contract Completion** (AD-14-ENGRAM-1) | AD-14-ENGRAM-1 | Implemented FA-ENGRAM lacks Derived Assertions, Lenses, Evidence References fields; contract amendment requires Authority disposition | Authority amendment act; blocks rows 6/7/8 | **Critical** | Low | WS-B |

### 3.4 Explicitly outside F:15 (unchanged; F14-RC-D6 §4)

- Mesh / federation / collaboration machinery — D-3 standing pause; future activation decision.
- Concurrency / transactions — declared false by design (OP-7/OP-14).
- Successor-id naming (G-10) — Authority acceptance/amendment item; carried here only so it
  is not silently lost (COND-CLOSE-1).

**Authority decisions that travel with F:15 and cannot be resolved by implementation alone**
(COND-CLOSE-1 carry-forward): mutability law (G-6); UD-2 execution mechanisms
(human/LLM/hybrid); trust broadening; retired-content posture (G-3); content-visibility
posture (G-7); Signal Class disposition (IR-1); Derived-Assertions register revision;
successor-id naming (G-10); IA-09 re-evaluation deployment model (F10-OQ3); Engram contract
amendment (AD-14-ENGRAM-1); F:13-vs-F:15 sequencing note (C-1).

---

## 4. F15-PR-D2 — Dependency Graph

Layered implementation order; blocking edges shown.

```mermaid
flowchart TD
    subgraph L0[Layer 0 — Authority posture gate WS-A]
        A1[Mutability law UPS-9 G-6]
        A2[UD-2 execution mechanisms]
        A3[Signal Class disposition IR-1]
        A4[Derived-Assertions register revision]
        A5[Engram contract amendment AD-14-ENGRAM-1]
        A6[Content-visibility G-7 and retired-content G-3 posture]
        A7[Scenario corpus review act COND-DS-C]
    end

    subgraph L1[Layer 1 — Foundations WS-B]
        B1[Record-path identity and principals]
        B2[Attribution G-9]
        B3[Understanding Event materialisation]
        B4[Engram Contract Completion]
        B5[Confidence formalisation F6-OQ2 semantics]
    end

    subgraph L2[Layer 2 — Interpretive core WS-C]
        C1[Perspective Execution]
        C2[Lens Execution IES]
    end

    subgraph L3[Layer 3 — Generation WS-D]
        D1[Understanding Generation runtime]
        D2[Engram Production]
        D3[Signal stimulus fidelity contract and carriage]
    end

    subgraph L4[Layer 4 — Behaviour realisation WS-E]
        E1[Engram Maturity IA-08]
        E2[Derived Assertions]
        E3[Re-Evaluation]
        E4[Confidence-Aware Retrieval]
        E5[Interpretive Discovery incl WTW-4]
    end

    subgraph L5[Layer 5 — Services and surfaces WS-F]
        F1[Understanding Services G-2]
        F2[Programmatic Integration Surface]
        F3[Retired Content Plane surface]
    end

    A1-->C1
    A2-->D1
    A3-->D3
    A4-->E2
    A5-->B4
    A7-->E5

    B1-->B2
    B3-->C1
    B4-->D2
    B5-->E4

    C1-->C2
    C1-->D1
    C2-->D1

    D1-->D2
    D3-->D1

    D2-->E1
    D2-->E2
    E1-->E3
    D1-->E4
    C2-->E5

    E5-->F1
    D1-->F1
    F1-->F2
    E5-->F3
```

Key blocking relationships:

- **Nothing in Layers 2–5 starts before the Layer-0 posture decisions that gate it.** The
  decisions themselves are cheap; the blockage they remove is total.
- **Understanding Event materialisation** blocks Perspective Execution (events carry the
  driving perspective) and Engram Production (exactly-one reference contract).
- **Engram Contract Completion** blocks Engram Production, Maturity, and Derived Assertions.
- **Confidence formalisation** blocks Confidence-Aware Retrieval.
- **Maturity (IA-08) → Re-Evaluation**: re-evaluation consumes maturity state.
- **Interpretive Discovery** is last of the interpretive behaviours because it requires the
  COND-DS-C corpus review act (change to `tests/scenarios_test.go` gap postures is a
  conscious, reviewable decision, never an incidental side effect).

---

## 5. F15-PR-D3 — Runtime Architecture Recommendation

### 5.1 Execution flow (adopted from IA-05, contract grade)

IA-05 already specifies the runtime; F:15 should **implement it, not redesign it**:

1. **Knowledge Inputs** (assertions, relationships, relationship assertions, engrams — per
   lens-input surface, Opaque/Partial/Full unpacking).
2. **Perspective** applied as primary discriminator → Initial Working Set; perspective
   confidence amendment applied.
3. **Lens Chain** → per-lens, order-sensitive deterministic accumulation (select never
   modify) → **Reattributed Understanding Working Set** (the IES). Conflict modes per
   lens/composition/strategy configuration; Override = later-wins (F:4.10).
4. **Selection Strategy** — runtime-owned; Top N / Weighted / Priority / Window.
5. **Provider Input Package** — Reasoning Goal, Strategy, Perspective, Lens Chain Identity,
   Selected Knowledge, Context, System Prompt.
6. **Provider** — returns a **structured Understanding Result** (narrative-only insufficient):
   answer + derived assertions + candidate outputs.
7. **Engram Construction** — separate stage; "Understanding generates. Lattice persists."
   (IA-05 §17). Candidates are proposals; the Non-Mutation Principle holds throughout.

### 5.2 Event lifecycle

Per event (ADR-0123 structure, provisionally elevated): open → capture invocation class
(Human / System / Persona / Replay; re-evaluation via D-10 path; Signal mapped to System per
explicit decision — C-7(i)) → record Strategy, Provider, determinism profile, driving
Perspective + contributors → execute flow (§5.1) → materialise Understanding Event record
(`{FA-UNDERSTANDING-EVENT, id}`) → Engram Construction references it exactly-once
(`fa-knowledge.yaml:914-920`) → close.

### 5.3 Provider model

- **Understanding Provider ≠ AI Provider** (F:6 §9): the provider receives a structured
  input package and returns a structured result; provider provenance is **informative**
  (IA-05 §16), not authoritative.
- Provider identity/determinism profile recorded on the Event — this is the provenance
  mechanism for "which understanding engine produced this" (multi-engine configurability).
- Open items **IA-05-O1..O4** travel into F:15 as named work items; do not re-derive them.

### 5.4 Invocation surfaces for F:15

Minimum viable: Human Initiated (operator/CLI), System Initiated (including signal-triggered,
via the §7 carriage), Replay, Re-evaluation. Persona Requested is recorded in the taxonomy but
has no persona machinery in F:15 scope — record, do not implement.

---

## 6. F15-PR-D4 — Identity and Governance Recommendation

### 6.1 Scope boundary (stated to avoid doctrine contradiction)

F:15 delivers **record-path identity, principals, and attribution**. It does **not** deliver
identity **issuance** (GA-1 — D-3 future-programme, new programme authority required) and does
not confer role bindings informally (AUTH-HOLD-01; bindings only via AUTH commission). This is
consistent with ADR-0146 AA-3/AA-4 and ADR-0147 REG-3.7.

### 6.2 Recommended structure (from PSU-004, advisory → planning posture)

| Layer | F:15 scope |
|---|---|
| Identity | Record-path principal identity on every understanding mutation/creation; no anonymous mutation on the new surfaces (PSU-004). Existing `store.Persist([]byte)` anonymous path is not retrofitted in F:15 unless the Authority so decides. |
| Access Control | Role + permission model attached to new surfaces; admin-plane AUTH-1..9 as the existing reference point. |
| Governance | Attribution recorded Who / What / When / Where on Understanding Events, Engram Production, and any re-evaluation act; "Authentication does not imply authority" maintained. |

### 6.3 Candidate roles and permission structure (recommendation-grade; no corpus role model exists — G-8)

Because G-8 records absence, the following is **recommendation only**, derived from PSU-004
layers and the surfaces F:15 creates:

| Candidate role | Would govern |
|---|---|
| Operator | Engram Production, Understanding invocation (Human Initiated), CLI surfaces |
| Understanding Admin | Strategy/perspective/lens configuration, provider configuration |
| Governance Auditor | Attribution and event records, read-only |
| System Principal | System Initiated / signal-triggered / re-evaluation invocations (non-human actor) |

Permission structure: surface-level grants (invoke / configure / audit) × object class
(Understanding Event / Engram / Derived Assertion / Signal), evaluated under
"authentication does not imply authority". **Any actual role binding requires the AUTH
commission (AUTH-HOLD-01).**

### 6.4 Identity obligations per entity

As recorded in §2.6: Understanding Event and Engram carry first-class identity; derived
assertions are encapsulated within their engram (identity via engram containment until the
Authority's register revision promotes them); the Understanding process carries none.

---

## 7. F15-PR-D5 — Signal and Stimulus Recommendation

### 7.1 Recommendation: two-family unified model

Unify around **two stimulus families over one carriage contract**, not a single flattened
class:

| Family | Lineage | Owner | F:15 treatment |
|---|---|---|---|
| **Observation stimuli** | IA-06 (23 ACs, zero implementation) | IA-06 | Specify the **fidelity contract** at realisation grade (ADR-0150 C-12 precondition); implement carriage; full stimulus realisation may phase |
| **Trigger stimuli** | ST-9-1..7 (`lattice/internal/lifecycle/stimulus.go`, implemented) | IA-07 (evolution triggers) | Retain as the operational trigger surface; reconcile naming with the unified model |

Understanding Signals (carriage-only, IA-05) remain descriptors of utilisation — they are
carried **by** the unified carriage, not a third family. Reinforcement / Memory Telemetry
(ED-31/ED-32) require **explicit convergence dispositions** before implementation; treat as
F:15-specified, later-implemented.

### 7.2 Signal Class register disposition (IR-1)

`lattice lookup -class SIGNAL` resolves `UNRESOLVED (IR-1)`; signals currently enter only as
operator-captured assertions. **Authority decision required (WS-A gate):** either revise the
register to admit a first-class Signal record class or record signals as assertion-encoded
permanently. This decision gates the fidelity contract and signal-triggered invocation
(C-7(i) mapping to System Initiated).

### 7.3 Fidelity contract (ADR-0150 C-12 — binding precondition)

The contract between **lossy stimulus delivery** (IA-06: stimuli may arrive degraded, partial,
or dropped) and **evidence-derived maturity** (IA-08: maturity moves only on evidence) must be
specified at realisation grade **before** the planes it bridges are realised. F:15 sequencing
must therefore place this specification in WS-A/WS-D ahead of Engram Maturity (row 7) and
Re-Evaluation (row 10) implementation.

### 7.4 Relationship map (all five concepts named by the commission)

- IA-06 Stimulus → observation family (perceptual input surface).
- Understanding Signals → carriage metadata, not triggers.
- Trigger Stimuli (ST-9) → trigger family (operational surface).
- Reinforcement → ED-31; maturity-evidence input; disposition required.
- Memory Telemetry → ED-32; convergence disposition required; informs decay/maturity (IA-08).
- Re-Evaluation → **consumer** of signals, not a signal family; event-driven invocation path
  (ADR-0123 D-10), consuming maturity state (IA-08) and stimulus evidence.

---

## 8. F15-PR-D6 — Prioritised Workstream Proposal

### 8.1 Workstreams

**WS-A — Authority Posture Gate** *(decisions, not code)*
- Items: mutability law (row 19/G-6); Signal Class disposition (row 15/IR-1); UD-2 execution
  mechanisms; Derived-Assertions register revision (row 8); Engram contract amendment
  (row 21/AD-14-ENGRAM-1); content-visibility (row 17/G-7) and retired-content (row 16/G-3)
  posture; F:13/F:15 sequencing note (C-1); successor-id naming (G-10, acceptance item).
- **Entry criteria:** this reconciliation accepted; closure conditions COND-CLOSE-1..3 in force.
- **Exit criteria:** every gated decision recorded as an Authority act or an explicit
  carry-forward with owner; no silent deferral.

**WS-B — Foundations** *(code)*
- Items: record-path identity + principals (row 11); attribution (row 14); Understanding
  Event materialisation (row 20); Engram Contract Completion (row 21); confidence
  formalisation (F6-OQ2 semantics for rows 9/1).
- **Entry criteria:** WS-A exits for rows 21 and 15 (contract amendment + Signal decision).
- **Exit criteria:** every engram-capable write path produces a materialised
  FA-UNDERSTANDING-EVENT; no anonymous mutation on new surfaces; confidence strategy-field
  semantics ratified.

**WS-C — Interpretive Core**
- Items: Perspective Execution (row 1); Lens Execution (row 2 — IES per-lens accumulation,
  conflict modes, four flow types with rehydration contract).
- **Entry criteria:** WS-B Event materialisation; mutability law decision.
- **Exit criteria:** perspective- and lens-attributed working sets demonstrably differing;
  UPS-9 immutability honoured; no lens surface on Discovery (guardrail holds).

**WS-D — Understanding Generation and Production**
- Items: Understanding Generation runtime (row 4 — IA-05 flow, provider model, structured
  results); Engram Production (row 6 — replaces operator craft `internal/operator/craft.go:296`);
  signal/stimulus carriage + fidelity contract specification (rows 15/§7.3).
- **Entry criteria:** WS-C exit; UD-2 decision; provider model ratified.
- **Exit criteria:** end-to-end invocation → Event → structured result → engram, on at least
  Human Initiated and System Initiated; placeholder `fa-understanding-event-000` no longer
  produced.

**WS-E — Behaviour Realisation**
- Items: Engram Maturity (row 7, IA-08); Derived Assertions (row 8); Re-Evaluation (row 10);
  Confidence-Aware Retrieval (row 9); Interpretive Discovery (row 3, incl. WTW-4 scope-set
  decision and the COND-DS-C scenario-corpus review act).
- **Entry criteria:** WS-D exit; fidelity contract specified; confidence semantics ratified.
- **Exit criteria:** executable maturity/decay machinery; re-evaluation sessions execute
  (`re_evaluation_executed` no longer universally false); confidence-aware ordering
  demonstrably differing from digest order; scenario corpus change executed as a conscious
  reviewable act.

**WS-F — Services and Surfaces**
- Items: Understanding Services (row 5, G-2); Programmatic Integration Surface (row 18,
  WTW-5); Retired Content Plane surface (row 16, post-WS-A posture).
- **Entry criteria:** WS-E exit for the behaviours being exposed.
- **Exit criteria:** operator-invokable service surface; non-CLI programmatic boundary;
  retired-content behaviour matches G-3 posture.

**Sequencing across WS-B..F may partially overlap after their respective entry criteria are
met**; WS-A is a hard gate for all gated items.

### 8.2 Foundation / dependency / optional / deferred classification

- **Foundation:** rows 11, 14, 20, 21; confidence formalisation; WS-A decisions.
- **Dependency (middle of the graph):** rows 1, 2, 4, 6.
- **Behavioural realisation:** rows 3, 7, 8, 9, 10.
- **Optional / late:** rows 5, 16 (surface), 18.
- **Deferred beyond F:15:** mesh/federation/collaboration (D-3 pause); concurrency/
  transactions; full IA-06 stimulus implementation beyond carriage + fidelity contract (if the
  Authority phases it); Persona Requested machinery; identity issuance (GA-1, D-3).

### 8.3 Required final recommendation

**"Given everything now known after F:14, what is the correct implementation order for F:15?"**

1. **WS-A first, entirely** — the Authority posture decisions are cheap, unblock everything,
   and several (mutability law, Signal Class, Engram contract amendment, Derived-Assertions
   register) are preconditions that implementation cannot self-serve. Record the F:13/F:15
   sequencing note here.
2. **WS-B foundations** — identity/attribution, Understanding Event materialisation, Engram
   contract completion, confidence formalisation. These remove the placeholder-event debt and
   the anonymous-mutation debt on all subsequent surfaces.
3. **WS-C interpretive core** — Perspective then Lens execution. This is the heart of
   Understanding Realisation; it is contract-specified (IA-05) and needs no new doctrine.
4. **WS-D generation and production** — the runtime executes end-to-end; engram production
   replaces operator craft; the signal fidelity contract is specified here at the latest.
5. **WS-E behaviour realisation** — maturity, derived assertions, re-evaluation,
   confidence-aware retrieval, interpretive discovery. Ordered internally: maturity →
   re-evaluation; confidence semantics → retrieval; lens execution + corpus review act →
   interpretive discovery.
6. **WS-F surfaces** — services, programmatic integration, retired-content surface. These are
   valuable but expose behaviour; exposing behaviour before it is real would violate
   COND-CLOSE-3.

This order optimises for **correctness and implementation realism**: every phase produces
evidence, no capability is presented as realised before it is (COND-CLOSE-3), and every
Authority-gated decision is discharged before the work that depends on it.

---

## 9. Closure-Condition Compliance Check

| Condition | Compliance in this plan |
|---|---|
| COND-CLOSE-1 (no finding silently closed) | All WTW-1..6,8,10 and G-2..G-9 items appear explicitly in D1/§8.2 or the carry-forward list (§3.4) |
| COND-CLOSE-2 (boundary integrity) | 20-item F14-RC-D6 boundary carried item-for-item, plus promoted row 21; commission omissions (rows 17/19) reinstated (C-4) |
| COND-CLOSE-3 (never present Understanding Layer as behaviourally realised) | WS-F exposes surfaces only after WS-D/WS-E exits; D3 recommends implementing IA-05, with echo-producer behaviour explicitly replaced |
| COND-CLOSE-4 (hygiene) | INDEX next entry 166 recorded (§0); WS-14-C review act remains a closure-side obligation, restated here for visibility |
| COND-DS-C (scenario corpus) | Interpretive Discovery scheduled with an explicit corpus review act (WS-E), never as a side effect |
| COND-A (identity) | Rows 11–14 scheduled as Critical/Medium foundations; blocking risk named for multi-actor platform |

---

## Appendix A — Verification Notes

- `FA-UNDERSTANDING-EVENT` declaration verified at `lattice/contracts/families/fa-knowledge.yaml:1065-1069`
  (status `field-level-implemented`); Engram→Understanding-Event exactly-one reference verified
  at `lattice/contracts/families/fa-knowledge.yaml:914-920`.
- F14-RC-D6 verified item-for-item against
  `chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/F14-RC-D6-f15-boundary-matrix.md`.
- ADR-0145..0150 zero-F:15-reference claim established by corpus search in the preceding
  reconciliation sweep (C-2).
- All other citations inherit from the F:14 evidence sweep and closure dispositions; where the
  corpus was silent (confidence lifecycle mechanics, role/permission models, effort estimates)
  this record says so rather than inventing content.

*End of AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01.*
