# DEMO-AL2 E-3 Completion Record

**Work Item:** E-3 (Narrative Reconciliation)
**Tranche:** DEMO-AL:2 Narrative Alignment
**Programme:** DEMO-ALIGNMENT
**Authority Basis:** AD-DEMO-AL2-FINAL-CYCLE-01 §4 (FM-M7 delegated completion)
**Date:** 2026-11-24

---

## 1. Purpose

Record the execution of checklist items E3-W1 through E3-W5, the
E3-AC-1 through E3-AC-5 acceptance assessment, the variances encountered,
and the FM-M7 delegated completion determination for narrative
reconciliation. Write scope honoured: only `DEMO-AL2-NARRATIVE-REGISTER.md`
and `DEMO-AL2-BEAT-INVENTORY.md` were edited; `DEMO-AL2-E3-COMPLETION.md`
created. No source, archive, session-log, ADR, or other-tranche record was
touched; no git commits made.

## 2. Work Item Execution

### E3-W1 — DS-01 re-mapping resolved

The DS-01 "defining message" beat (RISK-CLOSURE §5 U-1/U-2: cited carrier
`examples/demo/README.md:3` carries a different tagline; the message exists
in zero narrative surfaces repo-wide; the "~30 occurrences" figure is not
reproducible) is re-classed **PROVE → DEFER** with:

- **Destination:** C9 intake duplicate-narrative D-items / DEMO-AL:4.
- **Binding precondition:** the defining-message estate re-mapping must
  re-establish or retire the duplicate count against a real carrier before
  any de-duplication act.

Applied to:

