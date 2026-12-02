# F14-DS-D5 — CLI Demonstration Scripts

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

## Deliverable form

The Mode B demonstration corpus is the executable driver script:

- **Script:** `lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-scenarios.sh`
- **Transcript:** `…/ECOS-F-14-DS-scenarios.log` (97 commands; every command logged with `[exit N]`)

## Script properties

1. **One fresh estate per scenario** (`/tmp/ws14ds/ls1` … `/tmp/ws14ds/ls7`), each with its own
   `.lattice/config.yaml` declaring `provider: filesystem`. Fresh estates are required: admission
   refuses duplicate identities (ET-1, fail-closed), so the corpus is re-runnable end-to-end by design.
2. **Every command logged with exit status.** 94 commands exit 0; the 3 non-zero exits are the intended
   honest refusals (LS-2 post-retirement discovery fail-closed; LS-5 UPS-9; LS-6 IR-1), each preceded in
   the log by a `--- NOTE: … ---` banner declaring the expected outcome before it happens.
3. **No production behaviour invoked beyond the certified CLI surface.** The single non-lattice command
   is the understanding realisation demonstrator (`go run ./cmd/understanding …`), which persists through
   the certified admission pipeline only.
4. **Gaps demonstrated, never masked.** SP-7 digest invariance, SP-5 content withholding, UPS-9 and IR-1
   refusals are executed deliberately with explanatory notes.

## Re-running the corpus

```console
$ cd <lattice repo>
$ go build -o /tmp/ws14ds/lattice ./cmd/lattice
$ sh tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-scenarios.sh
```

The driver rewrites its transcript deterministically except for timestamp-derived discovery request
identities (the CLI defaults those when `-id` is not supplied; all corpus discoveries supply explicit
`-id` values, so the digest evidence is stable).

## Per-scenario command inventory (Mode B)

| Scenario | Commands | Key evidence lines in transcript |
|---|---|---|
| LS-1 | 19 | digests `9d8dd600…` ×2 (invariant); FA-PERSPECTIVE content-free denial; engram verify PASS |
| LS-2 | 15 | SUPERSEDED successor; RETIRED/TOMBSTONE enumerate rows; lookup 4→3; fail-closed chain error |
| LS-3 | 11 | digests `e929d81a…` ×2; three cross-contradicted assertions deliver |
| LS-4 | 9 | Canonical Confidence 0.55/0.80 in documents; two coexisting memories |
| LS-5 | 10 | V1→V2→V3 chain (`-2`, `-2-2`); UPS-9 refusal; engram inspect VISIBILITY-DENIED |
| LS-6 | 14 | IR-1 Signal refusal; UNDERSTANDING: PASS; engram verify PASS; capabilities census |
| LS-7 | 19 | four definitions discovered before/after perspectives (digest `4c12e5f7…` ×2) |

Total: 97 commands.
