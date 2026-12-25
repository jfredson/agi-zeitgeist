# AGI Zeitgeist Tracker

The AGI Zeitgeist follows one question, which can be asked three ways: are we in the
singularity, has artificial general intelligence (AGI: AI that can do most of the thinking work
a person can) arrived, and when will artificial superintelligence (AI that does that work far
better than any person) arrive? In my words, these are "different framings of the same general
question."

The project comes at it two ways.

1. **What people are saying.** In my words: "Because this is a difficult question to
   answer methodologically, I opted to instead form it around measuring public and
   industry-leading sentiment on the topic." The record follows two voices of one zeitgeist, set out in an
   earlier ruling of mine (amendment A31), and scores neither: the academics and long-time
   thinkers on a fixed expert panel, read through their dated statements, and the leaders of the
   companies building AI, read through their dated predictions on the claims ledger (one record
   per prediction, with the year it falls due and, once that year comes, its verdict). Around them sit surveys of AI researchers, opinion polls,
   forecasting markets and one online forum. Public opinion is read through those polls and
   surveys beside the two voices, and is not a voice of its own. (Section 0 of the method, amendment A31.)
2. **A direct attempt at an answer.** I also think it is "important to try to develop some kind
   of genuine methodology to answer these questions and the larger questions of AI involvement
   in human society and the bigger civilization that will arise out of that merger." So far
   that attempt is the singularity test: four parts
   (the pace of AI progress, whether forecasts still work, how much of AI's own improvement AI
   does, and the growth of the world economy), each with a threshold set before any score was
   read, and the test met only when all four are past their thresholds at once and stay there.
   Beside it, kept apart and not part of the test, is a separate threshold for AGI itself
   (amendment A51).

Every row of the record links to where it came from, every search that produced a row is
logged, and the rules are written down, so anyone can check the record or extend it.

