# ECOS-F:3:5
# D-5 — Certification Report

## Status

Execution Deliverable — Certification Evidence

## Work Unit

```text
ECOS-F:3:5
F-D Discovery & Exchange + F-E Observation & Health Cohort Derivation
```

---

# Verification Battery

```text
Regeneration gate   go run ./cmd/registergen -verify   PASS (empty diff)
Build               go build ./...                     PASS
Vet                 go vet ./...                       PASS
Tests               go test ./...                      PASS (all packages)
Certification       go run ./cmd/certify               PASS
```

Test packages passing:

```text
internal/assertion
internal/certify
internal/harness
internal/identity
internal/restart
internal/store/fs
internal/store/postgres
internal/store/sqlite
tests
```

---

# Certification Output

```text
REGISTER:            revision 5, 43 classes
REGISTER LINKAGE:    PASS — revision 5, class FA-ASSERTION declared in Register
INDEX:               11 entries — PASS — 11 entries complete, no orphans
REGENERATION:        PASS — regenerated artefacts diff empty against the repository
ERROR TAXONOMY:      PASS — ET-1 fail closed and ET-2 explicit degradation
                     are type-distinguishable across absent, invalid,
                     duplicate and corrupt probes
PATH:                PASS — admission, retrieval, supersession and
                     preservation certified
DRIFT:               PASS — no information outside the Register:
                     regeneration empty, provider verdicts match
                     validator verdicts, index rules contracted
FIXTURES:            11/11 PASS — 1 positive admitted; 10 negatives fail
                     closed for expected rule identities, including
                     negative-version-violation (unknown revisions
                     rejected per the interchange envelope discipline)
CERTIFICATION:       PASS
```

---

# Certification Preservation

```text
Register revision 5 is the current authoritative revision.

Revisions 1–4 remain supported:
    supported_revisions: [1, 2, 3, 4, 5]
    Persisted revision-1, revision-2, revision-3 and revision-4 records
    stay conformant.

The certified persistence posture (ECOS-F:2) and restart-validation
behaviour are preserved: no provider was modified, no envelope structure
was amended, and the interchange envelope revision discipline (WP-02
§6.1 V-3; ADR-0140 D-7 Y-5) continues to reject unknown revisions.

The FA-ASSERTION implementation surface remains the sole
field-level-implemented, generation: active class; all nine derived
cohort classes remain generation: deferred.

The full three-phase CA-1 restart battery (persist/verify/compare) was
not re-executed: it belongs to ECOS-F:2:5 scope and its standing
certification is preserved unchanged by this work unit. The
restart-behaviour test package passed within go test ./...
```

---

## End Of Certification Report
