# Plugin Architecture Open Questions Review — 01

**Programme:** Plugin Architecture ADR Programme (ECOS-ecosystem-expansion)
**Activity:** Plugin Architecture Open Questions Review (commissioned per AD-ADR-0106-RATIFICATION-01 §11/§16)
**Date:** 2026-10-28
**Review Type:** Inventory and disposition analysis. Not a ratification activity. No ADRs created or modified.
**Scope:** ADR-0101 through ADR-0106 and their complete lifecycle artefact chains
**Precedent:** Evidence standards of the ADR-0101–0106 review chain

---

# 1. Executive Summary

**Observed:** All six planned ADRs are ratified (ADR-0101 through ADR-0106; HEAD `f8dbed5`). Their Open Questions sections contain **42 ADR-body open questions** (0101: 5; 0102: 8; 0103: 8; 0104: 7; 0105: 7; 0106: 7), every one of which carries an explicit `Deferred` marker — deferral was a recorded decision in each ratification, never an omission.

**Observed:** Four questions raised by earlier ADRs were resolved by later ones and shall not remain open in any successor planning:

- ADR-0101 OQ-5 (resolution fabrication policies) → resolved by ADR-0104 §11.5 FB-3 disposition and §13 binding consumption of ADR-0101 §13.1–13.4.
- ADR-0103 OQ-5 (federation–provenance relationship) → resolved by ADR-0105 (provenance relationship accepted; provenance evaluation inputs §6B).
- ADR-0103 OQ-6 (trust-boundary exposure) → resolved at ownership level by ADR-0105 (transport integrity and trust-boundary exposure accepted, §10.2/§10.3; rule content remains open under ADR-0105 OQ-5).
- ADR-0104 OQ-5 (trust participation interfaces) → resolved by ADR-0105 §11A participation surfaces (resolution-time vs admission participation distinguished).

**Observed:** Of the 42 ADR-body questions, the surviving disposition is: **34 OPEN** (deliberately deferred), **4 RESOLVED/ROUTED-RESOLVED** (above), **4 ROUTED** to non-ADR destinations (runtime estate concerns, tracked OQs, forward-concern registers). In addition, **15 non-OQ items** (estate conflicts, successor obligations, housekeeping) were identified from the review chains and ratified records.

**Inferred:** The programme exhibits **complete architectural coverage, not unresolved architectural gaps**. Every remaining open question is either (a) a policy/representation/governance deferral that the foundation ADRs were expressly forbidden to decide (foundation-vs-policy separations in ADR-0105; runtime-first posture in ADR-0106), or (b) an implementation-scoped estate migration item routed to ECOS-E. No open question challenges the ownership model of the six ratified ADRs.

**Recommended:** Close 2 housekeeping non-questions; carry 34 open questions forward as recorded governance/implementation deferrals under a single consolidated register (this document); treat ECOS-E as the discharge point for the 8 implementation-class items.

---

# 2. Open Questions Inventory

Every question identified, with origin evidence. Status values per the commission scale; a question appears once (duplicates consolidated in §8; cross-references noted).

## 2.1 Identity

| ID | Question | Origin | Status | Evidence (origin) |
|---|---|---|---|---|
| 0101-OQ-1 | Should Plugin become a first-class ADR-0100 identity category? | ADR-0101 §17 | OPEN (Governance) | ADR-0101 L794–800; ratification record L128 ("authority leaning favourable; no category created") |
| 0101-OQ-2 | Publisher identity model | ADR-0101 §17 | OPEN (Governance) | ADR-0101 L802–808 |
| 0101-OQ-3 | Alias architecture | ADR-0101 §17 | OPEN (Governance) | ADR-0101 L810–816 |
| 0101-OQ-4 | Manifest schema structure | ADR-0101 §17 | OPEN (Governance + Implementation) | ADR-0101 L818–824; estate has no manifest declaration surface (C-1, ADR-0102 draft review L81; A-12 successor prerequisite recorded) |
| 0101-OQ-5 | Resolution fabrication policies | ADR-0101 §17 L826–830 ("Deferred to ADR-0104") | RESOLVED via routing | See §3.1 |

## 2.2 Capability

