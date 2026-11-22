# ECOS-F:6:2 D-4 — Persistence Round-Trip Report

Implementation deliverable, produced under the ECOS-F:6:2 Discovery
Behaviour Implementation commission (S-4 — Discovery Persistence
Round-Trip). Reports what WAS implemented: every discovery execution
performs Persist → Retrieve → Verify inside the pipeline, across all
three certified providers. Submitted for the ECOS-F:6:2 Disposition
Review; no self-acceptance occurs.

---

# 1. Basis

| Input | Locator |
|---|---|
| Commission | `ECOS-F-6-2-commission-authority-act.md` — S-4 (round-trip becomes CP3-C1 / CP3-C6 evidence) |
| Round-trip code | `internal/discovery/discovery.go` — `persistAndVerify` |
| Providers | Filesystem, SQLite, PostgreSQL (all certified; none deferred, none reduced) |

# 2. The Round-Trip, As Implemented

`persistAndVerify` closes every discovery execution:

1. **Persist** — the built discovery record document is persisted
   through the provider's validated `Persist` (the only write path in
   the store layer; no mutation capability exists — E-6 held).
2. **Retrieve (byte identity)** — the persisted record is retrieved and
   compared byte-for-byte with the document submitted. Divergence fails
   the execution closed.
3. **Layer-1 validation** — the retrieved bytes are validated with the
   generated validator (`gen.ValidateLatticeDocument`). A record that
   is not layer-1 valid fails the execution closed — Schema ≠
   Governance: the schema admits the document, no governance authority
   is exercised or created (E-11 held).
4. **Outcome** — only after identity and validation succeed does the
   execution return its outcome, carrying the record reference, the
   record sha256 and `RoundTripVerified: true`.

The round-trip is unconditional: it runs for result-bearing records and
for content-free denial records alike, on every provider surface,
including the fresh-process restart chain (D-6).

# 3. Provider Coverage

| Provider | Round-trip exercised by |
|---|---|
| Filesystem | `TestDiscoveryEndToEnd`, `TestDiscoveryProviderEquivalence`, restart chain T-21 |
| SQLite | `TestDiscoveryProviderEquivalence`, restart chain T-22 |
| PostgreSQL | `TestDiscoveryProviderEquivalence`, restart chain T-23 (live, provisioned ephemeral database; R-1 PostgreSQL availability explicitly verified before use) |

`TestDiscoveryProviderEquivalence` additionally retrieves each
persisted record after execution and asserts the stored bytes match the
outcome's recorded sha256 — the round-trip holds on the stored estate,
not just the in-flight execution (T-9..T-12).

# 4. Equivalence and Restart

Cross-provider equivalence of the round-trip estate is demonstrated two
ways:

- **In-process:** byte-identical outcome payloads across all three
  providers for five case shapes (full scope, single class, empty
  result, out-of-scope denial, gate-refusal denial).
- **Fresh-process:** the restart chain persists and verifies in
  separate OS processes; the discovery estate agrees after restart
  across all three provider pairs (`DISCOVERY RESTART EQUIVALENCE:
  PASS`, D-6).

No provider was deferred; no provider possesses reduced capability
(commission S-2 posture carried from the 6:1 substrate and re-demonstrated here).
