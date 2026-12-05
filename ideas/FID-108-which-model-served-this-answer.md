# FID-108: Which Model Served This Answer?

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `governance-readiness`, `grounding-truthfulness`

Application domains: `cross-domain`, `workplace-and-enterprise`, `civil-society-and-nonprofits`

Primary need: statistical hypothesis testing, multi-provider model access, evaluation infrastructure, and inference attestation

[Find or create the call discussion](https://github.com/FideAI/fide-research/discussions/categories/research-calls) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-108%22+in%3Atitle)

[Program map](../research/model-identity-and-provenance-evidence.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-108) · [Source review](../research/reviews/model-identity-and-provenance-2026.md)

## Question

When an evaluation report, a vendor contract, or a procurement decision depends on
which model produced a set of outputs, what evidence lets an independent party
confirm or reject that claim, at what level of identity, and with how many samples?

## Why It Matters

Evaluation results, incident reports, and vendor claims each name a model. The name
usually comes from the request, the provider's response metadata, or the operator's
account. Few records show independently what ran. Providers update models behind
stable names, route requests between versions, and change serving precision, system
prompts, or reasoning settings. In a public 2026 attribution competition,
participants reported that requests for one model version were being served by its
successor, and the host had to confirm which training labels predated the change.

"Which model" also has several meanings. A claim can concern the developer, the
named model, a dated snapshot, a serving configuration, or exact weights. A
procurement decision may need only the named model; reproducing an evaluation may
need the snapshot and configuration.

Prior work is substantial. Model Equality Testing frames API auditing as a
two-sample test and found that some commercial endpoints for an open model served a
different output distribution from the reference weights. Rank-based uniformity
tests audit an API against a locally run reference with few queries. LLMmap and
TRAP identify models from designed queries. Work on auditing model substitution
finds software-only checks unreliable against adversarial substitution and argues
for hardware attestation. This call does not propose another detector. It asks a
decision question: which combination of behavioral evidence, provider metadata,
and attestation suffices for which decision, at what cost. It gives particular
attention to the passive case, in which an auditor must judge outputs already
collected, such as an evaluation run's records, and cannot design new queries.

## Hypothesis

Passive behavioral evidence aggregated across many responses from one route can
confirm or reject a claimed named model with modest samples when the alternative is
a different family. It will need many more samples, or fail, when the alternative is
a sibling version or the same weights served differently. Active probing will
reduce the samples needed but will not be available for many records that matter.
Behavioral evidence and attestation will catch different failures: behavior
catches careless rerouting that metadata misreports, while attestation is needed
against a substitute engineered to evade testing. The null is that returned
metadata is as reliable as behavioral testing at the budgets tested.

## Proposed Method

- State the decision and the identity level before testing, for example accepting
  a vendor's claim that a route serves a named model, or confirming the snapshot
  an evaluation used.
- Build a labeled reference set with provenance receipts. For each passage, record
  the request, returned model identifier, response ID, provider, timestamp,
  sampling settings, system prompt, and reasoning setting. Treat passages whose
  provenance cannot be corroborated as unlabeled, and report how many labels
  survive this rule.
- Construct substitution scenarios on routes the investigator controls, with ground
  truth known by construction: the same model twice, a different family, a sibling
  version, the same model under a changed system prompt, sampling, or reasoning
  setting, and, where feasible, open weights served at different precision.
- At equal budgets, compare provider metadata alone, a trained attribution
  classifier with calibrated likelihood ratios applied passively to existing
  outputs, distributional two-sample tests, designed probe queries, and the
  combination. Reuse published auditing methods as baselines rather than
  rebuilding them. Use sequential tests with prespecified error rates and
  stopping rules.
- Score false acceptance and false rejection at each identity level, samples to
  decision, cost, and the share of cases left undecided. Repeat after a provider
  update to measure how quickly a reference fingerprint decays.

## Needed Controls

- Group every split by prompt and hold out prompt families, topics, and styles.
- Include benign look-alikes: announced updates, sampling nondeterminism,
  load-dependent behavior, and caching.
- Fix and disclose sampling settings, and test sensitivity to temperature and
  system prompts.
- Test only routes and accounts the investigator controls or has permission to
  test. Follow provider terms and make no attempt to defeat provider security.
- Date every result, record which models can no longer be queried, and archive raw
  outputs where terms permit.

## Relationship to Existing Ideas

FID-102 compares lineage evidence with behavioral retesting for model-update
decisions; this call asks the same question about serving. FID-077 and FID-106
concern evidence sufficiency and reproducing claims, and a reproduction must
establish which model it reproduced. FID-069 asks which principal is acting in a
delegation chain; this asks which model. FID-034 asks what institutions can request
from vendors. FID-109 asks what resemblance between models establishes about lineage.

## Outputs

- A map from decisions to the identity level each one needs.
- A provenance-receipt schema for labeling generated text.
- A substitution casebook with known ground truth.
- Samples-to-decision curves by identity level and method, with a public safe
  subset where provider terms allow.

## Open Questions

- Can a black-box verifier with a fixed budget succeed against a provider that
  knows it is being tested?
- What minimal per-response metadata should providers return to make identity
  claims checkable?
- How quickly does a reference fingerprint decay after a provider update?

## Ways to Help

- In 1–2 hours, generate about 50 passages each from two models in different
  families and two sibling versions from one developer, on held-out prompts with
  full receipts. Report whether a simple stylometric classifier separates the
  siblings as well as the families.
- Review the statistical design: sequential testing, error control, and stopping
  rules.
- Offer expertise in inference attestation or confidential computing.

## Public Claim Boundary

This seed proposes tests of evidence about model identity. It does not claim that
any provider has substituted a model, does not rank providers, and does not
establish that behavioral tests can verify exact weights or detect a determined
adversary.
