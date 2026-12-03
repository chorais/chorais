# DG-06 — Perspective Semantics Determination Pack

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-DG-06-DISPOSITION-01 -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: DG-06 Decision Record — Authoritative Perspective Semantics Baseline -->
<!-- Dispositioned by: AUTHORITY-ECOS-F-15-DG-06-DISPOSITION-01 -->
<!-- Promotion directed by: AUTHORITY-ECOS-F-15-DG-06-DISPOSITION-01 (ADDENDUM-02 §6 Future Candidate Promotion Rule) — commit rides the next preservation grant -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-C/ (candidate original preserved) -->

<!-- DISPOSITION METADATA (ADDENDUM-02 §6 — additive only, content unaltered) -->
<!-- Status: DISPOSITIONED — DG-06 CLOSED by AUTHORITY-ECOS-F-15-DG-06-DISPOSITION-01 -->
<!-- Adopted: DP-P1=A, DP-P2=A, DP-P3=A, DP-P4=A, DP-P5=A, DP-P6=A, DP-P7=A, DP-P8=A, DP-P9=A, DP-P10=A; §12 Perspective = Intent (canonical trilogy authoritative); §13 PWC action-scoped-derivation clarification adopted; §14 RT-P1..RT-P9 adopted as the normative Perspective Execution contract; §15 routings — Perspective Visibility Classification · Discovery Scope Participation · Visibility Relationships → DG-09; Perspective Runtime Integration · PWC Runtime · Initial Working Set Materialisation · Understanding Runtime Consumption → DG-10 -->

**Parent Act:** AUTHORITY-ECOS-F-15-DG-06-COMMISSION-01
**Gate:** DG-06 Perspective Semantics Gate (AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01) — **CLOSED** (AUTHORITY-ECOS-F-15-DG-06-DISPOSITION-01)
**Status:** DISPOSITIONED — all RECOMMENDED postures adopted in full (DP-P1..P10 all Option A; Perspective = Intent; PWC action-scoped clarification authoritative; RT-P1..RT-P9 normative). WS-C implementation planning authorised; DG-09/DG-10 consumptions recorded (D7.3).
**Date:** 2026-12-03
**Evidence classification:** All findings carry citations (file + locator). Where the corpus is silent this is stated as SILENT — never inferred into existence. Analyst recommendations are labelled RECOMMENDED and remain subject to Authority determination. Binding doctrine is cited by clause (CONF-x, DP-x, MUT-x, SIG-x, DP-Lx, DP-IDx, DP-UEx, DP-DAx) and never restated as analyst opinion.

**Binding inputs (commission §8 — consumed as fixed, not reopened):**

| Determination | Reference | Consumed as |
|---|---|---|
| Confidence Behaviour | AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 (CONF-1..CONF-10; DP-1..DP-7) | Fixed — esp. DP-1=B (canonical + Perspective Confidence Profiles simultaneously), DP-5=B (Understanding Confidence first-class), §10 interpretive rule |
| Mutability Law | AUTHORITY-ECOS-F-15-D1-DISPOSITION-01 (MUT-1..MUT-8; DP-A..DP-H) | Fixed — esp. DP-A (FA-PERSPECTIVE Supersedes succession; register revision act directed), DP-H (no-removal invariant), MUT-8 |
| Understanding Event | AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01 (DP-UE-A..G) | Fixed — 19-field contract carries driving Perspective (ADR-0123 D-2); UE materialisation (WS-B-4) blocks Perspective Execution |
| Derived Assertions | AUTHORITY-ECOS-F-15-DG-04-DISPOSITION-01 + ADDENDUM-01 | Fixed — proposal ≠ candidate ≠ assertion; understanding may propose, never decide |
| Signal Class | AUTHORITY-ECOS-F-15-D3-DISPOSITION-01 (SIG-1..SIG-12) | Fixed |
| Lens Semantics | AUTHORITY-ECOS-F-15-DG-07-DISPOSITION-01 (DP-L1..L10) | Fixed — IES model, chain order, conflict model, lens influence boundaries, runtime invariant |
| Identity & Attribution | AUTHORITY-ECOS-F-15-DG-08-DISPOSITION-01 (DP-ID-A..H) | Fixed — mandatory attribution on interpretive surfaces (DP-ID-E) |

---

## 1. The commission questions (DG06-Q1..Q10)

| # | Question | Answered in |
|---|---|---|
| DG06-Q1 | What is a Perspective, and what is a Perspective Definition? | D1, DP-P1 |
| DG06-Q2 | What exactly may a Perspective alter? | D2, DP-P2 |
| DG06-Q3 | What exactly may a Perspective never alter? | D2, DP-P3 |
| DG06-Q4 | How does a Perspective participate in Discovery? | D3 §3.1, DP-P4 |
| DG06-Q5 | How does a Perspective participate in Ranking? | D3 §3.2, DP-P5 |
| DG06-Q6 | How does a Perspective participate in Confidence? | D3 §3.3, D5, DP-P6 |
| DG06-Q7 | How does a Perspective participate in Visibility? | D3 §3.4, DP-P7 |
| DG06-Q8 | How does a Perspective participate in Interpretation? | D3 §3.5, DP-P8 |
| DG06-Q9 | How does a Perspective participate in Engram production? | D3 §3.6, DP-P9 |
| DG06-Q10 | What must DG-09 and DG-10 consume from DG-06? | D6, D7 §7.3 |

---

## D1 — Perspective Doctrine Review (DG06-D1)

