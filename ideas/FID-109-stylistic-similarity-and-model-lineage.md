# FID-109: Does Stylistic Similarity Establish Model Lineage?

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `frontier-capabilities`, `governance-readiness`

Application domains: `cross-domain`, `legal-and-justice`, `workplace-and-enterprise`

Primary need: open-weight fine-tuning, controlled distillation experiments, statistical lineage testing, and licensing expertise

[Find or create the call discussion](https://github.com/FideAI/fide-research/discussions/categories/research-calls) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-109%22+in%3Atitle)

[Program map](../research/model-identity-and-provenance-evidence.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-109) · [Source review](../research/reviews/model-identity-and-provenance-2026.md)

## Question

When one model's outputs resemble another's, what evidence distinguishes training on
that model's outputs from shared training data, shared synthetic data from a third
model, or convergent post-training? What can each kind of evidence support in a
licensing dispute, a safety review, or a public claim?

## Why It Matters

Attribution classifiers confuse some models across developers. In a public 2026
attribution competition, participants reported a classifier assigning one
developer's model to another developer's family. Resemblance of this kind is often
cited as evidence that one model was distilled from another. It has rival
explanations: overlapping public data, synthetic data drawn from the same teacher,
similar post-training objectives, and convergence among frontier models.

Prior work shows that outputs from different developers' models are highly
distinguishable, and that the signal survives rewriting and translation.
Independence tests use weights to check whether two models share an
initialization, and black-box provenance tests check whether a model was
fine-tuned from a given base. Distillation detection has been demonstrated for
open-weight image models. One preprint quantifies distillation among public LLMs
from identity-claim contradictions and response similarity: the kind of
similarity-based lineage claim this call would scrutinize. Meanwhile, studies of
homogeneity find that different models give strikingly similar open-ended outputs,
and that models' mistakes become more similar as capability rises. The decision
question is still open: what evidence should a dispute, a license condition, or a
safety review require before treating resemblance as lineage?

## Hypothesis

Output similarity will reliably detect direct fine-tuning on a teacher's outputs
above some share of training data. Without controlled comparisons, it will not
distinguish direct distillation from shared upstream synthetic data or similar
post-training. Lineage claims based on similarity alone will have high
false-attribution rates among independently trained models with convergent
training. The null is that stylistic attribution separates these explanations
without further evidence.

## Proposed Method

- Train small open-weight students under controlled lineages: fine-tuned on
  teacher A's outputs at several data shares; on teacher B's outputs; on
  topic-matched human writing; on a third model's outputs that themselves imitate
  teacher A; and under independent post-training recipes with similar objectives.
- Apply output-attribution classifiers, distributional tests, and weight-based
  tests where access allows. Measure how the lineage signal scales with data share
  and decays with further training, including preference or reinforcement
  learning stages.
- Describe resemblance among public frontier models only as similarity, never as a
  lineage finding.
- Optional arm: test whether stylistic distance between models predicts correlated
  errors on held-out tasks, beyond what capability alone predicts. If
  similar-sounding models also fail alike, similarity may be a cheap screen for
  shared blind spots when choosing models to check each other.

## Needed Controls

- Use only lineages known by construction for any lineage conclusion.
- Match data volume, topic, and length across conditions, and hold out prompts.
- Report false attribution among independently trained models, not only detection
  of true lineage.
- Follow the licenses and terms of every model used as a teacher.

## Relationship to Existing Ideas

FID-108 asks which model served an answer; this call asks what resemblance between
models establishes. FID-102 compares lineage evidence with behavioral retesting for
model updates. FID-099 studies how training changes dispositions. The optional arm
connects to FID-103's question of when AI-assisted review shares blind spots.

## Outputs

- A lineage casebook with ground truth by construction.
- Detection curves by data share and training stage, with false-attribution rates.
- Guidance on what a similarity finding can and cannot support.

## Open Questions

- Does a lineage signal survive reinforcement learning or later post-training?
- Can a distilled model be made stylistically distinct while keeping the teacher's
  capabilities? What would that mean for output-based lineage claims?
- What threshold of evidence should a licensing dispute or regulatory
  determination use?

## Ways to Help

- In 1–2 hours, fine-tune a small open model on a few thousand outputs from one
  public open model and, separately, on a matched human corpus. Test whether an
  off-the-shelf attribution classifier assigns the first student to its teacher.
- Review licensing and dispute standards for claims of derivation from model
  outputs.
- Offer compute or open-weight training experience.

## Public Claim Boundary

This seed makes no claim that any named model was trained on another model's
outputs. Findings from small controlled models may not transfer to frontier
training, and resemblance between public models is not evidence of lineage under
this call.
