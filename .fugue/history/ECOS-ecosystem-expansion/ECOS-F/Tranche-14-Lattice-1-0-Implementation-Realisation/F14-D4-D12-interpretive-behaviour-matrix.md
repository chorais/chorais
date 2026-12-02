# F14-D4-D12 — Interpretive Behaviour Matrix

Deliverable: F14-D4-D12 (F:14:4 estate — requested by AUTHORITY-ECOS-F-14-4-ADDENDUM-02)
Related acts: AUTHORITY-ECOS-F-14-4-DECISION-01 (AD-14-UL-1..3, AD-14-ENGRAM-1..2, UD-1..3); AUTHORITY-ECOS-F-14-4-ADDENDUM-01 (IL-1..IL-5)
Companion: F14-D4-D11 Understanding Capability Matrix (what exists) — this matrix answers **what changes because it exists**.
Purpose: with D11, the definitive bridge between F:14 Infrastructure Realisation and F:15 Understanding Realisation (AD-02 Authority Intent); prerequisite for any future F:15 opening act.

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY REVIEW

Execution date: 2026-12-02 · Lattice HEAD `4cc637f` · Chorais HEAD `074b1877` · Register Revision 14
Evidence bases: F:14:4 estate (`ECOS-F-14-4-scenarios.log`, d1–d10) and ECOS-F-14-DS corpus estate (`ECOS-F-14-DS-scenarios.log`, `ECOS-F-14-DS-modeA-tests.log`, TestLS1..TestLS7); source corpora per AD-02 (ADR, shared-understanding, platform-decisions, implementation-architecture) reconciled in F:14:4 d1–d4.

---

## 1. Column Semantics and Status Legend

| Column | Question it answers |
|---|---|
| Retrieval Effect | Does the concept change what `query`/`show`/`lookup`/`resolve` return (set or content)? |
| Discovery Effect | Does the concept change DM-1 chain outcomes (candidates, ordering, scope, denials)? |
| Understanding Effect | Does the concept change interpretation/understanding formation outcomes? |
| Evolution Effect | Does the concept change how records or understanding evolve over time? |

Status values (AD-02): **IMPLEMENTED / PARTIAL / MISSING / DEFERRED**.
**DEFERRED** only where the absent behaviour is explicitly routed by
AUTHORITY-ECOS-F-14-4-DECISION-01 AD-14-UL-3 (Perspective Execution, Lens Execution,
Understanding Generation, Understanding Services, Engram Production, Engram Maturity,
Re-Evaluation, Derived Assertions, Confidence-Aware Retrieval, Interpretive Discovery).
All other absences are **MISSING**, with the executable negative cited. Every entry
cites executed evidence; standing instruction honoured — nothing inflated.

## 2. The Matrix