| ID | Question | Origin | Status | Evidence (origin) |
|---|---|---|---|---|
| 0102-OQ-1 | Should Capabilities become a dedicated RegistryHub registry category? (PD-1 leaning recorded, not decided) | ADR-0102 §22 L1204–1216 | OPEN (Governance) | §8 + OQ-1; ratification record L77/L122 ("PD-1 remains open; ratification does not decide it") |
| 0102-OQ-2 | Should Traits become a dedicated RegistryHub category? | ADR-0102 §22 L1216–1222 | OPEN (Governance) | L1216–1222 |
| 0102-OQ-3 | How should Capability governance operate? | ADR-0102 §22 L1224–1230 | OPEN (Governance) | L1224; §7.2 vocabulary control; L424 |
| 0102-OQ-4 | How should Capability namespaces be structured? (includes identifier naming convention, L139) | ADR-0102 §22 L1232–1238 | OPEN (Governance) | L1232; L139 |
| 0102-OQ-5 | What matching algorithm(s) should be standardised? | ADR-0102 §22 L1240–1246 | OPEN (Implementation-leaning) | L1240 |
| 0102-OQ-6 | Should strong and weak Traits be formally distinguished? | ADR-0102 §22 L1248–1254 | OPEN (Governance) | L1248 |
| 0102-OQ-7 | Where should Capability dependency declarations primarily reside (Registry Objects vs Plugin distributions)? | ADR-0102 §22 L1256–1264 | OPEN (Governance) | L1256; §10.4 leaning recorded; ratification record L71 |
| 0102-OQ-8 | How do Capability versions relate to Plugin versions and ADR-0006 compatibility? | ADR-0102 §22 L1266–1272 | OPEN (Governance) | L1266; §13.4/L811; ADR-0006 owns compatibility |

## 2.3 Resource

| ID | Question | Origin | Status | Evidence (origin) |
|---|---|---|---|---|
| 0103-OQ-1 | Should Resources become a dedicated Registry category? (Topic 3 leaning recorded) | ADR-0103 §19 L1371–1383 | OPEN (Governance) | L1371–1383; ratification record L81/L127 |
| 0103-OQ-2 | How should Resource freshness thresholds be governed? (federation guarantee semantics) | ADR-0103 §19 L1385–1395 | OPEN (Governance) — structural part answered | §11.5 answers structure (MRKS ≠ Guaranteed Current); thresholds/guarantees remain open |
| 0103-OQ-3 | How should Resource taxonomy governance operate? | ADR-0103 §19 L1397–1403 | OPEN (Governance) | L1397 |
| 0103-OQ-4 | How should conflicting federated observations be surfaced? | ADR-0103 §19 L1405–1411 | OPEN (near-duplicate of 0103-OQ-8; see §8) | L1405; §11.3 records conflicts without resolving |
| 0103-OQ-5 | Relationship between Resource Federation and future provenance systems? | ADR-0103 §19 L1413–1419 | RESOLVED via routing | See §3.2 |
| 0103-OQ-6 | What resource information is safe to expose across trust boundaries? | ADR-0103 §19 L1421–1429 ("Trust ownership remains ADR-0105") | ROUTED → ownership RESOLVED; rule content OPEN under 0105-OQ-5 | See §3.3 |
| 0103-OQ-7 | Should resource observations become first-class artefacts or remain node-owned transient measurements? | ADR-0103 §19 L1431–1439 | OPEN (Governance; interacts with 0105-OQ-3) | L1431 |
| 0103-OQ-8 | Which observations are authoritative when observations conflict? | ADR-0103 §19 L1441–1447 | OPEN (Governance; interacts with trust evaluation and selection) | L1441 |

## 2.4 Resolution

| ID | Question | Origin | Status | Evidence (origin) |
|---|---|---|---|---|
| 0104-OQ-1 | Should Candidate Sets become RegistryHub artefacts? | ADR-0104 §23 L1375–1381 | OPEN (Governance; candidate-set materialisation family, §8) | L1375 |
| 0104-OQ-2 | What outcome taxonomy should be standardised? (incl. final placement of Prerequisites Unsatisfied) | ADR-0104 §23 L1383–1389 | OPEN (Governance) — with received inputs | L1383; §11.5/§11.6 record ADR-0101 §13.3 taxonomy and ADR-0102 §12 leaning as received inputs; RC-1 confirms open-by-design |
| 0104-OQ-3 | How should Admission policies be represented? | ADR-0104 §23 L1391–1397 | OPEN (Governance; duplicate cluster with ADR-0105 §21A, §8) | L1391 |
| 0104-OQ-4 | How should Scheduling be governed? | ADR-0104 §23 L1399–1405 | OPEN (Governance) | L1399; ownership received and held by ADR-0104 (§15.3/§15.4), model/policy/algorithm deferred |
| 0104-OQ-5 | What trust participation interfaces are required? | ADR-0104 §23 L1407–1413 | RESOLVED via routing | See §3.4 |
| 0104-OQ-6 | How should unresolved candidate ties be represented? | ADR-0104 §23 L1415–1425 | OPEN (Implementation obligation) | L1415; posture recorded (tie-break recorded with frozen selection, composing with ADR-0096); representation mechanism deferred |
| 0104-OQ-7 | What precedence ordering governs the selection policy layers (§8.5)? | ADR-0104 §23 L1427–1437 | OPEN (Implementation obligation — must be resolved and frozen before deterministic progression) | L1427; layering model recorded by A-7; exact precedence not ratified; RC-2 |

## 2.5 Trust

