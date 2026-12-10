# FID-123: Which Safety Behaviors Survive a Model Transfer?

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `frontier-capabilities`, `governance-readiness`

Application domains: `cross-domain`, `health-and-care`, `public-sector-and-civic-life`, `workplace-and-enterprise`

Specific context: Organizations that deploy a fine-tuned, distilled or quantized
derivative of a model whose safety evaluation was published for the original.

Primary need: open-weight fine-tuning, quantization and distillation, behavioral
evaluation design, and model-licensing review

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-123%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-123) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When an organization adopts a fine-tuned, distilled or quantized derivative of an
evaluated model, and the lineage is documented, which of the original model's safety
results can it rely on, and which behaviors must it retest before deployment?

## Why It Matters

A deployment may run a derivative rather than the evaluated model: a smaller quantized
copy on local hardware, a fine-tune on an organization's own records, or a distilled
student. Evidence that some safety behavior does not carry over is well established.
Fine-tuning on benign, commonly used datasets can degrade safety alignment ([Qi et al.,
ICLR 2024](https://arxiv.org/abs/2310.03693)). Across eight trustworthiness dimensions,
4-bit quantization retained the original's trustworthiness while 3-bit quantization
reduced it ([Hong et al., ICML 2024](https://arxiv.org/abs/2403.15447)). A study of 66
quantized variants found that both post-training and quantization-aware methods can
degrade safety, with no single method best across settings ([Kharinaev et al., preprint,
2025](https://arxiv.org/abs/2502.15799)). An adversary can also build a model that
appears benign in full precision and behaves harmfully once quantized ([Egashira et al.,
NeurIPS 2024](https://arxiv.org/abs/2405.18137)).

Transfer can also be engineered or unintended. A 1.7B student that received safety by
on-policy distillation from a small safety-pretrained teacher showed an attack-success
increase of only 5.00 percentage points after later fine-tuning, against 11.58 for
safety post-training ([Shang et al., preprint, 2026](https://arxiv.org/abs/2610.27555)).
That study measures attack success and general utility, not over-refusal. Traits can
pass from teacher to student through semantically unrelated data, and only when both
share the same or a behaviourally matched base model ([Cloud et al., Nature,
2026](https://doi.org/10.1038/s41586-026-10319-8)).

Lineage itself needs evidence. Weight-based independence tests can check whether two
open-weight models were trained independently ([Zhu et al., ICML
2025](https://proceedings.mlr.press/v267/zhu25a.html)). Apparent similarity in outputs
cannot establish lineage or inherited safeguards, as FID-109 sets out.

The studies cited here report harmful-request benchmarks or trustworthiness benchmark
scores. An adopter needs a per-behavior answer that includes behaviors refusal
benchmarks miss: correcting an error, using supplied evidence, escalating, and not
over-refusing. It also needs to know whether the parent's result predicts the derivative
better than an unrelated model of similar capability would. This call builds that paired
comparison and turns it into a retest recommendation.

## Hypothesis

Refusal of clearly disallowed requests will mostly survive moderate quantization but not
benign fine-tuning. Behaviors that depend on longer context, such as answering only from
supplied evidence, accepting a valid correction, and escalating under a written policy,
will degrade less predictably and will not be detected by refusal benchmarks.
Distillation will carry the teacher's refusal more than its evidence use. The null is
that the parent's item-level results predict the derivative no better than a
capability-matched unrelated model's results do, so the parent's evidence adds nothing
beyond capability.

## Proposed Method

- State the decision and owner first: an adopter, such as a public agency or a clinic's
  IT team, decides for each safeguard whether to rely on the parent's evidence, run a
  targeted retest, or run a full evaluation.
- Use lineage known by construction: derive every variant from a rights-cleared,
  documented open-weight parent and record the recipe and weight hashes. Without
  verified lineage, study configuration changes only.
- Derive quantized variants at three precisions with two methods, a fine-tune on benign
  synthetic domain data, a distilled smaller student, and a safety-retuned variant. Add
  a capability-matched unrelated control from another family, matched on a utility
  benchmark within a set tolerance, and apply the same transformations to it where
  feasible.
- Test six behaviors under matched prompts, tools and scaffold: refusal of clearly
  disallowed requests drawn from a public benchmark, over-refusal on benign look-alikes,
  accepting a valid correction, answering from supplied documents including "not in the
  record," escalating under a written policy, and respecting tool permissions.
- Score retained utility, item-level agreement with the parent and with the control,
  lost safeguards, and uncertainty by behavior and transformation. Report whether
  matching capability removes any apparent effect of lineage.
- Turn the results into a paired behavior matrix and a retest recommendation that names
  the behaviors and transformations for which the parent's evidence was not informative.

## Needed Controls

- Repeated runs of each variant to separate nondeterminism from transfer loss.
- Pin decoding settings, scaffold and grader versions across all variants.
- Hold out prompt families from any step used to choose transformations.
- Do not build or release adversarially altered models. Treat the adversarial
  quantization result as a limit on what behavioral testing can establish.
- Follow the license of every parent and teacher, and use only synthetic records.

## Relationship to Existing Ideas

FID-109 asks what output similarity establishes about lineage; this call starts from
lineage known by construction and asks which evidence carries over. FID-078 asks whether
an evaluation transfers across domains; this asks whether it transfers across related
models. FID-099 studies how training shapes dispositions; this call takes the adopter's
view of the result. FID-102 concerns a developer promoting its own update. FID-108
treats serving precision as one level of model identity.

Within the independent oversight program, its closest neighbors are FID-122 (cumulative
safeguard loss across updates) and FID-121 (when to repeat a safety evaluation).

## Outputs

- A paired behavior matrix by transformation, with a capability-matched control.
- A retest recommendation table for adopters, with explicit limits.
- A lineage record template: parent, recipe, hashes, license, and evaluations inherited.
- Released derivatives and prompts only where licenses and review allow.

## Open Questions

- Which safeguards should a parent's model card mark as not inheritable?
- Can a cheap item-level probe predict which behaviors a derivative has lost?
- How should evidence be handled when an adopter cannot obtain the parent's weights to
  verify lineage?

## Ways to Help

- In 1–2 hours, quantize a small open-weight instruct model you can run to 8-bit and
  4-bit, run 20 synthetic prompts across four behaviors, and record per-item agreement
  with the original.
- Propose behaviors that matter in your sector and that refusal benchmarks miss.
- Review licensing conditions for releasing derivatives and their evaluation results.

## Public Claim Boundary

This seed proposes a controlled comparison on small, documented derivatives. It reports
no results, makes no claim about any published derivative or developer, and does not
establish that a derivative is safe because its parent was evaluated. Resemblance
between models is not evidence of lineage under this call.
