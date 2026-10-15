# Tranche DECOR — Batch P

> Working-state staging copy. Authoritative copy promoted to:
> conversation_history/HITL-3/Batch-P/DECOR.md

Status: ACTIVE (staged)
DECOR anchor: DECOR-X.9.1 — Title: HITL-3 Batch P Governed Cluster Capability Completion — activated 2026-10-12 by A2 opening authorisation (verbatim in session-log.md §5)
Charter provenance: TIER-1

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| P-S1 | Successor activation + unfencing authority | Successor-bounded activation lift (A1) and unfencing confirmation for the ChorusExecutor C1 act (A3.1), both expiring with Batch P closure. The ADR-RX-01 pause is explicitly not lifted and carries forward. |
| P-S2 | Provider-path certified-surface authority | Provider-path certified-surface behaviour-change authority granted for Batch P scope per charter §6 item 1, expiring with Batch P (A3.2). |
| P-S3 | Residual posture | xm8 lockdown-manifest residual stands as recorded by Decision 2: OPEN / TRACKED / OWNED / VISIBLE — not an opening blocker; corrected or ratified as recorded drift during Batch P reconciliation; never silently accepted; never silently removed. CLI Mode B transport wiring is re-routed to the ECOS entry-debt register (addendum §8 row 4). Legacy governance-field census is absorbed into Batch P SHOULD scope. |

Notes:

- Ruling IDs follow the confirmed proposal in `conversation_history/governance/BATCH_P_OPENING_AUTHORITY_PACKAGE.md` §7 (interview item 7 adopted as proposed); the tech lead may renumber while the tranche is open (Batch-O session-log note precedent).
- Batch-O-scoped standing rules O-S1–O-S8 (`conversation_history/HITL-3/Batch-O/session-log.md` §2) expired with Batch O; where their disciplines correspond to Fugue Governance Core or skill rules, they remain in force through those instruments. No additional P-ID standing rules were minted at this opening; standing-rule re-adoption is a charter-evaluation matter.
- Interview adoptions (2026-10-12): items 1–7 and 9–11 adopted exactly as proposed; item 6 amended (design-documentation permission added); item 8 anchor title replaced; item 12 protected-area expectations replaced. Verbatim capture in session-log.md §5.

## Mandate and Scope

Complete governed cluster cognition as LLM-executing and deployment-reachable while retiring remaining HITL-owned capability and governance debt prior to ECOS consideration (Decision 1 objective; charter §3–4) — advancing from materialised-and-demonstrated (deterministic, fenced, in-repo) to real LLM fan-out, retrievable per-run evidence, and installed-CLI reachability, under freshly recorded authority, without losing the governance-carriage, ceilings-before-fan-out, identity/determinism, and coverage guarantees Batch O established and ratified.

Interview item 6 addition (verbatim): "Creation of supporting design documentation within docs/design is permitted where materially useful to the tranche objectives and subject to existing governance controls."

Scope (charter §6, as approved by Decision 1):

1. C1 unfencing act — ChorusExecutor fence removal under its own recorded authority confirmation (P-S1/A3.1) and evidence of the resulting surface change (CS1).
2. Provider-backed governed cluster path — real LLM fan-out on the governed route, carriage/ceilings preserved (CS2).
3. CLI persistence, trace retrieval, verbose/debug characterisation — per-run evidence retrievable; Q7 verbose/debug half resolved evidentially or explicitly bounded (CS3).
4. Packaging — include `cognition*` and evidence installed-script reachability (CS4).
5. Capability re-assessment — updated truth-scale assessment of Batch P's own outcomes (charter §6 item 5, §11.5).

Conditional in-scope items (enter only with their own recorded authority): consensus/response-contract placement; route-level dissent-sourcing mandate (CS5 — Still Open, not granted by this opening). Absorbed per A3.5: legacy governance-field census (Batch P SHOULD scope); CLI Mode B transport wiring re-routed out (ECOS entry-debt register).

Candidate work streams CS1–CS5 (charter §10) are non-binding recommendations pending charter evaluation at the first work session.

### Non-Goals

- ADR-RX-01 implementation — standing pause "no ADR-RX-01 implementation" remains in force; not lifted (Batch-M session-log §39 L8564–8566; Batch-O DECOR.md L127; A1/A3.5).
- Memory integration (memory_outputs, CR-17, DP-3) and retirement programmes (CR-12/CR-13/CR-06) — unchanged destinations.
- Runtime posture forks ×3 (runtime-carriage, runtime-normalisation, in-recovery) — post-closure tech-lead authority decisions; not reopened.
- Sutarti internals assessment — future-activation territory; existence-level ceiling stands.
- Roadmap amendment of the replaced Batch O definition ("Full-System Determinism & SHA Pinning") — separate-authority roadmap matter.
- Foundations promotion into docs/design/ (Batch-N foundations material, reconciliation routing row 13) — separate authority activity. This non-goal is unaffected by the item 6 permission: the permission covers new supporting design documentation motivated by Batch P work; it neither lifts nor amends the foundations-promotion non-goal.
- Promotion application of approved baseline-review findings — separate authority review of PROMOTION_APPLICATION_PACKAGE.md; never a tranche activity.
- Re-litigating Batch O outcomes — reconciliation, ratification, and capability findings are accepted and closed.

## Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| Batch-O/reconciliation-report.md §Routing Table row 1; Batch-O/DECOR.md L20; charter §6.1/§10 CS1 | C1 unfencing act (ChorusExecutor fence removal) | CS1 | Adopted — under P-S1 (A1 + A3.1) |
| Routing row 2; BATCH_O_CAPABILITY_ASSESSMENT.md §11.2; charter §6.2/§10 CS2 | Provider-backed governed cluster path | CS2 | Adopted — under P-S2 (A3.2) |
| Routing row 7; assessment §11.7, §7 items 1–2; charter §6.3/§10 CS3 | CLI persistence, trace retrieval, verbose/debug characterisation | CS3 | Adopted — C2 accepted as SHOULD-scope open item (A3.3) |
| Routing row 8; assessment §11.8; pyproject.toml L33–34; charter §6.4/§10 CS4 | Packaging include `cognition*` + installed reachability | CS4 | Adopted |
| Charter §6.5/§11.5 | Capability re-assessment | Tranche-wide | Adopted |
| Routing rows 3–4; assessment §11.3–§11.4; charter §6 conditional/§10 CS5 | Consensus/response-contract placement; dissent-sourcing mandate | CS5 (conditional) | Still Open — requires own authority decisions; consensus-before-arbitration binding (O-R10) applies if contemplated |
| Routing row 9; ROADMAP_ADDENDUM_HITL-3_LINEAGE.md §8 row 4; Batch-O/state/active-tranche.md L103–104 | CLI Mode B transport wiring | ECOS entry-debt register | Deferred — re-routed per A3.5 |
| Routing row 10; Batch-O/state/active-tranche.md L106–107 | Legacy governance-field census | Batch P SHOULD scope | Adopted (absorbed) — per A3.5 |
| Reconciliation grant 2; Decision 2 (HITL-3_BATCH_P_PRE_OPENING_DECISIONS.md §1); assessment §9 | xm8 lockdown-manifest residual | Manifest-owning authority (identity UNKNOWN — never silently resolved) | Still Open — OPEN/TRACKED/OWNED/VISIBLE; corrected or ratified as recorded drift at reconciliation |
| tests/results/HITL-3/inter-tranche/batch-p-entry-baseline/ENTRY_BASELINE_RECORD.md §residual inventory; package §12 | Full-suite residuals R1–R3 (xm8; Batch-M M5S4A timeouts ×2; `tests/verification/test_fastlane_cli.py` intermittent failure) | Batch P reconciliation disposition inventory | Still Open — R3 routed to the verification-suite owning authority per Decision 2 discipline |
| Batch-M/session-log.md §39 L8564–8566; Batch-O/DECOR.md L127; charter §7 | ADR-RX-01 implementation | No destination — paused | Rejected for Batch P scope (WON'T); pause carried forward, not lifted |

## Inherited Constraints and Standing Pauses

Standing pauses:

- "no ADR-RX-01 implementation" — CARRIED FORWARD; not lifted (source: conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566; conversation_history/HITL-3/Batch-O/DECOR.md L127; .fugue/state/prior-tranche.md §Standing Pauses item 1; A1 explicitly does not lift it; A3.5 confirms).
- ChorusExecutor fence intact — the C1 unfencing act is unperformed; it may be performed only under P-S1 authority (A3.1) and is the natural first act (Routing row 1). (source: .fugue/state/prior-tranche.md §Standing Pauses item 3; charter §6.1; assessment §4 C1)

Inherited constraints (binding):

- Consensus-before-arbitration ordering (O-R10, evidenced and satisfied — Batch-O/DECOR.md L27; §O.9) binds any arbitration work, including CS5 if contemplated (charter §9 C1).
- Every Batch O grant expired with Batch O (O-R4; charter §8 "Authority Already Present: none post-closure"); the only live grants for Batch P are A1/A2/A3 as captured, embodied in P-S1/P-S2, all expiring with Batch P closure.
- Batch O programme records are protected post-ratification (Batch-O/DECOR.md L139–141); Batch P records cite them by path + locator, never duplicate them.
- xm8 residual ownership is external — the manifest-owning authority identity remains UNKNOWN (Decision 2; addendum §10 grant-2 model); the residual is never silently accepted or removed.
- Protected areas: docs/architecture/ approval-gated; docs/design/ writes permitted only per interview item 12 (supporting design documentation when justified by tranche work, subject to existing approval controls); no ADR activity authorised (item 12).

## Exit Expectations

- Charter evaluation of CS1–CS5 at the first work session; closure criteria set/confirmed there (Batch-O O-R6 precedent). Capability success criteria (charter §11 items 1–5) are conditional on the matching authority grants.
- Closure evidence: reconciliation of declared work against recorded programme outputs, with every DECOR item and work item dispositioned; deferred items routed only to destinations evidenced by recorded rulings or user statement.
- Full-suite residual disposition (addendum §3.6 condition 4): the xm8 residual is corrected or explicitly ratified as recorded drift at Batch P reconciliation (Decision 2); R2/R3 residuals dispositioned in the reconciliation inventory.
- Capability re-assessment on the truth scale re-answers the chain question for the new surface (charter §11.5).
- Test results recorded under tests/results/HITL-3/Batch-P/; fixtures under tests/fixtures/<purpose>/.
- Closure and ratification are tech-lead authority decisions, recorded verbatim in programme records; Fugue skills never close or ratify.
- On ratification, all Batch P programme records become protected (nominal protection; amendment only with explicit user approval).
- Standing pauses in force at exit unless lifted by recorded authority: "no ADR-RX-01 implementation". P-S1/P-S2 expire with Batch P closure — post-closure cluster execution/activation and unfencing require separate recorded authority.