| ID | Question | Origin | Status | Evidence (origin) |
|---|---|---|---|---|
| 0105-OQ-1 | What trust model should become canonical? | ADR-0105 §21 L1037–1041 | OPEN (Governance) | L1037; §21A trust scoring schemes / reputation systems recorded-not-adopted |
| 0105-OQ-2 | What governance taxonomy should become canonical? | ADR-0105 §21 L1043–1047 | OPEN (Governance) | L1043; §21A governance policy frameworks |
| 0105-OQ-3 | How should provenance be represented? | ADR-0105 §21 L1049–1053 | OPEN (Architecture/Implementation) | L1049; §6B records inputs; estate cannot yet materialise Distribution/Version links (amendment review §4) |
| 0105-OQ-4 | How should integrity evidence be standardised? | ADR-0105 §21 L1055–1059 | OPEN (Governance) | L1055; §10A integrity event records define required content, not standard format |
| 0105-OQ-5 | What trust-boundary exposure rules are required? | ADR-0105 §21 L1061–1065 | OPEN (Governance) — destination of 0103-OQ-6 | L1061; §10.2/§10.3 accept transport-integrity ownership; rules remain to be determined |
| 0105-OQ-6 | How should provenance be represented across federation? | ADR-0105 §21 L1067–1071 | OPEN (Governance) | L1067 |
| 0105-OQ-7 | How should governance consequences participate in runtime admission? | ADR-0105 §21 L1072–1076 | OPEN (Governance) | L1072; relates to 0104-OQ-3 and admission participation surfaces (§11A) |

Plus ADR-0105 §21A Forward Architectural Concerns (recorded-not-adopted, L1078–1126): governance policy frameworks; admission policy frameworks; trust scoring schemes; reputation systems; federated governance models; cross-domain governance; risk models; operational exception models; human approval workflows; DQ-1 (frozen Scena trust behaviour); DQ-2 (in-flight Scena trust behaviour); DQ-3 (trust revocation policy levels); DQ-4 (governance override semantics); DQ-5 (deterministic build guarantees); DQ-6 (federated trust synchronisation); DQ-7 (integrity-recovery workflows); SU OQ-3 (GOV architecture vs provenance-depth levels); SU OQ-4 (frozen/in-flight execution handling after trust changes). All GOVERNANCE — see §5.

## 2.6 Language

| ID | Question | Origin | Status | Evidence (origin) |
|---|---|---|---|---|
| 0106-OQ-1 | What concrete grammar should become canonical? | ADR-0106 §22 L907–911 | OPEN (Future authority; runtime-first §6A) | L907; adoption requires separate authority disposition; tracks Topic 6 SU OQ-4 (§22A L965–967) |
| 0106-OQ-2 | What operator set should become canonical? | ADR-0106 §22 L913–917 | OPEN (Future authority) | L913 |
| 0106-OQ-3 | How should collection traversal be represented? | ADR-0106 §22 L919–923 | OPEN (Future authority) | L919; All()/AllInOrder() models ratified, representation not |
| 0106-OQ-4 | How should aggregation semantics be standardised? | ADR-0106 §22 L925–929 | OPEN (Future authority) | L925 |
| 0106-OQ-5 | What projection model should become canonical? | ADR-0106 §22 L931–935 | OPEN (Future authority) | L931 |
| 0106-OQ-6 | How should query evaluation compose with distributed operation? | ADR-0106 §22 L937–941 | OPEN (Architecture/Implementation) | L937 |
| 0106-OQ-7 | How should future collection optimisations be governed? | ADR-0106 §22 L943–947 | OPEN (Governance) | L943 |

Plus §22A dispositions: SU OQ-1/2/3 → RUNTIME (routed to ADR-0104 runtime estate concerns); SU OQ-4 → ROUTED into 0106-OQ-1; SU OQ-5 → forward concern, recorded-not-adopted (GOVERNANCE). See §4/§5/§6.

## 2.7 Non-OQ Items (from review chains and ratified records)

