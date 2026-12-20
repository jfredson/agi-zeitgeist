# A measurable line for AGI

**Status: adopted 2026-12-17 (amendment A51 in `docs/amendments.md`); proposed 2026-12-13. Shown
on the site since 2026-12-20 at /method/agi-line/ (source `pages/agi-line.md`), on John's word.**
The frozen values are in `docs/agi-line-thresholds.json`. Changing any of them is an amendment
entry, never a quiet edit.

This line is separate from the test of whether we are entering the singularity
(`docs/singularity-entry-definition.md`). That test asks whether progress itself is speeding up
past a point. This line asks a narrower question: has one public AI system become general, in the
sense of going from a tool to an agent. The two are kept apart on purpose, and neither feeds the
other.

## 1. Why there is a line at all

Position #65 in the Sentient Horizons record of positions says a threshold is a line drawn in
advance, and that the change from tool to agent "has no line drawn for it yet". On
2026-12-13 a public countdown run by Alan D. Thompson reached 100% with the label "Realized in lab:
Dec/2026" (see `docs/panel-candidates.md`). His gauge moves by his own judgment, adds up
demonstrations from different labs, and counts results no outsider can check. The point of this
document is to say what would count here instead, before anything is scored, so that a loud month
cannot decide it.

## 2. What AGI means on this account

The account is the one in the essay
[Recognizing AGI: Beyond Benchmarks and Toward a Three-Axis Evaluation of Mind](https://sentient-horizons.com/essays/recognizing-agi-beyond-benchmarks-and-toward-a-three-axis-evaluation-of-mind/).
A general mind is judged on three things at once, and "not by what a system does once, but by how
it continues to behave as the ground keeps shifting beneath it":

| axis | what it asks | what a test of it looks like |
|---|---|---|
| availability | can the system bring what it knows to a field it was not prepared for | success on new tasks from unfamiliar fields |
| integration | does it hold together when its inputs mislead or its goals conflict | how far performance drops under misleading inputs and conflicting constraints |
| depth | does what it learns stay learned, across sessions and long tasks, without retraining | improvement that carries over from one session to the next |

This is the account's own premise, not a finding (method rule D4 in the Sentient Horizons record:
every claim is graded as a finding, a prediction or a premise). Thompson's bar, a machine that
does what a median person does, physical tasks included, is a different account, not a wrong one.
Where a system sits on each axis is a finding.

## 3. The rules

1. **Drawn in advance.** Each axis gets one public measure and one line, frozen before any score
   is read against it. A change to either is an amendment.
2. **Each measure is a stress test, not a fixed quiz.** A fixed public test gets trained on and
   fills up. When a measure has to be replaced, the successor rule of the singularity test
   applies: the replacement is named before the old one stops moving, the two run side by side
   for a while, and the switch is an amendment.
3. **One system, all three axes, at the same time.** One public system has to clear all three
   lines at once. Results from different systems are never added together.
4. **It has to last.** The line counts as crossed only when the same system, or a later version
   of it, clears all three in four quarters in a row, the same persistence the singularity test
   asks for. If it falls back on any axis, the count starts again.
5. **Public evidence only.** A result counts only if anyone can check it or pull it again. A
   company's report on its own system is marked as one and never counts alone. Demonstrations
   inside a lab do not count. A single paper nobody else has checked moves nothing (method rule D3).
6. **Built so it can fail.** Before the line is adopted, every past system is read against it and
   must come out "not yet" (section 6).
7. **Physical skill is shown beside the line, not scored.** The three axes do not depend on what a
   system is made of, so a robot body is not part of the line. Robot evidence is shown next to it,
   the way robots doing paid work are shown next to part D of the singularity test (A33).
8. **It is not a claim about consciousness.** The line is about a system going from tool to agent.
   It says nothing about whether the system has experience (position #8: intelligence, sentience
   and consciousness are kept apart).
9. **"Not yet measurable" is an allowed reading.** An axis with no adequate public measure reads
   "not yet measurable", the way part B of the singularity test does now, and the line cannot be
   crossed until that axis has a measure and the measure is frozen.

## 4. The three measures

### Availability: ARC-AGI, against ARC's own human bar

