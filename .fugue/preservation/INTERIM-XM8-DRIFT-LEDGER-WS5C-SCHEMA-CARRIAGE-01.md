# INTERIM-XM8-DRIFT-LEDGER-WS5C-SCHEMA-CARRIAGE-01

Interim XM8 preservation ledger established under §4 of
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-CERTIFIED-SURFACE-AND-LIVE-EXECUTION-IMPLEMENTATION-01
(recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5C-CERTIFIED-SURFACE-AND-LIVE-EXECUTION-IMPLEMENTATION-01.md`).

Date: 2026-12-16. Executor: Zed. Programme: Chorais MVP Execution Realisation.
Tranche: CHORAIS-MVP-ER-01. Phase: WS5-C Persona Response Materialisation and
Structured Cognition Output Fidelity.

## Ledger authority and status semantics

- The narrow schema-carriage certified-surface exception is AUTHORISED (commission §2):
  bounded implementation surface `chorais/runtime/persona_executor.py` ONLY, purpose-limited
  to io_schema carriage (extraction helper, `_normalize_request` carriage, prompt-side
  output-format instruction in `_to_provider_request`, additive `metadata["io_schema"]`).
  Unrelated modifications within the file are NOT authorised.
- Protected unchanged (commission §3): `chorais/providers/models.py`, all frozen request
  structures, CIET/cognition surfaces, the Chord grammar and generated parser,
  `chorais/runtime/parallel_coordinator.py`, `chord/bootstrap/run_chord.py`,
  `chorais/runtime/stage_executor.py`, `chorais/runtime/runtime_loop.py`,
  `chorais/runtime/context_builder.py`, schema-less `opaque_text` behaviour, and strict JSON
  parsing (fenced responses SHALL continue to fail explicitly, D-3).
- The XM8 manifest (`tests/fixtures/mvp/lockdown_manifest.json`) SHALL NOT be modified during
  WS5-C (commission §4). No manifest membership change and no automatic re-pin is authorised.
- A digest mismatch against the manifest is classified **AUTHORISED, PENDING CONSOLIDATED WS5-C
  RE-FREEZE** only when an exact row exists in this ledger citing the authorising provision (§2).
- A mismatch without a row in this ledger is **unexplained drift** and a blocking integrity
  failure (§8): the Executor stops and returns to the Authority.
- This ledger is an evidence label, not a new canonical XM8 state. The accepted WS5-B re-frozen
  baseline (`73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255`, membership 398)
  is the preservation baseline.
- Precedent: `INTERIM-XM8-DRIFT-LEDGER-WS5B-PARALLEL-PERSONA-01.md` (same format and status
  semantics; that ledger's interim drift population is fully discharged via the accepted
  WS5-B consolidated re-freeze).

## Frozen manifest reference

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json`
- Manifest digest (WS5-B accepted baseline, unchanged): `73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255`
- Membership: **398 entries** (verified this session, 2026-12-16)

## Pre-modification baseline of the permitted pinned surface (§2 schedule)

Digest independently recomputed via `shasum -a 256` on 2026-12-16 and cross-checked against the
manifest: the permitted surface currently MATCHES the manifest (pre-edit drift = none).

| File | Pinned (manifest) digest | Current digest | Will drift on edit |
|---|---|---|---|
| `chorais/runtime/persona_executor.py` | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` | MATCH | YES |

## Interim drift rows (ledgered on edit)

| Row | File | Authorising provision | Status | Recorded current digest |
|---|---|---|---|---|
| W5C-1 | `chorais/runtime/persona_executor.py` | Commission §2 (io_schema carriage: `_extract_io_schema`/`_io_schema_to_plain` helpers, `_normalize_request` payload key, `_to_provider_request` prompt-side instruction + additive `metadata["io_schema"]`) | AUTHORISED, PENDING CONSOLIDATED WS5-C RE-FREEZE | `947431ac52c358df1f515df8c2d3f0f9db277fa0b146b463bbdc167699017aa7` (recomputed 2026-12-16 post-edit) |

## Protected surfaces (read-only confirmation, 2026-12-16)

| File | Pinned (manifest) digest | Current digest | Status |
|---|---|---|---|
| `chorais/providers/models.py` | `b98a6e37a7a8c0be8b21a48abbd6cd8d7bd59f2cd5c4cb8dfb19a8b267a69711` | see note | PROTECTED, no edit authorised |

Note: the `models.py` pin digest is cited from the accepted WS5-C opening-evidence inventory;
the surface is verification-confirmed UNMODIFIED this session (no edit performed, working tree
shows no `models.py` change). Its exact current-digest recompute is recorded in the
implementation evidence upon the integration lockdown gate.

---

# WS5-C NATIVE STRUCTURED OUTPUT EXTENSION (NSO commission, 2026-12-16)

Extension recorded under
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-NATIVE-STRUCTURED-OUTPUT-IMPLEMENTATION-01
(recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5C-NATIVE-STRUCTURED-OUTPUT-IMPLEMENTATION-01.md`).