### D1.1 The ratified identity of a Perspective

**Perspective = Why. Perspective = intent, not knowledge, not understanding, not execution.**

- F:4.1 (`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/perspective-model.md` L89–112): a Perspective "represents a conceptual viewpoint through which Information and Knowledge are interpreted"; "A Perspective does not itself constitute Knowledge. A Perspective influences how Knowledge is interpreted."
- F:4.17 (`perspective-model.md` L3137–3161): "A Perspective is not a Knowledge Artefact. A Perspective is not an Understanding Artefact. A Perspective represents intent."
- F:4.17 Perspective Characteristics (L3165–3185): a Perspective defines **Purpose, Viewpoint, Interpretive Intent, Domain of Interest, Meaning Context**; "A Perspective does not directly execute. A Perspective does not directly generate Engrams. A Perspective provides the conceptual context within which Understanding occurs."
- ADR-0121 D1 (`chorais/docs/adr/ADR-0121-perspective-and-lens-registry-model.md` L211 ff.): "Perspective = why — the interpretive stance or purpose"; the epistemic line: no perspective state ever acquires Fact Status, Canonical Confidence or any ADR-0117 epistemic property (L226; lens analogue ImplementationGaps-01 L52–55).
- IA-05 §3.1–§3.3 (`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-05-understanding-and-evaluation-contract.md` L201–232): Perspective defines **why understanding occurs**; primarily influences **Knowledge Selection** rather than Understanding execution itself; may include knowledge, exclude knowledge, prioritise domains, establish understanding intent — and "does not directly modify Assertions, Relationships or Engrams."
- Ontology hierarchy (F:4.17 L3617–3651): Paradigm (Unresolved) → **Perspective (Why)** → Lens Chain (How) → Understanding (Process) → Engram (What Was Understood) → Assertions + Relationships (Knowledge).

### D1.2 Perspective vs Perspective Definition

- **Perspective** = the conceptual viewpoint (F:4.1).
- **Perspective Definition** = the persisted, governed, executable registry representation: it "assembles one or more Lens Definitions into an ordered Lens Chain used during Understanding" (F:4.17 L3292–3314: "The Perspective remains the conceptual viewpoint. The Perspective Definition becomes the executable registry representation of that viewpoint.").
- Perspective Data Model candidate structure (F:4.17 L3318–3502): **Id · Name · Version · Description · Purpose · Lens Definitions · Governance · Scope · Lifecycle · Lineage · Metadata**; Governance = ownership (User / Collection / Governance / Organisation Owned); Scope = "defines where the Perspective may operate" (Personal / Collection / Organisation / Mesh); Lineage = Derived From / Depends On / **Supersedes**.
- Registry classification (F:4.17 L3655–3675): Perspectives are Registry Artefacts — **Persisted, Versioned, Governed, Discoverable, Composable** — "However Perspectives do not directly participate in the Knowledge Fabric."
- Addressability: `perspective://<id>` implemented and verified ACTIVE — FA-PERSPECTIVE declared FA-class, AUTHORITY grade (`ECOS-F-14-2B-object-addressability-specification.md` L174; F14-D4-D11 Perspective row L38).

### D1.3 The canonical triad (DG-07 §13 — restated as boundary, not reopened)

```text
Perspective   =  Why      (intent — DG-06 scope)
Lens          =  How      (behaviour — DG-07 DP-L1..L10, closed)
Understanding =  What Does This Mean?  (process)
```

F:4.17 L3189–3211: "A Lens defines behaviour. A Lens does not define purpose." F:4.17 Understanding Topology (L3506–3546): the Perspective provides **Intent**; the Lens Chain provides **Behaviour**.

### D1.4 Perspective lifecycle and evolution

- **Six-state lifecycle** — F:4.20 (`perspective-model.md` L3707–3785): Draft → Review → Approved → Active → Superseded → Archived.
- **Governed separately from Lens changes** — F:4.20 Historical Reproducibility (L3806–3808): "Perspective changes constitute changes to Understanding intent and must therefore be governed separately from Lens changes."
- **Succession semantics** — DG-02 DP-A (AUTHORITY-ECOS-F-15-D1-DISPOSITION-01): FA-PERSPECTIVE **shall declare Supersedes succession**; register revision act directed; register revision pending, execution semantics may proceed (same posture as FA-LENS under DP-B). The F:4.17 data model already carries `Supersedes` as a lineage example (L3490–3502).
- **Version recording for replay** — ADR-0122 D4 and F:4.20: the perspective version is part of the recorded execution provenance consumed by Historical Reproducibility (with lens chain, versions and ordering — DG-07 D1.4).
- **Recorded discrepancy (disclosed, not silently corrected):** the F:4.17 data model's Lifecycle field lists **four** candidate states — Draft / Active / Superseded / Archived (L3474–3486) — while F:4.20 ratifies a **six**-state lifecycle (adds Review / Approved, L3739–3767). RECOMMENDED: the F:4.20 six-state lifecycle governs (mirrors the lens lifecycle, F:4.15); the data-model field requires register-maintenance reconciliation (DG-03 DP-UE-G precedent — recorded, auditable, non-destructive).

### D1.5 Current capability posture (F14-D4-D11 baseline)

