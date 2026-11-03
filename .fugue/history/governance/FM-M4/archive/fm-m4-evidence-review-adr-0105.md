# FM-M4 Evidence Review — ADR-0105 Trail
## Governance Methodology Discovery and Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | Fugue Methodology (FM) |
| Tranche | FM-M4 |
| Document Type | Evidence Review (per-trail) |
| Subject | ADR-0105 Governance Evidence Trail — chronological reconstruction |
| Status | COMPLETE |
| Record Class | Working State (`.fugue/state/fm-m4/`) |
| Stage | Governance Evidence Review |
| Classification | Constitutional |
| Discipline | Behaviours identified only — no standards, no models, no governance ADRs |

---

# 1. Method

- **Chronological reconstruction.** The ADR-0105 evidence trail was read in execution order, from the pre-ADR Topic 4 authority discussion through post-ratification operational effects. Identical method to the ADR-0101 through ADR-0104 trails.
- **Behaviour identification only.** Each governance behaviour is recorded as an observation with `path + locator` citation. Behaviours are catalogued (GB-IDs), not evaluated for necessity, and are not generalised into patterns, standards, or models in this document.
- **Hypothesis handling.** The catalogue hypotheses (EH-01…EH-07) are used only as an encounter register. **No hypothesis is asserted as proven.** Population is n=5 trails; generalisation is a later-stage activity.
- **Cross-trail tracking.** CT-01…CT-07 (entering ADR-0102), CT-08…CT-12 (entering ADR-0103), CT-13…CT-18 (entering ADR-0104) and CT-19…CT-26 (entering ADR-0105) record encounters only, without analysis. CT-19…CT-26 observe the introduction of standalone authority-act governance and associated changes in traceability, authority expression and artefact separation.
- **Read-only.** No evidence artefact was modified. All FM-M4 outputs live in this document.
- **Non-goals honoured.** No governance standard, governance model, review taxonomy, authority model, or governance ADR is defined here.

---

# 2. Chronological Trail Reconstruction

All dates as recorded in the artefacts themselves.

## Phase 0 — Authority Discussion (pre-ADR)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/
          PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/
          PROVENANCE-TRUST-AND-INTEGRITY-SHARED-UNDERSTANDING-01.md
Date:     undated in file; prior to ADR-0105 commissioning (2026-10-27)
Note:     the artefact self-identifies as "Topic 4"; the ADR-0105 domain is
          genuinely evidence Topic 4 — no numbering drift this cycle (CR §2.3)
```

Key recorded facts:

- Artefact-role declaration: "Status: Shared Understanding Reached" (L3), "Pre-ADR / Non-ratified / Authority-discussion output" (L16–22). **Behaviour: artefact-role declaration.**
- Explicit non-definition of its own upstream domain: "It does not attempt to define GOV architecture in full" (L46). **Behaviour: scope self-limitation against the governance domain itself (the artefact declines to define the governance architecture it discusses).**
- Core determination as a four-concept separation: Provenance = Historical Facts; Integrity = Evidence Of Consistency; Trust = Current Evaluation; Governance = Consequences — "related but distinct… must not be collapsed into a single mechanism" (§2, L54–74). **Behaviour: separation determination.**
- Rejected positions R1–R5 enumerated with dispositions (§16, L793–846). **Behaviour: rejection recording.**
- Managed uncertainty: deferred concerns DQ-1…DQ-7 (§17, L849–892); open questions OQ-1…OQ-4 (§18, L895–920). **Behaviour: managed uncertainty with deferral.**
- Leaning labelling: "Current shared understanding" (§3.2 L111; §6.3 L331; §8.2 L489; §9.1 L537; §10.2 L583), "Current leaning" (§3.3 L127; §5.1 L207; §6.4 L365; §7.3 L443), "Current direction" (§7.2 L409; §13.2 L713). **Behaviour: position-strength labelling.**
- Leaning with reserved selection: "No single integrity mechanism is selected" (§6.2 L325); "No complete trust algorithm is defined" (§8.3 L529); "No final storage model is adopted" (§13.1 L709); "No solution is adopted within this artefact" (§14.2 L761). **Behaviour: leaning-with-reserved-precision (mechanisms discussed, none selected).**
- Future-governance surface reservation: OQ-3 "Interaction between future GOV architecture and provenance-depth levels" (L911); OQ-4 "Frozen and in-flight execution handling after trust changes. Likely GOV-owned concern." (L915–920). **Behaviour: future-governance reservation with ownership anticipation.**
- Trust-revocation/history principle: "Trust may change. Historical facts do not." (§11.3, L657–665); replay-is-new-execution posture (§10.2–§10.3, L581–616). **Behaviour: principle recording in the consensus artefact.**
- Status "COMPLETE / Ready for: Topic 5" (L964–966). **Behaviour: discussion sequencing.**

## Phase 1 — Commission Receipt and Acceptance (2026-10-27)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0105-DRAFTING/
          00-COMMISSION-RECORD.md
```

Key recorded facts:

- Commission receipt records **four** predecessor ratification acts as authority basis (L6); identifier-gap recording recurs (L5). **Behaviour: commission recording with predecessor-act basis (now four acts); identifier-gap recording.**
- **Authority-basis drift recorded with precedence rule** (L5): the commission header states "Following completion of ADR-0104 ratification package preparation", but at receipt the ADR-0104 ratification act is already ENACTED (commit `4dfebf66`) and "supersedes. Recorded drift; not a blocker." **Behaviour: staleness-drift recording in cross-artefact authority references, with an explicit precedence resolution (enacted act governs over preparation-state wording) — new drift class.**
- **Acceptance gate recurs**: "Per commission §13: drafting is gated… No ADR-0105 draft has been produced by the executor." (L15). **Behaviour: acceptance gate before drafting.**
- Input verification table (§2.1, L21–33): **eleven** ratified ADRs (ADR-0006, ADR-0095–ADR-0104), each ✓, with Filed-footer verification and the ADR-0104 commit recorded. **Behaviour: commission input verification (enumerated, tabled).**
- **Zero-drift verification recorded** (§2.2 L43; §2.3 L49): the named Topic 4 SU matches the on-disk filename exactly; the commission's "D2 Topic 4 Review" reference maps directly to D2's own Topic 4 section at L74 — explicitly noted as the inverse of the ADR-0104 cycle. **Behaviour: absence-of-drift recorded as an explicit verification result (new).**
- **Predecessor ratification directory inventory** (§2.4, L53): all four ratification directories recorded as present, each holding record and checklist; "ADR-0104's lifecycle is complete; its artefacts are committed at `4dfebf66` and are not reopened by this commission." **Behaviour: predecessor-artefact portfolio inventory with non-reopen declaration (new).**
- Consistency checks (§3): scope boundaries mapped to ratified ownership; **pre-anchored ADR-0105 boundaries verified four-deep** — ADR-0103 ratification record (transport integrity, trust-boundary exposure, provenance relationship, §14.1 grant), ADR-0104 (participation surfaces, ratification act §11 consume-not-re-litigate), and the ADR-0102/0103/0104 acts §7 trust/integrity/governance-consequences routing (L59–63). **Behaviour: pre-drafting consistency verification; predecessor pre-anchor verification — now four-deep.**
- **Foundation-vs-policy structure verified at acceptance** (L65): commission §6 FA-1…FA-6 consistent with the ratified participation-only posture; "the draft review verifies the surfaces-not-decisions boundary holds in the ADR text" — another forward-routed verification instruction. **Behaviour: prospective review-objective recording at acceptance (recurs).**
- **Forward-concerns mechanism verified at acceptance** (L67): the §9/§10 record-but-do-not-resolve mechanism "prevents future-GOV concerns contaminating the foundational ADR". **Behaviour: contamination-prevention rationale recorded at acceptance.**
- **Programme-level follow-up directive recorded at acceptance** (L69): commission §11's Post-ADR-0106 "Plugin Architecture Open Questions Review" is "explicitly not part of ADR-0105 and shall not block ratification. Recorded so it is not lost" — a programme-level review to collect remaining OQs, eliminate duplication, and identify successor-programme candidates. **Behaviour: programme-level directive captured and preserved outside the ADR's scope (new).**
- Standing-constraint recording (L71): "Integrity ≠ Identity" honoured within ADR-0100 A5. **Behaviour: standing-constraint carry-forward.**
- **Cross-ADR material delineation** (L73): FB-3 is "not ADR-0105 material" (dispositioned in ADR-0104 act §8 AP-R6); ADR-0104 OQs remain ADR-0104's; only the ADR-0103 OQ-5/OQ-6 routes and the §11.6/§14.1/OQ-8 material route to ADR-0105. **Behaviour: routed-concern inventory with explicit non-routing declarations (new precision).**
- Estate-alignment anticipation recorded for the draft review (L75): existing estate trust/provenance ADRs (ADR-0005, 0010–0013, 0019–0022, 0048, 0054) "will require alignment assessment at draft review". **Behaviour: estate-alignment anticipation routed forward to review (new).**
- Formal acceptance block (§4, L77–104) with drift-posture summary including the authority-basis precedence statement. **Behaviour: formal acceptance artefact.**
- Drafting posture (§5): executor did not draft; draft verified absent at acceptance (L110); numbering validated; anticipated pipeline again names **Final validation** (L112–126); fifteen binding constraints carried (L128–142). **Behaviour: drafting-provenance separation; draft-absence anchor; pipeline anticipation; constraint carry-forward.**

## Phase 2 — Draft Review (2026-10-27)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0105-DRAFTING/
          ADR-0105-DRAFT-REVIEW.md
Verdict:  PASS WITH AMENDMENTS (L6)
Subject:  777-line draft, Status: Draft
```

Key recorded facts:

- Preconditions verified (L11–18): draft exists; **draft provenance** — untracked in git at HEAD `4dfebf66` ("confirming it was manually added after the last commit and is the live draft", L14); repo-unique (L15); draft self-reports `Status: Draft` (L16). **Behaviour: preconditions verification; draft provenance verification; self-reported-status check.**
- Review-as-challenge with a **structural-thinness framing**: the draft is "thinner than the commission and its predecessors in three structural respects, each of which follows a pattern the amendment cycles of ADR-0102 through ADR-0104 repeatedly corrected" (L26–32) — no estate/earlier-baseline relationship section; the commission-mandated Forward Architectural Concerns section absent; several load-bearing SU determinations unrecorded. **Behaviour: review-as-challenge with cross-trail pattern invocation as review method (the reviewer names the recurring correction pattern).**
- **Commission-mandated-section-absence finding** (MD-1, L70): the absent Forward Architectural Concerns section is silent *non-recording* — "the commission explicitly warns against 'silently embedding' future-GOV concerns; the draft's omission is silent non-recording." **Behaviour: omission classed as silent non-recording, distinct from silent divergence (new finding precision).**
- **Silent-divergence detection against estate governance-domain ADRs** (E-4, L60 — "the review's primary estate finding"): the estate contains thirteen ratified ADRs directly in ADR-0105's subject area (ADR-0005, 0010–0013, 0019–0022, 0048, 0007, 0018, 0054); the draft never mentions any; whether ADR-0105 formalises, extends, supersedes or consumes them is unrecorded — "precisely the silent-divergence pattern corrected by amendments A-1/A-2 (ADR-0103), A-1 (ADR-0102) and A-1/A-13 (ADR-0104)." **Behaviour: cross-ADR-domain divergence detection; per-predecessor precedent citation.**
- Load-bearing SU determinations surfaced as ratification-material: provenance immutability / no-rewrite (MD-2, L72); trust-revocation-versus-history and replay posture (MD-3, L74); FA-1…FA-6 foundation-vs-policy boundary (MD-4, L76); integrity events (MD-5, L78); change-tolerance principle (MD-6, L80). **Behaviour: upstream-position preservation review (determinations existing only in non-ratified artefacts flagged as ratification-material).**
- Fresh estate verification with line-verified citations: E-1 transport hazard `verify_signatures=False` at `distributed_registry_sync_engine.py` L188–221 against ADR-0103 §11.6 L900–904 (L54); E-2 four-concern separation confirmed in the estate as alignment-not-conflict (L56); E-3 inherited gaps distinguished from ADR defects (L58); E-5 vocabulary coupling with guardrail recommendation (L62); E-6 admission-surface coupling (L64). **Behaviour: fresh estate verification; conflict/alignment/gap triage by class.**
- Boundary validation record per counterparty (§5, L92–103), including an **ownership-expansion risk considered and rejected as already correctly handled** (L103). **Behaviour: boundary verification; negative-finding disposition (risk evaluated and closed in-review).**
- Amendment set with classes: 5 ratification-material (A-1…A-5) and 8 clarifications (A-6…A-13), each with an evidence basis (§6, L107–127). **Behaviour: classed amendment commissioning with per-amendment basis.**
- Verdict with ratification-blocking rationale: "Ratification is blocked only by recordability gaps, not architectural defects… the unrecorded SU determinations… are ratification-material because they are load-bearing authority positions that would otherwise exist only in non-ratified artefacts" (L139). **Behaviour: blocking rationale class (recordability vs architecture) recorded explicitly.**
- Review-without-mutation and commission scope bounding carried implicitly via inputs and verdict; no counterfactual-trigger statement this trail. **Behaviour: review-without-mutation.**

## Phase 3 — Amendment Cycle (2026-10-27)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0105-DRAFTING/
          ADR-0105-AMENDMENT-REVIEW.md
Verdict:  PASS (L74)
Pre-amendment state: 777 lines → post-amendment: 1,157 lines (+380)
Amendment basis: A-1…A-13 accepted by authority direction (L6)
```

