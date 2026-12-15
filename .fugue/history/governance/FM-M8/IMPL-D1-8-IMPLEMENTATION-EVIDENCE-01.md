# IMPL-D1..D8 — FM-M8 Governance Implementation Evidence Package

**Methodology marker:** FM-M8 — Work-State and Tranche Lifecycle Model
**Programme:** Fugue Methodology
**Authority:** figurativelycthulhu · **Executor:** Zed
**Classification:** Implementation execution evidence — RETURNED FOR AUTHORITY ACCEPTANCE
**Status:** EXECUTED, ACCEPTANCE AUTHORITY-RESERVED

**Parent instruments:**

- `AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01.md` (R-1..R-12)
- `ADDENDUM-FM-M8-SKILL-DISTRIBUTION-01.md` (FM8-SD-01..SD-14)
- `AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-01.md` (execution commission)
- `AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-ISSUE-01.md` (formal issue)

**Authoritative implementation baseline:** `RAT-D2-FM-M8-RATIFIED-DIRECTIVE-01.md` (amended O-1 verbatim) + `RAT-D6-IMPLEMENTATION-COMMISSION-SCOPE-AND-SURFACE-SCHEDULE-01.md` (verified dual-repo surface schedule).

**Boundary statement.** This record evidences EXECUTION of the formally issued implementation commission. It does NOT certify completion. Per the issue disposition §12, the Executor SHALL NOT self-certify FM-M8 implementation completion; the complete package is returned to the Authority, whose acceptance remains reserved. **Implementation evidence ≠ acceptance.**

---

## SD-D1: Dual-Repository Baseline and Skill Inventory

### Repositories

| Repository | Role | Baseline HEAD (pre-skill-change) | Post-change HEAD |
|---|---|---|---|
| `chorais/` | Working integration (`.agents/skills/…` + `.fugue/…`) | `4fa7a527` (ratification recording) | `f2fefa6c` |
| `fugue/` | Distribution source (`agents/…`; leading dot absent by design) | `cb03c2f` (origin/main) | `dd847f7` |

Chorais commit lineage during implementation: `31facf4d` (FM-M8 assessment FM-D1..D12) → `4fa7a527` (ratification RAT-D1..D8 + FM-M6-CANDIDATE disposition + issuance-commission draft) → `f2fefa6c` (issuance disposition verbatim + skill amendments). All baseline digests were recorded immediately before the first skill modification, against Chorais `4fa7a527` and Fugue `cb03c2f`.

### Pre-change digests (SHA-256)

Both repositories were verified **byte-identical pre-change** for all four shared skill files (`cmp` on `4fa7a527`/`cb03c2f` working trees). Chorais paths shown; Fugue equivalents share the digest.

| File | Pre-change SHA-256 |
|---|---|
| `fugue-governance/SKILL.md` | `64bc9cac2e86438f378c793df4cf14647a137e8d897c5069dd34e0b3fb3306e2` |
| `fugue-governance/work-model.md` | `2622ebd5a93d81c0d26e766b6bcbd925c2545aca1dacc5bc6b62eab05adff84f` |
| `fugue-tranche-open/SKILL.md` | `0cd391dc7769b5c604494cdf7d79abd635996ff94d9e7f58e8643edef18b7c5d` |
| `fugue-reconcile/SKILL.md` | `64ae5a3b2323a9871e197bf2cf0be1cbd4edcc6a69b00e0f8659378f121fc543` |
| `.fugue/work/README.md` (Chorais only) | `8fe91cbc2eccc15eccfbc4bab2dba3bf5d7bf17f98269c43a17fcd9145316d6b` |
| `.fugue/fugue-config.yaml` (out of scope, monitored) | `469ea00b3996dfb84ea4edd8fcd9e24fbc562f4610cfca53f53032dc307bf9c6` |

### Inventory

| Chorais integration | Fugue distribution counterpart | Baseline state |
|---|---|---|
| `.agents/skills/fugue-governance/SKILL.md` | `agents/fugue-governance/SKILL.md` | byte-identical, tracked in Chorais; **untracked** in Fugue |
| `.agents/skills/fugue-governance/work-model.md` | `agents/fugue-governance/work-model.md` | byte-identical; untracked in Fugue |
| `.agents/skills/fugue-tranche-open/SKILL.md` | `agents/fugue-tranche-open/SKILL.md` | byte-identical; untracked in Fugue |
| `.agents/skills/fugue-reconcile/SKILL.md` | `agents/fugue-reconcile/SKILL.md` | byte-identical; untracked in Fugue |
| `.fugue/work/README.md` | — none (see SD-D6) | Chorais-specific governed surface |

