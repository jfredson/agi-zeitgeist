# Methodology, version 2

Date: 2026-09-30
Supersedes: the method sections of `docs/2026-09-30-kickoff.md`. Reasons for every change are in `docs/amendments.md` under the 2026-09-30 entry.
Status: in force. Any change is a dated entry in `docs/amendments.md`. This line said "frozen
for the seed phase" until 2026-12-20; full collection, which the seed phase led up to
(section 12), landed on 2026-10-17 (A32, item 3), and the document has been changed by amendment
many times since, so "frozen" no longer described it. Amendment A53 (2026-12-20)
rewrote sections 0 and 1, set aside section 7 and the parts of sections 5 and 6 that were
never started, and added short notes in sections 2, 3, 4, 8, 11 and 12 where they lean on what was
set aside.

## 0. What the project asks

*(Rewritten under amendment A53. The earlier section 0, added under amendment A31 on
2026-10-19, is kept below as the first of the project's two ways in. Its wording is unchanged
except its last sentence, which pointed to "the forums of the streams below" and now points to
sections 4 and 6.)*

The AGI Zeitgeist follows one general question, which can be asked three ways: are we in the
singularity, has artificial general intelligence (AGI: AI that can do most of the thinking work a
person can) arrived, and when will artificial superintelligence arrive? In my account of the project on
2026-12-10 (`timeassembler/docs/audits/agi-zeitgeist/johns-account-2026-12-10.md` in the TimeAssembler repository), these are "different framings of the same general question."

It comes at that question two ways.

**First, what people are saying.** In my words: "Because this is a difficult question
to answer methodologically, I opted to instead form it around measuring public and
industry-leading sentiment on the topic." Amendment A31, my earlier ruling, set out the two voices
the record follows. Public opinion is read through the opinion polls and surveys beside the two
voices (section 4), and is not a voice of its own.

My ruling of 2026-10-19, in my words: "The goal is to make a tracker of the Zeitgeist
around AGI and the Singularity. We need to track both the traditional academics who have been
talking about this for decades as well as the new industry leaders who are actually making it
happen but tend to run way out in front of their skis with their predictions. Both of these are
valuable for the Zeitgeist though."

So the tracker follows two voices of one zeitgeist, and scores neither:

- **The academics and long-time thinkers:** the members of the frozen expert panel (amendment
  A18) who don't run AI companies and are not tagged as builders, read through their coded
  statements (`data/statements.csv`). Two of them, Daniel Kokotajlo and Leopold Aschenbrenner,
  worked at OpenAI earlier in their careers (my ruling, 2026-10-20).
- **The industry's leaders:** the fifteen figureheads of the companies building it (amendment
  A30), read through their dated predictions (`data/claims/`, the claims page). Twelve of them
  are also on the panel, where the frontier-voices chart draws them apart from the rest.

The site shows what each voice says now, how far apart the two are, and how both have moved.
Around them sit the surveys of AI researchers, the opinion polls, the forecasting markets and the
one forum trial (sections 4 and 6).

