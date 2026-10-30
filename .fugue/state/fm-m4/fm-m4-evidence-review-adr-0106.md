# FM-M4 Evidence Review — ADR-0106 Trail
## Governance Methodology Discovery and Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | Fugue Methodology (FM) |
| Tranche | FM-M4 |
| Document Type | Evidence Review (per-trail) |
| Subject | ADR-0106 Governance Evidence Trail — chronological reconstruction |
| Status | COMPLETE |
| Record Class | Working State (`.fugue/state/fm-m4/`) |
| Stage | Governance Evidence Review |
| Classification | Constitutional |
| Discipline | Behaviours identified only — no standards, no models, no governance ADRs |

---

# 1. Method

- **Chronological reconstruction.** The ADR-0106 evidence trail was read in execution order, from the pre-ADR Topic 6 authority discussion through post-ratification operational effects and programme closure. Identical method to the ADR-0101 through ADR-0105 trails.
- **Behaviour identification only.** Each governance behaviour is recorded as an observation with `path + locator` citation. Behaviours are catalogued (GB-IDs), not evaluated for necessity, and are not generalised into patterns, standards, or models in this document.
- **Hypothesis handling.** The catalogue hypotheses (EH-01…EH-07) are used only as an encounter register. **No hypothesis is asserted as proven.** Population is n=6 trails (complete); generalisation is a later-stage activity requiring authority direction.
- **Cross-trail tracking.** CT-01…CT-07 (entering ADR-0102), CT-08…CT-12 (entering ADR-0103), CT-13…CT-18 (entering ADR-0104), CT-19…CT-26 (entering ADR-0105) record encounters only, without analysis. All twenty-six were carried into this final trail.
- **Read-only.** No evidence artefact was modified. All FM-M4 outputs live in this document.
- **Non-goals honoured.** No governance standard, governance model, review taxonomy, authority model, or governance ADR is defined here.

---

# 2. Chronological Trail Reconstruction

All dates as recorded in the artefacts themselves.

## Phase 0 — Authority Discussion (pre-ADR)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/
          PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/
          CANDIDATE-SETS-AND-QUERY-SURFACES-SHARED-UNDERSTANDING-01.md
Date:     undated in file; prior to ADR-0106 commissioning (2026-10-27)
Note:     first direct read of this artefact in the FM-M4 evidence review series
          (it was cited second-hand in the ADR-0104 trail via D2); 927 lines;
          the artefact self-identifies as "Topic 6"; the ADR-0106 domain is
          genuinely evidence Topic 6 — no numbering drift this cycle
```

Key recorded facts:

- Artefact-role declaration: "Status: Shared Understanding Reached" (L3), "Pre-ADR / Non-ratified / Authority-discussion output" (L16–22). **Behaviour: artefact-role declaration.**
- Evidential-input anticipation: the artefact names its downstream consumers — "Codebase-alignment review / ADR commissioning / Chord impact assessment / ECOS-E planning" (L24–34). **Behaviour: downstream-consumer anticipation in the consensus artefact.**
- **New-concept emergence recorded in the consensus artefact**: "A new architectural concept has emerged: Candidate Set" with a role definition as the bridge between five existing concerns (§2, L54–90). **Behaviour: new-concept introduction recorded before any ADR exists.**
- Separation determinations: Candidate Set ≠ Query (§3.2, L123–145); Candidate Set ≠ Selection (§3.3, L149–173); Matching ≠ Selection (§15 R3). **Behaviour: separation determination.**
- Lifecycle state enumeration for the new concept: Unrealised / Realised Empty / Realised (§4, L177–232). **Behaviour: lifecycle-state enumeration in the consensus artefact.**
- Position-strength labelling: "Current shared understanding" (§5.1 L239; §9.1 L470), "Current leaning" (§6.1 L299; §12.1 L649), "Current position" (§6.3 L335; §9.2 L497), "Current discussion" (§7.1 L349; §10.1 L525; §12.2 L661), "Current preference order" (§11.1 L575). **Behaviour: position-strength labelling.**
- Reserved precision: "No complete runtime contract is adopted" (L329); "No mandatory persistence requirement is adopted" (L341); "No language syntax is adopted" (L567); "No conclusion is adopted" (L621); "No naming decision is frozen" (L689); "No new policy is introduced" (L461). **Behaviour: leaning-with-reserved-precision.**
- Traversal-model pairing with distinct semantics: `All()` unordered, "Ordering not guaranteed" (§7.1, L347–373); `AllInOrder()` deterministic ordering with enumerated ordering sources (§7.2, L377–403); purpose recorded as testing/repeatability/replay stability/regression validation (§7.3). **Behaviour: paired-alternative recording with distinct semantics.**
- Developer-utility guard for language visibility: "A visible Candidate Set must provide practical developer value. It must not merely expose runtime implementation details." (§9.2, L495–501). **Behaviour: language-surface admission guard.**
- **Future-review requirement with classification scheme**: "Zed Review Required" before implementation (§13, L693–699); each capability classified A (Runtime Only) / B (Existing Chord Extension) / C (New Chord Syntax) (§13.1, L703–723). **Behaviour: review requirement with A/B/C classification scheme established pre-ADR.**
- Required-output taxonomy for the future review: "Blast Radius Assessment / Complexity Assessment / Grammar Impact Assessment / Migration Impact Assessment / Implementation Surface Assessment" (§13.2, L727–741). **Behaviour: review-output taxonomy specified in the consensus artefact.**
- Programme-prerequisite declaration: "The Topics 1–6 shared-understanding artefacts should be reviewed before significant ECOS-E implementation work proceeds" (§14.1, L747–753). **Behaviour: programme-prerequisite declaration.**
- Rejection recording: R1–R5 enumerated with dispositions, including "New Chord syntax is assumed necessary — Rejected. Runtime-first analysis remains preferred" (§15, L777–835). **Behaviour: rejection recording.**
- Managed uncertainty: OQ-1…OQ-5 (§16, L839–885), including forward-concern framing (OQ-5 query definitions as first-class Chord entities). **Behaviour: managed uncertainty with open questions.**
- Outcome summary restating all determinations (§17, L887–923). **Behaviour: determination summary.**
- Status "COMPLETE / Ready for: Zed Evidence Review, Blast Radius Assessment & ADR Commissioning" (L925–927). **Behaviour: discussion sequencing.**

## Phase 1 — Commission Acceptance (2026-10-27)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0106-DRAFTING/
          00-COMMISSION-ACCEPTANCE-RECORD.md
Status:   Accepted (L4)
Note:     the only commission-stage artefact filed in this trail directory —
          no separate commission record artefact exists (recorded as a trail
          irregularity, §6.1 below)
```

Key recorded facts:

