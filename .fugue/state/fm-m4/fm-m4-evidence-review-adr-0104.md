# FM-M4 Evidence Review — ADR-0104 Trail
## Governance Methodology Discovery and Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | Fugue Methodology (FM) |
| Tranche | FM-M4 |
| Document Type | Evidence Review (per-trail) |
| Subject | ADR-0104 Governance Evidence Trail — chronological reconstruction |
| Status | COMPLETE |
| Record Class | Working State (`.fugue/state/fm-m4/`) |
| Stage | Governance Evidence Review |
| Classification | Constitutional |
| Discipline | Behaviours identified only — no standards, no models, no governance ADRs |

---

# 1. Method

- **Chronological reconstruction.** The ADR-0104 evidence trail was read in execution order, from the pre-ADR Topic 5 authority discussion through post-ratification operational effects. Identical method to the ADR-0101, ADR-0102 and ADR-0103 trails.
- **Behaviour identification only.** Each governance behaviour is recorded as an observation with `path + locator` citation. Behaviours are catalogued (GB-IDs), not evaluated for necessity, and are not generalised into patterns, standards, or models in this document.
- **Hypothesis handling.** The catalogue hypotheses (EH-01…EH-07) are used only as an encounter register. **No hypothesis is asserted as proven.** Population is n=4 trails; generalisation is a later-stage activity.
- **Cross-trail tracking.** CT-01…CT-07 (defined entering ADR-0102), CT-08…CT-12 (entering ADR-0103) and CT-13…CT-18 (entering ADR-0104) record encounters only, without analysis.
- **Read-only.** No evidence artefact was modified. All FM-M4 outputs live in this document.
- **Non-goals honoured.** No governance standard, governance model, review taxonomy, authority model, or governance ADR is defined here.

---

# 2. Chronological Trail Reconstruction

All dates as recorded in the artefacts themselves.

## Phase 0 — Authority Discussion (pre-ADR)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/
          PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/
          RESOLUTION-SELECTION-AND-RUNTIME-ADMISSION-SHARED-UNDERSTANDING-01.md
Date:     undated in file; prior to ADR-0104 commissioning (2026-10-27)
Note:     the artefact self-identifies as "Topic 5" although it is the input
          to the programme's fourth ADR — the numbering relationship is
          recorded as drift in the commission record (CR §2.3)
```

Key recorded facts:

- Artefact-role declaration: "Status: Shared Understanding Reached" (L3), "Pre-ADR / Non-ratified / Authority-discussion output" (L16–22). **Behaviour: artefact-role declaration.**
- Scope self-limitation with explicit deferral routing: "intentionally does not define Candidate Sets / Query Language / Chord Grammar Extensions… These concerns are addressed by Topic 6" (L56–66). **Behaviour: scoped discussion with deferral routing to a numbered successor topic.**
- Core determination as a stage pipeline: Discovery → Matching → Candidate Set → Selection → Resolution → Runtime Admission → Scheduling → Execution (§2, L74–104), with "These are distinct architectural concerns. They should not be collapsed into a single operation." (L106–108); separation principle restated as four ≠ relations (§3.2, L172–188); canonical flow with "No implementation model is mandated" (§3.1, L118–164). **Behaviour: separation determination.**
- Rejected positions R1–R5 enumerated with dispositions (§16, L876–934). **Behaviour: rejection recording.**
- Managed uncertainty: deferred concerns DQ-1…DQ-8 (§15, L824–874); open questions OQ-1…OQ-6 (§17, L938–972). **Behaviour: managed uncertainty with deferral.**
- Leaning labelling: positions labelled "Current shared understanding" (§6.1 L320; §7.1 L382; §9.4 L549), "Current leaning" (§6.2 L338; §11.3 L665; §13.2 L775), "Current direction" (§3.1 L116; §10.2 L579; §11.1 L637) rather than decisions. **Behaviour: position-strength labelling inside the consensus artefact.**
- Leaning with reserved precision: policy hierarchy recorded as leaning with "Exact precedence remains subject to future review" (§6.2 L350). **Behaviour: leaning-with-reserved-precision (a leaning is recorded without converting it into a decided model).**
- Future-governance surface reservation: OQ-6 "Interaction between future GOV architecture and runtime admission" (L970–972). **Behaviour: future-governance reservation recorded in the consensus artefact.**
- Status "COMPLETE / Ready for: Topic 6 Review, Zed Evidence Review, Blast Radius Assessment & ADR Commissioning" (L1015–1017). **Behaviour: discussion sequencing.**

## Phase 1 — Commission Receipt and Acceptance (2026-10-27)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0104-DRAFTING/
          00-COMMISSION-RECORD.md
```

Key recorded facts:

- Commission receipt records **three** predecessor ratification acts as authority basis (L6); identifier-gap recording recurs: "no new AD- disposition ID minted for this commission — gap recorded per established handling" (L5). **Behaviour: commission recording with predecessor-act basis (now three acts); identifier-gap recording.**
- **Acceptance gate recurs**: "Per commission §13: drafting is gated… This record provides that confirmation and acceptance. No ADR-0104 draft has been produced by the executor." (L15). **Behaviour: acceptance gate before drafting.**
- Input verification table (§2.1, L21–32): **ten** ratified ADRs (ADR-0006, ADR-0095–ADR-0103, each with status and Filed-footer verification recorded for 0101–0103), all ✓. **Behaviour: commission input verification (enumerated, tabled) — baseline list grew again.**
- **Filename drift recorded with resolution rule** (§2.2, L45): both named SU inputs differ from on-disk filenames; per commission §2 ("Use exact filenames where they exist") the on-disk artefacts govern. **Behaviour: input-drift recording with an explicit resolution rule (new drift class this trail).**
- **Topic-numbering drift recorded with causal inference and resolution rule** (§2.3, L51): commission §2 listed "D2 Topic 4 Review", but Topic 4 = Provenance/Trust (the ADR-0105 domain); the ADR-0104 domain maps to D2 Topics 5 and 6. Drift attributed (Inferred) to the commission label following the programme ordinal, which coincided with evidence-topic numbering through ADR-0103 and diverges here. Resolution rule: consume D2 Topics 5+6 and the two on-disk SUs; D2 Topic 4 material remains routed to ADR-0105. **Behaviour: cross-reference drift recording with cause inference and explicit consumption rule (new drift class).**
- **Named-but-absent inputs located** (§2.4, L53–59): FB-3 Topic Discussions → carried through the ratified ADR-0101 artefacts (enumerated chain: draft review, amendment review, final-validation review, ratification record, D1 headline row); Failure Behaviour Discussions → Topic 5 SU §12 + `AUTHORITY-DISCUSSION-SUPPORT.md`; Admission Discussions → Topic 5 SU. Each absent input given an exact consumption location. **Behaviour: absent-input location mapping with consume-at declarations (new behaviour class).**
- Consistency checks (§3): scope boundaries mapped exactly to ratified ownership; **pre-anchored boundary consumption point-for-point across three predecessor acts** — ADR-0101 ratification-record boundaries plus §13.3/§13.4 standing constraints (L67–68); ADR-0102 `Blocks:`, §11.4, A-5 deferral (L69); ADR-0103 `Blocks:`, A-9, A-12 (L70). **Behaviour: pre-drafting consistency verification; verification against predecessors' pre-anchored boundary claims — now three-deep.**
- Consumed decisions CD-1…CD-5 verified against the ratified baseline (L72–78); problem statement aligned to D1 T5/T6 evidence rows (L80); initial positions and anticipated rejections AP-1…AP-9 / AR-1…AR-8 checked for consistency (L82). **Behaviour: decision-to-baseline verification; evidence-row alignment; position-consistency verification.**
- **Prospective review-objective recording at acceptance**: the scheduling scope nuance (routed to ADR-0104 by the ratified acts but absent from commission §4's SHALL-define list) is recorded "for draft review": "Not a blocker at acceptance; recorded so the draft review verifies how scheduling is dispositioned (owned, deferred, or clarified) without silent divergence." (L84). **Behaviour: forward-routed verification instruction from acceptance into review (new behaviour).**
- Formal acceptance block (§4, L86–104): "Status: ACCEPTED… Filename drift and topic-numbering drift recorded with exact on-disk locations and resolution rules." **Behaviour: formal acceptance artefact with drift-resolution summary.**
- Drafting posture (§5): executor did not draft; draft verified absent at acceptance (`find_path` and `docs/adr/` listing, L110); numbering validated; anticipated pipeline again includes a **Final validation** step (L112–126); eleven binding constraints carried into the drafting phase (L128–140). **Behaviour: drafting-provenance separation; draft-absence provenance anchor; pipeline anticipation; constraint carry-forward.**

## Phase 2 — Draft Review (2026-10-27)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0104-DRAFTING/
          ADR-0104-DRAFT-REVIEW.md
Verdict:  PASS WITH AMENDMENTS (L9)
Subject:  943-line draft, Status: Draft
```

Key recorded facts:

- Preconditions verified before review as a **tabled** checklist P-1…P-4 (L15–24): draft exists; **draft provenance** — `git status` untracked (`??`), "supplied by the authority. The executor authored only `ADR-0104-DRAFTING/00-COMMISSION-RECORD.md`" (P-2, L20); live draft at commission-specified path; repo-unique (P-4, L22). **Behaviour: preconditions verification (tabulated this trail); draft provenance verification; uniqueness validation.**
- Baseline state recorded with commit hashes: ADR-0101 `781d0f40`, ADR-0102 `8723c479`, ADR-0103 HEAD `d9daea88` (L28). **Behaviour: environmental-state observation recorded in review preconditions.**
- **Evidence-honesty note** (L32–36): Topic 5 positions cited from a direct full read; Topic 6 positions cited as recorded in D2 (which quotes the SU directly); two code locators re-verified at full path this session. **Behaviour: evidence-provenance labelling distinguishing direct reads from secondary citations (new); locator re-verification at full path.**
- **Label-vs-substance citation discipline**: "AF-6" and "M-S9" are documentation labels — "M-S9" appears nowhere in the ECOS-D files and "AF-6" nowhere in code; substance cited instead (EC-11 L95; Annex B L222). **Behaviour: refusal to cite unverifiable labels; substance-level citation (new).**
- Review-as-challenge with strengths and ratification-material gaps: S-1…S-11 strengths (L63–78) and **five ratification-material gaps** (L48–53) — no baseline-relationship section (precedent: ADR-0102 §14A, ADR-0103 §13A); no FB-3 disposition or ADR-0101 §13 carriage; no candidate-set lifecycle / frozen-at-selection / persistence posture; "determinism begins at Selection" never stated; scheduling ownership latent inconsistency vs the ratified baseline. **Behaviour: review-as-challenge with severity classes; precedent anchoring inside findings.**
- **Latent-inconsistency detection against the ratified baseline**: MD-4 — the draft defers scheduling with ownership "unresolved" while ADR-0102 §17/§17A BC-2 and ADR-0103 §14 verbatim assign scheduling ownership to ADR-0104; "read against the ratified baseline this is a latent inconsistency, not merely missing traceability" (L116). **Behaviour: baseline-conflict detection as a distinct finding class from silent divergence (new).**
- Twelve missing decisions MD-1…MD-12 recorded, each with an amendment mapping (L111–124). **Behaviour: missing-decision enumeration with amendment mapping.**
- Fresh estate verification with line-verified citations: twelve estate conflicts EC-1…EC-12 (L83–96), including FB-3 at `hub.py` L394–405 with both citation forms (census L395–417 vs verified L394–405) reconciled (L223). **Behaviour: fresh estate verification; dual-citation reconciliation.**
- **Conflict triage by consequence class**: estate conflicts are "migration implications rather than ADR defects — except FB-3, which is the single genuine estate-vs-intent conflict and must be dispositioned inside the ADR" (L55). **Behaviour: conflict triage distinguishing migration implications from genuine estate-vs-intent conflicts (new triage dimension).**
- **Hidden-coupling identification**: §3A blast-radius validation cross-checks D3 grades and identifies four hidden couplings (selection ↔ replay; admission reordering ↔ governance outcomes; candidate-set type ↔ replay schema; FB-3 fallback ↔ §13.4 distinguishability) (L98–105). **Behaviour: cross-concern coupling identification inside review (new).**
- Boundary verification B-1…B-6 (L130–137); non-blocking side observation on ADR-0006's "Proposed" status field as legacy labelling (L139). **Behaviour: boundary verification against successor scopes; side-observation recording with non-blocking classification.**
- **Commission-objective disposition annex**: Annex A dispositions all fifteen commission objectives in a table (L189–207). **Behaviour: commission-objective disposition table (new review shape).**
- **Constraint-compliance annex**: Annex B records review-only constraint compliance and evidence notes (L211–224). **Behaviour: constraint-compliance declaration as a review annex (new).**
- Verdict scale with explicit reasoning including a **counterfactual trigger statement**: "What would change the verdict: REQUIRES REWORK would be triggered if…" (L185). **Behaviour: standardised verdict scale with explicit reasoning and stated conditions that would change the verdict (new).**
- Precedent-anchored amendment-scale comparison recorded by the reviewer itself: "5 ratification-material + 10 clarification = 15… within programme precedent (ADR-0101: 15; ADR-0102: 12; ADR-0103: 13)" (L182; also L145). **Behaviour: self-recorded cross-trail scale comparison.**
- Cross-artefact non-mutation instruction in amendment commissioning: "Do not edit ADR-0103 when applying A-11 — the grants are accepted inside ADR-0104" (L167). **Behaviour: explicit non-mutation instruction to the amendment cycle (new).**
- Review-without-mutation; commission scope bounding (Annex B L215). **Behaviour: review-without-mutation; scope bounding.**

## Phase 3 — Amendment Cycle (2026-10-27)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0104-DRAFTING/
          ADR-0104-AMENDMENT-REVIEW.md
Verdict:  PASS (L56)
Pre-amendment state: 943 lines → post-amendment: 1,469 lines (+526)
Disposition type: Post-Amendment Validation (L7)
```

Key recorded facts:

- Inputs Considered enumerated: ADR under review (status Draft unchanged), governing review artefact (draft review, PASS WITH AMENDMENTS, 5+10), commission (A-1…A-15 accepted as given), supporting inputs including both SUs and the ten-ADR ratified baseline (L12–50). **Behaviour: input enumeration in the post-mutation review.**
- Amendment outcome recorded with state deltas: "Amendments applied: 15 / 15"; ADR size change 943 → 1,469 (+526); "Core architecture: Unchanged (§4, §4A, §5 untouched; §22 RA-1 through RA-8 untouched)"; header integrity preserved (L62–76). **Behaviour: amendment application accounting with state recording.**
- Negative-scope assertions: "No architectural redesign occurred. No scope expansion occurred. No new architectural concepts were created. No successor ADR boundaries were modified." (L79). **Behaviour: negative-scope assertion after mutation.**
- Per-amendment application table with primary locus and evidence, cited at line references into the amended 1,469-line state (L91–107); "No amendment was partially applied. No amendment required reinterpretation beyond the intent recorded in the draft review." (L109). **Behaviour: per-amendment loci evidence; fidelity-to-intent assertion.**
- Two-phase validation structure: Phase 1 Application / Phase 2 Verification (L113–151). **Behaviour: staged amendment validation.**
- **Structural verification after mutation**: heading outline unique and sequential; fence integrity spot-reads at recorded line ranges; cross-references enumerated and resolving; OQ-1…OQ-7 all present, all Deferred, coherent (L121–136). **Behaviour: structural verification after mutation (recurs).**
- **Consistency-check enumeration after mutation**: §15.2/§15.3/§15.4/§24 scheduling coherent; §7.2 vs §6.1; §11.2 vs §11.5/§11.6; §13.3 vs §18; §3A vs §7.5; NR-3 vs §7.1; §14.2/§19 trust ownership untouched (L140–150). **Behaviour: post-mutation cross-section consistency checks, enumerated.**
- Scope-discipline verification after mutation: core sections unchanged; ownership not revised; scope not expanded; new concepts none; successor boundaries not modified; **ADR-0103 not modified**; status remains Draft; no ratification; no README change; no commits (L152–169). **Behaviour: scope-discipline verification; third-party artefact non-mutation verification; status invariance until act.**
- Repository state recorded: untracked files enumerated; one unrelated pre-existing modification noted as not touched (L171–173). **Behaviour: repository-state recording with out-of-scope notation.**
- Concern triage RC-1…RC-5, all "recorded, non-blocking, and within the commission's design" (L177–199), including the open-question preservation rationale: the amendment package "preserves that posture rather than inventing a premature determination" (RC-1, L183); OQ-7 recorded as a successor implementation obligation (RC-2, L187); the FB-3 estate conflict "remains live until successor implementation work resolves it" (RC-3, L191). **Behaviour: concern triage; open-question preservation rationale; live-conflict carriage without premature resolution.**
- Baseline re-validation after mutation, tabulated per counterparty across ADR-0101, ADR-0102, ADR-0103, ADR-0105, ADR-0106, ADR-0096, ADR-0006 and ADR-0095–0100 (L207–216). **Behaviour: baseline re-validation after mutation (tabulated, richer than the 0103 list form).**
- Ratification readiness PASS with a seven-point basis; "Next lifecycle step: Ratification-package preparation following the ADR-0101, ADR-0102 and ADR-0103 precedent — production of `ADR-0104-RATIFICATION-RECORD.md` and `ADR-0104-RATIFICATION-CHECKLIST.md` only. The ratification act itself remains with the authority." (L220–236). **Behaviour: act-scope separation; multi-precedent anchoring.**
- Amendment Review Scale block with non-returned verdicts listed (L240–249). **Behaviour: standardised verdict scale.**

## Phase 4 — Ratification Preparation (2026-10-27)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0104-RATIFICATION/
          ADR-0104-RATIFICATION-CHECKLIST.md
```

Key recorded facts:

- Preparation-without-mutation: "Status at preparation: ADR-0104 `Status: Draft` — ratification NOT performed at preparation. Post-ratification items were subsequently executed upon **AD-ADR-0104-RATIFICATION-01**" (L6). **Behaviour: preparation-without-mutation with post-execution status recorded in the same artefact.**
- Multi-precedent anchoring: precedent line cites all three predecessor checklists (L7). **Behaviour: precedent anchoring (plural, accumulating).**
- Review-trail verification with blocker analysis: draft review PASS WITH AMENDMENTS; amendments applied; amendment review PASS; "**No unresolved review blockers** — remaining concerns RC-1…RC-5 are non-blocking by design" with a per-concern disposition (L20–23). **Behaviour: remaining-concern blocker analysis at the ratification gate.**
- Architectural checks (nine items, L27–35): no contradiction with ADR-0006 or ADR-0095–0103 (per-amendment-review citation); boundaries clean; A-1…A-15 present; FB-3, candidate lifecycle, frozen-at-selection, determinism boundary and scheduling ownership receipt each individually verified. **Behaviour: targeted content verification against the governing review artefacts.**
- Repository checks: repo-unique path verified by repo-wide search; README insertion point pre-identified with exact post-ratification line content (L39–45); git state recorded with HEAD and untracked inventory including the out-of-scope notation (L47). **Behaviour: pre-work state verification with out-of-scope notations.**
- **Independent re-verification sweep at the ratification gate (second sweep)**: per-marker tables for ratification-material and clarification amendments — "15/15 present, zero missing, zero partially applied, zero contradictions" (L49–85); "Discrepancies: none" (L85). **Behaviour: independent second verification sweep (recurs, third trail running).**
- Structural validation (five items, L87–93) and boundary validation (six items, L95–102). **Behaviour: structural and boundary validation at the ratification gate.**
- Post-ratification actions gated on the act: "Executed 2026-10-27 upon **AD-ADR-0104-RATIFICATION-01** (act §10 authorised items 1–7)" (L104–112). **Behaviour: effects gated on the authority act.**
- Ratification scale "RATIFICATION PACKAGE READY" with a supporting-evidence tally across all check classes (L116–122). **Behaviour: readiness scale with quantified evidence tally.**
- Discipline record (L126). **Behaviour: discipline record declared in artefacts.**

## Phase 5 — Ratification Act and Effects (2026-10-27)

```text
Artefacts: ADR-0104-RATIFICATION/ADR-0104-RATIFICATION-CHECKLIST.md (executed)
           ADR-0104-RATIFICATION/ADR-0104-RATIFICATION-RECORD.md
Act:       AD-ADR-0104-RATIFICATION-01 (Authority Date 2026-10-27)
```

Key recorded facts:

- Record status COMPLETED with the act ID, authority date, and an enumeration of the operational effects executed per the checklist and act §10 items 1–7 (L3). **Behaviour: act referencing with effect enumeration.**
- Ratification record **Inputs Considered** across four tiers plus a consumed-baseline list of **ten** predecessor ADRs, each with its locus of consumption (§15A line references) (L29–64); precedent line cites all three predecessor records (L7); predecessor ratification acts listed as the authority foundation (L50). **Behaviour: full traceability chain in the authority record; accumulating precedent anchoring.**
- Ratification basis summarised per architectural dimension with §-level citations (candidate, candidate set, selection, resolution, admission, failure, determinism, replayability, scheduling ownership, boundary enforcement, open items) (L67–89). **Behaviour: decision-basis recording per dimension.**
- Authority determination adopted by the act with enactment metadata (L93–106); binding-architecture declaration; consume-not-re-litigate rule (L106, L175). **Behaviour: authority determination recording; consume-not-re-litigate successor rule.**
- **Ownership receipt recording**: scheduling ownership recorded as "received and held" from ADR-0102 §17/§17A (BC-2) and ADR-0103 §14, with the deferral scoped to model/policy/algorithm only — not to ownership (L85; §15.4). **Behaviour: ownership-transfer receipt recording (new precision: ownership vs model separation).**
- Open-item preservation: "OQ-1 through OQ-7 remain open and Deferred… Ratification of ADR-0104 does not decide them." (L89). **Behaviour: open-question handoff into successors.**
- Ownership and explicit non-ownership recorded, extended with a **"Separately preserved positions"** subsection capturing scheduling receipt, FB-3, the open taxonomy, OQ-7, the no-parallel-mechanisms guardrail and the rejected alternatives RA-1…RA-8 (L110–145). **Behaviour: boundary recording in the authority record; preserved-position recording as a distinct boundary class (new subsection shape).**
- Per-successor handoff table continues: successors ADR-0105 and ADR-0106 each with specific handoffs (participation surfaces without ownership transfer; interface-posture anticipated-not-ratified; collection-semantics split) (L148–157). **Behaviour: programme sequencing with per-successor handoff recording (recurs).**
- Ratification outcome enumerates the act-determined acceptances, including the FB-3 disposition and the amendment package, with act §-references (L161–177). **Behaviour: act-determination enumeration with section references.**
- Discipline record (L181). **Behaviour: discipline record declared in artefacts.**

---

# 3. Governance Behaviours Catalogue

Behaviours observed in this trail, catalogued for later cross-trail pattern analysis. Each is a **recorded observation, not an evaluated pattern**.

| ID | Behaviour | Phases | Key Citations |
|---|---|---|---|
| GB-0104-01 | Artefact-role declaration (artefacts state what they are and are not) | 0 | SU L3, L16–22 |
| GB-0104-02 | Shared understanding formed before decision creation | 0, 2 | SU (whole); DR L46 |
| GB-0104-03 | Rejection recording (rejected positions enumerated) | 0 | SU §16 (R1–R5) |
| GB-0104-04 | Scoped discussion with deferral routing to numbered successor topics | 0 | SU L56–66; DQ-1…DQ-8 L824–874 |
| GB-0104-05 | Separation determination (stage pipeline; concerns not collapsed) | 0 | SU §2 L74–108; §3.2 L172–188 |
| GB-0104-06 | Position-strength labelling ("current understanding/leaning/direction") | 0 | SU §3.1, §6.1, §6.2, §7.1, §9.4, §11.3, §13.2 |
| GB-0104-07 | Leaning with reserved precision (leaning recorded, model undecided) | 0 | SU §6.2 L350 |
| GB-0104-08 | Future-governance surface reservation in the consensus artefact | 0 | SU OQ-6 L970–972 |
| GB-0104-09 | Managed uncertainty with deferral (DQ and OQ registers) | 0 | SU §15, §17 |
| GB-0104-10 | Discussion sequencing ("Ready for: …") | 0 | SU L1015–1017 |
| GB-0104-11 | Commission recording with predecessor-act basis (three acts) and identifier-gap handling | 1–5 | CR L5–6; RR L6–7, L50 |
| GB-0104-12 | Acceptance gate before drafting | 1 | CR L15, §4 |
| GB-0104-13 | Commission input verification (ten ratified ADRs, enumerated table) | 1 | CR §2.1 L21–32 |
| GB-0104-14 | Input-drift recording with explicit resolution rule (filename drift; on-disk governs) | 1 | CR §2.2 L45 |
| GB-0104-15 | Cross-reference drift recording with causal inference and consumption rule (topic-numbering drift) | 1 | CR §2.3 L51 |
| GB-0104-16 | Named-but-absent input location mapping (consume-at declarations) | 1 | CR §2.4 L53–59 |
| GB-0104-17 | Pre-drafting consistency verification against ratified baseline (scope, CD-1…CD-5, problem statement, positions) | 1 | CR §3 L61–82 |
| GB-0104-18 | Verification against predecessors' pre-anchored boundary claims (point-for-point, three predecessors) | 1 | CR L63–70 |
| GB-0104-19 | Prospective review-objective recording at acceptance (forward-routed verification instruction) | 1 | CR L84 |
| GB-0104-20 | Formal acceptance artefact with drift-resolution summary | 1 | CR §4 L86–104 |
| GB-0104-21 | Drafting-provenance separation (executor does not draft) | 1 | CR L15, L108 |
| GB-0104-22 | Draft-absence provenance anchor + numbering/uniqueness validation | 1 | CR L110 |
| GB-0104-23 | Pipeline anticipation (expected review sequence declared) | 1 | CR L112–126 |
| GB-0104-24 | Constraint carry-forward into the drafting phase | 1 | CR L128–140 |
| GB-0104-25 | Preconditions verification before review (tabulated P-1…P-4) | 2 | DR L15–24 |
| GB-0104-26 | Draft provenance verification (git untracked; executor authored only the commission record) | 2 | DR P-2 L20 |
| GB-0104-27 | Environmental-state observation recorded in review preconditions (commit hashes) | 2 | DR L26–30 |
| GB-0104-28 | Evidence-provenance labelling (direct read vs secondary citation) | 2 | DR L32–36 |
| GB-0104-29 | Locator re-verification at full path | 2 | DR L36, L224 |
| GB-0104-30 | Label-vs-substance citation discipline (unverifiable labels not cited) | 2 | DR EC-11 L95; Annex B L222 |
| GB-0104-31 | Review-as-challenge with ratification-material severity classes | 2 | DR L48–59; §4 MD-1…MD-12 |
| GB-0104-32 | Latent-inconsistency detection against the ratified baseline | 2 | DR MD-4 L116 |
| GB-0104-33 | Precedent anchoring inside review findings | 2 | DR L49, L145 |
| GB-0104-34 | Fresh estate verification with line-verified citations and dual-citation reconciliation | 2 | DR §3 EC-1…EC-12; L223 |
| GB-0104-35 | Conflict triage by consequence class (migration implication vs genuine estate-vs-intent conflict) | 2 | DR L55; EC-3 |
| GB-0104-36 | Hidden-coupling identification inside review | 2 | DR §3A L98–105 |
| GB-0104-37 | Boundary verification against successor scopes | 2, 3 | DR §5 B-1…B-6; AM §6 |
| GB-0104-38 | Side-observation recording with non-blocking classification | 2, 3 | DR L139; AM RC-5 |
| GB-0104-39 | Commission-objective disposition annex (all objectives dispositioned) | 2 | DR Annex A L189–207 |
| GB-0104-40 | Constraint-compliance annex | 2 | DR Annex B L211–224 |
| GB-0104-41 | Verdict scale with explicit reasoning and counterfactual trigger statement | 2, 3 | DR L175–185; AM L240–249 |
| GB-0104-42 | Self-recorded cross-trail amendment-scale comparison | 2 | DR L145, L182 |
| GB-0104-43 | Cross-artefact non-mutation instruction in amendment commissioning | 2, 3 | DR L167; AM L163–164 |
| GB-0104-44 | Per-amendment application evidence with loci into the amended state | 3 | AM §3 L91–107 |
| GB-0104-45 | Amendment accounting with state deltas (counts, size change, core-unchanged assertion) | 3 | AM L62–76, L79 |
| GB-0104-46 | Staged amendment validation (Phase 1 Application / Phase 2 Verification) | 3 | AM §4 L113–151 |
| GB-0104-47 | Structural verification after mutation (outline, fences, cross-refs, OQ coherence) | 3 | AM §4.2 L121–136 |
| GB-0104-48 | Post-mutation cross-section consistency checks, enumerated | 3 | AM L140–150 |
| GB-0104-49 | Scope-discipline verification after mutation | 3 | AM §4.3 L152–169 |
| GB-0104-50 | Third-party artefact non-mutation verification | 2, 3 | DR L167; AM L163–164 |
| GB-0104-51 | Repository-state recording with out-of-scope notation | 3, 4 | AM §4.4 L171–173; RC L47 |
| GB-0104-52 | Concern triage with open-question preservation rationale and live-conflict carriage | 3 | AM §5 RC-1…RC-5 |
| GB-0104-53 | Baseline re-validation after mutation (per-ADR, tabulated) | 3 | AM §6 L207–216 |
| GB-0104-54 | Act-scope separation (amendment ≠ ratification); status invariance until act | 3–4 | AM L236; RC L6 |
| GB-0104-55 | Preparation-without-mutation (status at preparation recorded) | 4 | RC L6, L126 |
| GB-0104-56 | Multi-precedent anchoring (accumulating precedent lists) | 3–5 | RC L7; RR L7; AM L236 |
| GB-0104-57 | Independent re-verification sweep at the ratification gate (second sweep) | 4 | RC L49–85 |
| GB-0104-58 | Remaining-concern blocker analysis at the ratification gate | 4 | RC L23 |
| GB-0104-59 | Targeted content verification against governing review artefacts | 4 | RC L27–35 |
| GB-0104-60 | README insertion point pre-identification | 4 | RC L41–45 |
| GB-0104-61 | Effects gated on the authority act (act §10 items 1–7) | 5 | RC L104–112 |
| GB-0104-62 | Act referencing by section with enactment metadata | 5 | RC L111; RR L3, L95 |
| GB-0104-63 | Full traceability chain in the authority record (four tiers + ten-ADR baseline with consumption loci) | 5 | RR L29–64 |
| GB-0104-64 | Decision-basis recording per architectural dimension | 5 | RR L67–89 |
| GB-0104-65 | Ownership-transfer receipt recording (ownership received vs model deferred) | 5 | RR L85, L139 |
| GB-0104-66 | Consume-not-re-litigate successor rule | 5 | RR L106, L175 |
| GB-0104-67 | Open-question handoff into successors (ratification does not decide OQs) | 5 | RR L89, L141–142 |
| GB-0104-68 | Boundary recording in the authority record (owns / does not own / separately preserved positions) | 5 | RR L110–145 |
| GB-0104-69 | Programme sequencing with per-successor handoff recording | 5 | RR L148–157 |
| GB-0104-70 | Readiness scale with quantified evidence tally | 4 | RC L116–122 |
| GB-0104-71 | Discipline record declared in artefacts | 2–5 | DR L215; RC L126; RR L181 |

Legend: SU = Topic 5 Shared Understanding; CR = Commission Record; DR = Draft Review; AM = Amendment Review; RC = Ratification Checklist; RR = Ratification Record.

---

# 4. Hypothesis Encounter Record

Encounters only — **no hypothesis is asserted as proven**. Population: four trails (this trail fourth).

| Hypothesis | Encounter | Trail Evidence | Encounter Status |
|---|---|---|---|
| EH-01 Evidence Before Authority | Strong | SU preceded commissioning; ten-input verification table with drift resolution (GB-0104-13…16); evidence-provenance labelling distinguishing direct vs secondary citation (GB-0104-28); label-vs-substance discipline (GB-0104-30) | SUPPORTED IN TRAIL |
| EH-02 Independent Challenge Improves Governance | Strong | Five ratification-material gaps + twelve missing decisions surfaced (GB-0104-31); the single genuine estate-vs-intent conflict (FB-3) forced into the ADR as a disposition (GB-0104-35); commission-objective disposition annex (GB-0104-39); independent ratification-gate sweep (GB-0104-57) | SUPPORTED IN TRAIL |
| EH-03 Amendment Packages Are First-Class Artefacts | Strong | Fifteen amendments classed, located, per-locus evidenced (GB-0104-44); verified twice (AM verification + RC sweep, zero missing/partial) | SUPPORTED IN TRAIL |
| EH-04 Ratification Is Distinct From Draft Approval | Strong | Status Draft through amendment-review PASS (AM L74); preparation recorded pre-ratification status (GB-0104-55); effects gated on act §10 items 1–7 (GB-0104-61) | SUPPORTED IN TRAIL |
| EH-05 Open Questions Are Governance Assets | Strong | OQ-1…OQ-6 carried from SU into draft; A-7 creates OQ-7; OQ coherence check after mutation ("all Deferred, coherent", AM L134); RC-1 "preserves that posture rather than inventing a premature determination" (AM L183); "Ratification of ADR-0104 does not decide them" (RR L89) | SUPPORTED IN TRAIL |
| EH-06 Programme Governance Emerges Above ADR Governance | Strong | Commission authority basis = three predecessor ratification acts (CR L6); pre-anchored boundary verification three-deep (GB-0104-18); scheduling ownership reconciled against the ratified baseline (GB-0104-32, GB-0104-65); per-successor handoff table (GB-0104-69) | SUPPORTED IN TRAIL |
| EH-07 State Isolation Is A Governance Concern | Not exercised | The ADR-0104 trail is ECOS-internal; no state-isolation behaviour observed in this trail. Encounter: NONE | NOT ENCOUNTERED |

---

# 5. Cross-Trail Observations (CT register — encounters only, not analysed)

CT-01…CT-07 were defined entering ADR-0102; CT-08…CT-12 entering ADR-0103; CT-13…CT-18 entering ADR-0104. Encounters recorded when observed; **no CT item is evaluated here**.

| CT | Question | Encounter in this trail | Citations |
|---|---|---|---|
| CT-01 | Was the drafting commission gap corrected? | YES — formal ACCEPTED gate, ten-input verification table, drift classes recorded with resolution rules (continues from ADR-0102/0103) | CR L15, §2, §4 |
| CT-02 | Were amendment packages treated as first-class artefacts again? | YES — fifteen amendments, classed (5 material + 10 clarification), loci evidenced, per-marker verified twice | DR §6; AM §3; RC L49–85 |
| CT-03 | Did amendment verification still occur? | YES — amendment review verification plus independent ratification-checklist sweep ("Zero missing. Zero partially applied. Zero contradictions.") | AM §4; RC L49–85 |
| CT-04 | Did any amendment non-application event recur? | NO — 15/15 applied; zero missing, zero partially applied; no reinterpretation beyond recorded intent | AM L63, L109; RC L51 |
| CT-05 | Did authority acts become more explicit? | OBSERVED — same shape as ADR-0102/0103: act cited by section (§6–§7, §10, §11) with enactment metadata; still no standalone act file (act embedded/adopted in the record; effects authorised by act §10) | RC L106–112; RR L93–106 |
| CT-06 | Did traceability deepen or remain stable? | OBSERVED — structure stable (four input tiers); baseline list grew to ten ADRs with per-ADR consumption loci; **new depth**: ownership-receipt recording (received vs model deferred, RR L85) and a "Separately preserved positions" subsection in the non-ownership record (RR L137–145) | RR L29–64, L85, L137–145 |
| CT-07 | Did any entirely new governance artefact appear? | NO new artefact class — same six-artefact shape as ADR-0102/0103 (commission record, draft review, amendment review, checklist, record, act-by-reference). New *content* shapes only: commission-objective disposition annex and constraint-compliance annex within the draft review; drift-recording subsections within the commission record | Trail artefact inventory; DR Annex A/B; CR §2.2–§2.4 |
| CT-08 | Does acceptance-gated drafting recur? | YES — "drafting is gated… No ADR-0104 draft has been produced by the executor"; formal ACCEPTED block | CR L15, §4 |
| CT-09 | Does draft-provenance verification recur? | YES — draft untracked in git; "supplied by the authority. The executor authored only… 00-COMMISSION-RECORD.md"; recorded as tabled precondition P-2 rather than prose | DR L20 |
| CT-10 | Does authority-drift detection recur? | YES — MD-4 latent inconsistency (draft defers scheduling with ownership "unresolved" against verbatim ownership assignment in the ratified baseline), resolved by A-5; additionally the commission prospectively routed the scheduling-disposition check into the draft review "without silent divergence" (CR L84) | CR L84; DR MD-4 L116; AM A-5 |
| CT-11 | Does dual amendment verification recur? | YES — amendment review verification + ratification-checklist sweep, both clean | AM §4; RC L49–85 |
| CT-12 | Is lifecycle variation increasing or decreasing? | OBSERVED (descriptive only) — the commission's anticipated pipeline again names a "Final validation" step (CR L123) and no separately commissioned final-validation review was executed (third consecutive trail); the amendment review was again explicitly a "Post-Amendment Validation" (AM L7); precedent lists now cite three predecessors (RC L7; RR L7) | CR L112–126; AM L7; RC L7 |
| CT-13 | Does per-section upstream-consumption mapping recur? | YES — ratification basis maps SU sections and predecessor ADR sections to ADR consumption at §-level (§15A per-ADR subsections; §16–§18 grant acceptance; §15.4 receipt from ADR-0102 §17/§17A BC-2 and ADR-0103 §14) | RR L67–89 |
| CT-14 | Do per-successor handoff tables recur? | YES — successor relationships table with specific per-successor handoffs (participation surfaces; anticipated-not-ratified interface posture; collection-semantics split) | RR L148–157 |
| CT-15 | Does anticipated/executed lifecycle divergence recur? | YES — anticipated pipeline includes "Final validation" as a distinct step (CR L123); executed cycle again embedded validation in the amendment review (AM L7) | CR L112–126; AM L7 |
| CT-16 | Does structural verification after mutation recur? | YES — heading outline, fence spot-reads, cross-reference enumeration, OQ coherence, scope-discipline section, consistency checks | AM §4 |
| CT-17 | Do authority records continue to deepen traceability? | OBSERVED — ten-ADR consumed baseline with consumption loci; ownership receipt recorded; preserved-position recording new; per-successor handoffs continue | RR L29–64, L85, L137–157 |
| CT-18 | Do any governance controls disappear? | NO — all ADR-0102/0103 control families present (acceptance gate, input verification, provenance anchor, dual sweeps, structural verification, scope discipline, discipline records); one control **changed form**: preconditions moved from prose to a tabled checklist P-1…P-4 (form change, not absence) | DR L15–24 vs ADR-0102/0103 prose preconditions |

---

# 6. Trail-Level Observations (inventory of irregularities, for later pattern analysis)

Recorded without evaluation:

1. **Commission identifier absence recurs.** Fourth consecutive trail with chat-direction commissions and no minted AD- ID; gap recorded each time (CR L5). Cross-trail frequency now four of four (ADR-0101, 0102, 0103, 0104).
2. **Anticipated pipeline vs executed lifecycle divergence recurs.** The commission record's anticipated pipeline again includes "Final validation" as a distinct step (CR L123); the executed cycle again had no separately commissioned final-validation review — the amendment review was labelled "Post-Amendment Validation" (AM L7). Cross-trail frequency now three of three trails since the divergence was first observed (ADR-0102, 0103, 0104); only ADR-0101 had a dedicated final-validation act. (Feeds CT-12/CT-15.)
3. **Input-drift density peaks this trail.** Three drift/absence classes recorded at acceptance: filename drift (CR §2.2), topic-numbering drift with causal inference (CR §2.3), and named-but-absent inputs located (CR §2.4). The topic-numbering drift marks the first point where the commission label (programme ordinal) diverges from evidence-topic numbering — recorded as coincident through ADR-0103 and divergent at ADR-0104. Descriptive only.
4. **Evidence-citation honesty controls appear.** Direct-read vs secondary-citation labelling (DR L32–36), locator re-verification at full path (DR L36, L224), label-vs-substance discipline ("AF-6"/"M-S9" not cited as symbols, DR L222), and dual-citation reconciliation for FB-3 (DR L223) are new content behaviours of this trail. Not observed in the 0101–0103 trails.
5. **ADR-0006 status-labelling side observation persists across the trail.** Recorded non-blocking in the draft review (DR L139), carried into the amendment review (RC-5, AM L197–199) and the ratification checklist (RC L23); still unresolved at trail end — a recurring, never-dispositioned housekeeping item.
6. **Repository-state maturation continues.** Three predecessors ratified and committed (`781d0f40`, `8723c479`, `d9daea88`, DR L28); ADR-0104 untracked through the cycle; its commit authorised within the act (RC L112) — same shape as ADR-0102/0103. The same unrelated `fugue_docs/session_logs/...` modification noted in ADR-0103's cycle recurs, again noted out of scope (AM L173; RC L47).
7. **Amendment volume scaling.** +526 amendment lines on a 943-line draft (AM L67) — the largest absolute and proportional amendment volume so far (+192 on 1,114 for ADR-0102; +475 on 1,016 for ADR-0103). The reviewer itself recorded the amendment-count comparison to precedent (DR L182). Size observation only.
8. **Latent-inconsistency finding class appears.** MD-4 is the first finding explicitly classed as an inconsistency *against the ratified baseline* ("latent inconsistency, not merely missing traceability", DR L116) rather than a gap or a silent divergence. Recorded as a new finding-class encounter; classification analysis is later-stage work.

---

# 7. Boundary Compliance

- No governance standard defined. No governance model defined. No review taxonomy defined. No authority model defined. No governance ADR proposed.
- Hypotheses remain unproven; encounter statuses are trail-local.
- CT register records encounters only; no CT item is analysed.
- No evidence artefact was modified; all citations are read-only references.
- Behaviours catalogued only (Section 3); evaluation of necessity, essentiality, and standardisation candidacy belongs to later FM-M4 stages per the Evidence → Analysis → Model → Recommendation discipline.

```text
FM-M4
STATE = OPEN

Stage:
Governance Evidence Review — ADR-0104 trail COMPLETE

Trails Reviewed: 4 of 6 (ADR-0101, ADR-0102, ADR-0103, ADR-0104)

Next:
ADR-0105 evidence trail (chronological reconstruction, same method)
```

---

End of Evidence Review