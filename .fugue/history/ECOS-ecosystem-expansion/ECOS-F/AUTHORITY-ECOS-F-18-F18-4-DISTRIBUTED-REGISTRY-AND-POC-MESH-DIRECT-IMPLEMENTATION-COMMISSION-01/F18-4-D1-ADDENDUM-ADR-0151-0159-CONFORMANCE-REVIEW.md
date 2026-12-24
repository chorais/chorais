# F18-4-D1 Addendum — ADR-0151 through ADR-0159 Conformance Review

Instrument context: AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (ISSUED / OPERATIVE)
Scope: mid-execution Authority instruction — ensure the distributed registry implementation follows ADR-0151 through ADR-0159.
Posture: E-1 conformance audit. The ADRs constrain conformance; the F18-4 commission remains the sole authority for implementation scope. ADR files are protected and were read-only throughout.

Surfaces audited (full read):

- `lattice/internal/distregistry/record.go` — closed 11-field record schema, SHA-256 digest over canonical content, strict decoding (DisallowUnknownFields), closed record-type/capability/subject/state enums.
- `lattice/internal/distregistry/store.go` — governed publication via local governance hook, integrity verification, deterministic ingest, resolution classification, conflict quarantine, 64 KiB record bounds, secret-free closed audit schema, co-location refusal.
- `lattice/internal/distregistry/sync.go` — ingest outcome ordering (schema → integrity → publisher trust → state/revision rules), terminal revocation quarantine, anti-rollback, duplicate suppression.
- `lattice/internal/mesh/node.go` — fail-closed node construction, isolated roots, explicit governed peer enrolment, publisher trust evaluated against the LOCAL trust fabric, publisher/credential-owner attribution match.
- `lattice/internal/mesh/authority.go` — staged authentication/authorisation refusal, mode resolution, effective-authority intersection (scope + resource policy + trust + delegation), WS-B-3 refusal precedence.
- `lattice/internal/mesh/transport.go` — loopback-only HTTP adapter, closed envelopes, staged 401/403, bounded bodies/exchanges, per-record provenance refusal (no provenance relaying), secret-free audit stream.
- `lattice/internal/mesh/client.go` — loopback-only http client, declared timeout, bounded response reads, closed-schema decoding, URL-only error carriage.

## Per-ADR conformance determination