**Fugue `agents/` tracking disclosure.** The `agents/` directory in the distribution repository was **previously untracked** (roughly 74 files, including unrelated `adr-*` and `docs-*` skill trees). Only the four FM-M8-amended files were newly tracked by commit `dd847f7`. The remainder of `agents/` remains in its pre-existing untracked state; no unrelated file was added (FM8-SD-10). This is disclosed in the `dd847f7` commit message and here (FM8-SD-12).

---

## SD-D2: Skill Counterpart Mapping

Per `RAT-D6` surface schedule, verified against the actual Fugue tree before any modification (no counterpart invented from naming assumptions):

| # | Chorais file | Fugue counterpart | Verification |
|---|---|---|---|
| 1 | `.agents/skills/fugue-governance/SKILL.md` | `agents/fugue-governance/SKILL.md` | exists, byte-identical at baseline |
| 2 | `.agents/skills/fugue-governance/work-model.md` | `agents/fugue-governance/work-model.md` | exists, byte-identical at baseline |
| 3 | `.agents/skills/fugue-tranche-open/SKILL.md` | `agents/fugue-tranche-open/SKILL.md` | exists, byte-identical at baseline |
| 4 | `.agents/skills/fugue-reconcile/SKILL.md` | `agents/fugue-reconcile/SKILL.md` | exists, byte-identical at baseline |
| 5 | `.fugue/work/README.md` | **no counterpart** | Chorais-specific working-artefact surface; documented in SD-D6, not normalised |

Supporting Fugue-repository governance files (`agents/fugue-governance/contracts/`, `procedures/`, `governance/`) were inspected: they contain generic session-log references only, no FM-M8 conflict, no change required.

---

## SD-D3: FM-M8 Implementation and Equivalence Matrix

Amendments were drafted once against the ratified directive and applied with identical text to both repositories.

| # | File | Version | Amendment | Post-change digest (identical in both repos) |
|---|---|---|---|---|
| 1 | `fugue-governance/SKILL.md` | v1.7 → **v1.8** | New §8 subsection **"Project Working Artefact Lifecycle (FM-M8)"**: recognition within existing record classes; **no new record class, no new archive location**; **amended O-1 Authoritative Ownership Determination verbatim** (Authority instrument / owning programme state-domain records only; registry, future-concern register, provenance and directory proximity inform recommendations but never establish ownership; unresolved → O-2 retain-without-mutation); work-state transition authority discipline (PWA-6/CR-05 where applicable; classification never commissioning; historical records never rewritten to repair references — additive mapping records); ten-stage Work-State Preservation Pattern (controls, not permission). Forward-only adoption statement. + v1.8 changelog. | `f81daf3f9376eedbd292b53eedeaa4e3df65bb7a5f1b6487ed173e2ecf725d79` |
| 2 | `fugue-governance/work-model.md` | v1.2 → **v1.3** | New section **"Tranche Session Log (FM-M8)"**: narrative-only scope (work-unit creation, transitions, authority changes, governance observations, reconciliation outcomes, evidence references, acceptance/closure milestones); session log never duplicates the evidence corpus; external evidence cited by exact path + stable locator; governed evidence placement (existing locations first; no default `.fugue/work/` population; substantial in-flight artefact without a compliant home → narrow Authority working-surface determination); **mid-tranche establishment procedure** (identity anchor, disclose missing opening log, cite pre-establishment records, no retrospective duplication or backfill, active-tranche Working-State primacy preserved). Work Unit field/state/disposition/closure semantics unaltered. + v1.3 blockquote. | `136caa90246ca1e6b1db8aa1ce0e9103fc6e4beeb145189db92600e251970979` |
| 3 | `fugue-tranche-open/SKILL.md` | v1.9 → **v1.10** | New note **"Project working artefact alignment (FM-M8)"** in Record Locations and Naming: tranche opening is the sole lifecycle path to an active tranche; artefact existence is never commissioning, ownership or implementation authority; O-1 ownership; A-1..A-4 alignment outcomes. + v1.10 changelog. | `d1828f0f6bdab9d23f084aad417a590c5d14321914c38dbe2eb767e2ae377401` |
| 4 | `fugue-reconcile/SKILL.md` | v1.3 → **v1.4** | New section **"Work-State Preservation and Retirement Gates (FM-M8)"** after the Phase-3 disposition taxonomy: reconciliation consults the ten-stage Work-State Preservation Pattern; working-copy retirement only under applicable Authority **after** preservation verification; no historical rewriting to repair references; additive mapping records; owner-gated cross-programme transfer. + v1.4 changelog. | `b81633e93af8e979a76130d97d708c00cee2d7ed031f026010b554271037f940` |
| 5 | `.fugue/work/README.md` (Chorais only) | — | **"FM-M8 governance cross-reference"** section only: working-artefact surfaces remain governed by PWA-1..PWA-8; transitions now additionally subject to FM-M8 (O-1 ownership; no new working-artefact population by default where a governed record location is suitable; narrow working-surface determination). PWA rules themselves unchanged. | `615dd2be61ec107e6059957112d23a0dc934e837338cc8457defeddedd007bb0` |