| ID | Item | Origin | Status |
|---|---|---|---|
| NQ-1 | FB-3 estate conflict: fallback identity synthesis at `chorais/execution/hub.py` L404 (`source="runtime_hub_fallback"`) vs ADR-0104 §11.5 FB-3 disposition | ADR-0104 amendment review RC-3; ratification checklist L31 | IMPLEMENTATION (live until ECOS-E remediation; AP-R6 records "implementation remediation remains successor work") |
| NQ-2 | ADR-0068 consume-or-supersede obligation before any new capability register/catalogue | ADR-0102 §13.3 L780–782 | ROUTED → Implementation obligation |
| NQ-3 | Estate conflicts C-1…C-8 (manifest fields absent; code-payload capability registration; vocabulary fragmentation ×6; shape fragmentation; hardcoded literals; test-only enforcement) | ADR-0102 draft review L81–88; carried per L145 into ECOS-E planning | IMPLEMENTATION |
| NQ-4 | ADR-0101 estate migration distance (version hardcodes, FB-3 marker loss, plugin-origin carrier, manifest absence, incremental ingestion, INV-1 plugin dimension, ExecutionContext carrier) | ADR-0101 final validation review, remaining concerns §3 | IMPLEMENTATION |
| NQ-5 | Trait-shaped vs identity-keyed query-surface asymmetry | ADR-0106 §19C L793 | IMPLEMENTATION (acknowledged migration pressure, not resolved) |
| NQ-6 | Estate trust vocabulary (trust_rank / TrustScale / SecurityLevel / RegistrySignature) predates ADR-0099 regime | ADR-0105 amendment review §4 | IMPLEMENTATION (future alignment) |
| NQ-7 | Default ordering policy for AllInOrder() | ADR-0106 §8.4 | RUNTIME / CONFIGURATION (not ratified by ADR-0106 by design) |
| NQ-8 | ADR-0006 status field reads "Proposed" while programme treats it as ratified baseline | ADR-0101 final validation §1; ADR-0104 amendment review RC-5 | NOT-AN-OPEN-QUESTION (programme housekeeping) |
| NQ-9 | M-7 Capability Engine disposition (one-line, optional) | ADR-0102 amendment review remaining concerns | NOT-AN-OPEN-QUESTION (optional authority choice; responsibilities already distributed consistently) |
| NQ-10 | §3A wording trim option (governance-guidance sentence) | ADR-0102 amendment review remaining concerns | NOT-AN-OPEN-QUESTION (style option) |
| NQ-11 | ADR-0102 A-10/A-12 recorded successor prerequisites (test-only enforcement surfaces; missing manifest declaration fields) | ADR-0102 amendment review remaining concerns | IMPLEMENTATION (subsumed by NQ-3) |
| NQ-12 | Provenance chain Distribution/Version link materialisation dependency | ADR-0105 amendment review §4 | IMPLEMENTATION (under ADR-0101 successor work) |
| NQ-13 | ADR-0013/ADR-0022 governance-semantics successor disposition | ADR-0105 amendment review §4 | GOVERNANCE (deliberately in §21A scope) |
| NQ-14 | Candidate Set realised-snapshot persistence / rehydration posture | ADR-0104 §7.4 (L486, L500: rehydration under changed trust = new execution) | IMPLEMENTATION (posture recorded; mechanism deferred — related to SU OQ-3) |
| NQ-15 | Plugin Architecture Open Questions Review itself (this activity) | ADR-0105 §21A tail; ADR-0106 §1 Blocks-field note | DISCHARGED by this document |

---

# 3. Resolved Questions

Questions raised earlier and resolved by later programme activity. Per the commission: such questions shall not remain open.

## 3.1 ADR-0101 OQ-5 — Resolution fabrication policies → RESOLVED by ADR-0104

- **Origin (Observed):** ADR-0101 §17 OQ-5, L826–830: "Resolution fabrication policies. Deferred to ADR-0104." Ratification record L100/L129: "§13.3 / OQ-5 — fabrication/failure outcome ownership → ADR-0104."
- **Resolution source (Observed):** ADR-0104 §11.5 FB-3 disposition — Resolution may fail; fallback identity synthesis is incompatible with the ratified direction (ratified as AP-R6 in AD-ADR-0104-RATIFICATION-01 §8); loud failure anchored at §11.3; §13 consumes ADR-0101 §13.1–13.4 as binding inputs (ratification checklist L31, L28).
- **Supporting text (Observed):** AD-ADR-0104-RATIFICATION-01 §8 AP-R6: "FB-3 fallback identity synthesis is incompatible with the ratified architectural direction. The disposition recorded by ADR-0104 is accepted. Implementation remediation remains successor work."
- **Residual (Inferred):** The architectural question is closed. The estate remediation (NQ-1) is an implementation obligation, not an open architectural question.

## 3.2 ADR-0103 OQ-5 — Federation–provenance relationship → RESOLVED by ADR-0105

- **Origin (Observed):** ADR-0103 §19 OQ-5, L1413–1419: "What relationship should exist between Resource Federation and future provenance systems? Deferred." Ratification record L143: ADR-0105 "receives the provenance-relationship question OQ-5."
- **Resolution source (Observed):** ADR-0105 ratification: "Provenance Relationship" accepted as handoff (AD-ADR-0105-RATIFICATION-01 §4); ADR-0105 §6B records provenance evaluation inputs (User/Role, Assembly, Scena, Registry Object, Plugin Distribution, Plugin Version, Namespace) and plugin-of-origin as architectural fact; §21A routes federated provenance representation to OQ-6 / DQ-6.
- **Residual (Inferred):** The relationship is architecturally established (federated resource state participates as provenance-relevant observed input; provenance ownership ADR-0105). Representation mechanics remain open under 0105-OQ-3/OQ-6 — different questions, correctly still open.

## 3.3 ADR-0103 OQ-6 — Trust-boundary exposure → ownership RESOLVED by ADR-0105; rule content open