FA-PERSPECTIVE (F14-D4-D11-understanding-capability-matrix.md L38): Defined/Stored/Addressable **IMPLEMENTED** (created with payload + Perspective Confidence Profiles + `-confidence`; LS-1/4/7 estates); Discovery **PARTIAL** — registry-enumerable but **excluded from the ratified discovery scope set** (content-free ECOS-F:6 denial) and B-7 content-withheld (G-1/G-7); Executable **DEFERRED** — no perspective execution machinery; **proven non-influencing by identical ordering digests** (LS-1 `9d8dd600…`, LS-3 `e929d81a…`, LS-7 `4c12e5f7…`) → Perspective Execution is in the F:15 boundary (AD-14-UL-3); Evolvable **MISSING** — `perspective update` → typed UPS-9 refusal (LS-5); evolution not authorised under current law; routing accompanies F:15 scoping (now DG-02 DP-A).

Planning reconciliation row 1 (`AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01.md` L269): Perspective Execution — **Critical**, WS-C; depends on I-01 identity, UE materialisation and the mutability law (all now closed or in flight). "Understanding Event materialisation blocks Perspective Execution (events carry the driving perspective)" (L401).

### D1.6 Recorded doctrine: what a Perspective affects (planning reconciliation §2.2, L134–160)

1. **Primary discriminator.** The Perspective establishes the first appraisal applied to an understanding action: it selects/amends the initial working set and **amends canonical confidence into perspective-weighted confidence for that action**. Perspectives **do not interpret or rewrite content** — they provide confidence so Understanding can rank which assertions matter *to that perspective*.
2. **Vocabulary.** Perspective influences the wording/vocabulary of the understanding (explanatory subjective position — the "box in shade from two sides" model): mutually exclusive assertions can both be true relative to their vantage. Lens vocabulary is kept separate to preserve responsibility boundaries.
3. **Event provenance.** The driving Perspective and Perspective Contributors are recorded on the Understanding Event (ADR-0123 D-2; register edges FA-UNDERSTANDING-EVENT → FA-PERSPECTIVE).

**What is prohibited (L151–153):** any mutation of stored knowledge; any reinterpretation that rewrites assertion content; authority over Lens weights — "Lenses modify within the subjectivity the Perspective establishes — they are modifiers, not the authority."

---

## D2 — Perspective Influence Model (DG06-D2)

### D2.1 What a Perspective MAY alter (DG06-Q2)

**RECOMMENDED binding list — the complete authorised influence surface:**

```text
P-1  The Initial Working Set
     first appraisal of an understanding action — include /
     exclude / prioritise domains (IA-05 §3.3; reconciliation §2.2
     item 1) — selection only, never stored-state change

P-2  Action-scoped confidence weighting
     canonical confidence amended INTO perspective-weighted
     confidence for that action (reconciliation §2.2 item 1) —
     formalised in D5; never a mutation of stored Canonical
     Confidence (D13 row 4; IA-05 §12.1; D2.2)

P-3  Understanding intent
     Purpose · Viewpoint · Interpretive Intent · Domain of
     Interest · Meaning Context (F:4.17 L3165–3179); the intent
     under which the Lens Chain executes (F:4.17 L3506–3546)

P-4  Explanatory vocabulary posture
     the subjective vantage from which the understanding is
     worded ("box in shade from two sides" — reconciliation
     §2.2 item 2); mutually exclusive assertions may both be
     true relative to vantage; LENS vocabulary remains separate
     (responsibility boundary preserved)

P-5  The Lens Chain assembly
     the Perspective Definition assembles the ordered chain
     (F:4.17 L3292–3314) — the Perspective AUTHOURS the chain;
     it does not modify lens behaviour during execution
     (DG-07 DP-L3: chain order is part of the deterministic
     definition; recorded, not improvised)

P-6  Governance expectation posture
     perspectives may influence governance expectations —
     Evidence Requirements, Confidence Thresholds, Review
     Requirements, Authorisation Rules (governance-model §17,
     L779–799) — bounded by DP-P10

P-7  Event and Engram provenance
     driving Perspective + Perspective Contributors recorded on
     the Understanding Event and the resulting Engram
     (ADR-0123 D-2/D4; ADR-0122 D4)
```

### D2.2 What a Perspective MAY NEVER alter (DG06-Q3)

**RECOMMENDED binding prohibition list:**

```text
X-1  Stored knowledge state
     no mutation of Assertions, Relationships, Engrams or any
     stored artefact (IA-05 §3.3; reconciliation §2.2 prohibited
     list; ADR-0121 D6.3 knowledge preservation)

X-2  Assertion content or meaning
     no reinterpretation that rewrites assertion content
     (reconciliation §2.2); a Perspective ranks which assertions
     matter TO THAT PERSPECTIVE — it never rewrites what an
     assertion says

X-3  Canonical Confidence
     no perspective state ever acquires or mutates Canonical
     Confidence (ADR-0121 L226; D13 class ownership — COND-B1-B;
     perspective-weighted confidence is action-scoped
     derivation per D5, never stored-state change)

X-4  Lens behaviour weights during execution
     no authority over Lens weights — "Lenses modify within the
     subjectivity the Perspective establishes — they are
     modifiers, not the authority" (reconciliation §2.2 L151–153);
     the Perspective assembles the chain (P-5) but never reaches
     into lens execution (DG-07 DP-L3/DP-L4 govern execution)

X-5  Fact Status / epistemic properties
     no perspective state acquires Fact Status or any ADR-0117
     epistemic property (ADR-0121 L226); acceptance, promotion
     and governance decisions are never perspective-driven
     (D13 §10: confidence participates, never decides — and the
     perspective is the intent behind the confidence, not a
     decision surface)

X-6  Visibility
     a Perspective never widens visibility (monotonic narrowing —
     ADR-0133 D4/D7; ImplementationGaps-02 §1 inbound rule:
     perspectives execute within the admitted set)

X-7  Discovery admission
     a Perspective never widens discovery candidacy and never
     self-authorises discovery input (ADR-0126 D4/D10; D3 §3.1
     below)

X-8  Knowledge creation
     perspective confidence never creates new Assertions — it
     "represents alternative evaluation of the same Assertion"
     (knowledge-foundations.md L185–204; F:2.5 per D13 L101/142)

X-9  Authority
     perspectives inform; they never decide (bounded by DP-P10;
     consistent with D13 §10 and DG-04 ADDENDUM-01 DA-5)
```

