---
title: Anthropic delays its next AI model, OpenAI asks for shared limits, and what the last week of November in AI changes on the AGI Zeitgeist
date: 2026-12-10
status: draft
kind: weekly-review
summary: On November 30th, 2026, the heads of Anthropic and OpenAI both called for limits on how fast AI may be used to improve itself, and Anthropic put back the training of its next model by at least six weeks. In the same week an AI system at Google posted proofs about factoring large numbers that it says it produced with no human help beyond the first instruction, the machine checks of the AI-assisted Riemann proof finished, and Shane Legg of Google DeepMind raised his forecast for AGI before 2028. My test of whether we are entering the singularity does not move, and this post says why.
records: [A, C]
sources:
  - label: Jakub Pachocki, "Perplexity and Intelligence", OpenAI, November 22nd, 2026
    url: https://openai.com/index/perplexity-and-intelligence/
  - label: METR, "Interpreting a recent acceleration in pretraining loss", November 24th, 2026, updated November 30th and December 4th
    url: https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/
  - label: Dario Amodei, "We Must Pace the Frontier, Part 2", November 2026
    url: https://darioamodei.com/post/we-must-pace-the-frontier-part-2
  - label: TechCrunch, "Anthropic delays its next AI model as Amodei calls for laws to slow the frontier", November 30th, 2026
    url: https://techcrunch.com/2026/11/30/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier/
  - label: Sam Altman and Greg Brockman, "People must remain in control of the future", OpenAI, November 30th, 2026
    url: https://openai.com/index/people-must-remain-in-control-of-the-future/
  - label: METR, "Measuring AI Uplift on a Fixed Research Task", November 30th, 2026
    url: https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/
  - label: Cogentic research papers, Google Research, October 30th to December 2nd, 2026
    url: https://github.com/google-research/google-research/tree/master/cogentic_research_papers
  - label: Cogentic, "Unconditional Integer Factorization in Time L_N[1/3, O(1)]", November 25th, 2026
    url: https://github.com/google-research/google-research/tree/master/cogentic_research_papers/integer_factorization
  - label: Cogentic, "Discrete Logarithms in Finite Fields of Fixed Characteristic in Sub-Quasi-Polynomial Time", November 25th, 2026
    url: https://github.com/google-research/google-research/tree/master/cogentic_research_papers/discrete_logarithm
  - label: OpenAI, "The matrix multiplication exponent is nine fourths", November 24th, 2026
    url: https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026
  - label: Andrew Sutherland, independent checks of the Riemann proof, MIT, updated November 27th, 2026
    url: https://math.mit.edu/~drew/grh/
  - label: Luke Sernau, a shorter Lean proof of the Generalized Riemann Hypothesis, November 25th, 2026
    url: https://github.com/lsernau/grh-lean
  - label: Anurag Sahay, Will Sawin and Lior Silberman, "G.R.H. Polymath", on Terence Tao's blog, November 24th, 2026
    url: https://terrytao.wordpress.com/2026/11/24/g-r-h-polymath/
  - label: Gary Marcus, on the Riemann proof, November 22nd, 2026
    url: https://garymarcus.substack.com/p/levent-alpoge-has-solved-the-riemann
  - label: Andrew Ng, letter in The Batch, issue 381, November 27th, 2026
    url: https://www.deeplearning.ai/the-batch/issue-381/
  - label: Shane Legg on X, November 25th, 2026, with the reply above it
    url: https://x.com/ShaneLegg/status/2125672365061267760
  - label: Post Publius, "The 14-Minute Hack Has One Source", checked November 23rd, 2026
    url: https://postpublius.com/articles/the-14-minute-hack-has-one-source.html
  - label: CIO, on the US-China AI incident channel, November 24th, 2026
    url: https://www.cio.com/article/4252273/your-ai-incident-clock-is-already-running-the-us-china-channel-hasnt-said-what-starts-it.html
  - label: Fortune, "Inside Anthropic's culture clash", November 28th, 2026
    url: https://fortune.com/2026/11/28/anthropic-ipo-culture-clash-ai-safety-effective-altruism/
  - label: Tyler Cowen, "Disempowerment vs. net disempowerment", Marginal Revolution, November 28th, 2026
    url: https://marginalrevolution.com/marginalrevolution/2026/11/disempowerment-vs-net-disempowerment.html
  - label: Manifold, "Will we get AGI before 2030?"
    url: https://manifold.markets/RemNi/will-we-get-agi-before-2030
  - label: The weekly readings of the Manifold market, as a table
    url: https://agizeitgeist.com/data/aggregates.csv
  - label: The singularity test's status, as a table
    url: https://agizeitgeist.com/status.json
