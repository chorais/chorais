# M.5.4.B Failure Analysis Report

| | |
|---|---|
| **Tranche** | M.5.4.B — Provider Execution Corpus |
| **Status** | COMPLETE — no failures to suppress; nothing hidden |

## 1. Corpus execution failures

**None.** All 160 delegated executions completed with real provider responses.
No exception chains, no retries beyond host authority, no silent failures. The
`corpus-m54b.jsonl` ledger contains 160 `status=ok` records and 0
`status=failed` records.

## 2. Integrity findings

- Prompt byte-equality vs the accepted A-2 artefacts: **160/160**. The
  delegated chain reproduced the accepted prompts exactly under real execution
  (fresh contexts per pair; prompts proven id-neutral in M.5.4.A-2).
- Integrity mismatches: **0**.
- Empty outputs / echo outputs / capture-marker outputs: **0**.
- Artefact integrity: 160 `prompt.txt` + 160 `response.txt` files present;
  JSONL parses cleanly; sha256 recorded per pair.

## 3. Dark tests (loud-failure requirement, Decision 1)

All three scenarios behave as ratified — the delegated path has **one
behaviour**: authorised delegated execution always invokes the provider path,
and failure is loud.

| scenario | outcome | backend calls | evidence |
|---|---|---|---|
| governance_rejection (allowlist excludes provider) | LOUD_FAILURE | 0 | `PersonaProviderError`: X.9 enforcement blocked provider invocation: Persona not authorised for provider — rejected before any network call |
| provider_absence (approved host, closed port) | LOUD_FAILURE | 1 | chain: `PersonaExecutionError` → `ProviderInvocationRuntimeError` → `ProviderExecutionError` → backend invoke failure (connect timeout); host retry authority shows `retry_limit: 0`, `fallbacks: []` |
| model_absence (unloadable model, reachable endpoint) | LOUD_FAILURE | 1 | `HTTP Error 404: Not Found` → same loud chain |

Evidence: `materialisations-M-5-4-B/dark-evidence-m54b.json` and transcript
`m5s4b-provider-corpus.dark.txt`.

This also covers the user-clarified dark-test scenarios: (a) provider not
running and (b) provider running but model unavailable produce **the same loud
failure behaviour** with different error surfaces — the presence or otherwise
of the provider does not change path behaviour.

## 4. Recorded (non-failure) anomalies

- **Truncation:** 60/160 responses ended `done_reason=length` at the delegated
  default provider output budget. Recorded per pair (`TRUNCATED` flag in the
  run log and matrix). Consequence quantified in the conformance report
  (absent-field rate 15.7% truncated vs 3.7% complete). Not repaired: token
  budget work outside tranche scope.
- **Classifier conservatism:** "Confidence Score:"-style value labels classify
  as `partial`; documented in the conformance report methodology.

---

**Prepared By:** Zed (GC)