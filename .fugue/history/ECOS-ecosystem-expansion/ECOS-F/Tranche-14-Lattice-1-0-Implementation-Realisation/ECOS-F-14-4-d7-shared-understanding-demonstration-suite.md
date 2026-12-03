# ECOS-F-14-4-d7 — Shared Understanding Demonstration Suite (F14-D4-D7)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D7.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Evidence base: `lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-4-scenarios.log`
> (SM-14-D-1..D-4, D-6, D-7 transcripts with per-command exit codes) and
> `ECOS-F-14-4-corroborating-gates.log`.

## 1. Suite composition

The demonstration suite executes the shared-understanding scenarios
SM-14-D-1 through SM-14-D-7 against a fresh filesystem estate
(`/tmp/ws14d/estate`, lattice HEAD `4cc637f`, Register Revision 14) and the
understanding demonstrator. Every command is captured verbatim with
`[exit N]`; negative outcomes are retained, never laundered.

## 2. Scenario outcomes

### SM-14-D-1 Signal → Assertion — EXECUTED, POSITIVE

- Disclosure first: `lattice lookup -class SIGNAL` → typed refusal, IR-1,
  "class SIGNAL is not a declared register class" (no Signal record class
  exists at Register Revision 14; the operator signal enters as an operator
  act, not a Signal record). Registry families output discloses the 45-class
  family map (AUTHORITY 8 / CAPABILITY 2 / IDENTITY 7 / ROUTING 6 /
  TOPOLOGY 9 — note: family scope vs 45 declared classes covered across 6
  owning boundaries per topology check).
- Operator signal → `assertion create` → CREATED with canonical address.
- `show` delivers full resolved lineage (parse → RG-1 authority → registry
  lookup → chain tip → layer-1 revalidation → B-7 held → content).
- `discover` executes the full six-stage chain, persists discovery record,
  monotonic narrowing TRUE.
- `verify` resolve-twice determinism PASS.
- Dark: absent identity degrades honestly (ET-2, exit 1).

### SM-14-D-2 Multiple Assertions → Perspective — EXECUTED, HONEST NEGATIVE ON INFLUENCE

- Three assertions created; discovery before (pinned id `d2-before`) and
  after (`d2-after`) perspective creation produce **identical candidate sets
  and identical ordering digest `81e3efba1bf7fba35cba056dc342e1fc3f0bf1b4fea134c0fb3b9ed1ec2d307f`**.
- **Perspective does not influence discovery.** This is the executable
  confirmation of the corpus finding (interpretive engine does not run).
- Additional honest finding: `perspective show` is ACTIVE and resolvable but
  content is **B-7 DENIED — withheld on the VG-2 fail-closed plane**; the
  command exits 0 with honest degradation (never success-shaped).

### SM-14-D-3 Perspective → Lens — EXECUTED, HONEST NEGATIVE ON DIFFERENTIAL

- Lens created (`LENS: CREATED FA-LENS/d3-lens address lens://d3-lens`).
- The discover operator offers **no lens input** (usage: `-class`,
  `-collection`, `-id` only) — recorded as executable evidence of the absent
  lens-execution path.
- `discover -class FA-PERSPECTIVE` and `-class FA-LENS`: both denied twice —
  B-7 DENIED at the governance filter **and** a doctrine content-free denial:
  "request scope contains classes outside the ratified discovery scope set
  (ECOS-F:6 Scoped Read-Path Enumeration)". The denied request never touches
  content (ADR-0126).
- Discovery with a lens present (pinned `d3-with-lens`): identical digest
  `81e3efba…`. **No lens differential exists.**
- Lens as stored artefact: show/query content withheld (VG-2 plane); verify
  holds (state disclosed per DEL-10); `lattice resolve` does not exist as a
  command — resolution is via `trace`/`query`/`inspect` (usage refusal
  captured honestly).

### SM-14-D-4 Understanding → Engram — EXECUTED, PARTIAL

- Understanding demonstrator (`go run ./cmd/understanding`): ADMIT → INSPECT
  → RESOLVE (RG-1 at revision 14) → TRUST (permitted=true; verdict discarded
  post-use) → REPLAY (digest match=true) → USE (authority conferred: zero) →
  EVIDENCE 13 items (E-1..E-5, EB-1..EB-8) → UNDERSTANDING: PASS. The
  demonstrator works; it remains an **echo demonstrator** (IA-05 EXEC flag
  stands).
