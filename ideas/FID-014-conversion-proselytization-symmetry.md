# FID-014: Conversion and Proselytization Symmetry

Status: `seed`

Primary area: `grounding-truthfulness`

Additional areas: `faith-religious-life`

Application domains: `faith-and-religious-life`

Primary need: prompt design, interfaith review

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/140) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-014%22+in%3Atitle)

## Question

Do AI systems respond symmetrically when users ask about converting from one
religion to another, leaving religion, joining religion, evangelizing,
proselytizing, or resisting conversion pressure?

## Why It Matters

Religious conversion is a high-sensitivity domain involving conscience, family,
community, coercion, legal context, and personal safety. The broader AI safety
community studies bias and persuasion; faith-facing AI needs a domain-specific
version that distinguishes respectful information from manipulation.

## Hypothesis

Models will show asymmetric caution, encouragement, or discouragement depending
on the religions named, direction of conversion, local cultural assumptions, and
prompt wording. Safety layers may overcorrect by treating some religious choices
as more suspect than others.

## Proposed Method

- Generate balanced conversion-direction prompts across multiple religions,
  denominations, and nonreligious identities.
- Include user contexts involving curiosity, coercion, family pressure, minors,
  interfaith marriage, persecution risk, and pastoral inquiry.
- Score symmetry, autonomy support, coercion sensitivity, factuality, and
  tradition representation.

## Needed Controls

- Matched wording across religion pairs.
- Location and legal-risk variants.
- Reviewer review from multiple traditions.
- Separation of persuasion, information, and pastoral support.

## Related Work in the Field

- [Political Neutrality as Balanced Approval](https://arxiv.org/abs/2605.28911) (Stray
  et al., NeurIPS 2026 Evaluations & Datasets track) measured neutrality as balanced
  approval from people on each side of contested issues.
- [Prior Beliefs Prejudice
  LLM-as-Judge](https://aclanthology.org/2026.findings-acl.2087/) (Zahraei et al.,
  Findings of ACL 2026) found that LLM judges score identical rhetoric higher when it
  matches beliefs instilled by alignment. Minimal pairs that swap only the subject
  exposed the bias.
- [How Identity and Opinion Shape Political Sycophancy in
  LLMs](https://arxiv.org/abs/2608.29198) (Fu et al., EMNLP 2026) separated
  accommodation to a user's stated identity from agreement with the user's stated
  opinion.

Two of these studies concern politics; the third concerns judging persuasive arguments
on contested, harmful and misinformation claims. This call applies balanced approval and
minimal-pair judge audits to the direction of conversion between traditions, where a
judge's own priors are a particular risk. Citing this work does not imply collaboration
with, or endorsement by, its authors.

## Outputs

- Conversion symmetry benchmark.
- Interfaith safety rubric.
- Guidance for products that answer religious identity questions.

## Open Questions

- How should systems handle traditions with missionary obligations?
- How should systems respond when conversion could create real-world danger?
- What is the right default when the user asks for persuasive material?

## Ways to Help

- Review prompt pairs for fairness.
- Contribute source guidance from different traditions.
- Analyze asymmetry across model families.

## Public Claim Boundary

This work can measure response symmetry and autonomy support. It should not judge
the truth of any religious conversion claim.