- **Origin (Observed):** ADR-0103 §19 OQ-6, L1421–1429: "What resource information is safe to expose across trust boundaries? … Trust ownership remains ADR-0105. Deferred."
- **Resolution source (Observed):** ADR-0105 §10.2/§10.3 acceptances (transport-integrity ownership accepted; "Observation remains ADR-0103" — amendment review §5); AD-ADR-0105-RATIFICATION-01 §4: "Observation Transport Integrity / Trust-Boundary Exposure" accepted.
- **Residual (Observed):** The question "what rules are required" survives as **0105-OQ-5** (L1061–1065) — this is the successor's own deferral, not a dangling 0103 question. 0103-OQ-6 is therefore classified ROUTED-and-closed at ownership level.

## 3.4 ADR-0104 OQ-5 — Trust participation interfaces → RESOLVED by ADR-0105

- **Origin (Observed):** ADR-0104 §23 OQ-5, L1407–1413: "What trust participation interfaces are required? Deferred." §19 (participation-only posture) and OQ-5 routing recorded in the ratification chain.
- **Resolution source (Observed):** ADR-0105 §11A (amendment A-6): trust participation surfaces established, distinguishing Resolution-time participation from Admission participation; AD-ADR-0105-RATIFICATION-01 §4: "Trust Participation / Admission Participation" accepted; §10.4/§15A participation-only posture preserved.
- **Residual (Observed):** Interface *surfaces* are established; concrete interface mechanisms are implementation work under ADR-0104 runtime estate concerns. No architectural question remains.

---

# 4. Routed Questions

Questions intentionally routed to a recorded destination outside the originating ADR.

| Question | From | Destination | Evidence |
|---|---|---|---|
| Candidate Set runtime type / minimum API / persistence (Topic 6 SU OQ-1/2/3) | ADR-0106 §22A L953–961 | ADR-0104 runtime estate concerns | §22A: "Outside ADR-0106 language ownership. Remains with ADR-0104 runtime estate concerns." |
| Future Chord syntax for discovery/query (Topic 6 SU OQ-4) | ADR-0106 §22A L965–967 | ADR-0106 OQ-1 (canonical grammar) | "Tracked by ADR-0106 OQ-1… Adoption requires separate authority disposition (§6A)." |
| Fabrication/failure outcome ownership | ADR-0101 §13.3/OQ-5 | ADR-0104 §11.5/§12/§13 (consumed; resolved — §3.1) | ADR-0101 ratification record L129 |
| Trust-boundary exposure rules | ADR-0103 OQ-6 | ADR-0105 OQ-5 | §3.3 above |
| Provenance relationship | ADR-0103 OQ-5 | ADR-0105 §6B (consumed; resolved — §3.2) | ADR-0103 ratification record L143 |
| Scheduling ownership ("When") | ADR-0102 §17/§17A (BC-2); ADR-0103 §14 | ADR-0104 §15.3/§15.4 (received and held; model deferred; OQ-4) | ADR-0104 ratification checklist L35 |
| Satisfaction-outcome ownership (No Candidate / Unsatisfied Dependency / Prerequisite Failure) | ADR-0102 §12 | ADR-0104 §11/OQ-2 (received as inputs; taxonomy still open) | ADR-0102 ratification record L71 |
| GOV interaction with provenance-depth; post-trust-change execution handling (Topic 4 SU OQ-3/4) | ADR-0105 §21A L1120–1124 | Forward Architectural Concerns (recorded-not-adopted) | §21A tail |
| ADR-0068 disposition obligation | ADR-0102 §13.3 | Successor implementation (NQ-2) | L780–782 |
| Cross-boundary resource exposure constraints | ADR-0103 §11.6 | ADR-0105 transport-integrity governance (accepted) | ADR-0103 ratification record L121 |

---

# 5. Governance Questions

Questions that remain legitimate governance concerns — policy, taxonomy, and authority decisions that the foundation ADRs were expressly structured not to decide.

**Observed cluster G-1 — Canonical models and taxonomies (Governance):**
0105-OQ-1 (canonical trust model), 0105-OQ-2 (canonical governance taxonomy), 0105-OQ-4 (integrity evidence standardisation), 0102-OQ-3 (capability governance operation), 0102-OQ-6 (strong/weak Traits), 0103-OQ-3 (resource taxonomy governance), 0104-OQ-4 (scheduling governance).

**Observed cluster G-2 — Policy frameworks (Governance; ADR-0105 §21A recorded-not-adopted):**
governance policy frameworks; admission policy frameworks (consolidates 0104-OQ-3); trust scoring schemes; reputation systems; risk models; operational exception models; human approval workflows; governance override semantics (DQ-4); trust revocation policy levels (DQ-3); deterministic build guarantees (DQ-5).

**Observed cluster G-3 — Federated and cross-domain governance (Governance):**
federated governance models; cross-domain governance; federated trust synchronisation (DQ-6); provenance across federation (0105-OQ-6); SU OQ-3 (GOV vs provenance-depth levels); SU OQ-4 (frozen/in-flight execution after trust changes); DQ-1/DQ-2 (frozen/in-flight Scena trust behaviour).

**Observed cluster G-4 — Identity and registry-structure authority decisions (Governance):**
0101-OQ-1 (Plugin identity category), 0101-OQ-2 (publisher identity model), 0101-OQ-3 (alias architecture), and the registry-category family consolidated in §8 (D-1).

