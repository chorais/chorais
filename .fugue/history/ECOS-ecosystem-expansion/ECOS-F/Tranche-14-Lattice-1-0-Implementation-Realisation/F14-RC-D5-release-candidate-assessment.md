# F14-RC-D5 — Release Candidate Assessment (F14-RC-D5)

> Work unit: **ECOS-F:14:5** — Lattice 1.0 Release Candidate Assessment
> Commission: AUTHORITY-ECOS-F-14-5-COMMISSION-01 (§8–§10, RC-6/RC-7)
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-5-REVIEW-01.

## 1. Release Candidate positioning

**RC-P-1 — What can a user do today?**

An operator can, today, through the CLI and without implementation knowledge:

- configure and switch providers (Filesystem / SQLite / Postgres) by configuration only;
- create, show, query, list, retire, verify, export and import assertions with full
  lifecycle and UPS-2 evolution (successor chains, tip authority, retained history);
- create, show, query, list, verify (and export/import) perspectives, lenses and engrams;
- derive and validate topology (lattice/family/sub-lattice/boundary), render the graph;
- assign, resolve, verify, trace and explain canonical `address://` identities for all
  45 mapped object classes; look up addresses by class/scheme;
- run the DM-1 discovery chain end-to-end with deterministic, monotonic, fail-closed
  behaviour, and receive honest content-free visibility denials where classification
  withholds;
- run the registry operations (create/update/remove/enumerate/search/query/validate/
  reconcile/export/audit/families);
- execute the seven canonical scenarios (LS-1..LS-7) as automated tests, CLI scripts or
  human walkthroughs with identical behaviour;
- run the three-provider canonical end-to-end workflow (ADDENDUM-05 Scenarios A/B/C).

The operator **cannot** today: retrieve perspective/lens/engram content (B-7 fail-closed
withholding); mutate perspectives/lenses/engrams (UPS-9); influence discovery by
perspective, lens or confidence; generate understanding or engrams through machinery
(echo producer / operator craft); re-evaluate knowledge; obtain roles/permissions or
record-path attribution; or integrate programmatically (CLI-only boundary).

**RC-P-2 — What understanding capabilities are deferred to F:15?**

Exactly the ten AD-14-UL-3 domains adopted under COND-B (see F14-RC-D3 §1), plus the
routed additions (PSU-004 identity/roles/permissions/attribution; Signal class;
retired-content plane; content-visibility posture; programmatic surface).

**RC-P-3 — What claims may legitimately be made about Lattice 1.0?**

- Lattice 1.0 Infrastructure is substantially realised: registry, addressing, topology,
  discovery, resolution, lifecycle, verification, provider abstraction, CLI operability,
  object addressability — all gate- and scenario-evidenced, reviewed and preserved.
- Lattice behaves differently from a conventional database in precisely the preservation
  senses the corpus demonstrates: competing understanding, historical lineage, contextual
  definitions, knowledge evolution, and explainable, content-free denials.
- The behavioural claims bounded by the Canonical Scenario Corpus (COND-DS-C) are the
  authoritative claim surface.

**RC-P-4 — What claims may not yet be made?**

- That Lattice is an Understanding Platform: no interpretive capability is realised
  (WTW-10-B).
- That discovery varies by perspective or lens (G-1 — digest-proven false today).
- That retrieval is confidence-aware (G-5).
- That understanding or engrams are machine-produced, matured or re-evaluated (G-2,
  WTW-8).
- That the platform supports multi-actor identity, roles, permissions or attribution
  (PSU-004).
- That cross-estate federation/collaboration exists (D-3 standing pause; authorised-absent).

## 2. Mandatory release statement — recommendation

> Lattice 1.0 Infrastructure is substantially realised.
> The Understanding Layer is defined, stored and addressable
> but not yet behaviourally realised.
> Interpretive behaviour remains F:15 scope.

**Recommendation: ACCEPT.**

Basis: the statement is a verbatim restatement of the position the Authority itself
adopted twice — COND-D (release positioning) of
AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01 and §4–§7 of
AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-DISPOSITION-01 — and this assessment's
independent evidence pass (F14-RC-D2 capability classification, D11/D12, corpus Mode A
7/7 PASS) found nothing that contradicts it and nothing requiring modification. No
capability was found promotable beyond the statement's terms, and no implemented
capability was found overstated by it. MODIFY would require new evidence; none exists.
REJECT would contradict the Authority's own adopted record.