**Inference (Reasoning):** the MAY list (P-1..P-7) and the MAY-NEVER list (X-1..X-9) are mutually consistent — every prohibited surface is one where the corpus already vests the authority elsewhere (Lattice owns knowledge state; ADR-0121 owns the epistemic line; DG-07 owns lens execution; ADR-0133 owns visibility; governance owns decisions). Confidence: HIGH.

---

## D3 — Perspective Participation Matrix (DG06-D3)

The commission's six explicit participation dispositions.

### §3.1 Discovery participation (DP-P4)

**RECOMMENDED: PARTICIPATES AS REGISTRY ARTEFACT · DOES NOT PARTICIPATE AS KNOWLEDGE-DISCOVERY TARGET OR INPUT SURFACE.**

Corpus state:

- F:4.17 (L3655–3675): Perspectives are Registry Artefacts and are **"Discoverable"** — alongside Persisted, Versioned, Governed, Composable.
- Discovery Model §5 (`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/discovery-model.md` L258–296): Discovery Scope is a first-class Discovery concern (F:9.2); the **candidate** scope list includes Assertions, Relationships, Engrams, Collections, Knowledge, Understanding, Everything.
- Implementation posture: FA-PERSPECTIVE is registry-enumerable but **excluded from the ratified discovery scope set** — content-free ECOS-F:6 denial plus B-7 content-withholding (G-1/G-7); WTW-4 routes the scope-set question for disposition ("Discovery scope excludes FA-PERSPECTIVE/FA-LENS; no 'Everything' scope (DM-6)" — `ECOS-F-14-4-d10-lattice-walk-the-walk-report.md` L114).
- No lens/perspective discovery input surface exists (F:14:4 D-3; DG-07 D2.2: "lenses can never widen visibility"; reconciliation L187–188 binding guardrail: no lens input surface on Discovery; Discovery remains confidence-invariant until row 9 is realised).

**RECOMMENDED determination:**

1. Perspectives participate in Discovery **only** as addressable, registry-enumerable FA-PERSPECTIVE records (the F:4.17 "Discoverable" posture) — never as discovery input that widens candidacy, never as an admission stage.
2. The question of whether FA-PERSPECTIVE/FA-LENS enter the **ratified discovery scope set** (WTW-4 · DM-6 · candidate "Understanding"/"Everything" scopes) is **routed to DG-09 with the corpus-change discipline** (COND-DS-C precedent from D3 SIG-8/G-4): DG-06 disposes the semantics — perspective records are visibility subjects and scope-set candidates — but no scope-set change is authorised by this pack alone.
3. A Perspective never functions as a discovery filter or ranking surface over the corpus (X-7; ranking is intra-understanding per §3.2).

### §3.2 Ranking participation (DP-P5)

**RECOMMENDED: PARTICIPATES — INTRA-UNDERSTANDING RANKING ONLY, VIA ACTION-SCOPED PERSPECTIVE-WEIGHTED CONFIDENCE.**

- Reconciliation §2.2 item 1: perspectives "provide confidence so Understanding can rank which assertions matter *to that perspective*."
- IA-05 §3.2: Perspective primarily influences **Knowledge Selection** rather than Understanding execution itself.
- The F:14 baseline proved the current zero-participation state (identical ordering digests with perspectives present — D1.5). Perspective Execution (WS-C) is precisely the capability that converts this from non-participation to intra-understanding participation.
- Ranking boundary: perspective-weighted confidence ranks the working set *inside* an understanding action (Initial Working Set → IES). It does **not** rank discovery ordering (confidence-invariant until row 9, reconciliation L199–201), does not rank retrieval (Confidence-Aware Retrieval is WS-E row 9 — once realised, it must consume perspective-weighted confidence consistent with D13 CONF-2 "participate in perspective execution through Perspective Confidence Profiles"), and does not reorder the Lens Chain (DG-07 DP-L3 — chain order is recorded configuration, never perspective-reordered at runtime).

### §3.3 Confidence participation (DP-P6)

**RECOMMENDED: PARTICIPATES — AS PROFILE CLASS OWNER AND ACTION-SCOPED DERIVATION SOURCE; NEVER AS CANONICAL-CONFIDENCE MUTATOR.** (Full model in D5.)

