# ECOS-F:5:V-01 D-3 — Governance Boundary Report

Work unit ECOS-F:5:V-01. Deliverable D-3: adversarial challenge to
Schema ≠ Governance and Engines Propose, Governance Decides (VV-3;
AC-5). Status: Submitted for Authority Acceptance Determination
(no self-acceptance).

## 1. Adversarial method

Rather than re-citing the 5:5 structural evidence, this review attacked
the boundaries from the direction a violation would have to come from:

1. **Grant/decide leakage** — full-text search of `internal/behaviour/`
   and `internal/semantic/` (non-test) for grant/decide semantics. Every
   occurrence found is an explicit *prohibition* statement (e.g.
   `visibility.go:28` "Visibility is never granted: the runtime
   evaluates and proposes only"; `visibility.go:110` "never resolves to
   an access grant"; governance-determination phrasing throughout the
   proposal outcomes). No grant path exists.
2. **State-mutation leakage** — search for persistence or write
   activity from the evaluation layers: zero matches for
   Persist/store/sql usage in `internal/behaviour/` and
   `internal/semantic/`. The evaluation layers are pure: they consume
   documents and emit outcomes; they cannot enact anything.
3. **Layer-1 migration** — `internal/contract/gen` and `internal/store`:
   0 Go files modified during the validation window (and none during
   ECOS-F:5:5). Layer-1 admission policy untouched.
4. **Register authority** — fresh `registergen -verify` empty diff;
   fresh `certify` DRIFT PASS: no information outside the Register.

## 2. Structural posture re-confirmed

- Governance-partition flags on behaviour outcomes mark proposals for
  governance determination (Engines Propose); no code path grants an
  outcome (Governance Decides).
- Schema ≠ Governance holds: the schema layer defines structure; the
  behaviour layer proposes; neither grants governance.
- G-7 and ADR-0140 postures unchanged (no files in layer-1 surfaces
  modified; evaluation strictly downstream of admission).

## 3. Determination

Both doctrines **survive adversarial challenge**: no grant path, no
write path, no layer-1 migration, no register drift. Authority
boundaries — PRESERVED.
