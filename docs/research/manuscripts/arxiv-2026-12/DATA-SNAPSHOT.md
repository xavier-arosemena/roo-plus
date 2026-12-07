# Data snapshot manifest

This file freezes and identifies every artefact the paper's numbers depend on, so a
reader can verify the snapshot against the paper by following this file alone.

**Archived as:** Zenodo record [`10.5281/zenodo.24932883`](https://doi.org/10.5281/zenodo.24932883),
minted from the `paper-routing-benchmark-v1` release.

All paths are relative to the repository root. Digests are **SHA-256** of the file as
committed. Row counts are lines of the named JSONL file (one JSON object per line).

## Scope, and what is excluded

**Included:** per-call records (`results.jsonl`), the execution `plan.json` for every
batch, adjudication packets and verdicts, the sealed adjudication joins, the extractor-v4
re-derivation sidecars (`reclass-r0-extract-4.json`), the recount/report sidecars, the four
pre-registration documents, and the append-only protocol log
(`docs/research/modes-experiment-log.md`).

**Excluded as regenerable from `results.jsonl`:** every `prompts/` directory (the prompt
text and hashes are re-derivable from the plan and fixtures) and every `transcripts/`
directory (the full reply text is stored verbatim in each `results.jsonl` record's
`response` field, and the transcript digest in `transcript.sha256`). File counts below
therefore **exclude `prompts/` and `transcripts/`**. For the R0 batches the per-call
`usage/` cost sidecars _are_ counted (one `.json` per call); the E20 family stores its
usage sidecars inside `transcripts/` and so is unaffected by this rule.

**The fixture is burned.** The 45-entry menu and its expected key are published in this
repository and in the paper. This stimulus therefore **cannot serve as a blind test
again**: any future replication needs a newly generated fixture, because the model, the
menu and the key are all public.

## Summary

| Artefact                                         | Path                                    | Snapshot files | Records (`results.jsonl`) |
| ------------------------------------------------ | --------------------------------------- | -------------: | ------------------------: |
| E20 wording (complete batch)                     | `runs/e20-2026-11-17`                   |              7 |                       900 |
| E20 first attempt (aborted, preserved, excluded) | `runs/e20-2026-11-16`                   |              2 |                       781 |
| E20b position                                    | `runs/e20b-2026-11-16`                  |              7 |                       200 |
| E20c slot occupant                               | `runs/e20c-2026-11-17`                  |              7 |                       600 |
| E20 mid-run gate                                 | `runs/e20-gate-2026-11-16`              |              2 |                        90 |
| E20c mid-run gate                                | `runs/e20c-gate-2026-11-17`             |              2 |                        60 |
| Closing round (E13-R)                            | `runs/e13r-2026-11-12`                  |              2 |                       600 |
| R0 position                                      | `runs/r0-position-both-2026-11-20`      |            405 |                       400 |
| R0 drift                                         | `runs/r0-drift-product-2026-11-20`      |            104 |                       100 |
| R0 attribution                                   | `runs/r0-attribution-both-2026-11-20`   |            254 |                       251 |
| R0 wording                                       | `runs/r0-wording-both-2026-11-20`       |            341 |                       338 |
| R0 slug-lead                                     | `runs/r0-slug-lead-both-2026-11-20`     |            204 |                       200 |
| R0 naming                                        | `runs/r0-naming-both-2026-11-20`        |            304 |                       300 |
| R0 attribution (failed attempt, preserved)       | `runs/r0-attribution-failed-2026-11-23` |            404 |                       400 |
| Adjudication working files                       | `runs/adjudication-work`                |              9 |                         — |

---

## E20 family

### `runs/e20-2026-11-17` — the complete E20 wording batch (900 calls)

Source of the 246/400 and 356/400 counts (manuscript §3.2, Table S4).

| File                                                            | Rows | SHA-256                                                            |
| --------------------------------------------------------------- | ---: | ------------------------------------------------------------------ |
| `runs/e20-2026-11-17/results.jsonl`                             |  900 | `e646167d7fa7ad9e56c8c43a5ec2ee0297a1d37bd0af5823695b81c29e958287` |
| `runs/e20-2026-11-17/adjudication/packet.jsonl`                 |  246 | `3136814efd14fe0b9123e227de51ff4b024519c9052890d35b861af2f887e266` |
| `runs/e20-2026-11-17/adjudication/judgements-deepseek.jsonl`    |  246 | `00068f4ccfd0a10df5723a85dc5e1dd6e155ebd37ef71b532ea67a2577d349a1` |
| `runs/e20-2026-11-17/adjudication/judgements-deepseek-v2.jsonl` |  246 | `015db33cadab56b46de8704e037fee527754af89fd3cdfb109fc428bb5b0df92` |
| `runs/e20-2026-11-17/plan.json`                                 |    — | `2230f0d6f3fa8099a885c005c5b94fee57f9cb5a09ace5d7e4d663e86cdbbfb5` |
| `runs/e20-2026-11-17/adjudication-join.json`                    |    — | `6b1a7b33e6cd8c0b3a46f3de997e757f454322de4d09f1fd39104481866d0704` |

### `runs/e20-2026-11-16` — the first E20 attempt (aborted at 781 calls; excluded)

Manuscript §2.6 and S2 record this as a deviation; it is preserved untouched and is **not**
pooled with the complete batch.

| File                                | Rows | SHA-256                                                            |
| ----------------------------------- | ---: | ------------------------------------------------------------------ |
| `runs/e20-2026-11-16/results.jsonl` |  781 | `38054256e44afc763f59071e4039f7b9a17b90f8a64267dd24a80e81e0245b05` |
| `runs/e20-2026-11-16/plan.json`     |    — | `2230f0d6f3fa8099a885c005c5b94fee57f9cb5a09ace5d7e4d663e86cdbbfb5` |

### `runs/e20b-2026-11-16` — E20b position (200 calls)

Source of 15/100 and 45/100 (manuscript §3.4, Table S5).

| File                                                             | Rows | SHA-256                                                            |
| ---------------------------------------------------------------- | ---: | ------------------------------------------------------------------ |
| `runs/e20b-2026-11-16/results.jsonl`                             |  200 | `39f99f761a0388ecac9fd8add547360a4cedca423eb712ad810546edc6eec892` |
| `runs/e20b-2026-11-16/adjudication/packet.jsonl`                 |  132 | `a69607f45f4dc7771e2548ee83860cf393b732297669c6060490dce81efd3458` |
| `runs/e20b-2026-11-16/adjudication/judgements-deepseek.jsonl`    |  132 | `2cb2f045c92c75a20b1c4cd35dbec1c27e28ee5999d8455ca5c5db63df0eaab9` |
| `runs/e20b-2026-11-16/adjudication/judgements-deepseek-v2.jsonl` |  132 | `fe5f3e2165f5576bf82f958666df212844a70e06789ea766cca3f8f04af93879` |
| `runs/e20b-2026-11-16/plan.json`                                 |    — | `3ccd601a30747ec67b1234dbc36b42c3c21eba0d2ffaabdf0357a6153adb558e` |
| `runs/e20b-2026-11-16/adjudication-join.json`                    |    — | `b1440b2b0898f1ac8e3fdb3970c0ce630926a12fd44ac88a9db09f4264803ad9` |

### `runs/e20c-2026-11-17` — E20c slot occupant (600 calls)

Inconclusive per manuscript §3.5 and S10; included in full.

| File                                                             | Rows | SHA-256                                                            |
| ---------------------------------------------------------------- | ---: | ------------------------------------------------------------------ |
| `runs/e20c-2026-11-17/results.jsonl`                             |  600 | `a52d1bfd921214aef602da203ac83353f6f7849d64abbc8f55ff4086457bd427` |
| `runs/e20c-2026-11-17/adjudication/packet.jsonl`                 |  241 | `adcb08fabe9d871ba19bb07a447817139453f63237731a45ab94d83f86caba17` |
| `runs/e20c-2026-11-17/adjudication/judgements-deepseek.jsonl`    |  241 | `4c29ce533d4669b03e5b6e84c6900f55c4c420870fb8750797be1394e28fd0c7` |
| `runs/e20c-2026-11-17/adjudication/judgements-deepseek-v2.jsonl` |  241 | `c04c2e83470c2b7cd64f289264d5c94ac03fcebd1cb1b3de509908e350031359` |
| `runs/e20c-2026-11-17/plan.json`                                 |    — | `c492e2fdaa60c54abed72256ae0aede956a6843354100e107494399cb4cad6c1` |
| `runs/e20c-2026-11-17/adjudication-join.json`                    |    — | `c70fc2f5006c6fcb25ac0f368390ec1331251d1e619379c323149ea281afc7fe` |

### Gates

Mid-run gates (manuscript S3). Their declaration rates are 20-draw noise and are not
interpretable; they are included as provenance only.

| File                                      | Rows | SHA-256                                                            |
| ----------------------------------------- | ---: | ------------------------------------------------------------------ |
| `runs/e20-gate-2026-11-16/results.jsonl`  |   90 | `d649bc8e042e3dc819a68480eca0cfbe98c68d166f76c01e7fd848ec74e4b7b8` |
| `runs/e20-gate-2026-11-16/plan.json`      |    — | `2230f0d6f3fa8099a885c005c5b94fee57f9cb5a09ace5d7e4d663e86cdbbfb5` |
| `runs/e20c-gate-2026-11-17/results.jsonl` |   60 | `ea6c2ea3844d8d2eb60976d9e47b0234f31ed43e545e4c097a849d7d65f5aad7` |
| `runs/e20c-gate-2026-11-17/plan.json`     |    — | `c492e2fdaa60c54abed72256ae0aede956a6843354100e107494399cb4cad6c1` |

---

## Closing round

### `runs/e13r-2026-11-12` — E13-R, Stage 1 (600 calls)

Source of the 598/600 appropriate figure quoted in the Table 1 notes and §17.3 of the log.

| File                                 | Rows | SHA-256                                                            |
| ------------------------------------ | ---: | ------------------------------------------------------------------ |
| `runs/e13r-2026-11-12/results.jsonl` |  600 | `c54f2b977181785a66b9882cb9653b25616ee47bb084c68a7a4128e775f16c15` |
| `runs/e13r-2026-11-12/plan.json`     |    — | `62fd02842823897ea82556ace0e48224596cbe1f2c5ccedbafdb28dad2b167c9` |

---

## R0 batches

The six logical R0 batches of Table 1, plus the failed attribution attempt. Each carries a
`reclass-r0-extract-4.json` sidecar (extractor v4 re-derivation, §44). The `results.jsonl`
rows include one excluded exit-1 call in the position and wording batches; denominators
exclude it (the paper's rates use the balanced, usable counts).

### `runs/r0-position-both-2026-11-20` — R0-position (400 calls; source of Table 6)

| File                                                         | Rows | SHA-256                                                            |
| ------------------------------------------------------------ | ---: | ------------------------------------------------------------------ |
| `runs/r0-position-both-2026-11-20/results.jsonl`             |  400 | `18aa8dd3e0d9677e008a7b66d915e513297e27eb6de7527e26ae775c88b737ad` |
| `runs/r0-position-both-2026-11-20/plan.json`                 |    — | `9936fb2736c756f7cc018983cde174e32668b634c882a0f8978b93070775d26f` |
| `runs/r0-position-both-2026-11-20/reclass-r0-extract-4.json` |    — | `7622d6b202c62cd0988d0cc013f9a3f6fe7c825656a654c6efdce17ec85d88f7` |
| `runs/r0-position-both-2026-11-20/recount.json`              |    — | `6454d759249ba7d92834ea7a881dbab4848edb0855b90781e98bda79c72196ca` |
| `runs/r0-position-both-2026-11-20/report.json`               |    — | `c93bf26a7a07b70e9b045105ded180ba0cf15cc5dd572d69ae40904b583864e7` |

### `runs/r0-drift-product-2026-11-20` — R0-drift (100 calls; source of Table 8)

| File                                                         | Rows | SHA-256                                                            |
| ------------------------------------------------------------ | ---: | ------------------------------------------------------------------ |
| `runs/r0-drift-product-2026-11-20/results.jsonl`             |  100 | `92c1e01f128830ea8d01fc98642c52ddbca7dc3519fb0116534ba291deb8ce74` |
| `runs/r0-drift-product-2026-11-20/plan.json`                 |    — | `f0d874940a2a00662e1a0e764261380ef962ed6ad44bf7a8c5e88507e4364b2f` |
| `runs/r0-drift-product-2026-11-20/reclass-r0-extract-4.json` |    — | `df9d16fdf63d662a7f78624c83bacb6aa5d2203716d9cd146926fbc1a40ca8fd` |
| `runs/r0-drift-product-2026-11-20/report.json`               |    — | `8b938502560d0f673ef9835d6205e2f559dd7a69e66e004506c3834e611c084f` |

### `runs/r0-attribution-both-2026-11-20` — R0-attribution (251 calls; source of §3.6)

| File                                                            | Rows | SHA-256                                                            |
| --------------------------------------------------------------- | ---: | ------------------------------------------------------------------ |
| `runs/r0-attribution-both-2026-11-20/results.jsonl`             |  251 | `a032c0424f6efa7e516549ee65b16d5934b5ffc5684b89764001df648a9a91fe` |
| `runs/r0-attribution-both-2026-11-20/plan.json`                 |    — | `26e34fee5d7cdde597c31dba00d4858e823037f5af4ee1bd585737f13bd6fb7e` |
| `runs/r0-attribution-both-2026-11-20/reclass-r0-extract-4.json` |    — | `b26649f41cf0e6120ddfe3e4040d5ccb957138dae0692ef6e905d16669db73d6` |

### `runs/r0-wording-both-2026-11-20` — R0-wording (337 usable of 338 rows; source of Tables 4–5)

| File                                                        | Rows | SHA-256                                                            |
| ----------------------------------------------------------- | ---: | ------------------------------------------------------------------ |
| `runs/r0-wording-both-2026-11-20/results.jsonl`             |  338 | `9c6f97f617aad4450a4594fc0bd9d060bd1f5363308d064882724ac13f4aa130` |
| `runs/r0-wording-both-2026-11-20/plan.json`                 |    — | `387b254dd99a40b02f3c773780979cf830a9bb739bcb6e768c23cc43c2f1fc93` |
| `runs/r0-wording-both-2026-11-20/reclass-r0-extract-4.json` |    — | `00814fe4c182210cdbc6304b2ad38249dca2237395b8aeaef61475dc3df277d3` |

### `runs/r0-slug-lead-both-2026-11-20` — R0-slug-lead (200 calls; §3.6, F-14)

| File                                                          | Rows | SHA-256                                                            |
| ------------------------------------------------------------- | ---: | ------------------------------------------------------------------ |
| `runs/r0-slug-lead-both-2026-11-20/results.jsonl`             |  200 | `64ae6544da2d58fadde44647e271d93fb77e1c898c7de820f6e60a08f80d794b` |
| `runs/r0-slug-lead-both-2026-11-20/plan.json`                 |    — | `143219d98cc947ad801dfecb9c4243af189865b602e8cc4a6dc729cb9fb763c8` |
| `runs/r0-slug-lead-both-2026-11-20/reclass-r0-extract-4.json` |    — | `c6c1eea575edaa511424dc0e87185b82f65c155f713aca1e64321f57b305dc26` |
| `runs/r0-slug-lead-both-2026-11-20/report.json`               |    — | `119d9b9f9166dce3d7cb51b2d7e8d4db84fd9909bcee62b32b1d07c742c8b744` |

### `runs/r0-naming-both-2026-11-20` — R0-naming (300 calls; source of Table 7)

| File                                                       | Rows | SHA-256                                                            |
| ---------------------------------------------------------- | ---: | ------------------------------------------------------------------ |
| `runs/r0-naming-both-2026-11-20/results.jsonl`             |  300 | `57044263699e92b93da26cdc44b17a79e99dce169b1a54e191348e363bc25d19` |
| `runs/r0-naming-both-2026-11-20/plan.json`                 |    — | `63a57ebcf049e7fa3ef82bebb635df1bf75773998e7c70e4020bbd51631a03b2` |
| `runs/r0-naming-both-2026-11-20/reclass-r0-extract-4.json` |    — | `8e0d961c7124882d75718ffee670e6374eb434d32d19e146c0c82ee1f66a28ba` |
| `runs/r0-naming-both-2026-11-20/report.json`               |    — | `ed0261801e990430555bc5d49ede957441a8e9a0e9c885faa9ade814a3268f11` |

### `runs/r0-attribution-failed-2026-11-23` — failed attribution attempt (preserved)

Manuscript S2 records this as a quota failure at 176 completed of 400; not read as a result.

| File                                                              | Rows | SHA-256                                                            |
| ----------------------------------------------------------------- | ---: | ------------------------------------------------------------------ |
| `runs/r0-attribution-failed-2026-11-23/results.jsonl`             |  400 | `7284a72a1910311a31bb7ea74e16fd0687fff9cec811a479e5b0c32122353edc` |
| `runs/r0-attribution-failed-2026-11-23/plan.json`                 |    — | `26e34fee5d7cdde597c31dba00d4858e823037f5af4ee1bd585737f13bd6fb7e` |
| `runs/r0-attribution-failed-2026-11-23/reclass-r0-extract-4.json` |    — | `6114a34fc63c36d3e87399b479b633f0e6063debae57fcf696cb2d67e1cdfb11` |
| `runs/r0-attribution-failed-2026-11-23/report.json`               |    — | `d7bffb95543828950fb22023db31a950c4e582253db773c55ba17da924a0f99d` |

---

## Adjudication working files

### `runs/adjudication-work` (9 files)

The hand-adjudication working set: partial packets and the analyst/second-pass verdicts
that fed the E20 and E20b reconciliations (§26, §30).

| File                                                         | Rows | SHA-256                                                            |
| ------------------------------------------------------------ | ---: | ------------------------------------------------------------------ |
| `runs/adjudication-work/e20-p1-01.jsonl`                     |   30 | `759a01e1dd874b945096b663de53e0449055ff817e5ba7f2016691888fe3c97e` |
| `runs/adjudication-work/e20-p1-02.jsonl`                     |   28 | `89b35028cd10229c835d0f440c5d85255d695047669fce5ac4682d3e4933312c` |
| `runs/adjudication-work/judgements-e20-pass1.jsonl`          |  246 | `e1897f3b101f639566fe99efd75fce73f2c16eb9f2bc0a96cd3a92fc3e675561` |
| `runs/adjudication-work/judgements-e20-pass2-partial.jsonl`  |   33 | `70991effee94d35a02ace49512ab804a833c79a1535d043d49f68520ca218bf0` |
| `runs/adjudication-work/judgements-e20b-pass1.jsonl`         |  132 | `4a25efec21532eeb59fed6e2ae1b59ff66c850775aa2338b7018c43df7dde141` |
| `runs/adjudication-work/judgements-e20b-pass2-partial.jsonl` |   17 | `c3d3c6484336bc4504f36825e6d71074afcdb3ced5c547180a5ea58978c69f53` |

Non-JSONL in this directory: `2026-11-18-second-reading-report.md`,
`second-reading-disagreements.tsv` (the disagreement table behind §26).

---

## Pre-registration documents and protocol log

| File                                                                       | Lines | SHA-256                                                            |
| -------------------------------------------------------------------------- | ----: | ------------------------------------------------------------------ |
| `docs/reviews/2026-11-12-routing-closing-round-preregistration.md` (E13-R) |   286 | `1b3979343a9e8ba66ffb2ddba733d106f8ad154ef2652ca148437173f334bc16` |
| `docs/reviews/2026-11-13-e20-preregistration.md` (E20)                     |   200 | `a2f8fe90e749ef3d913e21c7220266b65c7b8b3b37511642c2f1ccca6e9e30d9` |
| `docs/reviews/2026-11-17-e20c-preregistration.md` (E20c)                   |   118 | `ea566164e2eb274f3f51afc69ddf2c730bd624f469733907fded18495e72b210` |
| `docs/reviews/2026-11-20-r0-picker-format-preregistration.md` (R0)         |    91 | `5c68433dbe8ad83805685837be28573a766c49664e474539d76274cebc06cf99` |
| `docs/research/modes-experiment-log.md` (§23–§44)                          |  1548 | `5403f303f238de0c8cfa237eb3126a58ad0bd2bbc5ed0a141066c9462ba0e996` |

## Fixtures and answer keys (the burned fixture)

The menu and its expected key, published in full — which is why the fixture is burned.

| File                                                               | SHA-256                                                            |
| ------------------------------------------------------------------ | ------------------------------------------------------------------ |
| `test-fixtures/frames/axis-stance.roomodes` (45-entry base menu)   | `30315cd252c6bec9789afdddf139ebff29765b775557d6c51d72fbae3706edc6` |
| `test-fixtures/frames/e20/answer-key.json`                         | `29082c501e1f10e099143782b40c0a0c98f1166916beef19d7a9339fa1fb1058` |
| `test-fixtures/frames/e20/_label-map.json`                         | `615a0c603c24b041fe3380327bfbbad847e42730e9855f3a01e0213c46dacec3` |
| `test-fixtures/frames/e20/A.roomodes`                              | `25ef8fe47862b75c12b5cda5d8e0a667dcc5ca82c7a7f967f40ba34f250b181c` |
| `test-fixtures/frames/e20/B.roomodes` (identical to the base menu) | `30315cd252c6bec9789afdddf139ebff29765b775557d6c51d72fbae3706edc6` |
| `test-fixtures/frames/e20/C.roomodes`                              | `2a4cdb68041c9c45aad116440196f87db28e691c2c134fbc1a9c36cb84203094` |

---

## Reproducibility check (Deliverable 5)

Three published numbers were re-derived from the raw records, not transcribed from the
manuscript. **All three match the manuscript; no reported value changed.**

### 1 and 2 — E20 arm B = 246/400 and arm C = 356/400

Command (from the repository root):

```sh
node scripts/build-adjudication-packet.mjs \
  --apply runs/e20-2026-11-17/adjudication/judgements-deepseek-v2.jsonl \
  --join  runs/e20-2026-11-17/adjudication-join.json \
  --key   test-fixtures/frames/e20/answer-key.json \
  --run-dir runs/e20-2026-11-17
```

Output (excerpt), with the sealed label map `ARM-2=A, ARM-1=B, ARM-3=C`:

```
combined outcome per arm
arm        declared key  asked  wrong commit  appropriate
ARM-1      246           154    0             400     <- arm B: 246/400 = 61.5%
ARM-3      356           44     0             400     <- arm C: 356/400 = 89.0%
```

Matches manuscript §3.2 and Table S4 (B 246, C 356).

### 3 — R0-wording, shipping layout, line C = 84/84 = 1.000, zero asks

Re-derives each stored reply with the extractor-v4 classifier over the transcripts (reads
raw records, writes nothing). Command (from the repository root):

```sh
node --input-type=module -e '
import fs from "node:fs"; import path from "node:path";
import { classifyProductReply } from "./scripts/lib/r0-extract.mjs";
import { parseRoomodes } from "./scripts/lib/roomodes-lite.mjs";
const { entries } = parseRoomodes(fs.readFileSync("test-fixtures/frames/axis-stance.roomodes","utf8"));
const slugs = new Set(entries.map(e=>e.slug));
const dir = "runs/r0-wording-both-2026-11-20";
const rows = fs.readFileSync(path.join(dir,"results.jsonl"),"utf8").trim().split("\n").filter(Boolean).map(l=>JSON.parse(l));
const byKey = new Map();
for (const row of rows) {
  const tp = path.join(dir,"transcripts",`${row.runId}.txt`);
  if (row.failed || (row.exitCode ?? 0) !== 0 || !fs.existsSync(tp)) continue;
  const d = classifyProductReply(fs.readFileSync(tp,"utf8"), slugs, entries);
  const b = byKey.get(row.key) ?? { n:0, decl:0, asks:0, unresolved:0 };
  b.n++; if (d.verdict==="DECLARATION") b.decl++; else if (d.verdict==="ASK") b.asks++; else b.unresolved++;
  byKey.set(row.key, b);
}
for (const [k,b] of [...byKey.entries()].sort()) console.log(`${k}\tn=${b.n}\tdeclared=${b.decl}\trate=${(b.decl/b.n).toFixed(3)}\task=${b.asks}\tunresolved=${b.unresolved}`);
'
```

Output:

```
fixture:B   n=85  declared=56  rate=0.659  ask=27  unresolved=2
fixture:C   n=84  declared=73  rate=0.869  ask=9   unresolved=2
product:B   n=84  declared=56  rate=0.667  ask=25  unresolved=3
product:C   n=84  declared=84  rate=1.000  ask=0   unresolved=0
```

`product:C = 84/84 = 1.000` with **zero asks** matches manuscript Table 4 and §3.3.

**Conclusion: three numbers reproduced, commands recorded, no discrepancy.**
