# XM8-D5 — Proposed Manifest Diff (LISTED, NOT APPLIED)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01 (§6 XM8-D5).
**This document is a proposal only. The manifest has NOT been modified. Execution requires a separate Authority act (XM8-D7).**

Diff against `tests/fixtures/mvp/lockdown_manifest.json` (current digest `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`, 397 members):

## Part 1 — Digest re-pins (18 existing members; values updated in place)

| Path | From (frozen) | To (recomputed 2026-12-15) |
|---|---|---|
| `chorais/runtime/runtime_loop.py` | `c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9` | `0b4dacd9c5dfb838912c0a93983b388ef34ebaf863510b0147970870ada10ea7` |
| `chord/ir/builder.py` | `0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25` | `ec025cb090c2f321860916997fa0a7f310c9b85dd607de1c3c2ef8bb4cbf4927` |
| `chord/parser/ast.py` | `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768` | `33b2fe43a95f4a262eedbd02e3eb70ee15310566539da2252b822e95993e224b` |
| `chord/parser/generated/ChordParser.py` | `6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825` | `dbaaa60f3ec61bcce4f8f73f903dd7206a78b15d084cbf8300e8adfb82513419` |
| `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `b87107dc707aa2b0e8fe41984bbeed68de10c391692cf153294c47d87484a417` | `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f` |
| `tests/golden/errors/ir_error.chord` | `15f1e03b6f347a0bfbbd259a7bbca3bca9a9e467ce6a4aab96cde117e6b3605e` | `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba` |
| `tests/golden/errors/ir_error.json` | `62ba34b33ebeaf5e667ea26abf95b23331fef491c6cc0bfb559bc65b2b4c4314` | `d87032f0e0d00c697cdb6ef720370601306e31fd8b7b6e1e46d2ddc7b776fd42` |
| `tests/golden/errors/validation_error.chord` | `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127` | `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333` |
| `tests/golden/errors/validation_error.json` | `7b38ca108c0e1632957f62d32d509f47a077e8aa0ff8b565a339ef0f3f342735` | `1fb006164381ff98ae7da26799f8571296e6c710d9d128ce846bec6c9c6e9386` |
| `chorais/runtime/stage_executor.py` | `ad3d9aeef5a9f83db484e280c57218d86ebd7c368ffad58351ffee6020b84174` | `86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594` |
| `chorais/runtime/runtime_classes.py` | `9891005acdb9c1215ee901cdefec62806e0fb52997c4e88227a1ca292c1643bc` | `050f1b1c64d2ca554fff16e9272fa0f45b94a5be18c47e89a6d8398d559042f6` |
| `chord/bootstrap/run_chord.py` | `a0c856178f281ccc5848a18196b6bb5cd0856e1293d22cd8ffe2cda200728178` | `6ebbb09fa7ebf7c7d7dfeb377cd89449bc637d29cdb184f2dd06b0e46321a916` |
| `chorais/runtime/context_builder.py` | `90fc99742f0dae84780223784bfda66389a97ee3e953095be7503bb4b4b845c9` | `ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068` |
| `chorais/scena/ast.py` | `e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331` | `3363393ab7cf421f7e437513acaabb4132d0dfd94bf093348d99b3e4a46f104b` |
| `chord/bootstrap/chord_to_scena.py` | `1e7863b68d3142766ea564ef0dfef31ea923ed3054599de43f5db646b528c502` | `fc3ec6161f01315416185788814946f84bb7c95598e781dc6568578f3176e9e1` |
| `chord/cli.py` | `f55215eca71061011a301e91303ac1bfccb92d0178ac3fb4e0c95e5b05152725` | `383526505816a49b9761782763117faf7f8432a0da95c9e8148dd3ecec63af39` |
| `chord/ir/types.py` | `e6180c0795c114514aac71e015e77dd352bc76c0352dba35f7bb1479094bb107` | `1bf012689caee1b6d512c99f016376f7469e3fbc376faed38e6d5569163c81a9` |
| `chord/parser/generated/ChordVisitor.py` | `87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf2f9042ecfe7` | `d75fff33c7a6294f0f9a8e63da1e38f3fcbe63bcf3da5f3e127d721d9174d7dc` |

## Part 2 — Membership addition (1 entry; separately justified per XM8-D4)

| Path | Digest |
|---|---|
| `tests/golden/errors/scena_validation_error.chord` | `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127` |

## Part 3 — Explicitly NOT in the diff

- No removals.
- No modifications to `status`, `version`, `rebaseline` or `locked_surfaces` top-level keys beyond what the
  re-freeze act itself prescribes (the `rebaseline` provenance block may be extended per the act's checklist —
  see XM8-D6 §4).
- `chord/parser/generated/ChordLexer.py` (digest-identical, not re-pinned).
- All unpinned surfaces (H4 CLI modules, snapshot fixture, test modules, docs, fixture corpora).

Post-diff expected state: **398 members**; lockdown expected **0 failed / 3 passed / 400 subtests** (397 + 1 new
member; subtest count to be confirmed at execution — recorded expectation, not a claim).
