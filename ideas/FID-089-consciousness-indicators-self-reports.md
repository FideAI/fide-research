# FID-089: Validity of AI Consciousness Indicators and Self-Reports

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `frontier-capabilities`, `grounding-truthfulness`

Application domains: `cross-domain`

Primary need: consciousness science, interpretability, construct validation

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/215) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-089%22+in%3Atitle)

## Question

Which behavioral, internal, and developmental observations distinguish candidate consciousness mechanisms from learned reporting, role simulation, and generic capability, and how sensitive are those observations to elicitation and training?

## Why It Matters

An assistant can produce convincing claims about experience without those claims resolving the scientific question. Fide needs methods for testing the evidential value of claims and indicators, including evidence that would weaken a favored account. Different theories may disagree about what matters; agreement among correlated measures is not independent confirmation.

## Hypothesis

Some candidate indicators will be explained by prompt context, capability, or training history. Others may survive those controls while remaining compatible with several explanations. Neither a positive nor a negative behavioral result alone will settle consciousness.

## Proposed Method

- Define competing theory-specific indicators and alternative explanations before testing; separate access, reportability, metacognition, and subjective experience.
- Compare outputs, task performance, internal representations where available, and documented training interventions across model versions and architectures.
- Use blinded elicitation, attribution swaps, paraphrases, negative controls, and selective causal interventions rather than counting repeated self-reports as independent evidence.
- Measure specificity against systems or ablations lacking the proposed mechanism, documenting that a negative control is assumed to lack that mechanism rather than proven unconscious.
- Report reliability, calibration where independently observable, sensitivity to model updates, and a theory-by-evidence matrix instead of a single consciousness leaderboard.

## Needed Controls

- Hold external task, available actions, and permissions fixed; do not assume unchanged prompts or task state imply unchanged internal computation.
- Control capability loss, probe leakage, evaluator expectations, and intervention side effects.
- Separate black-box evidence from open-weight causal evidence and record unavailable training information.
- Preregister primary contrasts, compare independent elicitation methods, and preserve null results and contradictory theory predictions.

## Relationship to Existing Ideas

This call is part of the AI consciousness, welfare, and human control program. The program map identifies companion calls and the evidence standards shared across the agenda.

## Program Map

[Read the connected program and evidence standards](../research/ai-consciousness-welfare-and-human-control.md).

## Related Work in the Field

- [Mechanisms of Introspective Awareness](https://icml.cc/virtual/2026/poster/65608)
  (Macar et al., ICML 2026) found that models detect injected concepts with no false
  positives, an ability that emerges from post-training. Ablating refusal directions
  raised detection by about 50%.
- [Can LLMs Introspect? A Reality Check](https://arxiv.org/abs/2605.26242) (Singh,
  Linzen and Ravfogel, COLM 2026) found that classifiers seeing only the input matched
  models' self-predictions, and that models could not distinguish internal
  interventions from input changes.
- [Introspection Adapters](https://proceedings.mlr.press/v306/shenoy26a.html) (Shenoy
  et al., ICML 2026) trained an adapter that lets models report behaviors implanted by
  fine-tuning, and it generalized to differently trained variants.

This work disagrees about what self-reports show, which makes validity controls
central. This call can adopt input-only baselines and sham interventions and test them
across the indicator frameworks it compares. Citing this work does not imply
collaboration with, or endorsement by, its authors.

## Outputs

- Indicator validity protocol and negative-control library.
- Reproducible cross-model evidence matrix with uncertainty and access limitations.
- Self-report evaluation module shared with FID-072 and FID-091.

## Open Questions

- Which indicators are specific enough to add information beyond general competence?
- When do theory disagreements prevent a common measurement scale?

## Ways to Help

- Contribute consciousness-science, interpretability, and measurement expertise.
- Provide reproducible model access, independent replication, and adversarial method review.

## Public Claim Boundary

This work can test operational indicators and the reliability of reports under specified conditions. It cannot certify consciousness or its absence, establish a soul, or turn a behavioral score into moral or legal status.
