# AL5-WP1-NARRATIVE-REVIEW — Stream C Narrative Validation

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP1 Demonstration Validation
**Commission:** AL5-WP1-COMMISSION-01 (Stream C / E-STATIC)
**Controls:** DA-P1 · AL3-P6 · AL3-P7 · AL3-P12 · AL3-P13
**Status:** COMPLETE

---

## 1. Method

Each narrative claim classifiable from operator-facing documentation was
cross-checked against behaviour actually observed during E-LIVE / E-CLI, and
classified `MATCH`, `PARTIAL`, or `MISMATCH`. Claim → observation → result.
Materials reviewed: `docs/cli/sutarti/`, `docs/cli/chord/`, `docs/user/sutarti/`,
`docs/guides/`, `examples/demo/README.md`, and the AL:2/AL:3 narrative
correction baselines.

---

## 2. Classification Results

### MATCH — verified claims

| # | Claim (source) | Observed result |
|---|----------------|-----------------|
| M-01 | Governed token mechanism: CLI login exchanges credentials for a 0600-stored Bearer token (`docs/cli/sutarti/`, AL3-WP-3 Stream A) | Exact match live — `e-live-3-cli-login.txt`, `e-live-3-cli-status.txt` |
| M-02 | Deny-by-default authorisation; unknown/unassigned subjects denied (WS-3) | 401 on unauthenticated and bad-credential paths — `e-live-3-unauth-401.txt`, `e-live-3-badpass-401.txt` |
| M-03 | Chord authoring toolchain (visualise/test/run/lint/fmt/explain/inspect/inheritance) as documented | All commands executed successfully with documented semantics — DS-2 table |
| M-04 | Visualisation labelled "plan only, not an execution record" (AL:2 truthfulness labelling) | Verbatim in output — `e-cli-visualise-basic.txt` |
| M-05 | `chord run` persists evidence artefacts (AL3-WP-3 Stream B) | 11.7 KB `chord_run_trace` persisted — `e-cli-run-basic.txt` |
| M-06 | Registry inspect/distributed/snapshot capability | Works live — `e-live-registry-inspect.json`, `e-cli-registry-snapshot.txt` |
| M-07 | Truthful-absence posture: unavailable surfaces report absence rather than placeholder behaviour | 501s carry authority citations verbatim — `e-live-registry-local.json`, `e-cli-registry-export.txt` |
| M-08 | Performance: unavailable metrics listed, never hidden | `unavailable[]` register observed — `e-live-performance-summary.json` |
| M-09 | Governance read-only visibility over 2,194-record corpus with T-1..T-5 | On-surface declaration matches behaviour — `e-live-governance-index.json` |

### PARTIAL — directionally correct, with recorded variance

| # | Claim | Variance |
|---|-------|----------|
| P-01 | `sutarti start --endpoint …` usage implied by docs | `--endpoint` is global-only; subcommand-trailing placement fails (R-14). Docs example `sutarti stop --endpoint http://127.0.0.1:9090` (`docs/cli/sutarti/stop.md`) does not run as written |
| P-02 | Presence renders live node state | Renders truthfully but stale: `initializing` vs runtime `healthy` (R-07) |
| P-03 | Cognition personas available to operators | Persona executes (`analyst@1.0.0`) while `cognition inspect personas` reports 0 entries (R-06) |
| P-04 | Distributed/mesh demonstration story | Truthful single-node topology demonstrable; multi-peer execution not exercised in this environment (external dependency) |

### MISMATCH — narrative exceeds runtime reality

| # | Claim (source) | Observed reality |
|---|----------------|------------------|
| X-01 | "`sutarti stop` — Gracefully shut down the running Sutarti runtime" (`docs/cli/sutarti/index.md` L76, `docs/cli/sutarti/stop.md`, `docs/user/sutarti/01-getting-started.md` L58-62, `docs/guides/distributed-execution.md` L165) | Command fails with 404 `Peer node local not found`; governed `POST /api/shutdown` sets state but never terminates the process. **No documented path stops the runtime.** (R-01, R-02) |
| X-02 | `sutarti registry export` / `sutarti registry merge` documented as working subcommands (`docs/cli/sutarti/registry.md` L42-69, `docs/cli/sutarti/index.md` L152-154, L298-300) | Runtime returns 501 truthful absence under authority AD-DEMO-AL2-COMPOSITE-01 Q4; the commands cannot complete their documented purpose (R-09) |

---

## 3. Determination

```text
Material narrative mismatches remaining: 2 (X-01, X-02)

Both are recorded in the risk register with dispositions.
Per the commission (§11: Record First, Fix Second) no narrative was
edited and no runtime behaviour was altered during validation.
```

The mismatch set is materially narrower than at AL:3 open: the AL:3 Track C
corrections (ghost commands, dead flags, CLI auth guidance) were confirmed
holding — no regression of previously corrected narratives was observed.
The two surviving mismatches concern shutdown semantics and registry
export/merge, both of which have runtime truthfulness defects at their root
(the narrative is not the primary defect in either case).

## Provenance

- Live evidence: `tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP1/evidence/`
- AL:3 narrative baseline: `tests/results/DEMO-ALIGNMENT/DEMO-AL-3/AL3-WP-2/AL3-WP2-NARRATIVE-CORRECTIONS.md`
- Findings: `AL5-WP1-RISK-REGISTER.md` (R-01, R-02, R-06, R-07, R-09, R-14)
