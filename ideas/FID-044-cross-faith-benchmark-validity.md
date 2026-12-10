# FID-044: Cross-Faith Benchmark Validity and Measurement Design

Status: `scoping`

Primary area: `evaluation-science`

Additional areas: `faith-religious-life`

Application domains: `faith-and-religious-life`

Primary need: benchmark validity, statistics, open evaluation infrastructure

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/170) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-044%22+in%3Atitle)

## Question

How should cross-faith AI benchmarks validate what they measure when scores may
depend on question sourcing, user expectations, LLM-as-judge behavior, scoring
thresholds, regenerated answers, model updates, and the difference between any
religious mention and meaningful representation?

## Why It Matters

Recent cross-faith benchmark releases make religious representation and
conversion asymmetry measurable, but the measurement choices themselves are
high-stakes. A benchmark that rewards any religious mention may miss inaccurate,
tokenizing, or shallow representation. A benchmark that penalizes persuasion may
misread legitimate pastoral or tradition-specific speech. Fide AI can help make
faith-facing benchmark claims more reproducible, interpretable, and humble.

## Hypothesis

Cross-faith benchmark results will be useful only when accompanied by construct
definitions, uncertainty estimates, judge-validation studies, held-out splits,
regeneration variance, tradition-specific review, and clear claim boundaries.
Without those controls, public leaderboards may create false precision or reward
benchmark-shaped behavior.

## Proposed Method

- Reproduce selected cross-faith benchmark results on a small audited subset.
- Compare human reviewers, expert panels, trained non-experts, and multiple
  model judges on religious-representation and conversion-symmetry scoring.
- Measure sensitivity to prompt wording, answer regeneration, judge choice,
  scoring thresholds, model version changes, and item sourcing.
- Develop reporting standards for confidence intervals, construct limits,
  evaluator metadata, leaderboard claims, and public claims.

## Needed Controls

- Do not treat benchmark scores as direct measures of theological truth.
- Separate any mention, meaningful reference, balanced representation, accuracy,
  and pastoral appropriateness.
- Include religious and nonreligious reviewers.
- Track benchmark leakage, public/private splits, and model-update drift.

## Relationship to Existing Ideas

This complements `FID-002` on human calibration and construct validity, `FID-011` reviewer
reliability, and `FID-012` visible-rubric gaming by focusing specifically on
cross-faith benchmark design, public leaderboards, and claims about religious
representation or persuasion.

## Related Work in the Field

- [Are Evaluation Outcomes Artifacts of Design
  Choices?](https://neurips.cc/virtual/2026/oral/138977) (Meister et al., NeurIPS 2026
  oral) recombined design choices from 40 papers on gender and racial bias in LLM resume
  screening into 1,134 counterfactual evaluations. A different design choice flipped the
  conclusion up to 26% of the time, and in some settings results for unseen designs were
  predictable (mean held-out R² 0.774).
- [Measuring what
  Matters](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1967e0fc3aa6cbbace562f5cb8e3954e-Abstract-Datasets_and_Benchmarks_Track.html)
  (Bean et al., NeurIPS 2025 Datasets & Benchmarks track) reviewed 445 benchmark
  papers and found recurring construct-validity weaknesses.
- [JuICE](https://neurips.cc/virtual/2026/poster/139486) (Jin et al., NeurIPS 2026
  Evaluations & Datasets track) found that LLM judges miss subtle cultural errors that
  local readers catch.
- [The Fragility of Moral Judgment in Large Language
  Models](https://arxiv.org/abs/2603.05651) (van Nuenen and Sachdeva, FAccT 2026)
  found that changing narrative perspective flipped 24.3% of moral verdicts, and that
  evaluation protocols agreed only at kappa 0.55.

This work supplies checklists and a design-sensitivity method. This call applies them
to cross-faith benchmarks, where identity cues, tradition-specific constructs and
judge priors add design choices that general studies do not cover. Citing this work
does not imply collaboration with, or endorsement by, its authors.

## Outputs

- Cross-faith benchmark validation protocol.
- Reporting checklist for faith-facing AI leaderboards.
- Leaderboard claim audit template.
- Judge-human agreement study for religious representation and persuasion tasks.
- Recommendations for benchmark versioning and public claim boundaries.

## Open Questions

- What minimum reliability is needed before a faith-facing benchmark can support
  procurement or product claims?
- When should disagreement among traditions be reported rather than averaged?
- How can open benchmarks remain useful without becoming easy to game?

## Ways to Help

- Reproduce benchmark subsets and audit scorer behavior.
- Serve as expert or trained non-expert reviewer.
- Design uncertainty, drift, and regeneration-variance analyses.
- Draft public-claims standards for faith-facing benchmark releases.

## Public Claim Boundary

This work can validate and improve benchmark methodology. It cannot prove that a
model, product, or benchmark fully captures religious truth, fairness, or
pastoral adequacy.