### Equivalence verification

- `cmp` confirms all four shared skill files are **byte-identical across both repositories post-change** (exact equivalence — Addendum §4, strongest form).
- `.fugue/work/README.md` has no Fugue counterpart (SD-D6); equivalence n/a.
- **O-1 fidelity:** the O-1 text in the amended `fugue-governance/SKILL.md` was mechanically extracted (sed) and diffed against `RAT-D2-FM-M8-RATIFIED-DIRECTIVE-01.md`. The only difference is RAT-D2's heading prefix ("O-1 Authoritative Ownership Determination (AMENDED WORDING, ratification disposition §3):"), which is a record heading, not directive wording. The substantive O-1 wording is **verbatim identical**. The superseded FM-D10 O-1 draft wording was not implemented (FM8-I02).

### Diff statistics

Chorais commit `f2fefa6c`: 6 files, 493 insertions / 4 deletions (5 amendment files + issuance disposition recorded verbatim). Fugue commit `dd847f7`: 4 files, identical amendment text.

---

## SD-D4: Chorais Integration Validation

No automated test suite exists for governance-skill markdown; validation is structural and semantic re-reading against the ratified directive and FM-D5 scenarios S-1..S-6 (validated in the FM-M8 assessment) plus the ten-stage pattern. Results:

| Check | Result |
|---|---|
| Markdown structure intact (headings, tables, YAML frontmatter preserved; frontmatter descriptions untouched) | PASS |
| Version headers bumped and changelog entries added for all four skills (v1.8 / v1.3 / v1.10 / v1.4) | PASS |
| Amended O-1 present verbatim in `fugue-governance/SKILL.md` §8; superseded FM-D10 draft wording absent | PASS |
| Ten-stage pattern present in governance (§8) and reconcile (gates) with consistent stage sequence inventory → classify → verify ownership → authorise destination → preserve byte-faithfully → verify digests → additive mappings → assess dependencies → retirement eligibility → retire under Authority | PASS |
| S-1 (recognise project working artefact, no new class): governance §8 recognises artefacts within existing record classes | PASS |
| S-2 (ownership determination): O-1 amended wording + O-2 retain-without-mutation | PASS |
| S-3 (mid-tranche session log): work-model v1.3 procedure matches the adopted mechanism already applied to CHORAIS-MVP-ER-01 on 2026-12-15 (disclosure + no backfill + Working-State primacy); the live session log at `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` conforms to it | PASS |
| S-4 (retirement eligibility): reconcile v1.4 gates require verified preservation before Authority-authorised retirement | PASS |
| S-5 (cross-programme transfer): owner-gated; transfer never authorised by directory proximity (O-1) | PASS |
| S-6 (no automatic implementation authority): tranche-open v1.10 — artefact existence never commissioning or implementation authority; R-17-4 untouched | PASS |
| `.fugue/work/README.md` cross-reference additive; PWA-1..PWA-8 wording unchanged | PASS |
| CHORAIS-MVP-ER-01 and ECOS-F:17 session-log arrangements still described accurately by amended skills (forward-only; no restructuring required) | PASS |
| `.fugue/fugue-config.yaml` digest unchanged (`469ea00b…`) — no configuration change (FM8-I13) | PASS |
| Existing tranche lifecycle, five record classes, evidence hierarchy, DECOR, closure, ratification, mutation discipline — no rule altered (FM8-I03, FM8-I11) | PASS |
| ADR/FCQR/XM8 governance untouched; specialised precedence preserved (FM8-I10) | PASS |
| No historical record, session log (pre-existing), held work population, or completed Authority act modified (FM8-I15) | PASS |
| Frontmatter `description` of every amended skill unchanged (skill trigger semantics preserved) | PASS |

