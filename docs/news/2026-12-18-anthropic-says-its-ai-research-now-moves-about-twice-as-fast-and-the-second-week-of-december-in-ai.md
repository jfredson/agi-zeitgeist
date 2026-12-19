---
title: Anthropic says its AI research now moves about twice as fast, in large part because of AI, and the second week of December in AI
date: 2026-12-18
status: published
kind: weekly-review
summary: On December 10th, 2026, Anthropic said that its newest internal AI model has crossed a line the company set in advance, for AI speeding up the research that builds AI. Its best estimate is that its progress now runs at about twice its old pace, and that AI help is a large part of the reason. In the same week OpenAI posted proofs, written by an unreleased model, of the abc conjecture and of a wider form of the Riemann Hypothesis, and machine checks of most of the results passed within a day. California's governor ordered the state to prepare to measure AI that improves itself. My test of whether we are entering the singularity does not move, and this post says why.
records: [A, C]
sources:
  - label: Anthropic, "AI R&D Risk Update, December 2026", December 10th, 2026
    url: https://www.anthropic.com/dec-2026-aird-risk-update
  - label: Anthropic, "Alignment Risk Update, December 2026", December 10th, 2026
    url: https://www.anthropic.com/dec-2026-alignment-risk-update
  - label: Anthropic, "Anthropic's Responsible Scaling Policy", updated December 10th, 2026
    url: https://www.anthropic.com/responsible-scaling-policy
  - label: John Power, "Anthropic says 'catastrophic' AI risks have grown since last assessment", Al Jazeera, December 11th, 2026
    url: https://www.aljazeera.com/economy/2026/12/11/anthropic-says-catastrophic-ai-risks-have-grown-since-last-assessment
  - label: Charles I. Jones, Johannes Hermle, Benjamin F. Jones, Anton Korinek, Christopher Tonetti and Peter McCrory, "Recursive self-improvement and the pace of AI progress", Anthropic Institute Working Paper 2026-04, December 10th, 2026
    url: https://anthropic.com/research/working-papers/2026-04
  - label: OpenAI, "Introducing GPT-6.3 Astra", December 11th, 2026
    url: https://openai.com/index/introducing-gpt-6-3-astra/
  - label: Fortune, report on the launch of GPT-6.3 Astra, December 11th, 2026
    url: https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/
  - label: OpenAI, the openai/math repository, history of additions, December 12th, 2026
    url: https://github.com/openai/math/blob/main/history.md
  - label: OpenAI, the openai/math repository, how the results were produced
    url: https://github.com/openai/math/blob/main/README.md
  - label: Andrew Sutherland, independent checks of OpenAI's extended Riemann Hypothesis proof, MIT, updated December 12th, 2026
    url: https://math.mit.edu/~drew/erh/
  - label: Andrew Sutherland, independent checks of OpenAI's abc proofs, MIT, updated December 12th, 2026
    url: https://math.mit.edu/~drew/abc/
  - label: Andrew Sutherland, independent checks of OpenAI's Schanuel proofs, MIT, updated December 12th, 2026
    url: https://math.mit.edu/~drew/schanuel/
  - label: Joseph Howlett, "Math war erupts as OpenAI undercuts Anthropic proof claims", Scientific American, December 12th, 2026
    url: https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/
  - label: Levent Alpöge on X, December 7th, 2026
    url: https://x.com/__alpoge__/status/2130080183470411888
  - label: Governor of California, Executive Order N-16-26, December 11th, 2026
    url: https://www.gov.ca.gov/wp-content/uploads/2026/12/N-16-26-AI-Implementation.FINAL-SIGNED.pdf
  - label: Office of the Governor of California, press release on Executive Order N-16-26, December 11th, 2026
    url: https://www.gov.ca.gov/2026/12/11/governor-newsom-issues-executive-order-advancing-an-emergency-shutoff-caps-on-rsi-and-stronger-encryption-to-inform-pending-legislation/
  - label: StateScoop, "Newsom executive order prepares California for tougher AI safety rules", December 11th, 2026
    url: https://statescoop.com/newsom-executive-order-prepares-california-for-tougher-ai-safety-rules
  - label: The Tim Pool Show, "The Singularity is Here with Elon Musk", December 6th, 2026
    url: https://www.youtube.com/watch?v=JtqP8AufO64
  - label: The Singju Post, transcript of Elon Musk on The Tim Pool Show, December 7th, 2026
    url: https://singjupost.com/elon-musk-interview-with-tim-pool-on-ai-singularity-transcript/
  - label: Anthropic, "Measurements for understanding the pace of AI development inside frontier labs", with the R&D Automation Index
    url: https://www.anthropic.com/institute/measuring-pace-of-ai-development
  - label: Manifold, "Will we get AGI before 2030?"
    url: https://manifold.markets/RemNi/will-we-get-agi-before-2030
  - label: The weekly readings of the Manifold market, as a table
    url: https://agizeitgeist.com/data/aggregates.csv
  - label: Anthropic, "Scaling agentic discovery reveals anomalous biological phenomena", December 17th, 2026
    url: https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena
  - label: Anthropic, Claude Conjectures, December 17th, 2026
    url: https://www.anthropic.com/conjectures
  - label: The singularity test's status, as a table
    url: https://agizeitgeist.com/status.json
