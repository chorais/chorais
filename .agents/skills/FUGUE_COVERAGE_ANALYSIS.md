# FUGUE_COVERAGE_ANALYSIS

**Skill-suite coverage evaluation against Fugue Orchestration Method v2.4**

| Field | Value |
|---|---|
| Version | 1.0 |
| Date | 2026-10-06 |
| Source of truth | Fugue Orchestration Method v2.4 (`fugue/` — frozen) |
| Evaluated artefacts | `chorais/.agents/skills/` — `fugue-governance` v1.0, `fugue-initialise` v1.1, `fugue-startup` v1.1, `fugue-tranche-open` v1.3, `fugue-reconcile` v1.0 |
| Bridge contract | `fugue/contracts/chorais-implementation-profile.md` v2.4 (normative for Chorais) |
| Status | Analysis only — no methodology, contract, or skill files were modified |

**Evidence legend.** This document follows the governance core's own evidence discipline:

- **[F]** — verified by direct reading of the cited file during this analysis.
- **[S]** — survey finding from a structured pass over the methodology corpus (§-cited, but second-hand; verify against source before acting on it).
- **[I]** — inference, with reasoning stated.

---

## 0. Scope, method, and headline findings

**Method.** The methodology-readme spine (§0–§14 of `fugue/methodology-readme.md`) was used as the primary section list [F], expanded by the contract suite, workflow documents, persona documents, schemas, and seeding guides that make up the v2.4 corpus. Each methodology area was classified against the five-skill suite using the four buckets defined in §1 below. The Chorais implementation profile was read in full and treated as normative for Chorais per its own §1 ("Chorais MUST comply with all v2.4 governance contracts and MAY add stricter local rules, but MUST NOT weaken or contradict Fugue v2.4") [F].

Note on timing: the governance core v1.0 was extracted from the skills on 2026-10-06 (core changelog) [F]. This analysis evaluates the post-extraction state.

**Headline findings.**

1. The suite is a coherent, healthy **tranche governance-evidence toolchain** — it covers repository onboarding, state reconstruction, the inter-tranche → active-tranche gate, and reconciliation evidence preparation. It does **not** cover the methodology's phase spine beyond that: Interpretation, Implementation, Verification, and Closure have no skill at all.
2. **Zero schema/template conformance.** No skill references `/schemas/decor-schema.json`, any canonical template, or any contract ID [F: grep across all five skills]. The methodology mandates that "schemas MUST be applied during reconciliation and verification" [F: `fugue/docs/methodology-overview.md`] — `fugue-reconcile` currently applies none.
3. **Largest governance tension:** the skills treat `history root/<BRANCH>/<TRANCHE>/` as canonical Programme Records [F], while the profile requires governed artefacts under `/fugue_docs/<category>/<tranche-name>/` (§5.2) and explicitly classifies conversation history as non-canonical evidence that "must never be the sole basis for governance decisions" (§8.3) [F].
4. The suite's persona/identity/naming/envelope layer is essentially absent: no identity surfaces, no naming validation, no envelope metadata, no drift classification against methodology categories.
5. The core itself is internally consistent and its machinery (compatibility mode, precedence, decoupling) is uniformly implemented across all five skills [F] — the gaps are between the *suite* and the *methodology*, not within the suite's own governance mechanics.
6. Several methodology-internal inconsistencies (drift-taxonomy counts, reconciled-DECOR authorship, phase order in the profile header) should be resolved via v2.5 migration tickets **before** building skills on top of them (Appendix A).

---

## 1. Classification definitions

