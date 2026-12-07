# arXiv metadata sheet

Everything arXiv asks for on the submission form, filled. Fields that a preprint
cannot truthfully populate are left empty or marked **TO BE COMPLETED BY AUTHOR**.

---

## Title

```
Wording and layout of a mode list steer an autonomous coding agent's choice
```

## Authors

| Field       | Value                                           |
| ----------- | ----------------------------------------------- |
| Author name | Xavier Arosemena                                |
| Affiliation | Audare est Facere, Barendrecht, The Netherlands |
| Email       | xaroseme@espol.edu.ec                           |
| ORCID       | 0009-0004-8308-8198                             |

The preprint is **not anonymous**: arXiv is not a double-anonymous venue, and the
journal submission is anonymised separately.

## Categories

| Field            | Value                                |
| ---------------- | ------------------------------------ |
| Primary category | `cs.SE` — Software Engineering       |
| Cross-list       | `cs.HC` — Human-Computer Interaction |

## Licence

**CC BY 4.0** — chosen explicitly, **not** arXiv's default "perpetual,
non-exclusive licence to distribute". Select _Creative Commons Attribution 4.0
International_ from the licence list; do not leave the default.

## Abstract

Plain text, no markdown, no LaTeX, no citations. Character count is **1,443
including spaces** (limit 1,900). Paste exactly the block below.

```
Autonomous coding agents pick a behaviour preset, or mode, from a list of one-line entries; catalogue authors control each line's wording and its position, though neither lever had been measured inside a mode list. We ran pre-registered, interleaved experiments with one model, one 45-entry list and one ambiguous request: three batches of 900, 200 and 600 calls, plus a follow-up round of 1,588 calls in the layout the shipping extension emits and 100 identical calls that varied nothing. Replies were classified by a pinned extractor and, where unresolved, adjudicated blind by two independent readers; the primary statistic was the paired sign test within rotation cycle. A line stating what the answer must not be produced commitment in 89.0% of replies against 61.5% for a length-matched evidence-requirement line, 27.5 percentage points, the reverse of the registered prediction. In the shipping layout the same contrast was larger, +33.3 points (100% against 66.7%), and the winning line asked no questions at all. Entry position produced 45.0% against 15.0% in the experimental layout but no effect in the shipping layout, where the difference was 9.0 points the other way and indistinguishable from zero. One hundred identical calls moved 24 points within a single run. Wording is a strong, layout-dependent lever; position does not transfer across layouts; and single-run percentages from commercial endpoints should not be compared.
```

**Five facts required to survive, and where each is:**

| Fact                                      | Carried by                                                                                  |
| ----------------------------------------- | ------------------------------------------------------------------------------------------- |
| Design and n                              | "three batches of 900, 200 and 600 calls … 1,588 calls … 100 identical calls"               |
| 27.5-point wording result and direction   | "27.5 percentage points, the reverse of the registered prediction"                          |
| Shipping-layout result (+33.3, zero asks) | "+33.3 points (100% against 66.7%), and the winning line asked no questions at all"         |
| Position null in the shipping layout      | "no effect in the shipping layout … 9.0 points the other way … indistinguishable from zero" |
| 24-point drift                            | "One hundred identical calls moved 24 points within a single run"                           |

## Comments (free-text, the only field a reader sees before download)

```
Approximately 7,950 words; 8 tables, 3 figures. Code, per-call records,
execution plans, adjudication packets and re-derivation sidecars:
https://github.com/xavier-arosemena/roo-plus . Reports a pre-registered,
factor-isolated measurement of how the wording and layout of a mode list change
an autonomous coding agent's choice between committing to a mode and asking a
clarifying question.
```

## ACM classification (optional)

```
I.2.7   Natural Language Processing
H.5.2   User Interfaces
```

## Fields that a preprint leaves empty

| Field             | Value     | Why                                                                                                                                               |
| ----------------- | --------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Journal reference | _(empty)_ | No journal has accepted the paper; filling it now is a misstatement.                                                                              |
| DOI               | _(empty)_ | A preprint has no DOI of its own here; arXiv mints `10.48550/arXiv.YYMM.NNNNN` on submission. Do not paste the data DOI (Zenodo) into this field. |

## TO BE COMPLETED BY AUTHOR

| Item                                  | Note                                                                                                                                                                        |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| arXiv identifier (`arXiv:YYMM.NNNNN`) | Assigned by arXiv at submission; not yet known. Leave the citation placeholder in [`main.tex`](main.tex) / [`ZENODO.md`](ZENODO.md) until it resolves.                      |
| Endorsement code (if requested)       | arXiv gates some first submissions behind an endorsement for `cs.SE`. The form states whether one is needed; see `HANDOFF.md` Step 2.                                       |
| Data DOI                              | **`10.5281/zenodo.24932883`** — minted from the `paper-routing-benchmark-v1` release; verified to resolve. Recorded in [`main.tex`](main.tex) and [`ZENODO.md`](ZENODO.md). |
