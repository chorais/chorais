# F18-3-D4 — Effective-Authority Enforcement and Secure Request Attribution

**Instrument:** AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01 (ISSUED / BINDING / OPERATIVE)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Stages:** F18-3.2/F18-3.3 · **Gates served:** AC-10, AC-11, AC-12, AC-13 · **Evidence:** EFF-01..04, ATTR-01..03, SEC3-01..08

## 1. Per-request effective-authority intersection (AC-10)

Effective authority at the boundary is the accepted F18-2 intersection, evaluated per request from the stores — never cached, never session-carried:

```
effective authority =
    delegator's current governance grants
  ∩ every delegation scope on the validated chain
  ∩ credential scope
  − union of chain resource restrictions
```

- EFF-01 — with delegation + credential + delegator grants all carrying `lattice:test` + `lattice:thin`, the effective scope is exactly their intersection; a credential narrowed to `lattice:test` alone cannot widen the outcome (cross-checked by DEX-05).
- Empty intersection at any stage → refusal (fail-closed; the F18-2 zero-grant refusal posture is preserved verbatim).
- Governance grants are **caller-supplied in the F18-2-accepted sense**: the boundary consumes the delegator's current grants from the governance-evaluated store; it invents no governance engine inside authentication (WS-B-3 preserved — authentication never grants authority).

## 2. Governance refusal precedence (AC-11)

- EFF-02 — a governance refusal overrides admission and trust: a well-authenticated, well-delegated request whose effective authority is empty (or whose delegator grants do not authorise the operation) receives 403 `execution-refused`.
- SEC3-01 — anonymous privileged execution refused (no anonymous path exists at all).
- SEC3-04 — privilege escalation via admission refused: no request field (mode, delegation ID, headers, query) can raise authority beyond the intersection; the delegation ID only *selects* an already-governed record.
- The F18-2 rule is unchanged: a service key alone can never act as a user (DEX-02, SEC3-03).

## 3. Full request attribution (AC-12)

Every resolved request is attributed in the audit stream with the closed record:

| Field | Content |
|---|---|
| Calling service | Authenticated service principal ID |
| Credential | Credential identifier (never the secret) |
| Credential owner | Principal owning the presented credential |
| Delegating principal | Delegator ID (delegated mode) |
| Acting principal | `ActingID` from the validated chain leaf |
| Effective scopes | The computed intersection |
| Delegation identity | Delegation record ID |
| Governance decision | Permitted / refused with outcome attribution |

`ServiceAuditEvent` has a **closed field set** — no field accepts secret material by construction. The stream is JSONL at `<AuditRoot>/audit/audit.jsonl`, directory 0700, file 0600.

## 4. Secrets excluded from logs, refusals, replay and evidence (AC-13)

- ATTR-01 — refusal payloads contain no credential material (byte-exact closed envelopes; nothing echoes request headers).
- ATTR-02 — service logs (stdout/stderr summaries) contain no secret material.
- ATTR-03 — replay/audit records contain no secret material (closed field set verified by streaming and scanning the actual `audit.jsonl`).
- ATTR-04 — CLI integration output contains no secret material (INT-01 asserts the profile secret appears in neither CLI stdout nor stderr; client errors carry the URL only, never headers).
- SEC3-07 — a secret-bearing request is rejected and never echoed.
- SEC3-06 — failed admission/setup cannot fall back to privileged execution.

The uniform-refusal posture from F18-1/F18-2 is preserved at the edge: precise internal refusal reasons are attributed only in the 0600 audit stream, never in edge responses.

## 5. Test evidence (EFF + ATTR populations)

| Population | Tests | Result |
|---|---|---|
| Effective authority / attribution | EFF-01..04 (EFF-04: no durable-session authority across requests) | 4/4 PASS |
| Disclosure | ATTR-01..03 (ATTR-04 via INT-01) | 3/3 PASS + INT-01 PASS |
| Boundary negatives | SEC3-01..08 | 8/8 PASS |

## 6. Outstanding concerns

None on this surface. Successor note: the attribution record is the P5-R projection surface for future WS-I provenance correlation; extending its field set is a governed change requiring its own Authority act.