---

## SD-D5: Fugue Distribution Validation

Same checks applied to `fugue/agents/`:

- `cmp` byte-identity with Chorais post-change files: all four PASS — the Fugue copies therefore carry identical validated semantics; every table above applies unchanged.
- Existing generic session-log references in `agents/fugue-governance/{contracts,governance,procedures}/`: no conflict with the FM-M8 sections; no change needed or made.
- Repository-specific installation context: none of the four files contains Chorais-specific configuration; citation paths inside the amendments reference the Chorais governance-history corpus (`.fugue/history/governance/FM-M8/…`). This matches the **existing convention** (the v1.5–v1.7 changelog entries already do the same) and preserves exact equivalence; it is documented in SD-D6.
- Unrelated `agents/` content (gap-analysis note, `adr-*`, `docs-*` trees) untouched (FM8-SD-10).
- Frontmatter descriptions unchanged; skill trigger semantics preserved.

---

## SD-D6: Repository-Specific Difference Register

| # | Difference | Justification | Treatment |
|---|---|---|---|
| 1 | `.fugue/work/README.md` exists only in Chorais | It governs the Chorais Project Working Artefact Surface (PWA-1..PWA-8), which is a Chorais integration feature; the standalone Fugue distribution has no equivalent governed document | Left Chorais-only; **not normalised** (Addendum §3); its cross-reference cites the ratified directive by path+locator so a future Fugue equivalent can adopt the same control |
| 2 | Amendment citations point to `.fugue/history/governance/FM-M8/` (Chorais corpus) in both repos | Exact equivalence preferred and achieved by retaining identical text; consistent with pre-existing v1.5–v1.7 changelog convention; the cited directive is the authoritative ratified record | Documented here; semantic equivalence holds — same requirements, restrictions, decisions, and protections are enforced (Addendum §4) |
| 3 | Git tracking state differs: Chorais skills tracked; Fugue `agents/` was untracked | Pre-existing repository state, not produced by this implementation | Only the four FM-M8 files newly tracked in Fugue (disclosure in commit `dd847f7` and SD-D1) |

No repository-specific difference weakens any FM-M8 requirement, restriction, decision point, or specialised-record protection (FM8-SD-06).

---

## SD-D7: Dual-Repository Digest and Commit Record

### Post-change digests (SHA-256)

| File | Post-change SHA-256 | Cross-repo |
|---|---|---|
| `fugue-governance/SKILL.md` | `f81daf3f9376eedbd292b53eedeaa4e3df65bb7a5f1b6487ed173e2ecf725d79` | identical |
| `fugue-governance/work-model.md` | `136caa90246ca1e6b1db8aa1ce0e9103fc6e4beeb145189db92600e251970979` | identical |
| `fugue-tranche-open/SKILL.md` | `d1828f0f6bdab9d23f084aad417a590c5d14321914c38dbe2eb767e2ae377401` | identical |
| `fugue-reconcile/SKILL.md` | `b81633e93af8e979a76130d97d708c00cee2d7ed031f026010b554271037f940` | identical |
| `.fugue/work/README.md` | `615dd2be61ec107e6059957112d23a0dc934e837338cc8457defeddedd007bb0` | Chorais only |
| `.fugue/fugue-config.yaml` | `469ea00b3996dfb84ea4edd8fcd9e24fbc562f4610cfca53f53032dc307bf9c6` | unchanged from baseline |

### Commits (local only — NO remote push in either repository)

