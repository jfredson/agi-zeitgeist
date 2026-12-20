---
title: How the singularity test works
description: The four things that would all have to be true, and stay true for a year, before the AGI Zeitgeist says we are entering the singularity, how each is measured, and where each line sits.
slug: singularity-test
---

The [home page](/#singularity) asks whether we have entered the singularity. This page sets out the test behind that answer: what it measures, where each line sits, how the number at the top of the home page is worked out, and what the test does not claim. The lines were fixed on October 8th, 2026, before any reading of the test was published, and a line can only be changed by a written, dated change that gives its reason.

## Why four parts

People have described the singularity in a few different ways, and each description, used alone, gives false alarms.

- **Progress that speeds up.** The inventor [Ray Kurzweil](https://en.wikipedia.org/wiki/Ray_Kurzweil) argued that technology improves faster and faster. But any industry can have a fast decade. The number of parts on a computer chip doubled at a steady pace for fifty years ([Moore's law](https://en.wikipedia.org/wiki/Moore%27s_law)), and nobody called that a singularity.
- **A future nobody can predict.** The writer [Vernor Vinge](https://en.wikipedia.org/wiki/Vernor_Vinge) described a point past which our forecasts stop working. But every big new technology feels like that from the inside: five-year forecasts about the internet made in 1995 look foolish now too.
- **AI improving AI.** The mathematician [I. J. Good](https://en.wikipedia.org/wiki/I._J._Good) argued that once machines do the work of making better machines, progress feeds on itself. But this is hard to measure from outside the AI companies, and a lot of AI-written code in a slow-moving field would not be a singularity.
- **A new kind of economy.** The economist [Robin Hanson](https://en.wikipedia.org/wiki/Robin_Hanson) found that each new era of the world's economy has doubled its output about a hundred times faster than the era before. But the economy reacts years after a change, and growth alone does not say what caused it.

So the test asks for all four at once. Each is a part of the test, called A, B, C and D, and each has a line it must reach.

## The four parts and their lines

### A. Is AI getting better faster and faster?

The measure is how long a task the best AI system can finish on its own. [METR](https://metr.org/), a research group that tests AI systems, gives each new system software tasks of known length, measured by how long a skilled person needs for them, and finds the longest task the system completes half the time ([METR's measurements](https://metr.org/time-horizons/)). I chose this measure because, unlike most tests of AI, it had not been maxed out.

Since December 20th, 2026, the part has been read through the [Epoch Capabilities Index](https://epoch.ai/eci), because METR stopped updating its measurements (the section [If a measure stops](#if-a-measure-stops) says why and how). [Epoch AI](https://epoch.ai/), a research group that collects data on AI, works the index out for each new system from its results on many tests at once, and the index has no top to its scale. It is not a length of task, so a straight line puts it on METR's scale: for the 20 systems measured by both, every 4.75 points on the index went with one doubling of the length of task. That number was fixed on the day of the switch and is never refitted.

From those measurements I work out how many days the length of task takes to double, over each twelve-month stretch that holds at least three readings from the best system of its day. Stretches ending on or before February 5th, 2026 are scored on METR's own measurements, and later ones on the index. Steady doubling is fast, but it is not a singularity. For this part to count, the doubling has to keep getting quicker.

- **The line:** the length doubles in one month (30.44 days) or less, and each of the last three twelve-month stretches doubled faster than the one before.
- **The starting point:** 187.8 days, the doubling time in METR's own fit over the best systems from 2019 to early 2026. That is the stand-in for 2019, the year every part is measured from, because a single year has too few readings to give a doubling time of its own.
- **A limit of METR's measure:** METR says its tasks cannot measure reliably beyond 16 hours, so any twelve-month stretch of METR's that includes a reading past 16 hours is left unscored.
- **A check, never scored:** in November 2026 METR published [a harder set of tasks](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), scored together with its old ones. Its figures are shown beside the part so that a disagreement with the index would be seen.

### B. Have forecasts stopped working?

This part asks how far ahead forecasts of AI's progress still beat the simplest guess, which is that the trend carries on. The comparison is with that trend on purpose: in a world of steady, fast progress, the trend wins. Vinge's point is that past the singularity even the trend fails.

- **The line:** forecasts of the measure in part A beat the trend no further than one year ahead.
- **Not yet measurable.** Scoring this part needs a record of old forecasts of that measure set against what then happened, and nobody has built that record yet. So this part is shown as not yet measurable, and it can only ever be confirmed after the forecast dates have passed.
- **Which way forecasts miss is recorded too.** The 32 milestones in the [2016 survey of AI researchers](https://arxiv.org/abs/1705.08807) were checked on October 9th, 2026: every one that has arrived came earlier than the researchers expected, but most have not arrived, and eleven are past the date the researchers gave for them.
- **A sign to watch, not a score.** Surveys and forecasting markets give an expected year for human-level AI. If that year stood still while time passed, the years left would shrink by one each year. When they shrink faster than that, forecasts are being pulled in, which is a sign that they have been too slow. The home page shows this beside part B, and it never stands in for the score.

### C. Is AI doing the work of improving AI?

This part asks what share of the work that moves the most advanced AI forward is done by AI rather than by people.

- **The line:** half.
- **What is scored.** Nobody outside the AI companies measures this, so the only figure available is a company's report about itself. The figure scored is [Anthropic's](https://www.anthropic.com/) own measure of the share of its AI research work that its AI system leads, as judged by that system ([Anthropic's page on the measure](https://www.anthropic.com/institute/measuring-pace-of-ai-development)). It is one company, judging itself, and it is marked as such.
- **What is shown but not scored.** A company's share of all new code written by AI counts code, not research, so it stays beside the score in a table. That covers [Google's](https://about.google/) figure for its new code and Anthropic's figure for the code it adds. A poll of Anthropic's staff, published on October 16th, 2026, put their median guess of the share of the work AI does at 51 percent. It is shown beside the score as well, because it is opinion with no definition of what "does the work" means, while the scored figure counts tasks completed. The measure of tasks completed is the one that scores this part.

### D. Has the economy changed gear?

The measure is how fast the world's output grows each year, from the [World Bank's figures for world output growth](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=1W).

- **The line:** growth of 30 percent or more in a year, which would double the world's output in about 2.6 years. The line is not the project's own: it is the line for "explosive growth" in [Tom Davidson's 2021 report for Open Philanthropy](https://coefficientgiving.org/research/could-advanced-ai-drive-explosive-economic-growth/). It is far above any year since 1961, and far short of the doubling in days that Hanson describes, so it would be crossed early in a new era without being crossed in an ordinary boom.
- **The starting point:** the average growth rate from 1961 to 2019, which doubles output about every 20 years.
- **Timing.** The figure comes once a year, and countries revise it for years afterwards. One year above the line counts for all four of its quarters. It is confirmed when the next year's first figure is published, and a revision that pulls the year back below the line starts the count again.
- **Why this part is there.** It is the only part measured by people outside the AI world, so it guards against a singularity on paper, where AI's test scores and the companies' own reports cross their lines while nothing changes in the world. The cost is known: the economy lags behind AI by years, so this part will usually be the slowest.

**Machines doing paid physical work.** If the economy ever changes gear, machines taking on the world's physical work (making, moving, building and repairing things) are among the likeliest causes, and the first signs would show in counts of robots at work years before they show in world output. So beside part D, and never counted in it, the home page keeps a table of measured counts of machines doing paid work for a customer or employer without a person steering them in real time. Each row says who counted it: someone other than the maker, the customer, or the maker itself. A target, a demonstration video or an announcement that production has begun is not a count, so none of them is a row. The first series is the [International Federation of Robotics'](https://ifr.org/) yearly count of industrial robots installed.

## How far along each part is

Each part's reading is turned into a share of the way from its starting point in 2019 to its line, between none of the way and all of it. A part at its starting point or behind it is at none of the way; a part at or past its line is all of the way.

**The test's own progress number is the smallest of the four shares,** not the average, because the test needs all four parts and the slowest part is the honest distance left. While a part cannot be measured, the progress number is given as "at most" the smallest of the others, since the missing part can only lower it.

**The number at the top of the home page is the average** of the shares of the parts that can be measured, written as a percentage of the way. An average can hide a stalled part behind a fast one, so it is never printed without the slowest part and its share beside it, and it never decides the answer to the test. Beneath it, one sentence says, part by part, when each part would reach its line if its recent trend carried on:

- **Pace (part A):** a trend fitted to the doubling times of every scored twelve-month stretch. The slow end of the range is the year that trend reaches part A's line. The fast end is the year reached if the doubling time halved every year, the rate seen between 2024 and 2025.
- **AI doing the work (part C):** the last two readings carried forward, once in a straight line and once growing by the same multiple each year, which gives the two ends of the range.
- **The economy (part D):** a straight line fitted to world growth from 2010 to the latest year. If that line is flat or falling, or reaches the line more than a hundred years out, the sentence says this part does not cross, and so the test is not met on current trends.
- **Forecasts (part B):** named as not yet measurable.

Where the two ends of a range differ, the sentence gives both, never a single year.

**What I never give** is a date, or a chance by a date, for when the whole test is met. If part B is right, forecasts are exactly what stops working, so a forecast of the whole test would undercut the test. A trend line for one part, labeled "on current trends", is a reading of past data, and it does not claim to know when the whole test will be met. The answer to the test is watched for, not forecast.

## When the answer changes

**We have entered the singularity, as this test defines it, when all four parts are at their lines for four quarters in a row.** If any part drops back below its line, the count starts again.

The home page gives one of four answers:

- **"Not yet."** Not entered. This is the only possible answer while any part cannot be measured, since a part that cannot be measured cannot be at its line.
- **"Getting close."** Every part is more than halfway to its line.
- **"Crossing now."** Every part is at its line, and the four quarters are being counted.
- **"Yes."** The four quarters are complete, and the answer gives the quarter in which they completed.

## If a measure stops

METR's measurements for part A stopped being updated on September 8th, 2026, and METR has said its tasks cannot measure beyond 16 hours, a length the best system passed in April 2026. From then on, every twelve-month stretch held a reading past 16 hours, so the part could not move.

The rule for a replacement was written before the measurements stopped. A replacement measure has to run alongside the old one, with the stretch where both run published, before it counts, and the switch is a written, dated change. That way a new measure cannot move the line or the starting point. One part of that rule could not be kept: it says the replacement is named before the old measure stops, and METR's had already stopped when the site's weekly reading noticed in October 2026.

On November 11th, 2026, three possible replacements were checked against METR's measurements, each with pictures of the stretch where both run. On December 20th, 2026, I chose the Epoch Capabilities Index, knowing that it read higher than METR's last figure. Over the stretch where both run, the index's doubling time for a year ran from 27% quicker than METR's to 20% slower, and the two came closest at the end of METR's record: a doubling every 120 days over the year to December 2025 on the index, and 121 days over the year to February 2026 on METR's measurements. The line that puts the index on METR's scale was fitted that day over the 20 systems both measured, and it is never refitted. The line (30.44 days) and the starting point (187.8 days) did not change. On the day of the switch the part read a doubling every 104 days, 54% of the way; under METR's last figure it had read 43%. Two cautions come with it: the index's figures are test scores translated into a length of task, not tasks anyone timed, and METR's results are one of the tests the index is worked out from, so the two are not fully independent.

Epoch works its index out again as new results come in, so past values move a little. Each week the site keeps a dated copy of Epoch's table, adds any new best system, and adds a new row for a system whose value has moved by half a point or more; no row is ever overwritten. The pictures, the 20 systems and the fitted line are in [the project's working files](https://github.com/jfredson/agi-zeitgeist/tree/main/docs/leg-a-switch-2026-12-20).

## Tried on the past

A test like this should say "not entered" for years when the singularity plainly had not begun, so on October 9th, 2026 I ran it on every quarter from 1995 to 2019. For part A, the measure did not exist that far back, so I used the computing power used to train the record-setting AI systems of each year instead; part D used the World Bank's figures; parts B and C have no measurements before 2019.

**The test said "not entered" in every quarter from 1995 to 2019,** and it would have said so even if parts B and C had been counted as met. That result rests on the economy alone: world growth peaked at 4.57 percent, in 2000, far below the line of 30 percent. In the years when today's AI methods took off, part A reached its line from late 2014 to mid-2016, because the computing power behind the best systems was doubling in under a month. It still did not count, because each of the last three twelve-month stretches has to be faster than the one before. I read that as noise in a stand-in measure, which counts what went into AI rather than what AI could do and swings a lot over a few systems, and I left the lines where they were.

## What the test claims, and what it does not

Crossing the mark would show that four stated measurements reached four stated lines and stayed there for a year. It would not settle which description of the singularity was right, and it would not show that the future has become unknowable.

The test measures the world, and the rest of the site records what people expect. The two are kept apart on purpose, so that what people say never moves the test.

The test also does not say whether any one AI system has become generally intelligent. That narrower question has [its own line](/method/agi-line/), drawn in advance in the same way, and the two never feed each other.

The other pages on how the site works: [the line for AGI](/method/agi-line/), [how a statement is found and sorted](/method/statements/), [how the industry leaders' predictions are recorded](/method/leaders/) and [how the record is kept up to date](/method/keeping-current/).
