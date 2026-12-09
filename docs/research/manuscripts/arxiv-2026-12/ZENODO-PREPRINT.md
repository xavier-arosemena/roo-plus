# Zenodo manuscript (preprint) deposit — fill-in sheet

Preprints.org declined submission 248950 because the manuscript text is already inside a
DOI-bearing object — the Zenodo **data** snapshot (`10.5281/zenodo.24932883`), which is a
whole-repository archive. The fix is a **separate Zenodo deposit** for the manuscript
itself, uploaded manually (not via the GitHub integration).

## Why a manual deposit and not the GitHub integration

The GitHub integration always archives the whole repository. A manual deposit lets us
upload only the manuscript files. For **future** papers: put the **data** in its own manual
Zenodo deposit (curated: `runs/` records, the four registration documents, the protocol
log, `DATA-SNAPSHOT.md` — no manuscript), so the manuscript text never carries a DOI before
the preprint does.

## Deposit metadata (copy-paste)

| Field            | Value                                                                                                                                           |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| Upload type      | **Publication** → subtype **Preprint** (if no Preprint subtype, use Publication)                                                                |
| Title            | `Wording and layout of a mode list steer an autonomous coding agent's choice`                                                                   |
| Authors          | `Arosemena, Xavier` — ORCID `0009-0004-8308-8198` — affiliation `Audare est Facere, Barendrecht, The Netherlands`                               |
| License          | **CC BY 4.0**                                                                                                                                   |
| Publication date | leave as today's date                                                                                                                           |
| Keywords         | `mode selection; autonomous coding agent; prompt sensitivity; list layout; measurement invariance; reproducibility`                             |
| Related works    | **not** "Alternate identifiers". Add: relation `isSupplementedBy` → identifier `10.5281/zenodo.24932883` → type `DOI` → resource type `Dataset` |
| Funding          | `This research received no external funding.`                                                                                                   |

**Description (the abstract):**

```
Autonomous coding agents pick a behaviour preset, or mode, from a list of one-line entries; catalogue authors control each line's wording and its position, though neither lever had been measured inside a mode list. We ran pre-registered, interleaved experiments with one model, one 45-entry list and one ambiguous request: three batches of 900, 200 and 600 calls, plus a follow-up round of 1,588 calls in the layout the shipping extension emits and 100 identical calls that varied nothing. Replies were classified by a pinned extractor and, where unresolved, adjudicated blind by two independent readers; the primary statistic was the paired sign test within rotation cycle. A line stating what the answer must not be produced commitment in 89.0% of replies against 61.5% for a length-matched evidence-requirement line, 27.5 percentage points, the reverse of the registered prediction. In the shipping layout the same contrast was larger, +33.3 points (100% against 66.7%), and the winning line asked no questions at all. Entry position produced 45.0% against 15.0% in the experimental layout but no effect in the shipping layout, where the difference was 9.0 points the other way and indistinguishable from zero. One hundred identical calls moved 24 points within a single run. Wording is a strong, layout-dependent lever; position does not transfer across layouts; and single-run percentages from commercial endpoints should not be compared.
```

**Notes:**

```
Data, execution plans, adjudication packets and verdicts, re-derivation sidecars, the four pre-registration documents and the protocol log are archived separately at https://doi.org/10.5281/zenodo.24932883 (CC BY 4.0). Prompt and transcript files are excluded as regenerable from results.jsonl. The 45-entry menu and its expected key are published, so the fixture is burned and cannot serve as a blind test again.
```

## Field-mapping notes

- The dataset DOI goes under **Related works** (relation `isSupplementedBy`, resource type
  `Dataset`) — **not** under _Alternate identifiers_ (that field is for this record's own
  alternate IDs, e.g. a second DOI/URL for the same preprint).
- **Version**: optional for a preprint; leave blank or set `1.0.0`.
- **References**: leave blank (they are inside the PDF).
- **Software** section (Repository URL / language / status): leave blank. Confirm the upload
  type is **Publication → Preprint**, not Software.

## Files to upload

| File                                                 | Slot                                              |
| ---------------------------------------------------- | ------------------------------------------------- |
| `preprint-upload/roo-routing-benchmark-preprint.pdf` | main file (16 pages)                              |
| `preprint-upload/roo-routing-benchmark-source.zip`   | LaTeX source (`main.tex`, `main.bbl`, `figures/`) |

## Upload steps (author only)

1. Go to <https://zenodo.org> → **New Upload**.
2. Select upload type **Publication** (Preprint).
3. Fill the fields above.
4. Drag both files into the upload.
5. Click **Publish**. Zenodo mints the manuscript DOI immediately.

## Community (optional) — leave empty by default

The community field is optional and does not affect the DOI or indexing (Google, OpenAIRE,
DataCite index Zenodo regardless). You can submit a published record to a community later.

Only a topically exact, open community is worth it. The only exact-looking one is
`empirical-software-engineering`, which is likely the EMSE journal's curated community — check
its About/curation policy and do **not** submit an independent preprint to a journal
community. Avoid event/institution/journal communities (`lajc-epn-fis`, `derse23/26`,
`stuttgart-research-software-day`, `amaljyothi`): they accept only their own members' output.

## Manuscript DOI — published

**`10.5281/zenodo.25003582`** — https://doi.org/10.5281/zenodo.25003582 (verified: resource
type Preprint, CC BY 4.0, open; concept DOI `10.5281/zenodo.25003581`; linked to the data DOI
`10.5281/zenodo.24932883` via `isSupplementedBy`). This is the paper's citable handle; keep it
distinct from the data DOI.
