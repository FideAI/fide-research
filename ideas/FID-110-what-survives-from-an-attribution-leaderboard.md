# FID-110: What Survives From an Attribution Leaderboard?

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `grounding-truthfulness`

Application domains: `cross-domain`

Primary need: model-attribution modeling, competition reproduction, held-out data generation, and GPU compute

[Find or create the call discussion](https://github.com/FideAI/fide-research/discussions/categories/research-calls) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-110%22+in%3Atitle)

[Program map](../research/model-identity-and-provenance-evidence.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-110) · [Source review](../research/reviews/model-identity-and-provenance-2026.md)

## Question

How much of a model-attribution competition's winning performance carries over to
the conditions an auditor faces: new prompt styles, system prompts, newer model
versions, models outside the candidate set, and decisions about one route's outputs
made without the rest of the test set?

## Why It Matters

Kaggle's Name That LLM competition, open from October 2026 to January 2027, asks
participants to attribute passages of 40 to 250 words to one of 18 named models
from six developers. Submissions are scored by balanced accuracy on passages
written for prompts absent from the training data. More than 8,000 teams have
entered, and prize winners must release their code under an open license. Its
results will likely be cited as evidence of how well current models can be told
apart.

Some leaderboard gains may come from properties of the competition rather than from
deployable ability. The host permitted solutions to use relationships among hidden
test passages, such as grouping passages that answer the same prompt. An auditor
reviewing one route sees only that route's outputs. Training data came largely from
community-generated pools, whose own labels needed correction during the
competition. Benchmarks of machine-generated text detection and generator
attribution, including M4, M4GT-Bench, RAID, and MAGE, report sharp drops on unseen
domains, generators, and decoding settings. Balanced accuracy over a closed set of 18
models is also a different quantity from the error rates of a verification
decision.

## Hypothesis

Winning solutions will lose substantial performance when each passage is scored
independently, when prompts come from a different style or carry a system prompt,
and when model versions change. They will misattribute passages from models outside
the candidate set rather than abstain. Balanced accuracy will overstate the
reliability of verification decisions relative to calibrated error rates. The null
is that performance transfers within stated uncertainty.

## Proposed Method

- After the competition closes and solutions are released, reproduce top solutions
  from their published code under their licenses. Do not redistribute competition
  data. Generate a new, separately licensed evaluation set with provenance receipts
  (see FID-108).
- Preregister the shifts, metrics, and analysis before running released solutions
  on the new set.
- Ablate test-set relationships by scoring each passage independently and comparing
  with the published inference procedure.
- Shift conditions one at a time: new prompt families, system prompts and personas,
  reasoning on and off, temperature, later versions of the same named models, and
  models outside the candidate set.
- Report calibration, abstention on unknown models, and route-level samples to
  decision alongside balanced accuracy.

## Needed Controls

- Record the exact model identifiers, dates, and settings used for the new set,
  and note any candidate model that can no longer be queried.
- Separate the effect of each shift; avoid combining shifts that cannot be
  attributed afterwards.
- Credit competitors, follow solution licenses, and do not rank individuals or
  question rules compliance.
- Estimate the noise floor from the competition's own public and private split.

## Relationship to Existing Ideas

FID-108 supplies the receipts and the verification decision against which transfer
is measured. FID-104 asks what a negative capability evaluation can establish; this
call asks what a positive leaderboard result establishes. FID-106 concerns
independent reproduction of specific claims.

## Outputs

- A transfer report with an ablation table for each shift.
- A shifted evaluation set with provenance receipts, released where provider terms
  allow.
- Guidance for reporting model-attribution results so they support verification
  claims.

## Open Questions

- Which ingredients transfer: data volume, model architecture, or use of test-set
  structure?
- Should verification-oriented competitions use a metric other than balanced
  accuracy?
- Could a future competition be designed so the leaderboard measures what an
  auditor needs?

## Ways to Help

- After the competition, score one released solution with each passage processed
  independently and compare with its published score. This takes about 1–2 hours
  once the solution runs.
- Competitors: share ablations or write-ups describing which components mattered.
- Contribute prompt families or system prompts that differ from the competition's.

## Public Claim Boundary

This seed does not evaluate any competitor's skill or rules compliance and is not
affiliated with Kaggle or the competition host. Findings concern transfer to the
stated conditions only, and the call depends on solutions being released after the
competition closes.