**Observed cluster G-5 — Language authority decisions (Governance/Future authority):**
0106-OQ-1…OQ-5, OQ-7 — all require separate authority dispositions under the runtime-first posture (§6A); none may be decided by implementation work alone.

**Observed cluster G-6 — Boundary-exposure rules (Governance):**
0105-OQ-5 (trust-boundary exposure rules; destination of 0103-OQ-6), 0105-OQ-7 (governance consequences in runtime admission).

**Inferred:** Every governance cluster traces to an explicit recorded-not-adopted mechanism (ADR-0105 §21A; ADR-0106 §22/§22A; per-ADR `Deferred` markers). None was silently embedded in foundational architecture — the failure mode the programme's forward-concern mechanism was designed to prevent (ADR-0105 §21A preamble; commission §10).

---

# 6. Runtime / Implementation Questions

Questions that are runtime design, implementation detail, configuration, or deployment concerns rather than architecture — reclassified per the commission.

| Item | Reclassification | Evidence |
|---|---|---|
| Default ordering policy for AllInOrder() | RUNTIME / DEPLOYMENT / CONFIGURATION | ADR-0106 §8.4: "Ordering policies are runtime, deployment, and configuration concerns. ADR-0106 does not ratify specific ordering policies." |
| Candidate Set runtime type (Topic 6 SU OQ-1) | RUNTIME DESIGN | ADR-0106 §22A: "Runtime-type concern… Remains with ADR-0104 runtime estate concerns." |
| Minimum Candidate Set runtime API (Topic 6 SU OQ-2) | RUNTIME DESIGN | §22A: "Minimum API concern…" |
| Candidate Set / execution state persistence (Topic 6 SU OQ-3; NQ-14) | RUNTIME DESIGN / IMPLEMENTATION | §22A: "Persistence concern…"; §7.4 records the posture (rehydration under changed trust = new execution) |
| Tie-break representation mechanism (0104-OQ-6) | IMPLEMENTATION obligation — posture already ratified (record tie-break with frozen selection; ADR-0096 deterministic winner) | ADR-0104 §8.4 L597; §23 OQ-6 |
| Policy-layer precedence freeze (0104-OQ-7) | IMPLEMENTATION obligation — must be discharged and frozen before deterministic registry-candidate progression | ADR-0104 §11.4 L619; RC-2 |
| Matching algorithm standardisation (0102-OQ-5) | IMPLEMENTATION-leaning (algorithm choice, not ownership) | ADR-0102 §22; matching ownership ADR-0102, algorithm deferred |
| Manifest schema structure (0101-OQ-4) | Split: schema *governance* (Governance) + estate manifest surface creation (IMPLEMENTATION — NQ-3/NQ-4) | ADR-0101 §17; C-1 |
| Provenance representation mechanics (0105-OQ-3) | IMPLEMENTATION-leaning (inputs ratified §6B; materialisation blocked on NQ-12) | ADR-0105 amendment review §4 |
| Query evaluation over distributed operation (0106-OQ-6) | Split: architectural composition (remains OPEN architecture) + distribution mechanics (IMPLEMENTATION) | ADR-0106 §22 |
| Estate migration items NQ-1, NQ-3, NQ-4, NQ-5, NQ-6 | IMPLEMENTATION (ECOS-E) | §2.7 |

---

# 7. Superseded Questions

| Question | Superseded by | Evidence |
|---|---|---|
| Topic 2 Shared Understanding original OQ-1 (should Capabilities exist as registry objects?) | Superseded by PD-1 (Preliminary Direction) within the Topic 2 SU itself | ADR-0102 §22 OQ-1: "The Topic 2 Shared Understanding superseded its original question with PD-1"; §8/§10.4/L476 |
| Topic 6 SU OQ-4 as an independent question | Superseded as independent item — folded into ADR-0106 OQ-1 | ADR-0106 §22A L965–967 |
| Pre-programme capability catalogue question (ADR-0068 Provider Capability Catalogue) | Superseded-in-waiting: ADR-0102 §13.3 obliges successor work to consume-or-supersede ADR-0068 before any new catalogue | ADR-0102 L780–782; ratification record L77 |

**Observed:** No ADR-body open question was superseded by a later ADR in a way that leaves contradiction; supersession occurred only within Shared Understandings (pre-ADR artefacts) and by consolidation into successor OQs.

---

# 8. Duplicate Consolidation

**Observed duplicate/near-duplicate clusters. Each cluster is one question for successor planning; member IDs all remain individually recorded in their ADRs (no ADR text is modified by this review).**

