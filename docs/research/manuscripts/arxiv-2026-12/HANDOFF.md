# arXiv submission — handoff and walkthrough

**Paper:** _Wording and layout of a mode list steer an autonomous coding agent's choice_
**Prepared:** 2026-12-07
**Purpose:** prepare the arXiv-ready source, freeze the backing data, and walk the author through the filing itself.

---

## Part 1 — What arXiv is, mechanically

A preprint server publishes the manuscript publicly **before** peer review. For this field the standard one is arXiv. Concretely:

- **Free.** No submission charge, no hosting charge, no fee at any point.
- **Timestamped.** The submission date is fixed publicly, which is what establishes priority while review takes months.
- **DOI-bearing.** Every paper receives `10.48550/arXiv.YYMM.NNNNN`, minted through DataCite and resolvable immediately.
- **Not a journal.** No peer review, no editing, no indexing as a publication venue. It is a citable record, not a publication of record.
- **Permitted by every venue shortlisted.** Empirical Software Engineering and the Elsevier titles allow preprints; nothing in this paper's submission depends on the preprint being secret.

What it buys: a public, dated, citable version you can point reviewers and readers at, and a defensive record that the analysis existed in this form before any review.

What it costs: the obligation to keep the record honest. A posted version cannot be quietly corrected; changes appear as v2, v3 with a visible history. That is a feature here, because this paper's credibility rests on its self-audit, and an immutable version trail is consistent with that.

---

## Part 2 — Agent handoff prompt

Copy the block below into a fresh task. It assumes no prior context and produces everything except the filing itself, which only the author can do because it requires their account.

### Which mode to run it in

The work is document engineering with a build and a verification step, not writing. That shapes the choice.

| Mode                     | Fit                                                  | Why                                                                                                                                                                                                                                                                                             |
| ------------------------ | ---------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`code`**               | **Recommended**                                      | The three real blockers are technical: a LaTeX tree that must compile on arXiv's TeX, figures that must be generated from published tables, and a manifest of SHA-256 digests. This mode will write the plotting scripts, iterate on the build and commit without needing to be talked into it. |
| `documentation-engineer` | Strong alternative                                   | The closest by role: documentation automation, build integration, version synchronisation. Slower on the plotting scripts, stronger on the metadata sheet and the manifest's prose.                                                                                                             |
| `technical-writer`       | Partial                                              | Right for the arXiv abstract rewrite and the metadata sheet; wrong for the LaTeX build and the digests, which it will tend to describe rather than execute.                                                                                                                                     |
| `build-engineer`         | Partial                                              | Good if the compile fails in a way you cannot diagnose; overkill for a single `article` class document.                                                                                                                                                                                         |
| `anti-fiction-sentinel`  | Use as a **second pass**                             | Deliverable 5 asks for three numbers re-derived from raw records. This mode exists to challenge exactly that claim, and a five-minute audit of "did the agent actually re-derive them, or reproduce them from the manuscript" is worth more than any other check here.                          |
| `qa-expert`              | Use if you want the manifest treated as a test suite | Reasonable, but heavier than the job needs.                                                                                                                                                                                                                                                     |

Two modes to avoid. Anything that **rewrites content** (`content-strategist`, `marketing-strategist`) will improve the prose and quietly change a number; anything **architectural** (`architect`, `architect-reviewer`) will plan the work rather than produce the tree.

A useful split if you prefer two passes: run the prompt in `code`, then take the branch it produces and ask `anti-fiction-sentinel` to verify that the three re-derived numbers match the manuscript and that no metadata field contains a value with no source.

