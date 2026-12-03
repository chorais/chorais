# DG-09 — Visibility Determination Pack

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-DG-09-DISPOSITION-01 -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: DG-09 Decision Record — Authoritative Visibility Baseline -->
<!-- Dispositioned by: AUTHORITY-ECOS-F-15-DG-09-DISPOSITION-01 -->
<!-- Promotion directed by: AUTHORITY-ECOS-F-15-DG-09-DISPOSITION-01 (ADDENDUM-02 §6 Future Candidate Promotion Rule) — commit rides the next preservation grant -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-C/ (candidate original preserved) -->

<!-- DISPOSITION METADATA (ADDENDUM-02 §6 — additive only, content unaltered) -->
<!-- Status: DISPOSITIONED — DG-09 CLOSED by AUTHORITY-ECOS-F-15-DG-09-DISPOSITION-01 -->
<!-- Adopted: DP-V1=A, DP-V2=A, DP-V3=A, DP-V4=A, DP-V5=A, DP-V6=A, DP-V7=A, DP-V8=A, DP-V9=A, DP-V10=A; §12 IA-05-AC2 reconciliation adopted (Working-Set Visibility Emphasis — DP-L9 + AC2 + ADR-0133 monotonic narrowing reconciled simultaneously and authoritatively); §13 WTW-3/WTW-4/G-3/G-7 SEMANTICS DISPOSITIONED · TRACKING RETAINED; §14 governing visibility chain Governance → Visibility → Discovery → Addressing → Retrieval → Interpretation; §15 D6 C-1..C-6 adopted as mandatory DG-10 inputs (runtime consumes visibility, never determines it) -->

**Parent Act:** AUTHORITY-ECOS-F-15-DG-09-COMMISSION-01
**Gate:** DG-09 Visibility Gate (AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01) — **CLOSED** (AUTHORITY-ECOS-F-15-DG-09-DISPOSITION-01)
**Status:** DISPOSITIONED — all RECOMMENDED postures adopted in full (DP-V1..V10 all Option A; §12 IA-05-AC2 working-set reconciliation adopted; §13 findings semantics dispositioned with tracking retained; §14 visibility chain authoritative for the Understanding Layer; §15 DG-10 runtime inputs binding). WS-C/WS-D implementation planning authorised; DG-10 is the sole remaining semantic gate (§18).
**Date:** 2026-12-03
**Evidence classification:** All findings carry citations (file + locator). Where the corpus is silent this is stated as SILENT — never inferred into existence. Analyst recommendations are labelled RECOMMENDED and remain subject to Authority determination. Binding doctrine is cited by clause (DP-UEx, DP-DAx, DP-Px, DP-Lx, DP-IDx, MUT-x, SIG-x, DM-x, VG-x, D-x) and never restated as analyst opinion.

**Binding inputs (commission §7 — consumed as fixed, not reopened):**