## NSO certified-surface schedule and pre-modification baseline (NSO-D1)

Pre-change digests independently recomputed via `shasum -a 256` on 2026-12-16, BEFORE any
NSO edit (HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`; working tree carries the accepted
WS5-B implementation and the re-frozen WS5-B manifest, uncommitted per programme posture):

| File | Pin status | Pre-change digest | Authorising provision (Document 1 §4) |
|---|---|---|---|
| `chorais/runtime/persona_executor.py` | PINNED (manifest `f0588c91…`), live `947431ac…` = ledgered W5C-1 drift | `947431ac52c358df1f515df8c2d3f0f9db277fa0b146b463bbdc167699017aa7` | §4 candidate schedule: "Existing schema carriage and native-format translation" |
| `chorais/providers/ollama_llm.py` | UNPINNED, frozen-contract protected | `1df562e5b07bfc2df42a344cdb5aee1f974d0657f0428b972a19e77eb0af1bff` | §4 candidate schedule: "Existing Ollama adapter — Native structured-output request mapping" |
| `chorais/providers/ollama_runtime_transport.py` | UNPINNED, frozen-contract protected | `e371319ea9a0327ac374c9060781221d057393120e4db4a859c61e7a67d1ad0f` | §4 candidate schedule: "Existing Ollama transport — forward the authorised native format option"; verified pass-through (`_prepare_payload` copies the payload dict verbatim) — NO modification planned or performed |

Explicitly NOT modified (protected, commission §4/§6 and §12): `chorais/providers/models.py`
(pinned `b98a6e377db51bcac1e646d026c3dc668af5de7caaa6b86e4e873c8b04cd7710` — live MATCHES the
manifest, independently recomputed; the pre-existing citation row above carries an erroneous
digest string taken from the opening-evidence inventory — citation corrected here; the
PROTECTED status was and remains correct), `chorais/runtime/stage_executor.py` (pinned
`64f047e6…`; the accepted WS5-A type-token map `WS5A_IO_SCHEMA_TYPE_TOKENS` is REUSED via
import, never redefined), `chorais/runtime/runtime_loop.py`, `chord/bootstrap/run_chord.py`,
CIET `cognition/io/validator.py`, the Chord grammar and generated parser, and the XM8 manifest
(`73988a1d…`, membership 398, UNCHANGED).

Scope boundary recorded: the delegated provider crossing (`chorais/runtime/delegated_provider.py`,
cognition-owned request construction) is OUT of scope — the delegated path is opt-in and
modifying its request contract would be a frozen-contract change (Document 1 §6). Native
structured output is realised on the in-process provider request path only.

## Interim drift rows (NSO extension)

| Row | File | Authorising provision | Status | Recorded digest |
|---|---|---|---|---|
| W5C-1 | `chorais/runtime/persona_executor.py` | Preceding commission §2 (io_schema carriage) | AUTHORISED, PENDING CONSOLIDATED WS5-C RE-FREEZE | `947431ac52c358df1f515df8c2d3f0f9db277fa0b146b463bbdc167699017aa7` (superseded by W5C-2) |
| W5C-2 | `chorais/runtime/persona_executor.py` | NSO Document 1 §4/§5 (native structured-output translation: `_io_schema_to_native_format` helper, additive `parameters["format"]` and native-format provenance metadata in `_to_provider_request`) | AUTHORISED, PENDING CONSOLIDATED WS5-C RE-FREEZE | `ad752a54302e23c30cfe50288b17a76637cd84051501b6fedffdbf1e0f1b1277` (recomputed 2026-12-16, FINAL post-edit digest after the NSO-22 rework: unrepresentable/empty type tokens are EXCLUDED from the native format with an explicit note instead of raising fail-closed, preserving the accepted WS5-A conformance population exactly; interim `05ca1725…` superseded) |
| W5C-3 | `chorais/providers/ollama_llm.py` | NSO Document 1 §4 (adapter native-format mapping: additive `format` wire-payload key from the open `parameters` mapping; invalid format fails closed) | UNPINNED surface — attributed, no manifest action required | `2b0b0e3f6ddfeb75de8fc0444dd04aa24e49988f6a61233a987dc1151d8921a5` (recomputed 2026-12-16 post-edit; pre-change `1df562e5…` recorded above) |

## WS5-C CONSOLIDATED RE-FREEZE EXECUTED (PMR acceptance/closure-readiness commission §9, 2026-12-16)

Authority: `AUTHORITY-CHORAIS-MVP-ER-01-WS5C-PMR-ACCEPTANCE-AND-CLOSURE-READINESS-01` §9 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5C-PMR-ACCEPTANCE-AND-CLOSURE-READINESS-01.md`).