```text
TASK: prepare an arXiv-ready version of the routing benchmark paper, and freeze the data snapshot that backs it, in the repository. Do not file the submission; produce the artefacts and the filling instructions.

REPOSITORY: /root/roo-plus
BRANCH: create a short-lived branch from master, named docs/arxiv-routing-benchmark. Do not commit on master.

READ FIRST, in this order:
1. docs/research/manuscripts/ai-and-applications/manuscript.md   the journal-formatted draft, ~7,950 words
2. docs/research/manuscripts/ai-and-applications/supplementary.md   S1-S12
3. docs/research/manuscripts/venues-2026-11-24.md   the venue decision; section 12 explains what a preprint is
4. docs/research/modes-experiment-log.md sections 23-44   the record every number comes from
5. AGENTS.md   branch and commit rules

DELIVERABLE 1 - arXiv source tree, at docs/research/manuscripts/arxiv-2026-12/
- A LaTeX source that compiles with a stock TeX Live using pdflatex and no exotic packages. Use \documentclass[11pt]{article} with a plain preamble; do not depend on any journal class file.
- Main file main.tex; figures as PDF or PNG under figures/; the bibliography generated as a .bbl file committed alongside, so the build does not need bibtex at arXiv's end.
- Content is the SAME science as the journal draft, with these changes only:
  a. Remove venue furniture: the "Statements" block becomes a short end-matter list (Funding, Competing interests, Data availability, Author contributions, AI use).
  b. Keep the author name, affiliation and email: arXiv is not anonymous.
  c. Keep every table, every figure, the self-audit, the withdrawn claims and the recorded defects. Do not cut the self-audit section under any circumstances.
  d. Author-date or numbered references: either, but consistent.
- Eight tables must survive LaTeX conversion without losing a column. Use longtable or tabularx for the wide ones; verify each renders.
- Acceptance: a clean build log with zero errors, eight tables present, three figures present, and a page count in the log.

DELIVERABLE 2 - the three figures, if they do not yet exist
Figures 1-3 are currently captions without images:
1. design and estimand schematic (three panels: rendered line, allocation sequences, estimands);
2. commitment rate by arm and layout with 95% confidence intervals;
3. per-block contrasts across four quarters.
Every plotted value already exists in the manuscript's tables; these are plots of published numbers, not new analysis. Produce vector PDFs, colour-free, no border. Regenerate from the tables by script where possible, and commit the script beside the figure.

DELIVERABLE 3 - metadata sheet, at docs/research/manuscripts/arxiv-2026-12/metadata.md
Fill every field that arXiv asks for:
- Title: Wording and layout of a mode list steer an autonomous coding agent's choice
- Author: Xavier Arosemena, Audare est Facere, Barendrecht, The Netherlands, ORCID 0009-0004-8308-8198
- Primary category: cs.SE (Software Engineering)
- Cross-list: cs.HC (Human-Computer Interaction)
- Licence: CC BY 4.0, explicitly, not arXiv's default perpetual non-exclusive licence
- Abstract: plain text, no markdown, no LaTeX, at most 1,900 characters INCLUDING spaces. The journal abstract is ~2,300 characters, so write a shorter one that keeps these five facts: the design and n; the 27.5-point wording result and its direction; the shipping-layout result (+33.3, zero asks); the position null in the shipping layout; the 24-point drift. Count the characters and record the count in the sheet.
- Comments field: word count, table and figure counts, repository URL, and one clause on what the paper reports.
- ACM class (optional): I.2.7 and H.5.2 if you include one.
- Journal reference and DOI: leave empty; a preprint has neither.

DELIVERABLE 4 - data snapshot manifest, at docs/research/manuscripts/arxiv-2026-12/DATA-SNAPSHOT.md
- Enumerate every artefact the paper's numbers depend on: the E20 family batches (runs/e20-2026-11-17, e20b-2026-11-16, e20c-2026-11-17 and their gates), the six R0 batches under runs/r0-*, the closing round runs/e13r-2026-11-12, the adjudication working files, the four registration documents under docs/reviews/, and docs/research/modes-experiment-log.md.
- For each, record the path, the file count, the row count where applicable, and a SHA-256 digest of each JSONL file.
- State plainly that prompts/ and transcripts/ are excluded as regenerable from results.jsonl.
- State plainly that the fixture is burned: the menu and its expected key are published, so this stimulus cannot serve as a blind test again.
- Acceptance: a reader can verify the snapshot against the paper by following this file alone.

DELIVERABLE 5 - reproducibility check
- Re-derive, from the raw records, three published numbers of your choice, and record them with the command used: the 246/400 and 356/400 counts of E20, and one R0 rate. If any differs from the manuscript, STOP and report rather than adjusting the manuscript.
- Acceptance: three numbers reproduced, commands recorded, no discrepancy.

DELIVERABLE 6 - .zenodo.json and the Zenodo pack
- Write .zenodo.json at the repository root. Zenodo reads this file when it archives a GitHub release; without it the record inherits almost nothing. Required fields:
  title: Wording and layout of a mode list steer an autonomous coding agent's choice
  description: four to six sentences of HTML-safe prose naming what the deposit contains (per-call records, execution plans, adjudication packets and verdicts, re-derivation sidecars, the four pre-registration documents, the protocol log) and what it excludes (prompt files and transcripts, regenerable from results.jsonl), plus one sentence stating that the fixture is burned.
  creators: name "Arosemena, Xavier"; orcid "0009-0004-8308-8198"; affiliation "Audare est Facere, Barendrecht, The Netherlands"
  keywords: mode selection; autonomous coding agent; prompt sensitivity; list layout; measurement invariance; reproducibility
  license: cc-by-4.0
  upload_type: dataset
  access_right: open
  language: eng
  related_identifiers: a commented placeholder for the arXiv identifier only. Invent nothing.
- Write docs/research/manuscripts/arxiv-2026-12/ZENODO.md containing four things: the one-time click path the author must perform, the exact release title and body to use, the verification command, and the three places the DOI goes afterwards.
- Acceptance: .zenodo.json parses as JSON, every field above is present, and no identifier appears anywhere in it that the repository cannot verify.

DELIVERABLE 7 - tag and release
- ASK FIRST whether the author has enabled the Zenodo integration for this repository. If they have not, create the annotated tag paper-routing-benchmark-v1 at the commit holding the arXiv source, stop there, and say so in the commit body. Do not enable the integration: it requires their OAuth login.
- If it is enabled, create the GitHub release from that tag. Zenodo inherits the release TITLE as the record title and the release BODY as the record description, so both must be written for a reader of the dataset, not as "v1" and a changelog.
- Verify by querying the Zenodo API for the release title rather than by reading the UI; record the DOI in ZENODO.md only once it resolves.
- Acceptance: either a resolving DOI recorded, or an explicit statement that the integration is not enabled and the two [[DOI]] placeholders remain.

DELIVERABLE 8 - the commit
- One commit on the branch with the arXiv source, figures, metadata sheet, manifest, figure scripts, .zenodo.json and ZENODO.md.
- Commit message style follows the repository: docs(research): prepare the arXiv preprint, figures, data manifest and Zenodo deposit
- In the body, state the three re-derived numbers, confirm no reported value changed, and say whether a DOI was minted or the placeholders remain.

GROUND RULES
- Never invent a number, a citation, a DOI, an arXiv identifier or a Zenodo record number. A placeholder is correct; a plausible-looking identifier is a retraction. If a field cannot be filled truthfully, write "TO BE COMPLETED BY AUTHOR" and list it.
- Do not alter any reported quantity, contrast, conclusion, withdrawal or defect.
- Do not anonymise: the preprint carries the author name.
- Do not add a journal-ref or a DOI for a journal that has not accepted the paper.
- Do not fill a [[DOI]] placeholder with anything that does not resolve. Test the DOI before committing it.
- Do not push tags or releases to a remote, and do not create a GitHub release, without the author saying yes first.
- Do not submit anything to arXiv. That step requires the author's credentials and is described in Part 3.
- Report deltas with file and line references, not a claim of "done".

DO NOT
- Do not reformat for EMSE or IST in this task; the preprint is venue-neutral.
- Do not delete or rewrite anything under runs/. Raw records are immutable.
- Do not create .changeset files or touch CHANGELOG.md.
- Do not log into, configure or publish anything on Zenodo or GitHub on the author's behalf.
```

