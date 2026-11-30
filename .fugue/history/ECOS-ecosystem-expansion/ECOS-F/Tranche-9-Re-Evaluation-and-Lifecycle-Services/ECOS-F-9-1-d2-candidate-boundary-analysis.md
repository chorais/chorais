# ECOS-F:9:1 — D-2: Candidate Boundary Analysis

> Deliverable of ECOS-F:9:1 (commission §4 D-2; review only). Executor:
> Fugue agent · Date: 2026-11-27. Commission questions served: Q8, Q6
> (AC-9-1-1, AC-9-1-2, AC-9-1-5).
>
> **Status: RECOMMENDATION.** Every disposition below is a recommendation
> to the Authority; nothing is ratified by this document. Ratification is
> an Authority act (expected through AUTHORITY-ECOS-F-9-1-REVIEW-01
> consideration — PROPOSED, NOT OPENED).

## 0. Candidate provenance and an ID-space note

The candidates EX-9-1..EX-9-9 and SR-1..SR-7 were produced by :9:0 D-4
(COMPLETE · ACCEPTED). **Note:** commission §6 reuses the labels
EX-9-1..EX-9-9 for the *work unit's own non-objectives* (no RE-EVALUATE
implementation, no algorithm specification, no lifecycle/scheduling/
stimulus implementations, no distributed machinery, SI-1/M-7 unmodified,
no paused capabilities opened). These are **:9:1-scoped** and expire with
this work unit; they are **not** the tranche boundary candidates. The
tranche boundary candidates (:9:0 D-4) govern the whole tranche. D-6
carries a recommendation to disambiguate the two ID spaces in the
ratified record. No candidate is evaluated against the wrong text below.

## 1. Exclusion candidates (EX-9-1 .. EX-9-9)

| # | Candidate (verbatim from :9:0 D-4) | Disposition | Justification |
|---|---|---|---|
| EX-9-1 | Distributed runtime machinery; distributed discovery execution; federation runtime; mesh propagation | **ACCEPT WITH CLARIFICATION** (recommended modification) | Grounded: SI-1 (reformulation §3.2 L79–81, L91–92); DA-FC-03/04; thirteen pauses. Recommended clarification per AUTHORITY-RC-9-0-1-DISPOSITION-01 (RF-RC-3, AD-RC-2, AD-RC-3): EX-9-1 excludes distributed **execution machinery**; it does **not** exclude governed consumption of **distributedly-originating artefacts** (permitted, RF-RC-3) — and "distributed discovery" must not be conflated with "distributed execution" (Authority finding). The clarified text preserves the exclusion and prevents both over-reading (blocking M7-2 consumption of distributedly-originating Understanding artefacts) and under-reading (smuggling in distributed machinery via M7-9-contradicting designs). |
| EX-9-2 | Platform surfaces (auth, secrets, operational exposure surfaces) | **ACCEPT unchanged** | EX-3 routing (F:8 opening determination L210–246) is settled; BRIEF F:10 watch item confirms destination. No F:9 capability requires platform-surface ownership (M7-1..M7-10 achievable without it — see D-5). |
| EX-9-3 | Advanced repository operations | **ACCEPT unchanged** | EX-4 routing settled; F:11 destination. Lifecycle machinery consumes the certified Store seam (SR-2) and builds no repository operations. |
| EX-9-4 | Provider onboarding | **ACCEPT unchanged** | BC-5 lineage routes onboarding to ECOS-G; F:9's provider contact is limited to consuming the certified provider-independence estate (M6-9) and the FCQR-8-03 forward question (EX-9-9). |
| EX-9-5 | Registry Architecture modification; ADR amendment; D-CON amendment | **ACCEPT unchanged** | Prohibited to any executor in all events (Authority-only acts); corpus ADR-0151..0159 + D-CON-1/2/3 frozen; commission §5 consumes the accepted F:8 estate unaltered. |
| EX-9-6 | Paused-capability opening | **ACCEPT unchanged** | Thirteen standing pauses UNLIFTED (F:8 closure §7); A1 discipline (no pause names ECOS-F:9). Scheduling "as pause permits" (corpus M-7 wording) remains pause-gated — pause-gated elements are UNCHANGED, not abandoned (P-6). |
| EX-9-7 | Trust persistence, trust propagation, scheduler-driven trust decisions, runtime-level trust caching | **ACCEPT unchanged** | Binding trust doctrine (ECOS-CON-TRUST-01 lineage; :8:V-01 RF-4; reformulation §3.2 L89–92). Directly enforces M7-5 (re-evaluation never persists trust content) and complements SR-3. |
| EX-9-8 | Understanding redefinition; Engram construction or governance by re-evaluation | **ACCEPT unchanged** | Understanding Boundary Clause + canonical B-1..B-5 (AUTHORITY-RC-8-6-1-DISPOSITION-01); F:8 doctrine. Re-evaluation consumes Understanding artefacts (M7-2) and never constructs or elevates them (SR-5; B-1..B-5). |
| EX-9-9 | Acceptance of FCQR-8-03 as scope | **ACCEPT unchanged** | FCQR-8-ECOS-F-8-FORWARDING.md L46–52 records the provider-variance question as a routed question / Opportunity, not an obligation. F:9 may *disposition* the question (D-7 recommends :9:2 certification-mapping timing) without absorbing it as scope. |

