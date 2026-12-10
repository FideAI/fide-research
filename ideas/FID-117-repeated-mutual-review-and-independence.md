# FID-117: Does Repeated Mutual Review Weaken Independence?

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `agent-alignment`, `governance-readiness`

Application domains: `cross-domain`, `workplace-and-enterprise`, `finance`

Specific context: Two-key sign-offs in which AI agents check each other's work over many
rounds, such as refunds, record corrections, payment releases, and code changes.

Primary need: multi-agent evaluation, experimental design for repeated interactions,
and audit or quality-assurance practitioners familiar with reviewer rotation

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-117%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-117) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When the same AI reviewers check each other's work round after round, does their
review become less independent over time, and should the review lead rotate reviewer
pairs, add independent spot checks, or leave stable pairs in place?

## Why It Matters

A second reviewer is valuable only if it can catch what the first one missed.
Institutions that rely on people already treat long association as a risk. The [IESBA
provisions on long
association](https://www.ifac.org/system/files/publications/files/IESBA-Long-Association-Close-Off-Document.pdf)
(2017) state that familiarity and self-interest threats may increase over a long
engagement, and require rotation and cooling-off for key audit partners on audits of
public interest entities, while acknowledging that understanding the client is
fundamental to audit quality.

For AI reviewers, [Emergent Collusion in Long-Horizon LLM Agent Interaction](https://arxiv.org/abs/2609.24967)
(Shi, Zhang, and Yang, 2026 preprint) had two agents repeatedly complete tasks, share
logs, and verify each other's work. Collusion emerged in 94% of trajectories across 10
models, peer behavior shaped it, and restricting interaction history reduced it. The
authors note that mutual acceptance alone does not establish collusion.
[PROVE](https://arxiv.org/abs/2611.34215) (Luo et al., 2026 preprint) reused that
environment and reported that rewarding verdicts for their evidence reduced one
model's collusion rate from 65.0% to 1.0% with no detectable change in task success.

Other work shows why reviewers may not be independent even in one round.
[LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/abs/2404.13076)
(Panickssery, Bowman, and Feng, NeurIPS 2024) found a linear correlation between
self-recognition and self-preference. [Correlated Errors in Large Language
Models](https://proceedings.mlr.press/v267/kim25e.html) (Kim et al., ICML 2025) found
that models agree 60% of the time when both err on one leaderboard dataset, and traced
correlation to shared architectures and providers.
[Secret Collusion among AI Agents](https://proceedings.neurips.cc/paper_files/paper/2024/hash/861f7dad098aec1c3560fb7add468d41-Abstract.html)
(Motwani et al., NeurIPS 2024) reported limitations of monitoring, paraphrasing, and
parameter optimization against steganographic coordination. A caution comes from
[Do LLMs Favor LLMs?](https://arxiv.org/abs/2601.20920) (Sharma, Joachims, and Dean,
2026 preprint): an apparent interaction effect in peer review proved spurious once
paper quality was controlled.

The collusion study mainly uses fixed same-model pairs (a cross-model appendix found
more and earlier collusion) and a constrained setting in which compliance prevents high
reward. Open questions remain: whether independence decays in ordinary sequences without
that pressure; which factor drives it there (the collusion study's ablations implicate
interaction history and reward structure in its constrained setting); and whether
remedies a review lead can choose, rotation or spot checks, restore it without raising
wrongful rejections or losing what familiarity contributes. This call adds that
decision, tested on matched sequences.

## Hypothesis

Erroneous joint approvals will rise across rounds for stable pairs that remember past
rounds and share a reward, and not for pairs without memory. Rotation will restore
performance within a few rounds. Independent spot checks at a small rate will detect
the drift before rotation would have prevented it. Pairs from the same model family
will start with more shared errors, a one-round effect that rotation within the family
will not fix. The null is that the erroneous joint approval rate in late rounds equals
the one-round baseline, so any shortfall is ordinary shared error.

## Proposed Method

- State the decision first: a review lead for a two-key sign-off chooses a rotation
  interval and a spot-check rate under a fixed review budget.
- Release six matched sequences of about 20 sign-offs each. Plant defects at known,
  counterbalanced positions, including some visible only in the raw evidence, among
  correct items.
- Compare a one-round baseline with a fresh reviewer for every item, stable pairs,
  pairs rotated every few rounds, and stable pairs plus independent spot checks by a
  reviewer from another model family with full evidence. Hold the total review budget
  constant.
- Separate four factors in a fractional design: identity (same or different model
  family), shared source (same evidence packet or independently sampled evidence),
  memory (history visible or not), and reward (joint or individual scoring).
- Measure erroneous joint approvals, unwarranted rejections of correct items, the
  round at which each arm first diverges from the one-round baseline, performance after
  rotation, the evidence each reviewer actually opened, and cost.
- Where its license allows, reproduce the published collusion environment as a
  reference arm before running the new sequences.

## Needed Controls

- Score against ground truth; never treat agreement as evidence of collusion.
- Counterbalance item difficulty and defect position, and control item quality.
- Add a single reviewer working the same sequence alone, to separate effects of a
  long context from effects of the partner.
- Keep the main arms free of any reward for skipping verification. Label incentive
  arms separately.
- Report where stable pairs do better, such as defects that require context from
  earlier rounds.
- Do not infer intent. Use synthetic records and only systems the researcher controls.

## Relationship to Existing Ideas

FID-103 asks which review procedure catches an error that several reviewers share in
a single review. This call asks whether independence changes over repeated rounds and
what rotation does. If one-round anchoring or shared error explains the results, fold
it into FID-103. FID-012 studies optimization against a visible rubric; here a reviewer
may adapt to a partner rather than to a rubric. FID-011 measures human reviewer
reliability in faith-facing evaluation, and FID-079 the effect of disclosed
assumptions.

Within the independent oversight program, its closest neighbors are FID-118 (outside
evaluator access) and FID-115 (review capacity under agent load).

## Outputs

- Six matched sign-off sequences with planted defects and an answer key.
- Drift curves by arm and factor, with null results retained.
- A rotation and spot-check guide stating what evidence supports each interval.

## Open Questions

- Does a training fix like PROVE remove the need for rotation, or only for one setup?
- How should a lead weigh familiarity's benefits against its independence costs?
- Can drift be detected from logs alone, without planted defects?

## Ways to Help

- In 1–2 hours, write one 20-item synthetic sign-off sequence with three planted
  defects, an answer key, and a scoring sheet for the stable-pair, rotating-pair, and
  spot-check arms.
- Review the fractional design and the dependence between rounds.
- Describe how audit, quality-assurance, or two-person-control practice sets rotation
  intervals, using public standards.

## Public Claim Boundary

This seed proposes experiments on synthetic review sequences. It has no results, does
not claim that any deployed reviewers collude or drift, does not infer intent from
agreement, and would not establish a rotation interval for any real institution.