- Perspective Confidence Profiles are a ratified confidence class (D13 L29: "Ratified as class; semantics reserved" — ADR-0117 D7 → CAND-0122 lineage) and D13 DP-1=B adopts Canonical Confidence + Perspective Confidence Profiles **simultaneously** — canonical remains Assertion-owned; perspective confidence remains Perspective-relative evaluation; neither replaces the other.
- Per-Assertion overlay semantics: "Perspectives may maintain additional perspective-specific confidence and interpretation metadata … Perspective-specific confidence does not create new Assertions. It represents alternative evaluation of the same Assertion" (knowledge-foundations L185–204); PSU-006 L918–928 illustration — same fact, `finance: confidence: 0.8` vs `stocks: confidence: 0.6`.
- Perspectives also **express** confidence thresholds consumed by governance (D13 L101; governance-model §17).
- Boundaries: never creates Assertions (X-8); never mutates stored Canonical Confidence (X-3 — D13 row 4, IA-05 §12.1); never alters governance authority (D13 L142 MAY-NOT); F12-OQ1 representation (single value vs per-profile records) **remains OPEN** (ADR-0136 D11, per D13 L142) — routed, not decided here.

### §3.4 Visibility participation (DP-P7)

**RECOMMENDED: PARTICIPATES AS CONSUMER UNDER VISIBILITY ONLY — PERSPECTIVE-RECORD VISIBILITY CLASSIFICATION REMAINS OPEN (DG-09).**

- Inbound: perspectives execute **within** the admitted set — understanding only ever sees what governance already admitted (Governance Filter → Collection Filter → Discovery, non-reorderable; monotonic narrowing — ADR-0133 D4/D7). A Perspective never widens visibility (X-6; ImplementationGaps-02 §1 inbound rule).
- Outbound: Engrams produced under a Perspective can never be more visible than the assertions they were built from (derived-artefact discipline, ADR-0133 D5 general form — ImplementationGaps-02 §1 outbound rule).
- Perspective **records** as visibility subjects: "No knowledge found in corpus of perspective-specific visibility classification doctrine — ADR-0121 contains no visibility determination. A perspective record would fall under generic artefact-level governance visibility if classified, but no explicit disposition exists" (ImplementationGaps-02 §1 Perspective row). **SILENT — routed to DG-09**, consistent with DG-07 SILENT item 3.
- Scope field (Personal / Collection / Organisation / Mesh — F:4.17 L3456–3470) bounds *where a Perspective may operate*; it is not a visibility classification. DG-09 owns the classification question.

### §3.5 Interpretive participation (DP-P8)

**RECOMMENDED: PARTICIPATES — AS INTENT AND SUBJECTIVITY ESTABLISHMENT; NEVER AS CONTENT INTERPRETATION.**

- The Perspective establishes the interpretive intent under which Understanding occurs (F:4.17 L3165–3185; IA-05 §3.1) — the "Why" that the Lens Chain implements and the provider executes on.
- Subjectivity model (reconciliation §2.2 item 2): the Perspective establishes the vantage — "mutually exclusive assertions can both be true relative to their vantage" — the conceptual ground for F:1.9 divergence and the Engram Perspective Boundary (D3 §3.6).
- Vocabulary influence is **explanatory-posture** influence (P-4): how understanding is worded from the vantage; **lens vocabulary stays separate** (responsibility boundary preserved — reconciliation L146).
- The Perspective does **not** interpret or rewrite content (X-2; reconciliation L140–142): interpretation behaviour belongs to the Lens Chain (DG-07) executed by the provider under the established intent.
- Layer separation: Understanding operates at the Lattice layer; Personas and Scenas operate above it and consume Understanding Artefacts — "Understanding creates understanding. Personas act upon understanding" (F:6 §15, `understanding-model.md` L929–960). A Perspective is not a Persona; it is the registry-representable intent at the Lattice layer.

### §3.6 Engram participation (DP-P9)

**RECOMMENDED: PARTICIPATES — AS SINGULAR DRIVER AND RECORDED PROVENANCE; NEVER AS CO-OWNER.**

- **Singular Attribution Rule (ADR-0123 D4, L542–625 — F5-OQ1 Resolved):** every Understanding Event carries **exactly one driving Perspective** — the Perspective whose intent owns the event — **or an explicit None** (valid for events with no viewpoint: reference collections, accepted knowledge groups; contributors may still be recorded). Composite lens chains never create composite perspective identity.
- **Engram Perspective Boundary (F:4.17 L3549–3613):** an Engram belongs to exactly one Perspective; different Perspectives may produce different Engrams from the same underlying Knowledge — "They remain distinct understandings" — aligning with F:1.9 (Engrams, Divergence and Cognitive Dissonance) and preserving the Knowledge/Understanding distinction.
- **Contributors are provenance, never ownership** (ADR-0123 D4; ADR-0122): participating perspectives gain no stewardship of the Engram; contributors are distinct from Attribution roles (contributors name perspectives; attribution names responsible actors — DG-08 DP-ID-E governs the latter).
- **Replay carriage:** the perspective version is recorded with the lens chain, versions and ordering for Historical Reproducibility (F:4.20; ADR-0122 D4; F:6 §13 Replay Inputs).
- **Knowledge stability:** "Changing Perspectives never requires Knowledge reconstruction" (ADR-0123 D3 preservation rule, L535–537); lens/perspective change never auto-invalidates existing Engrams (ADR-0121 D7 no-auto-invalidation; F:4.15 Engram Impact).
- Engram field coverage: Perspective Identity / Perspective Contributors implemented (`fa-knowledge.yaml:889-904`; F14-D4-D11 alignment table L98).

---

## D4 — Perspective Execution Model (DG06-D4)