- **Who runs it:** the [ARC Prize Foundation](https://arcprize.org/), a nonprofit that runs each
  system itself on test sets it keeps out of public hands, and publishes the results on its
  [leaderboard](https://arcprize.org/leaderboard).
- **The human bar:** ARC's own. On ARC-AGI-3, a score of 100% means a system "can beat every game
  as efficiently as humans" ([ARC-AGI-3 page](https://arcprize.org/arc-agi/3)), where the humans
  are the median of the people who finished each level. ARC publishes a human bar with every
  version ([testing policy](https://arcprize.org/policy)), so the bar for the next version exists
  before any system is scored on it.
- **The line:** 100% on ARC's scale, on the Foundation's own neutral setup (the "Standard" column
  of the leaderboard). Results on a lab's own setup (the "Provider adapter" column) are shown but
  do not count, because the setup is part of what is being tested.
- **The version:** the line is meant to be frozen on ARC-AGI-4, which the Foundation's
  [2026 results post](https://arcprize.org/blog/arc-prize-2026-results-analysis) says it aims to
  launch in the first quarter of 2027. Freezing before launch means no result on it could have
  shaped the line. Until then, ARC-AGI-3 on the Standard setup stands in, and the switch to
  ARC-AGI-4 is an amendment made before ARC-AGI-4 launches.
- **Where it stands on 2026-12-13:** the best Standard result is Claude Fable 5.2 at 81.2%
  (released 2026-11-09). So no system has reached the line. On a lab's own setup, GPT-6.2 Astra
  reaches 100%, which does not count.
- **Known faults, stated plainly:** Epoch AI rates ARC-AGI-3 "Flawed" in its
  [review of 2026-10-30](https://epoch.ai/benchmarks/arc-agi-3/review). Its score mixes finishing
  levels with how few moves were used, and its setup and system prompt have changed without a new
  version number. Epoch also estimates that an average tester, rather than the median person who
  finished, would score about 48%. Against that person, today's best systems would already be past
  the line on this axis. The line uses ARC's bar because ARC publishes it and anyone can pull it
  again, while the 48% is one outside estimate for one version.

### Integration: not yet measurable

No public measure today scores the leading systems on how they hold together under misleading
inputs and conflicting goals, with a human bar to compare against. One candidate is watched:

- [Princeton's agent reliability tracker](https://hal.cs.princeton.edu/reliability) scores how
  consistent a system is across repeated runs and how well it holds up when its instructions are
  reworded. It has no human bar; its newest scored systems are from early 2026 (its page says it
  has not yet evaluated Claude Opus 4.8); and its own findings say its tool-failure and format
  scores are near the top for most systems, so only the reworded-instructions score still
  separates them.

### Depth: not yet measurable

No public measure today scores whether what a system learns stays learned across separate
sessions. One candidate is watched:

- [Continual Learning Bench](https://arxiv.org/abs/2606.05661) (submitted 2026-06-04) scores how
  much a system improves over a copy of itself wiped clean before each task. It is one paper that
  nobody has yet checked (so under method rule D3 it cannot carry a line), its systems are early
  2026 ones, it has no human bar, and its learning happens within one run of tasks rather than
  across separate sessions. In its results, plain learning from the conversation itself beat
  systems built with a dedicated memory.

METR's task-length measure is not reused for depth, because the pace part of the singularity test
already uses it, and the same measure would then be counted twice.

## 5. The reading today

| axis | measure | line | best public system on 2026-12-13 | reading |
|---|---|---|---|---|
| availability | ARC-AGI-3, Standard setup (stand-in for ARC-AGI-4) | 100% on ARC's scale | Claude Fable 5.2, 81.2% | below the line |
| integration | none adequate | — | — | not yet measurable |
| depth | none adequate | — | — | not yet measurable |

**The line reads "Not yet".** Two of its three axes cannot be measured, so it cannot be crossed.

## 6. The past-systems check

Every system on the ARC leaderboard was read against the line on 2026-12-13. None reaches 100% on
the Standard setup of ARC-AGI-3, and none has an integration or depth reading, so every past
system reads "not yet". The check is to be run again on ARC-AGI-4 at the switch.

## 7. A prediction the line can get wrong

Position #35 in the record of positions says today's models are "formed, then frozen": what they
learn in use does not change them. If that is right, depth should be the last of the three axes to
clear. If a system clears depth before it clears availability or integration, the prediction is
wrong, and the record will say so.

## 8. Left open when the line was adopted

- **A cost limit.** ARC's [testing policy](https://arcprize.org/policy) says each run is capped at
  $10,000, but its leaderboard lists ARC-AGI-3 Standard runs costing $21,900 (Claude Fable 5.2)
  and $29,500 (GPT-6.2 Astra). It is not clear which limit, if any, ARC applies to ARC-AGI-3, so no
  cost limit was frozen when the line was adopted on 2026-12-17, and the cost of each counted run is recorded beside its score. A limit
  would change which results count.
- **Where it shows on the site.** Since 2026-12-20, on the page /method/agi-line/, written for
  visitors from this document, with a link from the singularity test's page. No panel on the home
  page yet. The reading on that page was taken 2026-12-20: GPT-6.3 Astra at 83.0% on the Standard
  setup (cost $22.1K, dated 2026-12-11 on the leaderboard), below the line.