Key recorded facts:

- Amendment accounting: all thirteen applied "using the established lettered-insertion convention (4B, 6A/6B, 7A, 8A, 9A, 11A, 18B/18C/18D, 21A, NR-9/NR-10, RA-9)"; "The architecture was not redesigned: every amendment records authority-determined positions already held by… the Topic 4 Shared Understanding, the ADR-0105 commission, or the ratified baseline" (L12). **Behaviour: amendment accounting; fidelity-to-upstream-positions assertion (amendments record pre-held positions, not new ones).**
- Negative-scope assertions: "No ownership changed, no scope expanded, no successor boundary moved, and no new architectural concept was introduced. The ADR remains `Status: Draft`; no ratification, README, or commit actions were performed." (L12). **Behaviour: negative-scope assertion; status invariance.**
- **Structural grep verification of amendment presence** (L40): "verified by structural grep (section headers at L250–L1078 as tabled above). Zero missing, zero partial." **Behaviour: mechanical (grep-based) presence verification with line anchors.**
- **Residual-contradiction grep** (L14, L42): "the draft-review's 'implementation concerns' wording is fully replaced; grep confirms no residual occurrences." **Behaviour: post-mutation contradiction sweep by recorded search.**
- Cross-amendment consistency reasoning (L42): NR-10/§6A (immutability) consistent with §8A (events are *additive* records); §9A/RA-9 consistent with §9.2/NR-9; §18B consistent with §6A.3 because replay is a *new* execution; §18C consistent with §18A. **Behaviour: inter-amendment coherence reasoning, enumerated.**
- Structural integrity with **OQ-set non-mutation** (L44): lettered insertions preserve ordering per the 0102–0104 precedent; cross-references resolve; "Open Questions remain coherent and untouched (OQ-1…OQ-7) with new deferral destinations correctly pointing at §21A rather than mutating the OQ set." **Behaviour: open-question register invariance under amendment (deferral destinations extended without mutating the register).**
- Concern triage with successor-work routing (§4, L48–55): provenance-chain dependency is "correctly a record, not a remediation claim"; §18C Consumed designations without successor disposition are "deliberate — governance-policy architecture is a Forward Architectural Concern (§21A), not ADR-0105 scope"; estate trust vocabulary predates the ADR-0099 regime and is "acknowledged rather than harmonised". **Behaviour: concern triage with deliberate-non-action rationale.**
- Boundary confirmation per counterparty, including "§10.1 expansion explicitly states transport-integrity ownership does not transfer observation ownership ('Observation remains ADR‑0103')" (L63). **Behaviour: baseline re-validation after mutation with ownership-non-transfer statements.**
- Ratification readiness PASS (L72–78); "No ratification activity was performed: the ADR remains `Status: Draft`; no README changes; no commits. The established next steps under the programme lifecycle are **final validation and ratification-package preparation when commissioned**." (L78). **Behaviour: act-scope separation; lifecycle next-step declaration (final validation again anticipated, not executed).**

## Phase 4 — Ratification Preparation (2026-10-27)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0105-RATIFICATION/
          ADR-0105-RATIFICATION-CHECKLIST.md
```

Key recorded facts:

- Preparation-without-mutation with co-recorded execution status: "Checklist status: COMPLETED — ratification enacted (AD-ADR-0105-RATIFICATION-01, 2026-10-27)"; "This checklist was prepared before ratification and executed immediately before/after the authority act per its direction. Verification evidence reflects the ADR state at preparation" (L4–15). **Behaviour: preparation/execution states co-recorded in one artefact with evidence-time labelling.**
- **Character-encoding fidelity note in verification evidence**: "All ADR-0105 quotations use the file's plain-text line references; U+2011 non-breaking hyphens appear in the ADR's own tokens." (L14–15). **Behaviour: data-fidelity caveat recorded for verification evidence (new).**
- Multi-precedent anchoring: four predecessor checklists cited (L8).
- **Contradiction sweep across seventeen baseline ADRs, tabled** (§3, L48–63): ADR-0005 through ADR-0104 each individually verified, including the thirteen estate governance-domain ADRs via §18C Consumed/Clarified designations. **Behaviour: contradiction sweep extended to the estate governance-ADR layer (new scope).**
- **Required-posture recordings checklist** (§3, L71–87): each ratification-material posture (estate relationships, forward concerns, immutability, FA boundary, transport integrity, participation surfaces, auditability, change tolerance, provenance inputs, determinism composition, ADR-0006 relationship, composite layering, NR-9) individually verified with loci. **Behaviour: posture-level verification checklist (verification keyed to postures, not just amendments).**
- Repository checks: repo-unique path; README insertion point identified with the related-categories boundary noted (L97); git state recorded at HEAD `4dfebf66` with untracked inventory (L98). **Behaviour: pre-work state verification.**
- **Independent verification sweep (second sweep)** (§6, L114–137): per-amendment marker tables with line references; "Discrepancies: none. Zero missing. Zero partial applications. Zero contradictions." (L136–138). **Behaviour: independent re-verification sweep (recurs, fourth trail running).**
- Structural validation (§5) and boundary validation (§7, eight boundaries). **Behaviour: structural and boundary validation at the ratification gate.**
- **No-new-verdict discipline** (§9, L175–176): "No new architecture verdict is provided. The PASS verdict already exists (ADR-0105-AMENDMENT-REVIEW.md)." **Behaviour: verdict non-duplication across lifecycle artefacts (new).**
- Post-ratification actions prepared and executed under act §10, enumerated including the Filed footer (ADR-E) and the act filing itself ("File Authority Disposition (AD-ADR-0105-RATIFICATION-01, filed within ADR-0105-RATIFICATION/ per act §9)", L167). **Behaviour: effects gated on the authority act; act-filing action now enumerated among the effects.**
- Ratification scale "RATIFICATION PACKAGE READY" with supporting evidence and outcome statement (L178–199); discipline record (§10, L203–216). **Behaviour: readiness scale; discipline record.**

## Phase 5 — Ratification Act, Record and Effects (2026-10-27)

```text
Artefacts: ADR-0105-RATIFICATION/AD-ADR-0105-RATIFICATION-01.md   ← standalone authority act (new artefact class in this trail)
           ADR-0105-RATIFICATION/ADR-0105-RATIFICATION-RECORD.md
           ADR-0105-RATIFICATION/ADR-0105-RATIFICATION-CHECKLIST.md (executed)