Single re-pin executed against `tests/fixtures/mvp/lockdown_manifest.json`, exactly per Annex A of `WS5C-NSO-IMPLEMENTATION-EVIDENCE-01.md`:

| Entry | Old manifest digest | New manifest digest | Ledger authority |
|---|---|---|---|
| `chorais/runtime/persona_executor.py` | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` | `ad752a54302e23c30cfe50288b17a76637cd84051501b6fedffdbf1e0f1b1277` | W5C-2 (supersedes W5C-1 `947431ac…`; interim `05ca1725…` superseded) |

Pre-modification controls (all PASS): Authority re-freeze permission verified (commission §9/D-9); starting manifest digest recomputed `73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255`; membership 398 verified; W5C-2 digest recomputed live = `ad752a54302e23c30cfe50288b17a76637cd84051501b6fedffdbf1e0f1b1277` (exact match to NSO Annex A, not the abbreviation); W5C-1 supersession verified in ledger; W5C-3 `ollama_llm.py` `2b0b0e3f…` verified UNPINNED (absent from manifest — no manifest action); no intervening protected-file change (`models.py` `b98a6e37…`, transport `e371319e…` unchanged vs NSO-D1 records); recoverable pre-edit copy preserved at `/tmp/lockdown_manifest.pre-W5C2-refreeze-73988a1d.json` (digest verified `73988a1d…`); all standing pauses respected.

Post-modification controls (all PASS): exactly one digest entry changed (programmatic diff of pre/post files: `persona_executor.py` only; key sets identical); membership remains 398; manifest JSON validated; resulting manifest digest recomputed **`d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641`**; XM8 lockdown `tests/mvp/test_xm8_lockdown.py` re-run: **3 passed, 404 subtests passed — ZERO unexplained drift** (the W5C-2 SUBFAIL observed pre-re-freeze is resolved; previously 1 failed/3 passed/403 subtests). Execution evidence recorded in `WS5C-CLOSURE-READINESS-EVIDENCE-01.md` (CLC-D7).

No additional re-pin performed. Manifest membership unchanged. No manifest entry other than the authorised one was touched. W5C-1/W5C-2/W5C-3 rows above are retained as the historical attribution record; with this re-freeze the interim ledger's drift is fully reconciled into the frozen baseline.
