# SCD-D6 — Trust Seam Specification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Status of this deliverable

This is specification text only. The interface listings below are contract designs, not committed code: no Go files were created or modified for this commission (design-only authority; AC-SCD-9). Physical placement of the seam packages is deferred (OSSD-RA-D5-C) to the P5-R realisation commission under WS-S oversight of enforcement.

## 2. Seam inventory (of record)

| Seam | Contract | Fail-closed default |
|------|----------|---------------------|
| TS-1 Principal | `PrincipalContext`, `PrincipalResolver` | No principal → unusable (no implicit anonymous identity) |
| TS-2 Authentication | `Authenticator` | `RejectAllAuthenticator` |
| TS-3 Authorisation | `Authorizer` | `DenyAllAuthorizer` |
| TS-4 Audit | `AuditSink` | Nothing emits in WS-G (local diagnostic record only) |

## 3. TS-1 — Principal seam

```
// SPEC TEXT — not committed code
type PrincipalContext struct {
    PrincipalID string   // empty = unauthenticated; never synthesised
    Attributes  map[string]string
}

type PrincipalResolver interface {
    // Resolve returns a PrincipalContext or an error.
    // It MUST NOT synthesise an anonymous principal.
    Resolve(credentials Material) (PrincipalContext, error)
}
```

Rules: a request without a resolvable principal is unusable end-to-end (SCT-3); no code path may construct a default or anonymous principal; `PrincipalID` empty is a fail state, not a sentinel meaning "allowed".

## 4. TS-2 — Authentication seam

```
// SPEC TEXT — not committed code
type Authenticator interface {
    // Authenticate returns the PrincipalContext for the presented
    // material, or a rejection error. It MUST NOT return a
    // permissive or pass-through result.
    Authenticate(credentials Material) (PrincipalContext, error)
}

// Reference default — rejects every presentation.
type RejectAllAuthenticator struct{}
```

`RejectAllAuthenticator` rejects every input unconditionally and deterministically. It is the mandated default until WS-S installs real providers (TSP-4). Permissive and pass-through stubs are prohibited without exception (TSP-2/TSP-3): a trust seam that cannot fail closed shall not exist — now programme guidance by Authority determination.

## 5. TS-3 — Authorisation seam

```
// SPEC TEXT — not committed code
type Authorizer interface {
    // Authorize returns a decision for principal × operation × resource.
    // Default posture: deny.
    Authorize(p PrincipalContext, op Operation, res Resource) (Decision, error)
}

// Reference default — denies every combination.
type DenyAllAuthorizer struct{}
```

`DenyAllAuthorizer` denies every principal/operation/resource combination, deterministically. Unknown operations and unknown resources deny (fail closed on the unknown, not allow). Authorization logic itself is WS-S responsibility (TSP-5); this seam defines only the boundary and the default posture.

## 6. TS-4 — Audit seam

```
// SPEC TEXT — not committed code
type AuditSink interface {
    // Record receives audit material. During WS-G, nothing
    // in the contract layer emits: the default sink is the
    // empty sink.
    Record(event AuditEvent)
}
```

WS-G posture: the empty sink — no audit emission exists in the contract design, so there is nothing to leak before governance realises what audit means. The seam reserves the integration point for governance (per the original commission: "Reserve governance integration. No implementation authority."). Emission semantics, event taxonomy and governance coupling are WS-S scope.

## 7. Deliberately excluded (WS-S-owned)

Federation interfaces, identity-provider contracts, RBAC models, secrets/keys material and trust-fabric posture are deliberately absent from this specification. Designing them now would either pre-empt WS-S decisions or create interfaces WS-S would have to retrofit. The four seams above are the complete trust-seam inventory of record (OSSD disposition).

## 8. Interaction with the contracts

Seams attach at the transport/service boundary, not inside payloads: no SCD payload carries principal, credential, authorization or audit fields (SCD-D2/D3 trust-dependency rows). A future service realisation composes: transport → Authenticator → PrincipalResolver → Authorizer → contract operation → AuditSink. Under the fail-closed defaults, every composition denies; the denial is deterministic and diagnosable (SCT-10).

## Traceability

**Finding:** The four approved trust seams can be fully specified before trust implementation exists, in fail-closed-only form, with permissive and pass-through postures structurally excluded.

**Evidence:** Authority OSSD disposition (TS-1..TS-4 inventory; RejectAllAuthenticator/DenyAllAuthorizer admissible; permissive/pass-through rejected; "a trust seam that cannot fail closed shall not exist" as programme guidance); TSP-1..TSP-5; OSSD-RA-D5-C placement deferral.

**Determination:** The TS-1..TS-4 specifications above are the trust seam specification of record; the fail-closed defaults are the mandated WS-G posture; identity providers and authorization logic remain WS-S.

**Implication:** P5-R realisation inherits a complete, pre-specified seam boundary: WS-S delivers the locks, and the doors were designed so that nothing passes through until the locks exist.
