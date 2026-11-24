# AL3-WP2-NARRATIVE-CORRECTIONS.md

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-2 Runtime Alignment Corrections — Track C (Narrative Alignment Corrections)
**Authority basis:** AL3-WP2-COMMISSION-01 Track C (R-05, R-09, R-10, R-16, R-21); AD-AL3-WP1-REVIEW-01 Q4
**Q4 constraint honoured:** claims lowered to evidence; no future capability declared impossible; no capability ambition removed.

---

## R-05 — Sutarti CLI authentication guidance (interim doc correction only)

Reality verified: the client (`sutarti/cli/client.py:16-37`) sends no
credentials; the server gates routes via `ROUTE_PERMISSIONS` +
`require_permission` (e.g. `POST /api/execute` → EXECUTE,
`POST /api/shutdown` → ADMIN_ACTION, `sutarti/web/authorisation.py:126-135`);
sessions are established via `POST /auth/login` (cookie `session_id` +
`X-CSRF-Token`, `sutarti/web/security.py:44-48`).

| File | Correction |
|---|---|
| `docs/cli/sutarti/index.md` | New **Authentication** section: server enforces session auth + WS-3 route authorisation; CLI does not currently acquire/attach credentials; framed as successor capability candidate (Q3), never as abandoned |
| `docs/cli/sutarti/start.md` | Key features now state the server enforces session auth + WS-3 route authorisation; login endpoint documented |
| `docs/cli/sutarti/stop.md` | States shutdown is `ADMIN_ACTION` under WS-3; links to the authentication note |
| `docs/cli/sutarti/cluster.md` | Links to the authentication note |

Interim-scope note (Q3): this is the documentation correction authorised by
AD-AL3-WP1-REVIEW-01. Governed-token CLI capability remains a successor
commission (routed in `AL3-WP2-COMPLETION.md` CC-5).

## R-09 — Join semantics corrected

| File | Before | After |
|---|---|---|
| `docs/cli/sutarti/cluster.md` | implied a peer handshake | new **Join semantics** section: join records the peer locally (`mesh_peers` + `cluster_membership`) with truthful `unknown` health until real presence arrives; no multi-step handshake; response fields are `status`, `peer_node_id`, `cluster_size`, `timestamp` (verified at `sutarti/runtime/core.py:368-373`) |
| `docs/user/sutarti/05-cluster-commands.md` | fabricated response (`registry_sync`, `presence`, `peer_discovery`, `mesh_id`, `cluster_members`, `join_timestamp`); fabricated 6-step handshake; impossible errors ("Connection refused to peer_endpoint", "Mesh ID mismatch", "Timeout") | fully rewritten: truthful return values, explicit "What join does and does not do" (no peer contact, no auto registry sync, no presence publication — registry sharing is the explicit `registry snapshot/merge/export` commands), truthful error cases, corrected workflows |

## R-10 — Shutdown semantics corrected

| File | Correction |
|---|---|
| `docs/cli/sutarti/stop.md` | new **Shutdown semantics** section: the request triggers real graceful runtime shutdown (active executions stopped, observability flushed, mesh departure announced, health → `shutting_down`, `sutarti/runtime/core.py:222+`); the HTTP server process itself is not terminated by the request (`sutarti/web/api.py:935` note) |

## R-16 — Ghost commands, dead flags, visualisation documentation

### Ghost commands

Verified finding: `chord audit`, `--determinism`, `--pin-versions`,
`chord compile`, `chord validate` and the unwired `chord/upgrade/` module
appear **only** in immutable historical records (`docs/deliverables/*`,
`docs/design/tranches/*`, `docs/audit/*` — not rewritten per T-3) and in
concern registers that already frame them truthfully as not-yet-implemented
(`docs/governance/detected_concerns_todo.md` DC-3; 
`docs/governance/remaining-post-X-branch-todo.md` §0.18). No live narrative
surface (`docs/cli/`, `docs/guides/`, `docs/user/`) claims these commands
exist (verified by repository-wide grep). No edit required; the aspirational
framing already satisfies Q4.

### Dead flags

| Location | Before | After |
|---|---|---|
| `chord/cli.py:116-120` (run `--output`) | "Output format (text, json, yaml). Overrides CHORAIS_OUTPUT_FORMAT." | "Reserved. Not consumed by chord run — run output is canonical runtime JSON." |
| `chord/cli.py:167-171` (test `--output`) | same false claim | "Reserved. Not consumed by chord test — the test-runner report format is fixed." |
| `chord/cli.py` epilog (~`:84-92`) | "CLI --output flag takes precedence" (false for run/test) | precedence claim scoped to commands that consume it, plus explicit note that run/test ignore it and that the shared global `--envelope-version` / `--namespace` / `--output-format` flags are accepted but not consumed within chord commands |

Argparse definitions were NOT removed: the global flags live in
`chorais/cli/argparse_utils.py:37-70`, shared with the chorais CLI which
genuinely consumes them (`chorais/cli/governance_commands.py:45-47,142-144,239`;
`chorais/cli/argparse_utils.py:252`) — removal would be deletion-risk under
AL3-P6 and false for the chorais surface. `explain`/`inspect`/`inheritance`
do consume `--output` and are unaffected.

### Visualisation documentation (pre-E-3A drift)

`docs/cli/chord/visualise/index.md` — rewritten against current truth
(`chord/cli.py:174-209,570-640`): `--type {plan|scena|ir|runtime|auto}`
(default `plan`, the canonical execution plan per E-3A); only `--output` and
`--encoding` options; the fabricated `--format svg/png`,
`--include-metadata`, `--detailed`, `--compact`, `--max-depth`, `--filter`,
`--exclude`, `MERMAID_OUTPUT_FORMAT` env var, and fabricated error codes 2-6
removed; loud-failure semantics (`ir`/`runtime` on `.chord` → `[error]`, exit 1)
documented; external rendering (mmdc) kept as the truthful image path.

`docs/guides/mermaid-visualization.md` — the false ".chord not directly
supported" claim replaced: `.chord` renders directly (plan default, scena
authoring aid); JSON-export workflow retained as the path for ir/runtime
views; troubleshooting table updated to the real error messages; best
practices corrected.

## R-21 — Echo-only `sutarti exec --persona/--scenario`

Reality verified: the server reads persona/scenario into parameters
(`sutarti/runtime/core.py:474-475`) but executes
`run_chord_file(chord_file, query=query)` without them (`:500`) and echoes
them back in the result (`:509-510`).

| Location | Correction |
|---|---|
| `sutarti/cli/main.py:146-157` | help strings: "--persona … record for the execution (echoed in the result; not yet consumed by the runtime execution pathway)"; same for `--scenario`; `--query` help states it is passed to the executed Chord program |
| `docs/cli/sutarti/exec.md` | description corrected; options annotated; examples retitled ("Record a persona and scenario alongside the execution") with the echo-only explanation stated explicitly |
| `docs/cli/sutarti/index.md` | exec section annotated identically; persona example removed from the "Execute a program" showcase |

## Acceptance evidence

```text
chord CLI help rendered post-edit (run --help): "Reserved. Not consumed by
chord run — run output is canonical runtime JSON." — verified in-session.
Presence SPA build (consumes presence/src): exit 0 —
  verify-presence-build-output.txt
```

No narrative correction declares any future capability impossible. Every
omission is framed as current behaviour with a recognised successor path.