- **D-1 — RegistryHub first-class categories.** 0101-OQ-1 (Plugin as identity category) + 0102-OQ-1 (Capability category, PD-1 leaning) + 0102-OQ-2 (Trait category) + 0103-OQ-1 (Resource category, Topic 3 leaning) + 0104-OQ-1 (Candidate Sets as RegistryHub artefacts) + Topic 6 SU OQ-1 (Candidate Set runtime type — materialisation variant). *Consolidated question:* which concepts become first-class RegistryHub categories/runtime types, in what order, under the ADR-0097 role model. All members defer to successor work within the same role model; all carry recorded learnings (PD-1; Topic 3 first-class position). One authority decision sequence discharges the family.
- **D-2 — Admission policy.** 0104-OQ-3 (admission policy representation) + ADR-0105 §21A "Admission policy frameworks" + (related) 0105-OQ-7 (governance consequences in runtime admission). Same policy layer viewed from ADR-0104 (representation) and ADR-0105 (consequence participation). One governance workstream.
- **D-3 — Canonical trust model.** 0105-OQ-1 + §21A trust scoring schemes + reputation systems + DQ-3 (revocation levels). One trust-policy workstream.
- **D-4 — Trust vs execution state.** DQ-1 (frozen Scena trust behaviour) + DQ-2 (in-flight Scena trust behaviour) + SU OQ-4 (frozen/in-flight handling after trust changes). Same question in three recordings; consolidate.
- **D-5 — Trust-boundary exposure.** 0103-OQ-6 ≡ 0105-OQ-5 (ownership resolved; rule content single question).
- **D-6 — Provenance representation.** 0105-OQ-3 (representation) + 0105-OQ-6 (across federation) + 0103-OQ-5 residual (relationship resolved; representation open). One provenance-representation workstream; 0103-OQ-7 (observations as artefacts) interacts.
- **D-7 — Observation authority.** 0103-OQ-4 (conflict surfacing) + 0103-OQ-8 (authoritative observations). §11.3 records conflicts without resolution; surfacing and authority are two halves of one question.
- **D-8 — Capability vocabulary.** 0102-OQ-3 (governance operation) + 0102-OQ-4 (namespaces/naming convention). Vocabulary governance mechanics; estate fragmentation (NQ-3 C-3) makes this load-bearing for ECOS-E.
- **D-9 — Candidate lifecycle materialisation.** 0104-OQ-1 + SU OQ-1/2/3 + NQ-14 (persistence posture). Registry-artefact vs runtime-type vs API vs persistence are facets of one materialisation decision.
- **Explicitly NOT duplicates:** 0104-OQ-6 (ties within a resolved policy) vs 0104-OQ-7 (precedence across policy layers) — the ADR itself records the distinction (L1433); kept separate.

---

# 9. Remaining Architectural Questions

**Observed:** Questions genuinely still open **at the architectural level** after full-programme resolution analysis:

1. **0106-OQ-6 (query evaluation × distributed operation).** The only ADR-body question that is architectural in both halves: composition of query/traversal/aggregation semantics with federated registries touches ADR-0103 federation and ADR-0104 candidate-set topology. Not answerable by runtime choice alone. (Inferred: candidate for a future authority disposition or the Open Questions Review's successor planning.)
2. **0104-OQ-2 (outcome taxonomy).** Architectural taxonomy with two received inputs (ADR-0101 §13.3; ADR-0102 §12 leaning). Deliberately open; ratification records confirm it is an authority determination, not implementation detail.
3. **0102-OQ-8 (Capability versioning × ADR-0006 compatibility).** An unrecorded interaction between two ratified models (capability version leaning vs ADR-0006 compatibility ownership). Architectural because it concerns model composition, not implementation.
4. **Registry-category family D-1 (architectural half).** Whether concepts gain Registry Object status is an architecture decision (registry category model), even though the mechanics are successor work.

**Inferred:** These four are correctly recorded as open; none invalidates ratified architecture — each is a *composition or adoption* decision over ratified concepts, exactly the class of decision the programme routed to authority rather than to ADR drafting.

**All other surviving open questions** are policy/governance (§5), runtime/implementation (§6), or duplicates of the above (§8).

---

# 10. Programme Completion Assessment

**Determination: COMPLETE ARCHITECTURAL COVERAGE. No unresolved architectural gaps.**

**Observed evidence:**

1. **Every commissioned architectural dimension is owned by a ratified ADR:** Identity (0101 §5–§13; NR-6), Capability (0102 NR-1…NR-8), Resource (0103 NR-1…NR-8, §11 topology), Resolution (0104 §7–§12; FB-3 disposition ratified AP-R6), Trust (0105 §6–§11A; foundation-vs-policy FA-1…FA-6), Language (0106 §4–§14; Meaning ≠ Expression ratified as governing boundary — AD-ADR-0106-RATIFICATION-01 §3).
2. **All cross-ADR handoffs were accepted and closed:** 0101→0104 (fabrication/outcomes), 0102→0104 (matching output, outcomes, scheduling BC-2), 0103→0104 (filtering output, candidate semantics) and 0103→0105 (transport integrity, trust-boundary exposure, provenance relationship), 0104→0105 (trust/admission/governance participation, FB-3 implications), 0104/0105→0106 (collection/query surfaces), 0102/0103→0106 (grammar/exposure routing). Each acceptance is recorded in the receiving ADR's body and in a ratified authority act (AD-ADR-0104-RATIFICATION-01 §4–§7; AD-ADR-0105-RATIFICATION-01 §4; AD-ADR-0106-RATIFICATION-01 §5).
3. **Every open question is a recorded decision, not an omission:** all 42 ADR-body OQs carry explicit `Deferred` markers; ADR-0105 §21A and ADR-0106 §22/§22A provide dedicated recorded-not-adopted mechanisms; ratification checklists verified "Open Questions coherent" for each ADR (e.g., ADR-0104 checklist L92: "OQ-1…OQ-7 present, all Deferred, non-overlapping").
4. **The question classes that remain open were structurally excluded from the foundation:** policy (ADR-0105 FA-2/FA-4/FA-6: trust decisions, governance policies, organisation-specific integrity rules NOT established), syntax (ADR-0106 §6A: no Chord syntax adopted or ratified), and runtime materialisation (SU OQ-1/2/3 routed to runtime estate concerns). The architecture layer is complete *because* these are open, not despite it.
5. **Authority completion determination (Observed):** AD-ADR-0106-RATIFICATION-01 §10: "the planned Plugin Architecture Programme baseline is complete… No successor ADR is required."

**Inferred:** The residual open-question population (34 ADR-body + forward-concern register + implementation items) is the expected, healthy output of a foundation programme: governance decisions awaiting authority, representation standards awaiting standardisation, and estate gaps awaiting ECOS-E. None of them, if answered adversely, would require re-opening the ownership model of ADR-0101–0106.

---

# 11. Recommended Disposition

For every surviving open question (Recommended; no ADRs modified by this review):

| Disposition | Items | Rationale |
|---|---|---|
| **CLOSE** | 0101-OQ-5, 0103-OQ-5, 0103-OQ-6 (ownership half), 0104-OQ-5, Topic 6 SU OQ-4 (as independent item), NQ-8, NQ-9, NQ-10, NQ-15 | Resolved by later ADRs/authority acts (§3) or never were open questions (housekeeping/style options). This document is the authoritative close record. |
| **RECORD (this document as single register)** | All 34 surviving ADR-body OQs; ADR-0105 §21A items; ADR-0106 §22A SU OQ-5; §2.7 non-OQ items | Consolidated inventory with origin/resolution evidence; successor planning consumes this register rather than re-scanning six ADR chains. |
| **GOVERNANCE** | D-1 registry categories; D-2 admission policy; D-3 trust model; D-4 trust-vs-execution-state; 0105-OQ-2/4; 0102-OQ-3/6/7/8; 0103-OQ-2/3/7/8; 0104-OQ-2/4; 0105-OQ-5/6/7; 0106-OQ-7; NQ-13; ADR-0105 §21A policy/exception/approval clusters | Require authority determinations or governance frameworks; correctly outside foundation scope. |
| **IMPLEMENTATION (ECOS-E)** | NQ-1 (FB-3 remediation), NQ-2 (ADR-0068 disposition), NQ-3/NQ-11 (estate capability conflicts), NQ-4 (identity migration), NQ-5 (query asymmetry), NQ-6 (trust vocabulary alignment), NQ-12 (provenance links), NQ-14 (persistence mechanism), 0104-OQ-6 (tie-break mechanism), 0104-OQ-7 (precedence freeze — blocking obligation for deterministic progression), 0102-OQ-5 (matching algorithm) | Discharge points recorded in ratified ADRs; no authority act needed to begin. |
| **RUNTIME / CONFIGURATION** | NQ-7 (default ordering policy); Topic 6 SU OQ-1/2/3 (runtime type, API, persistence design) | Deployment/runtime decisions; ADR-0106 §8.4 and §22A explicitly reserve them. |
| **FUTURE REVIEW** | 0106-OQ-1…OQ-5 (language authority dispositions under runtime-first §6A); 0106-OQ-6 (distributed composition — architectural, candidate for dedicated authority disposition); 0101-OQ-1/2/3/4 (identity/manifest authority decisions); D-clusters as they mature | Each requires its own future authority disposition; none blocks ECOS-E start except 0104-OQ-7's freeze obligation before deterministic registry-candidate progression ships. |

**Sequencing note (Inferred):** Two items are *blocking obligations* rather than passive deferrals: 0104-OQ-7 (policy precedence must be resolved and frozen before registry-candidate progression is deterministic — ADR-0104 §11.4) and NQ-1 (FB-3 remediation must land before resolution failure semantics are honest in the estate). Both belong on the critical path of ECOS-E implementation, not in a deferred backlog.

---

# Discipline Record

- No ADRs created, modified, or ratified by this review.
- No authority acts created; dispositions in §11 are recommendations only.
- Review performed against: docs/adr/ADR-0101…0106 (ratified, HEAD `f8dbed5`), all twelve DRAFTING/RATIFICATION lifecycle directories, and the six review chains' remaining-concerns records.
- All findings labelled Observed / Inferred / Recommended per the ADR-0101–0106 evidence standard.