## 3. Closure readiness — EC-14-A..EC-14-M

Definitions per AUTHORITY-ECOS-F-14-OPENING-COMMISSION-01 §9. Impacted criteria are
issue-typed (Infrastructure / Interpretive / Governance) per commission §10.

| Criterion | Assessment | Issue type & disposition |
|---|---|---|
| EC-14-A All implementation workstreams complete | **SATISFIED** (as commissioned) — WS-14-A, WS-14-B (+2B), WS-14-C (+3B), F:14:4, F:14-DS all executed, reviewed/accepted, preserved. Mesh/federation were never commissioned into any workstream (authorised-absent, F14-ARCH-1 Option B) | Governance — closure review should record the never-commissioned posture explicitly |
| EC-14-B Registry implementation complete | **SATISFIED** | — F14-1-D1..D6; WS-14-A review PASS |
| EC-14-C Addressing implementation complete | **SATISFIED** | — F14-2-D2, F14-2B-D1..D5; WS-14-B review PASS; AC-21..26 |
| EC-14-D Topology implementation complete | **SATISFIED** | — F14-2-D1/D4/D5; WS-14-B review PASS |
| EC-14-E Mesh implementation complete | **PARTIAL** — not realised; machinery reserved, single-estate posture **machine-verified absent** (AB-1..7 PASS) | Governance — authorised-absent per F14-ARCH-1 Option B + ADR-0149/ADR-0150 + D-3 standing pause. **Not silently marked satisfied** (F:14:4 review §9 instruction); closure requires the Authority to ratify that authorised absence satisfies EC-14-E |
| EC-14-F Federation implementation complete | **PARTIAL** — same posture as EC-14-E | Governance — same disposition required |
| EC-14-G CLI implementation complete | **SATISFIED** | — F14-3-D1..D10, F14-3B-D1..D9; CG-C-1..10 gates |
| EC-14-H Human testing completed | **SATISFIED** | — U-1..U-8 walkthroughs; three-provider operator workflow (66 commands, all exit 0); DS walkthroughs |
| EC-14-I Usability review completed | **SATISFIED** | — F14-3-D3/D4; DS Operator Runbooks (F14-DS-D3) adopted |
| EC-14-J Verification suite green | **SATISFIED** — Mode A 7/7 PASS at DS execution; all workstream gates green at acceptance. Re-run at closure review recommended as confirmation, not as new discovery | — |
| EC-14-K No unresolved Critical findings | **SATISFIED** — zero Critical findings across all reviews; Majors are routed/boundary-classified (WTW-1/2/10), not defects | — |
| EC-14-L Lattice 1.0 release candidate assembled | **PARTIAL** — the preserved implementation baseline (lattice `62296fa` → … → `4cc637f`), the verification estate, the adopted Scenario Corpus, and the F14-RC-D1..D6 assessment estate together constitute the release-candidate record; final assembly confirmation is a closure-review act | Governance — the §9 release statement requires Authority adoption (this assessment recommends ACCEPT) |
| EC-14-M Authority review completed | **PARTIAL** — this commission is the pre-closure evidence base; AUTHORITY-ECOS-F-14-5-REVIEW-01 and the F:14 closure review remain outstanding | Governance — by design |

**RC-7 — Is F:14 closure supportable?** **Yes, under WTW-10 Option A**, subject to:
(i) closure review confirmation that all F:14 obligations are otherwise met; (ii) the
Authority ratifying authorised absence for EC-14-E/F; (iii) adoption of the §9 release
statement; (iv) all open findings (F14-RC-D4) carrying forward without silent closure.
Closure of F:14 and completion of the Lattice programme vision remain non-equivalent
(AD-14-UL boundary; AUTHORITY-ECOS-F-14-4-DECISION-01 §7).

## 4. RC-6 answer

**What is Release Candidate quality?** The infrastructure substrate (the ten WTW-10-A
domains) is release-candidate quality: reviewed, gate-proven, provider-equivalent,
regression-corpus-protected, and preserved. The understanding concepts are at
infrastructure-object quality only; their behavioural aspirations are out of the 1.0
release position by adopted Authority determination, not by omission.
