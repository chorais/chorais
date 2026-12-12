# SCD-D4 — Wire Serialisation Specification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What canonical serialisation makes every SCD contract byte-identical across Go and Python, digest-verifiable, and replay-preserving — while carrying failure states without ambiguity?

## 2. Candidates evaluated (A1 requirement)

| Candidate | Verdict | Rationale |
|-----------|---------|-----------|
| YAML | Rejected for wire | Not byte-stable across implementations (quoting, anchoring, scalar-type inference differ between emitters). Retained only for Exchange Plane file carriage, where it is already the sanctioned format and manifests, not byte-replay, are the discipline. |
| Binary | Rejected for v1 | Highest fidelity but largest cross-language tooling burden for marginal gain; defers cross-runtime verification. Re-evaluation permitted at P5-R under a future Authority act. |
| Raw JSON | Rejected alone | Un-pinned JSON (map iteration, whitespace, escaping, number formatting) is not byte-stable across languages. |
| Typed Envelope + canonical JSON | **Selected** | Envelope supplies identity and integrity; a pinned canonical JSON profile supplies byte-stability; both languages have trivially deterministic paths to it. |

## 3. Typed Envelope (normative)

Every wire request and every wire response is a Typed Envelope with exactly four fields, in fixed order:

```
{
  "scd-version": 1,
  "contract": "<family>.<operation>",
  "payload": { ... canonical JSON ... },
  "digest": "<sha256 hex of the canonical payload bytes>"
}
```

- `scd-version` — integer envelope-format version, fixed at `1` for this design. Unknown envelope fields are rejected (fail-closed envelope strictness, SCD-D7).
- `contract` — family/operation identity, e.g. `registry.resolve`, `registry.query`, `registry.enumerate`, `diagnostics.explain`, `diagnostics.trace`.
- `payload` — the operation's canonical JSON object (SCD-D2, SCD-D3 shapes).
- `digest` — lowercase hex SHA-256 over the exact canonical serialisation bytes of `payload`. This mirrors the Exchange Plane manifest discipline already accepted by the programme.

The digest is computed over payload bytes only, not over the envelope: envelope evolution (e.g. a future transport framing field) cannot invalidate captured-artefact replay.

## 4. Canonical JSON profile (normative)

1. UTF-8 encoding, no BOM.
2. Object keys sorted lexicographically by Unicode code point.
3. No insignificant whitespace: `{"a":1,"b":[2,3]}` form; separators `,` and `:`.
4. Minimal escaping (JCS-derived): escape only what JSON requires; non-ASCII characters are emitted directly, not `\uXXXX`-folded.
5. **Hard rule — no floating-point numbers in any wire payload.** All numeric values are integers or absent. All identifiers, revisions, references, states and kinds are strings. This eliminates the entire JCS number-formatting pitfall (exponent forms, trailing zeros, negative zero) and is the decisive reason Go and Python can be byte-identical.

### Why the profile is cross-language byte-identical

- **Go:** marshal structs in declared field order, then re-serialise through a sorted-key pass (or declare fields in already-sorted order); with no floats and minimal escaping, output is the canonical form.
- **Python:** `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)` over a dict containing only str/int/bool/list/dict/None produces exactly the canonical form.
- Both languages therefore emit identical bytes for identical logical payloads without any shared library dependency.

## 5. Error model (normative)

Failures are never expressed as payload-shaped success with ambiguous content. Two explicit failure carriers exist:

1. **Outcome states in payload** — `verdict: FOUND | NOT_FOUND | AMBIGUOUS` (Resolve). These are successful resolutions whose outcome is a disclosed state.
2. **Typed refusals in the envelope** — an envelope carrying an `error` object instead of (or in place of) a payload:

```
{
  "scd-version": 1,
  "contract": "<family>.<operation>",
  "error": {
    "code": "F14-1-RESOLVE-IDENTIFIER",
    "message": "<deterministic message>"
  }
}
```

The error code namespace is the realised `F14-1-*` taxonomy (ET-1 refusals: `F14-1-RESOLVE-IDENTIFIER`, `F14-1-CLASS`, `F14-1-SCOPE`, `F14-1-FAMILY`; ET-2 class: `F14-1-QUERY-ABSENT`; family-local: `F14-1-EXPLAIN-ABSENT`, `F14-1-EXPLAIN-IDENTIFIER`). The namespace is closed at v1; new codes require a major bump. SCP-4 is satisfied structurally: FOUND/NOT_FOUND/AMBIGUOUS/INVALID and every refusal remain distinguishable after any transport.

## 6. Golden fixtures

For each contract, at P5-R time, a golden fixture set shall exist: canonical request envelope, canonical response envelope per outcome state, and one typed-refusal envelope per error code. Each fixture records its payload digest. Fixtures are byte-frozen regression assets: any serialisation change that alters a byte of any fixture fails the battery (SCD-D5, SCT-4/SCT-5).

## Traceability

**Finding:** Typed Envelope + a pinned canonical JSON profile with an absolute no-floating-point rule is the only evaluated option that is byte-stable across Go and Python without shared tooling, digest-verifiable, and structurally incapable of losing failure-state information.

**Evidence:** Candidate evaluation (§2); Exchange Plane manifest discipline as precedent; RR-D2 error taxonomy; Python `sort_keys`/`separators` determinism; Go struct-order determinism.

**Determination:** The Typed Envelope (§3), canonical JSON profile (§4) and typed-refusal error model (§5) are the wire serialisation specification of record for all SCD contracts.

**Implication:** Cross-language replay reduces to digest verification in either language (SCD-D5), and future serialisation changes are mechanically detectable via byte-frozen golden fixtures.