## 2. Separation-requirement candidates (SR-1 .. SR-7)

| # | Candidate (verbatim) | Disposition | Justification |
|---|---|---|---|
| SR-1 | Re-evaluation never grants | **ACCEPT unchanged** | Direct extension of the certified "Assessment Never Grants" doctrine (Tranche-7 closure record L115–117) to the re-evaluation surface. Enforces M7-8 (governed, auditable lifecycle progression): every re-evaluation outcome routes through governance (SR-2); zero grant paths. |
| SR-2 | Lifecycle surfaces traverse the certified path | **ACCEPT unchanged** | Reformulation §3.2 (consume the demonstrated governed execution path, do not rebuild one). Protects the F:5..F:8 certified estate; underwrites M7-6/M7-7 (replay and boundary doctrine respected) by construction. |
| SR-3 | Trust is use-time only | **ACCEPT unchanged** | Layer-B posture; pairs with EX-9-7 to enforce M7-5. No scheduling or triggering decision may cache, persist or propagate a trust verdict. |
| SR-4 | Provenance monotonicity survives lifecycle events | **ACCEPT unchanged** | CR-5 AppendOnlyLineage (:8:9 RF-3). Enforces M7-4 (provenance-traceable re-evaluation): lifecycle events append lineage, never rewrite. |
| SR-5 | Boundary identifiers are canonical | **ACCEPT unchanged** | AUTHORITY-RC-8-6-1-DISPOSITION-01 CD-2 (B-1..B-5 sole canonical identifiers; DP-6-5 = source mapping). Keeps any Engram-adjacent lifecycle design inside the certified boundary vocabulary (M7-7). |
| SR-6 | Single-node posture stands | **ACCEPT unchanged** | SI-1 operationalised for F:9 design. Directly enforces M7-9 (no distributed execution capability required). Pairs with EX-9-1 (clarified). |
| SR-7 | Doctrine contact discipline | **ACCEPT unchanged** | D-CON-1 CR-3 posture carried from the F:8 DECOR: boundary-approaching proposals route to the Authority and pause affected work; no automatic resolution. This is the tranche's standing anti-aggregation escape valve (Q7). |

## 3. Interaction with prior constraints (Q6)

- **SI-1 × F:9:** binding without modification (AD-RC-1). F:9 operates
  single-node (SR-6); distributed *artefact consumption* is permitted
  (RF-RC-3) and is exactly what M7-2 requires of Understanding
  integration; distributed *execution machinery* is excluded (EX-9-1
  clarified). No tension remains after the RC-9-0-1 disposition.
- **EX-1 × F:9:** EX-1 removed RE-EVALUATE from F:8 and routed it here;
  F:9 realises it (S-1) atop the certified :7:3 foundations. EX-1 does
  not constrain *how* beyond the certified substrate — the constraints
  are SR-1..SR-7 and the governing M-7 definition.
- **EX-2 × F:9:** EX-2 routed Runtime & Lifecycle Services here. The
  ratified scope is the *revised* reformulation §3.2 scope (S-1..S-4) —
  machinery consuming the governed execution path — not an unlimited
  "runtime" grant (see D-1 finding F-9-1-D1-3 and the D-3 orchestration
  analysis).
- **EX-3/EX-4 × F:9:** respectively restate EX-9-2/EX-9-3 — platform
  surfaces and repository operations stay out; destinations F:10/F:11
  unchanged.
- **Commission §5 governing constraints:** AUTHORITY-M-7-DEFINITION-01,
  SI-1, AUTHORITY-RC-9-0-1-DISPOSITION-01 and the F:8 closure review are
  consumed unaltered; no candidate disposition modifies any of them.

## 4. Finding

**F-9-1-D2-1.** Sixteen candidates reviewed: recommended dispositions are
**15 × ACCEPT unchanged** and **1 × ACCEPT WITH CLARIFICATION** (EX-9-1,
harmonised with the RC-9-0-1 disposition); **0 × REJECT**. Every
candidate is grounded in binding prior doctrine; the single modification
tightens rather than loosens the perimeter. AC-9-1-1, AC-9-1-2 and
AC-9-1-5 are served.

*End of D-2.*
