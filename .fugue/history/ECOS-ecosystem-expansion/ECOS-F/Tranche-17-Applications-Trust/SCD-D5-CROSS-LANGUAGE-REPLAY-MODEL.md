# SCD-D5 — Cross-Language Replay Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

How is Equivalent Inputs → Equivalent Outputs preserved and verified across the Go↔Python boundary, with acceptable variance?

**Acceptable variance: NONE.** This is a wire replay doctrine, not a statistical one.

## 2. Replay identity chain

Replay identity is established at three levels:

1. **Logical identity** — same request semantics (identifier, class, store, subject) under equivalent registry/store state.
2. **Payload identity** — the response payload serialises to identical canonical JSON bytes (SCD-D4 profile).
3. **Digest identity** — the SHA-256 over those payload bytes is identical, verifiable independently in Go or Python.

The digest is the verification pivot: a Python consumer does not need to reimplement Lattice semantics to verify a Go-produced artefact. It recomputes the digest over the payload bytes it received and compares. Agreement proves byte-level identity of the captured material; disagreement proves corruption or non-canonical serialisation. This is the same manifest discipline already accepted on the Exchange Plane.

## 3. Verification channels (no sockets)

Cross-language verification during WS-G uses files and pipes only — consistent with AG-4 (no listeners, no sockets, no endpoints anywhere in WS-G):

- **Artefact files:** a Go execution writes request/response envelopes to files; Python reads them, recomputes digests, re-canonicalises payloads, and asserts byte equality.
- **Pipes:** the same material streamed through a pipe, verified byte-for-byte at the receiving end.

Both channels exercise exactly the serialisation surface (SCD-D4) without exercising any transport — which is correct at this stage, because transport instantiation is P5-R/WS-S work.

## 4. The SCT battery

The commission formalises the following battery as the replay/validation model for wire-grade contracts. It is specified now (design) and executed at P5-R; it is also the regression asset the Authority will require at realisation acceptance.

| ID | Test | Validates |
|------|------|-----------|
| SCT-1 | Deny-all exhaustiveness | Every contract op fails closed under `DenyAllAuthorizer`; no op succeeds through any code path. |
| SCT-2 | Reject-all exhaustiveness | Every contract op fails closed under `RejectAllAuthenticator`. |
| SCT-3 | Anonymous unusability | Unauthenticated/no-principal requests are unusable end-to-end; no implicit anonymous grant exists. |
| SCT-4 | Wire round-trip golden fixtures | Every op × every outcome state × every error code round-trips byte-identically through the canonical profile. |
| SCT-5 | Python-verifies-Go-artefact | Go-produced envelopes verified digest-exact in Python, over files and pipes (never sockets). |
| SCT-6 | Failure-state transparency | FOUND/NOT_FOUND/AMBIGUOUS/INVALID and typed refusals remain distinguishable after serialisation round-trips (SCP-4/AC-SCD-3). |
| SCT-7 | Zero-listener repo assertion | Static assertion: no `net.Listen`/socket/endpoint construction exists in contract or seam code. |
| SCT-8 | Boundary replay | Equivalent registry state + equivalent identifier → byte-identical envelope, across repeated executions (RR-PD-3 inheritance at the wire). |
| SCT-9 | No-persistence / no-governance-coupling | Contract execution leaves no registry mutation and touches no governance surface (SP-2/SP-3, RR-PD inheritance). |
| SCT-10 | Denial-path auditability | Every denial is observable (SCT-10 also defines the seam audit posture: WS-G denials are local and diagnostic; wire audit emission begins only at P5-R/WS-S). |

## 5. Role of the fail-closed seams in replay

The trust seams (SCD-D6) participate in the battery as fail-closed defaults: under `RejectAllAuthenticator` and `DenyAllAuthorizer`, every contract operation is denied, and the denial is itself deterministic (same input → same refusal). WS-S later converts the expectations from "denies all" to "denies per policy" — the battery structure survives unchanged; only the expected outcomes of SCT-1/SCT-2/SCT-3 change under explicit Authority direction. This makes the trust fabric's arrival a substitution of policy inside an existing, proven harness rather than a retrofit of the harness.

## 6. Determinism posture at realisation

At P5-R, transport instantiation (NR-2 multi-process runtime) requires determinism re-certification: equivalent discovery-independent registry state across processes must produce equivalent envelopes. The battery (SCT-4, SCT-5, SCT-8) is the evidence vehicle. No cross-process variance is acceptable under this doctrine.

## Traceability

**Finding:** Cross-language replay with zero variance is achievable and verifiable without shared runtime, because digest verification pivots on canonical payload bytes rather than reimplemented semantics, and because the fail-closed seams make denial paths themselves deterministic.

**Evidence:** SCD-D4 canonical profile; Exchange Plane manifest discipline precedent; realised RR-PD-3 replay determinism; AG-4 constraints (files/pipes only); A1 SCP-3.

**Determination:** The three-level identity chain (§2), the no-socket verification channels (§3) and the SCT-1..10 battery (§4) are the cross-language replay model of record.

**Implication:** At P5-R, acceptance evidence for wire replay is pre-specified and mechanical; WS-S trust arrival is a policy substitution inside a fixed harness, not a harness rebuild.
