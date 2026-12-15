# H4-D9 — System Probe End-to-End Evidence

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Addendum: WS3-D-H4 (deliverable H4-D9; gate H4-9)
Executor: Zed · Authority: figurativelycthulhu · Date: 2026-12-15
Classification: end-to-end evidence record; advisory

## 1. Execution

Command: `.venv/bin/python3 -m pytest tests/unit/test_ws3d_h4_probe_output_evidence.py -q`
Result: **6 passed** in ~17s.

Evidence pathway: the real System Probe distribution
(`distributions/chorais-probe`) is built (`uv build --wheel`) and installed
into an isolated target (`uv pip install --no-deps --target`), then supplied
through `PYTHONPATH` + `CHORAIS_LOCAL_DEVELOPMENT_PLUGINS` (mirroring the
accepted WS3-D-H2 integrated journey environment). Every scenario executes
actual Chord source through the canonical runtime via BOTH CLI commands. No
System Probe modification, no fixture modification, no mocked memory.

## 2. SP-H4 scenarios

| ID | Scenario | Sources | Observed |
|---|---|---|---|
| SP-H4-01 | system_name → declared output → both CLIs | inline `_SYSTEM_NAME_SOURCE` | OUTPUTS block in both text modes; `outputs.system` typed-equal across chord-json, chorais-json and chorais-yaml; value is the actual `uname -s` subprocess result (non-empty) |
| SP-H4-02 | greet + resolved/transformed value → text/JSON/YAML | inline `_TRANSFORMED_SOURCE` (`greet(value:"Calum")` + declared `trim|upper`) | both text blocks show `HELLO CALUM`; typed-equal across all three structured carriages |
| SP-H4-03 | 3× delayed_echo → quorum_2 → eligible selected result | fd04 fixture | both text blocks show `selected:` with the eligible first participant's lowered value (`b`); late participant A excluded; json values equal across CLIs |
| SP-H4-04 | Governance refusal → no disclosure | fd17 fixture + opt-in SQLite env | both text blocks: `leaked:` + `[not resolved]` + `runtime.policy.memory_scope_disallowed`; `stored_secret` and `fallback` absent; chorais json `outputs == {}` with attributable `outputs_failures`; exit 0 per Q7 qualification |
| SP-H4-05 | Unresolved reference → explicit failure | fd10 fixture | both text blocks: `broken:` + `[not resolved]` + `binding.reference.unresolved_path`; `outputs == {}` + attributable failure |

## 3. Supplementary memory evidence (OB-12/OB-19 through the CLI boundary)

`test_sp_h4_memory_output_no_extra_write` reuses the accepted fd15/fd16
journey fixtures across two independent executions against one isolated
SQLite store:

1. Execution A (`chord run` fd15): the probe greet result is published as a
   declared output (`note == "Hello Calum"`) and persisted through the
   governed slot-paired pathway; `memory_kv` row count = 1 after.
2. Execution B (independent processes): fd16 retrieves the stored value via
   `memory.session.note`, applies the declared `upper` transformation and
   publishes `HELLO CALUM` through both CLI text blocks and the chorais json
   envelope.
3. `memory_kv` row count is unchanged (= 1) after retrieval — retrieval
   created no additional memory write.

## 4. Boundary compliance

- No System Probe operation, distribution or contract modified.
- All five scenarios originate from actual Chord source (inline or accepted
  fd fixtures) through the canonical runtime.
- Both canonical commands (`chord run`, `chorais run`) exercised in every
  scenario; per-command and global flag positions both exercised.
