# Zenodo deposit — what the author does, and where the DOI goes

The dataset is deposited by Zenodo's **GitHub integration**: Zenodo archives a GitHub
release and mints a DOI. The repository carries [`.zenodo.json`](../../../../.zenodo.json) at
its root, so the archived record inherits the title, description, creators, keywords,
licence, upload type, access right and language rather than Zenodo's defaults.

**Status:** the integration is enabled and the release `paper-routing-benchmark-v1` is
published. The dataset DOI is **`10.5281/zenodo.24932883`** — verified against the Zenodo API
and confirmed to resolve via `doi.org`. It has been recorded in this file, in the
manuscript's data-availability statement ([`main.tex`](main.tex)), and in the submission-pack
README.

---

## 1. The one-time click path (author only) — already done

Zenodo only captures releases published **while** the integration is enabled. This was
completed before the release was created:

1. Sign in at <https://zenodo.org> **with GitHub**.
2. Open **Settings → GitHub** (<https://zenodo.org/account/settings/github/>).
3. Find `xavier-arosemena/roo-plus` in the repository list and flip its toggle **On**.
4. From that moment every **new** GitHub release on that repository is archived
   automatically.

Order matters: **tag → release → Zenodo archive**. Doing it backwards archives an untagged
state and mints a DOI for the wrong object; that is the one error a new version cannot
repair.

## 2. The exact release title and body (as published)

The GitHub release was created from the annotated tag `paper-routing-benchmark-v1`.

**Release title** (as published):

```
Wording and layout of a mode list steer an autonomous coding agent's choice — data snapshot
```

**Release body** (as published; Markdown):

```markdown
Raw data snapshot behind the paper "Wording and layout of a mode list steer an autonomous
coding agent's choice" (arXiv preprint; dataset DOI: 10.5281/zenodo.24932883).

This release contains the per-call records for the E20, E20b, E20c and R0 batches and the
E13-R closing round, the machine-written execution plans, the blind adjudication packets with
their verdicts and sealed joins, and the extractor-v4 re-derivation sidecars and
report/recount files. It also contains the four pre-registration documents and the
append-only protocol log that records every deviation and correction.

Prompt files and transcript copies are excluded: they are regenerable from results.jsonl,
where each record stores its full reply and the transcript digest.

The 45-entry menu and its expected key are published in this deposit, so the fixture is
burned and cannot serve as a blind test again; replications require a new fixture.

Files are enumerated, with row counts and SHA-256 digests, in
docs/research/manuscripts/arxiv-2026-12/DATA-SNAPSHOT.md.
```

## 3. Verification (performed, recorded)

The record was verified by querying the Zenodo API (not the UI) and by confirming the DOI
resolves:

```sh
curl -s https://zenodo.org/api/records/24932883   # title, creators, license, resource_type
curl -sI https://doi.org/10.5281/zenodo.24932883  # 302 -> zenodo record -> 200
```

Result: title matches, `resource_type: dataset`, `license: cc-by-4.0`, `access_right: open`,
`language: eng`, creator `Arosemena, Xavier` (ORCID 0009-0004-8308-8198, affiliation
Audare est Facere, Barendrecht, The Netherlands).

## 4. The three places the DOI goes

| #   | Place                                                                 | Status                                                                                            |
| --- | --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| 1   | The manuscript's data-availability statement ([`main.tex`](main.tex)) | **Done** — recorded in this revision                                                              |
| 2   | The repository `[[DOI]]` placeholders (submission-pack README)        | **Done** — recorded in this revision                                                              |
| 3   | The arXiv comments field                                              | **Pending v2** — add `10.5281/zenodo.24932883` to the comments when the paper is revised (not v1) |

Do **not** put the dataset DOI in the arXiv **DOI** metadata field (that field is for the
paper's own arXiv DOI, `10.48550/arXiv.YYMM.NNNNN`), and do not add a journal DOI before a
journal has accepted the paper.
