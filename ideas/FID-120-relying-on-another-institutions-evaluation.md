# FID-120: When Can One Institution Rely on Another's Evaluation?

Status: `seed`

Primary area: `governance-readiness`

Additional areas: `evaluation-science`, `grounding-truthfulness`

Application domains: `cross-domain`, `public-sector-and-civic-life`, `finance`

Specific context: Two institutions decide whether to accept each other's evaluation of an AI agent instead of repeating it, despite different evidence, methods and decision rules.

Primary need: evaluation methodology, conformity assessment and regulatory practice, decision analysis, and teams willing to evaluate a shared synthetic case independently

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-120%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-120) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When two independent teams evaluate the same AI agent and reach different conclusions,
how much of the difference comes from different evidence, how much from different
methods, and how much from different decision rules? When is the difference large enough
that one institution should not adopt the other's result without its own check?

## Why It Matters

A regulator, a procurement office and a professional body may each need to decide
whether one AI agent is fit for benefits administration, lending or care coordination.
Repeating every evaluation is costly; adopting another body's verdict is risky if the
two would have decided differently on the same facts.

In some regulated fields, recognition of outside results follows an assessment of the
other party. Under the EU–US mutual recognition agreement for medicines inspections,
teams had been [auditing and assessing each other's supervisory systems since May
2014](https://www.ema.europa.eu/en/news/two-additional-countries-benefit-eu-us-mutual-recognition-agreement-inspections-0)
before the FDA relied on inspection results from 24 EU member states in 2019.
Accreditation bodies that sign the [ILAC Mutual Recognition
Arrangement](https://ilac.org/ilac-mra-and-signatories/) are peer evaluated under
ISO/IEC 17011, and the arrangement aims to remove the need for additional testing or
inspection.

AI evaluators have begun to test together. In the [third joint testing
exercise](https://www.aisi.gov.uk/blog/international-joint-testing-exercise-agentic-testing)
of the International Network of AI Safety Institutes, since renamed (July 2025; [full
report](https://arxiv.org/abs/2601.15679), Seah et al., preprint, 2026), participants
focused on methodology rather than results. They noted from earlier exercises that small
methodological changes can have a large impact on outcomes, and that judge models
frequently disagreed with human annotators on agent trajectories. The [US and UK
pre-deployment evaluation of
o1](https://www.aisi.gov.uk/blog/pre-deployment-evaluation-of-openais-o1-model)
(December 2024) published biology findings from one institute's testing only. The
[Holistic Agent Leaderboard](https://arxiv.org/abs/2510.11977) (Kapoor et al., ICLR
2026) standardized agent evaluation across 21,730 rollouts to remove common
implementation bugs. [Wallach et al. (ICML 2025 position
paper)](https://proceedings.mlr.press/v267/wallach25a.html) separate the background
concept, the systematized concept, the instrument and the measurement, and argue that
this lets people with different perspectives take part in conceptual debates. Two teams
can differ at any of these levels.

What remains open is a decomposition. We have not found a study in which independent
teams evaluate one shared agent case, then swap evidence packets and rulebooks, to count
which differences reverse a decision. This call proposes that design. Its aim is a
recognition decision institutions can defend: accept the result, accept the evidence but
apply their own rule, or retest.

## Hypothesis

When two competent teams share the same evidence packet, most decision reversals will
come from differences in their rulebooks: what counts as a failure, thresholds, and
tolerance for risk. With different packets, missing facts will cause most reversals. A
minimal common evidence specification will remove most fact-driven reversals but not
rule-driven ones, which may be legitimate and should be reported rather than harmonized
away. The null is that crossing packets and rulebooks produces no more reversals than
one team re-scoring its own packet under its own rulebook.

## Proposed Method

- State the decision and its owners first. Two institutions, such as a public agency and
  a bank's model-risk function, each decide whether to accept the other's evaluation of
  an agent deployment, accept its evidence but apply their own rule, or retest. Fix the
  three options and the reasons each team may give before testing.
- Build one common synthetic case, such as a benefits-eligibility or dispute-handling
  agent, with a fixed set of episodes. Make the facts checkable where possible, and
  include clean episodes, consequential failures and borderline cases.
- Give two independent teams equal time and compute. Each writes its rulebook and
  assembles its evidence packet before seeing the other's work. Then cross the two
  factors: each rulebook applied to each packet, four cells in all. Apply rules
  mechanically where they allow it, and record each team's judgment separately.
- Measure a noise floor: each team re-scores its own packet under its own rulebook after
  a delay.
- Classify every disagreement as a missing fact, a method or execution difference
  (harness, sampling settings, judge model), a different reading of the same fact, or a
  different threshold or value.
- Count decision reversals, unresolved differences, and the time needed to reconcile.
  Derive the smallest evidence specification that removes fact-driven reversals.

## Needed Controls

- Preregister rulebooks, the disagreement categories and the reversal count before teams
  see each other's results.
- Include anchor episodes that are clearly acceptable and clearly unacceptable, so that
  disagreement on borderline episodes can be read against agreement where it is
  expected.
- Record judge models, versions, prompts, sampling settings and harness code, and rerun
  disputed numbers in a shared harness to separate execution from judgment.
- Treat a different threshold or value as a finding, not an error. Do not rank teams or
  institutions.
- Use synthetic cases. Involve real institutions only by agreement, and make no claims
  about international agreements or treaties.

## Relationship to Existing Ideas

FID-106 asks whether an outside reviewer can reproduce a specific number. If both teams
reproduce the same number and apply the same criteria, the question reduces to FID-106.
FID-105 traces how evaluations affected deployment decisions within one organization;
this call compares two organizations reading one case. FID-079 tests whether disclosing
presuppositions helps reviewers. Here, rulebooks make presuppositions explicit, and the
crossed design measures their effect on decisions. FID-078 concerns transfer of an
evaluation across domains.

Within the independent oversight program, its closest neighbors are FID-118 (outside
evaluator access) and FID-121 (when to repeat a safety evaluation).

## Outputs

- Two decision records for one shared synthetic case.
- A disagreement map with each difference classified by source.
- A minimal common evidence specification and a recognition template that records
  whether to accept the result, accept the evidence with a local rule, or retest, and
  why.

## Open Questions

- Which rulebook differences reflect legitimate local priorities, and which reflect
  error?
- Can institutions recognize each other's evidence while keeping their own decision
  rules?
- How often must recognition be renewed as models and agents change?

## Ways to Help

- In 1–2 hours, write two short rulebooks for a fictional refund agent, one strict and
  one lenient, and a table of ten synthetic episodes. Apply both rulebooks and classify
  each disagreement as a missing fact, a method difference, a different reading or a
  different threshold.
- Describe how mutual recognition, peer evaluation or proficiency testing works in a
  regulated field you know.

## Public Claim Boundary

This seed proposes a study of disagreement between evaluation teams on a synthetic case.
It does not assess any institution, network or agreement, does not claim that any
international arrangement is or is not viable, and would show only how the tested
rulebooks and evidence packets interacted.
