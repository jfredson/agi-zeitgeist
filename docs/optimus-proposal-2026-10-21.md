# Proposal: Tesla's Optimus robot, and where it fits in the tracker family

**Settled: amendment A33 (`docs/amendments.md`) records the robot table beside part D, and the
news post went up as `docs/news/2026-10-21-tesla-starts-making-optimus-how-the-tracker-counts-robots.md`.
The file paths for the proposed amendment and the news draft named below are from before
those were merged. This file is kept as the record of what was proposed. (Status note added
2026-12-11.)**

**Status: a proposal, written 2026-10-21 by the agent, at John's request of the same day. Nothing
here is entered. No claim file, search-log row, table or page changes until John says yes. The
draft entries below are written so that they can be copied in as they stand.**

**Updated 2026-10-21, after John's reply.** John: "I think you are right on the optimus robot
news fitting into the economy part of the AGI Zeitgeist tracker and perhaps there is a news article
worth writing there to explain why and how we are integrating it." So the home is the economy part
(part D), with the claims ledger for the dated promises. Section 2b below is superseded by the
proposed amendment A33 (`docs/amendments/proposed-2026-10-21-a33-robots-beside-the-economy-part.md`):
measured counts of robots doing paid work are shown in a table beside part D, and the score is
unchanged. The draft news post is `docs/news/drafts/2026-10-21-tesla-starts-making-optimus-how-the-tracker-counts-robots.md`.
The three claims and the two dated notes are now real files on this branch, and they pass
`scripts/validate.py`; merging enters them.

John's question (2026-10-21): people are discussing Tesla's earnings call, which reportedly says
Optimus humanoid robots are entering production at its Fremont factory. Where does this kind of
progress fit in the tracker family, or is it a new area worth tracking?

## 1. What Tesla actually said

Tesla reported its results for July to September 2026 (its third quarter) after the market closed
on 2026-10-21 and held its call with investors the same afternoon.

