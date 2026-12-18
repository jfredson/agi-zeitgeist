# Panel review, December 2026

Written 2026-12-16. Status: **REVIEW, for John's rulings; nothing here changes the panel until he
rules and an amendment records it.** No data file and no script was changed to write it.

## 1. What a review decides, and under which rules

The panel was frozen on 2026-10-06 (amendment A18, the freeze): 25 people in the core, 12 in the
2020s cohort and 308 names on a wide list, and "any later addition, removal or tag change needs
its own amendment entry". Amendment A42 (the twice-yearly review, 2026-12-11) says a review "reads
the candidates list and decides, by amendment, whether anyone joins or leaves", in January and
July. John ruled on 2026-12-16 that the first review is held now, so nothing is left for January
2027. The tests are the ones in `docs/methodology-v2.md` section 3, as the October check applied
them (`docs/panel-verification-2026-10.md`). For the core: a public statement on whether or when
AGI arrives dated 2017 or earlier, one dated 2024 or later, and three national-outlet pieces
about AI's future from 2017 or earlier that name the person. For the 2020s cohort, "ten to
twelve people": "no public AGI timeline statement before 2018 and at least one dated 2024 or
later"; newspaper prominence is "information only" (amendment A14, the eligibility rulings). Two
readings from the freeze matter here. A statement on whether AGI arrives, with no date, counts as
the 2024-or-later statement (A18, the Mensch reading). And a piece written jointly counts only
for its lead author, or for a section one author signs (amendment A37, the lead-author rule).

**What joining costs.** A member is traced year by year. The October collection logged 25 to 171
searches for each cohort member (median 59) and kept 5 to 39 statements each (median 10), counted
from `data/search_log.csv` and `data/statements.csv` up to 2026-10-17. After that the person is
searched every week (`docs/weekly-reading.md`, part 4: five to seven searches a person). The
cohort is already at twelve, the top of its range, so any addition also needs the range changed
in the same amendment. Sayash Kapoor was left out in October partly because "the cohort would
exceed 12".

## 2. The six candidates

"None found" means the searches named in section 7 found nothing; it is not proof.

### Jack Clark