---

## Part 3 — Your walkthrough, in order

### Step 0 — before you file

Three things must exist first, because the metadata points at them:

1. **The figures.** Three captions, no images. arXiv accepts a paper with figures missing from the source only if the source does not reference them; here it does. They must be drawn.
2. **A citable data location.** The repository is live and changes; arXiv's comments field should point at something stable. A tagged release is enough for day one; the DOI can follow.
3. **A verified abstract under the character limit.** arXiv truncates silently if you exceed its abstract field, which is the single most common filing mistake. Count it before pasting.

### Step 1 — account and identity

Register at arxiv.org. Use your institutional address (`xarosep…@espol.edu.ec`) rather than a personal one: an institutional domain often removes the endorsement requirement, and it is the address that will appear in the paper's correspondence anyway. Complete the affiliation field with the entity as registered — _Audare est Facere, Barendrecht, The Netherlands_ — so the arXiv record matches the byline and the eventual invoice in the journal process.

### Step 2 — endorsement, if asked

arXiv gates first submissions to many categories behind an endorsement code from an established submitter. The submission form tells you whether you need one; it is not a judgement on the paper. If it asks:

- ask a researcher who has previously posted in `cs.SE` (a co-author, a reviewer, a colleague met at a conference) to enter your arXiv ID in their endorsement page;
- the code comes back in minutes and is entered once;
- it is per-category, so an endorsement for `cs.SE` does not cover `cs.HC`. You only need the primary.

