# Zenodo deposit — what the author does, and where the DOI goes

The dataset is deposited by Zenodo's **GitHub integration**: Zenodo archives a GitHub
release and mints a DOI. The repository carries [`.zenodo.json`](../../../../.zenodo.json) at
its root, so the archived record inherits the title, description, creators, keywords,
licence, upload type, access right and language rather than Zenodo's defaults.

**Status at this commit:** the integration has not been enabled (it requires the author's
OAuth login), so **no DOI was minted**. Both `[[DOI]]` placeholders remain — one in the
manuscript's data-availability statement (`main.tex`) and the release body below. Do not
replace either until the DOI resolves.

---

## 1. The one-time click path (author only)

Zenodo only captures releases published **while** the integration is enabled, so this must
be done **before** the release is created.

1. Sign in at <https://zenodo.org> **with GitHub**.
2. Open **Settings → GitHub** (<https://zenodo.org/account/settings/github/>).
3. Find `xavier-arosemena/roo-plus` in the repository list and flip its toggle **On**.
4. From that moment every **new** GitHub release on that repository is archived
   automatically. Releases made before the toggle was flipped are **not** captured.

Order matters: **tag → release → Zenodo archive**. Doing it backwards archives an untagged
state and mints a DOI for the wrong object; that is the one error a new version cannot
repair.

## 2. The exact release title and body

Create the GitHub release from the annotated tag `paper-routing-benchmark-v1`. Zenodo
inherits the release **title** as the record title and the release **body** as the record
description, so both are written for a reader of the dataset — not "v1" and a changelog.

**Release title** (paste exactly):

```
Wording and layout of a mode list steer an autonomous coding agent's choice — data snapshot
```

**Release body** (paste exactly; Markdown):

```markdown
Raw data snapshot behind the paper "Wording and layout of a mode list steer an autonomous
coding agent's choice" (arXiv preprint; dataset DOI to be assigned: [[DOI]]).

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

## 3. Verification command (query the API, not the UI)

After the release is published and Zenodo has had a few minutes to archive it, query the
Zenodo API for the release **title** and read back the minted DOI:

```sh
curl -sG 'https://zenodo.org/api/records' \
  --data-urlencode 'q=title:"Wording and layout of a mode list"' \
  --data-urlencode 'size=5' \
  | python3 -c 'import sys,json; d=json.load(sys.stdin); [print(h["metadata"]["title"], "|", h.get("doi") or h["metadata"].get("doi"), "|", h.get("links",{}).get("self")) for h in d.get("hits",{}).get("hits",[])]'
```

Accept the record only if its printed title matches the release title above. Then confirm
the DOI resolves before recording it:

```sh
curl -sI https://doi.org/10.5281/zenodo.NNNNNNN | head -1    # expect: HTTP/2 302 (or 200)
```

**Record the DOI in this file only once the `doi.org` request resolves.** Until then the
placeholders stay.

## 4. The three places the DOI goes afterwards

Once the DOI resolves (`10.5281/zenodo.NNNNNNN`):

1. **The manuscript's data-availability statement** — replace `[[DOI]]` in
   [`main.tex`](main.tex) (the `Data availability` section) with the dataset DOI.
2. **The repository `[[DOI]]` placeholders** — the README's data-availability lines.
3. **The arXiv comments field, on v2** — not v1, which is already posted; add the DOI to the
   comments when the paper is revised.

Do **not** put the dataset DOI in the arXiv **DOI** metadata field (that field is for the
paper's own arXiv DOI, `10.48550/arXiv.YYMM.NNNNN`), and do not add a journal DOI before a
journal has accepted the paper.
