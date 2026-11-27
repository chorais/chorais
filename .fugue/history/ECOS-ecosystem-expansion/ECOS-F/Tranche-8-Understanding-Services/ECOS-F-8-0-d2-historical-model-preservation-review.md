# ECOS-F:8:0 — D-2 Historical Model Preservation Review

> Work unit: **ECOS-F:8:0** · Commission: **AUTHORITY-ECOS-F-8-0-COMMISSION-01**
> · Date: 2026-11-27. Commission question **Q2** answered: what portions of
> the original Shared Understanding design remain valid unchanged?
>
> **ANALYSIS RECORD — CLASSIFICATION ONLY.** Every classification below is
> evidence-located. Nothing is redesigned, amended or implemented. Where a
> classification would alter certified behaviour it is recorded as a routed
> concern instead (see §5).

---

## 1. Standing of the historical estate (consumption rules applied)

1. **ACA-09 is binding authority** and the primary design input
   (`ECOS-F/ECOS-F-ACA-09-...-determination.md`; ratified).
2. The shared-understanding documents are **"Discovery Draft"**,
   non-ratified (e.g. understanding-model.md L1–7 Status block). They are
   consumed as historical design evidence, never as doctrine; where body
   text conflicts with ACA-09, Addendum C prevails-over-body annotations,
   or the certified corpus, the ACA-09/annotation/corpus position wins
   and the superseded-in-place status is recorded in §3.
3. The certified corpus (ADR-0151..0159, D-CON-1/2/3) is normative and
   frozen (GC-1/GC-2); the historical model adapts to it, never the
   reverse.
4. Classifications use the commission's scale: UNCHANGED · MINOR
   ADAPTATION · MAJOR ADAPTATION · SUPERSEDED.

## 2. Classification legend

| Classification | Meaning |
|---|---|
| UNCHANGED | Consumable as-is within ECOS-F:8; certified architecture introduces no contact |
| MINOR ADAPTATION | Concept preserved; mechanics/rendering re-scoped onto certified surfaces without semantic change |
| MAJOR ADAPTATION | Concept's semantics materially reshaped by certified doctrine; adaptation is required and substantive |
| SUPERSEDED | Superseded by a later authority act or certified doctrine; no ECOS-F:8 consumption |

## 3. Concept classification table

Base paths: `shared-understanding/` = `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/`;
ACA-09 = `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-ACA-09-...-determination.md`;
EXEC = the ACA-09 execution record (same directory, `...-execution-record.md`);
IA-05 = `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-05-understanding-and-evaluation-contract.md`.