Perspective Execution is a Critical F:15 capability (reconciliation row 1; AD-14-UL-3). Pipeline position (reconciliation L418–438): **Perspective applied as primary discriminator → Initial Working Set** → Lens Chain execution (IES per-lens accumulation, DG-07) → Provider Input Package (Reasoning Goal, Strategy, Perspective, Lens Chain Identity) → execute flow → materialise Understanding Event (Perspective + contributors) → Engram.

**Runtime responsibilities (RECOMMENDED — mirror of DG-07 RT list):**

**RT-P1 Consume the driving Perspective.** The driving Perspective is declared on the Understanding Event input — never inferred at runtime; attribution per DG-08 DP-ID-E (Requested By / Executed By / Reviewed By / Approved By mandatory — no anonymous perspective execution).

**RT-P2 Resolve singular attribution.** Exactly one driving Perspective or explicit None (ADR-0123 D4); composite chains resolve contributors, never co-ownership.

**RT-P3 Apply the primary discriminator.** Establish the Initial Working Set (include / exclude / prioritise domains — IA-05 §3.3) and produce action-scoped perspective-weighted confidence (D5) over the admitted set. Selection only; nothing stored-state changes.

**RT-P4 Establish intent for the chain.** Bind Purpose / Viewpoint / Interpretive Intent / Domain of Interest / Meaning Context (F:4.17) and the explanatory vocabulary posture; assemble-consume the recorded Lens Chain (the Definition authored it; the runtime reads it — DG-07 DP-L3).

**RT-P5 Enforce guardrails.** The X-1..X-9 prohibition list (D2.2) — no knowledge mutation, no content rewrite, no Canonical Confidence mutation, no lens-weight authority, no visibility widening, no discovery self-authorisation, no governance decisions.

**RT-P6 Record provenance.** Driving Perspective + Perspective Contributors on the Understanding Event (DG-03 19-field contract) and Engram; perspective version recorded for replay (F:4.20; ADR-0122 D4).

**RT-P7 Consume governance scope.** The Scope field (Personal / Collection / Organisation / Mesh) and governance-informed expectations (governance-model §17) are consumed as governance-controlled inputs; the runtime reads governance, never self-authorises (DP-P10 boundary).

**RT-P8 Respect lifecycle posture.** Only Approved/Active perspective versions participate in production Understanding without escalation; Draft-version participation is provisional and recorded as such on the Event (mirror of DG-07 RT-8; F:4.20 lifecycle).

**RT-P9 Complete and hand off.** The intent-established Initial Working Set + perspective-weighted confidence + provenance hand to Lens execution (DG-07 RT-1..RT-9) and, at completion, to Engram construction (DG-04 ADDENDUM-01 lifecycle).

**Dependency note:** UE materialisation (WS-B-4, DG-03) blocks Perspective Execution — events carry the driving perspective (reconciliation L401). DG-06 execution semantics are authoritative for WS-C once dispositioned; machinery follows WS-B-4.

---

## D5 — Perspective Confidence Interaction Model (DG06-D5)

### D5.1 The two ratified components (D13 DP-1=B — consumed, restated)

1. **Perspective Confidence Profiles** — per-Assertion overlay evaluations owned by the Perspective steward (D13 L29, L98, L101; knowledge-foundations L185–204; PSU-006 illustration). Alternative evaluation of the same Assertion; never creates Assertions.
2. **Perspective-expressed confidence postures** — thresholds/expectations consumed by governance (governance-model §17; D13 L177).

### D5.2 The reconciliation mechanism, formalised (RECOMMENDED)

The reconciliation records that the Perspective "amends canonical confidence into **perspective-weighted confidence** for that action" (§2.2 item 1). The corpus contains no further mechanism ("no recorded mechanism exists beyond the profile concept" — reconciliation L159–160). RECOMMENDED formalisation, consistent with all binding doctrine:

```text
Perspective-Weighted Confidence (PWC)

  a per-action, per-Assertion derived evaluation produced at
  Perspective Execution (RT-P3) by combining:

      Canonical Confidence (read-only)
      + the driving Perspective's Confidence Profile for that
        Assertion (where one exists)
      + the action's confidence constraints (D13 row 4 posture)

  scope:       exists only within the understanding action
               (Initial Working Set → IES); never persisted as
               stored Canonical Confidence; never written back
               to the Assertion

  recorded:    the derivation is recorded on the Understanding
               Event (DG-03 contract) as part of execution
               provenance for replay

  participates: intra-understanding ranking and selection
               (§3.2); understanding generation as selection-
               only reference (D13 CONF-2); never acceptance,
               promotion, governance or fact status
```

**Critical clarification (disclosed):** the reconciliation verb "amends" is **action-scoped** — it amends the *evaluation applied during the action*, not the stored canonical value. Reading it as stored-canonical mutation would contradict D13 row 4, IA-05 §12.1 and ADR-0121 L226. This formalisation is the RECOMMENDED authoritative reading.

### D5.3 Open interactions — routed, not decided

| Open item | State | Routing |
|---|---|---|
| F12-OQ1 — single value vs per-profile confidence representation | OPEN (ADR-0136 D11; D13 L142) | WS-B Confidence Formalisation contract work; D13 DP-1=B already binds that both exist — representation mechanics remain |
| F6-OQ2 — Confidence Behaviour / Conflict Behaviour strategy fields | F6-OQ2 named by reconciliation §2.2 as unformalised | D13 DP-7=B bounds behaviour categories; WS-B-1-D1..D3 own the computation/evolution/threshold models; Perspective × strategy-field interaction implements against those models at WS-C |
| Row 9 — Confidence-Aware Retrieval | G-5: retrieval/discovery currently confidence-invariant | WS-E; when realised, consumes PWC consistent with CONF-2 and §3.2 boundaries |
| Perspective Confidence Profile carrying structure | Class ratified; record-level carrying structure not yet in register (fa-knowledge.yaml covers profile presence in LS estates) | WS-B formalisation contract; no silent schema invention |