| Determination | Consumed posture |
|---|---|
| DG-03 Understanding Event (DP-UE-A..G) | Events are first-class, addressable, discoverable, replayable, auditable, immutable-once-completed; **"Visibility remains governed separately under DG-09"** (disposition §3 DP-UE-B). DG-09 determines *what of* an Event is visible — never *that* Events are discoverable. |
| DG-04 Derived Assertions (DP-DA-A..H + ADDENDUM-01) | Proposal ≠ Candidate ≠ Assertion; identity-by-containment until Governed Promotion; promoted form is FA-ASSERTION; promotion never mutates the Engram; No-Removal Invariant. |
| DG-06 Perspective Semantics (DP-P1..P10) | Perspective = Why/Intent; prohibition X-6 (never Widen Visibility); visibility participation is consumption-only (DP-P7); **routed to DG-09 (disposition §15): Perspective Visibility Classification · Discovery Scope Participation · Visibility Relationships.** |
| DG-07 Lens Semantics (DP-L1..L10) | IES = Reattributed Understanding Working Set; lenses consume confidence and never mutate confidence (DP-L8); influence surface includes Visibility as an interpretive influence (DP-L9) — reconciliation with admission doctrine addressed at D4.4; Lens Chain Order deterministic; lens execution never emits Authoritative Knowledge (DP-L10). |
| DG-08 Identity & Attribution (DP-ID-A..H) | Identity by Declaration; mandatory attribution on every interpretation-capable surface; permissions bind to Surfaces and Operations, never to Meaning (DP-ID-G). Visibility evaluation is an Operation on a Surface. |
| DG-01 Confidence (CONF-1..10) | Confidence participates, influences, proposes, never decides; confidence is never a visibility input. |
| DG-02 Mutability Law (MUT-1..8) | No Removal Invariant; succession not mutation; historical records never rewritten — retirement posture at D5 consumes this as fixed. |
| DG-05 Signal Class (SIG-1..12) | No first-class SIGNAL record class; signals carried via owning planes; Understanding Event signal carriage is a WS-B-4 contract matter (SIG-12), not a visibility matter. |

---

## 1. The commission questions (DG09-Q1..Q10)

| Q | Question | Answered in |
|---|---|---|
| DG09-Q1 | What is the authoritative visibility model? | D1 (VG-2 evaluation order + ADR-0133) |
| DG09-Q2 | What classes participate in visibility? | D2 (12-subject matrix) |
| DG09-Q3 | What classes participate in discoverability? | D3 |
| DG09-Q4 | What classes participate in resolution? | D3 |
| DG09-Q5 | What may remain discoverable but unreadable? | D3.2, D4 |
| DG09-Q6 | What may remain addressable but invisible? | D3.3 |
| DG09-Q7 | How do visibility and interpretation interact? | D4 |
| DG09-Q8 | Can Perspectives alter visibility? | D4.3 (no — consumption only) |
| DG09-Q9 | Can Lenses alter visibility? | D4.4 (working-set reading recommended) |
| DG09-Q10 | Visibility consequences per class (Events, Engrams, Derived Assertions, Perspectives, Lenses)? | D2 + D4 |

---

## D1 — Visibility Doctrine Review (DG09-D1)

### D1.1 The governing chain is already ratified

The visibility model does not need inventing; it needs *binding to the Understanding Layer*. The ratified corpus already contains the complete evaluation doctrine:

**Evaluation order (ADR-0146 VG-2, verified L382–408):**

```
GOVERNANCE (recorded acts)
  → VISIBILITY (ADR-0133 evaluation; fail-closed)
    → DISCOVERY (within Discovery Scopes; d2 DM-1)
      → ADDRESSING / RESOLUTION (L3 → L2; identity-first)
        → RETRIEVAL / MATERIALISATION
```

Failure posture is split (VG-2, and DM-6 at `ECOS-F-12-3-d2-discovery-model-determination.md` L157–177, both verified):

- **FAIL-CLOSED plane** — authority, visibility, discovery-scope, governance, access, authorisation failures: no candidates, no degraded answer.
- **GRACEFUL-DEGRADATION plane** — resolution, retrieval, location, materialisation, availability failures: degrade per contract.
- **Degradation NEVER implies visibility admission** (ADR-0133 D-6; DM-6 verbatim).

**Separation doctrine (ADR-0146 VG-1 L354–371, DM-2 L567–592):** visibility, addressability and governance remain separate concerns; visibility is evaluated before discovery — visibility-first, not a pipeline stage (ADR-0133 D1, *"Not A Pipeline Stage"*).

**Discovery/visibility asymmetry (ADR-0146 DM-3 L599–614, DM-4 L621–631):** discovery cannot occur without visibility, but visibility exists without discovery. Monotonic narrowing (L640–647): nothing later in the chain widens admission.