**Second, a direct attempt at an answer.** In my words: "I think it is also important to try to
develop some kind of genuine methodology to answer these questions and the larger questions of
AI involvement in human society and the bigger civilization that will arise out of that merger."
So far that attempt is the singularity test (`docs/singularity-entry-definition.md`, adopted
2026-10-08, amendment A19). It measures the world rather than what anyone says about it: four
parts (pace, forecasts, AI doing the improving, the economy), each with a line frozen before any
score was read, and the test is met only when all four are past their lines at once and stay
there. Since 2026-12-20 the pace part is scored from [Epoch AI](https://epoch.ai/)'s
[Capabilities Index](https://epoch.ai/eci), read on [METR](https://metr.org/)'s job-length scale
(how long a task, in an expert's working time, the best AI system finishes half the time) at a
frozen 4.75 index points per doubling. METR's combined set of old and new tasks
([METR's capability update of 2026-11-20](https://metr.org/blog/2026-11-20-q4-2026-capability-update/))
is shown beside it as a check and never scored (my ruling of 2026-12-20, amendment A52). Beside the test, kept apart and not part
of it, is a line for AGI itself (`docs/agi-line-definition.md`, amendment A51).

**What it is for.** In my words, the project "is meant to be an important pillar of the
[Sentient Horizons](https://sentient-horizons.com/) project tracking development in the AI
sector and how it impacts our larger philosophy that we are developing at Sentient Horizons."

## 1. What the project measures, and what was set aside

*(Rewritten under amendment A53. Until then this section described four streams of
evidence built to test one story; that text is in the history of this file, and the reasons for
the change are below.)*

The record has three kinds of material, each kept in its own unit and never pooled:

| kind | who or what | unit | where |
|---|---|---|---|
| the two voices | the expert panel (section 3) and the industry's leaders (amendment A30) | one public statement; one dated prediction | `data/statements.csv`, `data/claims/` |
| around the voices | surveys of AI researchers, opinion polls, forecasting markets (section 4), one forum trial (section 6) | one survey item, poll result or market reading; one forum post | `data/aggregates.csv`, `data/vanguard/` |
| the world | the readings the singularity test and the AGI line are scored from | one dated measure | `data/world_measures.csv` |

**What was set aside, and why.** The method was first written, on 2026-09-30, to test one story:
that the leading public question about AGI moved from *whether* it is possible (2005 to 2015), to
*when* it arrives (2016 to 2022), to *whether today's systems are already close or improving
themselves* (2023 onward). It was to be tested in four streams of evidence: named experts (E),
population surveys (P), a sample of national newspapers (M) and online forums (F), with tests
written in advance in section 7.

That story is set aside as the project's question, and so are the tests of section 7. Three
reasons:

1. **It is not the question my account of the project names.** My account of 2026-12-10 names one
   question in three framings (section 0), and does not mention the whether, when, now story. A review of the
   project's documents against that account, the same day (the first sitting of my Drift Review
   on this project, `timeassembler/docs/audits/agi-zeitgeist/sittings/2026-12-10.md`), found that the method still framed the project around a story the account
   leaves out.
2. **The tests were never run, and two of the three could not be.** Two of the four streams
   never started: no newspaper was sampled (stream M), and no forum was sampled beyond one trial
   on r/singularity (stream F). Tests T-M and T-F need those samples. Test T-P, on the surveys,
   was never run either.
3. **Building the missing streams would be a large piece of work for a question the project no
   longer asks.** Stream M alone called for about 50 coded articles for each outlet in each
   three-year period, after an audit of each archive.

The choice was between marking the story "planned, not under way" and setting it aside. It is set
aside, because "planned" would promise work that nothing is scheduled to do. I ruled on
2026-12-20, in my words: "Drop it." Setting it aside is not a finding that the story
is false: the tests were never run, so the record says nothing either way.

**What was kept.** The expert panel (stream E, section 3) and the surveys and polls (stream P,
section 4) carry on, as the voices and what sits around them. The one forum trial, the vanguard
pilot on r/singularity, stays as it is, captioned as one forum and not the public. Every
statement is still coded for the question it raises (`frame_primary` and `frames_present`,
section 2), so the record can still show how the argument has moved, as a description and not as
a test. Section 7's distinction is kept with the codes: "what do we do about demonstrated
capabilities" (frames `consequences`, `governance`) is a broader question than "can systems
already improve themselves" (`self_improvement` with `si_*` targets), and a statement about the
first says nothing about the second. The text of sections 5, 6 and 7 as first written is kept in the history of this file
(this file at the commit before amendment A53).

## 2. Coding scheme (applies to the panel's statements; survey items are mapped where the wording allows)

One row per coded unit. Fields in addition to source, date, date precision, quote, retrieval date and coder:

| field | values | rule |
|---|---|---|
| target_capability | `conversation` (passes as human in conversation), `narrow_task`, `broad_competence` (most economically valuable work), `superintelligence` (exceeds humans broadly), `si_assist` (AI helps humans build AI), `si_research` (AI does parts of AI research on its own), `si_modify` (AI changes its own code or weights), `si_sustained` (successive improvements with little human involvement), `none` | which capability the unit is about; `none` when no capability is claimed |
| frame_primary | `possibility`, `timeline`, `capability_now`, `self_improvement`, `definition`, `consequences`, `governance`, `other_concern` | the question the unit leads with |
| frames_present | any of the above, semicolon separated | every question raised, so presence is coded apart from the answer |
| concern_tag | `jobs`, `reliability`, `privacy`, `bias`, `misinformation`, `military`, `consciousness`, `ownership`, `other`, blank | required when `other_concern` is present |
| endorsement | `accepts`, `rejects`, `uncertain`, `conditional`, `unexpressed` | whether the speaker endorses the proposition that the target capability will exist (or exists); `unexpressed` when the unit discusses it without taking a position. Silence is never coded as acceptance |
| present_capability | `demonstrated`, `claimed`, `disputed`, `hypothetical`, `na` | the speaker's view of whether the capability exists now |
| timeline_type | `point_year`, `range`, `prob_by_year`, `qualitative`, `none` | as in version 1 |
| timeline_year, timeline_year_high, timeline_prob, timeline_text | as in version 1 | probability only when the source gives one; "soon" stays text |
| consequence_type | `existential`, `economic`, `social`, `mixed`, `unspecified` | the kind of consequence the unit expects |
| consequence_valence | `beneficial`, `harmful`, `mixed`, `unspecified` | |
| affect | `enthusiasm`, `fear`, `resignation`, `neutral`, `mixed`, `unexpressed` | emotional posture, coded only from explicit cues |
| agency | `can_influence`, `cannot_influence`, `unexpressed` | whether the speaker thinks the outcome can be shaped |
| elicitation | `unprompted`, `interview`, `survey`, `quoted` | how the statement came about; a quoted claim inside an article is coded as its own unit with `quoted` |
| definition_note | free text | what the speaker means by AGI if they say |
| coding_confidence | `high`, `medium`, `low` | |
| ambiguous | `yes`, blank | kept as a code, never resolved by guessing |

Derived at render, never stored: proximity (distant: more than 30 years or never; medium: 10 to 30; near: under 10; present: `capability_now` with `demonstrated` or `claimed`).

Coding rules: code what was said, not what the speaker is known for. Require explicit endorsement before assigning a belief. An article about regulation does not establish that its author accepts feasibility. When a unit gives both a date and a hedge, record both. Secondhand reports are `coding_confidence: low` until replaced by the primary source.

## 3. Stream E: named experts

Three tiers (amendment A13).

Core panel, about 25 people, fully traced. Eligibility (position-independent, datable): at least one public statement on AGI possibility or timing dated 2017 or earlier; at least one dated 2024 or later; named in at least three distinct national-outlet pieces about AI futures dated 2017 or earlier. A piece the person wrote or co-wrote counts toward the three, but for at most one of them (A14). A piece counts when the person is named anywhere in its text and its headline or abstract shows the piece is about where AI is going (A16). Co-written statements count for the earliest and latest tests when the person is a named author (A14). Minimum quotas: six sustained skeptics or critics (statements dated 2017 or earlier reject or doubt AGI within decades; A14); three based outside the United States and United Kingdom at the time of their pre-2017 statements; two philosophers or cognitive scientists; three with frontier-lab ties (recorded, not screened out; time-varying, so the tag applies if true at the time of any statement in the record, with dates in the justification; A14). `philosopher` means the person's primary role (A14). Candidates and the evidence for each criterion and quota go in `docs/panel-verification-2026-10.md`. The panel is frozen by me before full collection; later changes need an amendment entry.

2020s cohort, ten to fifteen people (ten to twelve until 2026-12-16, amendment A47; ten to fourteen until 2026-12-17, amendment A50) prominent on AGI timelines only since 2020 with no public AGI timeline statement before 2018 and at least one dated 2024 or later, fully traced, reported as its own series. National-outlet prominence is recorded for the cohort as information only (A14).

Wide list, as many names as the rule yields (A14; 184 at 2026-10-01), built by an enumerable rule: every person with a dated prediction in the public MIRI/AI Impacts timeline-predictions dataset, every person on the TIME100 AI lists 2023 to 2025, and every person quoted on AGI timelines in the stream M sample (never drawn: stream M is set aside under A53), de-duplicated against the other tiers. Light capture only: one qualifying statement per person per era (2005 to 2015, 2016 to 2022, 2023 onward) found by a fixed query logged in the search log, with `tier: wide` on the row. Used for composition and balance checks across eras, never for within-person claims.

`speakers.csv` gains a `tier` field (`core`, `cohort_2020s`, `wide`) and quota tags (`skeptic`, `non_us_uk`, `philosopher`, `frontier_lab`), each with a one-line justification and a dated source.

Collection: year-by-year search per person from first statement to present, queries logged in `data/search_log.csv`. Years with no statement found are logged as rows, so quiet years are visible. Where a person made more than ten qualifying statements in a year (counted by passage: each distinct passage of one essay, talk or interview is its own statement, which is how the whole record counts; decided 2026-10-18, see amendment A28), all timeline-bearing statements are kept, and so are all statements that bear on the "now" question (a `self_improvement` frame, or `present_capability` coded `claimed` or `demonstrated`; amendment A26, 2026-10-17, reworded by amendment A34, 2026-10-24); the rest are sampled at a fixed interval, logged. Within-person change (the same person's codes over time) is reported separately from composition change (who is speaking in a given year).

Benchmarks alongside the panel: the AI Impacts expert surveys (2016, 2022, 2023), Müller and Bostrom 2014, Pew's 2025 expert sample, with question framing and respondent composition recorded before any comparison.

## 4. Stream P: population beliefs

One row per survey item in `data/surveys.csv`: survey, fieldwork dates (publication date separate), population, sample size, mode, exact wording, construct label (`concern`, `feasibility`, `timeline`, `impact`, `capability_expectation`), target capability where the wording names one, result, source link, comparability notes.

Backbone series and anchors: Pew/Smithsonian 2010 (81% of US adults expected a computer that converses indistinguishably from a human by 2050) and 2014; Monmouth 2015 and 2023; Zhang and Dafoe 2018 (GovAI, high-level machine intelligence timelines and governance); Pew's concerned-versus-excited series 2021 onward; Pew 2025 public-versus-expert comparison (parallel questions; it was the model for section 7, now set aside); Eurobarometer 2012, 2014, 2017 (multi-country, robots); Lloyd's Register Foundation World Risk Poll 2019, 2021, 2023; YouGov 2023 onward; Gallup; Ipsos AI Monitor with its own caveat that several national samples skew urban and educated.

Stated gap: no continuous, comparable population series on AGI exists for 2005 to 2015. The essay says so.

## 5. Stream M: published argument (set aside)

Set aside under amendment A53, with the tests of section 7 it was built for. It was a
seeded sample of news and opinion pieces from national outlets with public archives, and it was
never started. Its design is in the history of this file.

## 6. Stream F: specialist discourse

The full stream, a seeded sample of posts and comments from five online communities, is set aside
under amendment A53, with the tests of section 7 it was built for. It was never
started; its design is in the history of this file. What remains is the one trial below.

Vanguard sub-series (accepted 2026-10-02, `docs/amendments/2026-10-02-vanguard-stream.md`): selected AI-enthusiast venues (r/singularity, r/accelerate, r/artificial, to be confirmed by a published venue inventory), sampled with this stream's design, coded claim by claim, reported as shares in its own figure, never pooled with this stream's other venues, captioned "not representative of participants or the public"; an event-by-event comparison with skeptic venues starts when one exists.

*(The full stream's design, kept here because the trial above is "sampled with this stream's design".)* Coverage audit first: for each community, posts and comments per month in the archive against any independent count (Gaffney and Matias 2018 documents gaps in an earlier Reddit corpus). Arctic Shift's capture change in November 2023, after which score fields were re-captured at 36 hours, is marked as a measurement break.

Prevalence sample: per community and quarter, a seeded random sample of posts and, independently, of comments, drawn without regard to score, inclusion probabilities recorded. Rewarded sample: the top 20 posts by score per quarter, kept as a separate series labeled "what the community rewarded". Reports include account concentration (share of sampled units from the ten most prolific accounts) and a stable-account subset (accounts active in both halves of the period) to separate changed speech from membership turnover.

## 7. Preregistered tests of the whether, when, now story (set aside)

Set aside under amendment A53; the reasons are in section 1. The tests (T-F for forums,
T-M for newspapers, T-P for surveys, each with a written failure condition) were never run, so the
record makes no finding on the story either way. Their wording is in the history of this file.

## 8. Retrieval vocabulary

*(Built for the samples of sections 5 and 6, which are set aside under amendment A53. Kept for the record; nothing now depends on it.)*

Built from a pilot: random units from each era are read and every expression for the concept listed. Starting list: thinking machines, strong AI, human-level AI, human-level machine intelligence, machine intelligence, intelligence explosion, technological singularity, the singularity (AI sense, disambiguated by context), Skynet, robot uprising, artificial general intelligence, AGI, superintelligence, ASI, takeoff, recursive self-improvement, self-improving AI, alignment (AI sense), doom, p(doom), timelines (AI sense), feel the AGI, AI slop. Version frozen before the main pull; precision and recall measured per era on a held-out sample; any revision reruns all years.

Vocabulary ledger (`data/vocabulary.csv`): per term, earliest verified occurrence in each corpus with the corpus's coverage limits stated, and the first month it exceeded a stated share of r/singularity comments, published with numerator, denominator, distinct-account count and single-thread share, under a minimum of 500 comments in the month and a persistence rule of three consecutive months.

## 9. Attention series (context only)

Shown separately, each normalized within itself; never combined into an index. Wikipedia monthly page views for the AGI, Technological singularity, Superintelligence, Existential risk from AI and AI takeover articles from 2015-07, with 2007-12 to 2015-06 legacy counts shown as a separate series because counting methods differ; titles and redirects documented. Google Trends with geography, query or topic, category, window and export date recorded, early zeros noted as low volume. GDELT optional, used only if a retrieval pilot reproduces a historical count for the exact query. Google Books Ngram appears only in the vocabulary appendix, unsmoothed, corpus version recorded.

## 10. Reliability and reproducibility

**How coding is checked, as it is actually done (rewritten 2026-12-10, amendment A40).** This is
a one-person project, and no human codes anything in the record. Two kinds of material are coded,
and they are checked in different ways.

- **The panel's statements** (stream E, `data/statements.csv`, 966 rows on 2026-12-10) are found
  and coded by Claude, an AI model made by Anthropic, under the codebook's written rules; the
  `coder` field names the run. The rows taken in through tip intake, the weekly reading and the
  video search (amendments A29, A32 and A35) are coded a second time, blind, by a separate session
  of the same model, with every disagreement written in the row's notes: 170 of the 966 rows carry
  such a note on 2026-12-10. The rows of the full collection of October 2026 were coded once. The
  three-model check planned for them (amendment A28, item 5) was deferred on 2026-10-12 and has not
  been run. The seed phase's human check (A14, ruling 13: 30 statements for me to code blind, in
  `data/double-coding/`) was set up and never coded, so the pass check of section 12 was not met.
  A second coding by the same model shares that model's blind spots, so for most of the panel's
  rows the only check is that the rules are written down and every row quotes its words.
- **The forum posts** (the vanguard pilot of stream F, `data/vanguard/`) are coded by three AI
  models from different companies (Anthropic, Google and OpenAI), each without seeing the others'
  codes. The final code for each field is the one at least two of them agree on; where none
  agree, it is marked unresolved. Agreement between each pair is published, and any field the
  models cannot code consistently is left out of the figures and listed as unreliable. Models from
  different companies can still share blind spots.

These are disclosed limitations, and they replace the two-person double-coding described below
wherever the two conflict.

A stratified subset of every coded stream is double-coded with dates and identities hidden where practical; disagreements and per-category agreement are published. Automated coding, if used, is validated separately by era and by source. Published with the data: sampling frames, queries, code, random seeds, source versions, retrieval dates, document identifiers, exclusions, coverage and missingness audits, and snapshots with checksums where the source permits. The README states, per table, whether a reader can reproduce it from public pages or needs the archived microdata.

## 11. Charts (final set decided after the seed)

Each chart carries its stream letter and unit in the title. *(Stream M's candidates, and the comparison of F with M, went with section 5, set aside under amendment A53.)* Candidates: panel members' timeline estimates over time against survey medians (E and P); endorsement and affect mix over time in E; attention series as a context strip under the others.

## 12. Seed phase under version 2

*(A record of the seed phase. The public streams it names were begun only as the one forum trial of section 6; the rest is set aside under A53.)* Same five people (Kurzweil, Hinton, LeCun, Marcus, Altman); collected rows are kept and recoded under section 2, not mapped from the old stance code. Panel verification collects the three-piece prominence evidence from section 3. Pass check before scaling: at least 60 statements with working sources across the five; double-coding of two speakers agrees on `frame_primary`, `endorsement` and `target_capability` at least 80% of the time; codes spread across more than one bucket. Public streams begin with the coverage audits (section 6) and the vocabulary pilot (section 8), both of which must finish before any prevalence sample is drawn.
