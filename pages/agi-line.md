---
title: How the line for AGI works
description: What would have to be true before the AGI Zeitgeist says one public AI system has become generally intelligent, how each part is measured, and where each part stands today.
slug: agi-line
---

The [singularity test](/method/singularity-test/) asks whether progress itself has started to speed up past a point. This page asks a narrower question: has one AI system that anyone can check become generally intelligent? By that I mean a system that has gone from being a tool, which does what it was built and prompted to do, to being an agent, which can find its way through work nobody prepared it for. The two questions are kept apart on purpose, and neither one feeds the other.

The line was adopted on December 17th, 2026, before any reading was published against it. A line can only be changed by a written, dated change that gives its reason, the same rule the singularity test follows.

## Why draw a line at all

Claims that AGI (artificial general intelligence) has arrived are already being made. By December 13th, 2026, the AGI countdown kept by Alan D. Thompson, who writes about AI at LifeArchitect.ai, had [reached 100%](https://lifearchitect.ai/agi/), with the label "Realized in lab: Dec/2026". His gauge moves on his own judgment, adds together demonstrations from different companies, and counts results that nobody outside those companies can check. I wanted a line drawn before the results come in, which says in advance what would count, so that one loud month cannot decide the question.

## What "general" means here

The account comes from my essay [Recognizing AGI: Beyond Benchmarks and Toward a Three-Axis Evaluation of Mind](https://sentient-horizons.com/essays/recognizing-agi-beyond-benchmarks-and-toward-a-three-axis-evaluation-of-mind/). Its idea is that a general mind is judged on three things at once, and not by what it does once, but by how it keeps behaving as the ground shifts under it:

| Part | What it asks | What a test of it looks like |
|---|---|---|
| Availability | Can the system bring what it knows to a field it was not prepared for? | Success on new kinds of task from unfamiliar fields |
| Integration | Does it stay sound when its inputs mislead it or its goals pull against each other? | How far its performance drops under misleading inputs and conflicting demands |
| Depth | Does what it learns stay learned, across separate sessions and long tasks, without being retrained? | Improvement that carries over from one session to the next |

Measuring generality this way is my starting assumption, not a finding. Other accounts are reasonable too: Thompson's bar, for example, is a machine that can do what a median person does, physical work included. Where a given system sits on each of the three parts is a finding, and that is what the line reads.

## The rules

1. **Drawn in advance.** Each part gets one public measure and one line, both fixed before any score is read against them. Changing either is a written, dated change.
2. **Each measure is a stress test, not a fixed quiz.** A fixed public test gets trained on and fills up. When a measure has to be replaced, the replacement is named before the old one stops moving, the two run side by side for a while, and the switch is a written change.
3. **One system, all three parts, at the same time.** A single public system has to clear all three lines at once. Results from different systems are never added together.
4. **It has to last.** The line counts as crossed only when the same system, or a later version of it, clears all three parts in four quarters in a row. If it falls back on any part, the count starts again.
5. **Public evidence only.** A result counts only if anyone can check it or run it again. A company's report on its own system is marked as one and never counts on its own. Demonstrations inside a lab do not count, and a single paper that nobody else has checked moves nothing.
6. **Built so it can fail.** Before the line was adopted, every past system was read against it, and every one came out "not yet".
7. **Physical skill is shown beside the line, not scored.** The three parts do not depend on what a system is made of, so having a robot body is not part of the line.
8. **It is not a claim about consciousness.** The line is about a system going from tool to agent. It says nothing about whether the system has any experience, because intelligence and experience are different questions.
9. **"Not yet measurable" is an allowed reading.** A part with no adequate public measure reads "not yet measurable", and the line cannot be crossed until that part has a measure and the measure is fixed.

## The three measures

### Availability: ARC-AGI, against ARC's own human bar

The measure is the ARC-AGI test, run by the [ARC Prize Foundation](https://arcprize.org/), a nonprofit that tests each system itself on puzzles it keeps out of public hands and publishes the results on its [leaderboard](https://arcprize.org/leaderboard). The current version, [ARC-AGI-3](https://arcprize.org/arc-agi/3), is a set of games a system has never seen, and ARC says that a score of 100% means a system "can beat every game as efficiently as humans". The humans in question are, roughly, the middle performer among the people who finished each level.

- **The line:** 100% on ARC's scale, on the Foundation's own neutral setup (the leaderboard's "Standard" column). Results on a company's own setup (the "Provider adapter" column) are shown but do not count, because the setup is part of what is being tested.
- **The version:** the line is meant to be fixed on ARC-AGI-4, which the Foundation [aims to launch](https://arcprize.org/blog/arc-prize-2026-results-analysis) in the first three months of 2027. Fixing it before launch means that no result on ARC-AGI-4 could have shaped the line. Until then, ARC-AGI-3 on the Standard setup stands in, and the switch is made before ARC-AGI-4 launches.
- **Known faults, stated plainly:** the research group Epoch AI rates ARC-AGI-3 "Flawed" in [its review](https://epoch.ai/benchmarks/arc-agi-3/review) of October 30th, 2026. Its score mixes finishing a level with how few moves the system used, and its setup was changed without a new version number. Epoch also estimates that an average human tester, rather than the middle of those who finished, would score only about 48% on the public set of games. Measured against that tester, today's best systems would already be past this line. I use ARC's bar anyway, because ARC publishes it with each version and anyone can check it, while 48% is one outside estimate for one version.

### Integration: not yet measurable

No public measure today scores the leading systems on how they hold together under misleading inputs and conflicting goals, with a human bar to compare them against. One candidate is being watched. [Princeton's agent reliability tracker](https://hal.cs.princeton.edu/reliability) scores how consistently a system succeeds across repeated tries, and how well it copes when its instructions are reworded. It has no human bar, and its newest scored systems are from early 2026.

### Depth: not yet measurable

No public measure today scores whether what a system learns stays learned across separate sessions. One candidate is being watched. [Continual Learning Bench](https://arxiv.org/abs/2606.05661), published in June 2026, measures how much a system gains by learning as it works, separately from what it could already do. It is one paper that nobody has yet checked, so under rule 5 it cannot carry a line, and the systems it scored are early-2026 ones. One of its results is worth noting: plain learning from the conversation itself did better than systems built with a dedicated memory.

The singularity test already measures how long a task the best AI system can finish on its own. That measure is not reused here, because the same evidence would then be counted twice.

## Where it stands

| Part | Measure | Line | Best public system on December 20th, 2026 | Reading |
|---|---|---|---|---|
| Availability | ARC-AGI-3, Standard setup (standing in for ARC-AGI-4) | 100% on ARC's scale | GPT-6.3 Astra, 83.0% | Below the line |
| Integration | None adequate yet | — | — | Not yet measurable |
| Depth | None adequate yet | — | — | Not yet measurable |

**The line reads "Not yet".** Two of its three parts cannot be measured yet, so it cannot be crossed.

On a company's own setup, GPT-6.3 Astra and the earlier GPT-6.2 Astra both score 100%, which does not count. When the line was adopted, the best Standard score was Claude Fable 5.2's 81.2%. Each Standard run of these systems costs over $20,000 on ARC's leaderboard, and the cost of every counted run is recorded beside its score.

## Tried on the past

Every system on ARC's leaderboard was read against the line on December 13th, 2026. None reached 100% on the Standard setup of ARC-AGI-3, and none had a reading on the other two parts, so every past system reads "not yet". The check will be run again on ARC-AGI-4 when the switch is made.

## A prediction the line could prove wrong

In my Working Positions I hold that today's AI models are [formed, then frozen](https://sentient-horizons.com/positions/lineage-not-life/): what they learn while in use does not change them. If that is right, depth, learning that stays learned, should be the last of the three parts to clear. If a system clears depth before it clears availability or integration, my prediction is wrong, and this page will say so.

## What is still open

ARC's [testing policy](https://arcprize.org/policy) caps a run at $10,000, but its ARC-AGI-3 leaderboard lists Standard runs that cost about twice that. It is not clear which limit, if any, ARC applies to ARC-AGI-3, so no cost limit was fixed when the line was adopted. A limit would change which results count, and setting one would be a written change like any other.

The other pages on how the site works: [the singularity test](/method/singularity-test/), [how a statement is found and sorted](/method/statements/), [how the industry leaders' predictions are recorded](/method/leaders/) and [how the record is kept up to date](/method/keeping-current/).