### Step 3 — the metadata, field by field

| arXiv field      | What to enter                                                               | Why                                                                                                                                     |
| ---------------- | --------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| Title            | Wording and layout of a mode list steer an autonomous coding agent's choice | Matches the manuscript exactly; a mismatch is a correction later                                                                        |
| Authors          | Xavier Arosemena                                                            | Full name, no initials                                                                                                                  |
| Abstract         | the ≤1,900-character plain-text version                                     | No markdown, no `**`, no citations                                                                                                      |
| Primary category | `cs.SE` — Software Engineering                                              | The paper's method and audience                                                                                                         |
| Cross-list       | `cs.HC` — Human-Computer Interaction                                        | The menu-design framing; gives the HCI readership a route in                                                                            |
| Licence          | **CC BY 4.0**                                                               | The default non-exclusive licence forbids redistribution in some reuse cases; CC BY matches the code's posture and lets others quote it |
| Comments         | word count; 8 tables, 3 figures; repository URL                             | The only free-text field a reader sees before downloading                                                                               |
| Journal-ref      | **empty**                                                                   | There is no journal reference yet; filling it early is a misstatement                                                                   |
| DOI              | **empty**                                                                   | Same reason                                                                                                                             |
| ACM class        | `I.2.7`, `H.5.2` (optional)                                                 | Improves subject browsing; omit if unsure                                                                                               |

### Step 4 — the source package

arXiv compiles your LaTeX on their side. What it needs:

- `main.tex`, a stock `article` class, no journal class file;
- the `.bbl` file committed, so the build does not depend on bibtex;
- figures as PDF or PNG, not EPS;
- no absolute paths, no `\input` of files you did not upload;
- nothing that requires shell escape.

Upload the directory as a single archive or as individual files; both work. Then **use the "View PDF" preview before submitting** — arXiv's TeX Live is not your local one, and a package that resolves locally can fail there.

### Step 5 — moderation and announcement

Submitted papers are moderated, which is a human check of category and scholarly content, not peer review. It usually takes one to several business days, and can be slower in `cs`. Papers submitted before the daily cutoff are announced on the next announcement cycle. Your identifier is assigned at submission, so you can cite `arXiv:YYMM.NNNNN` before it appears publicly — but do not claim it is "published" until the paper page is live.

If moderation returns it, the message states the reason. The two common ones are a category mismatch and missing source files.

### Step 6 — after it is live

1. **Add the identifier to the record.** In the manuscript's data-availability or end matter, and in the repository README, so the two point at each other.
2. **Cite it in the journal submission's cover letter** as the preprint version, per the prior-disclosure paragraph already drafted.
3. **Do not link it during double-anonymous review.** EMSE anonymises; the cover letter can name the preprint because the editor is not a reviewer, but the manuscript must not.
4. **Keep the version trail honest.** Corrections after posting appear as v2 with a note; they do not replace v1.

### Step 7 — Zenodo, once, and then never again

This is the only part of the chain that needs your hands rather than the agent's, because it begins with an OAuth login.

1. Go to zenodo.org, sign in **with GitHub**.
2. Open Settings → GitHub, find the repository in the list, and flip it on.
3. From that moment, every new GitHub release on that repository is archived and given a DOI automatically. Releases made before you flip the switch are not.
4. When the release exists, Zenodo takes a few minutes to archive it. The DOI appears on the record page and in the repository's Zenodo badge.
5. Copy the DOI — the form `10.5281/zenodo.NNNNNNN` — into the manuscript's data-availability statement, the two `[[DOI]]` placeholders in the README, and the arXiv comments field **on v2**.

Set it up before the release, not after: the integration only captures releases published while it is enabled.

---

## Part 4 — The special commit, and why it is not optional

The paper's central claim is that its numbers can be checked. A preprint that points at a moving repository weakens exactly that claim. So the snapshot is part of the publication, not housekeeping.

### Two identifiers, two different objects

arXiv's DOI does not cover the data.