- Commission acceptance as a standalone gate artefact: "The ADR-0106 Commission is accepted. Drafting may proceed… No draft currently exists. No review activity has commenced. No ratification activity is authorised." (L13–23). **Behaviour: acceptance gate before drafting.**
- **Authority basis citing a predecessor standalone act with commit verification**: "Following AD-ADR-0105-RATIFICATION-01 (enacted)" (L8); "ADR-0105 was ratified through AD-ADR-0105-RATIFICATION-01 and committed as 3d33833. The authority basis cited by the ADR-0106 commission is therefore valid." (L57–69). **Behaviour: predecessor-act authority basis; authority-basis validity verification.**
- Programme-position recording: "Final planned ADR in the Plugin Architecture Programme" (L9, L443–445). **Behaviour: programme-position recording at acceptance.**
- Precondition verification: five ratified predecessors enumerated (L31–51); no ADR-0106 draft present, "No numbering collision exists. No competing ADR-0106 artefacts were identified" (L73–79); "ADR-0106 remains the next scheduled programme artefact. No subsequent ADR has been commissioned." (L83–87). **Behaviour: precondition verification; draft-absence anchor; uniqueness check; programme-sequencing verification.**
- Commission input verification: eleven ratified ADRs enumerated (L93–112); authority discussion artefacts present "for consumption" with named attention areas (L116–135); evidence artefacts D1–D7 "remain available" (L139–153). **Behaviour: commission input verification (enumerated).**
- **Architectural-position differentiation at acceptance**: "ADR-0106 begins under materially different conditions… is therefore not expected to establish new foundational concepts… is expected to establish Expression, Syntax, Grammar, Operators, Collection Semantics, Query Surfaces over concepts already owned elsewhere." (§4, L157–203). **Behaviour: found-vs-express expectation split recorded at acceptance.**
- Confirmed boundary expectations per predecessor: ADR-0101 through ADR-0105, each with a continue-to-own list and a "shall not redefine" clause (§5, L207–314). **Behaviour: per-predecessor boundary confirmation at acceptance.**
- Accepted-handoff recording at acceptance: from ADR-0104 (anticipated-not-ratified posture, L331–345) and from ADR-0105 (successor concerns, L347–363); "considered accepted by commission acceptance" (L319). **Behaviour: handoff acceptance performed at the acceptance gate.**
- Scope clarification with explicit define / not-define lists: "ADR-0106 is expected to define… is not expected to define… These remain owned elsewhere." (§7, L367–409). **Behaviour: scope clarification with dual lists.**
- Open-question routing: "Several open questions from predecessor ADRs terminate at ADR-0106" with an inferred principal-destination role for language-related deferred concerns (§8, L413–437). **Behaviour: open-question destination designation at acceptance.**
- Programme-significance recording: ratification would complete the six-dimension architecture set (L447–461); the programme-level "Plugin Architecture Open Questions Review remains scheduled after ADR-0106 ratification"; "ADR-0106 is not expected to resolve all programme open questions" (L463–478). **Behaviour: programme-level directive captured at acceptance (recurs).**
- Discipline record: "No draft authored. No review performed. No amendments applied. No ratification activity executed. No README changes. No commits created. Commission acceptance only." (§10, L482–496). **Behaviour: discipline record.**
- Next-artefact designation and pipeline restatement: next expected artefact named with path (L504–508); the full lifecycle "following the precedent established by ADR-0101…ADR-0105" (L510–534). **Behaviour: pipeline anticipation with precedent anchoring.**

## Phase 2 — Draft Review (2026-10-28)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0106-DRAFTING/
          ADR-0106-DRAFT-REVIEW.md
Verdict:  PASS WITH AMENDMENTS (L5)
Subject:  docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md
          (live working-tree draft, 1,280 lines)
```

Key recorded facts:

- Preconditions verification table (§0, L14–19): draft exists and is readable with byte/line counts; **draft provenance** — "File is untracked (`??`) at HEAD `3d33833`; no commit history contains it"; live working-tree copy read in full; repository-wide uniqueness search. **Behaviour: preconditions verification; draft-provenance verification (git-untracked method); uniqueness verification.**
- **Evidence-honesty scope note**: "`.fugue/history/…/ADR-0105-DRAFTING/ADR-0105-DRAFT-REVIEW.md` shows a post-commit modification in the working tree. This is outside ADR-0106 review scope, was not examined as review input, and was left untouched." (L21). **Behaviour: out-of-scope modification declared, not examined, not touched (evidence-honesty labelling recurs).**
- Executive summary with strengths and identified gaps; "No architectural redesign is required. The core architecture is sound." (L27–40). **Behaviour: summary verdict with redesign-sufficiency statement.**
- Strengths assessment with per-boundary §-level citations, including "This is the strongest-consistency boundary in the six-ADR series" (§2, L44–68). **Behaviour: strengths assessment with comparative consistency observation.**
- **Estate-surface acknowledgement gap detection** (§3.1, L72–85): six existing query-surface groups tabulated with direct file/line citations (`cli/main.py`, `cli/registry_loader.py`, `distributed/endpoints/registry.py`, `execution/runtime_registry.py`, `execution/hub.py`, `cli/registry_inspector.py`, `distributed/endpoints/rbac.py`); "The draft does not acknowledge any of this"; inferred repetition risk against the ADR-0103 A-13 / ADR-0105 A-1 precedent. **Behaviour: estate-surface inventory as review evidence; silent-divergence detection against the estate (recurs, now with a surface-group table).**
- Estate precedent recording: deterministic-output precedent exists, no `AllInOrder` helper (§3.2, L87–89); the only grammar machinery is the frozen Chord grammar, with the §3A guard and OQ-1 deferral judged "exactly right for this estate" (§3.3, L91–93). **Behaviour: estate-precedent verification with alignment posture.**
- Missing-decision findings keyed to upstream positions (MD-1…MD-6, §4, L97–121): traversal determinism overstated relative to the SU's two-model model (MD-1, "outlaws the unordered fan-out model the authority discussions preserved"); determinism composition and replay safety thinner than the ratified baseline pattern (MD-2, citing ADR-0105 §18B); runtime-first posture and A/B/C classification unrecorded (MD-3, "future query-surface decisions lack their governing authority posture"); ADR-0099 vocabulary unreconciled (MD-4, second-Filtering-reading risk); routed handoffs from ADR-0102/0103 unrecorded (MD-5, "completeness, not contradiction"); SU OQ undispositioned (MD-6, "explicit acknowledgment rather than silent omission", citing the ADR-0105 A-2 precedent). **Behaviour: missing-decision class keyed to upstream authority positions; upstream-determination conflict detection; routed-handoff completeness check.**
- Boundary validation: "No boundary violations found"; nine-boundary table with per-boundary evidence and two "preserved with a gap" entries (§5, L125–141); closing boundary observation (ownership of the surface, not the surfaced concepts — RA-8). **Behaviour: boundary validation across nine baselines with negative finding; gap-class labelling.**
- Addenda assessment with placement governance (§6, L145–161): all three addenda assessed Necessary/Consistent; redundancy judged "protective rather than harmful"; **"do NOT split into a separate artefact, which would decouple the register from the ADR it protects"**; harmonisation clarifications for ownership-list width, ADDENDUM-B resolution timing, and ADDENDUM-C sourcing vagueness. **Behaviour: artefact-placement governance (in-ADR informational appendices preferred over separate artefacts); redundancy recharacterised as protective.**
- Classed amendment commissioning: A-1…A-5 ratification-material, A-6…A-10 clarifications, each with intent and scope-bound statement "No architectural redesign. No scope expansion." (§7, L165–231). **Behaviour: classed amendment set with per-amendment intent.**
- **Programme-completion assessment in a draft review** (§8, L235–248): six-dimension ownership table; "the six-ADR baseline is coherent"; remaining gaps classified as "deliberate deferrals, not omissions"; recommendation that the Open Questions Review inventory the OQ population. **Behaviour: programme-completion assessment performed at draft-review stage (new stage placement).**
- Ratification-readiness assessment: verdict PASS WITH AMENDMENTS; the missing estate section described as "a departure from the established ratification precedent (every ADR from 0103 onward required it)" (§9, L252–266). **Behaviour: cross-trail pattern invocation as review method (recurs).**
- Review-without-mutation footer: "No ADR text was rewritten; no ratification performed." (L285). **Behaviour: review-without-mutation declaration.**

## Phase 3 — Amendment Cycle (2026-10-28)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0106-DRAFTING/
          ADR-0106-AMENDMENT-REVIEW.md
Verdict:  PASS (L21)
Basis:    authority direction "apply A-1 through A-10" (L6)
Delta:    1,280 lines → 1,542 lines (+262)
```

