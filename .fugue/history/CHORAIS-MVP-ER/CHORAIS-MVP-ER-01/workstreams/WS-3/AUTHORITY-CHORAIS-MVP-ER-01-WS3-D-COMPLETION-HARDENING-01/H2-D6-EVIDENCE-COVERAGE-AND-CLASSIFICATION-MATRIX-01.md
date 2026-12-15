# H2-D6 — Evidence Coverage and Classification Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Addendum: WS3-D-H2 §6 (Evidence Classification), §7 (H2-D6)
Executor: Zed
Date: 2026-12-15
Status: RECORDED

Classification per §6: DIRECT (observed within the integrated journey),
COMPOSED (multiple linked tests), COMPONENT (isolated component tests),
STRUCTURAL (implementation inspection). The Executor does not represent
composed or component evidence as direct end-to-end observation.

| ID | Requirement | Class | Evidence |
|---|---|---|---|
| IE-01 | Chord source | DIRECT | fd15–fd17 are the actual `.chord` sources executed by the journey (corpus test pins exact file set) |
| IE-02 | System Probe actual independent subprocess | DIRECT | Execution A payload: `execution_model == "independent-shell-subprocess"`, `raw_output.exit_status == 0` |
| IE-03 | Persistence via governed memory | DIRECT | Post-A KV snapshot: `("session","note") == {"value": "Hello Calum"}`; acknowledged write delta |
| IE-04 | Process boundary retrieval | DIRECT | B executed as separate CLI subprocesses after A terminated; value retrieved from reopened store |
| IE-05 | Rehydrated exact value | DIRECT | Published `restored == "HELLO CALUM" == stored.upper()`; raw store value read directly |
| IE-06 | Declared transformation applied | DIRECT | `memory.session.note \| upper` chain produced the published value; fd07-lineage carriage pinned by corpus test |
| IE-07 | Declared output returned | DIRECT | `outputs` in both chord json (A) and chorais json (B) payloads |
| IE-08 | CLI OUTPUTS block visible | DIRECT | B text-mode stdout contains the OUTPUTS block with authored name and value |
| IE-09 | Structured mode type preserved | DIRECT | B chorais json: `outputs.restored` is a `str`; no stringification; envelope `runtime.success` |
| IE-10 | Governance refusal prevents disclosure | DIRECT | Execution C: `outputs == {}`, refusal in `canonical_errors` + `outputs_failures` |
| IE-11 | Missing and refused remain distinct | DIRECT | `default('fallback')` did not fire on refusal (C); absence → accepted fallback pinned by fd08 lineage suite |
| IE-12 | Source and consumer attributable | COMPOSED | Source-side provenance DIRECT (invocation_id, probe_provenance, execution_id/trace_id observed in A and B envelopes); consumer-side write-to-value attribution established by linked component evidence (memory_governance + provenance reports of WS3-D D15) |
| IE-13 | Replay: deterministic decision evidence | COMPOSED | A payload carries `replay_metadata`/`replay_sealing_contract` for the greet invocation (observed); deterministic replay across processes remains pinned by the accepted replay suites, not re-demonstrated inside this journey |
| IE-14 | Isolated temporary storage | DIRECT | Per-run `tempfile` store; read-only KV snapshots; teardown removes state |
| IE-15 | Repeated clean runs succeed | DIRECT | Journey module rebuilt the probe wheel and passed on fresh stores across separate invocations this session; family suite green on the same day |
| IE-16 | Any failed mandatory step fails the suite | DIRECT | Negative-path assertions (default-does-not-convert, MEM-13, refusal attribution) fail loudly; failure entry shape pinned |

## Mandatory result statement (§6)

All IE-01..IE-16 requirements have executable evidence. IE-01..11 and IE-14..16
are DIRECTLY demonstrated within the integrated journey. IE-12 and IE-13
require supplementary COMPOSED evidence: source-side provenance and replay
sealing were directly observed, but cross-process consumer attribution and
deterministic replay continuity rest on the accepted WS3-D provenance/replay
test families rather than on a single journey observation.

## Gate check

| Gate | Status |
|---|---|
| H2-G1 all mandatory IE tests executable | SATISFIED (matrix above) |
| H2-G2 ≥1 complete journey crosses an independent process boundary | SATISFIED (A → B) |
| H2-G3 actual System Probe execution observed | SATISFIED (IE-02) |
| H2-G4 refusal cannot become successful output | SATISFIED (H2-D5) |
| H2-G5 structured outputs preserve types | SATISFIED (IE-09) |
| H2-G6 repeatable suite passes from clean environment | SATISFIED (H2-D3) |
| H2-G7 existing WS3-A/B/C/D regressions green | SATISFIED (H2-D7) |
| H2-G8 no unexplained XM8 drift | SATISFIED (H2-D7) |
