# SCD-D8 — Chorais Integration Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

Do the SCD contracts actually serve Chorais (Python) as a first-class cross-runtime consumer — and is the design free of Go-SDK-ergonomic bias?

The Authority has already determined the frame: Chorais↔Lattice is a first-order architectural boundary; Go SDK embedding is not a valid cross-runtime strategy (OSSD disposition); the Exchange Plane is the sanctioned channel of record (OSSD-PD-2); cross-runtime contracts are designed at a wire boundary (OSSD-PD-3).

## 2. What Chorais gets from the SCD design

- **Byte-verifiable material.** Chorais can verify any Lattice-produced envelope by recomputing the SHA-256 payload digest in Python (`hashlib.sha256` over payload bytes) — no Lattice code, no Go toolchain, no FFI.
- **Language-neutral shapes.** Every payload is dicts/lists/str/int/bool/None. The canonical profile (sorted keys, `,`/`:` separators, `ensure_ascii=False`, no floats) is producible in Python with one stdlib call: `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)`.
- **Explicit failure space.** FOUND/NOT_FOUND/AMBIGUOUS plus typed `F14-1-*` refusals survive the wire (SCD-D4 §5); Chorais can branch on failure states without guessing.
- **Mandatory disclosure completeness.** Trace's structurally mandatory `missing` array gives Chorais a machine-checkable completeness signal for provenance material.

## 3. What deliberately does not exist for Chorais in WS-G

- **No Python bindings, no client library, no transport client.** Contract design authority does not extend to realisation (P5-D vs P5-R). A Python client library is P5-R work, gated like all realisation work.
- **No network consumption path.** Until P5-R/WS-S, Chorais integrates with Lattice through the Exchange Plane (files, manifests) — which remains the sanctioned channel and needs no service.
- **No trust surface.** Chorais sees no principal/authorization semantics because payloads carry none (seams attach at transport, SCD-D6 §8). When WS-S realises trust, Chorais inherits it at the same seam boundary as every other consumer — no Chorais-specific trust path exists or is permitted.

## 4. Evaluation against language neutrality (AC-SCD-1)

| Check | Result |
|-------|--------|
| Payload types representable natively in both Go and Python | Yes (dict/list/str/int/bool/None) |
| Serialisation byte-identity achievable without shared library | Yes (SCD-D4 §4 profile; stdlib on both sides) |
| Digest verification possible in either language independently | Yes (SHA-256 stdlib both) |
| Failure states distinguishable in Python without Go semantics | Yes (closed outcome/error space) |
| Any Go-only idiom in contract shapes (channels, interfaces, errors-as-values in payload) | None |
| Any floating-point or locale-dependent formatting in payloads | None (hard rule, SCD-D4 §4.5) |

## 5. Chorais' future consumption path (projected, not authorised)

The projected P5-R/WS-S posture, for orientation only:

1. WS-G/P5-D (now): Chorais verifies and produces canonical exchange/contract material at the file boundary.
2. P5-R (post-WS-S): Chorais consumes Registry Read and Diagnostic contracts over the realised transport, behind realised trust seams, with the same fail-closed posture as any consumer.
3. Deferred families (`Discover`, `Formulate`, write family) become available to Chorais only under their own gating (CF-PFR-2 conditions, S-5, governance realisation respectively).

Nothing in this design creates a Chorais pathway that bypasses those gates.

## 6. Risk review

- **Risk: Go-ergonomic bias.** Mitigated by design: no Go types leak into payloads; the canonical profile is symmetric across languages; the digest pivot makes Go's runtime irrelevant to verification.
- **Risk: Chorais-driven scope creep into realisation.** Mitigated: this commission grants no realisation authority; D10 keeps every realisation gate intact.
- **Risk: two integration channels diverge (Exchange Plane vs wire).** Managed deliberately: they serve different purposes (Exchange Plane = file-based programme material with manifests; wire = future service consumption) and share the same manifest/digest discipline, so verification habits are identical in both.

## Traceability

**Finding:** The SCD design serves Chorais as a first-class consumer through stdlib-only verification and language-neutral canonical material, with zero Go-SDK bias and zero Chorais-specific trust or transport pathway.

**Evidence:** OSSD dispositions (OSSD-PD-2/3; Go SDK embedding rejected; cross-runtime as primary concern); SCD-D4 canonical profile; SCD-D5 digest pivot; A1 AC-SCD-6.

**Determination:** Chorais↔Lattice integration is directly and adequately addressed by the contract design as specified; no additional contract or binding is required or authorised at P5-D.

**Implication:** When trust fabric arrives, Chorais inherits it through the same seams as all consumers, and the Exchange Plane↔wire transition is a carriage change, not a verification-model change.