Key recorded facts:

- Amendment basis by authority direction (L6). **Behaviour: authority-directed amendment application.**
- Verification method declaration: "direct grep and line-range reads of the live ADR file (now 1,542 lines, up from 1,280 pre-amendment)" (L27). **Behaviour: verification-method declaration with line-count delta.**
- Amendment accounting: 10/10 Present, "Zero Missing. Zero Partial Applications. Zero Contradictions." (L42); per-amendment location table with §-loci (L29–40). **Behaviour: amendment accounting with loci table.**
- Per-amendment content verification with quoted replacement text (§2.1, L44–92): the former absolute NR-4 "is gone — verified by grep, zero matches" (L56); the ADDENDUM-B "expected to be resolved by ADR-0106" phrasing "fully replaced (verified by grep, zero matches)" (L80). **Behaviour: residual-contradiction grep by recorded search; old-text absence verification.**
- Review-objectives validation keyed to the commission's success criteria (§3, L96–126): seven objectives each validated Observed with §-citations. **Behaviour: commission-objective validation.**
- Structural verification table (§4, L130–140): no duplicate sections; section-numbering validity; cross-reference validity; **byte-level inspection of inserted lines for heading style and U+2011 hyphen convention**; residual-contradiction check; single-occurrence status header check. **Behaviour: structural verification after mutation, including byte-level style fidelity (recurs, deepened).**
- Open-question register invariance: "§22A routes SU OQ-1/2/3 outward and tracks SU OQ-4 against OQ-1 without modifying the OQ set" (L137). **Behaviour: OQ-set invariance under amendment (recurs).**
- Concern triage with non-blocking rationale (§5, L144–156): migration pressure, ordering policy, SU OQ deferrals and canonical grammar all routed to their owning layers; "None of these concerns constitutes a ratification blocker." **Behaviour: concern triage with ownership routing and blocker classification.**
- Boundary confirmation per counterparty after mutation, ten boundaries including ADR-0006 compatibility (§6, L160–173). **Behaviour: baseline re-validation after mutation (recurs).**
- Ratification readiness PASS with act-scope separation: "The ADR remains `Status: Draft`. No ratification has occurred. No README changes were made. No commits were created. These remain reserved for the ratification package and authority act per programme lifecycle." (L183). **Behaviour: act-scope separation; lifecycle next-step declaration.**
- Discipline record: amendments applied per authority direction; no redesign; no scope expansion; "This review is the only artefact produced in this cycle beyond the amended ADR." (§8, L189–194). **Behaviour: discipline record with artefact-count declaration.**

## Phase 4 — Ratification Preparation (2026-10-28)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0106-RATIFICATION/
          ADR-0106-RATIFICATION-CHECKLIST.md
Status:   EXECUTED — ratification enacted 2026-10-28 by
          AD-ADR-0106-RATIFICATION-01 (L5)
```

Key recorded facts:

- Preparation/execution co-recording with enactment citation in the header (L5–7); status-flip expectation recorded in the ADR-state check ("Status changed to Ratified at enactment, per §12", L16). **Behaviour: preparation/execution states co-recorded (recurs).**
- Multi-precedent anchoring: five predecessor checklists cited (L6). **Behaviour: precedent anchoring (accumulating).**
- Review-trail verification at the ratification gate (§2, L22–31): draft review verdict, amendment application result, amendment review verdict, zero-missing/partial/contradictions, and no-unresolved-blockers check, each with artefact citations. **Behaviour: trail-completeness verification at the gate.**
- Architectural posture checks (§3, L35–48): eleven postures individually verified with §/line loci. **Behaviour: posture-level verification checklist (recurs).**
- **Additional validation requirement section** (§9, L137–147): seven checks specific to this ADR's amendment subjects (`AllInOrder()` posture, ordered traversal ≠ replay/reconstruction/frozen membership, query-freezing, ordering-policy model) each verified with quoted text. **Behaviour: amendment-specific additional validation keyed to the amendment subjects (recurs as a family).**
- Full baseline contradiction sweep: ADR-0005 through ADR-0105 tabled individually (§4, L52–72), including the fourteen estate relationships via §19B Consumed/Clarified designations. **Behaviour: contradiction sweep across the estate governance-ADR layer and programme baseline (recurs).**
- Structural, addenda and boundary validation (§5–§7, L76–115): duplicates, numbering, cross-references, header integrity, addenda subordination ("In case of divergence, the ADR body governs", L94), nine-boundary sweep. **Behaviour: structural/addenda/boundary validation at the gate (recurs).**
- **Independent verification sweep (second sweep)** (§8, L118–133): per-amendment table with line references; "Sweep result: 10 Present / 0 Missing / 0 Partially Applied." **Behaviour: independent re-verification sweep (recurs, fifth trail running).**
- Repository checks (§10, L151–158): path verification; uniqueness; **README insertion point identified, not executed**; git state recorded at HEAD `3d33833` with the untracked inventory and **pre-existing user modifications explicitly declared out of scope** ("user-modified post-commit and out of scope"). **Behaviour: pre-work state verification; out-of-scope declarations in git-state recording (evidence honesty).**
- **Programme-completion checks at the ratification gate** (§11, L162–168): no successor ADR required; Open Questions Review identified as next programme activity; architecture stack complete upon ratification. **Behaviour: programme-completion verification at the gate (new).**
- Post-ratification actions enumerated as executed under act §15 (§12, L172–186): eight items including the Filed footer (ADR-F), act filing, README update and single ratification commit. **Behaviour: effects gated on the authority act; effect execution enumerated (recurs).**
- Readiness scale "RATIFICATION PACKAGE READY" with supporting evidence (§13, L190–207); "No ratification activity has been performed by this package preparation." **Behaviour: readiness scale; preparation-without-mutation declaration.**

## Phase 5 — Ratification Act, Record and Effects (2026-10-28)

```text
Artefacts: ADR-0106-RATIFICATION/AD-ADR-0106-RATIFICATION-01.md   ← standalone authority act (recurs)
           ADR-0106-RATIFICATION/ADR-0106-RATIFICATION-RECORD.md
           ADR-0106-RATIFICATION/ADR-0106-RATIFICATION-CHECKLIST.md (executed)