The project is meant to be, in my words, "an important pillar of the
[Sentient Horizons](https://sentient-horizons.com/) project tracking development in the AI
sector and how it impacts our larger philosophy that we are developing at Sentient Horizons."

**What the project no longer sets out to test.** The project began, on 2026-09-30, around a
different question: whether the main public argument moved from *whether* AGI is possible, to
*when* it arrives, to *whether today's systems are already close or improving themselves*. That
story, and the tests written in advance to check it, were set aside on 2026-12-20
(amendment A53). The tests were never run, so the record makes no finding on the
story either way. Two of the method's four streams of evidence were built mainly to run those
tests, and neither was ever started: a sample of national newspapers, and online forums beyond one
trial on [r/singularity](https://www.reddit.com/r/singularity/). Both were set aside with the
tests. The story was set aside rather than marked as planned, because nothing is scheduled to
do that work, and because my account of the project does not name it. The other two streams carry on as part of the first way in above: the expert panel, and the
surveys and polls. The panel's statements are still coded for which question each one raises,
so the record can still show how the argument has moved, but the project no longer claims to
test that story. The reasons, and what
was kept, are in section 1 of the method.

**Live page:** https://agizeitgeist.com (the data, the documents and the singularity
status, rebuilt from this repository). Its headline is the average, over the parts of the
singularity test that can be measured, of how far each is toward its line, with the slowest part
named, a sentence on when each part crosses on current trends, and the verdict under that
(ruled 2026-10-17, amendment A25; the proposal is `docs/headline-proposal-2026-10-17.md`);
`site/status.json` carries it as `headline`, `headline_label`, `average_share`,
`crossing_sentence`, `crossings` and `parts_past_half`.

**Where it stands.** The live page at https://agizeitgeist.com is rebuilt from this repository
at every change, so its counts and the singularity status are current there. Every change to the
method, the panel or the codes is a dated entry in `docs/amendments.md`, the place to see what
has changed and when. (This paragraph replaced a dated status summary on 2026-12-10, because that
summary, last written on 2026-10-19, had fallen seven weeks behind the record.)

## What's here

| path | what it is |
|---|---|
| `data/speakers.csv` | one row per person, survey, market, pollster or institution |
| `data/statements.csv` | one row per public statement, with a verbatim quote, link and codes |
| `data/aggregates.csv` | survey results, prediction market readings and poll results |
| `data/events.csv` | dated events (open letters, government actions, reports) for chart labels |
| `data/ai_results.csv` | results on famous problems made mainly by AI, with how far outsiders have checked each; shown on the claims page and never scored (amendment A57) |
| `data/world_measures.csv` | world measures, kept apart from belief: capability readings, company self-reports of AI-done work, and world output growth ([World Bank](https://www.worldbank.org/)), for the singularity-entry definition. For the pace part, the capability readings are [Epoch AI](https://epoch.ai/)'s [Capabilities Index](https://epoch.ai/eci), which scores the part from 2026-12-20 (amendment A52), read on [METR](https://metr.org/)'s job-length scale (how long a task, in an expert's working time, the best AI system finishes half the time) at a frozen 4.75 index points per doubling, with dated copies of Epoch's table in `data/epoch-eci/`; METR's combined set of old and new tasks ([METR's capability update of 2026-11-20](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)) is shown beside it as a check and never scored; METR's earlier time-horizon series scores the windows up to 2026-02-05 |
| `data/search_log.csv` | every search run to build the record, and what it found; the weekly reading's searches carry ids starting `reading-` |
| `data/readings/` | one file per run of the weekly reading (`YYYY-MM-DD.json`), never edited: what was searched, what was found, one verdict per source |
| `data/claims/` | the claims ledger (amendments A27 and A30): one file per dated prediction by one of the industry's fifteen figureheads (twelve on the panel, three on the ledger-only list), with the words, the source, the test, the due year and the verdict; method in `docs/claims-ledger-method.md` |
| `docs/methodology-v2.md` | the method (version 2, 2026-09-30; its opening sections rewritten by amendment A53, 2026-12-20): what the project asks and the two ways it comes at it, the coding scheme, the panel rule; the newspaper stream, the wider forum stream and the tests of the whether, when, now story are set aside, and their text is in the file's history |
| `docs/methodology.md` | pointer to version 2, plus details carried over from version 1 |
| `docs/codebook.md` | how each statement is coded under version 2, with decision rules and examples |
| `docs/reviews/` | the two outside reviews behind version 2 |
| `docs/panel-verification-2026-10.md` | evidence for each panel candidate, for my freeze decision |
| `docs/amendments.md` | dated changes to the panel or the codes |
| `docs/2026-09-30-kickoff.md` | the original plan |
| `docs/singularity-entry-definition.md` | adopted 2026-10-08: the four-leg measurable definition of entering the singularity (pace, forecasts, AI doing the improving, the economy), with gauges and a mark |
| `docs/singularity-entry-thresholds.json` | the frozen values the page scores from; any change is an amendment |
| `docs/singularity-entry-definition-draft-2026-10-07.md` | the three-leg draft the definition grew from, kept unchanged |
| `docs/weekly-reading.md` | the weekly reading (2026-10-16): how the four gauges, every institution in the record and the events list are checked against the week's news; it may append rows and flag, never change what is scored |
| `docs/tip-intake.md` | tip intake (ruled 2026-10-18, amendment A29): how a panel statement I come across enters the record; since 2026-10-21 (A32) every tip counts at once, marked "added from a tip", and every panel member is searched weekly |
| `docs/intake/` | the intake queue (ruled 2026-12-16, amendment A44): a source I send in with a cue is captured as one row of `queue.csv`, and a weekly sitting by a session routes it to the procedure that covers it; a row waits for me only when it raises a question that is mine |
| `docs/panel-watch/` | draft social notes on panel statements, beside the rows they cite; Claude drafts, I post |
| `sources/manifest.csv` | archived primary sources (address, dates, checksum); the archived files themselves stay on the maintainer's machine and are not in the repository |
| `docs/leg-c-second-source-2026-10.md` | reading note (2026-10-17): the ICLR 2026 AI-disclosure audit, read as a candidate outside-the-company measure for leg C; found to be context, not a second source |
| `docs/headline-proposal-2026-10-17.md` | the headline proposal (2026-10-17): the three forms and what each showed that day; ruled as the count that afternoon and revised to the average with a crossing sentence that evening (amendment A25) |
| `docs/leg-c-second-source-2026-10-17.md` | reading note (2026-10-17): the wider search for a leg C second source (venue disclosure statistics, researcher surveys, independent measurements); 26 candidates judged, none qualifies, no row added; three near misses and the questions they raise are set out for me |
| `docs/leg-c-second-source-2026-11-14.md` | reading note (2026-11-14): what appeared since the search of 2026-10-17 (METR's outside assessment of Anthropic's speed-up, Epoch's explorer of AI use in research, ICLR 2027's required AI-use section, an expert forecasting panel, a forecasting company's register); seven candidates judged, none qualifies, no row added |
| `docs/weekly-reading-prompt.md` | the standalone instruction a fresh session follows to run the reading |
| `docs/claims-ledger-method.md` | the claims ledger's method (2026-10-17): the record layout, the admission rule, the five status words, what counts as a hit, the due-year rule, restatements, the rate and its guards, and what the ledger never touches |
| `docs/claims-ledger-proposal-2026-10-17.md` | the proposal the ledger was adopted from (amendment A27), with its decisions and my rulings; the seed list of 79 claims is in `docs/claims-ledger-seed-2026-10-17.md` |
| `data/added_searches.csv` | searches added because the regular searches missed a tip; each is run for every panel member from the next weekly reading, and only ever added (A32, John's ruling of 2026-10-21) |
| `scripts/panel_status.py` | the weekly reading's two checks (A32): the date through which every panel member has been searched, anyone overdue, and how tips are spread across people |
| `scripts/validate.py` | checks every row: codes, dates, sources, links between files, every reading record in `data/readings/` and every claim file in `data/claims/` |
| `scripts/charts.py` | builds the charts from the CSV files |
| `scripts/site.py` | builds `site/index.html` (public copy written under the public-writing rule: no project language, every idea built from scratch; see the Sentient Horizons design standard, section 1a), the leg A to D figures, `site/status.json`, the pages on how the site works (`pages/*.md` to `site/method/`, via pandoc; since 2026-12-11 the working documents in `docs/` stay in the repository and are not published, and `worker/index.js` forwards their old addresses), the data copies (`site/data/`) and `site/sitemap.xml`, the list of every page the build made (added 2026-10-31; `site/robots.txt` names it) |
| `site/` | the static site; serve locally with `python3 -m http.server 8765 --directory site` |
| `wrangler.jsonc`, `worker/` | how the site is published: a Cloudflare Worker serving `site/` at agizeitgeist.com (`npx wrangler deploy`) |

## How to cite

> Fredrickson, J. A. (2026). *AGI Zeitgeist Tracker* [dataset]. Version of
> <commit date>, commit <short hash>. https://agizeitgeist.com

Cite a specific commit: the data changes as rows are added, and a commit pins the
version you used. To cite a single statement, give its `statement_id`
(e.g. `hinton-2023-02`) along with the commit.

**License.** The data in `data/` is under Creative Commons Attribution 4.0 (CC BY 4.0,
see [`LICENSE-DATA`](LICENSE-DATA)): reuse it freely, with credit. The scripts in
`scripts/`, which also build the site, are under the MIT license (see [`LICENSE`](LICENSE));
the site's text, like the data, is under CC BY 4.0. When you reuse the
data, cite it as above, with the commit you used and a link to the license, and please
credit it as: *AGI Zeitgeist Tracker*, by John Andrew Fredrickson, a Sentient Horizons
project, https://agizeitgeist.com/ (CC BY 4.0).

## How to add a row

1. Read `docs/methodology-v2.md` (especially section 3) and `docs/codebook.md`.
2. Log your search first: add a row to `data/search_log.csv` with the exact query,
   where you searched, and the date.
3. Add the statement to `data/statements.csv`:
   - `statement_id` is `<speaker_id>-<year>-<NN>`, numbered in date order (three digits once a person's year
     passes 99 rows, as Altman's 2026 did on 2026-12-13).
   - The quote is verbatim, 60 words or fewer, from the linked source.
   - Code the version 2 fields (target capability, frames, endorsement, affect, agency
     and the rest) and the timeline fields as the codebook says. Endorsement needs a
     `basis: "..."` note quoting the words that carry it; without them it is `unexpressed`.
   - If you only found someone else's report of the statement, tag `notes` with
     `secondhand` and set `coding_confidence` to `low`.
   - Put your name in `coder` (add it to `CODERS` in `scripts/validate.py`).
4. Go back to the search log row and fill `what_found` with the new statement id.
5. Run the checks and fix anything they report:

   ```
   python3 scripts/validate.py
   ```

6. New people can't be added without a dated entry in `docs/amendments.md`
   saying why: the panel is fixed so that it can't drift toward any expected answer.

## Building the charts and the site

```
python3 -m venv .venv && .venv/bin/pip install matplotlib
.venv/bin/python scripts/charts.py
.venv/bin/python scripts/vanguard_figure.py
.venv/bin/python scripts/site.py        # needs pandoc on the path
npx wrangler deploy                      # publishes site/ to agizeitgeist.com by hand;
                                         # every push to main also deploys through .github/workflows/deploy.yml
```
