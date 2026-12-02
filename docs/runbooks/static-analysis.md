# Static analysis: knip, and what a red run actually means

`pnpm knip` runs in the `static-analysis` job of [`.github/workflows/code-qa.yml`](../../.github/workflows/code-qa.yml:148), on every pull request and on every push to `master`. This runbook explains what the tool is allowed to fail on, how to fix a finding without hiding it, and how a knip failure differs from the pre-release publish failing.

## 1. Severity model

knip's exit code is driven by **severity**, not by how many findings it prints. The rules live in [`knip.json`](../../knip.json:63):

| Issue type                                 | Severity                    | Fails `static-analysis`? |
| ------------------------------------------ | --------------------------- | ------------------------ |
| `files` (unused files)                     | error (default, not listed) | **yes**                  |
| `dependencies` (unused/unlisted deps)      | error (default, not listed) | **yes**                  |
| `exports`, `nsExports`, `types`, `nsTypes` | `warn`                      | no                       |
| `enumMembers`, `duplicates`                | `warn`                      | no                       |
| `classMembers`                             | off                         | no                       |

Consequence: a run can print 80+ warnings and still be green. Do not "fix" a warning by adding an ignore entry — and do not assume a long list of warnings is why the job is red. Read the failing section first (`Unused files` / `Unlisted dependencies`), or reproduce the split locally:

```sh
npx knip --include files              # the only warn-free way to see what can fail
npx knip --include exports,types,enumMembers,duplicates   # exits 0 even with findings
```

**The dependency trap.** `dependencies` is error-severity, so deleting the last consumer of a package flips that package to "unused dependency" and turns the gate red. Two live examples are deliberately retained for this reason:

- `createClient` in [`apps/cli/src/lib/sdk/client.ts`](../../apps/cli/src/lib/sdk/client.ts:19) is the only consumer of `@trpc/client` and `superjson`, both bundled by `apps/cli/scripts/build.sh`.
- `OpenAICompatibleHandler` in [`src/api/providers/openai-compatible.ts`](../../src/api/providers/openai-compatible.ts:50) is the only consumer of `@ai-sdk/openai-compatible`.

Removing such a symbol requires removing the dependency (and lockfile churn) in the same change. Until then it stays, and that is recorded here rather than hidden by a suppression.

## 2. A finding is not automatically dead code

### Scripts executed by path are entries, not dead files

knip builds a module graph from entry points. A file that is only ever run as `node path/to/script.mjs` has no import edge, so it looks unreachable. The correct fix is an **entry**, not an `ignore`:

```jsonc
// knip.json — workspaces["."].entry
"test-fixtures/frames/outcome-arm/snapshots/b2-slow-path/bench/bench.mjs",
"test-fixtures/frames/outcome-arm/snapshots/b3-confusing-module/demo.mjs"
```

These two are the pre-registered pilot benchmark and demo, executed by their snapshots' `run.sh` and cited in [`docs/reviews/2026-11-09-frame-outcome-pilot.md`](../reviews/2026-11-09-frame-outcome-pilot.md:16). Declaring them as entries also improves the report: `resetStats` in `b2-slow-path/src/stats.mjs` stops being reported as an unused export because `bench.mjs` really does import it.

A root-level `entry` only applies to the `"."` workspace; put it under `workspaces["."]`, otherwise knip prints `Remove or move unused top-level entry to "." workspace` and the finding stands.

### Deliberate API mirrors are not dead code

`knip.json` ignores `apps/vscode-e2e/**` and `**/__tests__/**`, and two packages exist purely to mirror foreign API surfaces. Findings there are expected and are retained:

| Retained surface                                                                                                                                 | Why                                                                                                                 |
| ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------- |
| `packages/vscode-shim/src/types.ts` — `TextDocument`, `WorkspaceFolder`, `WorkspaceConfiguration`, `CancellationToken`, `FileType.*`, `UIKind.*` | mirrors the VS Code API contract so the shim can stand in for the host; out-of-repo consumers are invisible to knip |
| `packages/vscode-shim/src/utils/paths.ts` — `initializeWorkspace`                                                                                | shim helper used by `packages/vscode-shim/src/__tests__/paths.test.ts`, a knip-ignored tree                         |
| `packages/build/src/types.ts` — `Commands`, `MenuItem`, `Submenus`, `ConfigurationProperty`, `Contributes`                                       | mirrors the `package.json` / vsce manifest schema                                                                   |
| `packages/types/src/task.ts` — `TaskStatus.None`                                                                                                 | `@roo-code/types` is published to npm; narrowing a published enum is a breaking change, not cleanup                 |
| `src/services/tree-sitter/index.ts` — `setMinComponentLines`                                                                                     | used only by `src/services/tree-sitter/__tests__/helpers.ts`, a knip-ignored tree                                   |

If you believe one of these is genuinely dead, prove it with the import-scoped grep below, remove it together with its test, and update this table in the same commit.

## 3. Prove non-usage before deleting

Symbol-wide grep is **not** evidence in this repo. Check the import lists of the defining module first:

```sh
git grep -n -E 'from "[^"]*/<module-stem>[^"]*"' -- src apps packages webview-ui
```

Then read every plain `git grep` hit — not the first five lines. Three collisions have already caused wrong decisions here:

| Name                                                        | What else matches                                                                   |
| ----------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `read_file`                                                 | the tool name in prompts, i18n keys, docs and specs (77 production files, 69 specs) |
| `nativeTools`                                               | prompt text and template strings                                                    |
| `getCurrentLanguage` / `createClient` / `getLmStudioModels` | same-named locals and functions in unrelated modules                                |

Also grep the trees knip cannot see, because they are ignored: `apps/vscode-e2e/**` and `webview-ui/playwright/**`. A symbol used only there is still used.

## 4. Two different reds

| Red run                                   | Meaning                                                                                                                                                                 | Action                                                 |
| ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| `static-analysis` on a PR                 | a real gate: `files`, `dependencies`, alignment, schemas, i18n, register                                                                                                | fix it; never suppress                                 |
| `Publish Pre-release Version` on `master` | the push triggered the workflow, and the version-uniqueness guard stopped it **before packaging** because the committed `src/package.json` version is already published | not a code defect — land `pnpm bump:pre-release` first |

The pre-release path predicate skips pushes that touch no `src/`, `packages/` or `webview-ui/` path, so docs-only and root-config-only merges never reach the guard. Stable publishing is `workflow_dispatch`-only and cannot be triggered by a merge.

## 5. Local checklist

```sh
pnpm knip                     # must exit 0 before you push
npx knip --include files      # the only issue types that can fail the gate
cd src && npx tsc --noEmit    # or the owning package's check-types
npx eslint --max-warnings=0 <touched files>   # never --prune-suppressions:
                                              # it rewrites src/eslint-suppressions.json wholesale
node scripts/gate-sync.mjs    # the 11-step local gate chain
```

When a warning is retained on purpose, record it in §2 of this runbook — not in a `knip.json` ignore list.