| # | Concept (source, locator) | Classification | Evidence & disposition |
|---|---|---|---|
| 1 | Understanding output model: Event → Results/Candidates/Signals (ACA-09 D-1 L116–158) | **UNCHANGED** | Binding ACA-09 doctrine; the D-1 class anchor (D-1 §2). No contact with ADR-0151..0159 |
| 2 | Zero-to-many Engrams; Event does not guarantee an Engram (ACA-09 D-2 L219–234, L240–260) | **UNCHANGED** | Binding; ADR-0123 retains authority for Determinism/Provenance/Attribution/Event Identity/Event Lineage/Conflict Behaviour (ACA-09 L264–290) |
| 3 | Engram Construction as a separate, distinct stage (ACA-09 D-1 chain L116–144; IA-05 §13 L701–739, §13.4 L966; §14 L743–759) | **UNCHANGED** | "Engram construction is distinct from Understanding synthesis"; "An Understanding Result is not an Engram". Consumed unchanged by D-6 |
| 4 | Understanding is a governable reasoning process; does not create Knowledge, creates Interpretation/Significance/Explanation/Prioritisation (understanding-model.md §3 L100–119) | **UNCHANGED** | Consistent with Schema ≠ Governance and the Boundary Clause; the created content is exactly what the D-1 class records |
| 5 | "Understanding may propose. Owning systems decide." (understanding-model.md L986–988) | **UNCHANGED** | ECOS-F doctrine Engines Propose / Governance Decides binds the same edge; restated as binding charter doctrine (charter D-1..D-7 estate) |
| 6 | Candidate promotion by the responsible subsystem, never automatic (understanding-model.md L964–985) | **MINOR ADAPTATION** | Principle preserved; "responsible subsystem" acceptance mechanics map onto the certified admission pipeline via ECOS-CON-ADM-01 §3/§5 — promotion becomes admission-governed persistence; no semantic change |
| 7 | Understanding Event is an execution artefact, not a Registry Artefact (understanding-model.md L1020) | **UNCHANGED** | Confirms the D-1 exclusion (Event ≠ the artefact class); consistent with ADR-0151 record-model scope |
| 8 | Four Understanding Registry Artefact classes — Perspective, Lens, Reasoning Goal, Understanding Strategy (understanding-model.md L1024–1043, L1045–1069) | **MINOR ADAPTATION** | Class concept and inheritance of the standard Registry model preserved; identity/addressability rendering re-scoped to ADR-0151/0152 (see #9); schemas are work-unit concerns (DI-C) |
| 9 | Flat `Id/Name/Version` candidate structures (understanding-model.md L1086–1101 Reasoning Goal, L1127–1143 Understanding Strategy) | **MAJOR ADAPTATION** | Identity is identity-constituting: ADR-0151 D-1 fixes `{namespace, name, version}`, canonical `namespace/name@version` (docs/adr/ADR-0151 D-1 L220–249); version change = new identity, never rewritten (D-3). The flat historical encoding has no certified equivalent and cannot be consumed unchanged |
| 10 | Understanding Providers are NOT Registry Artefacts; execution capabilities analogous to AI/Memory/Plugin Providers (understanding-model.md L1148–1163; F:6.5 L1196–1200) | **UNCHANGED** | Compatible with certified provider doctrine; provider onboarding excluded (EX-5/GC-11/BC-5) so no provider-class work arises in F:8 |
| 11 | Understanding Governance scope — governance may influence allowed perspectives/lenses/providers/goals/strategies (understanding-model.md §11 L649–673) | **MINOR ADAPTATION** | Principle preserved; governance mechanics realised through certified admission/discovery surfaces (ECOS-CON-ADM-01/DIS-01); no new governance capability |
| 12 | Governance purpose: consistency, replayability, auditability, safety, trust (understanding-model.md L677–693) | **UNCHANGED** | Goals map directly onto M6-1..M6-10; no conflict with ADR-0157 |
| 13 | Determinism profiles menu — Strict/Deterministic/Stable/Probabilistic/Exploratory (understanding-model.md §12 L697–717) | **MAJOR ADAPTATION** | For ECOS-F:8 the single class is **deterministic only** (DI-C; M6-2; BC-7 D-CON-1 stage discipline). Probabilistic/exploratory profiles are outside F:8 scope and would require separate authority consideration; the menu is not consumable unchanged for the class |
| 14 | Determinism is a property of the Understanding Event, not the resulting Engram (understanding-model.md L721–723) | **UNCHANGED** | Preserved; the artefact inherits determinism from its producing Event (D-1 §2.2); consistent with RESTART-BASELINE-01 §7 determinism guarantee (POST-7-RESTART/RESTART-BASELINE-01.md L120–121) |
| 15 | Understanding Replay: replay reconstructs a prior Event from pinned inputs — knowledge state, perspective, lens chain, reasoning goal, strategy, provider/version/model version, context (understanding-model.md §13 L727–757) | **MINOR ADAPTATION** | Replay obligation preserved (M6-10; IS-6); input pinning adapted to certified carriage (PR-1..PR-6 provenance, canonical digests) per D-7; no semantic change to the replay principle |
| 16 | Replay outcome taxonomy — Same/New/Replacement/Branched/Updated Engram (understanding-model.md L763–775); "Replay is an Understanding concern rather than an Engram concern" (L781–783) | **MINOR ADAPTATION** | Replay-of-understanding preserved for F:8; the Engram-outcome vocabulary belongs to Engram Construction ownership (ACA-09 D-2; IA-05 §13) and is out of F:8 class scope; no behaviour authored here |
| 17 | Partial lineage valid; lineage preserved where practical (understanding-model.md §14 L787–834) | **MAJOR ADAPTATION** | Preserving lineage is preserved as the goal; "partial lineage is valid" cannot be consumed where the ADR-0157 D-5 carriage floor (TR-5/CL-9) applies: an unanswerable required provenance element fails closed (FF-9), and ADR-0151 D-4 mandates loud typed failure at use with no proactive reference repair. Partial lineage may be recorded; it never lowers the carriage floor |
| 18 | Engrams reference-not-copy; not an independent source of truth; traceability preserved (engram-model.md L189–233) | **UNCHANGED** | Directly compatible with ADR-0152 (reference layers) and the B-12 Engram construction boundary invariant (ECOS-F:5 Layer-2 Invariant Engine — non-mutation of canonical knowledge); consumed unchanged by D-6 |
| 19 | Engram trust metadata — independent trust characteristics: Confidence, Authority, Fact Status, Acceptance State, Approval State (engram-model.md §15 L749–775) | **MAJOR ADAPTATION** | Highest-priority conflict. ADR-0157: trust is evaluated at use (Layer B), outputs conditions-not-records, never stored/propagated; trust verdicts MUST NOT travel as provenance (D-5/D-6). ECOS-CON-TRUST-01 §5: Layer-B consumption only. Stored trust metadata on the artefact (or any Engram) is superseded; provenance (PR-1..PR-6) travels instead |
| 20 | Governance owns Trust (governance-model.md L70–74) | **UNCHANGED** | Realised through the ADR-0157 Layer A/B separation (Layer A admission-side; Layer B INV-2 use-time) per ECOS-CON-TRUST-01 §3 |
| 21 | Challenge thresholds keyed to Confidence/Evidence Volume/Authority Strength/Acceptance Status (governance-model.md §10 L543–563) | **MAJOR ADAPTATION** | The keyed characteristics read as stored trust/authority surfaces; under ADR-0157/0152 they may only be consumed as evaluated-at-use posture and by-reference authority designation. Governance-mechanics concern, not F:8 scope — routed observation in §5 |
| 22 | Assertion provenance/authority/confidence levels — Declared/Inferred/Correlated/Experiential/External; Ratified/Governance/User Owned/External; canonical + perspective confidence (knowledge-foundations.md L143–204) | **MAJOR ADAPTATION** | Provenance is replaced by the PR-1..PR-6 canonical chain (ADR-0157 D-4 L287–316); authority designation is by reference, never granted (ADR-0152 D-C/D-D); any confidence-like field on the F:8 artefact is descriptive characterisation only and must never function as stored trust (routed in D-9) |
| 23 | Materialised Engrams as retrieval optimisation — Understanding Cache/Knowledge Rollup/Prefetched Set (engram-model.md L1313–1325); Engrams discoverable first-class, participate in retrieval (F:5.11 L1329–1331) | **MAJOR ADAPTATION** | Discovery produces candidate sets only — never interpretations/copies/resolutions (ADR-0156 D-1); discovery candidates never materialise through discovery. Discovery-ranking/caching influence via decay (engram-model.md F:5.10 L1184–1198) touches the same edge. Related live item AC-08-2/ADR-C11 routed (§5); no F:8 construction |
| 24 | Dormancy without identity loss; decay affects accessibility/prioritisation/materialisation, not existence (engram-model.md F:5.10 L1218–1220; L1526) | **UNCHANGED** | Compatible with ADR-0151 D-3/D-6 (identity persists; retirement ≠ identity event); consumed as background doctrine for Engram-side lifecycle, not F:8 class scope |
| 25 | Record-class grants via authority determination; schema governance via ADR-0140 (ACA-09 D-3..D-6 L314–444) | **UNCHANGED** | The pattern governs how the F:8 class gains canonical status (D-1 §4; D-9/A4); open instrument-form item routed (§5) |
| 26 | Collections ownership (collection-model.md, KF C-R1 / F8-D3 line) | **SUPERSEDED** | Already superseded in place by recorded reconciliation (per POST-7-RESTART estate, contact F.10); no F:8 action |
| 27 | Terminology-drift items (cross-document naming drift, contact F.11) | **SUPERSEDED** | Reconciled by the ACA-08/ACA-09 controlled pass (ACA-09 D-9 L502–554); no F:8 action |
| 28 | Chord declaration format for understanding artefacts (contact F.12; engram-model F:5-FC8 intentionally undefined) | **UNCHANGED (OPEN)** | Deliberately undefined historically; remains open and out of F:8:0 scope — schema/serialisation are work-unit concerns (DI-C); noted in D-9 |

## 4. Continuity verdict

The historical model's **core is preserved**: #1–#8, #10–#14, #16, #18,
#20, #24, #25 are consumable unchanged or with mechanical re-scoping.
The historical model's **trust, provenance, identity-encoding and
discovery-materialisation surfaces cannot be consumed unchanged**
(#9, #13, #17, #19, #21–#23): each is reshaped by a specific certified
ADR, each adaptation is recorded with its binding locator, and none is
patched around — the certified doctrine prevails in every contact.

## 5. Routed concerns from this review

| # | Concern | Route |
|---|---|---|
| RC-1 | Stored-trust surfaces in the historical estate (#19, #21, #22) — any successor field that functions as trust | Confined by ADR-0157 + ECOS-CON-TRUST-01; classification only; any F:8 field design approaching a trust surface routes under D-CON-1 CR-3 |
| RC-2 | AC-08-2 / ADR-C11 — ACA-09 contains no scoping statement for discovery/visibility; ADR-C11 remains LIVE at Medium (EXEC L301–306) | Authority-owned live item; pre-dates F:8; materialisation/discovery-contact work must not proceed against it without authority disposition (recorded in execution record + D-9) |
| RC-3 | ACA-09 D2-5 instrument-form question — granting instrument is the ACA-09 determination, whereas D2-5 contemplates a ratifying ADR (EXEC L119–129, flagged not resolved) | Authority item; pattern-relevant to the F:8 class grant (D-1 §4); routed, not resolved |
| RC-4 | Determinism-profile menu (#13) — probabilistic/exploratory understanding outside F:8 | Any future non-deterministic understanding class requires separate authority commissioning; noted in D-9/A5 |
| RC-5 | Namespace selection for the Understanding Artefact class (D-1 §4) | Authority decision item per ADR-0152 D-G; listed in D-9/A2 |

*End of D-2.*
