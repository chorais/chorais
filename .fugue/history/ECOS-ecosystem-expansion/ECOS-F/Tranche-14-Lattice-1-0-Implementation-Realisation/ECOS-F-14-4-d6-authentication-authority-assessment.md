# ECOS-F-14-4-d6 — Authentication & Authority Assessment (F14-D4-D6)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D6 (Domains B and C).
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Authority questions: *Who are you? How do you prove it? Who can see what?
> Who can change what? Who can administer what?*

## 1. Domain B — Authentication and Identity

| Capability | Realised state | Evidence |
|---|---|---|
| Admin-plane authentication | PRESENT, conformant | `internal/platform/authsecrets.go`, AUTH-1..AUTH-9, covering exactly 14 admin actions (F:13 certified) |
| Identity on the record path | ABSENT (PSU-004 DIVERGED) | `store.Persist(document []byte)` bytes-only; `CreateRequest` has no identity field; CLI lifecycle commands accept no actor flag (SM-14-D-1..D-5 transcripts) |
| Attribution fields | PLACEHOLDER ONLY | Engram Attribution/Provenance maps fabricated at creation (`internal/operator/craft.go` L192-196, L296-300) |
| Trust model | PRESENT (at-use) | Trust evaluated at use, verdict discarded post-use (understanding demonstrator TRUST line; FID-4 no-trust-carriage PASS; INV-8-26..29 discipline) |
| Identity registries | PRESENT (governance class plane) | FB-* identity family classes (7 classes) declared and governed |
| Principal/node identity for operators | ABSENT | No operator identity concept anywhere in the realised estate |

**Answer to "Who are you? How do you prove it?":** an admin-plane actor
proves itself through the AUTH-1..9 secret discipline for 14 admin actions;
everyone else — including every record mutation — is anonymous. This is the
PSU-004 divergence (F14-D4-D3 §2).

## 2. Domain C — Access Control and Authority

| Capability | Realised state | Evidence |
|---|---|---|
| Visibility classification gate (B-7/VG-2) | PRESENT, fail-closed | SM-14-D-7: Standard → delivered; Mesh → VISIBILITY-DENIED, located but content withheld; missing/ambiguous/unevaluable determinations deny uniformly (`internal/behaviour/visibility.go`) |
| Content-free denial discipline | PRESENT | Discovery counts denials content-free, never content-identified (SM-14-D-7: "2 visibility denials counted content-free") |
| Authority consultation before lookup (RG-1) | PRESENT | Every trace/show transcript: "authority consulted: seam RG-1 …" precedes registry lookup |
| Addressability ≠ authority | PRESENT, executable | AM-7 legend (`lattice explain`); NO-AUTHORITY for unrealised registry modes (`plugins://` — SM-14-D-7); AM-4 local-only designation disclosure |
| Authority domains / topology authority | PRESENT | DT-6 single authority domain "core"; locator-plane discipline (organisation and visibility, never authority, never a node) |
| Roles | ABSENT | No role model, no role registry class, no role evaluation anywhere |
| Permissions | ABSENT | No permission model; the only access control is classification-driven B-7 |
| Per-actor "who can change what" | ABSENT | Anonymous mutation; no ACL surface |
| Ownership | DECLARED ONLY | Authority fields (`authority_ref: ECOS-F, regime: organisational`) recorded on records; no enforcement semantics beyond admission |

**Answer to "Who can see what?":** determined by record visibility
classification through a fail-closed gate — not by who the viewer is, because
viewers have no identity. **"Who can change what?":** anyone with estate
access can mutate; **"Who can administer what?":** the 14 AUTH-covered admin
actions only.

## 3. Scenario evidence of differential visibility (the realised access model)

From SM-14-D-7 (identical viewer, different record classifications):

- `lattice assertion show d2-assertion-a` (Standard) → content delivered.
- `lattice assertion show d7-mesh-assertion` (Mesh) → located, content
  withheld, VISIBILITY-DENIED terminal outcome; trace step 6 discloses the
  denial; query returns FOUND with withheld content.
- `lattice discover` → 8 enumerated, 6 governed, 2 denials counted
  content-free; monotonic narrowing preserved.

This is executable proof that the access model is **record-classification
driven**. It also proves what is missing: every scenario used the same
anonymous viewer, so no role-driven differential is possible.

## 4. Determination

Domains B and C are real but thin: authentication exists only on the admin
plane; authority exists as record-level classification with fail-closed
discipline; identity, roles and permissions do not exist. PSU-004 divergence
is the root cause. Routing recommendation: identity-on-the-record-path plus a
role/permission model constitute a single coherent next-tranche work item;
subject to Authority decision. No work in this unit addresses it.

## 5. Honest negatives

No scenario fabricated a role. SM-14-D-7's expected outcome ("Role A / Role B
with different visibility outcomes") could not be executed as specified
because roles do not exist; the closest executable surrogate
(classification-driven differential) was executed instead and is disclosed as
a surrogate, not as satisfaction of the scenario as written.
