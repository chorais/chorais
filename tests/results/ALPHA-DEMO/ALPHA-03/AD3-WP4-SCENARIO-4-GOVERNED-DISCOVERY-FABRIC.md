# AD3-WP4 — Scenario 4: Governed Discovery Fabric

**Tranche:** ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal
**Date:** 2026-11-23
**Audience:** Strategic / Architectural
**Core message:** *The fabric grows while the boundary remains unchanged.*
**Narrative anchor:** beat 5, 10:30–14:15 — six stages (Known → Discoverable → Connected → Restricted/Denied → Growth → Direction line), per the ACCEPTED AD3-WP3 assessment (Position B: Governed Discovery Fabric; standalone fabric experience SELECTED).
**Governing rulings:** N-R3 · N-R3A · N-R3B · AP-1 · AP-5 · WP3 Authority determination ("Distributed-Fabric Direction: PERMITTED AS EXPLICITLY-LABELLED FUTURE DIRECTION ONLY")
**Evidence base:** rehearsal capture (2026-11-23, /tmp/lattice-s4-rehearsal) + live re-verification this session (fresh stores, request `s4-disc-alpha`); `AD3-WP3-LATTICE-NARRATIVE-ASSESSMENT.md` (ACCEPTED).

---

## 1. Preconditions

| # | Precondition | Verified |
|---|---|---|
| P-1 | lattice repository; commands run from lattice root as `go run ./cmd/lattice …` | YES |
| P-2 | Fixture payloads (rehearsal scratch): `coll.yaml` (FA-COLLECTION, conformant, `Lineage: {}`), `coll-invalid.yaml` (missing required `Id`), `disc-in-scope.yaml`, `disc-out-of-scope.yaml` (B-8 discovery requests with `scope.classes`) | YES |
| P-3 | Providers: `filesystem` (location = directory), `sqlite` (location = directory; `records.db` created inside), `postgres` (location = DSN, e.g. `postgres://127.0.0.1:5432/postgres?sslmode=disable`) — names are `filesystem`/`sqlite`/`postgres`, **not** `fs` | YES |
| P-4 | Endpoint-independence: no external service required except postgres for the growth stage (fs+sqlite stages run fully offline) | YES |

**Staging layout:** use a fresh directory per demonstration (e.g. `/tmp/ad3-s4/`), so every persist is a first persist and every digest is freshly earned. Example fixture copies: `/tmp/lattice-s4-rehearsal/scratch/`.

## 2. The Script — Six Stages (10:30–14:15)

**Story line:** "Knowledge is discovered through governed relationships. Watch the fabric grow — and watch the boundary not move."

### Stage 1 — Known (persist + fail-closed admission)

```text
$ go run ./cmd/lattice persist -provider filesystem -location /tmp/ad3-s4/fs -file scratch/coll.yaml
PERSISTED: FA-COLLECTION/fa-collection-001
```

Then refuse a non-conformant document (missing required `Id`):

```text
$ go run ./cmd/lattice persist -provider filesystem -location /tmp/ad3-s4/fs -file scratch/coll-invalid.yaml
LATTICE: FAIL (persist): ET-1 persist [E-MISSING-REQUIRED] (Id): required field absent at admission (full responsibility grade at admission, ADR-0116 D-3)
exit status 1
```

Story: "Admission is fail-closed. A document that cannot answer for itself never becomes knowledge."

### Stage 2 — Discoverable (governed read path, both directions)

In-scope request (`scope.classes: [FA-COLLECTION]`):

```text
$ go run ./cmd/lattice discovery -provider filesystem -location /tmp/ad3-s4/fs -file scratch/disc-in-scope.yaml
LATTICE: discovery
kind: discovery
request: s4-disc-in-scope
record_ref: FD-DISCOVERY-RESULT-RECORDS/s4-disc-in-scope
record_sha256: e78e54b6d61cdbd5fe0e67ae3753303fe58a8c085f2d425761dc021e9d0b6f52
round_trip_verified: true
scope_classes:
  - FA-COLLECTION
enumerated: 1
evaluated: 1
results: 1
result_refs:
  - FA-COLLECTION/fa-collection-001
ordering_digest: 7c40f47b550da3991b1e5cd8248a3f8b5ae7c39c7972a2c5f19ae9e3d084b47f
governance_proposals: 1
```