| Bucket | Meaning |
|---|---|
| **Supported directly by skill** | A skill implements the section with deterministic steps, artefacts, and gates. Suite-local specialisations (sanctioned by the core's "specialisation applies" rule, core §Binding [F]) count as direct. |
| **Supported indirectly by skill** | Skills consume, reference, or depend on the section's concepts or artefacts, but do not implement its procedures. |
| **Represented only by prompting** | Appears in the suite as prose, admonitions, or behavioural rules without procedural enforcement. |
| **Not yet represented** | Nothing in the suite touches the section. |

Compound labels are used where a section splits cleanly (e.g. "Direct (partial)").

---

## 2. Coverage matrix A — methodology spine (`fugue/methodology-readme.md` §0–§14)

| § | Methodology area | Classification | Evidence |
|---|---|---|---|
| §0–1 | Metadata & Purpose | **Indirect** | Skills carry name/version frontmatter and bind the core via a stated binding section [F]; but envelope metadata fields (10 fields per governance-envelope contract [S]) and profile §0 placeholder semantics [F] are validated nowhere. |
| §2 | Five pillars | **Prompting-only** (evidence pillar excepted) | Evidence discipline is directly operationalised by the core (§§2–6: evidence classes, priority ladder, confidence framework, anti-hallucination rules) [F]. The remaining pillars — governance-first, determinism, replay, persona discipline — appear only as skill descriptions and prose; none has a procedural counterpart. |
| §3 | Governance hierarchy (Project/Branch/Theme/Tranche/Charter/Task-Knowledge; propagation chain per profile §4.1 [F]) | **Indirect** (tranche level only) | `fugue-tranche-open` implements tranche-level activation with charter tiers TIER-1/2/3 and standing pauses [F]; `fugue-startup` reconstructs tranche maps [F]. No skill creates or governs the project/branch/theme layers [S: those bootstrap workflows are Curator-authored]; no skill propagates identity or naming across the hierarchy. |
| §4 | Personas (4 conceptual + 5 practical; isolation rules; boundaries map) | **Prompting-only** (partial) | Persona-adjacent *authority boundaries* exist as hard behavioural rules: reconcile never closes/ratifies [F], tranche-open's A1/A2/A3 verbatim grants [F]. The persona system itself — one persona per thread, no cross-thread memory, artefact-mediated communication, boundaries map [S: persona docs, 11 isolation rules] — is absent from the suite, which runs as a single agent with self-limited authority. |
| §5 | Lifecycle — Phase 1 Bootstrap (project/branch/theme) | **Not yet represented** | No skill performs Curator-authored envelope/naming/namespace/identity-root creation [S: project/branch/theme bootstrap workflows]. |
| §5 | Lifecycle — repository onboarding (suite-local analogue of bootstrap) | **Direct** | `fugue-initialise` v1.1: discovery → interview → classification → `.fugue/codebase-guide.md`, `repository-map.md`, `fugue-config.yaml` [F]. This is a Chorais-suite specialisation, not the methodology's project bootstrap. |
| §5 | Lifecycle — inter-tranche → active transition | **Direct** | `fugue-tranche-open` v1.3: rehearsal mode, precondition verification (five-state taxonomy), verbatim authority grants, `active-tranche.md` + `tranche-decor.md` creation, promotion into programme records [F]. |
| §5 | Lifecycle — Phase 2 Interpretation (DECOR formalisation, Method A/B) | **Not yet represented** | `fugue-startup`'s "Initial Decor" is a working-state snapshot of current understanding [F], not DECOR-spec derivation, Architect-only formalisation, or Method A/B grounding. No skill selects or implements Method A/B [F: absent from all five skills]. |
| §5 | Lifecycle — Phase 3 Implementation (ticket loop) | **Not yet represented** | The 7-step ticket loop, ticket-map maintenance, 6 test classes, sequential-only execution, replay-trace emission [S: ticket-loop workflow] have no skill. |
| §5 | Lifecycle — Phase 4 Reconciliation | **Direct (partial)** | `fugue-reconcile` v1.0: declared-work inventory vs recorded outputs, five-state disposition, deferred-item routing, reconciliation-report.md into programme records [F]. Not covered: drift classification against methodology categories, schema application (mandated in this phase [F: methodology-overview]), the epilogue loop [S: epilogue workflow]. |
| §5 | Lifecycle — Phase 5 Verification | **Not yet represented** | Test suite execution (dark/golden/governance/replay [S]), evaluator validation, schema application in verification — all absent. |
| §5 | Lifecycle — Phase 6 Closure | **Not yet represented** (deliberate) | Closure/ratification is tech-lead authority [F: reconcile's posture line]; no skill prepares the closure evidence pack or records the ruling. |
| §6 | DECOR + Method A/B | **Indirect (DECOR) / Not represented (Method A/B)** | Skills produce and consume DECOR-adjacent artefacts — `initial-decor.md` (snapshot), `tranche-decor.md`, inventory of `DECOR.md` [F] — but none derives DECOR from a briefing, performs Architect-only formalisation, applies the DECOR→ticket mapping (profile §6.3 [F]), or produces a reconciled DECOR. Method A/B is entirely absent. |
| §7 | Envelopes & schemes (governance, determinism, documentation envelopes; naming, namespace, identity-propagation contracts) | **Not yet represented** | Determinism envelope: absent. Documentation envelope: structurally diverged (see §6 of this analysis). Naming: tranche names `<branch>.<theme>.<semantic-name>` (profile §5.1 [F]) are not validated anywhere. Identity: no initiator/owner/effective-execution/lineage surfaces in any skill artefact [F]. |
| §8 | Templates & schemas | **Not yet represented** | Zero references to schemas, `decor-schema.json`, or canonical templates across all five skills [F: grep]. Skill artefact formats are suite-local, not template-derived. Methodology-overview: templates MUST NOT be modified; schemas MUST be applied during reconciliation and verification [F]. |
| §9 | Contracts suite | **Indirect (partial)** | Suite-local analogues exist: startup ≈ restart-continuity contract (RCC); tranche-open ≈ tranche-resume pattern (TRP) and tranche lifecycle [F: behaviours match; conformance unverified]. No skill validates conformance to any contract ID; evaluator, replay-trace, auditor, conductor, dispatch-protocol, persona-boundary contracts untouched [S: contract suite index]. |
| §10 | Test suite | **Not yet represented** | No skill executes or validates the dark/golden/governance/replay test classes [S]. |
| §11 | Test engine / evaluator model | **Not yet represented** | The evaluator model (6 categories, canonical interface [S]) is absent; no skill invokes or validates an evaluator. |
| §12 | Drift | **Indirect (partial)** | Reconcile's five-state disposition taxonomy (RECORDED / PARTIAL-RECORDED / UNRECORDED / UNDECLARED / DEFERRED) [F] proceduralises one drift dimension (undeclared work). The methodology's drift classification proper — categories plus Critical/Major/Minor severity [S] — is absent, as is drift correction via tickets [F: `fugue/README.md` §Drift Responsibilities — drift is always corrected by tickets, never by personas directly]. Note: methodology-internal taxonomy counts diverge (Appendix A). |
| §13 | Versioning & migration | **Prompting-only** (partial) | Skills carry versions and changelogs [F]; the core provides precedence and compatibility mode [F]. But compatibility mode addresses *core absence* (confidence capped at 70 [F]), not mixed-era v2.3/v2.4 artefacts (profile §10 [F]); migration rules and freeze discipline are unrepresented. |
| §14 | Summary | n/a | No coverage duty. |

---

## 3. Coverage matrix B — contract suite & workflow detail

| Methodology artefact (contract/workflow) | Classification | Evidence |
|---|---|---|
| Governance envelope contract (11 principles, 10 metadata fields [S]) | **Not yet represented** | Skill frontmatter is suite-local; no envelope conformance. |
| Determinism envelope contract | **Not yet represented** | No determinism obligations in the suite. |
| Documentation envelope contract (`/fugue_docs/` vs `/docs/` vs `/public-docs/`) | **Not yet represented** — diverged | Skills use `.fugue/` + `history root/`; profile §5.2 requires governed artefacts under `/fugue_docs/` [F]. See §6. |
| Naming scheme contract | **Not yet represented** | Tranche naming rule unenforced [F, profile §5.1]. |
| Namespace scheme contract | **Not yet represented** — diverged | See §6 of this analysis. |
| Identity propagation contract | **Not yet represented** | No identity surfaces anywhere in the suite [F]. |
| Project / branch / theme contracts (7/6/6 governed artefacts [S]) | **Not yet represented** | No skill operates at these layers. |
| Hierarchy contract matrix [S] | **Not yet represented** | — |
| Lifecycle contract | **Indirect** | tranche-open implements the inter-tranche gate; the 14-phase contract body is otherwise unimplemented [S: phase list]. |
| Tranche lifecycle contract / tranche-resume pattern (TRP) | **Direct (analogue)** | tranche-open's rehearsal + precondition verification + promotion [F]; explicit TRP conformance unverified. |
| Restart-continuity contract (RCC) | **Direct (analogue)** | startup's state reconstruction is RCC-shaped [F]; RCC's specific record requirements unverified. |
| DECOR specification | **Indirect** | Skills snapshot and inventory DECOR; none derives, formalises, or updates it per spec [F]. |
| Reconciled-DECOR contract | **Not yet represented** | No skill produces a reconciled DECOR. (Authorship is itself inconsistent in the methodology — Appendix A.) |
| Ticket template contract (15 sections [S]) / ticket map contract | **Not yet represented** | No ticket skills exist. |
| Ticket-loop workflow (7-step loop, 6 test classes, replay traces) | **Not yet represented** | — |
| Reconciliation workflow (11 drift categories + epilogue [S]) | **Direct (partial)** | reconcile covers inventory/disposition/routing/report [F]; drift categories and epilogue not implemented. |
| Epilogue workflow (single ticket corrects all drift) | **Not yet represented** | — |
| Replay trace contract (14 sections [S]) | **Not yet represented** | No replay artefacts produced or validated. |
| Auditor contract (10 drift categories, final authority [S]) | **Indirect** | reconcile produces reconciliation evidence in an auditor-like posture but holds no classification authority mechanics [F]. |
| Conductor contract / dispatch protocol | **Not yet represented** | — |
| Persona boundaries / persona map [S] | **Not yet represented** | — |
| Evaluator model (6 categories, canonical interface [S]) | **Not yet represented** | — |
| Conversation orchestration (4-conversation model [S]) | **Not yet represented** | Suite is single-threaded by design; profile §3.3 makes this platform-agnostic and permissible [F]. |
| Seeding guides (6 [S]) | **Not yet represented** | — |
| Migration guide / freeze [F: `fugue/README.md`, `fugue/docs/...v2.4-migration-guide`] | **Not yet represented** | Deferred until v2.5 (see §7, opportunity O9). |
| Chorais implementation profile | **Indirect (partial)** — with tensions | The suite implements profile-adjacent behaviour (persona-agnostic single-substrate operation, §3.3 [F]) but diverges on namespaces, identity, schemas. See §6. |

---

## 4. Methodology concepts missing from the governance core

The core (`fugue-governance` v1.0) is deliberately a portable shared reference, so some absences are correct design. Findings below distinguish the two.

**Should be added (or bridged):**

1. **Drift ↔ contradiction bridge.** The core's contradiction handling (4 categories, conflict-record format, −20 confidence impact) [F] has no linkage to the methodology's drift taxonomy or its ticket-routing rule. A bridge — "a detected contradiction between governed artefacts is governance drift; classify it and route it to a ticket, never correct it in place" — would let every skill surface drift uniformly. Currently only reconcile's five-state taxonomy gestures at this, and it classifies work-item disposition, not drift.
2. **Governed-artefact primacy in the evidence ladder.** The core ranks `history root` inside canonical Programme Records [F]. Profile §8.3 classifies conversation history as non-canonical evidence that must never be the sole basis for governance decisions, and §8.1 places governed documentation under `/fugue_docs/` [F]. The core's evidence priority ladder should encode governed-artefact primacy explicitly, or the profile must sanction the suite's record model (see §6 of this analysis — this is the load-bearing decision).
3. **Identity surfaces in the record model.** The core's record metadata carries no initiator/owner/effective-execution/lineage fields (profile §4.1 [F]). At minimum, reserve the fields so skill-produced records can carry identity without a breaking format change.

**Appropriately absent (do not add):**

4. **Lifecycle phase semantics.** The core's lifecycle rules are generic mutation/promotion discipline [F]; the 6-phase model with per-phase persona duties belongs in skills and the profile, not the portable core.
5. **Method A/B, envelope details, evaluator semantics, test-suite mechanics.** Implementation-layer concerns; they belong in future skills (§7 below), not the core.
6. **Severity model (defer, but plan).** Core conflicts carry confidence impact only [F]; a Critical/Major/Minor mapping [S: reconciliation workflow] would be needed by any future drift-classification or closure skill. Adding it to the core now would front-run the unresolved methodology taxonomy divergence (Appendix A.4) — defer until v2.5 resolves it.

---

## 5. Governance-core concepts missing from (or unused by) the skills

1. **Evidence priority ladder — not specialised in `fugue-initialise`.** startup, tranche-open, and reconcile explicitly specialise the ladder and require locators [F: grep]. initialise binds the core generically but its discovery phases show no citation examples, no path+locator requirements for findings, and no confidence signal tables [F: grep — initialise mentions the framework only in its binding section]. Its outputs (`codebase-guide.md`, `repository-map.md`) are exactly the artefacts downstream skills cite; unanchored findings there degrade the whole chain.
2. **Conflict-record format — unused where most needed.** tranche-open specialises contradiction handling (core changelog [F]). reconcile — whose function is discrepancy detection — does not visibly emit core-format conflict records; its five-state taxonomy absorbs that role [I: from full read]. Verify, then either have reconcile emit conflict records for UNDECLARED/UNRECORDED findings or record the specialisation explicitly.
3. **Uncertainty triad (Known / Inferred / Unknown) — underused.** Specialised by startup (signal tables [F]); no observable use in initialise or reconcile outputs [I].
4. **Record-class model — Ratified and Archived classes unused.** All skills operate in Working State (`.fugue/state/`) and Programme Records (`history root/` + `docs/`) [F]. Nothing produces Ratified or Archived records — a direct consequence of there being no closure skill (opportunity O4). Not a defect; the class model anticipates one.
5. **Healthy (no action):** compatibility mode is uniformly implemented across all five skills [F: grep]; precedence is bound everywhere [F]; confidence/lawfulness decoupling is specialised in tranche-open (below-30 instantiation, core changelog [F]) and startup [F].

**Suite-internal observations (drift within the suite itself):**

6. **Core frontmatter omits `fugue-reconcile`.** The core's description says "Read at session start by fugue-initialise, fugue-startup, and fugue-tranche-open" [F], but reconcile also binds it (its Governance Core section and Phase 1 read list [F]). Trivial frontmatter fix.
7. **Binding path mismatch.** All five skills bind `~/.agents/skills/fugue-governance/SKILL.md` [F: grep]; the core actually lives at `chorais/.agents/skills/fugue-governance/SKILL.md` [F]. Compatibility mode masks the failure mode (skills silently continue at capped confidence instead of failing loudly). Bindings should be project-relative or dual-resolved.
8. **Reconcile's five-state taxonomy is a suite-local invention.** It is a good taxonomy, but it is not a methodology taxonomy and is not recorded as a sanctioned specialisation anywhere. Either record it in the profile (or a suite addendum) or align it with the methodology drift categories once Appendix A.4 is resolved.

---

## 6. Profile conformance — sanctioned deltas and tensions

The profile is normative for Chorais [F: profile §1]. Findings, ordered by severity:

1. **Canonical records in a non-canonical namespace (highest severity).** tranche-open promotes `session-log.md` and `DECOR.md` into `history root/<BRANCH>/<TRANCHE>/` as Programme Records [F], and reconcile reads them as the authoritative tranche record [F]. Profile §5.2: governed artefacts MUST live under `/fugue_docs/<category>/<tranche-name>/` [F]. Profile §8.3: conversation history is non-canonical evidence, must never override governed documentation, must never be the sole basis for governance decisions [F]. DECOR is a governed artefact by definition. **Resolution options:** (a) amend the profile to sanction the suite's record model; (b) move promotion targets to `/fugue_docs/`; (c) treat `history root/` copies as working-state duplicates of `/fugue_docs/` originals. This decision gates opportunities O1, O4, and O5 below.
2. **`.fugue/` namespace is undefined in the profile.** Profile §5.2 forbids introducing new governed categories without updating the Namespace Scheme Contract [F]. If `.fugue/state/` is classified as non-governed working scratch, it is permissible; if it is governed, the namespace contract needs updating. Classify it explicitly.
3. **No identity propagation.** Profile §4.1 requires identity surfaces on all governed artefacts [F]; none of the skill artefacts carries them [F]. Direct conformance gap.
4. **No schema validation.** Profile §6.2 requires DECOR validation against `/schemas/decor-schema.json` [F]; the suite references no schemas [F: grep]. Direct conformance gap; feeds opportunity O1.
5. **No naming validation.** Profile §5.1's tranche naming rule is unenforced [F].
6. **Divergence is not self-reported.** Profile §2.1: Chorais MUST surface any divergence as governance drift, recorded under the verification/replay namespaces [F]. The suite has no mechanism to record its own divergences (items 1–5 above are currently recorded nowhere).
7. **Mixed-era handling is unaddressed.** Profile §10 requires v2.3 artefacts to be treated as immutable legacy and new artefacts to comply with v2.4 [F]. The core's compatibility mode solves a different problem (core absence). No skill classifies artefact era.
8. **Permissible as-is:** single-threaded, persona-agnostic operation is compatible with profile §3.3 (platform-agnostic persona mapping) [F]; the suite's behavioural authority limits (never ratify, verbatim grants) are *stricter* than the methodology floor, which the profile explicitly permits [F: profile §1 "MAY add stricter local rules"].

---

## 7. Skill opportunities (prioritised)

| # | Opportunity | Methodology anchor | Priority | Notes |
|---|---|---|---|---|
| O1 | **`fugue-verify`** — schema and envelope conformance + verification support | §8 schemas; §10 test suite; §11 evaluator; Phase 5; profile §5–§7 | **P1** | Applies `decor-schema.json`, template fidelity, naming/namespace/identity lint, test-class orchestration. Highest value: methodology mandates schema application during reconciliation *and* verification [F], and reconcile currently applies none — a shared conformance utility could be consumed by reconcile immediately. Blocked in part by tension §6.1 (namespace resolution). |
| O2 | **DECOR formalisation support** (`fugue-decor-derive`, or a startup extension) | Phase 2 Interpretation; §6 DECOR | **P2** | Derives draft DECOR from the startup briefing with Method A/B grounding, under Architect authority (skill drafts; Architect formalises — methodology reserves formalisation [S: decor-specification §Architect-only]). Closes the largest uncovered lifecycle phase that is still evidence-shaped rather than implementation-shaped. |
| O3 | **`fugue-ticket-loop`** (orchestration-loop governance) | Phase 3 Implementation; ticket-map/ticket-template contracts | **P3** | Governs the 7-step loop, ticket-map maintenance, sequential-only enforcement, test-class gating, replay-trace emission. Largest build; gate on DECOR presence and O1 for template/schema fidelity. |
| O4 | **`fugue-closure`** — closure evidence pack + ratification record | Phase 6 Closure; reconciled-DECOR contract; record model Ratified class | **P3** | Consumes reconcile output, captures the tech-lead ruling **verbatim**, produces the ratification record and successor-charter inputs (activates the core's unused Ratified class). Strictly an evidence recorder — never the decision-maker (see §8). Blocked in part by Appendix A.3 (reconciled-DECOR authorship). |
| O5 | **RCC formalisation in startup** (extension, not a new skill) | Restart-continuity contract | **P4** | startup already does ~80% of RCC-shaped work [F]; formalising restart-point records is a small delta. |
| O6 | **`fugue-drift-classify`** | §12 Drift; auditor contract | **P4** | Implements the methodology drift taxonomy + severity for consumption by reconcile/verify. **Blocked** by methodology-internal taxonomy divergence (Appendix A.4) — resolve via v2.5 ticket first. |
| O7 | **Envelope/naming/namespace lint** | §7 envelopes; profile §5 | **P4** | Fold into O1 rather than a standalone skill — it is a check, not a workflow. |
| O8 | **`fugue-bootstrap-project`** (project/branch/theme bootstrap) | Phase 1 Bootstrap; project/branch/theme contracts | **P5** | Low cadence; defer until Chorais actually needs to stand up new branches/themes through the suite. |
| O9 | **`fugue-migrate`** | §13 Versioning; v2.5 migration guide | **Deferred** | v2.4 is frozen [F: `fugue/README.md`]; nothing to migrate until a v2.5 ticket exists. |
| — | Seeding / conversation-orchestration skills | Seeding guides; 4-conversation model | **Not recommended now** | The suite's single-thread model is profile-permissible [F: §3.3]; multi-conversation orchestration would add coordination cost without a current driver. |

---

## 8. Concepts that should never become skills

1. **The closure/ratification decision itself.** Closure is tech-lead authority [F: reconcile's design; S: lifecycle contract]. A skill may *record* the ruling verbatim (O4) but must never make or automate it. An auto-closing skill would invert the methodology's authority model.
2. **Drift correction.** "Always corrected by tickets, never by personas directly" [F: `fugue/README.md` §Drift Responsibilities]. A "fix drift in place" skill would violate a hard methodology rule.
3. **Methodology evolution.** The Methodologist meta-layer is outside the governed lifecycle, and v2.4 is frozen — all changes flow through v2.5 migration tickets [F: `fugue/README.md`]. No skill may edit methodology, contracts, or templates.
4. **Template/schema authoring or modification.** Templates MUST NOT be modified [F: methodology-overview]; schemas are canonical [F: profile §6.2]. Skills *consume* schemas; a skill that generates or edits them is a governance violation.
5. **Implementation decisions.** The Implementer's craft stays outside the suite; skills orchestrate and evidence, they never design or build the product.
6. **Git/state mutations as governance acts.** Reconcile's Fundamental Rule 8 (never runs git) [F] generalises: governance state changes only through governed records, not through tool mutations performed as side effects.
7. **Automated authority grants.** A1/A2/A3 must remain verbatim human grants [F: tranche-open]. Any mechanism that auto-satisfies an authority precondition would hollow out the gate.
8. **Confidence inflation or precedence override.** No skill may override core precedence, exceed evidence-derived confidence, or bypass compatibility-mode caps [F: core §§3, 10].

---

## Appendix A — methodology-internal inconsistencies (observations, not suite defects)

Provenance marked per legend. These should be resolved via v2.5 migration tickets; several block skill opportunities (O4, O6).

| # | Observation | Provenance |
|---|---|---|
| A1 | `lifecycle-contract` states "twelve phases" but lists 14. | [S] |
| A2 | Tranche-bootstrap persona: Initiator (lifecycle-contract) vs Curator (tranche-lifecycle). | [S] |
| A3 | Reconciled-DECOR author: Architect (`reconciled-decor-contract` §2.1) vs Auditor (`decor-specification` §9.7). Load-bearing for O4 — verify against both sources before building. | [S] |
| A4 | Drift-taxonomy category counts diverge: 7 (profile §11 [F]) vs 8 (persona docs [S]) vs 10 (auditor contract [S]) vs 11 (reconciliation workflow [S]). Blocks O6. | [F]+[S] |
| A5 | Phase order: `methodology-overview.md` has Reconciliation (4) → Verification (5) [F]; the profile header line 8 has Verification → Reconciliation [F]. Phase names also vary (Intake/Orchestration vs Interpretation) [S]. | [F]+[S] |
| A6 | `contracts/README.md` and `CHANGELOG.md` still at v2.3. | [S] |
| A7 | Conversational residue remains in `conductor-contract.md` and `orchestrator-seeding.md` despite v2.4 §2.7 claiming its removal. | [S] |
| A8 | Sponsor vs operator naming variance across persona documents. | [S] |

## Appendix B — suite-internal observations

| # | Observation | Provenance |
|---|---|---|
| B1 | Core frontmatter omits `fugue-reconcile` from its binding list (see §5.6). | [F] |
| B2 | All five skills bind the core at `~/.agents/skills/...` while it lives at `chorais/.agents/skills/...` (see §5.7). | [F] |
| B3 | Reconcile's five-state taxonomy is suite-local and unrecorded as a sanctioned specialisation (see §5.8). | [F] |
| B4 | `fugue-initialise` binds the core but shows no ladder/citation/confidence specialisation (see §5.1). | [F] |

## Appendix C — sources consulted

**Read in full (direct):** `fugue/methodology-readme.md`; `fugue/README.md`; `fugue/docs/methodology-overview.md`; `fugue/contracts/chorais-implementation-profile.md`; all five `chorais/.agents/skills/*/SKILL.md`.

**Surveyed (structured pass with §-citations, second-hand):** persona documents (12); workflow documents (8); envelope/hierarchy contracts (13); DECOR/ticketing contracts (11); ops contracts, seeding guides, release documents (22) — ~22k lines of the v2.4 corpus.

**Verification:** grep-based checks for schema references, confidence/compatibility/precedence/binding usage across the skill suite; no methodology or skill files were modified.
