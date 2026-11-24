# DEMO-AL2 Authority Questions

**Work Item:** E-1 (Beat Inventory & Narrative Methodology)
**Tranche:** DEMO-AL:2 Narrative Alignment
**Programme:** DEMO-ALIGNMENT
**Authority Basis:** DEMO-AL:2-E1 (Q1–Q3 commissioned); executor-proposed Q4–Q7
**Status:** RECOMMENDATIONS ONLY — no decision executed
**Date:** 2026-11-24

---

## Q1 — Narrative Methodology Ratification

**Question:** Ratify the PROVE / SHOW / EXPLAIN / DEFER / REMOVE classification
model as the DEMO-AL:2 disposition methodology.

**Recommendation:** **RATIFY as proposed** in
`DEMO-AL2-METHODOLOGY-PROPOSAL.md`:

1. Five mutually exclusive definitions with the mutuality matrix.
2. First-failure precedence decision tree (capability → display → wording).
3. Class authority boundary: PROVE/SHOW/EXPLAIN in-tranche correctives;
   DEFER/REMOVE authority-gated with recorded destination / provenance trail.
4. Inherited constraints (A2 re-route discipline, D-A scope, C9 destination,
   P6 truthful-Unknown design, simulator-evidence prohibition).

**Rationale:** the model is total (every inventoried state maps to exactly one
class), conservative (corrective classes cannot touch functionality), and
consistent with DA-P1, DA-R2, AD-DA-02, and the R-6 preserve-on-remove
direction. Any authority amendments should be recorded verbatim in the
session log before E-2 begins.

---

## Q2 — C11 Story-Twin Disposition

**Question:** Confirm the disposition of the C11 fabricated story twin.

**Recorded state:**

- `/story` route and `StoryModeGenerator` UI pathway: **fully archived** at
  `archive/DEMO-ALIGNMENT/chorais/web/routes/runtime.py:67–98` (fabricated
  story steps); unmounted anywhere live.
- Orphan remainder: `StoryModeGenerator` implementation exported from
  `chorais/runtime/user_runtime/__init__.py:24–77` (`story_mode.py:51`) with a
  live unit test (`tests/unit/test_user_runtime_story_mode_x27.py`) — no
  consumer since the route's archival.

**Recommendation:**

1. **Confirm archival as the final disposition** of the `/story` twin —
   consistent with R-6 preserve-on-remove; no further action needed on the
   archived route.
2. **Route the orphaned `StoryModeGenerator` export to DEMO-AL:4 intake** for
   recovery-or-retire assessment (SI-12 pattern), with its unit test carried
   alongside. No deletion now; the orphan is truthful code awaiting an owner.

**Alternative:** immediate retirement of the orphan export — not recommended,
as the R-6 direction and P7-WP-7 "unmounted ≠ valueless" finding both favour
intake routing over deletion.

---

## Q3 — C9 Destination Confirmation

**Question:** Confirm the destination for C9 (broken `chorais-web` container
entrypoint) — previously flagged for DEMO-AL:4 intake review.

**Recorded state:** the Dockerfile entrypoint defect
(`docker/web/Dockerfile:61–65, :80–84`) is one of **four** resurrection paths
for the retired surface estate:

1. Docker entrypoint (C9 proper) — broken, would start `chorais-web`;
2. `docker-compose.yml:83–88` service started by `make docker-up`;
3. `pyproject.toml:22–30` console script, verified by `install.sh:216`;
4. `chorais/web/app.py:82–87` still mounting stress + chaos routers, so any
   resurrection serves unratified beats.

**Recommendation:** **CONFIRM C9 → DEMO-AL:4 intake review, with scope
expanded** beyond the Dockerfile lines to the full resurrection-path set
listed above (compose service, console script, install verification, app.py
router mounts). Rationale: partial correction leaves three working
resurrection routes; the risk (RISK-R5-5) is estate-wide, so the review must
be estate-wide.

**Interim position:** no executor action; paths remain dormant-but-reachable
until intake rules on them.

---

## Q4 — (Proposed) Registry Export/Merge Fabricated Stubs

