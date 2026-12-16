---
title: How a statement is found and sorted
description: Whose words the AGI Zeitgeist records, how their statements about AGI are searched for, how each one is sorted by what it says, and how that sorting is checked.
slug: statements
---

Most of the [home page](/#belief) rests on what a fixed group of people have said about artificial general intelligence (AGI): a machine that can do most of the thinking work a person can. This page explains who those people are, how their words are found, how each statement is sorted by what it says, and how that sorting is checked. Every statement is in [the statements table](/data/statements.csv), with its date, its words and a link to where it was said.

## Whose words are recorded

The people are chosen by a written rule, not by whether their views suit a story, and the list is fixed, so that it cannot drift toward the answer. It was fixed on October 6th, 2026, before the full search of their words began, and it is reviewed twice a year (see [how the record is kept up to date](/method/keeping-current/#the-twice-yearly-review-of-the-panel)). Between reviews, nobody joins or leaves.

There are three groups:

- **The core panel, 25 people.** To be on it, a person needs a public statement about whether or when AGI could arrive from 2017 or earlier, another from 2024 or later, and at least three pieces about where AI is going, from 2017 or earlier, in national newspapers, broadcasters, news agencies or magazines, that name them. A piece the person wrote can count toward the three, but only once. The panel also has minimums so that it is not one-sided: at least six people who doubted, in 2017 or earlier, that AGI would come within decades; at least three based outside the United States and the United Kingdom; at least two philosophers or cognitive scientists; and at least three tied to a company building the most capable AI of its time.
- **The 2020s group, 12 people.** People who became prominent on when AGI will arrive only since 2020, with no public estimate before 2018 and at least one from 2024 or later.
- **The wide list.** Everyone with a dated forecast in [the collection of AI predictions published by AI Impacts](https://aiimpacts.org/miri-ai-predictions-dataset/) and everyone on [TIME's lists of the 100 most influential people in AI](https://time.com/collections/time100-ai/) from 2023 to 2025: 308 names when the panel was fixed. For these people only one statement is taken for each of three periods (2005 to 2015, 2016 to 2022, 2023 onward). It is used to check whether the mix of people speaking has changed, never to follow one person over time.

The 37 people of the first two groups are searched in full, year by year. The table of [who each person is, and why they are on the list](/data/speakers.csv) gives the reason for each.

## How statements are found

Each person on the core panel is searched every year from 2005, and each person in the 2020s group from their first public comment on AI. The searches are the same for everyone:

- three general searches, for the person's name with "AGI prediction", with "artificial general intelligence", and with "human-level" AI;
- for every year, three searches for the person's name and the year with "AGI", with "human-level" intelligence, and with "superintelligence", "singularity" or "self-improving";
- for every year, a search of [YouTube](https://www.youtube.com/) for the person's interviews that year, because leading voices now speak mostly in long recorded interviews;
- the person's own outlets, such as their blog or their posts;
- every search added later because the regular searches missed something (see [how the record is kept up to date](/method/keeping-current/#a-tip-the-searches-missed-improves-them-for-everyone)).

Every search is written down in [the search log](/data/search_log.csv), with what it found, so that anyone can run it again. A year in which nothing turns up is written down too, as a quiet year, so that silence is visible rather than missing.

A video counts only if the person is heard speaking in it, on their own channel, the host's or the event's, or a news channel showing the event whole. A channel that talks over clips or re-cuts them is a report of the interview, not the interview, and it is used only to find the original.

**Counting.** Each distinct passage of an essay, talk or interview is its own statement, so one interview can give several. Where one passage makes separate claims about separate abilities, it gives one statement for each. An interview recorded well before it was published is dated by when it was published.

**What is not a statement.** A passage only about what should be done about AI, such as regulation, a pause, or who should govern it, is not recorded when nothing in it is about what AI can do, when it will come or what it will bring. A passage counts if any of those is in view, even when its main point is policy, and a passage that could be read either way counts.

**Busy years.** Where a person made more than ten statements in one year, all of the following are kept: every statement that gives a timeline, and every statement about whether today's systems already have an ability or are already improving themselves. The rest are kept one in every three, counted in date order from the first, and the count is written in the search log. The busy-year count is redone whenever a statement from that year is found later.

**Pieces written by several people.** A piece written jointly with others counts as one person's own words only when that person is its lead author, the first named in its byline. A forecast in a group piece is the group's wording, and the people named after the first may not have chosen it. A written conversation in which each turn names its speaker counts like an interview, each person for their own turns.

## How each statement is sorted

Each statement is sorted by a written set of rules. The rules sort only what the quoted words and their immediate setting say, not what the speaker is known for or said elsewhere, and not what the article around the quote suggests. The stored quote is at most 60 words, copied exactly.

Each statement is sorted on these questions:

- **Which ability is it about?** Passing for a person in conversation; one narrow task, such as chess or driving; most of the work a person can do, which is what "AGI" or "human-level AI" usually means; abilities beyond people's across the board; or AI improving AI. AI improving AI is split four ways: AI helping people build AI, AI doing parts of AI research on its own, AI changing its own code, and AI improving itself round after round with little human part.
- **Which question does it raise?** Whether it can be built at all, when it will arrive, whether today's systems already have it, whether they can already improve themselves, what would count, what happens when it arrives, what should be done about it, or another concern such as jobs or misinformation. The question the statement leads with is recorded, and so is every question it raises.
- **Does the speaker expect it to exist?** They expect it, they expect it only if something else happens, they say it will not happen, they say they don't know, or they take no position.
- **Do they think it exists now?** They say it exists and point to evidence, they say it exists without pointing to any, they say it does not, they discuss it as a future possibility, or no ability is in view.
- **When?** A year, a range of years, a chance by a year, or words without a number, always with the speaker's own words for the timing.
- **What do they expect to follow, and is it good or bad?**
- **How do they feel about it, and do they think people can shape it?** Excitement, fear and resignation are recorded only where the speaker says so plainly. A plain forecast shows no feeling.
- **How did the statement come about?** Said unprompted, in an interview, in a survey, or quoted inside someone else's article.

Some of the rules that decide hard cases:

- **Silence is never agreement.** A position is recorded only from words the speaker said, and the exact words that carry it are written down beside it. If no such words can be pointed to, no position is recorded.
- **"May", "might" or "could" with a date** means the speaker is unsure. **"Probably", "likely" or "perhaps"** means the speaker expects it, and the statement is marked as open to two readings.
- **"Decades away" and "at least ten years"** mean the speaker expects it, no sooner than that.
- **"It isn't here yet"** is not the same as "it will never come". Neither is "this method will not get us there".
- **A statement open to two readings is marked as such,** never settled by a guess.
- **A report of someone's words,** or a reporter's paraphrase, even in the reporter's own interview, counts as secondhand and is marked as less certain until the original is found. Words in quotation marks count as the speaker's own.
- **A quote from a recording** must be carried word for word by two automatic transcripts made by separate programs. A quote the two do not both carry is marked as unconfirmed and less certain.

## Two groups among the speakers

One chart on the home page sets the dated guesses of the people who build AI against those of the people who study it. "People who build it" are the people on the panel recorded as tied to a company building the most capable AI of its time, and the fifteen industry leaders whose predictions have [their own record](/method/leaders/). Everyone else on the panel is counted among the people who study it. The chart uses the statements that give a year for AI matching people at most work, leaving out those that reject it or take no position, and it shows each group's middle guess, year by year. It does not weight people or drop repeated guesses, and it does not say who is right.

## Surveys, markets and the forum

Beside the panel, the home page shows large surveys of AI researchers, opinion polls, forecasting markets and one online forum. Each keeps its own unit and its own population, and they are never pooled. A new release of a survey is added to an existing series only when its wording is close enough to the earlier one that the two could share one line on a chart; a new wording is a new series.

The forum is r/singularity, a community on [Reddit](https://www.redditinc.com/) for people who expect the singularity. It speaks for that forum, not for the public.

## Who did the sorting, and how it is checked

I wrote the rules for finding and sorting statements. The searching and sorting are done by an AI model, [Claude](https://www.anthropic.com/claude), made by [Anthropic](https://www.anthropic.com/), following those rules. Nobody sorts statements by hand, and these are the checks that are made:

- **Statements added since October 18th, 2026,** whether they came from a tip, the weekly search or the video search, are sorted a second time, separately and without sight of the first sorting, and every disagreement is written in the statement's notes. On December 10th, 2026, 170 of the 966 statements carried such a note.
- **The statements of the full search of October 2026 were sorted once.** A check by three AI models from different companies was planned for them and has not been run. A check by a person, 30 statements for me to sort without seeing the model's answers, was set up and not done.
- **A second sorting by the same model shares that model's blind spots.** For most statements, the check is that the rules are written down and that every statement carries its exact words and its source, so anyone can sort it again.
- **The forum posts** are sorted by three AI models from three different companies, each without seeing the others' answers. The sorting that at least two of them agree on stands; where none agree, the post is marked unresolved. How often each pair agrees is published, and any question the models cannot answer consistently is left out of the charts. Models from different companies can still share blind spots.

If you think a statement is sorted wrongly, [say so here](/disagree/).
