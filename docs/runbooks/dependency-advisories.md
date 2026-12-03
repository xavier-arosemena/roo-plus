# Runbook: dependency advisories and the `pnpm audit` gate

Scope: the `audit-dependencies` job in
[`code-qa.yml`](../../.github/workflows/code-qa.yml:1), which runs a single command:

```bash
pnpm audit --audit-level=high
```

Exit 1 on **any** high or critical advisory, in any workspace or lockfile path. Moderate and low
advisories are reported but do not fail the job. This file records what has been fixed, what is
deliberately still open, the override mechanics that repeatedly defeat a naive fix, and the rule for
advisories that have no patched release.

## State on 2026-11-03

| Snapshot         | Total | Critical | High  | Moderate | Low | Gate                      |
| ---------------- | ----- | -------- | ----- | -------- | --- | ------------------------- |
| Before this pass | 63    | 5        | 15    | 33       | 10  | exit 1                    |
| After this pass  | 33    | **0**    | **1** | 26       | 6   | exit 1 (one high remains) |

## State on 2026-12-02 — zod migration landed

| Snapshot              | Total | Critical | High  | Moderate | Low | Gate       |
| --------------------- | ----- | -------- | ----- | -------- | --- | ---------- |
| After the zod v4 pass | 8     | **0**    | **0** | 6        | 2   | **exit 0** |

`pnpm audit --audit-level=high` now exits 0. The zod HIGH is closed by migrating
to zod 4 (dated entry below). Two further advisories that the moving advisory
database surfaced once the zod gate turned green (`ws`, `cross-spawn`) were
patched in the same change. Residual moderate/low findings are dev-only tooling
paths and do not gate the job.

## What was fixed

Direct dependency bumps (declared in the workspace `package.json`):

| Package                     | From      | To        | Advisory                                        | Where                         |
| --------------------------- | --------- | --------- | ----------------------------------------------- | ----------------------------- |
| `simple-git`                | `^3.27.0` | `^4.0.1`  | CRITICAL + HIGH (`>=3.15.0 <4.0.1`, `<=3.36.0`) | `src`                         |
| `@modelcontextprotocol/sdk` | `1.29.0`  | `1.32.0`  | HIGH x4 (`<1.32.0`)                             | `src`                         |
| `shell-quote`               | `^1.8.2`  | `^1.11.0` | CRITICAL (`>=1.8.4 <1.11.0`)                    | `src`, `webview-ui`           |
| `undici`                    | `^6.28.0` | `^6.29.1` | HIGH x3 (`<6.29.1`)                             | `src`                         |
| `dompurify`                 | `^3.4.13` | `^3.4.17` | CRITICAL + HIGH (`<=3.4.16`)                    | `webview-ui`                  |
| `vite`                      | `8.1.0`   | `8.1.6`   | HIGH (`>=8.0.0 <=8.1.5`)                        | `webview-ui` + override       |
| `zod`                       | `3.25.76` | `^4.6.6`  | CVE-2023-54404 / GHSA-mrhx-c7xc-m3w5 (`<4.6.6`) | all five manifests + override |
| `ws`                        | `8.21.x`  | `^8.23.0` | HIGH GHSA-37g9-w4hg-h9qr (`<8.23.0`)            | override (`ink`, `openai`)    |
| `cross-spawn`               | `7.0.6`   | `^7.1.0`  | CRITICAL GHSA-ghv9-86vm-4v8m (`<7.1.0`)         | override (`changesets`)       |

`@lmstudio/sdk` was **removed** (it depends on zod 3 and has no zod-4 release);
LM Studio model discovery now uses the REST API — see the dated zod entry below.

Transitive pins ([`pnpm-workspace.yaml`](../../pnpm-workspace.yaml:1) `overrides`):

