# PROJECT-ROADMAP-INTEGRATION-PROPOSAL

**Status:** ANALYSIS AND RECOMMENDATION ONLY — NOT ADOPTED
**Nature:** Integration-design exercise. This artefact proposes; it does not authorise.
**Non-goals honoured:** No skill files modified. No FM records created. No governance proposals opened. No methodology changes adopted.
**Dating caveat:** All dates in this document carry the FM-10 dating-uncertainty caveat.
**Sources of record:** `.fugue/project-roadmap.md`; `.agents/skills/fugue-governance/SKILL.md`; the five programme-governance skills at their current versions (`fugue-initialise` v1.1; `programme-open` v0.1 Draft; `fugue-programme-determine` v0.1-derivative; `readiness-determine` v0.1 Draft; `programme-close` v0.1 Draft).
**Prior-findings posture:** The review findings R0–R5 and D1–D4 are treated as candidate material only. Each is validated, challenged, and where warranted rejected or revised (see §5 and §10).

---

# 1. Executive Summary

**Verdict:** project-roadmap should be integrated as a first-class Fugue artefact. The smallest coherent integration model is:

- **One new record class** — *Project Artefacts* — added to the Governance Core (narrower than the prior review proposed; see §3).
- **One birth owner** — `fugue-initialise` generates the roadmap and registers it in config (Mandatory).
- **One reconciliation owner** — `programme-close` reconciles the roadmap at close (Mandatory; the keystone).
- **Four consumption disambiguations** — one read-only integration point each in `programme-open`, `fugue-programme-determine`, `readiness-determine` (Mandatory/Conditional), plus non-goal hygiene lines.
- **Zero new mutation points beyond programme-close.** Open-time status reflection is **rejected** (Option A adopted; this reverses the prior review's lean toward limited status reflection — see §6).

Everything else from the prior review is Recommended or Optional, not part of the minimum set. The guiding principle throughout: **the roadmap bends to programme records; programme records never bend to the roadmap; nothing mutates the roadmap except birth, reconciliation-at-close, and ratified addendum.**

**Key reversal from the prior review (recorded for honesty):** the prior review leaned toward Option B (open-time status reflection). This proposal rejects that after analysis: a status field written at open duplicates state that `programme-map.md` already authoritatively holds, and normalising "skills edit the roadmap" erodes the artefact's defining property — that it is positioning, not state (roadmap §2; §6 of this document).

**Confidence:** HIGH (85) for the record-class gap and reconciliation-ownership conclusions (directly verifiable from core §8 and roadmap §13). MEDIUM (60) for adoption-order and tiering judgments, which are inherently evaluative.

---

# 2. Project-Roadmap Position Within Fugue

*(Required Analysis Part 1 — is project-roadmap a first-class Fugue artefact?)*

## 2.1 The current classification gap

The Governance Core recognises four record classes (core §8, `fugue-governance/SKILL.md` L264–287):

| Class | Location | Authority | Mutability |
|---|---|---|---|
| Working State | `.fugue/state/` | None (staging, machine-consumable "where are we now") | Mutable by Fugue skills |
| Programme Records | History root, `docs/` | Authoritative record of programme evolution | Mutable only while tranche open |
| Ratified Records | Programme-record locations of closed tranches | Authoritative and final | Protected |
| Archived Records | `archive/` | Legacy | Always protected |

`.fugue/project-roadmap.md` fits **none** of these:

- **Not Working State** — it is durable and cross-programme, not staging, not machine-consumable current-state.
- **Not a Programme Record** — it records no programme's evolution; it is not tranche-scoped and lives outside the history root (core §9, L300–304: "Never place a record where its owning tranche is ambiguous").
- **Not Ratified** — it is intentionally mutable by design (roadmap §2, L25–33).
- **Not Archived** — it is active positioning, not legacy.

Meanwhile the artefact's own §13 assigns obligations to skills: reconciliation at programme-close (item 4), contradiction-first-class handling (item 5), addendum-only amendment outside close (items 1–3). §7.2 assigns divergence resolution to the ECOS Readiness Determination stage. §14 makes three skill-facing recommendations.

## 2.2 The three available postures

1. **Formalise** — recognise the artefact and implement its lifecycle in the skills. Cost: methodology surface grows. Benefit: the artefact's self-described lifecycle becomes real; consumption and reconciliation get owners; the class of problems HITL-3 paid for (late roadmap supersession correction — roadmap §14 Finding 3, citing determination Part 2) becomes systematic.
2. **Demote** — declare the roadmap ordinary documentation, and strip its skill-facing obligations (§13 items 4–5, §7.2 venue assignment) from the artefact. Cost: the artefact loses its sustainability mechanism; reconciliation becomes ad hoc again — the exact failure mode the reconstruction documented. Benefit: zero methodology change.
3. **Limbo (status quo)** — leave the artefact unclassified while skills half-trust it. Cost: worst of both. Skills that consume it do so without mandate or precedence rules; §13's assigned obligations have no owner; mutation by any skill would violate core §10's mandate-bounded rule silently. This is shadow governance — an artefact that carries governance-shaped obligations without governance-shaped recognition.

## 2.3 Conclusion

**Required.** The roadmap already carries governance-shaped obligations (§13) and governance-shaped assignments (§7.2). Fugue's governance-consistency principle leaves two honest options: formalise the artefact, or demote it and strip its obligations. Demotion is available but self-defeating — it discards the reconciliation model that makes the artefact sustainable, and the reconstruction evidence shows ad hoc roadmap maintenance demonstrably failed (§14 Finding 3). Formalisation is the smaller honest change.

**What "first-class" means concretely** (the four properties formalisation must deliver):

1. A recognised record class (§3 below).
2. An owned lifecycle — named skill per lifecycle stage (§4).
3. A resolved reference path — config-registered, never hard-coded (core §7 resolution-rule pattern, L241–262).
4. A precedence rule — programme records > project roadmap; the roadmap binds nothing (already stated at roadmap §2 L47; must be codified in the core, not just in the artefact).

---

# 3. Record-Class Recommendation

*(Required Analysis Part 2 — should a "Project Artefacts" class exist?)*

## 3.1 Recommendation: yes, but narrowly

Add a fifth class to core §8:

| Class | Location | Authority | Mutability |
|---|---|---|---|
| **Project Artefacts** | `.fugue/` root (project-level durable artefacts) | **None.** Context and positioning only. Never authoritative. Never a contract. Never approves work. | Mutable only through the artefact's owning mechanism, with user approval for substantive amendments. |

**First member:** `project-roadmap.md`. **Pattern precedent:** `codebase-guide.md`, `repository-map.md`, and `fugue-config.yaml` already de facto follow this shape — durable, `.fugue/`-rooted, each with an owning skill, each updated only with proposed changes presented first (`fugue-initialise` L109). The class formalises a pattern the methodology already exhibits; it does not invent one.

## 3.2 Rationale

- A class of "durable, non-authoritative, project-level artefacts" is a real category the current model cannot express. Forcing the roadmap into an existing class blurs it — which core §8 explicitly forbids ("Every artefact… belongs to exactly one class. Never blur them.").
- The class definition carries the artefact's §2 rules into the methodology floor, so every skill inherits them without restatement (Governance Core is the floor: §11, L330–338).
- Without a class, precedence questions ("roadmap vs programme record") are answerable only from the artefact's own text — self-referential and unenforceable.

## 3.3 Relationship to existing classes

| Question | Project Artefacts | Working State | Programme Records |
|---|---|---|---|
| Answers | "Where is the project positioned / headed?" | "Where are we now?" | "What happened and why?" |
| Scope | Whole project, cross-programme | Current session/tranche | One programme/tranche |
| Authority | None | None (staging) | Authoritative |
| Durable? | Yes | No — staging | Yes |
| Mutated by | Owning mechanism only | Fugue skills | Owning tranche while open |

**Precedence (new core rule):** Programme Records > Project Artefacts > nothing. A Project Artefact never overrides a programme record; where they disagree, the disagreement is surfaced in the contradiction format (core §5, L206–218), never silently resolved.

## 3.4 Scope discipline (anti-bloat guard)

The class must not become a dumping ground. Rules: membership requires (a) `.fugue/`-root location, (b) a named owning mechanism, (c) explicit non-authority. Reclassifying the existing guide/map/config trio is **Optional** (one table row; zero behavioural change) and may be deferred.

**Verdict on prior finding R0:** accepted, **narrowed** — same class, tighter definition, explicit scope guard.

---

# 4. Lifecycle Ownership Model

*(Required Analysis Part 3)*

| Stage | Responsible | Required inputs | Required outputs | Mutation authority |
|---|---|---|---|---|
| **Creation** | `fugue-initialise` (new projects); user-directed reconstruction exercise (existing projects, as happened for Chorais) | Repository discovery; user interview (incl. roadmap question); legacy discovery where adopted | `.fugue/project-roadmap.md` first generation; config registration; declination record if declined | `fugue-initialise` creates only if absent; never overwrites (core §10) |
| **Consumption** | `programme-open`; `fugue-programme-determine`; `readiness-determine` (and, noted out of scope: `fugue-startup`, `fugue-tranche-open`) | The roadmap (config-resolved); programme records for verification | Roadmap-informed inputs/outputs within each skill's existing artefacts — every item cited and stamped positioning-derived | **None.** Read-only. Absence-tolerant everywhere. |
| **Validation** | No dedicated owner — deliberately. Structural integrity: birth checklist (`fugue-initialise`); factual validation: reconciliation (`programme-close`); any consumer detecting structural damage reports it, never repairs it | — | Consumer reports; close-time reconciliation findings | None (reports only) |
| **Reconciliation** | `programme-close` — the sole reconciliation owner (roadmap §13 item 4) | Programme determination (incl. Roadmap Delta if adopted); closure record inputs; debt state; successor record; charter/completion model (intent baseline); current roadmap | Roadmap reconciliation record (programme-history/); edit manifest; applied amendments; routed divergences | Sanctioned reconciliation amendments, user/authority approved |
| **Amendment (outside close)** | No skill — user/authority-driven ratified addendum | Evidence necessitating the amendment | Ratified addendum + application record (manifest-and-verify) | Recorded authority + user approval |

**Design principle this model enforces — the single-mutation-point rule:** between birth and close, nothing writes to the roadmap. Staleness within a programme is accepted by design and made explicit (§6). This keeps the artefact out of the operational-state business entirely.

---

# 5. Skill Impact Assessment

*(Required Analysis Part 4)*

**Tier definitions.**
**Mandatory** — required for the minimum coherent integration; omitting it leaves the lifecycle broken.
**Conditional-Mandatory** — mandatory when a stated condition holds; otherwise Recommended.
**Recommended** — high value; adopt in a second wave.
**Optional** — nice-to-have; defer freely.
**Not Needed** — no justification exists.

## 5.1 `fugue-initialise` (v1.1) — **Mandatory** (birth), **Recommended** (legacy discovery)

| # | Change | Tier | Purpose | Expected benefit | Risk introduced |
|---|---|---|---|---|---|
| R1-a | Generate `.fugue/project-roadmap.md` as a fourth required output: 13-section skeleton with the §13 governance-rules block embedded verbatim; historical sections marked "no records located — to be populated"; evidence disciplines applied from birth (roadmap §14 Finding 4). Existing artefact → propose changes, never overwrite (mirrors L109). Register path in `fugue-config.yaml` (L548–615). Interview question: existing roadmap? generate/maintain? Declination recorded, not silent (L187+ interview; core Principle 2). Add checklist items (L619+). | **Mandatory** | Gives the artefact a birth owner; creation stops being an archaeology exercise | Every new adoption starts positioned; the HITL-3 lesson — reconstruction "pays at every governance pass" (roadmap §14 Finding 1) — is prepaid | Skeleton roadmaps could be mistaken for strategic content. Mitigation: template marks unpopulated sections explicitly; §2 rules embedded at birth |
| R1-b | Legacy programme discovery phase: mine git history, ADRs, docs, release records; write `.fugue/history/pre-fugue/`; fallback `LEGACY/` where decomposition fails; confidence-gated (no phase asserted without records) | **Recommended** | Feeds §3/§4 honestly for projects with pre-Fugue history | Dissolves the A–G UNKNOWN class of blindness at birth (roadmap §14 Finding 2, three incidents cited) | Expensive on legacy-heavy repos; misclassification risk. Mitigation: confidence gating + LEGACY fallback + user confirmation gate |

## 5.2 `programme-open` (v0.1 Draft) — **Mandatory** (load), **Recommended** (identity check)

| # | Change | Tier | Purpose | Expected benefit | Risk introduced |
|---|---|---|---|---|---|
| R2-a | Phase 1 (L126–143): load the project roadmap when present (config-resolved, absence-tolerant). Phase 2 (L146–171): rename the existing scan item "roadmaps" (L158) to "roadmap instruments (history root) **and the project roadmap**"; seed `programme-inputs.md` from the roadmap's positioning for this identity — every item cited and stamped positioning-derived | **Mandatory** | Removes today's ambiguity (the word "roadmaps" currently means only history-root instruments) and makes inheritance explicit | Programme opens consume positioning intentionally rather than by accident | Positioning items mistaken for obligations. Mitigation: positioning-derived stamp; charter confirms-or-amends (roadmap §9) |
| R2-b | Phase 4 identity check (L224–230): compare the opening programme against roadmap §8 identities — match / unanticipated / roadmap-divergence-touching-this-programme; surface in interview and record in `programme-open-report.md` (Phase 10, L482–499) as "Roadmap alignment" | **Recommended** | Prevents incoherent opens; unanticipated programmes are surfaced as divergences, not errors | The §7.2 pattern (divergence surfaced, not silently adopted) applies at open time | Interview lengthens slightly. Minimal |
| — | Open-time status reflection | **Rejected** | — | — | — |

**Verdict on prior finding R2:** R2.1/R2.2 accepted (tiered Mandatory); R2.3/R2.5 accepted (tiered Recommended, merged as R2-b); **R2.4 rejected** — see §6.

## 5.3 `fugue-programme-determine` — **Mandatory** (naming + hygiene), **Recommended** (Roadmap Delta)

| # | Change | Tier | Purpose | Expected benefit | Risk introduced |
|---|---|---|---|---|---|
| R3-a | Required Inputs (L113–137): explicitly name `.fugue/project-roadmap.md` alongside the ambiguous "Roadmaps" entry (L122). Non-Goals (L438–452): add "amend the project roadmap" | **Mandatory** | One-line disambiguation + mandate hygiene | Determination measures reality against the full intent record, not just programme-level intent | None material |
| R3-b | New output: **Roadmap Delta** — anticipated vs executed, classified in the roadmap's own amendment vocabulary (additions/removals/mergers/splits/reordering, §2 L35–43) | **Recommended** | Gives close-time reconciliation its evidence ready-made (stage-sequenced consumption — the pattern the closure record validates) instead of archaeological re-derivation | Directly addresses the recorded failure: N/O executed under scopes "different from every prior roadmap", corrected only by a late addendum (roadmap §14 Finding 3) | Determination output grows. Mitigation: delta is a table, not prose; fallback exists (close derives it) |
| R3-c | Part 9 "Successor Programme Readiness" (L282–293): state whether evidence supports/amends/contradicts roadmap positioning of successors | **Recommended** | Positions the successor stage honestly | Successor readiness discussion starts from evidence, not stale positioning | None material |

**Verdict on prior finding R3:** R3.1/R3.4 accepted (Mandatory, as R3-a); R3.2/R3.3 accepted but demoted to Recommended (R3-b/R3-c) — the integration stays coherent without them; reconciliation quality degrades gracefully, not structurally.

## 5.4 `readiness-determine` (v0.1 Draft) — **Conditional-Mandatory**

| # | Change | Tier | Purpose | Expected benefit | Risk introduced |
|---|---|---|---|---|---|
| R4-a | Inputs (L72–109): add the roadmap as target-state **context** — anticipated sequence (§7), identity entry (§8), positioning (§9). Phase 2 Target-State Model (L124–137) may use positioning as candidate expectations, labelled positioning-derived until charter-confirmed | **Conditional-Mandatory** — mandatory when the roadmap exists and records open divergences or assumptions touching the target state; otherwise Recommended | The roadmap §7.2 explicitly names this skill as the divergence venue ("belongs to the ECOS Readiness Determination and charter-approval stage") | The declared target state is tested against recorded strategic expectations before authority decides | Positioning mistaken for entry criteria. Mitigation: positioning-derived labels; the skill's no-authority-act principle unchanged |
| R4-b | Consult roadmap §11 assumptions and §12 uncertainties touching the target state; open divergences requiring authority decisions go into `readiness-authority-brief.md` "Authority Decisions Required" (L246–254) | **Conditional-Mandatory** (same condition) | Gives divergences a resolution venue *before* charter approval — the only stage where that is possible; close-time is too late | Unblocks the live case: the HITL-4 retention question must resolve before ECOS charter approval | Authority brief grows. Minimal and appropriate — decision support is this skill's purpose |

**Verdict on prior finding R4:** accepted, retiered from Recommended to Conditional-Mandatory — the condition is satisfied for Chorais today (§7.2, §11 assumption 4, §12 U1), and without it the divergence has no pre-charter venue.

## 5.5 `programme-close` (v0.1 Draft) — **Mandatory** (the keystone)

| # | Change | Tier | Purpose | Expected benefit | Risk introduced |
|---|---|---|---|---|---|
| R5 | Add precondition/checklist item (L107–212): roadmap exists → reconciliation in scope; absent → "no project roadmap; reconciliation skipped" recorded, never silent. New phase **Roadmap Reconciliation** implementing §13: compare recorded outputs vs roadmap positioning (§5, §7–§10) using determination output; produce a reconciliation record in `programme-history/`; apply amendments via edit manifest + post-application verification; route unresolved divergences; update §12 uncertainties. Closure record (Phase 6, L423–487) gains "Roadmap reconciliation result"; close report (L513–529) reports the outcome; state the authority direction: the roadmap bends to records, never the reverse | **Mandatory** | Implements §13 item 4 and roadmap §14 Finding 3 — gives the reconciliation ritual a named owner with a defined mechanism | Roadmap supersession corrections stop being late, ad hoc addenda; contradictions surface at the boundary where they occur; the artefact stays truthful across programmes | The only new mutation pathway in the whole integration. Mitigations: approval-gated (core §10), manifest-and-verify, single owner, direction-of-authority rule stated in-skill |

**Verdict on prior finding R5:** accepted intact. This is the keystone — the one change without which the artefact's lifecycle is aspirational.

**Part 4 summary — is roadmap support Needed at all?** No skill qualifies as **Not Needed**. Each of the five has at least a one-line disambiguation or hygiene need; two carry the lifecycle's load-bearing changes (birth, reconciliation).

---

# 6. Open-Time Mutation Recommendation

*(Required Analysis Part 5 / prior decision D2)*

**Options assessed:**

- **Option A — no mutation until programme-close.** The roadmap is a positioning snapshot; the Status column and Current Position section go stale at open and refresh at close.
- **Option B — limited status reflection.** `programme-open` updates the opened identity's Status field only (e.g. "Anticipated — unopened" → "OPEN", citing `programme-map.md`), recorded in the open report; roadmap §13 item 4 amended to sanction this minimal class.
- **Option C — full roadmap update capability at open.** Rejected outright: converts the artefact into operational state, contradicting its defining nature.

**Recommendation: Option A.** This reverses the prior review's lean toward Option B. The reasoning:

1. **Duplicate state recording.** A programme's open/closed status is already authoritatively held by `programme-map.md` (Status: OPEN) and the history root. Writing it into the roadmap creates a second place recording the same fact — the exact anti-pattern Fugue's record-class model exists to prevent. Two copies of status will eventually disagree; then which is trusted?
2. **The special-attention test.** The task instructs: avoid turning roadmap artefacts into operational state artefacts. Option B fails this test at the margin — a Status field that tracks live programme state *is* operational state, however narrowly written. Option A passes it absolutely: nothing about the roadmap tracks live state.
3. **Cost/benefit.** Option B buys freshness in one cosmetic field at the price of: an amended §13, a defined sanctioned-mutation class, open-report recording, and update logic — four pieces of mechanism. Option A buys the same correctness with two cheap artefacts: an **"as of" date** on the roadmap (staleness is explicit, not hidden) and a **consumption rule**: *roadmap identity status is informational only; resolve actual programme state from programme records, never from the roadmap.* That rule belongs in the core's Project-Artefacts definition (§3 above) and is inherited by every consumer.
4. **Consistency.** Under Option A the roadmap has exactly one sanctioned mutator (programme-close reconciliation) plus the addendum mechanism — a single-mutation-point design that is trivially auditable.

**What Option A concedes, honestly:** between a programme's open and its close, the roadmap's Status column and §5 Current Position describe the world as of the last reconciliation. That is acceptable *by design* — the artefact declares itself "current expectations only" (§2), and every consumer now carries the verification rule. Correctness comes from precedence, not freshness.

---

# 7. Reconciliation Recommendation

*(Required Analysis Part 6 — the programme-close reconciliation mechanism)*

**Evidence sources (compare both sides):**

- *Reality side:* programme determination (incl. Roadmap Delta, R3-b, when adopted); debt inventory and disposition state; successor record from the completion authority; final tranche closure records (scope evolution); readiness determination if performed.
- *Intent side:* the current roadmap (§5 position, §7 sequence, §8 identities, §9 boundaries, §10 handoffs, §11 assumptions, §12 uncertainties); the programme's own charter and completion model (programme-level intent, distinct from project-level positioning).

**Authority model:**

- `programme-close` *performs* the reconciliation; it does not *decide* strategic amendments unilaterally. Substantive amendments (sequence changes, boundary rewrites, identity removals) are queued, presented, and applied only after user/authority approval — approval-gated writes per core §10 (L321–323).
- Direction of authority is absolute: **where the roadmap and programme records disagree, the records win.** The reconciliation may amend the roadmap to match records; it may never amend records to match the roadmap. Historical records are never rewritten (core §10; roadmap §13 item 3; programme-close's own "Archive, Do Not Reinterpret" principle, L81–96).
- Unresolved divergences are **routed, never resolved silently** — to the successor's readiness-determination/charter stage (the §7.2 precedent), to successor inputs (which `programme-open` Phase 2 will discover), and recorded in the roadmap's §12.

**Amendment records:**

- A **roadmap reconciliation record** in `programme-history/` — authoritative evidence of what diverged, what was amended, what was routed. It is a Programme Record; the roadmap is not.
- An **edit manifest + post-application verification** (the `ROADMAP_ADDENDUM_HITL-3_LINEAGE.md` §7 / `ROADMAP_ADDENDUM_APPLICATION_RECORD.md` pattern — verify by re-reading every locator after application).
- The closure record gains a "Roadmap reconciliation result" section so the close evidence package is self-describing.

**Contradiction handling:** core §5 format, first-class, never hidden, no automatic resolution (L188–222). A roadmap-vs-records conflict is either (a) resolved by amending the roadmap to match records, or (b) routed as an unresolved divergence — recorded in both the reconciliation record and the roadmap's §12. No third path.

---

# 8. Methodology Risks And Mitigations

*(Required Analysis Part 7)*

| # | Risk | Mechanism | Mitigation |
|---|---|---|---|
| 1 | **Roadmap becomes authoritative** — treated as an approval instrument or contract; "the roadmap says" starts gating work | Gradual, via habitual consumption | Class authority is **none** (core §8); §2/§13 rules embedded at birth; determination consumes it as intent-baseline only (Reality Over Intent already governs conflicts); every consuming skill stamps items positioning-derived |
| 2 | **Duplicate state recording** — roadmap status vs `programme-map.md` vs `.fugue/state/` | Option B/C mutation | **Option A adopted** (§6): zero open-time writes; roadmap status is informational by rule |
| 3 | **Stale positioning trusted as current** — consumers read pre-open positioning as live truth | Inherent under Option A | "As of" date on the artefact; consumption rule (verify against records); single reconciliation point keeps staleness bounded and explicit |
| 4 | **Governance confusion** — which artefact governs programme sequencing? | Two artefacts touching sequence (roadmap §7; ratified instruments) | Precedence codified in core: Programme Records > Project Artefacts; sequencing decisions belong to readiness/charter stages, never to the roadmap |
| 5 | **Future-programme lock-in** — anticipated identities and boundaries feel pre-approved; charters inherit them unconsciously | Psychological, via the artefact's existence | Roadmap is explicitly mutable and non-contractual (§2); `programme-open` surfaces unanticipated programmes as legitimate divergences, not errors (R2-b); each charter confirms-or-amends (roadmap §9) |
| 6 | **Methodology surface bloat** — five skills each grow roadmap logic; skills drift apart in how they treat the artefact | Enthusiastic per-skill implementation | Minimum coherent set (§10); shared rules stated **once** in the core and inherited; per-skill changes kept to disambiguation-level except the two owners |
| 7 | **Mutation-pathway conflicts** — two skills writing the roadmap; overwrite races | Multiple integration points | Owning-mechanism rule: initialise creates; close reconciles; ratified addendum amends; **nobody else writes**. Core §10 never-overwrite applies throughout |
| 8 | **Absence mishandled** — skills assume the artefact exists; declination treated as an error | Projects without roadmaps; pre-adoption projects | Every integration point is config-resolved and absence-tolerant: missing → skip and note; declination is recorded by `fugue-initialise`, making absence explicit rather than silent (D4) |

**Verdict on prior decision D4:** accepted, folded into R1-a (declination recording) and the absence-tolerance rule above — no separate mechanism needed.

**Verdict on prior decision D3 (mid-programme drift):** revised. Under Option A, within-programme staleness is accepted by design rather than mechanised. The drift *detector* remains valuable and lands as R3-b (determination-time Roadmap Delta) at Recommended tier; a tranche-boundary flag in `fugue-reconcile` was considered and **rejected for now** — it would add a second reconciliation venue before the first one has ever run, violating minimalism. Revisit only if ECOS's close demonstrates the gap is real.

---

# 9. Recommended Adoption Order

*(Required Analysis Part 8)*

**Recommended order — event-driven and risk-ordered:**

| Phase | Change | Why here |
|---|---|---|
| **1. Governance Core** | Project-Artefacts class + lifecycle rules + precedence + consumption rule (R0/D1) | The floor (core §11): every later change inherits these rules; nothing downstream is coherent without them. Zero workflow disruption — a table row and one subsection |
| **2. `fugue-initialise`** | Birth owner: generation + registration + declination (R1-a); legacy discovery (R1-b) may land with it or follow | Lifecycle start; independent of all other changes; low risk. Dormant for Chorais itself (already initialised) but required for new projects and any federated-root adoption |
| **3. `readiness-determine`** | Divergence surfacing + target-state context (R4-a/b) | **The urgent one for Chorais:** the next lifecycle stage on this project is the ECOS Readiness Determination, and §7.2 assigns divergence resolution to exactly that stage. Read-only change |
| **4. `programme-open`** | Load + disambiguation (R2-a); identity check (R2-b) | Needed before ECOS opens (which follows readiness + charter). Read-only change |
| **5. `programme-close`** | Reconciliation phase (R5) | The only *mutating* integration — deliberately lands after the read-only changes (cheap-first, risky-later). Must be in place before ECOS execution ends; also codifies the single-mutation-point design before any new programme exists |
| **6. `fugue-programme-determine`** | Naming + hygiene (R3-a); Roadmap Delta (R3-b) and successor-positioning reference (R3-c) | Needed at ECOS's determination — the farthest-out event. Second-wave items land here naturally |

**Justification of the ordering principle:** each change lands immediately before the lifecycle stage that first exercises it (event-driven), read-only changes precede the mutating one (risk-ordered), and the core precedes everything (dependency-ordered). The user-suggested example order (close before open/determine/readiness) was considered and rejected: it front-loads the keystone months before it can be exercised (ECOS's close is far away) while leaving the imminent stages (readiness, open) unserved — dead-code risk without urgency benefit.

**Chorais-specific note:** the existing hand-built `.fugue/project-roadmap.md` serves as the live test fixture for every phase above; Phases 3–4 are the ones with near-term consumption on this project.

---

# 10. Final Recommendation

## 10.1 The minimum coherent set (answer to the success criterion)

> **What is the minimum coherent set of changes required for Fugue to support project-roadmap lifecycle management?**

Six changes:

1. **Governance Core** — *Project Artefacts* record class (authority: none; owning-mechanism mutability), a short lifecycle-rules subsection (birth → read-only consumption → reconciliation at close → ratified addendum), the precedence rule (Programme Records > Project Artefacts), and the consumption rule (roadmap status is informational; verify against records).
2. **`fugue-initialise`** — generate the roadmap skeleton (§13 rules embedded at birth), register it in config, record declination if declined (R1-a).
3. **`programme-close`** — the Roadmap Reconciliation phase with absence tolerance, reconciliation record, manifest-and-verify amendments, divergence routing, and the direction-of-authority rule (R5).
4. **`programme-open`** — load the artefact; name it in the Phase 2 scan (R2-a).
5. **`fugue-programme-determine`** — name it in Required Inputs; add the non-goal line (R3-a).
6. **`readiness-determine`** — consume it as target-state context and surface open divergences to the authority brief (R4-a/b — conditional, satisfied for Chorais).

**Net new methodology surface:** one record class, one birth owner, one reconciliation owner, four consumption integrations, **zero new skills, zero new mutation points beyond programme-close, zero new mandatory outputs**.

## 10.2 Second wave (Recommended tier)

R1-b legacy discovery → `.fugue/history/pre-fugue/` (fallback `LEGACY/`); R2-b open-time identity check + roadmap-alignment report section; R3-b determination Roadmap Delta; R3-c successor-positioning reference in Part 9.

## 10.3 Optional / deferred

Reclassify `codebase-guide.md` / `repository-map.md` / `fugue-config.yaml` under the new class; roadmap changelog section in the template; `fugue-startup` / `fugue-tranche-open` consumption (outside this proposal's five-skill scope); `fugue-reconcile` drift flag (rejected for now — revisit after ECOS's first close).

## 10.4 Prior-findings ledger (validated / challenged / rejected)

| Finding | Verdict |
|---|---|
| R0/D1 Project Artefacts class | **Accepted, narrowed** — same class, tighter authority/mutability definition, explicit scope guard (§3) |
| R1 initialise changes | **Accepted, tiered** — generation/registration/declination Mandatory; legacy discovery Recommended (§5.1) |
| R2 programme-open changes | **Partly accepted** — R2.1/R2.2 Mandatory; R2.3/R2.5 Recommended (merged R2-b); **R2.4 rejected** (§6) |
| R3 determine changes | **Accepted, tiered** — naming/hygiene Mandatory; Roadmap Delta and successor reference Recommended (§5.3) |
| R4 readiness changes | **Accepted, retiered** — Conditional-Mandatory; the condition holds for Chorais today (§5.4) |
| R5 programme-close changes | **Accepted intact** — the keystone (§5.5) |
| D2 open-time mutation | **Reversed** — Option A adopted; the prior lean toward Option B is retracted with reasons (§6) |
| D3 mid-programme drift | **Revised** — accepted by design under Option A; detector at Recommended tier; mechanisation rejected for now (§8) |
| D4 declination | **Accepted, folded** into R1-a and the absence-tolerance rule (§8, risk 8) |

## 10.5 Closing

The smallest sustainable integration model for project-roadmap within Fugue is: **a recognised class that carries no authority, a birth, a reconciliation, and everywhere else only reading.** The artefact's power comes from its honesty rules, not from its write access.

This document is analysis and recommendation only. It adopts nothing, authorises nothing, and obligates nothing. No skill files were modified, no FM records were created, and no governance proposals were opened in producing it.