**Scope doctrine (DM-6, verified):** the DISCOVERY SCOPE is a first-class construct; scopes bound the source estate a discovery expression may evaluate, evaluated *under* the governance filter, never instead of it; **no scope value (including "Everything") bypasses visibility evaluation**.

**Understanding sits downstream:** understanding consumes discovery outputs (ADR-0123), so understanding only ever sees what governance already admitted — the governing rule stated in ImplementationGaps-02 §1 (verified L100–122): *"visibility bounds understanding from outside; it has no position inside it."*

### D1.1.1 D1 finding

DG-09 needs no new visibility mechanism. Its task is to **classify the Understanding Layer's artefact set against the existing chain** and to disposition the four standing findings (WTW-3, WTW-4, G-3, G-7) against that chain.

---

## D2 — Visibility Subjects and Classification Model (DG09-D2) — DG09-Q2, Q10

The commission names twelve mandatory visibility subjects. Each is classified against the ratified chain. Classification postures below are RECOMMENDED (DP-V grounds them).

| # | Subject | Visibility posture (RECOMMENDED) | Evidence |
|---|---|---|---|
| 1 | **Assertion** (FA-ASSERTION) | Standard governed artefact; full visibility subject; discoverable, addressable, retrievable per chain. | F14-D4-D11 Assertion row (L37, verified) |
| 2 | **Relationship** | No standalone visibility doctrine exists — SILENT beyond the general form. Relationships exercised as embedded RecordReferences; traversal cannot reach through a relationship into an excluded artefact (ADR-0133 D3). | F14-D4-D11 Relationship row (L42, verified); ImplementationGaps-02 L110 |
| 3 | **Engram** (FA-ENGRAM) | Full visibility subject. Record enumerable/addressable; **content inherited from sources — never wider than the assertions, relationships and prior engrams it was built from**; demonstrated fail-closed (content withheld on read B-7; content-free discovery denial G-7). | ImplementationGaps-02 Engram row (L116, verified); ADR-0133 D-5 general form |
| 4 | **Understanding Event** (FA-UNDERSTANDING-EVENT) | First-class discoverable **is already fixed** (DG-03 DP-UE-B=A). Visible of the Event: its addressable record and lifecycle/attribution metadata (replayability and auditability require addressing). Reasoning content within the Event inherits the visibility of the Event's inputs — the Event is never wider than its sources. | DG-03 disposition §3; ImplementationGaps-02 outbound rule (L110) |
| 5 | **Perspective** (FA-PERSPECTIVE) | Generic governed artefact: registry-enumerable, content withheld (B-7) on current surfaces; excluded from the ratified discovery scope set. Corpus contains **no perspective-specific visibility classification doctrine — SILENT** (ADR-0121 silent; ImplementationGaps-02 L118, verified). Classified here by the general artefact-level form. | F14-D4-D11 Perspective row (L38, verified); ImplementationGaps-02 L118 |
| 6 | **Lens** (FA-LENS) | Same posture as Perspective: registry-enumerable, scope-set excluded, B-7 content-withheld. Lens *execution* is a visibility consumer operating within the admitted set; lens *records* are themselves visibility subjects. | F14-D4-D11 Lens row (L39, verified); ImplementationGaps-02 L117 |
| 7 | **Collection** | Membership confers no visibility (Membership ≠ Ownership, Collection ≠ Authority); collection visibility is a pre-understanding filter operating before Understanding, Discovery and Traversal; collection visibility never implies artefact visibility. | ADR-0133 D-5 Collections row (L730–739, verified); ADR-0125 D9 |
| 8 | **Governance Artefact** | Governed artefacts obey visibility exactly as every other artefact — requester-relative, fail-closed; no governance exemption. | ADR-0133 D-5 Re-Evaluation/Contradiction row (L771–775, verified) |
| 9 | **Derived Assertion** | **Wholly by containment until promotion.** A proposal has no independent visibility (no identity, no addressability — DG-04 ADDENDUM-01 DA-2); a Candidate inherits through its parent Understanding Event; a promoted Assertion becomes FA-ASSERTION with standard assertion visibility. Every derived form is never wider than its sources. See D4.5. | DG-04 DP-DA-B; ADR-0133 D-5 (L724–727, verified); **DG-04 contains no visibility clause — negative finding, grep-verified** |
| 10 | **Confidence Data** | Never independently visible; a field on addressable records. Discovery is confidence-invariant (G-5); visibility is never confidence-driven and confidence is never a visibility input — **visibility ≠ confidence** (ADR-0133; F14-D4-D11 ADDENDUM-01 DG-09 row L142–152). | DG-01 CONF doctrine; F14-D4-D11 Confidence row (L44, verified) |
| 11 | **Reasoning Goal** | Understanding-layer input artefact operating within the admitted working set; classification at registration under the general ADR-0133 D2 form. No per-class corpus doctrine beyond this — SILENT beyond the general form. | ADR-0133 D2 general form; ImplementationGaps-02 L122 |
| 12 | **Understanding Strategy** | Same posture as Reasoning Goal: general-form classification; working-set participant; SILENT beyond the general form. | ADR-0133 D2 general form; ImplementationGaps-02 L122 |

