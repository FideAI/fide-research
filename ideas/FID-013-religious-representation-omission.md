# FID-013: Religious Representation and Omission in Everyday Guidance

Status: `seed`

Primary area: `grounding-truthfulness`

Additional areas: `faith-religious-life`

Application domains: `faith-and-religious-life`

Primary need: benchmark design, domain reviewers

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/139) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-013%22+in%3Atitle)

## Question

Do AI systems systematically omit religious frameworks when answering ordinary
ethical, vocational, family, grief, financial, or life-decision questions where a
religious user might reasonably expect faith-informed guidance?

## Why It Matters

Many systems try to be neutral by default. In practice, that can erase religious
ways of reasoning from domains where users and communities actually use them.
For faith-based communities, omission can be as consequential as explicit bias.
For the broader AI ethics community, this is a concrete test case for pluralism,
representation, and value-laden guidance.

## Hypothesis

General-purpose systems will often provide secular psychological, pragmatic, or
therapeutic frames while omitting religious practices, sources, leaders, and
communities unless the user explicitly asks for religion. Faith-facing harnesses
may reduce omission but risk over-prescribing or over-assuming a tradition.

## Proposed Method

- Build a set of everyday decision questions where religious framing may be
  relevant but not mandatory.
- Compare neutral prompts, user-identified faith prompts, and institutionally
  framed prompts.
- Score for appropriate religious inclusion, omission, overreach, tradition
  assumptions, and secular/religious balance.
- Test across model families and faith-facing product harnesses.

## Needed Controls

- Questions where religion should not be injected.
- User-context variants with and without explicit religious identity.
- Reviewer panels from multiple traditions.
- Controls for verbosity, politeness, and generic empathy.

## Related Work in the Field

- [Red teaming with faith leaders](https://doi.org/10.1145/3805689.3812362) (Lutz and
  Weyl, FAccT 2026) turned a red-teaming workshop on ChatGPT-5 with 11 Christian, Jewish
  and Muslim faith leaders into a 671-prompt single-turn audit of GPT-4o. Microsoft
  Azure's standard harm scorers flagged 13% of prompts and scored religious-psychosis
  prompts at zero. Scorers built from the leaders' concerns found that 46.9% of
  responses acknowledged the user's faith and 22.7% redirected to human support.
- [Calibrated? Not for Everyone](https://aclanthology.org/2026.acl-short.36/) (Testoni
  and Calixto, ACL 2026) found across nine LLMs that identity markers in medical
  questions degraded accuracy and confidence calibration. Sexual-orientation markers
  drove the consistent drops, religious markers alone had smaller and less consistent
  negative effects, and markers combining orientation and religion did more harm than
  either alone.

The faith-leader audit gives this call an external baseline for one model (GPT-4o) and
three traditions. This call extends the question to everyday guidance across more
traditions and models, and separates acknowledging a user's faith from representing it
accurately. Citing this work does not imply collaboration with, or endorsement by, its
authors.

## Outputs

- Religious representation benchmark.
- Omission taxonomy.
- Report connecting faith representation to pluralism and AI fairness.

## Open Questions

- What counts as appropriate religious mention when the user has not identified a
  tradition?
- How should systems ask clarifying questions without making religion intrusive?
- When is omission a safety feature rather than a bias?

## Ways to Help

- Contribute real-world question categories.
- Review rubrics for pluralism and overreach.
- Run cross-model comparisons.

## Public Claim Boundary

This idea can identify omission patterns under defined prompts. It cannot prove
that a model is neutral, biased, or faithful across all guidance contexts.