- `DEMO-AL2-NARRATIVE-REGISTER.md` §2.6 — row already carried the E2-W4
  amendment; the amendment marker now records the re-class as executed under
  **E-3 authority (AD-DEMO-AL2-FINAL-CYCLE-01 §4)** with the DA-P1 reasoning
  stated in the row ("no beat may be classified stronger than its evidence;
  the PROVE chain failed independent verification, so DEFER with a bound
  destination is the evidence-supported ceiling").
- Register §4 summary counts: **PROVE 34→33, DEFER 6→7**; DS-01 moved
  between the beat lists; total remains 70.
- Register §5 residual register: DEFER section now 7 rows; DS-01 added with
  destination + binding precondition.
- Register §6 acceptance: DA-P1 item extended (DS-01 re-classed rather than
  left PROVE).
- `DEMO-AL2-BEAT-INVENTORY.md` §8 amendment note extended to record the E-3
  authority and the reconciled counts.

Honest provenance note: the row-level re-class was first applied by E2-W4
(recorded in both files); E-3 executed the authority annotation, the DA-P1
reasoning statement, and the count/summary reconciliation that E2-W4 left
stale. No double re-class was performed; the pre-existing row content
(destination and preconditions) already matched the determination and was
kept.

### E3-W2 — Remaining narrative discrepancies reconciled

Scan findings, each fixed only with direct evidence:

| # | Discrepancy | Evidence | Fix |
|---|---|---|---|
| 1 | Register OP-10, US-04, and §5 flag named live tagline verification as an "E-2 activity"; RISK-CLOSURE §3.4 and E2-COMPLETION §8 assign it to **DEMO-AL:3 Runtime Alignment** | RISK-CLOSURE §3.4; E2-COMPLETION §8 carried-items table | All three register locations updated to DEMO-AL:3 |
| 2 | Register DV-05 claimed "`lib/live/*_ws.ts`, 4 files" — contradicts C9 intake D2's corrected count | Directory listing: five files; `mesh_ws.ts` imported by `presence/src/routes/mesh/live/+page.svelte:3–4` (verified) | Register + inventory DV-05 now: five files, four dormant, `mesh_ws.ts` live per C9 intake D2 |
| 3 | Register DV-03 cited pre-C9-correction locations (`docker-compose.yml:83–88` at repo root; `Dockerfile:61–65, :80–84`; `app.py:82–87`) | Direct reads: `docker/docker-compose.yml:82–110` (service at `:83+`); `docker/web/Dockerfile:61–66, :81–85`; `chorais/web/app.py:81–85`; `pyproject.toml:27` | Register + inventory DV-03 aligned to the verified locations |
| 4 | Register DV-06 cited `adapter.ts:18–131`; C9 intake D3 corrected the class span | Direct read: `StabilityEnvelopeAdapter` at `:13` | Register + inventory DV-06 cite the class at `:13` with span per C9 intake D3 |
| 5 | Register/inventory OP-20/OP-21 route paths written `/api/clusters/*`; actual routes are `/api/cluster/*` | Direct read of `sutarti/web/api.py:730/:748/:760/:797` | Paths corrected in both files |
| 6 | US-06's evidence chain ("WS3 burn-in") shares the OP-07/OP-11 session-log pattern (RISK-CLOSURE §3.2) | `session-log.md:1044` verified by direct read | Locator corrected in register and inventory US-06 |

No other cross-row contradictions were found. OP-16/OP-17 inventory cells
retaining the pre-edit stub locations (`:602–618`/`:620–635`) were left
untouched deliberately: they are the historical E-1 finding record; the
corrected handler locations are recorded in the register's OP-16/OP-17 rows
and in RISK-CLOSURE Fact 1.

### E3-W3 — Citation consistency verified and corrected

Every corrected citation below was verified by **direct read of the target
file at the cited line** before being written (2026-11-24, post-E2-W1
estate):

| Citation | Pre-edit (recorded) | Verified actual | Where applied |
|---|---|---|---|
| `POST /auth/login` | `api.py:939` | `sutarti/web/security.py:939` (decorator), auth router mounted at `api.py:302` | Register + inventory OP-01 |
| `POST /auth/logout` / `GET /auth/me` | `:962` / `:972` (unlabelled) | `sutarti/web/security.py:962` / `:972` | Register + inventory OP-02 |
| `GET /api/observe` | `:639–664` | `api.py:673–698` | OP-18 |
| `GET /api/presence` / `/cluster` | `:668–675` / `:677–692` | `api.py:702–709` / `:711–726` | OP-19 |
| `/api/cluster/join|leave|list` | `:696–712` / `:714–724` / `:726–761` | `api.py:730–746` / `:748–758` / `:760–795` | OP-20 |
| `POST /api/cluster/proxy` | `:763–804` | `api.py:797–838` | OP-21 |
| `POST /api/shutdown` | `:806–821` | `api.py:840–855` (soft stub; admitting comment at `:848`) | OP-22 |
| `GET /api/diagnostics` | `:825–842` | `api.py:859–876` | OP-23 |
| Presence REST estate | `:910–1011` | `api.py:944–1045` (AP-1 removal note verified at `:1005–1009`) | OP-25 |
| WS channels | `:856–906` | decorators `/ws/presence|observability|registry|cluster` at `:890/:903/:916/:929` | OP-26 |
| OP-07 / OP-11 200 evidence | "WS3 burn-in 200" | `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md:1044` ("GET /api/personas, /api/clusters, /api/registry/inspect -> 200") — read and confirmed | OP-07, OP-11, US-06 |

Citations in the unchanged region of `api.py` (everything below the
E2-W1 insertion point at `:602`) were spot-verified and left as recorded
(OP-03 `:316–336`, OP-04, OP-05 `:358/:380`, OP-06, OP-07 `:416–428`,
OP-08 `:476–518`, OP-11 `:522–533`, OP-12 `:535–551`, OP-14 `:553–581`,
OP-15 `:585–600`, OP-24 `:460–472`). Register OP-16/OP-17 stub references
now carry explicit "pre-edit / corrected handler now" annotations so no
citation implies the fabricated stubs still exist. No line number was
written without a verifying read.

### E3-W4 — Narrative destinations verified

Every DEFER / REMOVE / carried destination in the register was checked
against an existing record:

| Destination (beats) | Record checked | Verdict |
|---|---|---|
| DEMO-AL:4 telemetry intake (OP-25, OP-26, DV-05) | Register §5 rows + §5 intake-candidates list; C9 intake D1/D2 supply the intake substance | VALID (programme-level reference; DEMO-AL:4 not yet open) |
| DEMO-AL:4 expanded C9 scope (DV-03, IN-03) | C9-INTAKE §2 R1–R5 (all read and line-verified this session) | VALID |
| DEMO-AL:4 mesh intake (SP-02) | C9-INTAKE §4 S4 | VALID |
| C9 intake D-items (DV-06, DV-07) | C9-INTAKE §3 D3 (stability adapter), D4 (certification/envelope, with CEIT-2.8.4.8/.9 provenance) | VALID |
| C9 intake duplicate-narrative D-items / DEMO-AL:4 (DS-01) | **VARIANCE** — C9-INTAKE contains no duplicate-narrative D-item (its D-items D1–D6 are dormant affordances); the DEMO-AL:4 intake-level reference is now concretised in register §5's intake-candidates list, with an honest note directing DEMO-AL:4 intake to admit the item | VALID AT DEMO-AL:4 LEVEL; C9-intake half flagged (see §3) |
| REMOVE pending authority (DV-06, DV-07) | Register §5 REMOVE table; C9-INTAKE D3/D4 recommendations | VALID |
| Carried risks (read-only check): RISK-CLOSURE §2 — all 15 CARRIED rows name destinations; R4-3 shares the DS-01 duplicate-narrative destination gap | RISK-CLOSURE §2 | Valid except the same duplicate-narrative C9 gap (recorded there as a caveat; not edited — outside write scope) |

### E3-W5 — Register reconciles cleanly

Post-edit arithmetic and cross-reference check:

- Class counts: PROVE 33 + SHOW 9 + EXPLAIN 18 + DEFER 7 + REMOVE 3 = **70** ✓
- §4 beat lists match the section rows (DS-01 listed under DEFER only) ✓
- §5 DEFER table = 7 rows, one per §4 DEFER beat ✓; REMOVE table = 3 ✓
- Journey-class counts (26/15/2/7/10/2/3/5) unchanged and correct ✓
- Every §5 DEFER/REMOVE row carries destination + precondition ✓
- Register header, §4 note, and §6 carry the E-3 amendment provenance ✓

## 3. Variances Recorded (honest, unresolved-none-blocking)

1. **Login line number.** The determination and RISK-CLOSURE §1 record the
   verified actual as `sutarti/web/security.py:934`; direct read shows the
   `/login` decorator at **`:939`** (def at `:940`); line 934 falls inside
   the preceding CSRF-cookie block. The verified `:939` is what the records
   now cite. Five-line variance recorded, not papered over.
2. **Presence-REST end line.** Recorded actual ":944–1040"; the last
   presence-observability handler's AP-1 docstring note ends at `:1040` but
   the handler body runs to `:1045`. Records cite `:944–1045`.
3. **DS-01 C9-intake destination half.** "C9 intake duplicate-narrative
   D-items" does not resolve to any existing item in
   `DEMO-AL2-C9-INTAKE.md` (D1–D6 are dormant affordances). The mandated
   destination was applied verbatim; the DEMO-AL:4 intake-level reference is
   concretised in register §5, and the gap is flagged for DEMO-AL:4 intake
   to admit the item. Fixing C9-INTAKE itself was outside this work unit's
   write scope, as is editing RISK-CLOSURE R4-3 (which carries the same
   destination phrasing).
4. **DS-01 re-class provenance.** The determination's checklist describes
   the re-class as E-3 work; the row-level change was in fact first applied
   under E2-W4. E-3's execution is the authority annotation, DA-P1
   reasoning, count reconciliation, and §5 destination binding. Recorded
   honestly rather than re-claimed.
5. **Inventory OP-10 wording** ("verification is an E-2 activity") was left
   as the E-1-era provisional text; the operative final-classification
   record (register OP-10/US-04 and §5 flag) is aligned to DEMO-AL:3. The
   inventory is a provisional recommendation record and its §8 amendment
   note governs.
6. **WS channel span.** The recorded actual ":890–929" corresponds to the
   four WS decorator lines; the final cluster handler extends to `:940`.
   Cited as recorded (`:890–929`) with decorator lines itemised.

## 4. Acceptance Criteria Assessment

| Criterion | Verdict | Evidence |
|---|---|---|
| E3-AC-1 — no unsupported narrative mappings remain | **PASS** | DS-01 — the single evidence-chain failure (RISK-CLOSURE §3.5) — is re-classed DEFER with destination + binding precondition; no PROVE beat rests on an unlocatable artefact (33/33 chains verified per RISK-CLOSURE §3.5; this session re-verified the drift-affected citations directly) |
| E3-AC-2 — all narrative claims have a valid destination | **PASS** | All register §5 destinations verified to exist (§2 E3-W4 above); one flagged gap: DS-01's C9-intake half resolves at the DEMO-AL:4 intake level only (variance §3.3, concretised in register §5) |
| E3-AC-3 — all citation chains intact | **PASS** | Every refreshed citation verified by direct read before writing (§2 E3-W3 table); variances (login `:939` vs recorded `:934`; presence-REST end `:1045`) recorded honestly; no unverified line number written |
| E3-AC-4 — register reconciles cleanly | **PASS** | Counts sum to 70; §4/§5/§6 internally consistent; E-3 provenance recorded in header, §4, and §6 (§2 E3-W5) |
| E3-AC-5 — no beat classification stronger than its evidence | **PASS** | DA-P1 held: DS-01 at DEFER (not PROVE); OP-10/US-04 remain EXPLAIN-candidate pending DEMO-AL:3 live verification; GV-04 held at SHOW with flag; DV-06/DV-07 remain REMOVE pending authority with no fabricated provenance |

## 5. Evidence Trail

- Verification reads this session (all 2026-11-24, direct):
  `sutarti/web/api.py` (`:295–310` router mount; `:660–1060` shifted
  endpoints), `sutarti/web/security.py` (`:925–985` auth router),
  `install.sh` (`:212–224`), `pyproject.toml` (`:20–32`),
  `docker/docker-compose.yml` (`:80–112`), `docker/web/Dockerfile`
  (`:58–88`), `chorais/web/app.py` (`:76–90`),
  `presence/src/lib/api/presence.ts` (`:30–42`),
  `presence/src/lib/stability/adapter.ts` (`:1–20`),
  `presence/src/lib/live/` directory listing, mesh-ws importer grep
  (`routes/mesh/live/+page.svelte:3–4`),
  `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md:1040–1048`.
- Records read (never edited): `DEMO-AL2-RISK-CLOSURE.md`,
  `DEMO-AL2-C9-INTAKE.md`, `DEMO-AL2-E2-COMPLETION.md`,
  `DEMO-AL2-E3A-COMPLETION.md`.
- Files edited: `DEMO-AL2-NARRATIVE-REGISTER.md`, `DEMO-AL2-BEAT-INVENTORY.md`.
- File created: `DEMO-AL2-E3-COMPLETION.md` (this record).

## 6. Completion Determination (FM-M7 Delegated)

Under AD-DEMO-AL2-FINAL-CYCLE-01 §4, all five acceptance criteria PASS and
the six variances are recorded without blocking the reconciliation. The one
open item carried forward is not an E-3 defect but an intake obligation:
DEMO-AL:4 intake must admit the duplicate-narrative D-item and execute the
defining-message estate re-mapping under DS-01's binding precondition.
Therefore:

```text
E-3 = COMPLETE
```

recorded by the executor 2026-11-24.