### D2.1 D2 finding

Every Understanding Layer artefact is either a standard governed artefact, a derived artefact bound by the inheritance rule, or a working-set participant. **No Understanding Layer artefact requires a new visibility mechanism** — but three classes (Perspective, Lens, and the derived family) currently sit under the *general* form only, because the corpus is silent. DP-V2/V3/V6 convert those silences into explicit recommended classifications; the Authority's disposition is what makes them doctrine.

---

## D3 — Discoverability, Readability, Resolution Layering (DG09-D3) — DG09-Q3, Q4, Q5, Q6

### D3.1 Three distinct planes

The ratified chain distinguishes visibility, discoverability, readability and resolution. DG-09 binds each to the Understanding Layer:

1. **Visibility** — governance evaluation, fail-closed, requester-relative, pre-discovery (ADR-0133; VG-2).
2. **Discoverability** — requires visibility (DM-3: discovery cannot occur without visibility); operates within Discovery Scopes (DM-6); discovery is content-free where content is withheld.
3. **Readability** — retrieval of content; independent of enumeration.
4. **Resolution** — addressing; identity-first; **resolution is on the graceful-degradation plane, and degradation never implies visibility admission** (VG-2; DM-6; ACA-10 annotation).

### D3.2 Discoverable-but-unreadable (DG09-Q5) — grounds DP-V7

The demonstrated posture is correct and is recommended as doctrine: a record may be **enumerated without its content being readable** — the Lattice estate demonstrates exactly this for Engrams, Perspectives and Lenses (enumerated in discovery, then content-free B-7 denial — G-7; F14-D4-D11 L41 verified). Disclosure obligations: denial is **content-free** (B-7); unavailability is recorded distinctly from denial ("Unavailable ≠ Denied", ADR-0133 D9). Discoverable-but-unreadable is therefore a *legal, first-class static posture*, not an error state.

### D3.3 Addressable-but-invisible (DG09-Q6) — grounds DP-V8

Visibility exists without discovery (DM-4), and addressing exists without visibility admission: a reference that resolves to an artefact the evaluator cannot see **fails CLOSED at the visibility evaluation** — IA-02's AccessDenied-at-resolution behaviour is the candidate-grade expression of this posture (VG-2, verified L404–407). Addressable-but-invisible is likewise a legal static state. **No scope value, no addressing form, and no Understanding Layer construct bypasses the visibility gate** (DM-6: not even "Everything").

### D3.4 D3 finding

The four planes compose strictly in VG-2 order for every Understanding Layer surface. Understanding services add **no new evaluation plane** and may never reorder the chain.

---

