# Tranche DECOR — ECOS-F:18 (staging mirror)

> Staging mirror of the authoritative tranche DECOR of record:
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-18-Trust-Service-Registry/DECOR.md`
> Predecessor DECOR preserved losslessly at
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/tranche-decor-ECOS-F-17-closed.md`

- **Tranche:** ECOS-F:18 — Trust, Secure Service Exposure & Distributed Registry Foundations
- **Anchor:** DECOR-ECOS.F-18
- **Rulings of record:** R-18-1..R-18-10 (see DECOR.md of record for full text and sources)

## Rulings (summary)

- **R-18-1 — Security-first sequencing:** no P5-R service exposure before the minimum secure-service contract (MSS-01..10) is specified and separately Authority-accepted; WS-I consumes accepted WS-S contracts, never invents security/transport.
- **R-18-2 — No test-mode authority bypass:** fail-closed testing doctrine; no hard-coded credentials, no authorisation-disabling env var, no silent authenticated→anonymous fallback, no production-activatable test facilities.
- **R-18-3 — ADR-faithful Distributed Registry:** ADR-0151..0159 authoritative; no simplified node-discovery registry; unresolved ADR choices identified and dispositioned before implementation.
- **R-18-4 — Identity = Declared. Attribution = Recorded. Authority = Governance Evaluated:** authentication never independently grants authority; Layer-A admission preserved; WS-B-3 contracts remain authoritative.
- **R-18-5 — Storage separation:** Identity Store / Authority Store / Knowledge Store logically separate; credentials never in knowledge records or Engrams; PB-2 in force.
- **R-18-6 — No implicit impersonation:** first-class service accounts; service-owned keys cannot impersonate users; delegation separately validated; effective authority = intersection of user/service/delegation/token-scope/resource-policy.
- **R-18-7 — P5-D/P5-R boundary preserved:** P5-D accepted design is the realisation path; P5-R gated on the MSS contract; seven P5-D forward gates remain binding.
- **R-18-8 — Design-only release; independent phase gates:** F18-0 only; F18-1..F18-5 each require separate Authority release; GREEN ≠ implementation authorisation.
- **R-18-9 — Mandatory carry-forward:** every inherited concern mapped in F18-D7 with source/status/destination/dependency/acceptance evidence; no silent retirement or activation; ownership never invented.
- **R-18-10 — ECOS-G/H/I/J and RC boundaries preserved:** F:18 establishes the interoperable registry foundation; ECOS-G demonstrates cross-application use; "WS-I establishes the first proven integration model. Chorais validates. RC standardises."

## Constraints (carried)

- Thirteen standing pauses UNLIFTED; PATH-01 pause-gating binds; pause #9
  protects `docs/adr/`, `docs/design/`, `docs/architecture/`.
- Protected surfaces and pins unchanged; frozen-kernel config screening
  (`internal/platform/config.go`) refuses secret/identity/bypass-shaped
  configuration keys — no bypass-shaped keys may be introduced.
- `lrv` remains a Protected Programme Asset (RP-1..RP-5, LC-1..LC-9,
  AT-1..AT-5); behavioural change only by explicit Authority act.
- ECOS-G/H/I/J and RC boundaries per OPENING-01 §6 exclusions.
- Local commits only; no remote push; exact per-path staging; pre-existing
  scratch preserved.

## Opportunities (design-only, F18-0)

- Trust Fabric architecture can be designed against the existing rich
  in-repo security surface (authsecrets PS-3/PS-4, operator
  ParticipationDecision/AuthorityDecision, identity/declared.go,
  authoritytrust Layer-A gate) rather than from a blank slate.
- P5-D accepted design (SCD-D1..D10) already defines the wire contract,
  trust seams TS-1..4 and the seven forward gates — the MSS contract and
  P5-R design extend this rather than replace it.
- The 9 registry family contracts (`contracts/families/`) and registry
  seam provide the Go-side foundation for ADR-faithful WS-I design.

## Risks (opening register)

- WS_D_LLM_* test env defaults to a hardcoded LAN IP (Ollama) — a test
  isolation risk flagged for CLI-SEC-D2; design must fail closed.
- Subprocess-based tests (sdk/sdk_test.go builds cmd binaries;
  platform_test shells git) complicate future identity provisioning —
  addressed in CLI-SEC-D4/D5 (design only).
- No Version constant exists in the Lattice SDK — MSS-09 compatibility
  design must specify version negotiation from scratch (design only).
- Do NOT treat any of the above as authorising implementation: these are
  design-input risks only.