Act:       AD-ADR-0106-RATIFICATION-01 (Status: ENACTED, 2026-10-28)
```

Key recorded facts:

- **Standalone authority-act file recurs** (ACT L1–25): own disposition header block — "Authority Disposition / Status: ENACTED / Disposition ID: AD-ADR-0106-RATIFICATION-01 / Authority: figurativelycthulhu, Technical Lead / Date: 2026-10-28". **Behaviour: authority act as a dedicated, self-identifying artefact (second standalone act).**
- Act §1 Determination enumerates its considered inputs — commission record, acceptance record, Topic 6 SU, draft review, amendment review, ratification record, ratification checklist, programme record, "The ratified architectural baseline" (L29–52). **Behaviour: authority determination with enumerated consideration basis (recurs, now including the programme record).**
- Act §2 Findings: eleven findings in the authority's voice, including composition findings for ADR-0096/0104/0105 and "introduces no new ownership conflicts"; A-1…A-10 verification result restated ("Zero Missing / Zero Partial Applications / Zero Contradictions"); "no ratification blockers remain" (L81–113). **Behaviour: authority findings recording; upstream verification restated under authority voice (recurs).**
- **Binding architectural positions adopted in the act**: the Meaning/Expression boundary (§3, L117–129) plus ordered-traversal ≠ replay / ≠ historical reconstruction / ≠ frozen collection membership and query freezing ≠ result freezing "as binding architectural positions" (L131–155). **Behaviour: separation positions enacted verbatim as authority positions.**
- Act §4 Ratified Ownership: nine owned concepts enumerated in the act (L159–183). **Behaviour: ownership enumerated in the act (recurs).**
- Act §5 Accepted Handoffs: routed concerns from ADR-0102, ADR-0103, ADR-0104 and ADR-0105 accepted in the act (L187–245). **Behaviour: four-predecessor handoff acceptance in the act.**
- Act §6 Explicit Non-Ownership: six per-predecessor subsections with "Ownership remains ADR-010x" clauses (L249–338). **Behaviour: non-ownership enumerated in the act (recurs).**
- **Runtime-first authority position recorded in the act** (§7, L342–369): the A/B/C evaluation order adopted; "ADR-0106 does not adopt Chord syntax / does not ratify grammar extensions / does not ratify operator syntax"; "Future syntax adoption requires separate authority disposition." **Behaviour: deferred-authority reservation recorded in the act (new in act form).**
- Act §8 Traversal and ordering position: both models adopted as legitimate, neither mandated; ordering-source rule anchored to ADR-0100/0101; ordering policies remain runtime/deployment/configuration concerns (L373–441). **Behaviour: paired-alternative adoption with reserved policy authority.**
- Act §9 Determinism composition: recorded-input freezing adopted; ADR-0106 "introduces no alternate replay logic" (L445–486). **Behaviour: composition posture adopted in the act (recurs).**
- **Programme completion determination in the act** (§10, L489–524): "the planned Plugin Architecture Programme baseline is complete"; six-ADR stack enumerated; "No successor ADR is required". **Behaviour: programme-completion determination performed by the authority act (new act responsibility).**
- **Programme-completion routing in the act** (§11, L528–539): "ADR-0106 is the final planned ADR… The next programme activity is: Plugin Architecture Open Questions Review, which is a governance review activity and not a successor ADR." **Behaviour: programme-activity routing in the act; successor-ADR/programme-review distinction enacted.**
- Act §12 Outcome: RATIFIED, adopted as Binding Architecture (L543–559). **Behaviour: outcome declaration with binding-force class.**
- Act §13 Programme Outcome: all six ADRs ratified; "The planned six-ADR Plugin Architecture Programme is complete." (L563–587). **Behaviour: programme-completion declaration in the act.**
- Act §14 Record: "This disposition shall be filed within ADR-0106-RATIFICATION/ and referenced by: ADR-0106-RATIFICATION-RECORD.md, ADR-0106-RATIFICATION-CHECKLIST.md" (L591–605). **Behaviour: act self-directs filing location and cross-referencing by both package artefacts (recurs).**
- Act §15 Authorised Post-Ratification Actions: eight enumerated items including the Filed footer with review outcomes, record/checklist completion, README insertion, and a single ratification commit covering the ADR, DRAFTING/, RATIFICATION/ and README (L609–709). **Behaviour: action authorisation enumerated in the act (recurs).**
- **Programme closure enacted by the act** (§16, L713–724): "The Plugin Architecture ADR Programme is hereby concluded. Future governance, deferred concerns, and unresolved programme-wide questions shall proceed through: Plugin Architecture Open Questions Review and subsequent authority dispositions as required." **Behaviour: programme closure performed as an authority act (new — programme conclusion is now an act responsibility, not a record annotation).**
- Enactment signature block: "ENACTED / figurativelycthulhu Technical Lead / 2026-10-28" (L728–736). **Behaviour: enactment signature (recurs).**
- Ratification record: "This record was prepared as determination text only and has since been ENACTED" (L10–12); §4 carries the prepared determination with "The following determination text is PREPARED ONLY. It is not enacted. An authority act is required." (L240–244). **Behaviour: determination preparation/enactment split (recurs).**
- Record preparation-state identification: "ADR Status At Preparation: Draft (1,542 lines post-amendment; uncommitted working tree)" (L27); enactment metadata recorded (L24–25). **Behaviour: preparation-state snapshot in the authority record.**
- Record inputs: commission record cited **without a filed artefact path** (L42–44; see §6.1); acceptance record with path and verification summary (L46–49); Topic 6 SU with §-level content summary (L51–54); draft review and amendment review verdicts (L56–67); **programme record** (L69–71); evidence tier D1–D7 (L73–81); **five predecessor ratification acts** (L83–91); dual-layer consumed baseline — fourteen estate relationships with Consumed/Clarified dispositions plus the eleven-ADR programme baseline (L93–108). **Behaviour: traceability chain with five-act depth, evidence tier, programme record and dual-layer consumed baseline (recurs, deepened).**
- Record ratification basis mapped by position with §-citations: fourteen subsections (Language Ownership, Meaning ≠ Expression, Query Surfaces, Collection Semantics, Grammar Ownership, Operator Ownership, Traversal Models, Ordering Policy Model, Determinism Composition, Replay Safety, Runtime-First Posture, Vocabulary Reconciliation, Collection View Model, Estate Consumption Guardrail), each citing the amended § and the originating amendment (§3, L112–236). **Behaviour: position-mapped ratification basis (recurs).**
- Record §5–§7: ratified ownership, explicit non-ownership per ADR, and accepted handoffs per predecessor with retained-ownership statements (L266–379). **Behaviour: ownership/handoff/non-ownership tables in the record (recurs).**
- Record §8 programme-completion determination labelled "Recorded findings only; no new architecture judgement" (L383–416). **Behaviour: verdict non-duplication across lifecycle artefacts (recurs).**
- Record §9 successor relationships: "No successor ADR exists or is planned"; the Open Questions Review "is a programme review activity — collecting remaining OQs, future concerns and governance placeholders — not a successor ADR. ADR-0106 correctly records that it blocks this review by design; the review shall not contaminate the foundational ADR set." (L420–434). **Behaviour: programme-review/non-contamination routing recorded in the authority record.**
- Record §10 ratification outcome: ENACTED with eight executed actions check-listed; "With enactment, the Plugin Architecture ADR Programme is concluded (disposition §16)" (L438–459) — **the programme-conclusion disposition itself lives in the act (§16), and the record references it rather than issuing it**. **Behaviour: effect execution enumeration; programme conclusion by act reference (new division of labour).**

---

# 3. Governance Behaviours Catalogue

Behaviours observed in this trail, catalogued for later cross-trail pattern analysis. Each is a **recorded observation, not an evaluated pattern**.

| ID | Behaviour | Phases | Key Citations |
|---|---|---|---|
| GB-0106-01 | Artefact-role declaration | 0 | SU L3, L16–22 |
| GB-0106-02 | Shared understanding formed before decision creation | 0, 2 | SU (whole); DR §9 |
| GB-0106-03 | New-concept emergence recorded in the consensus artefact | 0 | SU §2 L54–90 |
| GB-0106-04 | Separation determination (Candidate Set ≠ Query ≠ Selection; Matching ≠ Selection) | 0 | SU §3.2–3.3, §8.1, §15 R3 |
| GB-0106-05 | Lifecycle-state enumeration in the consensus artefact | 0 | SU §4 L177–232 |
| GB-0106-06 | Position-strength labelling | 0 | SU §5.1, §6.1, §6.3, §7.1, §9.1, §9.2, §10.1, §11.1, §12.1–12.2 |
| GB-0106-07 | Leaning with reserved precision (no contract/persistence/syntax/naming adopted) | 0 | SU L329, L341, L461, L567, L621, L689 |
| GB-0106-08 | Paired-alternative recording with distinct semantics (All() / AllInOrder()) | 0 | SU §7 |
| GB-0106-09 | Future-review requirement with A/B/C classification scheme and review-output taxonomy | 0 | SU §13 L693–741 |
| GB-0106-10 | Programme-prerequisite declaration (Topics 1–6 review before ECOS-E work) | 0 | SU §14 |
| GB-0106-11 | Rejection recording (R1–R5) | 0 | SU §15 |
| GB-0106-12 | Managed uncertainty (OQ-1…OQ-5) | 0 | SU §16 |
| GB-0106-13 | Discussion sequencing ("Ready for: Zed Evidence Review, Blast Radius Assessment & ADR Commissioning") | 0 | SU L925–927 |
| GB-0106-14 | Language-surface admission guard (developer-utility requirement) | 0 | SU §9.2 L495–501 |
| GB-0106-15 | Downstream-consumer anticipation in the consensus artefact | 0 | SU L24–34 |
| GB-0106-16 | Acceptance gate before drafting (no draft; no review; no ratification authorised) | 1 | AC L13–23 |
| GB-0106-17 | Predecessor-act authority basis with commit verification | 1 | AC L8, L57–69 |
| GB-0106-18 | Programme-position recording at acceptance (final planned ADR) | 1 | AC L9, §9 |
| GB-0106-19 | Precondition verification (baseline enumerated; draft absence; uniqueness; programme sequencing) | 1 | AC §2 L31–87 |
| GB-0106-20 | Commission input verification (eleven ADRs; authority artefacts; D1–D7) | 1 | AC §3 |
| GB-0106-21 | Found-vs-express expectation split recorded at acceptance | 1 | AC §4 L157–203 |
| GB-0106-22 | Per-predecessor boundary confirmation at acceptance (five ADRs, shall-not-redefine) | 1 | AC §5 |
| GB-0106-23 | Handoff acceptance performed at the acceptance gate | 1 | AC §6 |
| GB-0106-24 | Scope clarification with dual define / not-define lists | 1 | AC §7 |
| GB-0106-25 | Open-question destination designation at acceptance | 1 | AC §8 |
| GB-0106-26 | Programme-level directive captured at acceptance (OQ review scheduled) | 1 | AC §9 L463–478 |
| GB-0106-27 | Pipeline anticipation with precedent anchoring | 1 | AC §11 L510–534 |
| GB-0106-28 | Discipline record (commission acceptance only) | 1 | AC §10 |
| GB-0106-29 | Draft-absence anchor and next-artefact designation with path | 1 | AC L75–79, L504–508 |
| GB-0106-30 | Preconditions verification with draft provenance (git-untracked method) and uniqueness | 2 | DR §0 L14–19 |
| GB-0106-31 | Evidence-honesty scope note (out-of-scope modification declared, unexamined, untouched) | 2 | DR L21 |
| GB-0106-32 | Classed amendment commissioning (5 ratification-material + 5 clarifications) with per-amendment intent | 2 | DR §7 |
| GB-0106-33 | Strengths assessment with per-boundary §-level citations and comparative consistency observation | 2 | DR §2 |
| GB-0106-34 | Estate-surface inventory as review evidence (six surface groups, file/line citations) | 2 | DR §3.1 |
| GB-0106-35 | Silent-divergence detection against the estate with precedent citation | 2 | DR §3.1 L85 |
| GB-0106-36 | Estate-precedent verification with alignment posture (determinism precedent; frozen-grammar coupling) | 2 | DR §3.2–3.3 |
| GB-0106-37 | Missing-decision findings keyed to upstream authority positions (MD-1…MD-6) | 2 | DR §4 |
| GB-0106-38 | Upstream-determination conflict detection (NR-4 vs SU §7 / ADR-0104 §7.5) | 2 | DR MD-1 |
| GB-0106-39 | Silent-omission detection of SU open questions (explicit-disposition requirement) | 2 | DR MD-6 |
| GB-0106-40 | Routed-handoff completeness check against prior ADR routings | 2 | DR MD-5 |
| GB-0106-41 | Boundary validation across nine baselines with negative finding and gap-class labelling | 2 | DR §5 |
| GB-0106-42 | Artefact-placement governance (in-ADR informational appendices; no separate artefacts) | 2 | DR §6 |
| GB-0106-43 | Redundancy recharacterised as protective (ownership register) | 2 | DR §6.1 L151 |
| GB-0106-44 | Programme-completion assessment at draft-review stage | 2 | DR §8 |
| GB-0106-45 | Cross-trail pattern invocation as review method | 2 | DR L85, L173, L264 |
| GB-0106-46 | Review-without-mutation declaration | 2 | DR L285 |
| GB-0106-47 | Authority-directed amendment application | 3 | AM L6 |
| GB-0106-48 | Verification-method declaration with line-count delta | 3 | AM L27 |
| GB-0106-49 | Amendment accounting with loci table (10/10) | 3 | AM §2 |
| GB-0106-50 | Per-amendment content verification with quoted replacement text | 3 | AM §2.1 |
| GB-0106-51 | Residual-contradiction grep by recorded search (zero matches) | 3 | AM L56, L80 |
| GB-0106-52 | Commission-objective validation (seven objectives) | 3 | AM §3 |
| GB-0106-53 | Structural verification after mutation incl. byte-level style fidelity | 3 | AM §4 |
| GB-0106-54 | Open-question register invariance under amendment | 3 | AM L137 |
| GB-0106-55 | Concern triage with ownership routing and blocker classification | 3 | AM §5 |
| GB-0106-56 | Baseline re-validation after mutation (ten boundaries) | 3 | AM §6 |
| GB-0106-57 | Act-scope separation; lifecycle next-step declaration | 3 | AM L183, L185 |
| GB-0106-58 | Discipline record with artefact-count declaration | 3 | AM §8 |
| GB-0106-59 | Preparation/execution states co-recorded with enactment citation | 4 | RC L5–7, L16 |
| GB-0106-60 | Multi-precedent anchoring (five predecessor checklists) | 4 | RC L6 |
| GB-0106-61 | Trail-completeness verification at the ratification gate | 4 | RC §2 |
| GB-0106-62 | Posture-level verification checklist | 4 | RC §3 |
| GB-0106-63 | Amendment-specific additional validation (§9) | 4 | RC §9 |
| GB-0106-64 | Contradiction sweep across estate governance-ADR layer and programme baseline | 4 | RC §4 |
| GB-0106-65 | Structural/addenda/boundary validation with body-governs subordination | 4 | RC §5–§7 |
| GB-0106-66 | Independent re-verification sweep (second sweep) | 4 | RC §8 |
| GB-0106-67 | Repository checks with README insertion-point identification and git-state recording | 4 | RC §10 |
| GB-0106-68 | Out-of-scope declarations in git-state recording | 4 | RC L158 |
| GB-0106-69 | Programme-completion verification at the ratification gate | 4 | RC §11 |
| GB-0106-70 | Effects gated on the authority act; effect execution enumerated | 4, 5 | RC §12; RR §10 |
| GB-0106-71 | Readiness scale with supporting evidence | 4 | RC §13 |
| GB-0106-72 | Determination preparation/enactment split (record prepares, act enacts) | 5 | RR L10–12, §4; ACT §1 |
| GB-0106-73 | Preparation-state snapshot in the authority record | 5 | RR L27 |
| GB-0106-74 | Traceability chain with five-act depth, programme record, evidence tier, dual-layer consumed baseline | 5 | RR §2 |
| GB-0106-75 | Position-mapped ratification basis (fourteen subsections with §-citations) | 5 | RR §3 |
| GB-0106-76 | Ownership / non-ownership / handoff tables in the record with retained-ownership statements | 5 | RR §5–§7 |
| GB-0106-77 | Verdict non-duplication across lifecycle artefacts | 5 | RR §8 L383–385 |
| GB-0106-78 | Programme-review / non-contamination routing in the authority record | 5 | RR §9 |
| GB-0106-79 | Programme conclusion by act reference (record defers to act §16) | 5 | RR §10 L458–459 |
| GB-0106-80 | Standalone authority act as a self-identifying artefact (recurs) | 5 | ACT L1–25 |
| GB-0106-81 | Authority determination with enumerated consideration basis (incl. programme record) | 5 | ACT §1 |
| GB-0106-82 | Authority findings; upstream verification restated under authority voice | 5 | ACT §2 |
| GB-0106-83 | Separation positions enacted verbatim as binding architectural positions | 5 | ACT §3 |
| GB-0106-84 | Four-predecessor handoff acceptance in the act | 5 | ACT §5 |
| GB-0106-85 | Deferred-authority reservation recorded in the act (future syntax requires separate disposition) | 5 | ACT §7 L342–369 |
| GB-0106-86 | Paired-alternative adoption with reserved policy authority | 5 | ACT §8 |
| GB-0106-87 | Programme-completion determination performed by the authority act | 5 | ACT §10 |
| GB-0106-88 | Programme-activity routing in the act (review activity ≠ successor ADR) | 5 | ACT §11 |
| GB-0106-89 | Programme closure performed as an authority act | 5 | ACT §16 |
| GB-0106-90 | Act self-directs filing location and cross-referencing by both package artefacts | 5 | ACT §14 |
| GB-0106-91 | Action authorisation enumerated in the act (eight items incl. single ratification commit) | 5 | ACT §15 |
| GB-0106-92 | Enactment signature block | 5 | ACT L728–736 |

Legend: SU = Topic 6 Shared Understanding; AC = Commission Acceptance Record; DR = Draft Review; AM = Amendment Review; RC = Ratification Checklist; RR = Ratification Record; ACT = AD-ADR-0106-RATIFICATION-01 (standalone authority act).

---

# 4. Hypothesis Encounter Record

Encounters only — **no hypothesis is asserted as proven**. Population: six trails (complete; this trail sixth).

| Hypothesis | Encounter | Trail Evidence | Encounter Status |
|---|---|---|---|
| EH-01 Evidence Before Authority | Strong | Commission input verification with predecessor-act commit verification (GB-0106-17, GB-0106-20); review chain precedes ratification; act §1 enumerates considered inputs incl. the programme record (GB-0106-81) | SUPPORTED IN TRAIL |
| EH-02 Independent Challenge Improves Governance | Strong | Five ratification-material gaps incl. NR-4 conflict with the SU's own two-model determination (GB-0106-38); six-surface estate-silence finding (GB-0106-34–35); addenda harmonisation and handoff-completeness findings; independent second sweep (GB-0106-66) | SUPPORTED IN TRAIL |
| EH-03 Amendment Packages Are First-Class Artefacts | Strong | Ten amendments classed (5+5), located, grep-verified (GB-0106-49–51); verified twice (AM §2 + RC §8, both clean) | SUPPORTED IN TRAIL |
| EH-04 Ratification Is Distinct From Draft Approval | Strong | Status Draft through amendment PASS (AM L8, L183); prepared-only determination (GB-0106-72); effects gated on act §15 (GB-0106-70); act §12/§16 carry the ratification and closure force | SUPPORTED IN TRAIL |
| EH-05 Open Questions Are Governance Assets | Strong | OQ-1…OQ-7 untouched under amendment (GB-0106-54); SU OQ-1…OQ-5 explicitly dispositioned (A-8) without mutating the register; deferrals classified "deliberate deferrals, not omissions" (DR §8); OQ population routed to the programme review | SUPPORTED IN TRAIL |
| EH-06 Programme Governance Emerges Above ADR Governance | Strong | Five predecessor acts as traceability depth (GB-0106-74); programme-completion determination in record §8, checklist §11 and act §10 (GB-0106-87); programme closure enacted by act §16 (GB-0106-89); next programme activity routed (GB-0106-88) | SUPPORTED IN TRAIL |
| EH-07 State Isolation Is A Governance Concern | Not exercised | The ADR-0106 trail is ECOS-internal; no state-isolation behaviour observed in this trail. Encounter: NONE | NOT ENCOUNTERED |

---

# 5. Cross-Trail Observations (CT register — encounters only, not analysed)

CT-01…CT-07 defined entering ADR-0102; CT-08…CT-12 entering ADR-0103; CT-13…CT-18 entering ADR-0104; CT-19…CT-26 entering ADR-0105. All carried into this final trail. Encounters recorded when observed; **no CT item is evaluated here**.

| CT | Question | Encounter in this trail | Citations |
|---|---|---|---|
| CT-01 | Was the drafting commission gap corrected? | YES — formal Accepted gate with no-draft/no-review/no-ratification posture, precondition and input verification; note the commission record itself is not filed in this trail (irregularity §6.1) | AC L13–23, §2–§3 |
| CT-02 | Were amendment packages treated as first-class artefacts again? | YES — ten amendments classed (5 material + 5 clarification), loci-evidenced, grep-verified | DR §7; AM §2; RC §8 |
| CT-03 | Did amendment verification still occur? | YES — amendment review verification (grep, residual-contradiction sweep, structural table) plus independent ratification-checklist sweep, both clean | AM §2, §4; RC §8 |
| CT-04 | Did any amendment non-application event recur? | NO — 10/10 applied; zero missing, zero partial, zero contradictions | AM L42; RC L133 |
| CT-05 | Did authority acts become more explicit? | OBSERVED — the act now additionally carries the runtime-first authority position with deferred-authority reservation (§7), the programme-completion determination (§10), programme-activity routing (§11), the programme outcome (§13) and the programme closure (§16) — authority expression extends from ADR ratification into programme-level disposition | ACT §7, §10–§13, §16 |
| CT-06 | Did traceability deepen or remain stable? | OBSERVED — deepened: record inputs now include five predecessor acts, the programme record, the evidence tier and a dual-layer consumed baseline; act consideration basis includes the record, checklist and programme record | RR §2; ACT §1 |
| CT-07 | Did any entirely new governance artefact appear? | NO new artefact class — the standalone act recurs (per the evidence inventory, standalone act files exist only for ADR-0105/0106). OBSERVED new act content-class instead: the programme-closure disposition (act §16) has no counterpart in prior acts, which designated the next artefact rather than concluding the programme | Trail artefact inventory; ACT §16; cf. 0105 act §6 |
| CT-08 | Does acceptance-gated drafting recur? | YES — "The ADR-0106 Commission is accepted… No draft currently exists" | AC L13–23 |
| CT-09 | Does draft-provenance verification recur? | YES — draft untracked (`??`) at HEAD `3d33833`; "no commit history contains it"; live working-tree copy read | DR L17–18 |
| CT-10 | Does authority-drift detection recur? | YES — estate-surface silence (six surface groups, §3.1); NR-4-vs-SU conflict (MD-1); addenda/body ownership-list divergence (A-7); handoff incompleteness vs ADR-0102/0103 routings (MD-5); SU OQ silent omission (MD-6). No cross-artefact staleness drift this cycle — the predecessor act is cited as enacted with commit verification (inverse of the 0105 cycle) | DR §3.1, MD-1…MD-6; AC L57–69 |
| CT-11 | Does dual amendment verification recur? | YES — amendment review verification + ratification-checklist sweep, both clean | AM §2/§4; RC §8 |
| CT-12 | Is lifecycle variation increasing or decreasing? | OBSERVED (descriptive only) — the acceptance record again anticipates the full pipeline (AC §11); no separately commissioned final-validation review executed (fifth consecutive trail); the executed lifecycle otherwise runs in full form with the same phase set as 0102–0105 | AC §11; AM §7 |
| CT-13 | Does per-section upstream-consumption mapping recur? | YES — record §3 maps fourteen ratification positions to amended §-loci and originating amendments; draft review verifies handoffs against ratified text by section number (ADR-0104 §7.5 at L505–548) | RR §3; DR §2.3 |
| CT-14 | Do per-successor handoff tables recur? | YES — record §7 per-predecessor handoffs with retained-ownership statements; act §5 per-predecessor handoff acceptance | RR §7; ACT §5 |
| CT-15 | Does anticipated/executed lifecycle divergence recur? | YES — pipeline anticipated at acceptance (AC §11 L510–524); no separately commissioned final-validation review executed (fifth consecutive trail) | AC §11 |
| CT-16 | Does structural verification after mutation recur? | YES — duplicate check, numbering validity, cross-reference resolution, OQ coherence, byte-level hyphen/heading inspection, residual-contradiction grep, status-header single-occurrence check | AM §4; RC §5 |
| CT-17 | Do authority records continue to deepen traceability? | OBSERVED — preparation-state snapshot with line count (RR L27); five-act input depth; act §14 self-directs filing and cross-referencing by both package artefacts; programme conclusion recorded by act reference (RR §10 → act §16) | RR L27, §2, §10; ACT §14 |
| CT-18 | Do any governance controls disappear? | NO — all prior control families present (acceptance gate, provenance verification, classed amendments, dual verification, structural checks, baseline sweeps, discipline records, readiness scale). Two controls continue to specialise rather than disappear: verdict non-duplication (RR §8 "no new architecture judgement"; the record defers programme conclusion to the act) and the persistent absence of a separately commissioned final-validation review (unchanged, not a disappearance) | RR §8, §10; AM §8 |
| CT-19 | Does a standalone authority-act file appear? | YES — recurs (second standalone act): `AD-ADR-0106-RATIFICATION-01.md` filed within `ADR-0106-RATIFICATION/`, self-identifying header (Status: ENACTED, disposition ID, authority, date) | ACT whole; L1–25 |
| CT-20 | If present, what governance responsibilities move from the ratification record into the act? | OBSERVED — same division as 0105 (determination, findings, ownership, handoffs, non-ownership, post-ratification authorisation) and extended: the act now additionally carries the runtime-first authority position with deferred-authority reservation (§7), the programme-completion determination (§10), programme-activity routing (§11), the programme outcome (§13) and the closure (§16). The record retains identification, inputs, ratification basis, the prepared determination, tables, successor relationships and outcome | ACT §1–§16; RR §1–§10 |
| CT-21 | Does authority become materially more explicit when separated into a dedicated artefact? | OBSERVED — the act adopts separation positions verbatim as "binding architectural positions" (§3); restates the amendment verification and blocker status in the authority's voice (§2); carries the enactment signature (L728–736); self-directs filing and cross-referencing (§14) | ACT §2–§3, §14, L728–736 |
| CT-22 | Does separation of Review / Ratification Record / Authority Act increase traceability? | OBSERVED — the three-artefact package cross-references in all directions: checklist executed "under AD-ADR-0106-RATIFICATION-01 §15" (RC L5, §12); record §10 lists the eight executed actions under act §15 and references act §16 for the programme conclusion; act §14 directs its filing "and referenced by: ADR-0106-RATIFICATION-RECORD.md, ADR-0106-RATIFICATION-CHECKLIST.md"; act §1 considers record and checklist. Each artefact's role is separately identifiable | RC L5, §12; RR §10; ACT §1, §14 |
| CT-23 | Are governance behaviours previously embedded now extracted into specialised artefacts? | OBSERVED — programme conclusion is now an authority-act responsibility (act §16), extending the 0105 pattern where the act designated the next artefact (§6); the record explicitly defers ("concluded (disposition §16)", RR L458–459). Programme-completion determination appears in three artefacts at three stages (DR §8, RC §11, ACT §10) with the act carrying the binding form. Whether this constitutes extraction, duplication, or a stage-appropriate division of labour is a later-stage question | ACT §16; RR §10; DR §8; RC §11 |
| CT-24 | Does ownership governance deepen further (trust, provenance, authority, constitutional boundaries)? | OBSERVED — nine owned concepts with per-concept §-basis; six-subsection non-ownership; four-predecessor handoff acceptance; vocabulary-entry rule per ADR-0099 binding rule 3 (§14.4); estate consumption guardrail with six surface groups and no implementation authority granted (§19B/§19C); machinery-consumed vs expression-owned distinction sustained (replay, frozen selection, trust replay all predecessor-owned, §19D) | RR §5–§7; DR §2, §3.1; ACT §4–§6 |
| CT-25 | Does governance begin to reference governance itself as a managed concern? | OBSERVED — the ADR consumes/clarifies fourteen prior ADRs including the governance-domain estate layer (§19B); the blocks relationship points to a programme-level governance review rather than a successor ADR (A-10; RR §9); act §16 routes "Future governance, deferred concerns, and unresolved programme-wide questions" through the Open Questions Review "and subsequent authority dispositions"; the record explicitly guards against review contamination of the foundational ADR set (RR §9) | RR §9; ACT §16; DR A-10, §8 |
| CT-26 | Does the programme exhibit signs of governance portfolio management rather than ADR-local management? | OBSERVED — strongest instance in the series: programme position recorded at acceptance ("final planned ADR"; "no subsequent ADR has been commissioned", AC L83–87); programme-completion determination in the act (§10) and record (§8); programme outcome declared in the act (§13); **programme closure enacted by the act** (§16); next programme activity routed as a governance review, not a successor ADR (§11); a single ratification commit packages the entire trail (act §15 item 7) | AC §2, §9; ACT §10–§13, §15–§16; RR §8–§10 |

---

# 6. Trail-Level Observations (inventory of irregularities, for later pattern analysis)

Recorded without evaluation:

1. **Commission record artefact absent — first instance in the trail series.** The `ADR-0106-DRAFTING/` directory contains only the acceptance record and the two reviews; no `00-COMMISSION-RECORD.md` exists (ADR-0102 through ADR-0105 each carried one). The ratification record cites "ADR-0106 Commission Record" as an input considered **without a filed artefact path** (RR L42–44), while the acceptance record is cited with path (RR L46–49); the acceptance record references "the commission" and its content indirectly (AC L17, §6 L319). Sixth consecutive chat-direction commission; this is the first trail where no commission-record artefact exists anywhere in the trail directory. Recorded as an inventory observation only.
2. **Authority-basis staleness drift does not recur.** The acceptance record cites AD-ADR-0105-RATIFICATION-01 as enacted, with the ratification commit verified (AC L8, L57–69) — the inverse posture of the 0105 commission's stale preparation-state reference.
3. **Explicit zero-drift filename verification does not recur in the acceptance-record form** (the 0105 CR §2.2 filename-exact-match check has no counterpart here). No drift was encountered either: the SU is cited by its exact filename throughout (RR L51–54; DR §2.4), and the Topic numbering is consistent (Topic 6 SU ↔ ADR-0106 domain).
4. **Anticipated/executed lifecycle divergence recurs.** Fifth consecutive trail: the full pipeline is anticipated at acceptance (AC §11) and no separately commissioned final-validation review was executed. (Feeds CT-12/CT-15.)
5. **Evidence-honesty scope notes recur in two artefacts.** The draft review declares the ADR-0105 draft-review working-tree modification "outside ADR-0106 review scope, was not examined as review input, and was left untouched" (DR L21); the checklist declares pre-existing user modifications "user-modified post-commit and out of scope" (RC L158). Out-of-scope declaration is now exercised at two lifecycle stages.
6. **Programme-closure behaviour appears and is distributed across the artefact chain.** Programme completion is assessed at draft-review stage (DR §8), verified at the ratification gate (RC §11), determined as observed findings in the record (RR §8), and enacted by the act (§10, §13, §16). The act's content shape changes at programme end: no next-artefact designation (the 0105 act §6 form); a closure disposition instead. (Feeds CT-26.)
7. **Amendment volume.** +262 lines on a 1,280-line draft (AM L27); ten amendments (5 material + 5 clarifications) — the smallest amendment set in the series (15/12/13/15/13/10 across 0101–0106). Size observation only.
8. **Cross-trail pattern invocation as review method recurs.** The draft review cites the ADR-0103 A-13 / ADR-0105 A-1 precedent for the estate section ("every ADR from 0103 onward required it", DR L264) and the ADR-0105 A-2 precedent for SU-OQ disposition (DR MD-6). The review method now routinely reaches across the whole ADR series.
9. **Artefact-placement governance appears.** The draft review issues a do-not-extract recommendation for the addenda ("do NOT split into a separate artefact, which would decouple the register from the ADR it protects", DR §6.1) and recharacterises body-redundancy as protective (DR L151). A review is now adjudicating where governance content lives, not only whether it is correct.

---

# 7. Boundary Compliance

- No governance standard defined. No governance model defined. No review taxonomy defined. No authority model defined. No governance ADR proposed.
- Hypotheses remain unproven; encounter statuses are trail-local.
- CT register records encounters only; no CT item is analysed. CT-19…CT-26 record encounters of the standalone-act pattern and its programme-end evolution without evaluating whether the separation is beneficial.
- No evidence artefact was modified; all citations are read-only references.
- ECOS records, `docs/adr/` and all ECOS history untouched; FM-M4 state confined to `.fugue/state/fm-m4/` per the standing override.
- Behaviours catalogued only (Section 3); evaluation of necessity, essentiality, and standardisation candidacy belongs to later FM-M4 stages per the Evidence → Analysis → Model → Recommendation discipline.

```text
FM-M4
STATE = OPEN

Stage:
Governance Evidence Review — ADR-0106 trail COMPLETE

Trails Reviewed: 6 of 6 (ADR-0101, ADR-0102, ADR-0103, ADR-0104, ADR-0105, ADR-0106)

Next:
Cross-trail analysis stage — all six evidence trails reconstructed.
Awaiting authority direction before any lifecycle, taxonomy, authority,
or standards conclusion is drawn (Programme Record §8, deliverables D3–D10).
```

---

End of Evidence Review