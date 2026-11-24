# DPI-WP-1 / W3 — Surface Design

**Work Package:** DPI-WP-1 (Demonstration Provenance Integrity)
**Stream:** DPI-W3 — Surface Design
**Authority Basis:** DPI-WP-1-COMMISSION-01; inputs: W1 + W2 inventories
**Classification:** Design Evidence
**Date:** 2026-11-24

---

## 1. Design Principle

The surface is a **read-only visibility instrument** over evidence that
already exists. It renders recorded state verbatim; it never infers,
synthesises, or recomputes (T-1..T-5). It is not an authority engine
(AC-8): every response self-describes as `visibility_only` and carries an
empty authority-action set.

The surface inherits the operator origin's governed estate unchanged:
WS-1 authentication middleware, WS-3 `require_permission` authorisation
(deny-by-default, session-derived roles), and the published
`ROUTE_PERMISSIONS` map. Every DPI route is declared in that map and
published at `GET /api/security/policy` (P6-AC-2 inheritance).

---

## 2. Routes

New module: `sutarti/web/governance.py`. All routes GET-only,
`Permission.READ`, wired in `create_sutarti_api`.

### DPI-A — Governance Record Surface

| Route | Purpose |
|---|---|
| `GET /api/governance/index` | Corpus overview: record classes, allow-listed roots, verified counts, surface self-description (`surface_class: visibility_only`, `authority_actions: []`). |
| `GET /api/governance/records` | Record listing across allow-listed classes. Query params: `class` (`authority`\|`programme`\|`session-log`\|`state`\|`report`), `programme` (e.g. `DEMO-ALIGNMENT`), `limit`, `offset`. Returns stable record ids (corpus-relative paths). |
| `GET /api/governance/records/{record_id:path}` | Record content + record-class metadata (class, root label `history`/`state`/`programmes`/`report`, immutability note). |

Record id = path relative to the allow-listed corpus root (e.g.
`DEMO-ALIGNMENT/AUTHORITY-DEMO-AL2-CLOSURE-01.md`). State records are
served from `.fugue/state` with class metadata marking them **current
state** (mutable by other processes; not historical evidence).

### DPI-B — Provenance Surface

| Route | Purpose |
|---|---|
| `GET /api/provenance/traces` | Trace index: `execution_id`, `actor_type`, `actor_reference`, `artefact_kind`, `created_at`, file name. Query params: `limit`, `offset`. |
| `GET /api/provenance/traces/{trace_id}` | Full trace record verbatim (parsed JSON), plus surface metadata. |

Trace id = file stem; only `[A-Za-z0-9._-]` permitted, `.json` suffix
only.

### DPI-C — Evidence Linking

| Route | Purpose |
|---|---|
| `GET /api/governance/evidence-map` | The DPI evidence map as data (W4): each chain carries `claim`, `evidence[]`, `artefact[]`, `authority[]` — every reference an existing recorded artefact; absent legs rendered as `Unknown`. |

---

## 3. Controls

### 3.1 Allow-Listed Traversal (primary security control)

Governance record ids are validated before any read:

1. Reject empty ids, absolute paths, `..` segments, backslashes, and
   NULs (structural rejection before resolution).
2. Resolve (`Path.resolve()`) and require containment
   (`is_relative_to`) inside exactly one allow-listed root:
   - `.fugue/history` (class roots: authority / programme / session-log)
   - `.fugue/programmes`
   - `.fugue/state`
   - named root reports (fixed whitelist of `.fugue/*.md` reports +
     architecture/config/roadmap/map docs)
3. Suffix allow-list: `.md` for records; `.yaml` only for
   `fugue-config.yaml` within the named-root whitelist.
4. Symlink escapes are defeated by resolution + containment (a resolved
   path outside the root is rejected regardless of link origin).
5. Explicit exclusions honoured even if present under allowed roots:
   `.fugue/work/**`, `.fugue/future/**` are NOT allow-listed roots and
   are unreachable through the surface (W1 disposition; DEMO-AL:4 intake
   may revisit).

Trace ids validated structurally (no separators, no `..`), resolved under
`outputs/traces`, containment-checked, `.json` suffix only.

### 3.2 Authorisation

- Every route: `dependencies=[Depends(require_permission(Permission.READ))]`.
- Every route: `ROUTE_PERMISSIONS` entry → published at
  `GET /api/security/policy` automatically.
- Unauthenticated → 401; authenticated without READ → 403 with named
  required/granted permissions (WS-3 negative evidence, inherited).

### 3.3 Read-Only Guarantees (T-5 / AC-5)

- GET-only route declarations; no POST/PUT/PATCH/DELETE endpoints exist
  in the module; the module imports no mutation-capable helpers.
- The middleware CSRF gate applies to any mutating method that could
  reach `/api/*`; with no mutating routes declared, there is no mutation
  pathway through DPI routes.
- Every index/detail response carries
  `"surface_class": "visibility_only"` and `"authority_actions": []`.
- Tests assert: (a) no mutating methods on any DPI route; (b) the
  no-unclassified-operator-route invariant still passes; (c) declared
  requirements match the published map.

### 3.4 Historical Integrity (T-3 / AC-6)

- The module never opens files for writing; no `open(..., "w")`, no
  `unlink`, no `rename`, no `mkdir` anywhere in the surface code path.
- Session log and history content is served byte-faithfully from disk
  (UTF-8 decode only).

---

## 4. Unknown / Unavailable Semantics (T-1/T-2 / AC-4)

| Situation | Rendered As |
|---|---|
| Recorded field absent / empty (e.g. `trace_hashes.engine_trace_hash == ""`) | `Unavailable` (structured, verbatim from record) |
| Recorded chain `verified: null` / `present: false` | Rendered verbatim (`Unknown` semantics — the record itself carries null/false; no interpretation added) |
| Requested record/trace does not exist | HTTP 404, structured body: `{"error": "record_not_found"|"trace_not_found", "implemented": true}` — truthful absence, never a fabricated empty success |
| Allow-list class requested that has no members | Empty listing with truthful count `0` |
| Corpus root missing on the host | Class reported with `available: false` and count `0` — the surface still functions truthfully |

---

## 5. Failure Posture

- Parse failure on a trace JSON → 500 with structured error naming the
  file (surfacing real corruption, never masking it). Verified corpus
  currently parses 129/129.
- Records are served as decoded text; markdown is not rendered
  server-side (no HTML injection surface; consumers render client-side).

---

## 6. Configuration

`create_sutarti_api(runtime, artifacts_dir=..., governance_dir=None,
traces_dir=None)` — defaults resolve `outputs/traces` (existing
parameter semantics) and `.fugue` against the process working directory.
Overridable for testing; production defaults match the repository layout
surveyed in W1/W2.

---

## 7. Acceptance Criteria Coverage Map

| AC | Design Response |
|---|---|
| AC-1 | DPI-A routes over allow-listed governance corpus (§2, §3.1). |
| AC-2 | DPI-B routes over `outputs/traces` (§2, §3.1). |
| AC-3 | Evidence-map route + W4 chains (§2 DPI-C). |
| AC-4 | §4 semantics table. |
| AC-5 | §3.3 read-only guarantees. |
| AC-6 | §3.4 immutability; GET-only. |
| AC-7 | DPI-D handled as a frontend wording change (separate stream, not this design). |
| AC-8 | Self-describing `visibility_only` posture, empty authority actions (§1, §3.3). |
| AC-9 | Reviewer path: `/api/governance/index` → records → `/api/governance/evidence-map` → `/api/provenance/traces/{id}`. |

---

**END OF W3 DESIGN**