---

On December 10th, 2026, [Anthropic](https://www.anthropic.com/) said that its newest internal model, which it calls Model 7, crosses a line the company set in advance for AI speeding up the research that builds AI, and it now rates the danger from that as "uncertain" where in August it rated it "low". In the same week [OpenAI](https://openai.com/) posted claimed proofs of open problems in mathematics, written by a model it has not released, and California's governor ordered the state to get ready to measure AI that improves itself. This review covers the week of December 8th to 14th, and says what the news changes on the [AGI Zeitgeist](https://agizeitgeist.com/), my public test of whether we are entering the singularity.

## Anthropic says the line is crossed

Anthropic's rules for itself, its [Responsible Scaling Policy](https://www.anthropic.com/responsible-scaling-policy), set out lines that trigger extra caution when they are crossed. One of them is called "Automated R&D in key domains". The company counts it as crossed if its AI could replace its whole research staff at a competitive cost, or if AI progress runs at least twice as fast as it used to, in a way that is plausibly due to AI doing research work. "Twice as fast" is defined as "as much progress in one year as one would see in two years at baseline" ([Anthropic's AI research update](https://www.anthropic.com/dec-2026-aird-risk-update)).

The update says the first condition is not met: "This does not mean that we believe our models are capable of fully automating AI R&D—in fact, we believe this is not the case." It says the second one is: "as complements to humans, they are capable of accelerating progress significantly" ([the update](https://www.anthropic.com/dec-2026-aird-risk-update)).

The evidence has two parts. The first is how fast Anthropic's models have been getting better, on a single score of ability that the company builds from many tests, its own version of [Epoch AI](https://epoch.ai/)'s capabilities index. Its central estimate is that the score has been rising 2.17 times as fast since about October 2025 as it did before, from about 15 points a year to about 33, and its range of uncertainty runs from 1.74 to 2.67 times. The second part is how much of that speed is due to AI. Anthropic interviewed researchers about particular advances they had made. Before the middle of 2025 most reported little or no help from AI; by September 2026 they reported "typical speedups of around 2× or more", and some said they would not have made a discovery at all without it ([the update](https://www.anthropic.com/dec-2026-aird-risk-update)). The company's conclusion is that "it seems very plausible (though with significant uncertainty) that we are sped up in aggregate by a factor of 2 or more."

Three cautions are the company's own. Much of the evidence is withheld, "to protect sensitive details of our research and because it could help others". Its quick staff polls, which gave an average speed-up of 12 times, are called "likely a significant overestimate". And AI that does a piece of research from idea to result with no person involved has begun to appear, but "What fully autonomous contributions we do observe are still not a large contributor to overall AI progress" ([the update](https://www.anthropic.com/dec-2026-aird-risk-update)).

On the danger of an AI pursuing goals its makers did not intend, which the company calls misalignment, its rating stays "low", but it says that this danger "has increased since August" and that "Absent measures that might slow the acceleration in AI R&D, we may soon reach a point where our arguments would not support even a 'low' rating" ([Anthropic's policy page](https://www.anthropic.com/responsible-scaling-policy); [the alignment update](https://www.anthropic.com/dec-2026-alignment-risk-update)). The steps it lists are the delay of at least six weeks to training its next large model, already reported in [the review of the last week of November](/news/2026-12-10-anthropic-delays-its-next-model-and-the-last-week-of-november-in-ai/), and a new trial rule: a 14-day wait before a new model is used for research that makes AI more capable ([the update](https://www.anthropic.com/dec-2026-aird-risk-update)). [Al Jazeera](https://www.aljazeera.com/economy/2026/12/11/anthropic-says-catastrophic-ai-risks-have-grown-since-last-assessment) quotes the AI researcher [Roman Yampolskiy](https://en.wikipedia.org/wiki/Roman_Yampolskiy): "The absence of observed dangerous behaviour is not evidence of safety."

The same day Anthropic's research institute published a paper by a group of economists, among them [Charles Jones](https://en.wikipedia.org/wiki/Charles_I._Jones) and [Anton Korinek](https://en.wikipedia.org/wiki/Anton_Korinek), that puts this kind of acceleration into an economic model. It weighs AI taking over research work, which speeds progress, against ideas getting harder to find, which slows it. On the same score of ability, which stands at "around 186 today", the model has it passing 300 by the end of 2028 "in 69 percent of the cases we examine", unless something is done to slow progress, a gap "at least as far above today's frontier as today's frontier is above GPT-2" ([the working paper](https://anthropic.com/research/working-papers/2026-04)). That is a forecast from a model, and the paper presents it as one.

## OpenAI's new model, and Altman on what it is not

On December 11th OpenAI released [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/). Its new feature is a "persistent" setting in which, OpenAI says, the model "can work independently for hours, sometimes for more than a day". Given up to 24 hours per problem, it solved 78.5 percent of a set of hard mathematical research problems that were open when they were first posed, against 67.3 percent without the setting. OpenAI rates it, as it rated the model before it, "High" for "AI self-improvement" under its own safety rules, and "Critical" for cybersecurity ([OpenAI's announcement](https://openai.com/index/introducing-gpt-6-3-astra/)).

[Fortune](https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/) reported that the model has helped speed up OpenAI's research on training its models, and that [Sam Altman](https://en.wikipedia.org/wiki/Sam_Altman) said at the launch that he "wouldn't think of this model as an RSI [recursive self-improvement] model in any way". Recursive self-improvement means AI improving the AI that comes after it, round after round.

## Claimed proofs of open problems in mathematics, and a race to post them

On December 7th [Levent Alpöge](https://x.com/__alpoge__/status/2130080183470411888), the Anthropic mathematician behind November's machine-checked proof of the [Riemann Hypothesis](https://en.wikipedia.org/wiki/Riemann_hypothesis), said that he and a colleague had used Claude, Anthropic's AI, to prove several more open problems, among them the [abc conjecture](https://en.wikipedia.org/wiki/Abc_conjecture). He shared the statements of the results, written in [Lean](https://lean-lang.org/), a language in which a computer checks every step of a proof, but not the proofs ([Scientific American](https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/)).

On December 12th OpenAI posted twelve papers, written by an unreleased internal model, that claim proofs of three open problems in number theory: the abc conjecture, [Schanuel's conjecture](https://en.wikipedia.org/wiki/Schanuel%27s_conjecture), and an extended form of the Riemann Hypothesis that covers a whole family of related functions. In OpenAI's words, the simplest case of it "gives the Riemann hypothesis" ([OpenAI's list of additions](https://github.com/openai/math/blob/main/history.md)). The papers name Alpöge's announcement and say that two of the families of problems overlap with his. OpenAI calls its papers "a form of raw research data, rather than polished academic papers", says that "Some of the unformalized results could have issues", and says that each result in its collection took on average "three hours of ChatGPT Pro thinking compute" ([OpenAI's notes on the collection](https://github.com/openai/math/blob/main/README.md)).

The checks came fast. By the end of December 12th, [Andrew Sutherland](https://en.wikipedia.org/wiki/Andrew_Sutherland_%28mathematician%29) of MIT, who checked November's Riemann proof, had run the Lean proof of the extended Riemann Hypothesis through each of the checks on his page, sealed off from the internet, and every one passed ([his page](https://math.mit.edu/~drew/erh/)). Three of the four abc results passed every check at once. The fourth failed one check, because a small supporting step was written differently in OpenAI's statement of the problem and in its proof. OpenAI then edited the statement file and left the proofs unchanged, and on December 15th Sutherland ran every check again from the start: all four results passed ([his page](https://math.mit.edu/~drew/abc/)). All nine Schanuel results passed every check as well. One last check, which rechecks every step of the proof and of the library it builds on from scratch, ran out of memory after a day and was stopped without rejecting anything; he calls that "Not a verdict", and a second check of the same kind passed ([his page](https://math.mit.edu/~drew/schanuel/)). He adds the caution that matters most: the checks confirm the statements in OpenAI's files, and "whether they say what the papers claim is a separate question, not settled by these checks."

Mathematicians' first reactions were mixed. "We had no idea how to approach it, the proof by OpenAI is very short, and Anthropic has not claimed it," [Hector Pasten](https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/) told Scientific American about Schanuel's conjecture. [David Loeffler](https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/) said that the work "really doesn't seem to use any of the methods of contemporary number theory at all", and others in the article described the two companies as competing to score points ([Scientific American](https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/)). No mathematician has yet said in public that the statements in the Lean files match the problems as mathematicians state them, so none of the three can yet be called solved.

## California prepares to measure AI that improves itself

On December 11th Governor [Gavin Newsom](https://en.wikipedia.org/wiki/Gavin_Newsom) issued [Executive Order N-16-26](https://www.gov.ca.gov/wp-content/uploads/2026/12/N-16-26-AI-Implementation.FINAL-SIGNED.pdf). It directs a state agency to draw up "a draft list of metrics on automated AI research and development", which could be put into force quickly if a law requires AI companies to disclose them, and says the measures "shall be selected to inform deliberations to cap the development and use of RSI". It also asks for guidance on how AI companies should be able to shut a model down in an emergency, and gives the state's technology department 72 hours to start replacing weak codes in state systems with ones "robust to AI and quantum computer enabled attacks" ([the order](https://www.gov.ca.gov/wp-content/uploads/2026/12/N-16-26-AI-Implementation.FINAL-SIGNED.pdf)). The order prepares state agencies and binds no company. The powers it prepares for depend on bills introduced the same week, among them AB 1 by [Rebecca Bauer-Kahan](https://en.wikipedia.org/wiki/Rebecca_Bauer-Kahan) and SB 27, the Keeping Human Control of AI Act, by [Josh Becker](https://en.wikipedia.org/wiki/Josh_Becker_%28politician%29) ([StateScoop](https://statescoop.com/newsom-executive-order-prepares-california-for-tougher-ai-safety-rules)). Neither bill has passed.

## Musk: "we're in the singularity"

One more item from the end of the previous week was widely shared in this one. On [The Tim Pool Show](https://www.youtube.com/watch?v=JtqP8AufO64), released on December 6th, [Tim Pool](https://en.wikipedia.org/wiki/Tim_Pool) said that "a lot of people are saying we're in the singularity now", and [Elon Musk](https://en.wikipedia.org/wiki/Elon_Musk) answered: "Yeah, we're in the singularity, yeah." Asked whether AI was entering recursive self-improvement, he said: "We've been in recursive self-improvement for a while. It's just the time constant of that recursion has shortened." He called superintelligence "the supersonic tsunami", and said there will most likely be billions of robots, and superintelligence "orders of magnitude smarter than all humans combined", in "some sort of an end state that is 10 to 15 years from now" ([the transcript](https://singjupost.com/elon-musk-interview-with-tim-pool-on-ai-singularity-transcript/)). He gave no measurement for any of it.

## After the week: Anthropic's biology paper

On December 17th Anthropic published a paper, [Scaling agentic discovery reveals anomalous biological phenomena](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena), about teams of its AI agents searching public biological data for about eleven weeks, first with its internal Model 4 and then with Model 7. From what they found, the company picked out 270 conjectures, ideas about biology that still have to be tested, and released them as [Claude Conjectures](https://www.anthropic.com/conjectures). The paper says that the number of its most highly rated leads for each billion tokens of the agents' output (a token is a small piece of text) rose "about tenfold" after the switch to Model 7, and "about 50-fold across six models" in runs of a day each ([the paper](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena)). It gives two limits of its own. The two periods "also differed in data, prompts, and number of agents", so the newer model is not the only thing that changed. And "All grading was performed by Model 7", which means that the company's newest model rated every lead, including the ones that it had found itself ([the paper](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena)). The paper's words are "leads" and "conjectures", not discoveries, and it calls Model 7 "internal", not unreleased. Because the figures come from one project, are rated by the company's own model and are given only in charts, they are not added to the records here.

## The forecasts

On the prediction market [Manifold](https://manifold.markets/RemNi/will-we-get-agi-before-2030), the chance that AGI (a machine that can do most of the thinking work a person can) arrives before 2030 stood at 57 percent on December 14th, against 55 percent a week earlier ([the weekly readings](https://agizeitgeist.com/data/aggregates.csv)).

## What it changes here

My test of whether we are entering the singularity has four parts: how fast AI's abilities are growing, whether forecasts about AI have stopped working, how much of the work of building AI is done by AI, and whether the economy grows far faster than it ever has. All four have to cross a line fixed in advance before I will say we have entered it. The headline stands at 32 percent of the way, averaged over the three parts that can be measured, with the economy still at none of the way ([the test's status](https://agizeitgeist.com/status.json)).

Anthropic's update is about the question that the third part of my test asks. Even so, it does not move that part, because the update and the test measure different things. My test counts the share of the work of building AI that AI does, and its line is half. The number it reads is Anthropic's own, from August 2026: its AI led 26 percent of the company's research work ([Anthropic's measure](https://www.anthropic.com/institute/measuring-pace-of-ai-development)). The December update gives a speed-up instead of a share: how much faster the work goes with AI than without it. A speed-up of two does not mean that AI does half the work, a point the update makes itself: when AI takes over building and testing, researchers spend more of their time on ideas, which they still mostly come up with themselves. The update does not give a new share, but it says Anthropic will report "many similar metrics soon in a forthcoming public artifact" ([the update](https://www.anthropic.com/dec-2026-aird-risk-update)). If that report gives a new share, it enters the record through the weekly reading.

The first part, how fast AI's abilities are growing, does not move either. It reads [METR](https://metr.org/)'s measure of how long a task AI can finish, and asks whether the time it takes for that length to double has fallen to about a month. Anthropic's 2.17 times is a change in how fast a different score rises, and none of this week's news gives a new METR figure. The economists' forecast is a forecast of that different score as well, so the second part, which will one day score forecasts of METR's measure against what happened, has nothing to score.

The statements from Altman, Musk and Anthropic's update are for the record of what experts and companies say, and they enter it through the weekly reading, not through this post. In one week they gave three different answers to one question. Musk, who founded xAI, said that AI improving itself has already begun; Altman said that his newest model is not that; and Anthropic said that its AI is now a large part of why its research moves about twice as fast, while still not doing the research alone. Only Anthropic's answer sets out how it was measured, though much of its evidence is withheld.

What to watch next: Anthropic's promised report of research-speed figures, and whether it gives a share; the list of measures California's agency drafts, and whether AB 1 or SB 27 passes ([StateScoop](https://statescoop.com/newsom-executive-order-prepares-california-for-tougher-ai-safety-rules)); whether mathematicians confirm that the Lean statements of OpenAI's proofs say what the problems say, and whether Alpöge publishes his proofs; and whether OpenAI publishes the proposal for shared limits that Altman described the week before.