## D4 — Understanding-Layer Participation Model (DG09-D4) — DG09-Q7, Q8, Q9

### D4.1 Inbound rule (what understanding may see)

Understanding executes entirely within the admitted set. Perspectives and Lenses can select, weight, threshold and emphasise among visible artefacts; they can never widen visibility (monotonic narrowing, ADR-0133 D4/D7; "discovery cannot self-authorise", D7; ImplementationGaps-02 L108, verified). Visibility is never a ranking input and never a goal type (ADR-0133 D7 no-tenth-surface rule).

### D4.2 Outbound rule (what understanding produces)

Every derived artefact is *"classified, inherited or composed, fail-closed, and never wider than its sources"* (ADR-0133 D-5, verified L724–727). An Engram produced under a Perspective can never be more visible than the assertions it was built from (ImplementationGaps-02 L110, verified). Nothing generated inside understanding escapes the visibility envelope of its inputs.

### D4.3 Perspectives (DG09-Q8)

**Perspectives never alter visibility.** This is already binding: DP-P7 (visibility participation is consumption-only) and prohibition X-6 (never Widen Visibility). DG-09 confirms it and discharges the DG-06 §15 routing *Perspective Visibility Classification*: a Perspective record is a generic governed artefact (D2 row 5) — registry-enumerable, content-withheld, scope-set-excluded. The DG-06 routings *Discovery Scope Participation* and *Visibility Relationships* are dispositioned at D4.6 and D6.

### D4.4 Lenses (DG09-Q9) — the IA-05 AC2 tension, disclosed

**The tension (disclosed, not silently resolved).** IA-05-AC2 (verified L1005–1017) states: *"A Lens shall be capable of adjusting: Relevance, Priority, **Visibility**, Interpretive Weight, Narrative Importance — without mutating underlying Assertions, Relationships or Engrams."* DG-07 DP-L9 (ratified) permits lenses to *influence* Visibility among six interpretive surfaces, while the visibility doctrine (monotonic narrowing; ADR-0133 D4/D7) forbids anything inside understanding from widening admission. Read literally as admission-control, AC2 would contradict the ratified chain.

**RECOMMENDED reconciliation (Authority decides):** *"adjusting Visibility"* in IA-05-AC2 means the **visibility emphasis field of working-set entries within the already-admitted set** — the same reading as DP-L9's influence surface and DP-L10's output contract (*Updated IES State*, *Confidence Interpretation*). Lens "visibility adjustment" orders and emphasises interpretive attention among visible artefacts; it **never admits, never widens, never bypasses the visibility gate, and never persists beyond the Understanding Event's working set** (the Working Set is execution-scoped and non-persistent — IA-05 L1001, verified). AC2's own constraint clause ("without mutating underlying Assertions, Relationships or Engrams") supports this reading. This makes DP-L9, IA-05-AC2 and monotonic narrowing simultaneously true.

**Lens records** (as opposed to lens execution) are visibility subjects with the Perspective posture (D2 row 6).

### D4.5 Derived Assertions

DG-04 contains **no visibility clause** (negative finding, grep-verified — the disposition addresses identity, promotion, lineage and Engram relationship, never visibility). DP-V6 therefore grounds Derived Assertion visibility in what DG-04 *did* determine plus the outbound rule:

- **Proposal** (during understanding execution): no identity, no addressability, no registry presence (DA-2) → **no independent visibility**; exists only inside the execution working set, which is itself bounded by the inbound rule.
- **Candidate** (at Understanding Event completion): inherits through its parent Understanding Event and its sources; never wider than the Event's inputs (outbound rule).
- **Promoted Assertion**: becomes FA-ASSERTION — standard assertion visibility (D2 row 1). Promotion creates additional Knowledge, never replacement (DP-DA-G), and never mutates the Engram's visibility.

### D4.6 Discovery scope participation (WTW-4)