---

## D6 — Perspective Governance and Lifecycle Model (DG06-D6)

### D6.1 Registry artefact posture

Perspectives are governed Registry Artefacts — Persisted, Versioned, Governed, Discoverable, Composable (F:4.17 L3655–3675; ADR-0121 OC-2) — with `perspective://<id>` addressability implemented (D1.2). Four Registry Artefact classes of Understanding (Perspective, Lens, Reasoning Goal, Understanding Strategy) inherit the standard Registry model (F:6 §16, per ADR-0123 source note L31).

### D6.2 Lifecycle and evolution

Six-state lifecycle (F:4.20 — D1.4, with the data-model discrepancy disclosed); perspective changes governed **separately** from lens changes (L3806–3808); evolution = **versioned succession via Supersedes** (DG-02 DP-A — register revision act directed, pending); immutable version history for replay; no-auto-invalidation of downstream Engrams (ADR-0121 D7; F:4.15 analogue).

### D6.3 Inheritance stance (F4-OQ1/F4-OQ6/F4-FC2 — OPEN in corpus)

**RECOMMENDED:** Perspective inheritance remains **out of F:15 scope and not required**. Basis: structural perspective inheritance was already rejected as the reuse model (ADR-0121 OC-6); composition is the sole reuse mechanism (ADR-0121 D1.6); multi-perspective participation is expressed by composing lenses from multiple perspectives into one chain under one driving intent (ADR-0123 D4); F4-OQ6/F4-FC2 remain open for future investigation without blocking F:15.

### D6.4 Perspective-conflict stance (F4-OQ3/F4-FC3 — deferred in corpus)

**RECOMMENDED:** Perspectives do not **conflict** within an execution — each Understanding Event carries exactly one driving Perspective (ADR-0123 D4), so two perspectives never contend inside one event. Where different perspectives produce different understandings of the same knowledge, both Engrams are **preserved** — divergence, not conflict (F:4.17 Engram Perspective Boundary; F:1.9). F4-FC3 (Perspective Conflict Resolution, deferred "pending Governance Model discussions") remains deferred and is **not reopened**; the DG-06 stance records the execution-level answer only.

### D6.5 Governance participation (DP-P10)

**RECOMMENDED: INFORMS — NEVER DECIDES.**

- Ratified: "Perspectives may influence governance expectations" — Evidence Requirements, Confidence Thresholds, Review Requirements, Authorisation Rules; "Governance policies may be informed by Perspective without changing the underlying Governance Framework" (governance-model §17, L779–799).
- Open: the degree to which Perspective / Lens / Reasoning Goal may alter governance behaviour remains unresolved (F7-OQ7, L1130–1148).
- D13 L142 MAY-NOT (ratified): perspective confidence never alters governance authority.
- **RECOMMENDED F:15 binding:** a Perspective may inform governance expectations as declared, consumed configuration; it may never decide acceptance, promotion, authorisation or any governance outcome; no perspective-driven governance decision path is authorised in F:15. The F7-OQ7 degree question remains open for governance doctrine — DG-06 fixes only the execution boundary.

---

## D7 — Recommended Authority Determination (DG06-D7)

### D7.1 DP-P disposition table

| # | Question | RECOMMENDED disposition |
|---|---|---|
| DP-P1 | Perspective identity | **Option A** — Perspective = Why (intent: Purpose, Viewpoint, Interpretive Intent, Domain of Interest, Meaning Context — F:4.17); Perspective Definition = executable registry form assembling the ordered Lens Chain; `perspective://<id>` addressability; not a Knowledge/Understanding Artefact (D1.1/D1.2) |
| DP-P2 | Influence surface | **Option A** — P-1..P-7 binding list (D2.1): initial working set · action-scoped confidence weighting · understanding intent · explanatory vocabulary posture · lens-chain authorship · governance-expectation posture · event/engram provenance |
| DP-P3 | Prohibitions | **Option A** — X-1..X-9 binding list (D2.2): no stored-knowledge mutation · no content rewrite · no Canonical Confidence mutation · no lens-weight authority · no Fact Status/epistemic acquisition · no visibility widening · no discovery admission authority · no knowledge creation · no authority decisions |
| DP-P4 | Discovery participation | **Option A** — participates only as registry-enumerable FA-PERSPECTIVE record; never as discovery target-admission input; discovery scope-set question (WTW-4/DM-6) routed to DG-09 with COND-DS-C corpus-change discipline (D3 §3.1) |
| DP-P5 | Ranking participation | **Option A** — intra-understanding ranking only, via action-scoped perspective-weighted confidence; no discovery/retrieval ranking until row 9 (WS-E); never chain-order authority (D3 §3.2) |
| DP-P6 | Confidence participation | **Option A** — Perspective Confidence Profiles (overlay class, DP-1=B) + perspective-weighted confidence as action-scoped derivation (D5.2); never creates Assertions; never mutates stored Canonical Confidence; F12-OQ1 representation remains OPEN (routed) |
| DP-P7 | Visibility participation | **Option A** — consumer under visibility only; never widens; perspective-record visibility classification SILENT → routed to DG-09 (D3 §3.4) |
| DP-P8 | Interpretive participation | **Option A** — establishes intent and subjectivity (vantage model); never interprets or rewrites content; explanatory vocabulary posture with lens vocabulary separate; Personas remain above the Lattice layer (D3 §3.5) |
| DP-P9 | Engram participation | **Option A** — Singular Attribution Rule (exactly one driving Perspective or None — ADR-0123 D4); contributors provenance-never-ownership; exactly-one Engram Perspective Boundary; version recorded for replay; changing Perspectives never requires Knowledge reconstruction (D3 §3.6) |
| DP-P10 | Governance participation | **Option A** — informs governance expectations, never decides; F7-OQ7 degree remains open for governance doctrine; no perspective-driven governance decision path authorised in F:15 (D6.5) |