| Concept | Retrieval Effect | Discovery Effect | Understanding Effect | Evolution Effect |
|---|---|---|---|---|
| **Perspective** (FA-PERSPECTIVE) | **DEFERRED** — perspective-scoped retrieval does not exist; perspective `show`/`query` content withheld (B-7 `VISIBILITY-DENIED`, LS-1/LS-5) → **Perspective Execution** (AD-14-UL-3; IL-1) | **DEFERRED** — discovery proven **perspective-invariant**: ordering digests identical before/after perspective creation — LS-1 `9d8dd600…`, LS-3 `e929d81a…`, LS-7 `4c12e5f7…`; FA-PERSPECTIVE outside the ratified discovery scope set (content-free ECOS-F:6 denial) → **Interpretive Discovery** (AD-14-UL-3) | **DEFERRED** — perspectives are declared UD-2 inputs; no execution consumes them → **Perspective Execution** | **DEFERRED** — IL-1 requires "behaviour that changes because a Perspective changes"; perspective mutation currently typed-refused (UPS-9, `TestLS5KnowledgeEvolution`); mutability law is an Authority question accompanying F:15 |
| **Lens** (FA-LENS) | **DEFERRED** — no lens-scoped retrieval surface | **DEFERRED** — `discover` exposes **no lens input surface** (F:14:4 D-3 transcript); FA-LENS outside the discovery scope set → **Lens Execution / Interpretive Discovery** | **DEFERRED** — IL-2 meaning extraction/understanding formation not executable → **Lens Execution** | MISSING — UPS-9 typed refusal; no lens versioning demonstrated |
| **Confidence** (Canonical, PCP, Engram) | **DEFERRED** — retrieval is confidence-invariant; "highest-confidence retrieval" not operable (G-5; `TestLS4FamilyMemory` asserts stored CC 0.55/0.80 only) → **Confidence-Aware Retrieval** (AD-14-UL-3) | **DEFERRED** — discovery ordering confidence-invariant (digest evidence LS-4/LS-7; G-5) → **Confidence-Aware Retrieval** | **DEFERRED** — interpretation weighting not executable (IL-3) | PARTIAL — confidence evolves through UPS-2 succession (0.60→0.72→0.84, LS-5); evidence-driven reassessment absent → **Re-Evaluation / Engram Reassessment** (IL-3, AD-14-UL-3) |
| **Understanding** (ECOS-UNDERSTANDING) | MISSING — no operator retrieval surface; artefact retrieved only via the demonstration path (`INSPECT:` deterministic identity + digest) | MISSING — no discovery participation demonstrated | PARTIAL — admit/retrieve/class-resolve (RG-1)/trust-at-use/replay execute deterministically (`UNDERSTANDING: PASS`, `REPLAY` digest match); **outputs are echo-pinned** (`echoProducer`, IA-05/WTW-8) — the process runs but does not interpret → **Understanding Generation / Understanding Services** (AD-14-UL-3) | **DEFERRED** — replay re-executes pinned inputs; no re-evaluation → **Re-Evaluation** (UD-3) |
| **Engram** (FA-ENGRAM) | MISSING — content withheld on all CLI surfaces (B-7; G-7); enumerated then content-free denial (LS-6) | MISSING — same withholding; engram located, not interpretable | PARTIAL — engrams are the defined UD-1 output form and were formed over perspective+knowledge in every corpus scenario, but **production is operator craft** over placeholder `fa-understanding-event-000` (`craft.go:296`; G-2) → **Engram Production** (AD-14-UL-3); IL-5: Stored Engram ≠ Realised Understanding Layer | **DEFERRED** — Preservation Mode enum includes Mutable with retained history (ADR-0122 D-6, `fa-knowledge.yaml:968-979`), but no executable maturity/decay/re-evaluation → **Engram Maturity / Re-Evaluation** |
| **Relationship** (FA-RELATIONSHIP/-AGGREGATE; typed Contradictions) | MISSING — contradictions are **carried as data** within delivered assertion content; no contradiction-driven retrieval operator | MISSING — contradictory records coexist and discovery remains digest-invariant (LS-1/LS-3 digests) | PARTIAL — typed dissonance surface contract-declared (`ff-evolution-maturity-dissonance.yaml:795/:987`; generated fixtures `tests/fixtures/generated/ff-dissonance-*`), but no demonstrated dissonance-driven change to understanding outcomes → **Understanding Generation** (dissonance handling is UD-2 input surface) | MISSING — relationship evolution binds to owning-record succession only |
| **Trust** (FB-TRUST-POSTURE-RECORD; Layer-B at-use) | PARTIAL — trust **evaluated at use** inside the understanding path (`TRUST: evaluated at use; permitted=…; verdict discarded at post-use`, RP-5/RP-6); no demonstrated trust effect on CLI retrieval | MISSING — no trust input to discovery | PARTIAL — trust gates consumption within the demonstrator (`EvaluateAtUse` verdict) with **"authority conferred: zero"** (F:14:4 D-4); feasibility report's "trust vestigial" posture **drifted upward** and is now partially executable | MISSING — no trust evolution demonstrated |
| **Authority** (authority association, authority domains) | **IMPLEMENTED** — classification/authority genuinely changes retrieval: Standard classification delivers; Mesh classification `VISIBILITY-DENIED` with trace step 6 denial (F:14:4 SM-14-D-7); registry envelope admission classification-agnostic | PARTIAL — authority changes discovery *outcomes* (denials counted content-free: "2 visibility denials counted content-free"; `plugins://` → `NO-AUTHORITY`) but not ordering/scope selection | MISSING — no authority input to understanding formation demonstrated | MISSING — no authority-driven evolution; AM-7 "addressability never confers authority" disclosed in `explain` legend |
| **Discovery Request** (FD-DISCOVERY-*; DM-1) | IMPLEMENTED — requests drive retrieval end-to-end (`QUERY: FOUND … content delivered`) | IMPLEMENTED — the mechanism itself: deterministic 6-stage chain, monotonic narrowing, **fail-closed on estate inconsistency** (LS-2; `TestLS2CorporateReorganisation`) | MISSING — requests do not feed understanding formation | PARTIAL — requests immutable; FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS declared (`fd-discovery-exchange.yaml:1195`) with no executable loop → **Interpretive Discovery / Re-Evaluation** |
| **Re-Evaluation Session** (FD-RE-EVALUATION-*; FF-EVOLUTION-*) | MISSING | MISSING | MISSING | **DEFERRED** — no executable re-evaluation session exists in any demonstration → **Re-Evaluation** (AD-14-UL-3; UD-3) |
| *(additional)* **Assertion** (FA-ASSERTION) | IMPLEMENTED — record content delivered through query (subject to classification); lifecycle ops change stored state | IMPLEMENTED — assertions are discovery candidates; estate state changes outcomes (fail-closed post-retirement, LS-2) | PARTIAL — assertions are UD-2 inputs consumed structurally by the understanding path; no interpretive consumption | IMPLEMENTED — UPS-2 succession with tip authority, retained history, rising confidence (LS-2/LS-5) |
| *(additional)* **Classification / Visibility Gate** (B-7, VG-2) | IMPLEMENTED — the **only concept that demonstrably changes retrieval content today**: withholds perspective/lens/engram content (fail-closed) while records remain ACTIVE | IMPLEMENTED — changes discovery outcomes (content-free denials counted; scope-set refusal) | MISSING — gate is classification-driven, not interpretive | MISSING — static posture; no evolution |