| Repository | Commit | Contents |
|---|---|---|
| Chorais | `f2fefa6c` | Issuance disposition recorded verbatim + five amendment files (`.agents/skills/fugue-governance/SKILL.md`, `work-model.md`, `.agents/skills/fugue-tranche-open/SKILL.md`, `.agents/skills/fugue-reconcile/SKILL.md`, `.fugue/work/README.md`) |
| Chorais | this commit | This evidence package + additive CHORAIS-MVP-ER-01 session-log entry + additive FM-M8-INDEX update (recorded in the commit message of this package's commit) |
| Fugue | `dd847f7` | Four FM-M8-amended files (byte-identical to Chorais). Commit message discloses: previously-untracked `agents/` → only the four FM-M8 files tracked; remainder of `agents/` left in pre-existing untracked state; no remote push, no publication, no release tagging (Addendum §9) |

### Out-of-scope files deliberately untouched

`.fugue/fugue-config.yaml` (digest unchanged); Fugue `agents/` untracked remainder (~70 files); existing session logs; ADR/FCQR/XM8 records; held D-ACT-1 work populations (25 HELD + RC-WS4-6); Chorais untracked strays (`.fugue/work/…RC-FCP…AGGREGATE-STRATEGY-ALL.md`, `chord-test-all-failures.json`).

---

## SD-D8: Distribution Readiness and Authority Completion Recommendation

**Distribution readiness (FM8-SD-14):** the four amended skills in `fugue/agents/` are content-identical to the ratified Chorais integration and validated against the ratified directive. From a content standpoint the Fugue distribution source is ready for end-user dissemination.

**Publication boundary (Addendum §9):** publication, dissemination, release tagging and remote pushes are NOT authorised by this implementation and remain subject to their established release governance. **Nothing has been pushed, published or tagged.** A future release-commission would additionally need to resolve the broader `agents/` untracked remainder (outside FM-M8 scope).

**Recommendation to the Authority:**

1. ACCEPT the FM-M8 governance implementation against FM8-I01..I16 and FM8-SD-01..SD-14 (all PASS below).
2. Confirm the standing publication boundary for the Fugue distribution source (no push/publication pending release governance).
3. Note that WS-5 remains separately commissionable under CHORAIS-MVP-ER-01 and is NOT OPENED by this implementation.

---

## FM8-I01..I16 — Implementation Acceptance Matrix

| ID | Requirement | Evidence | Result |
|---|---|---|---|
| FM8-I01 | Ratified directive recorded | RAT-D2 + issuance disposition recorded verbatim (Chorais `f2fefa6c`) | PASS |
| FM8-I02 | Amended O-1 implemented accurately | SD-D3 O-1 fidelity check: verbatim vs RAT-D2 (heading prefix only); superseded draft wording absent | PASS |
| FM8-I03 | Existing Governance Core classes unchanged | five record classes, evidence hierarchy, DECOR, closure, ratification, mutation discipline unaltered — amendment text states and diffs confirm (192/4-line diff confined to new sections + version markers) | PASS |
| FM8-I04 | Session-log rules operational | work-model v1.3 "Tranche Session Log (FM-M8)" section | PASS |
| FM8-I05 | Mid-tranche establishment supported | work-model v1.3 procedure; already exercised by the live CHORAIS-MVP-ER-01 session log (SD-D4 S-3) | PASS |
| FM8-I06 | Evidence-location rules operational | work-model v1.3 governed placement + `.fugue/work/README.md` cross-reference | PASS |
| FM8-I07 | Preservation pattern represented | ten-stage pattern in governance §8 and reconcile gates, consistent sequence | PASS |
| FM8-I08 | Retirement controls preserved | reconcile v1.4 gates: Authority-authorised retirement only after verified preservation; additive mapping records | PASS |
| FM8-I09 | Cross-programme approval enforced | O-1 (proximity never establishes ownership or authorises transfer); governance §8 transitions; reconcile gates | PASS |
| FM8-I10 | ADR/FCQR/XM8 precedence preserved | specialised lifecycles untouched; governance §8 states work-state rules subordinate to existing record-class lifecycle rules | PASS |
| FM8-I11 | Existing tranche lifecycles unaffected | tranche-open v1.10 adds an alignment note only; no lifecycle step changed | PASS |
| FM8-I12 | Forward-only adoption demonstrated | forward-only statements in all four skills + RAT-D5; no existing record, session log, or historical record modified (FM8-I15) | PASS |
| FM8-I13 | No unauthorised configuration changes | `.fugue/fugue-config.yaml` digest identical pre/post | PASS |
| FM8-I14 | Governance validation passes | SD-D4 / SD-D5 structural + semantic validation tables (no automated suite exists; method disclosed) | PASS |
| FM8-I15 | Historical evidence remains unchanged | no `.fugue/history/` record modified except additive FM-M8 corpus records; git diffs confined to the listed files | PASS |
| FM8-I16 | Implementation evidence attributable | this package; digests, commits, per-file matrices; acceptance explicitly Authority-reserved | PASS |

## FM8-SD-01..SD-14 — Distribution Addendum Matrix

| ID | Requirement | Evidence | Result |
|---|---|---|---|
| FM8-SD-01 | Both repositories identified and verified | SD-D1 (Chorais `f2fefa6c`, Fugue `dd847f7`; baselines `4fa7a527` / `cb03c2f`) | PASS |
| FM8-SD-02 | Existing distribution procedure inspected | Fugue `agents/` is the distribution source; no prescribed update process found; established skill-maintenance (versioned changelog) convention followed; Addendum §5 order applied | PASS |
| FM8-SD-03 | Every modified Chorais skill has a verified Fugue counterpart | SD-D2 mapping (4/4 verified; README correctly absent) | PASS |
| FM8-SD-04 | Ratified FM-M8 requirements implemented in both | SD-D3 amendment table applies identically to both | PASS |
| FM8-SD-05 | Semantic equivalence demonstrated | strongest form achieved: **exact** byte equivalence for all four files (`cmp`) | PASS |
| FM8-SD-06 | Repository-specific differences documented | SD-D6 register (3 entries, none weakening requirements) | PASS |
| FM8-SD-07 | Existing Fugue governance preserved | SD-D5; supporting Fugue governance files unchanged | PASS |
| FM8-SD-08 | ADR/FCQR/XM8 protections unchanged | no specialised-record file touched in either repo | PASS |
| FM8-SD-09 | Skill validation passes in both repositories | SD-D4 + SD-D5 tables | PASS |
| FM8-SD-10 | No unrelated skill modification | diffs confined to the five + four listed files; Fugue untracked remainder untouched | PASS |
| FM8-SD-11 | Pre-change and post-change digests recorded | SD-D1 (pre) and SD-D7 (post), SHA-256 | PASS |
| FM8-SD-12 | Git provenance recorded separately for each repository | Chorais `f2fefa6c` (+ this commit) and Fugue `dd847f7` with per-repo disclosures | PASS |
| FM8-SD-13 | No remote push performed | neither repo pushed; Fugue `origin/main` still `cb03c2f` | PASS |
| FM8-SD-14 | Distribution readiness assessed | SD-D8 | PASS |

---

## Stop-condition review

No stop condition of the implementation commission (§10) or the distribution addendum (§7) was triggered: the ratified O-1 was implemented faithfully; all counterparts were identified; exact equivalence held; no new record class, archive location, governance skill or configuration change was needed; no specialised lifecycle, historical record, or active tranche was touched; scope remained within the ratified directive; no standing pause was engaged.

## Residual concerns

1. **Fugue `agents/` untracked remainder** (~70 files incl. `adr-*`, `docs-*` trees and a gap-analysis note) predates FM-M8 and is outside this commission's scope; distribution-release governance will need to address it.
2. **Citation paths** inside the (byte-identical) amendments reference the Chorais governance corpus — consistent with existing convention; if the standalone Fugue repository later receives its own governance-history corpus, a future additive amendment may repoint citations. Recorded, not actioned.
3. **Publication** of the amended distribution skills remains subject to separate release governance (Addendum §9).

## Sign-off

Executor: Zed — implementation executed and evidenced under AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-01.
**This record does not self-certify completion.** The complete package is returned to the Authority for acceptance determination (issue disposition §12).
All thirteen standing pauses IN FORCE · R-17-4 and R-17-6 BINDING · CHORAIS-MVP-ER-01 OPEN AND ACTIVE · ECOS-F:17 OPEN AND ACTIVE · WS-5 NOT OPENED · no remote push, publication or release tagging in either repository.
