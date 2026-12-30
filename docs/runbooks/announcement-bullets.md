# Runbook: "What's New" Announcement Bullets

How to regenerate, get approval for, and translate the "What's New" popup
bullets — on **every pre-release** that ships user-visible work, and again
whenever those bullets are amended on the same minor line.

Companion docs: [`docs/runbooks/release-publishing.md`](release-publishing.md)
(publishing/channels/guards) and
[`docs/adr/adr-release-versioning-policy.md`](../adr/adr-release-versioning-policy.md)
(iterate-then-stabilize, same-minor versioning).

## TL;DR checklist

1. Amend the `### 📣 What's New` list in `src/CHANGELOG.md` (and its mirror
   `CHANGELOG.md`) — one bullet per user-facing change.
2. `pnpm generate:announcements` → rewrites `src/shared/announcements.ts`
   (first 5 bullets, keyed to the line base `<major>.<minor>.0`).
3. **Present the generated bullets for approval** — verbatim, before shipping.
4. **Translate the approved bullets into all 18 locales**
   (`chat:announcement.release.lines.<line>.h1..hN` in
   `webview-ui/src/i18n/locales/*/chat.json`).
5. Validate, bump (`pnpm bump:pre-release`), and ship.

## Where the bullets live

```
src/CHANGELOG.md  (### 📣 What's New)          <- source of truth (English)
        |  pnpm generate:announcements            (scripts/generate-announcements.mjs)
        v
src/shared/announcements.ts  (top 5, keyed at <major>.<minor>.0, contentHash)
        |  getAnnouncementForVersion(Package.version) -> line base
        v
webview-ui/src/components/chat/Announcement.tsx
        |  for each generated bullet i:
        |    chat:announcement.release.lines.<line>.h{i} exists ? t(key) : english
        v
popup "What's New" list  (at most MAX_HIGHLIGHTS = 5 bullets)
```

- `MAX_HIGHLIGHTS = 5` in
  [`scripts/generate-announcements.mjs`](../../scripts/generate-announcements.mjs).
  Bullets past position 5 still reach the GitHub release notes but never render
  in the popup.
- The generator is deterministic; `pnpm verify:announcement-version` re-renders
  it in memory and byte-compares, so a version bump without regenerating fails
  CI. Never hand-edit `src/shared/announcements.ts`.
- Changelog bullets must not contain double quotes: the generated module embeds
  them inside a JSON string, and the escaping breaks the Prettier-clean check on
  the generated file.

## The line-keyed override contract

- Key shape:
  `chat:announcement.release.lines.<major>_<minor>_0.h<N>` — the line base
  `<major>.<minor>.0` with `.` replaced by `_` (i18next treats `.` as its key
  separator), and `N` counting from `1` in the same order as the generated
  `highlights` array. `h1` is the first bullet in the changelog list.
- One key per bullet across **all 18 locales** (`ca`, `de`, `en`, `es`, `fr`,
  `hi`, `id`, `it`, `ja`, `ko`, `nl`, `pl`, `pt-BR`, `ru`, `tr`, `vi`, `zh-CN`,
  `zh-TW`).
- The override **wins** over the generated English bullet whenever it exists.
  That is the point (translated copy renders), and it is also the trap: a stale
  `hN` from an earlier pre-release keeps rendering even after the changelog
  bullets were rewritten. Retranslate the whole `h1..hN` block in the same
  change as the changelog edit, and delete `hN` keys past the new bullet count.
- `Announcement.locales.spec.ts` enforces parity: for every generated line,
  every locale must define `h1..hN` (non-empty) and must not carry extra `hN`
  keys. A bullet-count change without matching locale edits fails that spec.
- The legacy `highlight1..3` keys are only a fallback for lines that have **no**
  generated data at all; they are not the popup copy for a shipped line.

## Approval gate

The "What's New" bullets are user-facing release copy. **Do not ship a
pre-release whose bullets have not been presented for approval.**

1. After `pnpm generate:announcements`, copy the generated top-5 list verbatim
   from `src/shared/announcements.ts` and present it for approval (registration
   of the exact English text, in order).
2. Only after approval, translate those exact bullets into the 18 locales.
3. Translations must not add facts, versions, counts or claims that are absent
   from the approved English bullets. Emoji, issue references (`#263`),
   product and package names stay as-is.
4. If the bullets change after approval (reorder, reword, add, drop), the
   approval and the translations are re-done for the new list.

## Regenerate + translate (commands)

```bash
# 1. Regenerate the asset from the changelog, then gate it
pnpm generate:announcements
pnpm verify:announcement-version

# 2. Read the CURRENT generated bullets (these are what you present + translate)
sed -n '/^export const Announcements/,/^\t},/p' src/shared/announcements.ts

# 3. After editing the 18 locale files, check key completeness
node scripts/find-missing-translations.js

# 4. Locale parity + rendering gates
cd webview-ui && npx vitest run src/components/chat/__tests__/Announcement.locales.spec.ts src/components/chat/__tests__/Announcement.spec.tsx

# 5. Trigger-side gate (re-arm behaviour)
cd src && npx vitest run core/webview/__tests__/ClineProvider.spec.ts -t announcement
```

Translation editing rules follow the repo translation skill: edit the locale
JSON with a targeted diff (no full-file rewrite, no `JSON.stringify`
round-trip), keep the file's tab indentation and trailing newline, and keep the
locale's established tone.

**Hard constraint — no upstream product name in the bullets.** The locale files
are scanned by `pnpm verify:branding` (CI `code-qa`), which fails on a whole-word
upstream brand name or the double brand `Roo+ Code` in `webview-ui/src/i18n/**`.
Never write the upstream name into an `hN` override (or into the changelog
bullet that becomes one): say "the upstream name" / "upstream branding" /
"upstream" instead. The same rule applies to every locale's translation.

## Re-arm behaviour (why the popup shows again)

- `ClineProvider.latestAnnouncementId` is line-keyed (`v<major>.<minor>.0`) and
  `ClineProvider.latestAnnouncementHash` =
  `<contentHash>:<MARKETING_REVISION>:<Package.version>`.
- `shouldShowAnnouncement` is true when the resolved line has content **and**
  either the id or the fingerprint differs from what the user last dismissed.
- Because the published version is part of the fingerprint, the popup **re-arms
  on every pre-release and every stable publication**, and additionally on any
  highlights/marketing edit — editing the marketing slot still requires bumping
  `MARKETING_REVISION` only when neither the bullets nor the version changed.
- The popup only arms when the current line has at least one generated bullet
  (`hasAnnouncementForVersion`), so an empty `What's New` list means no popup,
  even on a new version.

## Incident this runbook prevents (2026-12-30)

The 3.89.12 stable and the 3.89.13 pre-release shipped while stale
`announcement.release.lines.3_89_0.h1..h3` overrides (Command guard / lighter
install / new models) were still sitting in the locale files. Those overrides
took precedence over the freshly generated bullets, so users saw a hybrid list:
three stale bullets plus the new bullets from position 4 onward. Nobody noticed
because there was no approval step and no parity gate.

The fix shipped a parity gate (`Announcement.locales.spec.ts`) and this
procedure: regenerate → present for approval → translate every locale → validate.