## 3. Authority Questions Answered

**IBM-1 — Which concepts currently change retrieval behaviour?**
**Authority/classification** (Standard delivers; Mesh `VISIBILITY-DENIED` — the realised
authority model) and the **Visibility Gate** (B-7 fail-closed withholding), acting over
**Discovery Requests** and **Assertions** (content delivery + lifecycle state). Trust
changes retrieval only inside the understanding path (at-use evaluation). Nothing
interpretive changes retrieval: perspectives, lenses, confidence and engram content do
not (or do not yet, where DEFERRED).

**IBM-2 — Which concepts currently change discovery behaviour?**
**Authority/classification** (denials counted content-free; `NO-AUTHORITY`), **estate
state** (fail-closed on retired chains — LS-2), and the **Discovery Request mechanism**
itself (deterministic, monotonic, persisted). Perspectives and lenses provably change
**nothing** (identical digests, LS-1/3/7); confidence changes nothing (G-5).

**IBM-3 — Which concepts currently change understanding outcomes?**
**None interpretively.** The understanding path executes deterministically over pinned
inputs (echo producer — IA-05/WTW-8): admit, retrieve, RG-1 class resolution, trust-at-use
gating (`"authority conferred: zero"`), replay digest match. Trust changes *whether*
consumption is permitted; nothing changes *what* is interpreted. Engrams and assertions
participate as structural inputs; perspectives and lenses are declared inputs with no
consumption path.