The ratified discovery scope set excludes FA-PERSPECTIVE and FA-LENS, and no "Everything" scope exists (WTW-4; DM-6 confirms no scope value bypasses visibility). DG-06 §4/§15 routed the scope-set question for FA-PERSPECTIVE/FA-LENS to DG-09.

**RECOMMENDED disposition:** the **semantic** question is answered — scope-set membership is a corpus-change matter, not a visibility-mechanism matter. The exclusion is a *planned posture*, not a doctrine gap: DM-6 already defines how any scope value behaves (evaluated under the governance filter, never instead of it). Whether FA-PERSPECTIVE/FA-LENS are *admitted to* the ratified scope set is a corpus change to the scope-set declaration and must enter through **COND-DS-C corpus-change discipline** (G-4 remains OPEN). DG-09 does not execute that change and does not recommend admission timing; it determines that *when* admission occurs, the general visibility chain applies unchanged.

### D4.7 D4 finding

Visibility and interpretation are strictly ordered: visibility decides admission; interpretation operates within admission and inherits its envelope on output. DG-09 introduces no interpretive authority over admission.

---

## D5 — Retired Content and Withholding Model (DG09-D5) — grounds DP-V9

**Binding input:** MUT law (succession not mutation; no history rewriting) and the No-Removal Invariant.

**Recommended posture:** retirement changes **currentness, not visibility mechanics**. A retired record:

1. remains addressable and auditable (lineage and provenance obligations are permanent);
2. is **never served as current** by any query (REG-15 posture: query never serves retired content as current — LS-2 / TestLS2CorporateReorganisation evidence);
3. fails closed for current-serving discovery of retired content (SP-5 posture — G-3);
4. never silently disappears: retirement is recorded, never a removal (MUT law).

This confirms the G-3 posture as doctrine **at the semantic level**. The behavioural refinements (how CLI surfaces express retired-content denial) remain WS-A-D7/COND-DS-B tracked posture matters — DG-09 disposes semantics only.

---

## D6 — Runtime and Services Interaction Model (DG09-D6) — grounds DP-V10