| Package            | Pinned to                                       | Advisory            | Why an override                                          |
| ------------------ | ----------------------------------------------- | ------------------- | -------------------------------------------------------- |
| `proxy-addr`       | `^2.0.8`                                        | CRITICAL (`<2.0.8`) | express resolves its own range under the MCP SDK         |
| `body-parser`      | `^2.4.0` (global **and** `express>body-parser`) | HIGH (`<2.4.0`)     | see the precedence trap below                            |
| `source-map-js`    | `^1.2.2`                                        | HIGH (`<1.2.2`)     | transitive via `@vitest/coverage-v8>magicast` and `vite` |
| `follow-redirects` | `^1.16.2`                                       | HIGH (`<=1.16.1`)   | transitive via `ovsx`                                    |
| `shell-quote`      | `^1.11.0`                                       | CRITICAL            | see the precedence trap below                            |
| `undici`           | `^6.29.1`                                       | HIGH x3             | see the range trap below                                 |

One code change was required: `simple-git` 4 **removed the callable default export**, so
[`ShadowCheckpointService.ts`](../../src/services/checkpoints/ShadowCheckpointService.ts:7) now
imports the named factory (`import { simpleGit } from "simple-git"`). Its spec already used the
named form, so the tests were unchanged and 39/39 pass.

## Three override traps that make a "fix" look applied when it is not

These cost real time; read them before touching `overrides`.

1. **A global override beats a `package.json` bump.** `shell-quote` was bumped to `^1.11.0` in both
   workspaces and `pnpm audit` still reported the critical at 1.9.0, because
   `overrides.shell-quote: "^1.9.0"` pinned the resolved version. The workspace range and the
   override must move together.
2. **A path-specific override beats the global one.** `overrides.body-parser: "^2.4.0"` had no
   effect while `overrides["express>body-parser"]: "^2.3.0"` existed. Both must name the patched
   minor.
3. **An open-ended range resolves to the next major.** `undici: ">=6.29.1"` installed **8.12.3**,
   silently crossing a major on a package whose `fetch`/`Agent` surface this extension uses.
   Use the caret (`^6.29.1`) to stay on the line the code targets.

Always confirm the **resolved** version, not the declared one:

```bash
grep -nE "^  (shell-quote|undici|body-parser|simple-git|zod)@" pnpm-lock.yaml
```

## Migrated: `zod` 4 (2026-12-02) — CVE-2023-54404 closed

The HIGH (`zod <4.6.6`, patched `>=4.6.6`) was a **major** migration from the
previously pinned `3.25.76`, not a bump. All five manifests (`src`,
`packages/types`, `packages/core`, `packages/build`, `webview-ui`) and the
`pnpm-workspace.yaml` override now declare `^4.6.6`; exactly one version
resolves (**4.6.7**, confirmed with `pnpm why zod`). There is still no
`auditConfig` / `ignoreCves` entry and no lowered `--audit-level`.

Revision history worth keeping: a scoped `"@roo-code/build>zod"` override was
tried and reverted earlier because it only moved the finding to the next
workspace. The fix was the coordinated migration below.

Breaking changes handled explicitly:

- `z.record(value)` → `z.record(z.string(), value)` (the key schema is required).
- `.merge()` → `.extend(shape)`.
- `z.nativeEnum()` → `z.enum()`.
- `ZodError.errors` → `.issues`; `z.ZodTypeDef` is gone → `ZodType<Output, Input>`.
- Enum-keyed `z.record` is exhaustive in v4 → `ToolUsage` uses `z.partialRecord`
  so a lazily populated running total still parses and stays `Partial<Record<…>>`.
- v4's discriminated union requires a non-optional discriminator → profile
  export/save keep the lenient schema for provider-less profiles (fresh default,
  downgraded legacy `roo`) instead of failing.
- `schemas/roomodes.json` is generated with native `z.toJSONSchema()` (draft-07);
  the unmaintained `zod-to-json-schema` dependency was dropped. The regenerated
  schema is semantically identical (only `additionalItems: false` is added to
  the already-bounded two-tuple).

Deprecated-but-retained and deliberately unchanged (verified): `.strict()`,
`.passthrough()`, `z.preprocess`, `z.string().url("msg")`, and
`ZodError.format()` (legacy shape).

Known, accepted deltas: zod 4's default validation messages differ (e.g.
`Required` → `Invalid input: expected string, received undefined`); the one spec
that pinned the old wording was updated. zod 4 aborts early on over-length
**arrays**, so the array-cap characterization test no longer pins a per-element
issue count, while records still emit one issue per element; both pre-parse gates
(`assertRoomodesBounded`, `assertMcpSettingsBounded`) are retained as defence in
depth.

