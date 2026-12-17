# Assessment: Anthropic's capability index as a possible source for the pace part

*Status: ASSESSMENT, for John's ruling; nothing here changes the method or any figure. Written
2026-12-16 by a working session, after the ruling of 2026-12-16 on the intake queue's row
2026-12-16-04 (whether these scores are added to the record). The question is decided as part of
what replaces METR's series (amendment A24, the open question of a replacement, in
[the changelog](amendments.md)).*

**Read in full on 2026-12-16:**
[Anthropic's post of 2026-12-10](https://www.anthropic.com/research/acceleration-in-ai-capabilities);
the 45-page
[working paper behind it](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf),
appendices included, as extracted text; and the parts of two Anthropic documents that the paper
names as the source of its scores. The paper's charts are pictures, so values shown only as dots
were not read.

## 1. What the index measures and how it is built

The index is one number per AI model for how capable the model is overall, worked out from its
results on many tests at once. The paper calls it the Anthropic Epoch Capabilities Index (AECI):
Anthropic's version of an index first built by Epoch AI, a non-profit research group (page 2).
Anthropic computes it.
[Anthropic's risk update of December 2026](https://anthropic.com/dec-2026-aird-risk-update)
(section 6.2) says it is a statistical model fitted to 500 versions of 206 tests, which adds
Anthropic's internal results to Epoch's public data. Because of that, the update says the scores
are "not directly comparable to Epoch's public ECI leaderboard". The scale has no top, and only
differences carry meaning: the paper says the best score rose from 133 to 186 in two years.

## 2. Which models have published scores

The paper prints no table. It says its data are the scores as of 2026-12-04 behind
[Jared Kaplan's post of 2026-12-04](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier),
and that post's second chart carries the values below in its page source. Claude models are
dated by the month of internal release, OpenAI models by public release. The last column is the
job length in minutes already in `data/world_measures.csv`, with that row's date.

| Model (Anthropic's label) | Month | Score | Status | METR figure in the record |
|---|---|---|---|---|
| Claude 2 | 2023-07 | 117.0 | public | none |
| Claude 3 Opus | 2024-02 | 124.2 | public | 3.95 (2024-03-04) |
| 3.5 Sonnet | 2024-06 | 130.0 | public | 11.40 (2024-06-20) |
| 3.6 Sonnet | 2024-10 | 132.9 | public | 20.52 (2024-10-22) |
| 3.7 Sonnet | 2025-02 | 140.5 | public | 60.39 (2025-02-24) |
| Opus 4 | 2025-05 | 143.5 | public | 100.37 (2025-05-22) |
| Opus 4.1 (no thinking) | 2025-07 | 139.4 | public | 100.47 (2025-08-05), settings may differ |
| Sonnet 4.5 | 2025-09 | 148.0 | public | none |
| Opus 4.5 | 2025-11 | 151.8 | public | 292.99 (2025-11-24) |
| Opus 4.6 | 2026-01 | 157.6 | public | 718.81 (2026-02-05) |
| Mythos Preview | 2026-04 | 168.0 | public | 1,044.78 (2026-04-07), an earlier snapshot |
| Opus 4.7 | 2026-04 | 161.1 | public | none |
| Opus 4.8 | 2026-05 | 164.4 | public | none |
| Fable 5 | 2026-06 | 169.9 | public | none |
| Opus 5 | 2026-07 | 170.7 | public | none |
| Fable 5.1 | 2026-08 | 174.6 | public | none |
| Opus 5.5 | 2026-09 | 177.4 | public | none |
| Fable 5.2 | 2026-09 | 179.4 | public | none |
| Internal model Aug 2026 | 2026-08 | 175.8 | internal, unreleased | none |
| Internal model Sep 2026 | 2026-09 | 181.8 | internal, unreleased | none |
| Internal model Nov 2026 | 2026-11 | 186.3 | internal, unreleased | none |
| GPT-4 | 2023-06 | 120.2 | public (OpenAI) | 3.99 (2023-03-14) |
| GPT-4 Turbo | 2023-11 | 123.3 | public (OpenAI) | 3.73 (2024-04-09) |
| GPT-4o | 2024-05 | 127.3 | public (OpenAI) | 6.99 (2024-05-13) |
| o1-preview | 2024-09 | 134.4 | public (OpenAI) | 20.33 (2024-09-12) |
| o1 | 2024-12 | 142.5 | public (OpenAI) | 38.83 (2024-12-05) |
| o3 | 2025-04 | 148.8 | public (OpenAI) | 119.73 (2025-04-16) |
| GPT-5 | 2025-08 | 151.6 | public (OpenAI) | 203.01 (2025-08-07) |
| GPT-5.2 | 2025-12 | 156.4 | public (OpenAI) | 352.25 (2025-12-11) |
| GPT-5.4 | 2026-03 | 160.2 | public (OpenAI) | 341.74 (2026-03-05) |
| GPT-5.5 | 2026-04 | 162.6 | public (OpenAI) | none |
| GPT-5.6 Sol | 2026-07 | 165.8 | public (OpenAI) | none |
| GPT-6 Astra | 2026-09 | 173.6 | public (OpenAI) | none |
| GPT-6.2 Astra | 2026-11 | 176.4 | public (OpenAI) | none |

The paper's "Model 7" is its name for the newest internal model, and the paper puts the index at
about 186 today, so the 186.3 point is very probably Model 7. No Anthropic page read prints that
score beside that name.

## 3. Overlap with METR's series

An overlap exists. Sixteen models have both a score and a METR job length with no caveat: seven
Claude models from Claude 3 Opus to Opus 4.6, and nine OpenAI models from GPT-4 to GPT-5.4. Two
more pairs are doubtful, because the versions tested may differ (Opus 4.1 and Mythos Preview).
No later model has a METR figure in the record, which means that no internal model, and nothing
scoring above about 160, has a clean pair. A quick check by this session, not saved as a script:
across the sixteen pairs, about 5.0 points went with one doubling of the job length, and a
straight line accounts for 97% of the spread.

## 4. Is there an official conversion to task length?

No. The paper gives a rule of thumb: historically about 5 points went with one doubling of the
job length (pages 6 and 11). The rule comes from
[Epoch's notes on its public index](https://epoch.ai/data/eci-documentation/faq). The paper uses
it once, to picture a score of 300, and calls the result almost meaningless. Anthropic publishes
no figure in hours for any model. The figure of about 90 hours for Model 7 is the
[AI 2027 Tracker](https://ai2027tracker.com/)'s own estimate, from its own fit to eight Claude
models, and the site says so.

## 5. How often, in what form, and can it be recomputed?

Neither document states a schedule. The scores appear as charts in Anthropic's reports and
posts, and no data file was found. An outsider cannot recompute a score, because most inputs are
internal test results. Past scores also move: the risk update says its scores cannot be compared
with those in earlier Anthropic reports, and that its estimate of how much progress sped up went
from 2.02 times down to 1.57 and up to 2.17 while the data were being corrected (section 6.2.3).

## 6. What kind of source this is

It is a company scoring its own models, with its own tests, at settings it chooses. The record
already holds six Anthropic Institute rows of that kind beside the part on AI doing the
research, and they are shown and never scored
([the definition](singularity-entry-definition.md), section 2). The scores up to November 2026
are measurements. What the paper says about 2027 and 2028 (219 simulated paths, and the share
passing 300) is projection, and the paper says those shares are not probabilities.

## 7. Three options

The pace part reads only METR rows counted in minutes (`leg_a` in `scripts/site.py`), so rows
from another source cannot be scored by accident.

- **(a) Leave it out.** Nothing changes. For: the scores are revised, self-reported and cannot
  be recomputed. Against: the record stays silent on a widely cited pace figure.
- **(b) Add the scores as context rows, shown and never scored.** About 34 rows marked as the
  company's own scores on its scale of 2026-12-04. For: it matches how Anthropic's other
  self-reports are treated, and these are the only public numbers on unreleased models. Against:
  each refit makes the rows stale, so every set must be kept as a dated copy.
- **(c) Put it forward as the replacement for METR's series.** For: an overlap of sixteen
  models, and no top to the scale. Against: the definition measures the best public system, and
  the top two scores are for unreleased ones; the publisher is the company being measured;
  nobody else can recompute it; and Epoch's public index, independent and downloadable, was
  already proposed on 2026-11-11.
  [METR's update of 2026-11-20](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)
  also reports job lengths again, on a harder set of tasks, for fifteen public models.

**Recommendation: (b), and not (c).** The index is useful evidence about pace, but it fails
what a scored source needs: independence, public models and reproducibility. Confidence that it
should not be the replacement is high. Confidence that showing it beats leaving it out is
moderate, because the upkeep is real.

## 8. What could not be verified

- That 186.3 is Model 7, and which internal model the other two internal points are. The AI
  2027 Tracker's table says Models 2, 4 and 7, and lists scores for Models 5 and 6 that were
  not found on any Anthropic page read.
- Three names: Anthropic's chart says Fable 5, 5.1 and 5.2 where the AI 2027 Tracker says
  Mythos 5, 5.1 and 5.2 for the same scores.
- That "3.6 Sonnet" is the record's Claude 3.5 Sonnet of October 2024 (the month matches).
- Exact days: the chart gives months, and Claude dates are internal release dates.
- The risk update's slightly later scores, which appear only as dots on its chart; that
  update was read for the index, not in full.
- The paper's statement that today's best public model manages about a week of human work: the
  METR update it links was not found to say so.
- The intake row and its ruling, which are on a branch not yet merged.
- Whether METR's new task set comes with a results file. That needs its own look before the
  question of a replacement is decided.