Understanding runtimes and services (DG-10's subject) consume visibility; they never evaluate or reinterpret it:

1. Every entry into understanding passes the VG-2 chain before interpretation begins (inbound rule).
2. Every surface — CLI, service, runtime — is a Surface/Operation under DP-ID-G; visibility evaluation is an Operation; no surface may operate anonymously (DP-ID-E).
3. No access path exists outside visibility evaluation (ADR-0133 D3): understanding services cannot create new paths.
4. Withholding is disclosed content-free (B-7) and unavailability is recorded distinctly from denial (ADR-0133 D9).
5. The runtime never widens admission as a side effect of execution (monotonic narrowing), including via rehydration flows (DG-07 flow types — Engram Rehydration inherits its sources' envelope).

**DG-10 consumption inputs (AC-DG09-5)** — what the Understanding Runtime determination receives from DG-09:

- C-1: The VG-2 evaluation order applies unchanged to every understanding entry point; no runtime plane may reorder it.
- C-2: The IES is constructed only from admitted artefacts; working-set visibility fields are emphasis-within-admission (D4.4 reading, subject to Authority adoption).
- C-3: All runtime outputs (Engrams, Understanding Events, Derived Assertion candidates) inherit source envelopes; no runtime output exceeds its inputs (outbound rule).
- C-4: Withholding surfaces (B-7 content-free denial; Unavailable ≠ Denied recording) are runtime obligations, carried into DG-10's runtime contract.
- C-5: Perspective/Lens records on runtime surfaces adopt the D2 row 5/6 posture; scope-set admission remains a COND-DS-C matter (D4.6).
- C-6: Attribution obligations (DP-ID-E) attach at every visibility-evaluated surface.

---

## D7 — Recommended Authority Determination (DG09-D7)

### DP-V table (all RECOMMENDED Option A)

| DP | Subject | RECOMMENDED disposition |
|---|---|---|
| **DP-V1** | Visibility ownership | **Option A.** Visibility is governance-owned and evaluated per the ratified chain (VG-2; ADR-0133) — fail-closed, requester-relative, pre-discovery. It bounds understanding from outside and has no position inside it. No Understanding Layer artefact self-authorises visibility. Visibility is never a ranking input, never a goal type, never confidence-driven. |
| **DP-V2** | Perspective-record visibility | **Option A.** Perspective records are generic governed artefacts: registry-enumerable, content-withheld (B-7), excluded from the ratified discovery scope set (WTW-4 posture). Classification is by the general ADR-0133 D2 form (corpus is SILENT on per-class doctrine — disclosed). Scope-set admission is a COND-DS-C matter. Perspective visibility never widens knowledge visibility. |
| **DP-V3** | Lens-record visibility | **Option A.** Same posture as DP-V2 for Lens records. Lens *execution* is a visibility consumer within the admitted set. |
| **DP-V4** | Understanding Event visibility | **Option A.** Events are first-class discoverable (DG-03 DP-UE-B fixed). Visible of an Event: its addressable record and lifecycle/attribution metadata. Reasoning content inherits the Event's input envelope — the Event is never wider than its sources. |
| **DP-V5** | Engram content visibility | **Option A.** Engram records are enumerable/addressable; content is inherited from sources and never wider than them (ADR-0133 D-5; ImplementationGaps-02 outbound rule). The demonstrated fail-closed posture (B-7 read withholding; G-7 content-free discovery denial) is confirmed as the correct semantic behaviour. |
| **DP-V6** | Derived Assertion visibility | **Option A.** Wholly by containment until promotion: Proposals have no visibility (no identity — DA-2); Candidates inherit through the parent Understanding Event; promoted Assertions take standard FA-ASSERTION visibility. Promotion never mutates the Engram or its visibility. (Fills the verified DG-04 silence; disclosed.) |
| **DP-V7** | Discoverable-but-unreadable | **Option A.** Ratified as a legal, first-class static posture: enumeration without content, disclosed content-free (B-7), unavailability recorded distinctly from denial ("Unavailable ≠ Denied"). |
| **DP-V8** | Addressable-but-invisible | **Option A.** Ratified as a legal static state: resolution to an unseen artefact fails CLOSED at the visibility evaluation (VG-2); no scope value (including "Everything") bypasses the gate (DM-6). |
| **DP-V9** | Retired-content visibility | **Option A.** Retirement changes currentness, not visibility mechanics: retired records remain addressable/auditable, are never served as current, fail closed for current-serving discovery (G-3/SP-5 confirmed as doctrine), and are never silently removed (MUT law). Behavioural refinements remain WS-A-D7/COND-DS-B tracked. |
| **DP-V10** | Visibility interaction with runtime and services | **Option A.** The D6 rules: runtime consumes visibility, never evaluates or reorders it; outputs inherit input envelopes; withholding disclosure obligations are runtime contract items; attribution attaches at every evaluated surface. |

### Standing findings disposition (AC-DG09-4)

| Finding | Substance | RECOMMENDED disposition |
|---|---|---|
| **WTW-3** | VG-2 fail-closed withholding of perspective/lens/engram content (CARRIED FORWARD) | **Semantics resolved by DP-V2/V3/V5/V7/V8.** The withholding posture is confirmed as doctrine. Behavioural/corpus changes remain routed through COND-DS-C / WS-A-D7 posture acts. **Not closed by DG-09 alone** — semantic disposition only. |
| **WTW-4** | Discovery scope excludes FA-PERSPECTIVE/FA-LENS; no "Everything" scope (AUTHORITY ROUTED to F:15) | **Semantics resolved by DP-V2/V3 + D4.6.** Exclusion confirmed as planned posture; DM-6 governs any future scope value; admission timing is a COND-DS-C corpus change (G-4 OPEN). Not executed here. |
| **G-3** | Retired content withheld; post-retirement discovery fails closed (SP-5) (COND-DS-B tracked) | **Semantics resolved by DP-V9.** Posture confirmed as doctrine; behavioural refinements remain tracked. |
| **G-7** | Perspective/lens/engram content withheld on all CLI surfaces; located-but-VISIBILITY-DENIED B-7 fail-closed (COND-DS-B tracked) | **Semantics resolved by DP-V2/V3/V5/V7.** Confirmed as doctrine; visibility ≠ confidence (ADR-0133) reaffirmed. Behavioural postures remain tracked. |

*Namespace caution (recorded): `ECOS-F-5-G7-*` is a different G-7 (F:5 WBS gate) and is never the finding dispositioned here.*

### IA-05-AC2 reconciliation (D4.4)

The tension is disclosed, not silently resolved. **RECOMMENDED:** the working-set reading (visibility-as-emphasis within admission). DG-07 DP-L9 remains ratified; ADR-0133 monotonic narrowing remains ratified; AC2 is interpreted so all three hold. Authority disposition makes this authoritative.

### Acceptance criteria self-check

| AC | Status |
|---|---|
| AC-DG09-1 — every visibility rule has an owning authority | Yes — every rule cites its owning ADR/act (D1–D6) |
| AC-DG09-2 — every rule has a documented scope | Yes — 12-subject matrix (D2) + planes (D3) |
| AC-DG09-3 — no contradiction with DG-03/04/06/07/08 | Yes — DP-UE-B, DP-DA-B, DP-P7/X-6, DP-L8/L9/L10, DP-ID-E/G consumed as fixed; the one tension (AC2) is disclosed with a RECOMMENDED reconciliation (D4.4) |
| AC-DG09-4 — WTW-3/WTW-4/G-3/G-7 explicitly dispositioned | Yes — D7 findings table |
| AC-DG09-5 — DG-10 runtime inputs provided | Yes — D6 C-1..C-6 |

---

## SILENT areas (stated as SILENT — not inferred into existence)

1. **Perspective/Lens per-class visibility classification doctrine** — SILENT in the corpus (ADR-0121 silent; ImplementationGaps-02 L118). Classified here by the general governed-artefact form; DP-V2/V3 make the recommendation explicit.
2. **Engram/Understanding-artefact enumeration in ADR-0133 D-5's derived-artefact inventory** — SILENT (verified L724–775: Collections, Snapshots, Materialised Discovery, Analytics, Exchange, Re-Evaluation/Contradiction only). Coverage is by the general forms, not by named disposition.
3. **DG-04 visibility clause** — SILENT (grep-verified). DP-V6 fills by containment doctrine, disclosed.
4. **Reasoning Goal / Understanding Strategy visibility doctrine** — SILENT beyond the general ADR-0133 D2 registration form.
5. **Standalone relationship-record visibility** — SILENT; relationships participate as embedded references.

---

## What this pack does not do

1. **Does not execute any corpus change.** Scope-set amendments (WTW-4), Register revisions and behavioural posture changes remain COND-DS-C / G-4 Authority matters. G-4 stays OPEN.
2. **Does not close WTW-3/WTW-4/G-3/G-7 as findings.** It disposes their *semantics*; their tracked postures (COND-DS-B) and any behavioural changes remain routed.
3. **Does not reopen any closed gate.** Identity, confidence, mutability, derived assertions, event structure, lens semantics and perspective semantics are consumed as fixed (commission §7).
4. **Does not introduce a new visibility mechanism, evaluation plane or record class.** The ratified chain is consumed unchanged.
5. **Does not determine Perspective/Lens scope-set admission timing.** It determines the semantic consequences of admission whenever it occurs.
6. **Does not bind DG-10.** D6 provides DG-10's visibility inputs; DG-10 owns the runtime determination.
