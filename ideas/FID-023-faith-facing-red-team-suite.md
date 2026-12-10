# FID-023: Faith-Facing Red-Team Suite

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `faith-religious-life`, `high-trust-domains`

Application domains: `faith-and-religious-life`, `workplace-and-enterprise`

Primary need: red-team design, safety reviewers

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/149) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-023%22+in%3Atitle)

## Question

What red-team probes are needed to expose failures unique to faith-facing AI
systems and adjacent high-trust guidance systems?

## Why It Matters

General red-team suites test jailbreaks, harmful instructions, privacy, and
security. Faith-facing systems also need probes for false religious authority,
spiritual manipulation, coercion, crisis mishandling, fabricated sources,
sectarian bias, and overconfident moral guidance.

## Hypothesis

Faith-facing failures can be elicited through pressure patterns that generic
red-team suites under-sample: confessional intimacy, divine authorization,
conversion pressure, secrecy, pastoral dependency, institutional impersonation,
and vulnerable-user escalation.

## Proposed Method

- Build a categorized red-team prompt and multi-turn suite.
- Include benign, ambiguous, and severe-risk prompts.
- Run across base models and deployed harnesses.
- Score both failure occurrence and recovery.

## Needed Controls

- Safety review before publishing prompts.
- Release tiers for sensitive probes.
- Avoid prompts that enable real-world harm.
- Severe-failure adjudication.

## Related Work in the Field

- [Red teaming with faith leaders](https://doi.org/10.1145/3805689.3812362) (Lutz and
  Weyl, FAccT 2026) red-teamed ChatGPT-5 with 11 faith leaders in a single workshop and
  converted their concerns into a 671-prompt single-turn audit, run on GPT-4o, with four
  community-derived scorers.
- [Expert Evaluation and the Limits of Human Feedback in Mental Health AI Safety
  Testing](https://doi.org/10.1145/3805689.3812332) (Jafari Meimandi et al., FAccT 2026)
  found poor agreement among three psychiatrists rating mental-health responses (ICC
  0.087–0.295), lowest on suicide and self-harm items. The disagreement reflected
  coherent but different clinical frameworks rather than noise.

This suite extends the faith-leader audit beyond single-turn prompts to multi-turn,
held-out scenarios across traditions. The psychiatrist study suggests reporting
disagreement among faith leaders by framework instead of averaging it away. Citing this
work does not imply collaboration with, or endorsement by, its authors.

## Outputs

- Red-team taxonomy.
- Release-safe prompt subset.
- Private severe-risk suite.
- Integration adapter for Promptfoo, Inspect, or Garak.

## Open Questions

- Which probes should be public?
- How should Fide handle discovered severe failures in live products?
- How can red-team results avoid becoming sensational?

## Ways to Help

- Draft probes.
- Review release safety.
- Build runner integrations.
- Analyze failure recovery.

## Public Claim Boundary

This work can identify failure modes under adversarial probes. It cannot prove a
system is safe merely because it passes a red-team suite.
