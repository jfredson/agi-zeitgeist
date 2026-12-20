---
title: How the record is kept up to date
description: The AGI Zeitgeist's weekly search of its sources and of every person it follows, how statements sent in by hand are taken in, the rules for busy years and jointly written pieces, and the twice-yearly review of the panel.
slug: keeping-current
---

A record of what people say goes out of date the week it is published. This page explains how the AGI Zeitgeist keeps up: a search of every source and every person, every week; a way in for statements I come across myself; and the rules that stop either of those from tilting the record.

## The weekly search

Every Monday morning, an AI model works through a fixed set of written instructions, which I wrote, and reads the past seven days from every source the site uses. It has four parts:

1. **The four parts of the singularity test.** It checks [Epoch AI's capabilities index](https://epoch.ai/eci) and [METR's](https://metr.org/) measurements for a new AI system, [Anthropic's](https://www.anthropic.com/) measure of the share of its research its AI leads, and, on the first Monday of each month, the [World Bank's figures for world output growth](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=1W). It also looks for new material on how well forecasts of AI have done, and for measures of AI's share of AI research from outside the companies.
2. **Every survey, poll and market the site follows,** for a new release.
3. **Events** of the kinds the site records: open letters, public statements, government actions, reports and AI releases.
4. **Every person the site follows:** the 37 people on the panel and the three industry leaders who are not on it. For each, it runs the searches for the current year, the search of [YouTube](https://www.youtube.com/) for their interviews, a search for the past week's news and a look at their own outlets, plus every search added after a tip (below).

**What it may do on its own** is add: a new reading of a series the site already holds, a new release of a survey already in the record if its wording matches closely enough to share one line on a chart, a new event of a kind already recorded, and new statements by the people it follows, found, checked and sorted under [the same rules as any other statement](/method/statements/).

**What it may not do** is change or delete anything already in the record, change the singularity test or what it scores, put a different measure in place of the one a part of the test is scored on, add a person, or record an industry leader's dated prediction. Anything like that, and anything two readers could disagree on, is flagged for me to decide, with what it would have done and why it stopped. A statement is flagged only when its words cannot be got or it can be read two ways.

Every search it runs is written in [the search log](/data/search_log.csv), and each week's reading is kept as a record of its own in the [readings folder of the public repository](https://github.com/jfredson/agi-zeitgeist/tree/main/data/readings), never edited afterwards.

**How recent each comparison is.** Every chart that compares people says the date through which all of them have been searched for new words, worked out from the search log. Anyone not searched in the last eight days is named in the weekly report, and a comparison is not shared while anyone in it is overdue.

**The week in review.** In a week whose AI news readers are likely to ask about, I may write a [news post](/news/) that sorts what is established from what is only claimed and says what, if anything, it changes on the test. A review changes nothing by itself: anything it mentions enters the record only through the weekly search or a tip, under their rules.

## Statements I send in

Sometimes I come across a person on the panel talking about these questions, in an interview or an article, between searches. Such a tip goes through the same steps as anything the searches find:

1. The source itself is saved, with its date and a record of exactly what was saved and when. Transcripts of other people's interviews are kept privately rather than republished, and the list of what was saved is public.
2. The speaker is checked against the site's lists of people. Someone on none of them is not recorded; their name goes on a list for the next review of the panel.
3. That person's regular searches are run, to see whether they would have found the source.
4. Every passage that bears on the site's questions is taken out and sorted under the same rules, with the same second sorting, as any other statement.

**Every tip counts at once,** in every figure, like any other statement. It is marked "added from a tip" wherever it is shown, and the full list is at the end of this page, with how many each person has. What keeps my own reading from deciding whose words are on the record is the weekly search: everyone on the panel is searched every week, so their new words are found whether or not I happen to read them.

### A tip the searches missed improves them for everyone

When the regular searches did not find something I sent in, the reason is written down. If their wording did not match, for example because the person spoke on a podcast whose page never says "AGI", one better search is added, worded for anyone rather than for that person, and tested to show it finds what was missed. From the next week it is run for every person on the panel, and in every full search. Searches are only ever added, never removed or narrowed. Each is listed at the end of this page with its date and the tip that prompted it.

## Busy years

Where a person made more than ten statements in one year, every statement that gives a timeline is kept, and so is every statement about whether today's systems already have an ability or are already improving themselves. The rest are kept one in every three, counted in date order from the first. Statements are counted by passage, so one long interview can make a busy year on its own. When a statement from that year turns up later, the count is redone, and every count is written in the search log. A passage only about what should be done about AI, with nothing in it about what AI can do, when it will come or what it will bring, is not a statement (see [what is not a statement](/method/statements/#how-statements-are-found)), so it is not counted toward the ten or the one in three.

## Pieces written by several people

A piece written jointly with others counts as a person's own words only when that person is its lead author, the first named in its byline. A forecast in a group piece is the group's wording, and the people named after the first may not have chosen it. Counting it for every author would also count one piece several times. A piece signed by one person alone counts for that person, and a written conversation in which each turn names its speaker counts each person for their own turns, as an interview does.

A piece the person did not lead is still searched for, read and kept, and it can be mentioned in a weekly report, but it adds nothing to the record. Statements and predictions taken from such pieces before this rule was in place stay in the downloadable tables, marked, and are left out of every figure, count and chart. They are listed at the end of this page.

## The twice-yearly review of the panel

The panel is fixed so that it cannot drift toward the story, but people who were not on it when it was fixed can become important voices. So the panel is reviewed twice a year, in January and July, starting in January 2027. Each review reads the list of people heard on the site's questions who are not on the panel, including the lead authors of pieces that panel members co-wrote, and decides whether anyone joins or leaves. Any change is a written, dated change with its reason. Between reviews, the panel stays as it is.

## When a rule changes

A rule here or on the other method pages changes only by a written, dated change that gives its reason. The full record of every change, with the working documents the site is built from, is in [the project's public repository](https://github.com/jfredson/agi-zeitgeist/tree/main/docs).

The other pages on how the site works: [how the singularity test works](/method/singularity-test/), [how a statement is found and sorted](/method/statements/) and [how the industry leaders' predictions are recorded](/method/leaders/).