**Question:** How should the live fabricated-success stubs
`POST /api/registry/export` (`api.py:602–618`, returns `{"status":"exported"}`)
and `POST /api/registry/merge` (`:620–635`, returns `{"status":"merged"}`) be
dispositioned? These are the only live HIGH-severity fabricated-narrative
beats found (RISK-R1-1, RISK-R1-2).

**Recommendation:** **Truth-correct both stubs to structured denial** — the
`/api/registry/local` 501 pattern (AD-P7-REVIEW-01 D-D: truthful absence
preferred to placeholder behaviour) — executed as a **Truthfulness Correction
under AD-DA-02**, in the E-2/execution phase once methodology is ratified.

**Constraint:** both stubs are A2-lineage (debt register §A1 canned-response
row); any touch is an explicit recorded re-route under the debt register
disposition rule. Authority confirmation here **is** that recorded re-route.

**Alternative:** recorded DEFER with destination. Not recommended — unlike the
truthful-501 estate, these stubs actively fabricate success on the governed
origin, which contradicts the P6 truthful-surface posture.

---

## Q5 — (Proposed) Dormant OAuth Front-End Clients

**Question:** D-A (AD-P7-REVIEW-01) retired OAuth from the front-end surface
while retaining backend capability. Dormant client code remains at
`presence/src/lib/api/auth.ts:41–52` calling `/auth/login/{microsoft|google}`
— routes that do not exist on the origin.

**Recommendation:** **REMOVE the dormant front-end client code paths
(archival per R-6),** so the surface layer matches the D-A ruling and no
demonstration or development path implies OAuth login capability the origin
does not serve. Backend OAuth capability remains untouched, per D-A.

**Alternative:** retain as recorded DEFER. Not recommended — the code does not
target a planned recovery destination and is silently misleading.

---

## Q6 — (Proposed) Retired-Surface Resurrection Paths & Stale Guidance

**Question:** Should the residual resurrection affordances and stale
installation/support guidance be dispositioned now?

Scope: compose service (`docker-compose.yml:83–88`), console script +
install verification (`pyproject.toml:22–30`, `install.sh:216`),
`app.py` stress/chaos mounts (`:82–87`), README quickstart no-op
(`README.md:88–94`), broken INSTALL link (`README.md:85`).

**Recommendation:** **Split by class:**

1. **Q6a — Affordances** (compose service, console script, install
   verification, app.py mounts): route to the expanded **C9/DEMO-AL:4 intake
   review** per Q3. No executor action now.
2. **Q6b — Stale documentation** (README quickstart, broken link):
   in-tranche **SHOW/EXPLAIN corrective** once methodology is ratified —
   documentation truthfulness, not surface change. README is not
   approval-gated; corrections are low-risk and additive-discipline compliant.

---

## Q7 — (Proposed) Commit the Untracked Narrative Estate

**Question:** `examples/demo/` and `tests/results/ALPHA-DEMO/ALPHA-04/` are
untracked; `ALPHA-03/README.md` is modified. The demo kit's own claim
(`examples/demo/README.md:5`) that its artefacts are "committed, versioned
artefacts" is therefore not fully true (RISK-R2-3).

**Recommendation:** **Commit the estate** (AP-6 additive discipline). This is
a provenance act, not a content change: it makes the kit's narrative claim
true and protects the narrative estate that E-2 through E-5 will audit against.

**Constraint:** commit is a repository act; executed only with authority
confirmation per standing commit discipline.

---

## Summary Table

| Q | Subject | Recommendation | Gating |
|---|---|---|---|
| Q1 | Methodology ratification | Ratify as proposed | AD-DEMO-AL2-METHOD-01 |
| Q2 | C11 story twin | Archival confirmed; orphan export → DEMO-AL:4 intake | Authority |
| Q3 | C9 destination | Confirm DEMO-AL:4 intake, scope expanded to all resurrection paths | Authority |
| Q4 | Registry export/merge stubs | Truth-correct to structured denial via AD-DA-02 | Authority (A2 re-route) |
| Q5 | Dormant OAuth clients | Remove front-end paths (archival) | Authority |
| Q6 | Resurrection paths / stale docs | Q6a → C9 intake; Q6b in-tranche doc corrective | Split |
| Q7 | Commit narrative estate | Commit under AP-6 | Authority (commit discipline) |

No recommendation above has been executed. All await AD-DEMO-AL2-METHOD-01.