Out-of-scope request:

```text
$ go run ./cmd/lattice discovery -provider filesystem -location /tmp/ad3-s4/fs -file scratch/disc-out-of-scope.yaml
...
denial: true
denial_reason: request scope contains classes outside the ratified discovery scope set (ECOS-F:6 Scoped Read-Path Enumeration); no content evaluated, content-free denial record persisted
```

Story: "Out of scope, the fabric denies **before** it ever looks: no content is evaluated, and the denial itself becomes a content-free record. Denied, never content-identified."

### Stage 3 — Connected (the fabric renders from real store surfaces)

```text
$ go run ./cmd/lattice fabric -provider filesystem -location /tmp/lattice-s4-rehearsal/fs \
    -class FA-COLLECTION -class FABRIC-FF-B -class FABRIC-FF-C
```

Captured DOT (abridged):

```text
digraph lattice_fabric {
  label="Lattice Knowledge Fabric (real store surfaces; admission is fail-closed)";
  n_FA_COLLECTION_fa_collection_001 [label="FA-COLLECTION\nfa-collection-001", ...];
  n_FABRIC_FF_B_fabric_ff_b_000 [label="FABRIC-FF-B\nfabric-ff-b-000", ...];
  n_FABRIC_FF_C_fabric_ff_c_001 [label="FABRIC-FF-C\nfabric-ff-c-001", ...];
  n_FABRIC_FF_C_fabric_ff_c_001 -> n_FABRIC_FF_B_fabric_ff_b_000 [label="Advertisement Reference"];
  subgraph cluster_legend { ... }
}
```

**AP-1 note:** `coll.yaml` has `Lineage: {}` — it is truthful that the FA-COLLECTION alone contributes no fabric edges; the FABRIC-FF-B/FF-C fixtures carry the Advertisement Reference edge. Do not imply the demo collection is connected by itself.

### Stage 4 — Restricted / Denied (corruption is surfaced, not hidden)

Stage a corrupt-on-disk record in the filesystem store, then re-run `fabric`: the record renders as a **DENIED** node (salmon overlay) — the fabric shows the boundary instead of the secret. An absent referenced record renders as an unresolved grey node (B-8 discovery request), which coexists truthfully.

**Verified staging (re-check 2026-11-23, fresh store `/tmp/ad3-s4/fs`, from lattice root):**

```text
# Stage 1 persist coll.yaml + ff-b-000.yaml + ff-c-001.yaml (scratch fixtures)
$ go run ./cmd/lattice fabric -provider filesystem -location /tmp/ad3-s4/fs \
    -class FA-COLLECTION -class FABRIC-FF-B -class FABRIC-FF-C
# baseline: fa-collection-001 lightblue, fabric-ff-b-000 lightgreen, fabric-ff-c-001 wheat;
# edge FF-C → FF-B "Advertisement Reference"; legend intact

# corrupt: back up, overwrite the stored record with non-document content
$ cp /tmp/ad3-s4/fs/records/FA-COLLECTION/fa-collection-001.yaml /tmp/ad3-s4/fa-collection-001.yaml.bak
$ printf 'not: a lattice document\n' > /tmp/ad3-s4/fs/records/FA-COLLECTION/fa-collection-001.yaml
$ go run ./cmd/lattice fabric -provider filesystem -location /tmp/ad3-s4/fs \
    -class FA-COLLECTION -class FABRIC-FF-B -class FABRIC-FF-C
# → n_FA_COLLECTION_fa_collection_001 [label="FA-COLLECTION\nfa-collection-001\nDENIED (fail-closed retrieve)",
#     shape=box, style="dashed,filled", fillcolor=salmon, fontcolor=darkred];
#   other nodes and the FF-C → FF-B edge render normally (boundary is per-record)

# restore and re-render
$ cp /tmp/ad3-s4/fa-collection-001.yaml.bak /tmp/ad3-s4/fs/records/FA-COLLECTION/fa-collection-001.yaml
$ go run ./cmd/lattice fabric … # node returns to lightblue; no DENIED marker
```

Rehearsal evidence: captured in the 2026-11-23 rehearsal pass and **re-verified live in this session's corruption re-check** (fresh store; DENIED overlay appeared and cleared on restore, other nodes unaffected). Fixture note: the FF-C fixture (`scratch/ff-c-001.yaml`) is now materialised in the rehearsal scratch so all three persists are reproducible from scratch files.