---

On November 30th, 2026, the heads of the two largest AI companies each asked, in writing and on the same day, for limits on how fast AI may be used to build better AI. One of them also put back the training of his company's next model. The same week brought more results from AI in mathematics, including proofs about factoring large numbers that a system at Google says it produced on its own. This review covers the week of November 24th to 30th. A second review, published alongside it, covers the first week of December, when US security agencies said AI had found weaknesses in codes in use today ([that review](/news/2026-12-10-ai-found-weaknesses-in-codes-in-use-today-and-the-first-week-of-december-in-ai/)). Both say what the news changes on the [AGI Zeitgeist](https://agizeitgeist.com/), my public test of whether we are entering the singularity.

## Two AI companies ask for limits on AI improving itself

The question of whether AI is speeding up the work of building AI is the centre of the singularity idea, and this week the two leading AI companies each answered part of it themselves.

The week began with a figure that [OpenAI](https://openai.com/) had kept private. On November 22nd, its chief scientist, [Jakub Pachocki](https://openai.com/index/perplexity-and-intelligence/), published how well each of its models since 2022 predicts text it has never seen, a score researchers call "perplexity", where lower is better. The score fell from about 0.99 for the model behind the first ChatGPT to below 0.8 now, and he wrote that reaching these levels came with "transformative capabilities in fields like cybersecurity and mathematics". He wrote that a similar burst of progress, helped by AI's own work on research, could come "as soon as 2027", and he proposed that the companies agree on limits they would not pass until their ability to watch what AI does catches up ([his post](https://openai.com/index/perplexity-and-intelligence/)).

[METR](https://metr.org/), the research group whose measurements one part of my test is built on, studied the figures and published its reading on November 24th ([METR's note](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/)). Since early 2026, it found, the score has been falling roughly 4 to 10 times faster than it did from 2022 to 2025, depending on how the trend is drawn. It added strong cautions. The figures come from one set of text drawn from OpenAI's own code, so the trend may not hold for other text. The models' scores on ordinary tests have not sped up to match. And "METR does not have a consensus view on this." It asked every AI company to publish the same kind of figure, and Microsoft has since done so for its own models.

On November 30th, Anthropic's chief executive, [Dario Amodei](https://en.wikipedia.org/wiki/Dario_Amodei), published an essay calling for laws to set the pace of AI ([his essay](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)). He wrote that [Anthropic](https://www.anthropic.com/) had "delayed the pretraining of our next model by at least six weeks, from November to January", so that it could strengthen its security and its work on keeping AI's goals in line with ours, and that it would wait longer if it is not satisfied by January. More than a hundred more of its technical staff are moving to that work. He described "full" self-improvement, in which AI builds its own successor without people, as something AI "isn't yet capable of", though it "may be capable of it in the near future". He proposed a legal waiting period, at first 60 to 90 days, before a much more capable model may be used to help build the next one, and he wrote that Anthropic will try a 14-day wait itself ([his essay](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)). Critics answered that this is not enough. Andrew Yoon, head of research at the safety group CivAI, told TechCrunch: "Nothing he proposes would stop AI progress from dramatically accelerating from where it is today" ([TechCrunch's report](https://techcrunch.com/2026/11/30/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier/)).

The same day, OpenAI's chief executive, [Sam Altman](https://en.wikipedia.org/wiki/Sam_Altman), and its president, [Greg Brockman](https://en.wikipedia.org/wiki/Greg_Brockman), wrote that OpenAI would rather never build superintelligence than build it in a way that gives up human control. "This is a commitment every frontier lab should be willing to make," they wrote. They proposed limits on how far AI may outpace people, which would loosen as the methods for keeping it safe improve, and they named Pachocki's perplexity score, used with other tests, as the most promising way to measure where those limits sit. The first limit, they wrote, should turn on whether people can still watch what the models do. They also said that OpenAI had paused the training and testing of its most capable models in September to do safety and security work ([their post](https://openai.com/index/people-must-remain-in-control-of-the-future/)).

A small study published the same day shows how hard the underlying question is to measure. METR gave developers either a newer or an older Anthropic model and timed how long they took to reach the same result on an eight-hour task ([METR's study](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/)). Those with the newer model got there about 1.8 times faster. But only 14 people took part, so the difference was not statistically reliable, and METR says that "much of the work is closer to software engineering" than to research at the frontier.

Read together, these are the heads of the two largest AI companies saying, on the same day, that AI is starting to speed up its own development and that the industry should agree on limits. Neither gave a measured share of the work that AI now does, and Amodei's own words are that AI cannot yet build its successor.

## AI mathematics

The week's results in mathematics were striking on their own, and two of them were about the sums that the codes protecting the internet rest on.

On November 25th, researchers at Google posted six papers produced by Cogentic, a system they built that uses Google's AI to find and write proofs ([the Cogentic papers](https://github.com/google-research/google-research/tree/master/cogentic_research_papers)). The factoring paper says there was "no human interaction other than the initial prompt" in producing the proof, and that a version checked by computer in [Lean](https://lean-lang.org/), a language in which every step of a proof is checked by a program, is finished but will be released separately ([the factoring paper](https://github.com/google-research/google-research/tree/master/cogentic_research_papers/integer_factorization)). That paper is about breaking a large number into its prime factors, the problem that the widely used [RSA](https://en.wikipedia.org/wiki/RSA_cryptosystem) code rests on. It proves that a particular method always finishes within a certain time, without relying on any unproved assumption. The method used in practice today, the [general number field sieve](https://en.wikipedia.org/wiki/General_number_field_sieve), is believed to run at the same broad rate, but that belief rests on assumptions nobody has proved. The paper does not claim a faster attack; its advance is the proof. A second paper does the same kind of thing for the [discrete logarithm problem](https://en.wikipedia.org/wiki/Discrete_logarithm), the hard sum behind another family of codes, in a special kind of number system ([the discrete logarithm paper](https://github.com/google-research/google-research/tree/master/cogentic_research_papers/discrete_logarithm)). No other mathematicians have reviewed the papers yet, the computer-checked versions are not public, and the folder that holds them says "This is not an official Google product."

On November 24th, OpenAI posted a paper claiming to settle exactly how fast, in principle, large grids of numbers can be multiplied together, one of the most basic operations in computing ([OpenAI's paper](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026); [background](https://en.wikipedia.org/wiki/Computational_complexity_of_matrix_multiplication)). The paper is credited only to "OpenAI" and does not say what part AI played, and the part checked by computer covers a narrower case than the full claim. Finding the fastest way to multiply these grids has been a central question in computer science, so if the claim holds it matters, but nobody outside OpenAI has checked it yet.

The proof of the [Riemann Hypothesis](https://en.wikipedia.org/wiki/Riemann_hypothesis) from the last review is now on firmer ground. [Andrew Sutherland](https://math.mit.edu/~drew/grh/) of MIT reported on November 27th that "All checks have finished". Several checking programs written independently of one another accept the proof, and a separate rebuild, on another machine cut off from the network, produced exactly the same result, byte for byte ([his checks](https://math.mit.edu/~drew/grh/)). On November 25th Luke Sernau and colleagues at Anthropic posted a much shorter version, about 76,000 lines in its most compact form, against about seventeen million in the original ([the last review](/news/2026-11-21-a-checked-proof-of-the-riemann-hypothesis-and-the-week-in-ai/)). They write that "No mathematician has read it through, and no paper comes with it" ([the shorter proof](https://github.com/lsernau/grh-lean)). The work of turning the machine proof into one people can follow has started in public: on November 24th three mathematicians, Anurag Sahay, Will Sawin and Lior Silberman, launched an open collaboration on [Terence Tao](https://en.wikipedia.org/wiki/Terence_Tao)'s blog, aiming at "a human-readable and understandable proof" ([their post](https://terrytao.wordpress.com/2026/11/24/g-r-h-polymath/)).

Two sceptical readings are worth setting beside this. [Gary Marcus](https://en.wikipedia.org/wiki/Gary_Marcus), a cognitive scientist who writes often about the limits of today's AI, wrote on November 22nd that the proof is "truly, genuinely amazing", but that "the results do not mean that AGI has arrived, or anything like that", because a human mathematician was still needed to guide the work ([his post](https://garymarcus.substack.com/p/levent-alpoge-has-solved-the-riemann)). [Andrew Ng](https://en.wikipedia.org/wiki/Andrew_Ng), who co-founded and led Google Brain, Google's AI research team, made a related point on November 27th. AI is very strong where an answer can be checked, as a proof can, and its "far weaker performance on unverifiable tasks that require judgement means much work remains for people to do" ([his letter](https://www.deeplearning.ai/the-batch/issue-381/)).

## A forecast held since 2010 moves

[Shane Legg](https://en.wikipedia.org/wiki/Shane_Legg), a co-founder of [Google DeepMind](https://deepmind.google/), has put AGI (a machine that can do most of the thinking work a person can) at about 2028 since at least 2010, when he wrote that he would "keep the prediction unmoved at 2028" ([the record](/claims/#2010-12-10-legg-human-level-agi-mean-2028)). In December 2025 he guessed that what he calls minimal AGI was "probably about two" years away ([the record](/claims/#2025-12-11-legg-minimal-agi-about-two-years)). On November 25th, asked on X whether his timeline had changed, he answered: "Actually, yes. I now think it's over 50% likely that we'll have Minimal AGI before 2028." In a further reply he wrote: "ATM, I'd estimate 65%" ([his posts](https://x.com/ShaneLegg/status/2125672365061267760)).

The market the record follows moved a little in the same direction. On the betting site [Manifold](https://manifold.markets/RemNi/will-we-get-agi-before-2030), the chance that AGI arrives before 2030 stood at 52 percent on November 30th, against 51 percent on November 23rd ([the weekly readings](https://agizeitgeist.com/data/aggregates.csv)).

## The last review's open stories

Three stories from the last review are where they were. Nobody else has confirmed David Kennedy's account of a break-in by AI programs that took fourteen minutes, and the victim has not been named ([Post Publius](https://postpublius.com/articles/the-14-minute-hack-has-one-source.html)). Neither the US nor the Chinese government has published the AI "guardrails" the President spoke of after meeting Xi Jinping, and for the channel the two countries agreed for reporting AI incidents, "No public announcement says what triggers a report" ([CIO](https://www.cio.com/article/4252273/your-ai-incident-clock-is-already-running-the-us-china-channel-hasnt-said-what-starts-it.html)). And Fortune's report on November 28th on Anthropic's culture after its share sale gives no reply from the company to the MisAnthropic Statement; asked about its culture, a spokesperson said "We remain true to our vision to build AI systems that put safety and humans at the center" ([Fortune](https://fortune.com/2026/11/28/anthropic-ipo-culture-clash-ai-safety-effective-altruism/)).

Among the economists, [Tyler Cowen](https://en.wikipedia.org/wiki/Tyler_Cowen) wrote on November 28th that arguments about AI taking power away from people "are long on emotion and short on social science", and asked whether what AI does to give people power outweighs what it takes away ([his post](https://marginalrevolution.com/marginalrevolution/2026/11/disempowerment-vs-net-disempowerment.html)).

## What it changes here

My test of whether we are entering the singularity has four parts: how fast AI's abilities are growing, whether forecasts about AI have stopped working, how much of the work of building AI is done by AI, and whether the economy grows far faster than it ever has. All four have to cross a line fixed in advance before I will say we have entered it. The headline stands at 32 percent of the way, averaged over the three parts that can be measured, with the economy still at none of the way ([the test's status](https://agizeitgeist.com/status.json)).

None of the week's news moves it. OpenAI's figures and METR's reading of them bear on pace, but the pace part is built on METR's measurements of how long a task AI can finish on its own, and the perplexity score is a different measure that my rules do not include. Adding it would be a change to the method, made in advance and in public, and not something I can do because the numbers are interesting. The part about AI doing AI research counts a measured share of the work. Neither Amodei's essay nor METR's small study gives one, and Amodei's own words are that AI cannot yet build its successor. The mathematics results are results in mathematics, not in building AI, and give no number that any part of the test uses. Legg's new forecast is a statement for the record of what experts say, and it enters that record through the weekly reading, not through this post.

The week does show where the argument now sits. The heads of two of the largest AI companies wrote proposals for limiting how fast AI may be used to build AI, while one of them said AI cannot yet do the whole job. The question they were answering was how fast this should be allowed to go, not whether it can happen.

What to watch next: whether Anthropic starts training its next model in January or waits longer; whether OpenAI and Anthropic agree on any shared limit, and how it is measured; whether other AI companies publish their training figures, as METR has asked them all to do; and outside reviews of Google's factoring papers and OpenAI's multiplication paper.