**In writing.** Tesla's results deck, filed with the US Securities and Exchange Commission as
exhibit 99.1 to a report filed 2026-10-21
([the deck on the SEC's site](https://www.sec.gov/Archives/edgar/data/1318605/000162828026066738/exhibit9914.htm),
opened 2026-10-21; Tesla's own investor page refused automated reading):

- Page 6, "Manufacturing & Hardware": "Optimus production began in Fremont on our high-volume
  lines. The bots coming off this line are the first production-quality bots that we have
  manufactured." And: "we have proven that the current manufacturing process for Optimus is
  suitable for a commercial product."
- Page 6, the factory table: California, "Optimus - Early Ramp"; Texas, "Optimus - Construction".
- Page 9, "Outlook": "Production has begun for Tesla Semi in Nevada and Optimus in Fremont."
- The deck gives no number of robots built, no rate, no start date, no price, no outside
  customer and no version name.

**On the call.** Tesla's own recording,
["Tesla Q3 2026 Financial Results and Q&A Webcast"](https://www.youtube.com/watch?v=tFezqXBF-gw)
(uploaded 2026-10-21), read through its automatic captions on 2026-10-21. These are caption words,
not a checked transcript. Elon Musk, Tesla's chief executive, unless marked:

- 9:43: "we've started like what I'd call early production on a high volume line in Fremont."
- 10:19 to 10:42: most of a production line meant for very high volume has "landed in Fremont",
  but "it takes us probably at least a year, maybe a little longer ... to get to 20,000 units a
  week".
- 11:33 to 11:53: "there's still some things we need to tweak about the design", and "still
  quite a lot of work to do with regard to the AI and the robot um for it to be truly useful for
  open-ended tasks."
- 12:17 to 12:31: "I do expect these issues to be solved around the end of next year. Um, so
  that that's the time to to expect um when we're delivering Optimus to uh uh to companies
  outside of Tesla." He repeats it at 1:02:27: delivering to customers "is likely to be towards
  the end of next year."
- 12:49 to 12:58: "I don't want to temper expectations" (he means the opposite, from the words
  that follow) "we still have a lot to get through and it's about about a year or so".
- 26:36 to 27:29: "we may be ready to release like an Optimus video um in a month or so", showing
  "Optimus doing things that um that are not pre-programmed", "maybe a month or two".
- 27:34 to 27:51: Tesla's next AI chip, AI5, goes into Optimus "if things go according to plan
  ... in approximately uh April of next year".
- 29:21 to 30:04: the first customers would be industrial: "dangerous repetitive tasks", work
  "you want done basically 24/7"; robots people can buy for the home come later.
- 1:02:35, another executive: "we've also started constructing a factory here in Austin".

**Do the reports overstate it?** Partly. "Production has begun" is Tesla's own claim, so a
headline saying production started is fair. Read as robots coming off the line in numbers, it is
not: Musk called it "early production", gave no count, and said the design is still changing,
especially the hands. Some headlines turn "at least a year, maybe a little longer" into "about a
year", and "I do expect ... around the end of next year" into a firm date for outside customers.
Nothing on the call or in the deck says Optimus is doing useful work in Tesla's factories today;
on the call of 2026-01-28 Musk said it was "not in usage in our factories in a material way"
(already in the ledger's search log, the row for that call, `musk-claims-016`).

Coverage read for this check: [Drive Tesla Canada](https://driveteslacanada.ca/news/tesla-optimus-production-fremont-20000-week/),
[TeslaNorth](https://teslanorth.com/2026/10/21/tesla-q3-2026-call-takeaways/),
[Shacknews](https://www.shacknews.com/article/151101/tesla-tsla-q3-2026-earnings-call-transcript)
and [Investing.com's transcript](https://www.investing.com/news/transcripts/earnings-call-transcript-tesla-beats-q3-2026-estimates-as-stock-slips-after-hours-93CH-4964365).
No Reuters, AP or CNBC article on the call was found by the time of writing.

## 2. How the AGI Zeitgeist would record it, under its present rules

### 2a. The claims ledger (`docs/claims-ledger-method.md`)

Musk's claims count because he heads xAI, a company that builds frontier AI models (from 2023);
the ledger already holds three Optimus claims on that footing. A robot date counts only when the
words say something about what the robot's AI will do (rule 2 of the admission rule, as applied
before merging on 2026-10-19 to the 2021 prototype claim).

**What is already in the ledger:**

| claim | said | due | status now |
|---|---|---|---|
| A prototype robot running Tesla's self-driving AI in 2022 (`2021-08-19-musk-tesla-bot-prototype-next-year`) | 2021-08-19 | 2022 | came true, 2022-09-30 |
| Several thousand Optimus built and doing useful things in 2025 (`2025-01-29-musk-several-thousand-optimus-this-year`) | 2025-01-29 | 2025 | missed |
| Optimus version 3 unveiled by the end of March 2026 (`2025-10-22-musk-optimus-v3-unveil-q1`) | 2025-10-22 | March 2026 | missed |

**What this check found that the ledger lacks.** Two dated promises from earlier calls were never
entered, and the new call adds one. All three are drafted in full in the appendix.

1. **Outside customers in 2026 (said 2024-07-23, new, ready to enter).** On the call of
   2024-07-23 ([Tesla's recording](https://www.youtube.com/watch?v=ktkCRVxTuEI), 11:06 to
   11:19): "in 2026 ramping up production quite a bit um, and at that point we'll be providing
   Optimus robots to uh, outside customers." Not yet due; its date passes on 2026-12-31. The new
   call's "around the end of next year" makes a miss likely, but the rule is that a claim waits for
   its date.
2. **Useful outside Tesla in 2027 (said 2026-04-22, repeated 2026-10-21, ready to enter).** On
   the call of 2026-04-22 ([Tesla's recording](https://www.youtube.com/watch?v=qO7T5zgRvXM),
   9:30 to 9:35): "probably being able to have Optimus be useful outside of Tesla sometime next
   year." The search that found it (`musk-claims-017`) noted these words but no claim was made.
   It moves the 2024 promise from 2026 to 2027, so it names the 2024 claim as the one it restates.
   This week's "around the end of next year ... delivering Optimus to companies outside of Tesla"
   names the same year, so under the restatement rule it is the same claim said again, entered as
   a repeat date, not a new claim. So the chain a reader sees is 2026, then 2027.
3. **A video of Optimus doing things that are "not pre-programmed" by about 2026-12-21 (said
   2026-10-21, ready to enter, with one point for John).** "Maybe a month or two" is a length of
   time, and the words are about what the AI does. The point for John: only Tesla can say whether
   what the video shows was pre-programmed, so the verdict would carry the "maker's word" mark. I
   recommend entering it with that mark rather than calling it untestable, because whether the
   video comes out by the date is something anyone can check.

**One question about an existing claim.** The 2024-07-23 call also said "several thousand Optimus
robots uh, produced and doing useful things by the end of next year uh, in the Tesla factories"
(10:58 to 11:06). That is the same prediction, for the same year, as the existing claim dated
2025-01-29. The restatement rule keys a repeated prediction to the first date it was said, but
the method also says a claim file is never renamed. My recommendation: leave the file as it is
and add a dated note saying the prediction was first made on 2024-07-23, with the source. Moving
the claim to the earlier date would be an amendment, and that is John's call.

**Notes worth adding to existing claims (dated notes, no verdict changes):**

- The several-thousand claim: Tesla's deck of 2026-10-21 calls the robots now coming off the
  Fremont line "the first production-quality bots that we have manufactured", which supports the
  verdict already given.
- The version 3 claim: as of the call of 2026-10-21 no unveiling has happened. Tesla's deck names
  no version, and Musk promised a video instead. Its open check-later item (the call of 2026-07-22
  is unread) stays open: that recording's captions could not be fetched today (the video site
  refused repeated downloads).

**Left out, with the reason logged (each becomes a search-log row):**

| words | said | why left out |
|---|---|---|
| "at least a year, maybe a little longer" to reach 20,000 a week | 2026-10-21 | A production volume is a business forecast, not a claim about what AI will do, and "at least" names only the earliest date. |
| AI5 chip in Optimus "approximately April of next year" | 2026-10-21 | A chip going into a product is a hardware date. Borderline, because Musk ties it to the robot's abilities, so it is logged as borderline. |
| Production starting "late July, August" | 2026-04-22 | A factory start date is a hardware date. |
| The Texas factory starting "around summer next year" | 2026-04-22 | A factory date. |
| "more humanoid robots on earth than there are humans" | 2026-10-21 | No date. It is not about when AGI arrives, so it is not kept as undated words either. |
| A rocket leaving for Mars at the end of 2026 "carrying Optimus" | 2025-03-15 | A rocket launch date with the robot as cargo. Found only in coverage ([Reuters' brief, via Fidelity](https://fidelity.com/news/article/default/202503150353RTRSNEWSCOMBINED_P8N3N505D_1)); his post on X was not opened. |

**Still to check before entry:** the speaker of the video words at 26:36 on the 2026-10-21
recording. The captions mark a change of speaker there. The words read like Musk's, and the
coverage gives them to him, but the recording should be listened to. Also, the 2026-07-22 call
should be read for any other dated Optimus words.

### 2b. The singularity test's economy part (part D)

Part D is scored on one number only: how fast world output grows in a year, from the World Bank,
against a line of 30 percent a year (`docs/singularity-entry-definition.md`, leg D). Robots enter
it only through that number. No count of robots, and no company statement, scores it. Changing
that would mean changing the frozen test, which only John can do by amendment.

What would count as measured evidence that robots are doing paid physical work, if John ever
wanted it shown beside part D (shown, not scored, as part C does with company code figures):

- **A count made by someone other than the maker**, of robots doing paid work for a customer
  outside the maker's own company: a trade body's census (the
  [International Federation of Robotics](https://ifr.org/ifr-press-releases/news/global-robot-demand-in-factories-doubles-over-10-years) counts
  industrial robots installed each year, 542,000 in 2024, but does not yet count humanoids
  separately), a government survey, or a regulator's register.
- **A customer's own published figures**, such as hours worked or tasks done by robots in its
  operations, in an annual report or filing.
- **Not evidence:** a maker saying production has begun, a target rate, a demonstration video, or
  a forecast. Tesla's deck of 2026-10-21 is all of these and none of the first two. It is a
  company announcement, so it would be shown, never scored, and today there is nowhere on the
  test where it belongs.

### 2c. The "What the companies said" table

No. That table sits under part C, which asks whether AI is doing the work of improving AI, and
holds companies' figures for how much of their own AI research or code their AI does. A robot
factory is not AI research. Putting Optimus there would muddle the one thing that table measures.

## 3. The other trackers

- **The Belt Equation:** no. Its steps are about launch, orbit, the Moon and asteroids. The only
  robot wording is in the step about a large structure assembled in orbit
  (`L-large-structure-assembled-in-orbit`), and that step asks for most joins made without a
  spacewalk, by any means. A humanoid robot in a California factory bears on none of them. The
  Mars-launch post above is a rocket date and also matches no step.
- **The Upgrade Tree:** no. It tracks how much of a human being can be changed on purpose. Its
  robotic-hand items are about a person controlling a robot arm through a brain implant, which is
  a change to the person. A separate robot doing a job changes no one.
- **Outrunning Ageing and The Quiet Galaxy:** not touched by this.

## 4. Should there be a new tracker? ("When could a robot do my job, or my chores?")

**What it would measure.** How much paid physical work, and how much housework, machines do
without a person controlling them, measured by someone other than the maker. It would also show
the dated promises against what came.

**What public data exists.** Thin, and mostly not about the question.

- Factory robot counts exist: the International Federation of Robotics publishes yearly totals of
  industrial robots installed. But these are fixed arms doing one task. They don't answer "could a
  robot do my job", and the full report is paid.
- Humanoid and home robots have almost no outside count. What exists is makers' announcements,
  demonstration videos, small pilot projects, and targets. Under the family's rules all of this is
  shown, not scored.
- Driverless cars are the one area with outside counts (regulators' permits and crash reports).
  They are a robot doing a paid physical job, and they are the strongest case for a tracker. But
  they are a large separate field.

**The upkeep.** A weekly scan of makers and customers, plus a yearly read of the trade counts.
Most weeks it would turn up only announcements, which by our own rule cannot move a number. So
the site would be mostly shown material with very little scored, which is the weakness the family
has worked to avoid.

**What the AGI Zeitgeist already covers.** The promises: the ledger records Musk's dated robot
claims, and those of the other leaders, and shows them coming due. It does not cover what robots
actually do. No sibling site does.

**Recommendation: not now.** Record the three claims in the AGI Zeitgeist ledger, which captures
what is newsworthy this week: a dated promise, and a chain of dates that keeps moving. Look at a
robot tracker again when an outside count of humanoid or general-purpose robots doing paid work
exists. The likeliest sources are the International Federation of Robotics counting humanoids on
their own, or Tesla delivering to outside customers (on its own words, around the end of 2027).
If John wants something sooner, the cheaper step is a short page on the AGI Zeitgeist that groups
the robot claims in one place. A new site would not be needed for that.

## Appendix: draft entries, ready on John's yes

Search-log rows first (the method requires every source to be logged before a claim cites it).
The next free number is 025.

```csv
musk-claims-025,musk,2024,"YouTube automatic English captions of Tesla's second-quarter 2024 earnings call, https://www.youtube.com/watch?v=ktkCRVxTuEI (yt-dlp; upload 2024-07-23)",youtube.com captions (yt-dlp),"7:19 'autonomous humanoid robots like Optimus'; 10:30 'Optimus is already performing tasks in our factory'; 10:58 to 11:06 'several thousand Optimus robots uh, produced and doing useful things by the end of next year uh, in the Tesla factories' (first saying of 2025-01-29-musk-several-thousand-optimus-this-year); 11:06 to 11:19 'in 2026 ramping up production quite a bit ... providing Optimus robots to uh, outside customers'; 23:02 'humanoid robot with a lot of intelligence'; recorded 2024-07-23-musk-optimus-outside-customers-2026",2026-10-21
musk-claims-026,musk,2026,"YouTube automatic English captions of Tesla's first-quarter 2026 earnings call, https://www.youtube.com/watch?v=qO7T5zgRvXM (yt-dlp; re-read)",youtube.com captions (yt-dlp),"9:30 to 9:35 'probably being able to have Optimus be useful outside of Tesla sometime next year'; 13:13 Fremont 'start of production later this year'; 13:40 Texas factory 'start production around summer next year' (factory date, left out); 24:38 to 24:45 start of production 'late July, August time frame' (factory date, left out); 26:57 'I don't know what the production rate of Optimus will be this year'; recorded 2026-04-22-musk-optimus-useful-outside-tesla-next-year",2026-10-21
musk-claims-027,musk,2026,"YouTube automatic English captions of Tesla's third-quarter 2026 earnings call, https://www.youtube.com/watch?v=tFezqXBF-gw (yt-dlp; upload 2026-10-21)",youtube.com captions (yt-dlp),"9:43 'early production on a high volume line in Fremont'; 10:35 to 10:42 'at least a year, maybe a little longer' to 20,000 a week (production volume, left out); 11:48 to 11:53 AI work 'for it to be truly useful for open-ended tasks'; 12:17 to 12:31 and 1:02:27 delivering to companies outside Tesla around or towards 'the end of next year' (repeat of 2026-04-22-musk-optimus-useful-outside-tesla-next-year); 26:36 to 27:29 video of Optimus 'doing things that are not pre-programmed' in 'a month or two' (recorded 2026-10-21-musk-optimus-video-not-pre-programmed); 27:42 to 27:48 AI5 in Optimus 'approximately April of next year' (chip date, left out, borderline); 54:42 more humanoid robots than humans (undated, left out)",2026-10-21
musk-claims-028,musk,2026,"Tesla third-quarter 2026 update, SEC exhibit 99.1, https://www.sec.gov/Archives/edgar/data/1318605/000162828026066738/exhibit9914.htm",sec.gov,"page 6 'Optimus production began in Fremont on our high-volume lines. The bots coming off this line are the first production-quality bots that we have manufactured'; factory table California 'Optimus - Early Ramp', Texas 'Optimus - Construction'; page 9 'Production has begun for ... Optimus in Fremont'; no count, rate, customer or version. Evidence for the several-thousand and version 3 notes",2026-10-21
musk-claims-029,musk,2025,"Musk X post 2025-03-15 'Starship departs for Mars at the end of next year, carrying Optimus'; Reuters brief via https://fidelity.com/news/article/default/202503150353RTRSNEWSCOMBINED_P8N3N505D_1",web search,"coverage only; a rocket launch date with the robot as cargo, left out under admission rule 2 (plain hardware date); the post itself not opened",2026-10-21
```

```toml
# data/claims/2024-07-23-musk-optimus-outside-customers-2026.toml
[claim]
id = "2024-07-23-musk-optimus-outside-customers-2026"
speaker_id = "musk"
when = "2024-07-23"
when_note = "Tesla's own upload of the call is dated 2024-07-23, the day of the call."
occasion = "Tesla's second-quarter 2024 earnings call"
source_kind = "transcript"
source_url = "https://www.youtube.com/watch?v=ktkCRVxTuEI"
source_locator = "11:06 to 11:19 into the video"
checked_how = "Read YouTube's automatic English captions of the official upload on 2026-10-21; the quote is a verbatim run of those caption words."
quote = "in 2026 ramping up production quite a bit um, and at that point we'll be providing Optimus robots to uh, outside customers"
prediction = "In 2026 Tesla would ramp up Optimus production 'quite a bit' and provide Optimus robots, the second production version, to customers outside Tesla."
kind = "deployment"
bar = "Tesla provides Optimus robots, which he called in the same call 'autonomous humanoid robots' and a 'humanoid robot with a lot of intelligence', to at least one customer outside Tesla during 2026, shown by Tesla's own report or an outside one."
due = 2026
due_basis = "'in 2026', said 2024-07-23; judged at 2026-12-31."
status = "not_yet_due"
search_ids = ["musk-claims-025"]
notes = "Role at the time: founder and head of xAI (from 2023), a company that builds frontier AI models; he was also chief executive of Tesla, which this claim is about. The AI words are from the same call (7:19 and 23:02), as the 2021 prototype claim's test requires. Seen so far: on the call of 2026-10-21 he put deliveries to companies outside Tesla 'around the end of next year' (2027); see 2026-04-22-musk-optimus-useful-outside-tesla-next-year, which restates this claim with a later year. Verdict on or after 2026-12-31."
```

```toml
# data/claims/2026-04-22-musk-optimus-useful-outside-tesla-next-year.toml
[claim]
id = "2026-04-22-musk-optimus-useful-outside-tesla-next-year"
speaker_id = "musk"
when = "2026-04-22"
when_note = "Tesla's own upload of the call is dated 2026-04-22, the day of the call."
occasion = "Tesla's first-quarter 2026 earnings call"
source_kind = "transcript"
source_url = "https://www.youtube.com/watch?v=qO7T5zgRvXM"
source_locator = "9:30 to 9:35 into the video"
checked_how = "Read YouTube's automatic English captions of the official upload on 2026-10-21; the quote is a verbatim run of those caption words."
quote = "probably being able to have Optimus be useful outside of Tesla sometime next year"
prediction = "Tesla would probably be able to have Optimus robots doing useful work outside Tesla sometime in 2027."
kind = "deployment"
bar = "Optimus robots doing useful work for at least one company or person outside Tesla during 2027, shown by Tesla's own report or an outside one."
due = 2027
due_basis = "'sometime next year', said 2026-04-22; judged at 2027-12-31."
restates = "2024-07-23-musk-optimus-outside-customers-2026"
repeated_on = [2026-10-21]
status = "not_yet_due"
search_ids = ["musk-claims-026", "musk-claims-027"]
notes = "Role at the time: founder and head of xAI (from 2023); chief executive of Tesla. Restates the 2024 promise of outside customers in 2026 with a later year. Repeated on the call of 2026-10-21 ('I do expect these issues to be solved around the end of next year ... that's the time to expect when we're delivering Optimus to companies outside of Tesla', 12:17 to 12:31; again at 1:02:27, 'towards the end of next year'): the same year, so it is a repeat, not a new claim. A judgement call, flagged: the 2026-10-21 words add that the AI must be 'truly useful for open-ended tasks'; the test keeps the 2026-04-22 words and adds nothing."
```

```toml
# data/claims/2026-10-21-musk-optimus-video-not-pre-programmed.toml
[claim]
id = "2026-10-21-musk-optimus-video-not-pre-programmed"
speaker_id = "musk"
when = "2026-10-21"
when_note = "Tesla's own upload of the call is dated 2026-10-21, the day of the call."
occasion = "Tesla's third-quarter 2026 earnings call"
source_kind = "transcript"
source_url = "https://www.youtube.com/watch?v=tFezqXBF-gw"
source_locator = "26:36 to 27:29 into the video"
checked_how = "Read YouTube's automatic English captions of the official upload on 2026-10-21; the quote is a verbatim run of those caption words."
quote = "I want to release a video that's where it's Optimus doing things that um that are not pre-programmed"
prediction = "Tesla may be ready to release, in 'a month or so', 'maybe a month or two', a video of Optimus doing things that are not pre-programmed, 'not like a canned demo'."
kind = "timing"
bar = "Tesla publicly releases, by 2026-12-21, a video of Optimus doing things that, in his words in the same passage, 'are not pre-programmed' and are 'not like a canned demo'."
due = 2026
due_date = 2026-12-21
due_basis = "'maybe a month or two', said 2026-10-21; the later end, two months on, is 2026-12-21."
status = "not_yet_due"
search_ids = ["musk-claims-027"]
notes = "Role at the time: founder and head of xAI; chief executive of Tesla. Hedged ('we may be ready'). Only Tesla can say whether what a video shows was pre-programmed, so any verdict will carry evidence_by = 'maker'; whether a video came out by the date is testable by anyone, so the claim is not marked unfalsifiable (flagged for John)."
verify = "The captions mark a change of speaker at 26:36; the words are attributed to Musk from their content and from coverage. Listen to the recording to confirm before entry."
arrives = "other"
```