### D7.2 Gate-board posture after recommended adoption

```text
DG-01 Confidence Behaviour     CLOSED  AUTHORITY-ECOS-F-15-D13-DISPOSITION-01
DG-02 Mutability Law           CLOSED  AUTHORITY-ECOS-F-15-D1-DISPOSITION-01
DG-03 Understanding Event      CLOSED  AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01
DG-04 Derived Assertions       CLOSED  AUTHORITY-ECOS-F-15-DG-04-DISPOSITION-01 (+ADDENDUM-01)
DG-05 Signal Class             CLOSED  AUTHORITY-ECOS-F-15-D3-DISPOSITION-01
DG-06 Perspective Semantics    THIS PACK — recommends CLOSED
DG-07 Lens Semantics           CLOSED  AUTHORITY-ECOS-F-15-DG-07-DISPOSITION-01
DG-08 Identity & Attribution   CLOSED  AUTHORITY-ECOS-F-15-DG-08-DISPOSITION-01
DG-09 Visibility               OPEN    (consumes DP-P4/P7 routings)
DG-10 F:15 Runtime             OPEN    (consumes D4 pipeline position + RT-P list)
```

### D7.3 What DG-09 and DG-10 must consume (DG06-Q10)

**DG-09 (Visibility) consumes:**

1. Perspectives are visibility **consumers**, never wideners (DP-P7; monotonic narrowing binding).
2. Perspective **records** are visibility subjects whose classification doctrine is SILENT in the corpus — DG-09's explicit disposition territory (ImplementationGaps-02 §1 Perspective row).
3. The discovery scope-set question (WTW-4 · DM-6 · whether FA-PERSPECTIVE/FA-LENS join the ratified scope set) routes to DG-09 under the COND-DS-C corpus-change discipline (DP-P4).

**DG-10 (Understanding Runtime) consumes:**

1. Pipeline position: Perspective → Initial Working Set → Lens Chain → Provider → Event → Engram (D4).
2. The RT-P1..RT-P9 runtime responsibility list (D4) as the Perspective-execution contract.
3. PWC production point and action-scoped lifetime (D5.2) — runtime materialises the derivation and records it on the Event.
4. Determinism: the driving Perspective + version are part of the recorded deterministic definition of an Understanding Event (ADR-0123 D4; F:4.20 replay carriage).

---

## SILENT areas (stated as SILENT — not inferred into existence)

1. **Perspective-record visibility classification doctrine.** ADR-0121 contains no visibility determination (ImplementationGaps-02 §1 Perspective row). DG-09 territory.
2. **F12-OQ1 confidence representation** (single value vs per-profile records) — OPEN per ADR-0136 D11 (D13 L142). Routed to WS-B formalisation; not decided here.
3. **Perspective Confidence Profile record-level carrying structure** in the register — WS-B formalisation contract; no silent schema invention.
4. **Perspective inheritance** — F4-OQ1/F4-OQ6/F4-FC2 open; recommended out of F:15 scope (D6.3); future investigation unchanged.
5. **Perspective conflict resolution as a governance concern** — F4-OQ3/F4-FC3 deferred pending Governance Model discussions; execution-level stance recorded (D6.4), doctrine not reopened.
6. **Paradigm** — F4-OQ4/F4-FC1; intentionally undefined, no finding depends on it.
7. **Chord representation of Perspectives/Lenses** — F4-FC4; intentionally unresolved.
8. **Perspective-informed governance degree** — F7-OQ7 open; DG-06 fixes the execution boundary only (D6.5).
9. **Federated-scope perspective operation** (Scope = Mesh) — mesh/federation machinery outside F:15 scope (F14-RC-D6 §4); the Scope value is consumed as declared configuration, no federation behaviour formalised here.

## What this pack does not do

- **Does not reopen any closed gate** (commission §8). All seven closed-gate determinations are consumed as fixed inputs throughout.
- **Does not disposition DG-09 or DG-10.** It produces their consumption inputs (D7.3) and routes the three open items that belong to them.
- **Produces no register amendment.** The FA-PERSPECTIVE Supersedes binding remains pending its explicit register revision act (DG-02 DP-A); the F:4.17 lifecycle-field discrepancy is disclosed for register-maintenance reconciliation, not silently corrected here.
- **Produces no implementation.** WS-C Perspective Execution is authorised only after Authority disposition of this pack; machinery sequencing remains UE materialisation (WS-B-4) → Perspective Execution.
- **Never quotes from memory.** Every locator in this pack was verified against primary text this session (2026-12-03). The one interpretive clarification (the action-scoped reading of the reconciliation's "amends" verb, D5.2) is disclosed as RECOMMENDED formalisation, not as recorded corpus text.
