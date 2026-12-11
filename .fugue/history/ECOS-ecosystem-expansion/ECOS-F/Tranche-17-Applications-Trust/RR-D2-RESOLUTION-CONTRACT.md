# RR-D2 — Resolution Contract

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Core contract (RR-1)

```text
Resolve(identifier) → ResolveResult, error
```

Implemented on `*registry.Registry` (unscoped) and on `RegistryView` via `FamilyRegistry` (scoped). Outcomes:

| Outcome | Form | Exit discipline (CLI) |
|---|---|---|
| FOUND | verdict + posture + content per current-truth rule | exit 0 |
| NOT_FOUND | structured verdict, zero posture content | exit 1, loud stderr banner |
| AMBIGUOUS | structured verdict + sorted `Candidates`, no document | exit 1, loud stderr banner |
| INVALID | typed ET-1 refusal (`F14-1-RESOLVE-IDENTIFIER`, `F14-1-CLASS`, `F14-1-SCOPE`) | exit 1, no posture |

No silent fallback behaviour exists in any outcome path.

## 2. ResolveResult fields

```text
Identifier       the verbatim input identifier
Verdict          FOUND | NOT_FOUND | AMBIGUOUS
RegisterRevision governing register revision, disclosed on EVERY verdict (SP-4/RM-1)
Ref              resolved target (FOUND)
State            chain state of the resolved reference (FOUND)
Current          tip of the reference's chain (FOUND)
Superseded       resolved reference is an interior revision (FOUND)
RetiredBy        tombstone retiring the chain (FOUND, when retired)
TombstoneFor     target of the resolved tombstone (FOUND, when tombstone)
Candidates       sorted competing targets (AMBIGUOUS only)
Lineage          root→tip spine via SpineOf (FOUND)
DerivedFrom      typed Derived-From lineage of the served document (FOUND, when materialised)
Document         tip document, materialised only under the Query current-truth rule (FOUND)
```

NOT_FOUND and AMBIGUOUS carry definitive verdicts without content; only the AMBIGUOUS candidate set and `RegisterRevision` are disclosed.

## 3. Verdict semantics

- **FOUND**: exactly one authoritative target. Posture mirrors Query exactly (RR-D1 §D-4). Document materialises only when `ChainActive` or the resolved reference is itself the tombstone — a retired chain resolves to its tip posture without serving retired content as current.
- **NOT_FOUND**: qualified absent target, or bare identifier with zero matches. Definitive; never inferred, never fuzzy-matched.
- **AMBIGUOUS**: bare identifier matching more than one target. No silent winner selected (CE-2); the sorted candidate set is the disclosure.
- **INVALID**: the identifier cannot be classified — grammar violation, undeclared class, or out-of-scope qualified reference. Typed ET-1 refusal; no resolution posture exists.

## 4. Identifier grammar (RR-1, verbatim)

```text
CLASS/ID   qualified — exactly one "/", both segments non-empty, class declared
ID         bare — no "/", non-empty
otherwise  invalid → ET-1 F14-1-RESOLVE-IDENTIFIER
```

Evidence: `rrv2-03` (multi-slash `A/B/C` → F14-1-RESOLVE-IDENTIFIER), `rrv2-04` (undeclared class → F14-1-CLASS), `rrv2-05` (empty class segment → F14-1-RESOLVE-IDENTIFIER), `rrv2-06` (missing CLI argument → usage exit 2).

## 5. SDK contract (RR-8)

```text
Resolve(identifier)               → RegistryResolveResult, error
ResolveRevision(identifier)       → (RegisterRevision int, State string, Superseded bool, err)
ResolveLineage(identifier)        → (Lineage []RecordRef, DerivedFrom []RecordRef, err)
```

`RegistryResolveResult` mirrors the internal posture verbatim with verdict constants `ResolveFound` / `ResolveNotFound` / `ResolveAmbiguous`. `ResolveRevision` and `ResolveLineage` refuse **typed** on any non-FOUND verdict — the caller is never left guessing which failure occurred (RR-4). The SDK contract exposes no internal store semantics.

Evidence: `sdk/registry_test.go` `TestSDKRegistryResolve`, `TestSDKRegistryResolveRevisionLineage`, `TestSDKRegistryResolveCLIParity`; leg `rrv8-01-sdk-parity`.

## 6. Command surface (RR-9)

```text
lattice registry resolve <CLASS/ID | ID>
```

Read-plane only, revision-disclosed (`register revision N` on every banner), fail-closed (NOT_FOUND / AMBIGUOUS → exit 1 with loud stderr banner and sorted candidates; missing argument → usage exit 2). FOUND renders state, current, superseded/retired-by/tombstone posture, numbered lineage with root/tip roles, derived-from references and document byte count.

Golden output discipline is asserted by `cmd/lattice/registry_test.go` `TestRegistryResolveCommand` and `TestRegistryResolveAmbiguousCommand`, including read-plane audit before/after and ET-1 exit codes.

## 7. Error taxonomy of record

| Rule | Condition | Surface |
|---|---|---|
| `F14-1-RESOLVE-IDENTIFIER` | empty identifier; empty class/ID segment; >1 separator | ET-1, no posture |
| `F14-1-CLASS` | qualified identifier over undeclared class | ET-1, no posture |
| `F14-1-SCOPE` | scoped view, qualified identifier outside family scope | ET-1, no posture |
| lineage extraction | unparseable document / non-typed `Derived From` reference | ET-1 (`RuleClass`), fail closed |

NOT_FOUND and AMBIGUOUS are deliberately **not** in this table: they are verdicts on `ResolveResult` (RR-D1 §D-1).

## 8. Traceability

```text
Finding:      Every verdict discloses RegisterRevision.
Evidence:     rrv1-01..rrv4-03 all banners carry "(register revision 18)".
Determination: SP-4/RM-1 revision-disclosed dissemination preserved.
Implication:  Consumers identify governing revision without a second call.

Finding:      SDK refuses typed on non-FOUND for ResolveRevision/ResolveLineage.
Evidence:     sdk/registry.go refuse paths; TestSDKRegistryResolveRevisionLineage.
Determination: RR-4 fail-closed preserved at every contract layer.
Implication:  No silent fallback anywhere in the SDK surface.
```