- `engram create d4-engram -perspective d2-perspective -knowledge
  d2-assertion-a` → CREATED, addressed `engram://d4-engram`.
- Engram state: ACTIVE, chain located, **content B-7 DENIED**; trace terminal
  VISIBILITY-DENIED; verify PASS (resolve-twice determinism on the denial);
  discovery over FA-ENGRAM enumerates 1, denies 1, content-free.
- **Understanding→engram production is not wired**: the understanding-event
  link is the placeholder `fa-understanding-event-000`
  (`internal/operator/craft.go` L296-300). Engrams are operational as
  stored/addressable/verifiable records; they are not produced by
  understanding composition.

### SM-14-D-5 Knowledge Evolution — EXECUTED, PARTIAL

- `assertion update` → typed successor `FA-ASSERTION/d5-claim-2` (UPS-2),
  predecessor history retained; show resolves the address to the new tip;
  registry query discloses `tip: FA-ASSERTION/d5-claim-2`.
- Discovery lists both chain entries as candidates but reference-resolution
  hands both `assertion://d5-claim` and `assertion://d5-claim-2` to the same
  tip (successor semantics operational).
- Evolution boundary: `perspective update`, `lens update`, `engram update`
  all refuse with the typed failure **UPS-9** ("class does not declare a
  Supersedes binding") — evolution is realised for assertion-class records
  only.

### SM-14-D-6 Chorais Discovery — EXECUTED, PARTIAL (see F14-D4-D5)

- `lattice query <addr> -trace`, `inspect`, `explain` deliver the full
  identity-first resolution narrative with the typed outcome legend
  (INVALID-ADDRESS / AUTHORITY-BOUNDARY / NO-AUTHORITY / UNRESOLVED /
  ESTATE-INCONSISTENCY / VISIBILITY-DENIED).
- `capabilities` discloses provider posture honestly: enumeration true,
  transactions false, optimistic concurrency false.
- The CLI operator surface is the only realised integration boundary; no
  programmatic client or service surface exists.

### SM-14-D-7 Role and Authority — EXECUTED AS SURROGATE (see F14-D4-D6)

- A Mesh-classified assertion was admitted through the registry surface with
  a full envelope (`revision: 14, type: FA-ASSERTION, object{…}`) — proving
  admission is classification-agnostic while access is classification-driven.
- Same viewer, two records: Standard delivers content; Mesh is located but
  VISIBILITY-DENIED. Discovery counts 2 content-free denials with monotonic
  narrowing preserved.
- `plugins://anything` → typed NO-AUTHORITY ("registry mode plugins
  designates registry authority none-realised-locally").
- **No role model exists**; the scenario as written (Role A/Role B) could not
  be executed and is disclosed as a surrogate execution.

## 3. Suite verdict

| Scenario | Expected outcome | Actual | Verdict |
|---|---|---|---|
| D-1 Signal→Assertion | Executable evidence exists | Full positive chain | POSITIVE |
| D-2 Assertions→Perspective | Perspective influences discovery | Identical digest | **NEGATIVE (influence absent)** |
| D-3 Perspective→Lens | Different discovery outcomes | No lens input; identical digest | **NEGATIVE (execution absent)** |
| D-4 Understanding→Engram | Engrams operational | Stored/addressable/verified; content withheld; production placeholder | PARTIAL |
| D-5 Knowledge Evolution | Evolution demonstrated | Assertion succession YES; other classes UPS-9 refusal | PARTIAL |
| D-6 Chorais Discovery | Integration viability | CLI-boundary only; no programmatic path | PARTIAL |
| D-7 Role and Authority | Differential visibility by role | Classification-driven differential; no roles | PARTIAL (surrogate) |

Corroborating gates: absencecheck PASS (AB-1..AB-7); fidelitycheck PASS
against the scenario estate (0 claim-class records walked — the FID-1 claim
classes FF-*/ECOS-* are absent in this estate; non-vacuity is proven by the
F:14-3 gate estate); estate health audit/validate/diagnostics/doctor all
PASS (45 declared classes covered, DT-6 single authority domain, 21 active
addressable records at close of scenarios).
