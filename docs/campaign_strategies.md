# Campaign strategies

`scripts/campaign_strategies.py` records which strategies each side used in decided contested projects and measures them against the outcome. The first pilot found no strategy with a clear link to outcomes yet, and few developer strategies in the record text. The measurement holds the county conditions fixed while it does so. Price asked for it on December 15, 2026. He wants to know which strategies go with projects that were approved or blocked, given the conditions each project developed in. The work serves the Build-Out goals R3 (project models) and R4 (the county model). The codes and the measures stay internal: no page or client reads them unless Price decides otherwise.

## How the codes are made

The codebook is `config/campaign_strategies.json`. It lists 8 developer strategies (community payments, redesign, mitigation commitments, early outreach, organised local support, a state siting route, a lawsuit or appeal, reapplication) and 8 opposition strategies (an organised group, hearing turnout, a petition or referendum, electoral pressure, new local rules, a lawsuit or appeal, intervention in a state proceeding, expert evidence). Each code also has a timing: before the decision that settled the project, after it, or unclear.

1. `cards` writes one card for each decided project (blocked or advanced, confirmed or unverified). A card holds the project's record text and leaves off the outcome.
2. A drafting agent and a `blind-reviewer` code the same cards on their own. Each code needs a quote copied word for word from the record text.
3. `apply` keeps only the codes both made with valid quotes. It writes `data/review/campaign_strategies.csv` and the agreement for each code (Cohen's kappa: agreement between the two coders beyond what chance would give, where 1 is full agreement and 0 is chance level) to `data/model/campaign_strategy_agreement.json`. When the two timings differ, the timing becomes unclear.
4. `measure` uses only the codes timed before the decision, since a step taken after it cannot have shaped it. For each strategy it counts the blocked and advanced projects that used it. It also fits a logistic regression (a model of the odds that a project was blocked) of blocked on the strategy plus the county conditions the project outcome model registers (technology, capacity, year, population density, degree share, income and the 2020 vote). It writes `data/model/campaign_strategy_measures.csv` and `data/model/campaign_strategy_report.md`. The result is an adjusted odds ratio (the odds of being blocked with the strategy divided by the odds without it, with the county conditions held fixed; above 1 means more often blocked) with a 90% interval (the range that holds 90% of 1,000 bootstrap estimates). A strategy gets an adjusted odds ratio only when at least 10 projects used it and at least 5 of them ended each way.

## First pilot (December 15, 2026)

The pilot coded all 354 decided projects from their record text, which comes almost entirely from the Sabin Center's summaries. The two coders (the drafting agent and the `blind-reviewer`) agreed on 398 codes. Agreement was high (kappa 0.89 to 1.0) for the common codes. It was lower for the state siting route (0.41): the reviewer marked it 37 times and the drafter 13, as the reviewer counted any state siting review. That code keeps only the 11 cases both coders marked.

What the pilot shows:

- Opposition strategies are well covered. Before the decision, 74 projects had an organised group, 31 had new local rules, 23 had hearing turnout, 23 had an opponent lawsuit or appeal, 19 had a petition and 18 had a state proceeding intervention.
- Developer strategies are sparse in the record text: the Sabin summaries describe the opposition and rarely the developer's campaign. A developer lawsuit or appeal is the most common developer code (23 in all, 17 of them after the decision), and redesign is next (20 in all). However, only 11 redesign codes are timed before the decision, and just 2 of those projects advanced, so no developer strategy has enough cases for an adjusted odds ratio.
- No opposition strategy has a 90% interval that lies wholly above 1 (more often blocked) or wholly below 1 (less often blocked). New local rules come closest: projects with them were blocked 74% of the time against 64% without, an adjusted odds ratio of 1.9 (0.98 to 4.29). Intervention in a state proceeding points the other way, at 50% blocked against 66% (an adjusted odds ratio of 0.52, 0.22 to 1.23). These are leads, not findings.

A sample of 12 confirmed projects was read from news, minutes and court records to test whether real sources add more. They found 27 codes against 18 in the record text, and 8 developer codes against 3, even though 9 of the pages would not open from a cloud session (bot checks and 404s). In that sample, reading sources gave between two and three times as many developer codes. The developer strategies would reach enough cases only with a source reading of every decided project, run from Price's Mac for the sites that block cloud sessions.

## What it is not

A strategy code means the text says the side used it. A project without a code may still have used it. Every coded project drew opposition, so the comparison is between contested projects, not against projects nobody fought. A measure here is an association that holds the county conditions fixed. A causal reading needs a strategy timed before the decision, enough cases and an interval wholly on one side of 1, and none meets all three yet.