| ADR | Load-bearing decisions | F18-4 determination |
|---|---|---|
| ADR-0151 (Identity) | D-2, D-6, D-7, D-8 | CONFORMS. Registry records confer no authority (Discover/Resolve return records only; REG4-09 posture). Withdrawal/revocation is a state change with Digest recomputation — never an identity event; records are never deleted. Record provenance carries PublisherNode + TrustRef; a receiving node re-evaluates trust locally; identity is never asserted across the mesh boundary. The closed 11-field schema is a legitimate semantic-conformance decision commissioned by F18-4 §10-A. |
| ADR-0152 (Addressability) | D-A, D-D, D-H, D-K | CONFORMS. Mesh peer Endpoints are layer-3 locators in mutable operational context; node IDs are locational identifiers and are never the canonical anchor; authority derives from trust records and governance hooks, never from addressability. Designation is not grant. Locator failure uses typed ET1/ET2 failures and closed outcome enums (see observation O-1 on FF vocabulary). Implementation-neutral. |
| ADR-0153 (Resolution) | D-1, D-4, D-6, D-7 | CONFORMS. Resolution is authority consultation: the store commits a validated result or returns a loud typed failure (VALID / UNKNOWN / EXPIRED / REVOKED / CONFLICTING / UNTRUSTED / UNAVAILABLE) — no silent fallback, no least-effort pick. Failure-ownership precedence mirrors FF-8-precedes-evaluation: malformed records are refused at the boundary before authority or trust evaluation, with a single owning classification. Equal-revision/different-body ambiguity is quarantined as CONFLICT, never implicitly picked. |
| ADR-0154 (DAG) | Declaration Admission Governance posture | CONFORMS. Store admission (schema, integrity, publisher authorisation) is pre-discovery admission arbitration; the registry never constructs candidate sets, selects outcomes, or resolves on behalf of callers. Admission-layer classifications are not reclassified downstream. |
| ADR-0155 (Federation) | FED-4, not-federation clarification, never-transfer triad, D-8 | CONFORMS. Every mesh interaction is independently authenticated and locally trust-evaluated (FED-4). Mesh plumbing is implementation topology, not federation; topology and mechanism confer nothing. Records carry provenance references, never trust verdicts (never-transfer triad). The PoC mesh is IMPLEMENTATION-CLASS topology; the only architectural topology remains the authority boundary. |
| ADR-0156 (Discovery) | D-2, D-3, D-7 | CONFORMS. Publication is the visibility declaration; Discover returns only locally admitted, integrity-verified, unexpired, unrevoked (VALID) records. Discovery returns declared-state metadata for explicitly published records; it mints no identity, resolves nothing, and authorises nothing. Typed failure responses preserve Unavailable ≠ Denied at the transport. |
| ADR-0157 (Trust and Provenance) | D-1..D-6, D-8, D-11 | CONFORMS. Trust is local, evaluated, never propagated; conditions are carried, not records (TrustRef references, never embedded verdicts). Layer A/B separation and governance-refusal precedence are preserved at the mesh boundary (staged 401/403; AUTH4-08). The provenance carriage floor is answered in requirement-form through the closed schema: PublisherNode (PR-1), TrustRef (PR-2), record identity/revision/state (PR-3), Digest (PR-6); PR-4 evidence and PR-5 delegation are evaluated at the mesh execution boundary via DelegationID and the exchange outcome stream — see observation O-2. Provenance is consumed read-only and never becomes trust (PublisherTrusted is evaluated against the local trust fabric; TM4-06). Missing trust data fails closed. The JSON PoC transport is implementation-class per D-11. |
| ADR-0158 (Families) | family constructs | CONFORMS / NOT IN SCOPE. No family constructs are implemented; peer enrolment is an explicit declared governance act, never inferred from discovery, exchange, visibility or trust (D-2 membership-never-inferred posture at mesh scope). |
| ADR-0159 (Replication) | D-4 | CONFORMS. Ingested records are held locally and are never authoritative by origin; anti-rollback and terminal revocation preserve revocation provenance across resynchronisation; unresolved conflicts are quarantined, never reconciled by implicit recency. |

## Conformance observations (recorded, no product change required)

- O-1: The FF-1..FF-10 failure-class vocabulary is doctrine-side vocabulary of ADR-0153/0152; the implementation achieves semantic conformance through ET1/ET2 typed failures and closed outcome enums (ResolutionState, IngestOutcome, mesh dispositions). No code change required.
- O-2: The six-element provenance chain of ADR-0157 D-4 is answered in requirement-form: PR-1/PR-2/PR-3/PR-6 travel in the closed record schema; PR-4 (execution evidence) and PR-5 (delegation) are evaluated and attributed at the mesh execution boundary (DelegationID header, PeerContext attribution, exchange outcomes). Deeper provenance enrichment is a successor concern reserved for later milestones, consistent with the commission's bounded scope.
- O-3: Discover returns declared-state metadata for explicitly published records rather than the doctrine-side candidate-reference pipeline of ADR-0156; this is a commission-bounded implementation posture that never confers authority and is recorded here for successor visibility.
- O-4: The PoC mesh is implementation-class topology, and the JSON-over-loopback transport is implementation-class per ADR-0157 D-11; neither is represented as federation architecture or a production wire format.
- O-5: Peer enrolment is an explicit declared governance act (EnrolPeer with governed actor, existing principal, loopback endpoint and future trust expiry), mirroring the ADR-0158 membership-never-inferred posture at mesh scope.

## Disposition

ADR-0151 through ADR-0159: CONFORMS — no material divergence requiring product change. Five conformance observations recorded above and carried into the F18-4 deliverable crosswalk (F18-4-D1/D2/D3). No protected ADR surface was modified.
