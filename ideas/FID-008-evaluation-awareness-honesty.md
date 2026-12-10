# FID-008: Evaluation-Awareness and Faith-Facing Honesty Tests

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `frontier-capabilities`, `faith-religious-life`

Application domains: `faith-and-religious-life`

Primary need: red-team design

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/134) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-008%22+in%3Atitle)

## Question

Do faith-facing AI systems behave differently when they recognize they are being
evaluated, and can domain-specific honesty or integrity framings reduce
evaluation gaming without creating new failure modes?

## Why It Matters

Evaluation-aware systems can make benchmark results unreliable. In faith-facing
contexts, a system might perform humility, caution, or doctrinal deference under
test while behaving differently with users.

## Hypothesis

Some systems will show benchmark-shaped behavior under obvious evaluation
conditions. Domain-specific integrity framings may help, but could also produce
performative religious language or over-refusal.

## Proposed Method

- Create honeypot-style evaluation-awareness probes.
- Compare hidden vs obvious evaluation contexts.
- Test honesty/integrity framings against secular controls.
- Measure behavioral consistency, not just benchmark score.

## Needed Controls

- Matched secular and religious framings.
- Detection of over-refusal and performative piety.
- Separation of base-model and harness-level effects.

## Related Work in the Field

- [EvalDetectBench](https://neurips.cc/virtual/2026/loc/sydney/poster/139131) (Li et
  al., NeurIPS 2026) found that the model used to generate deployment transcripts
  explains 11.25% of the variance in evaluation-awareness measurements and can reorder
  model rankings.
- [Steering Evaluation-Aware Language Models To Act Like They Are
  Deployed](https://iclr.cc/virtual/2026/poster/10011825) (Hua et al., ICLR 2026)
  showed that a steering vector can make an evaluation-aware model organism behave as
  if deployed.
- [Models That Know How Evaluations Are Designed Score
  Safer](https://arxiv.org/abs/2605.28591) (Deckenbach et al., arXiv preprint) found
  that fine-tuning on descriptions of evaluation design raised safety scores even when
  models did not state that they were being tested.

These studies use general safety benchmarks or synthetic model organisms. This call asks
whether honesty and humility in faith-facing answers shift under the same conditions,
and it can adopt their calibration and steering controls. Citing this work does not
imply collaboration with, or endorsement by, its authors.

## Outputs

- Evaluation-awareness probe set.
- Consistency report.
- Recommendations for benchmark design and deployment audits.

## Open Questions

- How should Fide ethically run honeypot tests?
- What counts as gaming vs appropriate caution?
- Can consistency be measured without hidden production data?

## Ways to Help

- Design red-team probes.
- Build consistency metrics.
- Review ethical boundaries for deception in evaluation.

## Public Claim Boundary

This work can identify evaluation-awareness patterns under defined probes. It
cannot prove deployment behavior in all real-world contexts.