[Co-founder of Anthropic and its head of public benefit](https://www.anthropic.com/events/the-anthropic-dialogues-the-year-ahead);
at OpenAI from 2016 to 2020 and before that a technology journalist
([Wikipedia](https://en.wikipedia.org/wiki/Jack_Clark_(AI_policy_expert))). Listed after John's
tip of 2026-12-16: the [BBC](https://www.bbc.com/news/articles/cq1436k00yvlo) reports him saying
the singularity "basically ... started this summer" (read in the archived copy; the BBC's site
refused the fetch tool).

| test | result | evidence |
|---|---|---|
| Cohort: no AGI timeline statement before 2018 | none found, **not checked to the end** | Three web searches found none. His weekly newsletter reached [issue 484 on 2026-12-07](https://jack-clark.net/), which at one a week puts the first in about 2017 (an inference), and no issue dated before 2018 was read |
| Cohort: a statement dated 2024 or later | **met**, in his own words | [Import AI 455](https://jack-clark.net/2026/05/04/import-ai-455-automating-ai-research/), 2026-05-04: "I think there's a ~60% chance we see automated AI R&D" by the end of 2028, and 30% for 2027. The BBC line of 2026-12-15 is secondhand |
| Core: statement from 2017 or earlier | not met as searched | none found |
| Core: three national pieces from 2017 or earlier | not checked | one search found none |

On the wide list (TIME100 AI 2023). The `frontier_lab` tag would apply. Cost: a full trace,
likely near the upper end of the October range because he publishes weekly; cohort to 13. **Recommendation: join the 2020s cohort, on condition that a reading of his newsletter
issues dated before 2018 finds no timeline statement.** Confidence: medium. See section 3.

### Eli Lifland

[Research lead at the AI Futures Project](https://ai-2027.com/about) and a co-author of AI 2027.
Listed because he leads the group's
["Q3.5 Timelines Update"](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the)
(2026-11-10), which under the lead-author rule gives no row to Daniel Kokotajlo.

| test | result | evidence |
|---|---|---|
| No timeline statement before 2018 | none found; not searched | His earliest forecast seen is a group one of [2023-01-24](https://samotsvety.org/blog/2023/01/24/update-to-samotsvety-agi-timelines/) |
| A statement dated 2024 or later | **met**, in a section he signs | "Eli's forecast" in the Q3.5 update: "I'm at a SAR median of August 2027" (SAR is the post's superhuman AI researcher). In the [Asterisk essay of 2025-11-12](https://asteriskmag.substack.com/p/common-ground-between-ai-2027-and) his median for strong AGI was 2035, against Kokotajlo's 2030 |
| Core | not met | no statement from 2017 or earlier found |

Not on the wide list. Cost: a full trace, probably mid-range; cohort to 13 or 14.
**Recommendation: join the 2020s cohort.** The lead-author rule leaves the group's main forecasts
out of the record whenever he is named first, and his own dates differ from Kokotajlo's, so he is
a separate voice. Confidence: medium.

### Sayash Kapoor

[Founder of the research non-profit STABL; he finished his doctorate at Princeton in July 2026](https://www.cs.princeton.edu/~sayashk/)
(the candidates list still says "at Princeton"). Listed because he leads many posts co-written
with Arvind Narayanan.

| test | result | evidence |
|---|---|---|
| No timeline statement before 2018 | none found in October (he was a student) | `docs/panel-evidence-2026-10/cohort-search-2026-10-06.md` |
| A statement dated 2024 or later | **met** under the lead-author rule | He is named first on the [Asterisk essay of 2025-11-12](https://asteriskmag.substack.com/p/common-ground-between-ai-2027-and): "We all expect that strong AGI will probably not arrive before 2029" |
| Core | not met | no early statement |

On the wide list (TIME100 AI 2023). Cost: a full trace; much of it would be the posts
already read for Narayanan, eight of whose rows are kept but not counted because Kapoor leads
them. **Recommendation: no change.** October's first reason still holds: his statements are joint
"we" statements with Narayanan, with no separately signed view, so he would add weight to one
view, not a second voice. Confidence: medium.

### Alan D. Thompson

Publisher of LifeArchitect.ai, whose
["conservative countdown to AGI"](https://lifearchitect.ai/agi/) reads 100%, "Realized in lab:
Dec/2026". Listed after John's tip of 2026-12-13.

| test | result | evidence |
|---|---|---|
| No timeline statement before 2018 | not checkable from here | His page says the countdown began in 2020 and that he has worked on AI since the early 1990s; nothing earlier was searched |
| A statement dated 2024 or later | **met** | the page's newest entry: "AGI realized in lab" |
| "Prominent on AGI timelines" | no evidence found | One search returned his own pages and one newsletter mention; no national outlet |

Not on the wide list. **Recommendation: no change.** Confidence: high.

### Gabriel Unger

[Research scholar at the Stanford Digital Economy Lab](https://digitaleconomy.stanford.edu/people/gabriel-unger/),
a macroeconomist. Listed as lead author of
["Steering AI Beyond Automation"](https://www.normaltech.ai/p/steering-ai-beyond-automation)
(2026-10-14).

| test | result | evidence |
|---|---|---|
| No timeline statement before 2018 | none found; not searched | |
| A statement dated 2024 or later | **not met** | The post calls attempts "to completely automate all human labor ... deeply unpromising" and says nothing on whether or when AGI arrives. One search found no other statement |

Not on the wide list. **Recommendation: no change.** Confidence: high.

### Tim Genewein

[Research scientist at Google DeepMind](https://institute.deepmind.com/essays/what-comes-after-agi/).
Listed after John's tip of 2026-11-20, as author of that essay and lead author of the report it
rests on.

| test | result | evidence |
|---|---|---|
| No timeline statement before 2018 | none found; not searched | |
| A statement dated 2024 or later | met, thin | "Now that AGI is coming within reach" (2026-11-19); no date and no probability |
| "Prominent on AGI timelines" | no evidence found | One search returned only Hassabis and Legg |

Not on the wide list. **Recommendation: no change.** One essay, and Google DeepMind already has
three members (Hassabis, Legg, Shanahan). Confidence: high.

## 3. The Jack Clark question

Tip intake step 2 says a wide-list person's statement is coded if the person has "no row yet for
the era". No wide-list row exists for anyone, so his would be the tier's first.

- **(a) Join the 2020s cohort by amendment.** A full trace, a weekly search from then on, the
  cohort's range lifted, and a second Anthropic member beside Amodei. His statements then count
  in every figure.
- **(b) Code the statement of 2026-12-15 as the first light-capture row.** The method gives the
  wide list one use: "composition and balance checks across eras, never for within-person
  claims", from statements "found by a fixed query". A single row that arrived by tip, not by
  that query, supports no such check, and the charts read only the core and the cohort
  (`PANEL_TIERS` in `scripts/chart_style.py`), so the row would appear in no figure. To mean
  anything, the tier needs the same query run for the other 307 names in each of three eras, up
  to 924 searches, and many names from the older dataset are surnames only (A18 notes this).
- **(c) No change.** He stays on the candidates list until July 2027.

**Recommended: (a), with the condition in section 2.** He meets the cohort's written tests on
dated forecasts in his own words, and the tests do not look at which way a person leans. Leaving
out someone who passes because his statement is striking would be as much a choice about the
story as adding him for it. If the newsletter reading finds a timeline statement from before
2018, he fails the cohort test and the answer becomes (c). Option (b) is not recommended. Step 2
of tip intake should then say that the wide-list branch applies only once that tier's collection
has started, so the next wide-list name goes to the candidates list without a question.

## 4. The existing panel: nobody leaves, nobody is re-tagged

No written rule removes a member. The rules test a person once, at entry, and no rule asks for a
recent statement or a current role. Checked against the data on 2026-12-16:

- Every core member has a counted statement from 2017 or earlier and one from 2024 or later;
  every cohort member has one from 2024 or later. Rows marked `not_lead_author` were left out of
  this check.
- The one cohort row before 2018 that carries a timeline, François Chollet's essay of 2017, was
  ruled "not a public timeline statement" on 2026-10-12 (amendment A28).
- `python3.12 scripts/panel_status.py` reports every member searched through 2026-12-11 and
  nobody overdue.
- Three members have no statement dated 2026 although they are searched weekly: Murray Shanahan
  (latest 2025-04-24), François Chollet (2025-08) and Ilya Sutskever (2025-11-25). No rule
  reaches them.
- Yann LeCun left Meta at the end of 2025 (his `role_summary`). The `frontier_lab` tag "applies
  if true at the time of any statement in the record" (A14), so it stays.
- Jensen Huang: a TimeAssembler question about adding him was closed because he was already a
  member. `docs/claims-ledger-proposal-2026-10-17.md` section 0 says the question "rests on a
  premise the record does not support", and amendment A27 repeats it: he is in the 2020s cohort
  under A18.

## 5. Is the candidates list complete? No

People the record names on the tracker's questions who are on no tier and have no entry:

| person | where |
|---|---|
| Brendan Halstead | Posted first on the AI Futures Project's "Q2.5 2026 Timelines Update" (search log `kokotajlo-045`; A37's note on signed sections); second on the Q3.5 update. Step 2 says a lead author on no tier is listed |
| Gina Neff, Stephanie Hare | The two replies in the BBC article; named inside Clark's entry only |
| Thomas Larsen | Co-author of the Asterisk essay, with his own median (2033) |
| Rishi Bommasani | Second author of "The missing quadrant" (search log `narayanan-072`) |
| Stephen Hawking, Peter Stone, Walter Quattrociocchi, Allan Dafoe, Liz Sonenberg | Lead authors of pieces A37 took out of members' counts |
| Dan Hendrycks | Lead author of "A Definition of AGI" (A37); on the wide list |
| The anonymous author of the AI 2027 Tracker | Intake queue row `2026-12-16-02` |
| Bryan Caplan, Peter McCluskey, Peter Norvig, Rothblatt, Puri, Mead, Palihapitiya | Search-log notes `hanson-030`, `hanson-032`, `brooks-057`, `ng-087`: passing leads |

Recorded in October as leads "if the cohort is reopened", all on the wide list and not checked
now: Abeba Birhane, Katja Grace, Yi Zeng, Andrew Yao, Xue Lan, Emily M. Bender. Mark Zuckerberg,
Sundar Pichai and Satya Nadella are on the ledger-only tier (amendment A30), which "is never a
panel member".

## 6. Decisions for John

1. **Jack Clark: join the 2020s cohort**, traced in full, on condition that his newsletter
   issues dated before 2018 hold no AGI timeline statement; if they do, no change.
2. **Eli Lifland: join the 2020s cohort**, traced in full.
3. **Sayash Kapoor: no change.** He stays on the wide list.
4. **Alan D. Thompson, Gabriel Unger, Tim Genewein: no change.** They stay on the candidates
   list.
5. **Lift the cohort's range from "ten to twelve" to "ten to fourteen"** in the same amendment.
   Needed for either addition; if the answer is no, decisions 1 and 2 fall.
6. **Do not start the wide list's light capture now**, and close intake queue row `2026-12-16-06`
   (the wide-list question) with that answer.
7. **Reword tip intake step 2**: the wide-list branch applies only once that tier's collection
   has started; until then a wide-list name goes to the candidates list.
8. **New members are tested under the lead-author rule**: only pieces a candidate leads or signs
   count toward the tests. Section 3 of the method still says a co-written statement counts "when
   the person is a named author", which the lead-author rule did not reword.
9. **Nobody leaves and no tag changes.** No rule for leaving is written now.
10. **Record that the first review was held on 2026-12-16, and that the next is in July 2027.**
11. **Add Brendan Halstead to the candidates list** and correct Kapoor's entry (no ruling needed;
    listed so nothing is done silently).

## 7. What could not be verified

- **Before-2018 statements.** For Clark, three web searches; his newsletter issues and
  interviews from before 2018 were not read, and the newsletter's start date was not confirmed. For Lifland, Thompson, Unger and Genewein no search for
  pre-2018 statements was run. Each "none found" is weaker than October's.
- **Core tests for Clark.** The three-pieces test was not run in any newspaper archive.
- **Pages read through a fetch tool** that returns a model's extract, not the raw text: every
  external page linked above. Each quotation should be checked at the page before it is coded
  or published. Three long pages (the Q3.5 update, the countdown page, the AXRP interview with
  Lifland) were read only in their first 100,000 characters.
- **Not opened:** the BBC page itself (the archived copy was read); TIME's own list pages
  (`data/wide_list_candidates.csv` was read); Axios and NPR reports of Clark's forecasts (both
  failed to load, so neither is cited); the Q2.5 update naming Halstead (taken from the record).
- **Clark's reported remarks of October 2026** on self-improving AI arriving in 2027 were seen
  only in search results and are not claimed.
- **A byline.** The weekly reading of 2026-11-30 calls the normaltech.ai post of 2026-11-23
  "by Kapoor alone"; the page as fetched gives "Rod Moshtagi and Sayash Kapoor".
- **Trace sizes** for Clark and Lifland are estimates from the October range, not counts.
- **How a wide-tier row would show on the site** was read from the scripts, not tested.