**IBM-4 — Which concepts currently change evolution behaviour?**
**Assertions** — UPS-2 succession (tip authority, retained history, rising confidence
0.60→0.72→0.84). Confidence changes only by riding succession. No evidence-driven,
re-evaluation-driven or perspective-driven evolution exists anywhere in the executed
estate (UPS-9 refusals; no re-evaluation sessions).

**IBM-5 — Which concepts exist only as storage constructs?**
**Perspectives, Lenses, Engrams (content plane), Relationships (carried data),
Confidence (passive metadata per the IL-3 accepted posture), Derived Assertions
(structural fields of the understanding artefact only), FA-UNDERSTANDING-EVENT
(placeholder reference), Re-Evaluation Sessions (contract-declared, never
materialised).** For every one of these, D11 shows the object exists
(defined/stored/addressable) and this matrix shows it changes **no** behaviour.

## 4. Per-Row Reconciliation (AD-02 Required Reconciliation)

| Concept | Programme Intent (source) | Expected Behaviour | Realised Behaviour | Evidence | Disposition |
|---|---|---|---|---|---|
| Perspective | Perspectives influence interpretation and discovery (ADR-0121; shared-understanding d2 "Perspectives") | Discovery ordering/prioritisation varies with perspective; retrieval scoped by perspective | Record stored, addressed, verified; zero behavioural effect | Digest pairs LS-1/3/7; ECOS-F:6 scope denial; B-7 withholding | **DEFERRED TO F:15** — Perspective Execution (AD-14-UL-3; IL-1) |
| Lens | Lenses weight discovery and extract meaning (ADR-0121; IL-2) | Lens changes discovery weighting and relationship selection | No lens input surface on `discover` | F:14:4 D-3 transcript; scope denial | **DEFERRED TO F:15** — Lens Execution |
| Confidence | Evidence weighting influences retrieval (shared-understanding d2; ADR-0115 F1-D5, ADR-0117 D-2) | Higher-confidence records rank/select first; "highest-confidence perspective" retrievable | Recorded and validated; retrieval and discovery confidence-invariant | G-5 digests; `TestLS4FamilyMemory` | **INFRASTRUCTURE-COMPLETE, INTERPRETIVELY INCOMPLETE** (IL-3, verbatim) — retrieval/interpretation weighting DEFERRED TO F:15 (Confidence-Aware Retrieval) |
| Understanding | Executable process + persistent artefact + evolutionary capability (UD-1..UD-3; ECOS-F:8:1 D-1; AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01) | Genuine interpretation producing interpretation, derived assertions, engrams | Deterministic replay of pinned outputs via echo producer; artefact admitted/retrieved through the certified pipeline | `cmd/understanding` run lines; IA-05 EXEC flag (F:14:4 d4); WTW-8 | PARTIAL — ** Understanding Generation / Understanding Services DEFERRED TO F:15**; echo producer disclosed, never presented as interpretation |
| Engram | Persisted memory artefact of an understanding process (ADR-0122 D-5/D-6; AD-14-ENGRAM-1/2; IL-5) | Produced by understanding machinery; matures; re-evaluated | Operator-crafted record over placeholder understanding-event; content withheld; no maturity | `craft.go:296`; B-7 denials; G-2/G-7 | **DEFERRED TO F:15** — Engram Production / Engram Maturity / Re-Evaluation; IL-5 Stored ≠ Realised recorded |
| Relationship | Contradiction as typed relationships (ADR-0118 D-6); dissonance surface (ADR-0140 D-6/ACA-09) | Dissonance influences understanding outcomes | Typed storage + validation only; carried as data | Contradictions in LS-1/3/4 payloads; FF-DISSONANCE contracts + fixtures; no behavioural scenario | PARTIAL — dissonance consumption folds into **Understanding Generation (F:15)** |
| Trust | Trust evaluated at use, stateless, never replayed (RP-5/RP-6; FB-TRUST-POSTURE-RECORD) | Trust gates consumption; confers bounded authority | At-use evaluation executes; authority conferred: zero; no CLI-plane effect | `TRUST:` line; F:14:4 D-4; feasibility "trust vestigial" **drifted upward** (F:14:4 d4) | PARTIAL — at-use posture realised in the understanding path; broadening is an Authority question |
| Authority | Authority domains govern visibility; addressability never confers authority (ADR-0145; ADR-0146; AM-7) | Authority changes what is visible/resolvable per viewer | Realised: classification-driven delivery vs VISIBILITY-DENIED; NO-AUTHORITY for `plugins://`; DT-6 single-domain verification | F:14:4 SM-14-D-7 trace; `explain` legend | **IMPLEMENTED (infrastructure semantics)** — roles/permissions remain absent (G-8; PSU-004 divergence, WTW-2) |
| Discovery Request | Deterministic, fail-closed, persisted discovery (DM-1; FD-DISCOVERY-* contracts) | End-to-end resolution; fail-closed on inconsistency | Realised exactly, including the intended failure | LS-2 intended failure; `TestLS2CorporateReorganisation`; all TestLS* chains | **IMPLEMENTED** — interpretive discovery inputs DEFERRED TO F:15 |
| Re-Evaluation Session | Knowledge evolution revisited (UD-3; shared-understanding d2 "Re-evaluation loop"; FD-RE-EVALUATION-*; FF-EVOLUTION-*) | New evidence changes confidence/interpretation/engrams | Contract-declared; never executed | Absence in every scenario; F:14:4 d2 "Re-evaluation loop" MISSING | **DEFERRED TO F:15** — Re-Evaluation |
| Assertion | Atomic knowledge carrier with typed lifecycle (ADR-0116; ADR-0118 D-6; ADR-0140 D-1) | Stored, addressed, discovered, superseded | Realised across all three providers, fail-closed | F:14-3 provider gates; LS estates; TestLS* | **IMPLEMENTED** |
| Classification / Visibility Gate | Fail-closed visibility (VG-2/B-7; ADR-0146 visibility plane) | Withhold content without authority; deny content-free | Realised and honest (never success-shaped) | VISIBILITY-DENIED disclosures throughout both estates | **IMPLEMENTED** — posture confirmation remains open (WTW-3) |

