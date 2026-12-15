# AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-01

**Status:** DRAFT FOR AUTHORITY ISSUE — prepared per ratification disposition §14 ("The Authority directs preparation of: AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-01"). This document **does not authorise implementation**. It becomes operative only upon Authority issue.
**Prepared:** 2026-12-15 · **Executor:** Zed · **Programme:** Fugue Methodology · **Marker:** FM-M8 (RATIFIED)
**Governing instruments:** AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01 (+ Addendum FM-M8-SKILL-DISTRIBUTION-01, binding) · FM-M8 assessment package (`.fugue/history/governance/FM-M8/`)

---

## 1. Purpose

Operationalise the ratified FM-M8 directive (Work-State and Tranche Lifecycle Model) through bounded amendment of existing Fugue governance skills and supporting instructions (Option A), applied consistently across both the Chorais integration and the Fugue distribution repository, per Addendum FM-M8-SKILL-DISTRIBUTION-01.

No new skill, record class, disposition process or approval hierarchy is authorised. No configuration change is authorised (ratification §6).

## 2. Amended directive of record

The operative text is `RAT-D2-FM-M8-RATIFIED-DIRECTIVE-01.md` — FM-M8 **RATIFIED** with the §3 O-1 amendment ("Authoritative Ownership Determination"): ownership is established by Authority instrument or state-domain records; registry, future-concern register, provenance and related records inform recommendations only and never independently establish ownership or authorise transfer; unresolved ownership routes to O-2 (retain without mutation; return for Authority determination).

## 3. Implementation surfaces

### 3.1 Chorais integration (`chorais/.agents/skills/`, `chorais/.fugue/work/`)

| # | Surface | Intended amendment (per FM-D9 impact matrix, bounded) |
|---|---|---|
| S-1 | `fugue-governance/SKILL.md` | Bounded §8/§9 subsection: recognise project working artefacts within existing record classes; ownership determination per amended O-1; work-state transition requires applicable Authority; no new record class |
| S-2 | `fugue-governance/work-model.md` | Session-log rules S-1..S-5 operational: narrative-only scope, mid-tranche establishment procedure (anchor, disclosure, pre-establishment references, no backfill), path+locator citation, active-tranche Working-State primacy |
| S-3 | `fugue-tranche-open/SKILL.md` | A-1..A-4 cross-reference: commissioning discipline, closed-tranche protection, tranche-creation requirements; consistency with existing anti-bleed rules |
| S-4 | `fugue-reconcile/SKILL.md` | H/R gate cross-references: ten-stage preservation pattern, retirement eligibility controls, reference-mapping checks in reconciliation procedure |
| S-5 | `.fugue/work/README.md` (PWA-1..8) | E-2 pointer: substantial in-flight artefact without a compliant home requires a narrow Authority working-surface determination; no default work populations |

### 3.2 Fugue distribution counterparts (`fugue/agents/` — paths verified 2026-12-15)

| Chorais surface | Verified counterpart |
|---|---|
| S-1 | `agents/fugue-governance/SKILL.md` |
| S-2 | `agents/fugue-governance/work-model.md` |
| S-3 | `agents/fugue-tranche-open/SKILL.md` |
| S-4 | `agents/fugue-reconcile/SKILL.md` |
| S-5 | **No counterpart** — `.fugue/work/README.md` remains Chorais-specific (documented in SD-D2; not normalised) |

Additional inspection before amending: `agents/fugue-governance/{contracts,governance,procedures}/` may reference work-state rules and are consistency-check surfaces (Addendum §5).

## 4. Mandatory pre-modification controls (ratification §14)

Before any skill file is modified:

1. Record current digests (SHA-256) and versions of every affected file **in both repositories**, plus `.fugue/fugue-config.yaml` (demonstrating no change).
2. Verify skill-maintenance and distribution conventions in both repositories; where the Fugue distribution process prescribes a different order, it takes precedence (Addendum §5).
3. Prepare minimal amendments against RAT-D2 only; no scope creep beyond FM-M8.
4. Preserve current behaviour outside FM-M8 (no unrelated rule touched — FM8-SD-10).
5. Establish migration and regression checks (e.g., re-reading the amended skills against scenarios S-1..S-6 of FM-D5 and the ten-stage pattern; validating that CHORAIS-MVP-ER-01 and ECOS-F:17 session-log arrangements remain described accurately).
6. Confirm specialised-lifecycle compatibility (ADR/FCQR/XM8 precedence P-1..P-2 unchanged).
7. Record rollback procedure (git revert per repository) and preservation requirements.

## 5. Acceptance matrices (all mandatory)

### 5.1 Ratification §14 — FM8-I01..I16

FM8-I01 Ratified directive recorded · FM8-I02 Amended O-1 implemented accurately · FM8-I03 Existing Governance Core classes unchanged · FM8-I04 Session-log rules operational · FM8-I05 Mid-tranche establishment supported · FM8-I06 Evidence-location rules operational · FM8-I07 Preservation pattern represented · FM8-I08 Retirement controls preserved · FM8-I09 Cross-programme approval enforced · FM8-I10 ADR/FCQR/XM8 precedence preserved · FM8-I11 Existing tranche lifecycles unaffected · FM8-I12 Forward-only adoption demonstrated · FM8-I13 No unauthorised configuration changes · FM8-I14 Governance validation passes · FM8-I15 Historical evidence remains unchanged · FM8-I16 Implementation evidence attributable.

### 5.2 Addendum §6 — FM8-SD-01..SD-14

FM8-SD-01 Both repositories identified and verified · FM8-SD-02 Existing distribution procedure inspected · FM8-SD-03 Every modified Chorais skill has a verified Fugue counterpart · FM8-SD-04 Ratified FM-M8 requirements implemented in both · FM8-SD-05 Semantic equivalence demonstrated · FM8-SD-06 Repository-specific differences documented · FM8-SD-07 Existing Fugue governance preserved · FM8-SD-08 ADR/FCQR/XM8 protections unchanged · FM8-SD-09 Skill validation passes in both repositories · FM8-SD-10 No unrelated skill modification · FM8-SD-11 Pre-change and post-change digests recorded · FM8-SD-12 Git provenance recorded separately for each repository · FM8-SD-13 No remote push performed · FM8-SD-14 Distribution readiness assessed.

**A successful Chorais-local amendment alone does not satisfy acceptance** (Addendum §2).

## 6. Deliverables

RAT-D6 schedule inputs plus SD-D1..SD-D8 (Addendum §8): SD-D1 dual-repo baseline and skill inventory · SD-D2 skill counterpart mapping · SD-D3 FM-M8 implementation and equivalence matrix · SD-D4 Chorais integration validation · SD-D5 Fugue distribution validation · SD-D6 repository-specific difference register · SD-D7 dual-repo digest and commit record · SD-D8 distribution readiness and completion recommendation. Deliverables are recorded in this FM-M8 package directory as `IMPL-D*`.

## 7. Stop conditions

Addendum §7 in full: counterpart not identifiable; conflicting authoritative skill versions; distribution process prohibits the amendment; semantic equivalence not demonstrable; change outside FM-M8 scope required; governance weakened; specialised lifecycle bypassed; distribution/packaging change requiring additional authority. Plus ratification §15 stop conditions. Additionally: any need to modify `.fugue/fugue-config.yaml` returns an exact proposal for Authority consideration rather than proceeding.

## 8. Boundaries

- Local commits in both repositories permitted; **no remote push, publication, release tagging or end-user distribution** (Addendum §9).
- Forward-only adoption (R-6); no retrospective restructuring of session logs or historical records.
- All thirteen standing pauses, R-17-4, R-17-6, PWA-6/CR-05 and ADR/FCQR/XM8 lifecycles remain binding.
- WS-5 remains NOT OPENED; this commission neither opens nor gates WS-5.
- Governance-skill modification begins **only when this commission is issued by the Authority**.