`@lmstudio/sdk` (zod 3 only, no zod-4 release) was **removed**. LM Studio model
discovery now uses `GET /api/v0/models` (falling back to `/v1/models`) over
axios, keyed by the API `id`; `forceFullModelDetailsLoad` refreshes metadata
rather than driving a websocket load.

**`openai`:** 5.23.2 declared `zod ^3.23.8` as an optional peer. It is now
`openai@6.49.0`, whose peer is `^3.25 || ^4.0`. 6.49.0 (not 7.x) is deliberate:
openai 7 requires Node `>=22`, but `engines.vscode` is `^1.100.0` and VS Code
1.100's extension host is Node 20 (Node 22 lands in 1.101). 6.49.0 satisfies the
zod peer without raising the Node floor. If the project later requires VS Code
`>=1.101`, openai 7.x can be adopted.

**LM Studio model keys:** discovery keys by the API `id`, not the removed SDK's
filesystem `path`/`modelKey`. `LmStudioHandler.getModel()` resolves a persisted
`lmStudioModelId` case-insensitively and logs a warning (instead of silently
degrading to default model info) when it still cannot match, so a stale
path-based selection is observable in the log.

**`knip`:** `knip@5.60.2` depends on `zod ^3.22.4` and calls
`z.function().args(...)`, removed in v4, so it crashed under the repo-wide
override. It is now `knip@6.50.0` (which has no zod dependency) with the minimal
config migration: the obsolete `rules.classMembers` key removed, `vscode` added
to the webview `ignoreDependencies` (host-provided module), `attrib`/`robocopy`
to `ignoreBinaries` (OS utilities), and the pre-existing `vitest/globals`
`ignoreUnresolved` moved to the root where knip 6 evaluates tsconfig `types`.
`pnpm knip` now exits 0; only warn-level `exports`/`types` findings remain.

## Advisories with no patched release — the decision rule

The rule, stated once so it does not get re-litigated per advisory:

1. **If a patched version exists in the declared major → take it** (bump or override).
2. **If the patch is only in a new major → decide explicitly**, in a change that carries the code
   migration and its tests (simple-git 4 is the model: one-line import change + 39 tests).
3. **If no patched version exists at all → do not block indefinitely, and do not silently ignore.**
   Record it here with: package, advisory URL, why no patch exists, and the chosen disposition —
   remove/replace the depending tool, or carry a dated exception with an owner and a re-check date.
4. **Never** add a blanket suppression, downgrade the severity gate, or drop a dependency from the
   audit without a runbook entry.

### `braces` — current status: not flagged

`braces@3.0.3` is installed, and **`pnpm audit` does not report it today** (verified: zero matches
for `braces` in `pnpm audit --json`). Earlier notes in this repo claimed "`braces` has no patched
version"; that claim is not reproducible against the current advisory database and is therefore
**not** recorded as an open exception. If it reappears, apply rule 3 above.

Residual moderate/low findings (26 moderate, 6 low at the time of writing) are dominated by
dev-only tooling paths such as `apps/cli>@inkjs/ui>deepmerge`; they do not gate the job. Re-run the
command below before concluding anything about them — the advisory database moves daily.

## Re-verifying

```bash
pnpm install --frozen-lockfile          # lockfile must be consistent with the manifests
pnpm audit --audit-level=high; echo "gate exit: $?"   # the CI gate; 0 = green
pnpm audit --json | jq -r '.advisories | to_entries[] | select(.value.severity=="high" or .value.severity=="critical") | "\(.value.severity)\t\(.value.module_name)\t\(.value.patched_versions)"'
grep -nE "^  [a-z-]+@" pnpm-lock.yaml   # confirm RESOLVED versions
```

Behavioural checks for the majors taken here (all green on 2026-11-03):

```bash
pnpm check-types                          # 9/9
pnpm --filter roo-plus bundle             # esbuild with simple-git 4 / undici 6.29.1
pnpm --filter @roo-code/vscode-webview build   # vite 8.1.6 + dompurify 3.4.17
cd src && npx vitest run services/checkpoints  # 39/39 (simple-git 4 import change)
```