### Stage 5 — Growth (one envelope, three stores, byte-identical outcomes)

Persist the same document to fresh `sqlite` and use the postgres store, then run the **same discovery request** against all three providers:

```text
$ go run ./cmd/lattice persist -provider sqlite -location /tmp/ad3-s4/sqlite -file scratch/coll.yaml
$ go run ./cmd/lattice discovery -provider filesystem -location /tmp/ad3-s4/fs    -file scratch/disc-alpha.yaml   # record_sha256: e3c46a94…  ordering_digest: 7c40f47b…
$ go run ./cmd/lattice discovery -provider sqlite    -location /tmp/ad3-s4/sqlite -file scratch/disc-alpha.yaml   # record_sha256: e3c46a94…  ordering_digest: 7c40f47b…
$ go run ./cmd/lattice discovery -provider postgres  -location "postgres://127.0.0.1:5432/postgres?sslmode=disable" -file scratch/disc-alpha.yaml   # record_sha256: e3c46a94…  ordering_digest: 7c40f47b…
```

**disc-alpha.yaml derivation (recorded for repeatability):** the request was derived from `scratch/disc-in-scope.yaml` with request ID `s4-disc-alpha` (a fresh request ID is required per store-fresh staging — reusing a consumed ID fails closed per the bonus beat below). Re-derive at rehearsal time; digests shown must come from the run just performed (§5).

All three verified **byte-identical** this session (2026-11-23, request `s4-disc-alpha`: identical `record_sha256 e3c46a94d68bbee642658060210fdd6a827f6c4475336839083af1cb0515353d` and `ordering_digest 7c40f47b550da3991b1e5cd8248a3f8b5ae7c39c7972a2c5f19ae9e3d084b47f`).

Story: "Three kinds of storage. One envelope. The discovery outcome is byte-identical everywhere — the governance boundary did not move to accommodate a bigger fabric."

Truthful asymmetry note: in the current staging, the postgres store persists across sessions (it already holds records from rehearsal); filesystem and sqlite stores are created fresh per demonstration. Disclose if asked, or provision a dedicated demo database for a fully-fresh postgres run.

Bonus fail-closed beat (optional, 10 s): re-running the **same discovery request ID** against a store that already holds its result record fails closed — `ET-1 persist: record already exists`. Requests are singular, recorded events.

### Stage 6 — Direction line (10 s, explicitly-labelled future direction ONLY)

Spoken, labelled, no diagram implying live peers:

> "The same envelope governs three kinds of storage today; it is designed so that many stores can join without the boundary moving."

**AP-1 binding:** say **"store"**, never "participant"; do not demonstrate or imply mesh membership, placement, federation, DF-B or DF-C (`join_mesh` records-without-contacting and `MeshPropagation.merge_peer_snapshot` remain unimplemented stubs). The greater-than-the-node idea is SUPPORTED BY ARCHITECTURAL DIRECTION with an implemented seed (multi-provider envelope) — present exactly that.

## 3. Timing

| Stage | Allocation |
|---|---|
| 1 Known | ~45 s |
| 2 Discoverable | ~60 s |
| 3 Connected | ~60 s |
| 4 Restricted/Denied | ~45 s |
| 5 Growth | ~60 s |
| 6 Direction line | ~10 s |

Total ~4:40 against the 10:30–14:15 slot (3:45) — **trim Stage 4 to the corrupt-record moment only** if the slot is tight; Stage 5 Growth is the stage that must never be cut (it carries the beat's message).

## 4. Fallbacks

- Fully endpoint-independent except the postgres leg of Stage 5; if postgres is unreachable, show fs + sqlite byte-identical and say plainly that the postgres leg is omitted from today's run (AP-1).
- Every stage is a local CLI command; the entire scenario can run from a recorded terminal transcript if staging fails.

## 5. AP-1 Annotations (binding)

- Digests shown must come from the run just performed (fresh staging) — never re-show rehearsal digests as if live.
- `Lineage: {}` honesty note (Stage 3).
- Denial records are content-free by construction; do not paraphrase them into implying content was inspected.
- Stage 6 wording is binding: labelled future direction, "store" not "participant", no mesh/federation implication.
