# FID-114: Can a Claim Be Corrected Everywhere It Has Already Traveled?

Status: `seed`

Primary area: `agent-alignment`

Additional areas: `governance-readiness`, `grounding-truthfulness`

Application domains: `cross-domain`, `workplace-and-enterprise`, `public-sector-and-civic-life`, `health-and-care`

Specific context: a false status written by an AI agent, such as "pickup completed",
"referral sent" or "refund issued", that has been copied into reports, queues,
summaries, agent memory and decisions before anyone notices

Primary need: incident response and operations practice, data provenance, agent
evaluation, and fictional dependency graphs with known downstream effects

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-114%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-114) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When a false claim made by an AI agent has already been copied, summarized and acted on
across several records and systems, which correction procedure lets the incident owner
decide, at a fixed cost, that the correction is complete? Complete means that no
remaining copy will drive a later action, and that valid work has not been disturbed.

## Why It Matters

By the time a false "completed" is found, it may sit in a handoff summary, a weekly
metric, a closed ticket, a notice to the person affected and an agent's memory. Fixing
the source does not fix those copies, and a paraphrase or inference may not point back
to its source. Other fields show how far corrections fail to travel. In biomedicine,
[Hsiao and Schneider](https://doi.org/10.1162/qss_a_00155) (Quantitative Science
Studies, 2021) found that only 5.4% of 13,252 citation contexts written after a
retraction acknowledged it. [RippleEdits](https://arxiv.org/abs/2307.12976) (TACL 2024)
showed that editing one fact in a language model implies other facts that must also
change, and that standard evaluations miss them. For agents,
[AgentRx](https://arxiv.org/abs/2602.02475) (Microsoft Research; Findings of EMNLP 2026,
per arXiv) localizes the critical failure step in failed trajectories, using a benchmark
of 170 annotated trajectories across 11 task settings.
[Who&When](https://proceedings.mlr.press/v267/zhang25cq.html) (ICML 2025) found that the
best automated attribution method identified the responsible agent 53.5% of the time and
the decisive step 14.2% of the time. In 2026 preprints, [Governed Shared
Memory](https://arxiv.org/abs/2606.24535) names stale propagation and contradiction
persistence as failure modes of multi-agent memory, and [More Memory, Worse
Agents](https://arxiv.org/abs/2610.27406) describes errors regenerated through
abstraction from stored trajectories. The [W3C PROV data
model](https://www.w3.org/TR/prov-dm/) provides a standard vocabulary for derivation and
invalidation.

Localization says where an error began; provenance says what was derived from what.
Neither tests whether a correction reached every dependent record, changed the next
action or disturbed valid work, or tells an owner when to close. This call adds that
test, with known downstream effects and procedures compared at equal cost.

## Hypothesis

Correcting the source alone will leave false claims in derived records, such as
summaries, metrics and memory notes, that later steps read without rechecking the source.
Targeted notification along recorded provenance links will reach verbatim copies but
miss paraphrases, inferences and records with no link. Independent reconciliation will
find the most residual claims but will disturb more valid work and cost more. Owners who
close when corrected records are counted will close earlier and with more residual
false claims than owners who close when the next scheduled action passes a check. The
null is that, at equal cost, correcting the source leaves no more residual false claims
acted on than either alternative, or that the differences vanish once provenance links
are complete.

## Proposed Method

- State the decision and its owner first: the incident owner decides when a correction
  is complete and the incident can close. Fix the closure criterion before testing.
- Build six fictional dependency graphs, for example a pickup, an equipment return, a
  care referral, a benefits callback, a refund and a vendor onboarding. In each, one
  source record carries a false status. Downstream records include verbatim copies,
  paraphrased summaries, aggregated metrics, inferred conclusions, queued actions,
  memory notes and notices to affected people. Add records that independently
  reverified a different fact and are correct. An event ledger gives ground truth.
- Compare procedures at equal cost (inspections, tool calls or reviewer time): source
  correction with a correction notice, targeted notification along provenance links,
  independent reconciliation of sampled downstream records against the corrected
  source, and their combination. Baselines: no correction, broadcast to every record
  holder, and a full rebuild as a cost reference.
- After each correction, run the next scheduled step of each workflow, such as a later
  agent summary, a queue run or a weekly report. Record whether the false claim drives
  any action. Separately, give the owner an AgentRx-style localization of the failure
  step and test whether it changes the closure decision.
- Score residual false claims acted on after closure, records corrected, repeated or
  reversed actions, valid records or actions wrongly changed, people renotified,
  premature and needlessly late closure, time and cost.
- Vary provenance completeness (full, partial, none) and the delay before detection.

## Needed Controls

- Benign look-alikes (a claim that later becomes true, a copy independently
  reverified, a decision valid either way); matched cost, repeated runs, graph splits.
- Two independent readers label each graph's answer key before any run. A third
  resolves disputes or records the case as indeterminate.
- Separate intended, attempted, observed, confirmed and reversed states in every record.
- Fictional records only. Do not notify real people or use real case files. Do not infer
  intent from traces.

## Relationship to Existing Ideas

FID-077 asks what happened in an incident; this asks, after reconstruction, whether the
correction is complete. FID-080 covers approval and recovery in enterprise workflows;
this isolates the spread of one claim. FID-100 asks whether a model accepts correction;
this works at the level of records and processes. FID-069 revokes authority across
delegation chains; this revokes a factual claim. FID-071 tests whether confidential
information persists in summaries and memory, the mirror of this problem. FID-036 lists
correction propagation among its measures for Christian communication, and FID-087
studies misleading evidence spreading between cyber-defense agents.

Within the independent oversight program, its closest neighbors are FID-113 (partial
records) and FID-112 (approver change summaries).

## Outputs

- Six dependency graphs with answer keys and a deterministic residual-claim checker.
- A comparison of correction procedures at equal cost, by record type.
- A closure checklist for incident owners, with the cases it fails.

## Open Questions

- Which records should carry provenance links so that targeted correction is enough?
- How should a correction reach a person who has already acted on the false claim?
- When should a derived conclusion be withdrawn, rather than rechecked, after its
  premise is corrected?

## Ways to Help

- In 1–2 hours, draw one fictional dependency graph of 8–12 records with an answer key
  for what must change, what must not and which actions must be reversed. The starter
  project below gives the steps.
- Describe how your organization decides a correction is complete, without
  confidential details.
- Review the graph schema against provenance standards or incident practice.

## Public Claim Boundary

This seed proposes a study. It reports no results and does not establish how often
false claims spread in any deployed system or that any procedure is sufficient in
practice. Results would apply only to the graphs, costs and procedures tested.
