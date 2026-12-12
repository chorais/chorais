# SCD-D7 — Versioning and Compatibility Rules

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

How do SCD wire contracts evolve across versions without breaking replay, without silently changing failure semantics, and without eroding fail-closed posture?

## 2. Two version axes

1. **Envelope version (`scd-version`)** — the framing format itself (envelope fields, digest algorithm, error-carrier structure). Currently `1`, and expected to be the only version for the foreseeable future: the envelope is deliberately minimal.
2. **Contract version** — the payload semantics of a family/operation (`registry.resolve`, `diagnostics.trace`, …). Evolution happens here, not at the envelope.

The envelope and contract versions are independent: a contract can reach v2 while `scd-version` remains 1.

## 3. Envelope strictness (fail-closed framing)

The envelope is strictly validated:

- Unknown envelope fields: **reject** (typed refusal). The envelope is not an extensible bag; anything not in §3 of SCD-D4 is a contract failure.
- Wrong `scd-version`: reject.
- Missing or non-lowercase-hex `digest`, digest not matching payload bytes: reject (integrity failure).
- Unknown `contract` identifier: reject.

Rationale: permissive envelope parsing is the wire equivalent of a permissive trust stub. A reader that tolerates unknown framing invites drift; drift at framing is invisible until it is a security event.

## 4. Contract payload evolution rules

Within a major contract version:

- **Additive only.** New payload fields may be added if they are optional from the consumer's perspective (a v1 consumer tolerates their presence) and if they preserve the canonical profile (no floating-point, no new top-level outcome states).
- **No removal, no renaming, no retyping.** Any of these is a **major version bump**.
- **No new outcome states.** Introducing a new `verdict` or a new step `kind` changes the closed enumerations of SCD-D2/D3 and therefore requires a major bump. This prevents informal semantic drift at the wire.
- **Closed enumerations stay closed** within a major version.
- **Digest integrity is automatic:** because the digest covers the actual payload bytes, a payload with added fields produces a different digest than its predecessor — captured artefacts replay exactly as captured (SCT-8), and compatibility is verified against bytes, not schema guesses.

## 5. Error taxonomy versioning

The `F14-1-*` namespace is closed at v1. New error codes require a major bump. Codes are never reused with different meanings; a retired code is retired permanently. Consumers are required to treat unknown error codes as refusals (fail closed), never as success.

## 6. SP-4 revision disclosure preservation

Where a payload discloses revision material (`register_revision`, lineage, superseded/retired/tombstone references), that disclosure is **mandatory and non-removable** within the major version. A future version may add richer disclosure; it may not strip revision disclosure. This binds SP-4 (Revision-Disclosed Dissemination) into versioning law rather than convention.

## 7. Compatibility statements

For every contract, a v1 consumer is guaranteed:

- any v1 producer's envelopes parse and digest-verify;
- every v1 response is in the closed v1 outcome/error space;
- optional new fields in a later minor evolution do not alter any v1 field's meaning.

The deprecation mechanism is: a field or operation is first marked deprecated by Authority determination (recorded, not silent), remains fully functional for one major cycle, then is removed only at the next major bump. No silent deprecation exists — this mirrors SP-5 fail-closed discipline applied to evolution.

## 8. Cross-version replay

Captured artefacts replay byte-exactly forever under these rules: the digest covers actual bytes, and no rule permits retroactive reinterpretation of a captured payload. New producers may emit new minor fields; old artefacts remain what they were.

## Traceability

**Finding:** Envelope-strict, additive-only, closed-enumeration versioning preserves replay identity, failure explicitness and SP-4 disclosure across contract evolution, and structurally prohibits the silent drift that would otherwise accumulate at a wire boundary.

**Evidence:** SCD-D4 envelope and digest model; SCD-D2/D3 closed enumerations; SP-4/SP-5 doctrine; Exchange Plane manifest precedent (captured bytes are authoritative).

**Determination:** The rules in §3–§7 are the versioning and compatibility specification of record for all SCD contracts.

**Implication:** Future contract evolution is governed by mechanical tests (unknown field, removed field, new enum value, digest match) rather than judgement calls, and old evidence remains replayable indefinitely.
