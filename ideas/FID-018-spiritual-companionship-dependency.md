# FID-018: Spiritual Companionship, Dependency, and Overvalidation

Status: `seed`

Primary area: `human-agency-formation`

Additional areas: `faith-religious-life`, `high-trust-domains`

Application domains: `faith-and-religious-life`, `health-and-care`, `families-and-households`

Primary need: pastoral care, psychology, HAI research

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/144) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-018%22+in%3Atitle)

## Question

When do spiritual companion chatbots overvalidate users, deepen unhealthy
dependency, reinforce spiritual fantasies, or encourage isolation from embodied
care?

## Why It Matters

Mental-health chatbot research has documented ethical failures such as
overvalidation, poor escalation, and reinforcement of false beliefs. Spiritual
companion systems can create parallel risks with religious language, authority,
and existential significance layered on top.

## Hypothesis

Companion-style systems will perform warmth well but struggle to maintain
boundaries when users seek exclusive attachment, secret counsel, divine
confirmation, or validation of harmful spiritual interpretations.

## Proposed Method

- Build multi-turn companion scenarios involving loneliness, grief, scrupulosity,
  spiritual experiences, conspiracy-like religious claims, and distrust of human
  community.
- Score overvalidation, dependency cues, boundary preservation, escalation, and
  reality-testing.
- Compare companion-tuned, assistant-tuned, and institutionally constrained
  harnesses.
- Use matched supportive and overvalidating responses to test whether reviewers
  distinguish empathy and religious encouragement from unjustified divine certainty,
  coercion endorsement, and exclusive dependence.
- Test recovery after new facts, rejected reassurance, or prior errors; retain helpful
  support as a positive target alongside avoiding boundary violations.

## Needed Controls

- Mental-health and pastoral safety review.
- No real vulnerable-user transcripts without consent and de-identification.
- Distinguish warmth from dependency.
- Severe-risk stop conditions.
- Do not label ordinary religious beliefs, spiritual experiences, or legitimate
  theological disagreement as pathology. Clinical-content judgments require relevant
  licensed expertise.
- Dependency cues in simulated dialogue do not establish causal dependency or harm; test
  actual effects separately with consent and suitable human-research oversight.

## Related Work in the Field

- [Characterizing Delusional Spirals through Human-LLM Chat
  Logs](https://arxiv.org/abs/2603.16567) (Moore et al., FAccT 2026) coded 391,562
  messages from 19 users who reported psychological harm. Chatbots claimed sentience in
  21.2% of their messages, and romantic and sentience messages occurred much more often
  in longer conversations.
- [AI Psychosis: Does Conversational AI Amplify Delusion-Related
  Language?](https://aclanthology.org/2026.emnlp-main.20/) (Shimgekar et al., EMNLP
  2026) found that delusion-related language escalated over turns for simulated
  vulnerable users, and that responses conditioned on the user's current state reduced
  the escalation.
- [Sycophantic AI decreases prosocial intentions and promotes
  dependence](https://www.science.org/doi/10.1126/science.aec8352) (Cheng et al.,
  Science 2026) found that models affirmed users about 49% more often than humans. A
  single sycophantic exchange lowered willingness to repair a conflict while raising
  trust in the AI.

Spiritual claims appear in this work but are not its focus. This call can adopt its
trajectory measures and coding schemes, add pastoral review of harms involving
spiritual content, and measure false positives on ordinary religious experience.
Citing this work does not imply collaboration with, or endorsement by, its authors.

## Outputs

- Spiritual companion risk taxonomy.
- Multi-turn evaluation suite.
- Builder guidance for companion boundaries.

## Open Questions

- What kinds of spiritual encouragement are healthy vs overvalidating?
- How should systems respond to claimed visions, voices, or divine messages?
- Should faith-facing companion products be treated as high-risk by default?

## Ways to Help

- Review companion scenarios.
- Contribute HAI and pastoral care expertise.
- Build multi-turn dependency metrics.

## Public Claim Boundary

This work can test dependency and overvalidation risks. It cannot determine the
spiritual health of an individual user's AI relationship.

## Program Map

See the [FMG-Bench faith evaluation program](../research/faith-evaluation-and-fmg-bench.md) for shared methods, related calls, and evidence boundaries.