Act:       AD-ADR-0105-RATIFICATION-01 (Status: ENACTED, 2026-10-27)
```

Key recorded facts:

- **Standalone authority-act file appears** (ACT L1–16): own disposition header block — "Authority Disposition / Status: ENACTED / Disposition ID: AD-ADR-0105-RATIFICATION-01 / Authority: figurativelycthulhu, Technical Lead / Date: 2026-10-27". **Behaviour: authority act as a dedicated, self-identifying artefact (new artefact class this trail).**
- Act §1 Determination enumerates its considered inputs — including the draft review, amendment review, ratification record, ratification checklist, and "The ratified architectural baseline" (L22–32). **Behaviour: authority determination with enumerated consideration basis; the authority's consideration includes the ratification record itself.**
- Act §2 Findings: the separations restated in the authority's own voice; amendment verification result recorded (zero missing/partial/contradictions); "no ratification blockers remain" (L55–98). **Behaviour: authority findings recording; upstream verification results restated under authority voice.**
- Act §3 Ratified Ownership: nine owned concepts enumerated in the act (L100–123). **Behaviour: ownership enumerated in the act itself.**
- Act §4 Accepted Handoffs: routed concerns from ADR-0103 and ADR-0104 accepted "without assuming ownership of predecessor concerns" (L125–153). **Behaviour: handoff acceptance in the act.**
- Act §5 Explicit Non-Ownership: full non-ownership list in the act; "Ownership remains with the governing ADRs" (L155–192). **Behaviour: non-ownership enumerated in the act.**
- **Act §6 Programme Effect** (L194–217): the architectural baseline composition enumerated as binding authority; "ADR-0106 is designated the next programme artefact." **Behaviour: programme-effect declaration and next-artefact designation performed by the authority act (new — programme sequencing moves into the act).**
- Act §7 Successor Routing: consume-not-re-litigate for ADR-0106 with an exception clause — "except where explicitly authorised by future authority disposition" (L219–236). **Behaviour: successor routing with authorised-exception mechanism recorded in the act.**
- Act §9 Record: "This authority disposition shall be filed within ADR-0105-RATIFICATION/ and referenced by the ADR-0105 ratification record." (L247–254). **Behaviour: act self-directs its own filing location and cross-referencing (new).**
- Act §10 Authorised Post-Ratification Actions: eight items enumerated — status flip, §1 disposition record, Filed footer (ADR-E, "including draft-review and amendment-review outcomes"), record completion, checklist completion, README update, single ratification commit (L256–314). **Behaviour: action authorisation enumerated in the act.**
- Act signature block: "ENACTED / figurativelycthulhu Technical Lead 2026-10-27" with a precedent-matching note referencing the act pattern of AD-ADR-0101 through 0104 (L316–321). **Behaviour: enactment signature; precedent-pattern declaration.**
- Ratification record: "prepared as determination text only and has since been ENACTED" — a **preparation/enactment split** for the determination itself (RR L10–12; §4 L208–257: "The prepared determination text below was accepted and enacted by the authority act"). **Behaviour: determination text prepared in the record and enacted by the act (division of labour between record and act).**
- Record Inputs Considered now includes an **evidence-review tier** (D1–D7) and the four predecessor acts (RR §2, L40–108); consumed baseline lists both the estate governance-ADR layer (ADR-0005/0010–0013/0020–0022/0007/0018/0054 Consumed; ADR-0019/0048 Clarified) and the plugin-architecture baseline (L93–108). **Behaviour: traceability chain extended with an evidence tier; dual-layer consumed baseline (estate ADRs + programme ADRs).**
- Record §4 Authority Determination records enactment metadata and the prepared/enacted determination (L210–216).
- Record §5 Ownership table with per-concept §-basis (L263–279), plus the provenance machinery/evaluation ownership distinction (L277–279). **Behaviour: ownership recording with per-concept basis; machinery-consumed vs evaluation-owned distinction.**
- Record §6 Explicit Non-Ownership per ADR subsection + **Separately Preserved Positions** including the programme-level Open Questions Review ("follows after ADR-0106 ratification per commission §11 and is not part of ADR-0105", L364–366). **Behaviour: boundary recording; programme directive preserved in the authority record.**
- Record §7 **Accepted Handoffs tables with per-handoff acceptance status** (L372–395). **Behaviour: handoff recording as status-tabled acceptance (new table shape).**
- Record §8 Successor Relationships: ADR-0106 query-surface handoffs enumerated (L399–416). **Behaviour: per-successor handoff recording (recurs).**
- Record §9 Ratification Outcome: enacted, with the seven executed post-ratification actions check-listed (L420–435). **Behaviour: effect execution enumeration.**
- Record §10 Discipline record, including "No new architecture verdict issued (PASS verdict already exists)" (L439–454). **Behaviour: discipline record with verdict non-duplication.**

---

# 3. Governance Behaviours Catalogue

Behaviours observed in this trail, catalogued for later cross-trail pattern analysis. Each is a **recorded observation, not an evaluated pattern**.

| ID | Behaviour | Phases | Key Citations |
|---|---|---|---|
| GB-0105-01 | Artefact-role declaration | 0 | SU L3, L16–22 |
| GB-0105-02 | Shared understanding formed before decision creation | 0, 2 | SU (whole); DR L24 |
| GB-0105-03 | Rejection recording (R1–R5) | 0 | SU §16 |
| GB-0105-04 | Separation determination (four concepts, not collapsed) | 0 | SU §2 L54–74 |
| GB-0105-05 | Scope self-limitation against the governance domain itself | 0 | SU L46 |
| GB-0105-06 | Position-strength labelling | 0 | SU §3.2, §3.3, §6.2–§6.4, §7.2, §7.3, §8.2, §9.1, §10.2, §13.2 |
| GB-0105-07 | Leaning with reserved selection (no mechanism/algorithm/model adopted) | 0 | SU §6.2 L325; §8.3 L529; §13.1 L709; §14.2 L761 |
| GB-0105-08 | Future-governance reservation with ownership anticipation ("Likely GOV-owned concern") | 0 | SU OQ-3 L911; OQ-4 L915–920 |
| GB-0105-09 | Managed uncertainty (DQ-1…DQ-7; OQ-1…OQ-4) | 0 | SU §17, §18 |
| GB-0105-10 | Discussion sequencing | 0 | SU L964–966 |
| GB-0105-11 | Commission recording with predecessor-act basis (four acts) and identifier-gap handling | 1–5 | CR L5–6; RR L72–77 |
| GB-0105-12 | Authority-basis staleness drift recorded with precedence resolution (enacted act supersedes) | 1 | CR L5; §4 L98–101 |
| GB-0105-13 | Acceptance gate before drafting | 1 | CR L15, §4 |
| GB-0105-14 | Commission input verification (eleven ratified ADRs, tabled) | 1 | CR §2.1 L21–33 |
| GB-0105-15 | Absence-of-drift recorded as an explicit verification result | 1 | CR L43, L49 |
| GB-0105-16 | Predecessor-artefact portfolio inventory with non-reopen declaration | 1 | CR §2.4 L53 |
| GB-0105-17 | Pre-anchored boundary verification (four-deep) | 1 | CR §3 L59–63 |
| GB-0105-18 | Prospective review-objective recording at acceptance (foundation-vs-policy check routed forward) | 1 | CR L65 |
| GB-0105-19 | Contamination-prevention rationale recorded at acceptance (forward concerns) | 1 | CR L67 |
| GB-0105-20 | Programme-level directive captured and preserved outside ADR scope | 1, 5 | CR L69; RR L364–366 |
| GB-0105-21 | Standing-constraint carry-forward (Integrity ≠ Identity within ADR-0100 A5) | 1 | CR L71 |
| GB-0105-22 | Routed-concern inventory with explicit non-routing declarations | 1 | CR L73 |
| GB-0105-23 | Estate-alignment anticipation routed forward to review | 1 | CR L75 |
| GB-0105-24 | Formal acceptance artefact with drift-posture summary | 1 | CR §4 L77–104 |
| GB-0105-25 | Drafting-provenance separation; draft-absence anchor; numbering validation | 1 | CR L108–110 |
| GB-0105-26 | Pipeline anticipation | 1 | CR L112–126 |
| GB-0105-27 | Constraint carry-forward (fifteen constraints) | 1 | CR L128–142 |
| GB-0105-28 | Preconditions verification (provenance via git untracked; uniqueness; self-reported status) | 2 | DR L11–18 |
| GB-0105-29 | Review-as-challenge with cross-trail pattern invocation as review method | 2 | DR L26–32 |
| GB-0105-30 | Commission-mandated-section-absence finding (silent non-recording class) | 2 | DR MD-1 L70 |
| GB-0105-31 | Silent-divergence detection against estate governance-domain ADRs | 2 | DR E-4 L60 |
| GB-0105-32 | Upstream-position preservation review (non-ratified determinations flagged ratification-material) | 2 | DR MD-2…MD-6 L72–80 |
| GB-0105-33 | Fresh estate verification with conflict/alignment/gap triage | 2 | DR §3 E-1…E-6 |
| GB-0105-34 | Boundary validation per counterparty with negative-finding disposition | 2 | DR §5 L92–103 |
| GB-0105-35 | Classed amendment commissioning with per-amendment basis | 2 | DR §6 L107–127 |
| GB-0105-36 | Blocking-rationale class recorded (recordability gaps vs architectural defects) | 2 | DR L139 |
| GB-0105-37 | Amendment accounting with lettered-insertion convention and fidelity-to-upstream assertion | 3 | AM L12 |
| GB-0105-38 | Negative-scope assertion; status invariance | 3 | AM L12 |
| GB-0105-39 | Mechanical (grep-based) amendment-presence verification with line anchors | 3 | AM L40 |
| GB-0105-40 | Post-mutation contradiction sweep by recorded search | 3 | AM L14, L42 |
| GB-0105-41 | Inter-amendment coherence reasoning, enumerated | 3 | AM L42 |
| GB-0105-42 | Open-question register invariance under amendment | 3 | AM L44 |
| GB-0105-43 | Concern triage with deliberate-non-action rationale | 3 | AM §4 L48–55 |
| GB-0105-44 | Baseline re-validation after mutation with ownership-non-transfer statements | 3 | AM §5 L61–68 |
| GB-0105-45 | Act-scope separation; lifecycle next-step declaration | 3 | AM L78 |
| GB-0105-46 | Preparation/execution states co-recorded with evidence-time labelling | 4 | RC L4–15 |
| GB-0105-47 | Character-encoding fidelity caveat in verification evidence | 4 | RC L14–15 |
| GB-0105-48 | Multi-precedent anchoring (accumulating) | 4–5 | RC L8; RR L8 |
| GB-0105-49 | Contradiction sweep extended to the estate governance-ADR layer | 4 | RC §3 L48–63 |
| GB-0105-50 | Posture-level verification checklist | 4 | RC §3 L71–87 |
| GB-0105-51 | Independent re-verification sweep at the ratification gate (second sweep) | 4 | RC §6 L114–138 |
| GB-0105-52 | README insertion-point identification with index-boundary note | 4 | RC L97 |
| GB-0105-53 | Verdict non-duplication across lifecycle artefacts | 4, 5 | RC §9 L175–176; RR §10 L450–451 |
| GB-0105-54 | Effects gated on the authority act (act §10, eight items) | 5 | RC §8 L156–169; ACT §10 |
| GB-0105-55 | Act filing itself enumerated among post-ratification effects | 4, 5 | RC L167; ACT §9 |
| GB-0105-56 | Readiness scale with supporting evidence | 4 | RC §9 L178–199 |
| GB-0105-57 | Discipline record declared in artefacts | 4–5 | RC §10; RR §10 |
| GB-0105-58 | Standalone authority act as a self-identifying artefact | 5 | ACT L1–16 |
| GB-0105-59 | Authority determination with enumerated consideration basis (including the ratification record itself) | 5 | ACT §1 L22–32 |
| GB-0105-60 | Authority findings recording; upstream verification restated under authority voice | 5 | ACT §2 |
| GB-0105-61 | Ownership, handoffs and non-ownership enumerated in the act | 5 | ACT §3–§5 |
| GB-0105-62 | Programme-effect declaration and next-artefact designation in the act | 5 | ACT §6 L194–217 |
| GB-0105-63 | Successor routing with authorised-exception mechanism | 5 | ACT §7 L219–236 |
| GB-0105-64 | Act self-directs filing location and record cross-referencing | 5 | ACT §9 L247–254 |
| GB-0105-65 | Action authorisation enumerated in the act | 5 | ACT §10 L256–314 |
| GB-0105-66 | Enactment signature with precedent-pattern declaration | 5 | ACT L316–321 |
| GB-0105-67 | Determination preparation/enactment split (record prepares, act enacts) | 5 | RR L10–12; §4 L208–257 |
| GB-0105-68 | Traceability chain extended with an evidence tier (D1–D7) and four predecessor acts | 5 | RR §2 L40–108 |
| GB-0105-69 | Dual-layer consumed baseline (estate governance ADRs + programme ADRs) with Consumed/Clarified dispositions | 5 | RR §2 L93–108 |
| GB-0105-70 | Ownership recording with per-concept §-basis; machinery-consumed vs evaluation-owned distinction | 5 | RR §5 L263–279 |
| GB-0105-71 | Boundary recording (non-ownership per ADR; separately preserved positions incl. programme directive) | 5 | RR §6 L283–368 |
| GB-0105-72 | Handoff recording as status-tabled acceptance | 5 | RR §7 L372–395 |
| GB-0105-73 | Programme sequencing with per-successor handoff recording | 5 | RR §8 L399–416 |
| GB-0105-74 | Effect execution enumeration in the authority record | 5 | RR §9 L420–435 |

Legend: SU = Topic 4 Shared Understanding; CR = Commission Record; DR = Draft Review; AM = Amendment Review; RC = Ratification Checklist; RR = Ratification Record; ACT = AD-ADR-0105-RATIFICATION-01 (standalone authority act).

---

# 4. Hypothesis Encounter Record

Encounters only — **no hypothesis is asserted as proven**. Population: five trails (this trail fifth).

| Hypothesis | Encounter | Trail Evidence | Encounter Status |
|---|---|---|---|
| EH-01 Evidence Before Authority | Strong | SU preceded commissioning; eleven-input verification with explicit zero-drift verification (GB-0105-14…15); authority-basis drift recorded with precedence rule (GB-0105-12); act §1 enumerates considered inputs (GB-0105-59) | SUPPORTED IN TRAIL |
| EH-02 Independent Challenge Improves Governance | Strong | Five ratification-material gaps (GB-0105-29); commission-mandated section absence caught (GB-0105-30); thirteen-ADR estate divergence surfaced as the primary estate finding (GB-0105-31); independent ratification-gate sweep (GB-0105-51) | SUPPORTED IN TRAIL |
| EH-03 Amendment Packages Are First-Class Artefacts | Strong | Thirteen amendments classed (5+8), located, grep-verified (GB-0105-39); verified twice (AM + RC sweep, zero missing/partial) | SUPPORTED IN TRAIL |
| EH-04 Ratification Is Distinct From Draft Approval | Strong | Status Draft through amendment PASS (AM L12, L78); preparation-without-mutation (RC §10); determination preparation/enactment split (GB-0105-67); effects gated on act §10 (GB-0105-54) | SUPPORTED IN TRAIL |
| EH-05 Open Questions Are Governance Assets | Strong | OQ-1…OQ-7 untouched; §21A recorded-not-adopted; OQ register invariance under amendment (GB-0105-42); programme-level Open Questions Review preserved in the authority record (GB-0105-20); forward concerns recorded-not-adopted per FA boundary | SUPPORTED IN TRAIL |
| EH-06 Programme Governance Emerges Above ADR Governance | Strong | Four predecessor acts as authority basis (CR L6); pre-anchor verification four-deep (GB-0105-17); act §6 programme effect and next-artefact designation (GB-0105-62); commission §11 programme directive preserved (GB-0105-20) | SUPPORTED IN TRAIL |
| EH-07 State Isolation Is A Governance Concern | Not exercised | The ADR-0105 trail is ECOS-internal; no state-isolation behaviour observed in this trail. Encounter: NONE | NOT ENCOUNTERED |

---

# 5. Cross-Trail Observations (CT register — encounters only, not analysed)

CT-01…CT-07 defined entering ADR-0102; CT-08…CT-12 entering ADR-0103; CT-13…CT-18 entering ADR-0104; CT-19…CT-26 entering ADR-0105 (standalone authority-act governance and associated traceability/authority-expression/artefact-separation changes). Encounters recorded when observed; **no CT item is evaluated here**.

| CT | Question | Encounter in this trail | Citations |
|---|---|---|---|
| CT-01 | Was the drafting commission gap corrected? | YES — formal ACCEPTED gate, eleven-input verification table, zero-drift verification recorded | CR L15, §2, §4 |
| CT-02 | Were amendment packages treated as first-class artefacts again? | YES — thirteen amendments classed (5 material + 8 clarification), loci evidenced, grep-verified | DR §6; AM §2; RC §6 |
| CT-03 | Did amendment verification still occur? | YES — amendment review verification (incl. structural grep and contradiction grep) plus independent ratification-checklist sweep, both clean | AM §3; RC §6 |
| CT-04 | Did any amendment non-application event recur? | NO — 13/13 applied; zero missing, zero partial, zero contradictions | AM L14, L40; RC L136–138 |
| CT-05 | Did authority acts become more explicit? | OBSERVED — materially more explicit this trail: the act is now a standalone self-identifying artefact with Status: ENACTED header, disposition ID, authority name/role, date, enumerated determination basis, findings, signature block, and precedent-pattern note (see CT-19…CT-23) | ACT L1–16, §1–§2, L316–321 |
| CT-06 | Did traceability deepen or remain stable? | OBSERVED — deepened: the record's Inputs Considered adds an evidence tier (D1–D7) and four predecessor acts; consumed baseline is now dual-layer (estate governance ADRs + programme ADRs); the act enumerates its own consideration basis | RR §2; ACT §1 |
| CT-07 | Did any entirely new governance artefact appear? | YES — the standalone authority-act file (`AD-ADR-0105-RATIFICATION-01.md`) appears in this trail; the ratification package is now a three-artefact set (checklist, record, act) plus the two drafting-phase artefacts. Per the evidence inventory, standalone act files exist only for ADR-0105/0106 (cross-trail comparison with ADR-0101's act form is later-stage work) | Trail artefact inventory; ACT whole |
| CT-08 | Does acceptance-gated drafting recur? | YES — "drafting is gated… No ADR-0105 draft has been produced by the executor"; formal ACCEPTED block | CR L15, §4 |
| CT-09 | Does draft-provenance verification recur? | YES — draft untracked at HEAD `4dfebf66`, "confirming it was manually added after the last commit"; self-reported status check added | DR L13–16 |
| CT-10 | Does authority-drift detection recur? | YES — E-4 silent-divergence risk against thirteen estate governance-domain ADRs (the primary estate finding, resolved by A-1 §18C); MD-1 silent non-recording of the commission-mandated forward-concerns section (resolved by A-2); a new drift class also appears at commission level: authority-basis staleness (CT-05-adjacent, recorded with precedence rule) | CR L5; DR E-4 L60, MD-1 L70; AM §2 A-1, A-2 |
| CT-11 | Does dual amendment verification recur? | YES — amendment review verification + ratification-checklist sweep, both clean | AM §3; RC §6 |
| CT-12 | Is lifecycle variation increasing or decreasing? | OBSERVED (descriptive only) — the commission's anticipated pipeline again names "Final validation" (CR L123) and the amendment review again declares it as the next lifecycle step ("final validation and ratification-package preparation when commissioned", AM L78); again no separately commissioned final-validation review was executed (fourth consecutive trail) | CR L112–126; AM L78 |
| CT-13 | Does per-section upstream-consumption mapping recur? | YES — record §3 ratification basis maps SU determinations and predecessor sections to ADR consumption at §-level; §18C per-ADR relationships | RR §3; DR L42 |
| CT-14 | Do per-successor handoff tables recur? | YES — record §8 successor relationships (ADR-0106 handoffs) continues the table form | RR §8 |
| CT-15 | Does anticipated/executed lifecycle divergence recur? | YES — "Final validation" anticipated (CR L123), not executed as a distinct act (AM L78 names it as still-ahead) | CR L112–126; AM L78 |
| CT-16 | Does structural verification after mutation recur? | YES — lettered-insertion convention check, cross-reference resolution, OQ coherence, duplicate check, contradiction grep | AM §3 |
| CT-17 | Do authority records continue to deepen traceability? | OBSERVED — ownership with per-concept §-basis table; handoff tables with acceptance status; dual-layer consumed baseline; act consideration basis enumerated | RR §5, §7, §2; ACT §1 |
| CT-18 | Do any governance controls disappear? | NO — all prior control families present; one control **specialised**: the ratification checklist issues no new architecture verdict ("The PASS verdict already exists", RC §9) — verdict non-duplication replaces any duplicated verdict authority; drift recording itself was exercised negatively (zero-drift cycle explicitly recorded) | RC §9; CR L43, L49 |
| CT-19 | Does a standalone authority-act file appear? | YES — first standalone act file in the reviewed trail series: `AD-ADR-0105-RATIFICATION-01.md` filed within `ADR-0105-RATIFICATION/`, self-identifying (Authority Disposition, Status: ENACTED, disposition ID, authority, date) | ACT whole; L1–16 |
| CT-20 | If present, what governance responsibilities move from the ratification record into the act? | OBSERVED (responsibilities carried in the act): determination and findings (ACT §1–§2); ratified ownership list (§3); accepted handoffs (§4); explicit non-ownership (§5); programme effect — baseline composition and next-artefact designation (§6); successor routing with exception clause (§7); own filing instruction (§9); authorisation of all post-ratification actions (§10). The record retains identification, inputs, ratification basis, the prepared determination text (enacted by the act), ownership/non-ownership/handoff tables, successor relationships, outcome and discipline record | ACT §1–§10; RR §1–§10 |
| CT-21 | Does authority become materially more explicit when separated into a dedicated artefact? | OBSERVED — the act states Status: ENACTED in its own header; enumerates what the authority considered (including the ratification record itself); restates separations, amendment verification results, and blocker status in the authority's own voice; carries an enactment signature and a precedent-pattern declaration; self-directs its filing and cross-referencing | ACT L1–16, §1–§2, §9, L316–321 |
| CT-22 | Does separation of Review / Ratification Record / Authority Act increase traceability? | OBSERVED — the three artefacts now cross-reference by ID and §: record cites the act by ID and §10 (RR L6, L210); checklist executed "under AD-ADR-0105-RATIFICATION-01 §10 (Status: ENACTED)" (RC L6); act §9 directs its own filing "and referenced by the ADR-0105 ratification record"; act §1 considers the record and checklist. Each artefact's role is separately identifiable | RC L6; RR L6; ACT §1, §9 |
| CT-23 | Are governance behaviours previously embedded now extracted into specialised artefacts? | OBSERVED — extraction candidates recorded: determination-making (prepared in record, enacted in act — GB-0105-67); ownership/handoff/non-ownership declaration (now in act §3–§5 in the authority's voice, mirrored as tables in the record); programme sequencing (act §6 next-artefact designation); action authorisation (act §10). Whether these constitute extraction or duplication of previously-embedded act content is a later-stage question | ACT §3–§7, §10; RR §4–§7 |
| CT-24 | Does ownership governance deepen further (trust, provenance, authority, constitutional boundaries)? | OBSERVED — nine owned concepts with per-concept §-basis (RR §5); machinery-consumed vs evaluation-owned distinction for provenance (RR L277–279); handoff acceptance status-tabled (RR §7); the ADR consumes/clarifies thirteen prior governance-domain ADRs (§18C; RR §2) — governance-domain ownership layering is now recorded; separately preserved positions include a programme-level governance review | RR §5–§7; CR L75; AM §2 A-1 |
| CT-25 | Does governance begin to reference governance itself as a managed concern? | OBSERVED — the trail's subject matter is governance architecture (trust/integrity/governance surfaces); the ADR records prior governance-domain ADRs as Consumed/Clarified (governance governing prior governance artefacts); the commission's Forward Architectural Concerns mechanism records future governance policy as managed-but-unresolved (§21A recorded-not-adopted); SU OQ-4 anticipates GOV-owned concern; the commission §11 programme-level Open Questions Review manages remaining governance questions as a portfolio item | DR E-4; AM §2 A-1, A-2; CR L67, L69; SU OQ-4 |
| CT-26 | Does the programme exhibit signs of governance portfolio management rather than ADR-local management? | OBSERVED — act §6 declares the architectural baseline composition and designates the next programme artefact (programme sequencing by authority act); commission §2.4 inventories predecessor ratification directories with a non-reopen declaration; commission §11 establishes a programme-level Post-ADR-0106 Open Questions Review (collected, deduplicated, successor-candidates identified) preserved through the authority record; the ratification act authorises programme-wide effects (README, single ratification commit) | ACT §6, §10; CR §2.4, L69; RR L364–366 |

---

# 6. Trail-Level Observations (inventory of irregularities, for later pattern analysis)

Recorded without evaluation:

1. **Commission identifier absence recurs.** Fifth consecutive trail with chat-direction commissions and no minted AD- ID for the commission; gap recorded each time (CR L5). Cross-trail frequency now five of five. Note: the ratification act *does* carry a disposition ID (AD-ADR-0105-RATIFICATION-01) — the identifier gap is commission-stage-specific.
2. **Authority-basis staleness drift — new drift class.** The commission header referenced the ADR-0104 *package-preparation* state while the ratification act was already ENACTED at receipt; recorded as drift with a precedence resolution ("the ratification act is already enacted and supersedes. Recorded drift; not a blocker", CR L5; restated in the acceptance block L98–101). First recorded instance of stale cross-artefact authority references in the trail series.
3. **Zero-drift input cycle.** First cycle with no filename drift and no topic-numbering drift; the absence was explicitly recorded as a verification result, including the inverse-relationship note to the ADR-0104 cycle (CR L43, L49). The ADR-0006 status-labelling side observation, recurring in ADR-0104's trail, did not recur here; ADR-0006 appears instead as a relationship gap (MD-9), resolved by A-11 (§18D).
4. **Anticipated pipeline vs executed lifecycle divergence recurs.** Fourth consecutive trail: "Final validation" anticipated in the commission pipeline (CR L123) and named as a next step by the amendment review (AM L78); no separately commissioned final-validation review executed. (Feeds CT-12/CT-15.)
5. **Estate governance-ADR silence — the primary estate finding.** The draft was silent on thirteen ratified ADRs in its own subject domain (E-4, DR L60); corrected by A-1's §18C with per-ADR Consumed/Clarified dispositions. The programme's governance layer now explicitly governs over earlier governance-domain artefacts — recorded as an encounter, not evaluated.
6. **Standalone authority act appears.** First standalone act file in the reviewed trail series (see CT-19…CT-23). The act, record and checklist now form a three-artefact ratification package with cross-referencing in all directions.
7. **Amendment volume.** +380 lines on a 777-line draft (AM L5) — smaller than ADR-0104's +526; thirteen amendments within precedent (15/12/13/15/13 across 0101–0105). Size observation only.
8. **Verification-evidence fidelity caveats appear.** The checklist records a character-encoding caveat (U+2011 non-breaking hyphens in ADR tokens, RC L14–15) and the amendment review uses structural grep as its presence-verification mechanism (AM L40) — verification method evidence becomes more explicit this trail.
9. **Programme-level directive carried outside ADR scope.** Commission §11's Post-ADR-0106 Open Questions Review was recorded at acceptance ("Recorded so it is not lost", CR L69) and preserved through the amendment review, the ratification record's preserved positions (RR L364–366), and the forward-concerns section linkage (AM §2 A-2) — a directive belonging to no single ADR yet never dropped.

---

# 7. Boundary Compliance

- No governance standard defined. No governance model defined. No review taxonomy defined. No authority model defined. No governance ADR proposed.
- Hypotheses remain unproven; encounter statuses are trail-local.
- CT register records encounters only; no CT item is analysed. CT-19…CT-26 record encounters of the standalone-act introduction without evaluating whether the separation is beneficial.
- No evidence artefact was modified; all citations are read-only references.
- Behaviours catalogued only (Section 3); evaluation of necessity, essentiality, and standardisation candidacy belongs to later FM-M4 stages per the Evidence → Analysis → Model → Recommendation discipline.

```text
FM-M4
STATE = OPEN

Stage:
Governance Evidence Review — ADR-0105 trail COMPLETE

Trails Reviewed: 5 of 6 (ADR-0101, ADR-0102, ADR-0103, ADR-0104, ADR-0105)

Next:
ADR-0106 evidence trail (chronological reconstruction, same method)
— final trail before cross-trail analysis
```

---

End of Evidence Review