## 5. Alignment with AUTHORITY-ECOS-F-14-4-ADDENDUM-01

| Addendum clause | Matrix confirmation |
|---|---|
| IL-1 Perspective — "storage alone is insufficient" | Confirmed: zero behavioural effect, digest-proven (§2 row 1) |
| IL-2 Lens — "storage alone is insufficient" | Confirmed: no input surface (§2 row 2) |
| IL-3 Confidence — "infrastructure-complete but interpretively incomplete" | Confirmed verbatim: recorded/validated everywhere; invariant in retrieval and discovery (§2 row 3) |
| IL-4 Understanding — three forms required | Artefact PARTIAL (demonstration path), process PARTIAL (echo), evolution DEFERRED — no form is fully realised (§2 row 4) |
| IL-5 Engram — Stored ≠ Realised | Confirmed: production is operator craft, maturity/re-evaluation absent (§2 row 5) |

## 6. Bridge Statement

D11 answers *what exists*: every Understanding-Layer concept is at least defined, and
most are stored and addressable. D12 answers *what changes because it exists*: today,
the concepts that change behaviour are **authority, classification, estate state and
the discovery mechanism** — all infrastructure semantics. **No understanding concept
yet changes any behaviour.** The distance between the two matrices is, exactly, the
F:15 boundary (AD-14-UL-3): each DEFERRED cell in §2 corresponds item-for-item to an
AD-14-UL-3 work item, and each is bounded by a named executable negative rather than
an assumption.

No capability was inflated to IMPLEMENTED; no absence was reclassified as DEFERRED
without an AD-14-UL-3 route. The F:14:4 review's required determination (AD-01
Required Assessment Output — infrastructure objects vs behavioural capabilities) is
answerable directly from §3 IBM-5 read against D11.

*End of F14-D4-D12.*