| Identifier                  | Identifies                                                           | Minted by                          | Where a click lands                       |
| --------------------------- | -------------------------------------------------------------------- | ---------------------------------- | ----------------------------------------- |
| `10.48550/arXiv.YYMM.NNNNN` | **The paper** — source and PDF of one version                        | arXiv, automatically, via DataCite | The paper's abstract page                 |
| `10.5281/zenodo.NNNNNNN`    | **The data snapshot** — records, plans, adjudications, registrations | Zenodo, on demand                  | A landing page listing the archived files |

The journal's data-availability statement says the data are available "within a publicly accessible repository at [DOI]". Point that at the arXiv DOI and a reviewer arrives at the paper and never at the data — the sentence is satisfied in grammar and defeated in purpose. That is the whole reason Zenodo appears in this plan: to give the **dataset** an identifier of its own. The two DOIs are complements, not alternatives.

### Sequencing that costs least

1. **Tag the repository** at the commit containing the arXiv source: `git tag -s paper-routing-benchmark-v1 -m "Snapshot for arXiv v1"` (use `-a` if you have no signing key).
2. **Publish a GitHub release** from that tag. The release URL is a stable target and is sufficient for the arXiv comments field on day one.
3. **Submit to arXiv** with that release URL in the comments. Nothing is blocked on Zenodo.
4. **Wire Zenodo when preparing the journal submission**, which is the point at which the data-availability statement needs a DOI rather than a URL. Zenodo's GitHub integration mints the DOI from a release (Settings → GitHub → enable the repository → publish a new release). About five minutes, once.
5. **Put the data DOI in three places**: the manuscript's data-availability statement, the README's `[[DOI]]` placeholders, and the arXiv comments field on **v2**, not v1, since v1 is already posted.

The order matters in one respect only: tag **before** release, release **before** Zenodo. Doing it backwards yields a DOI that archives an untagged state, which is the one error here that a new version cannot repair.

### The cheaper alternative, and why it is second best

arXiv supports **ancillary files**: data attached alongside the paper, so one identifier covers both objects and no Zenodo account is needed. It is genuinely free and genuinely simple. It is second best because ancillary files sit under arXiv's submission size limits, are not individually versioned or citable, and are not the "repository deposit" that data-availability policies are written around — an editor may decline to treat them as one. For a few kilobytes of CSV it would be a real option; for tens of megabytes of JSONL and a journal expecting a repository DOI, Zenodo remains the recommendation.

**A GitHub URL alone is enough for the preprint, not for the journal.** Journals accept a URL where no DOI exists, and ask for the DOI where one does.

---

## Part 5 — What differs between the arXiv version and the journal version

| Element                          | arXiv preprint                | Journal submission                                              |
| -------------------------------- | ----------------------------- | --------------------------------------------------------------- |
| Author identity                  | Named                         | Anonymised (EMSE)                                               |
| Abstract                         | ≤1,900 characters, plain text | Context / Objective / Method / Results / Conclusions, 250 words |
| References                       | Either style, consistent      | Journal house style                                             |
| Statements block                 | Short end matter              | "Statements and Declarations"                                   |
| Self-audit, withdrawals, defects | **Kept in full**              | **Kept in full**                                                |
| Journal-ref / DOI                | Empty                         | Assigned by the venue                                           |
| Licence                          | CC BY 4.0                     | Publisher's terms, plus the preprint already public             |

The two must not diverge in substance. If a number changes between them, one of them is wrong and the version trail is how you say so.

---

## Part 6 — Failure modes worth knowing in advance

- **Abstract truncation.** arXiv silently cuts an over-long abstract. Count characters, not words.
- **Silent source failure.** A locally compiling tree can fail on arXiv's TeX; always preview the built PDF before submitting.
- **Category drift.** `cs.SE` is correct; `cs.CL` would invite reviewers expecting a language-modelling paper, and `cs.CY` would invite a policy reading. The cross-list to `cs.HC` is enough breadth.
- **Licence default.** Leaving the licence on the default is the most common irreversible choice on the form.
- **Premature journal-ref.** Filling it before acceptance is a misstatement of the record, and arXiv does not let you delete it later.
- **Anonymity confusion.** The preprint is public and named; the journal copy is anonymous. Mixing the two — for example, leaving a repository link in the anonymously submitted PDF — defeats the anonymity in one click.
- **Version drift.** Posting the preprint and then revising the journal copy substantially without a v2 leaves two incompatible public versions. If the paper changes materially in review, post v2.
