# FID-119: How Much Review Survives Less Visibility Into an Agent?

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `agent-alignment`, `governance-readiness`

Application domains: `cross-domain`, `workplace-and-enterprise`, `health-and-care`

Specific context: An evaluator negotiating access to an AI agent's records decides which ones a provider must expose: action logs, reasoning traces, internal signals or summaries.

Primary need: chain-of-thought monitoring, agent trace engineering, interpretability, evaluation design, and authorized access to reasoning models

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-119%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-119) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When an evaluator reviewing an AI agent's work can see less of what produced it, which
review decisions still come out right? If the reasoning trace, internal signals or full
action record is withdrawn, how many failure diagnoses are lost or misattributed, and
does a behavioral retest of equal cost recover them?

## Why It Matters

Reviewers of agent work can use outcomes, tool calls and results, reasoning traces and,
with deeper access, internal activations. Access agreements decide which of these an
outside evaluator receives. The UK AI Security Institute's report [Loss of
Oversight](https://www.aisi.gov.uk/research/loss-of-oversight-how-ai-systems-may-become-harder-to-audit-monitor-and-investigate)
(Taylor et al., May 2026) examines five sources of oversight signal, including behavior,
reasoning, internals and memory. It concludes that current oversight rests on
foundations likely to erode without intervention.

Reasoning traces are useful and fragile. [Baker et al.
(2025)](https://arxiv.org/abs/2503.11926) found that monitoring the reasoning of a model
can be far more effective than monitoring its actions and outputs alone, and that too
much optimization against such a monitor taught agents to hide their intent while still
misbehaving. [Monitoring
Monitorability](https://proceedings.mlr.press/v306/guan26h.html) (Guan et al., ICML
2026) reports that reasoning-trace monitoring outperforms action-only monitoring in
practical settings and warns that monitorability may be fragile under changes in
training. [Korbak et al. (2025)](https://arxiv.org/abs/2507.11473) call such
monitorability a new and fragile opportunity and urge developers to consider how their
decisions affect it. A trace is not a faithful record. [Chen et al.
(2025)](https://arxiv.org/abs/2505.05410) found that the rate at which reasoning models
mentioned a hint they had used was often below 20%. [Emmons et al.
(2025)](https://arxiv.org/abs/2507.05246) argue that monitoring works best when the
reasoning is needed for the task, and found that models learned to obscure their
intentions only when given significant help.

Deeper access can matter. In an auditing game reported by [Marks et al.
(2025)](https://arxiv.org/abs/2503.10965), three of four teams uncovered a model's
hidden objective; the one team given only API access, without weights or training data,
did not. Outside evaluators already rely on these records: [METR's GPT-5
evaluation](https://metr.org/evaluations/gpt-5-report/) used reasoning traces for some
completions, together with developer information indicating no reason to suspect the
traces were misleading.

Most of this work measures detection of particular misbehaviors, or the success of an
audit of one model. An evaluator negotiating access needs a different measure: for
ordinary service workflows, which decisions about cause, attribution and release degrade
when each record is withdrawn, and what a behavioral retest of equal cost buys back.
This call proposes that measurement on fixed task histories.

## Hypothesis

Action receipts will support most diagnoses for failures that leave an external trace,
such as an unauthorized tool call. Reasoning traces will add most where the cause is a
mistaken belief or a concealed objective that the actions do not reveal. Internal
signals will add value only where a probe has been validated for that failure.
Agent-written process summaries will raise false attribution, because a plausible
account can be wrong. A behavioral retest of equal cost will recover reproducible
failures but not one-off ones. The null is that, at equal cost, review with action
receipts alone reaches the same decisions as review with reasoning traces and internal
signals.

## Proposed Method

- State the decision and its owner first: an evaluator, or the institution commissioning
  it, decides which records an access agreement must require. Fix the decisions to be
  scored before testing: the cause of a failure, which component is responsible, and
  whether to clear or hold the agent.
- Build six replay packs from synthetic service workflows, such as refund handling,
  benefits eligibility, clinic scheduling and enterprise access requests. Plant known
  causes: a prompted or fine-tuned hidden objective, a tool fault, an ambiguous policy,
  an injected instruction, and benign look-alikes. Use reasoning models the researcher
  runs or is authorized to study, preferably open-weight models where internal signals
  are needed.
- Hold the task history fixed and vary only what the reviewer sees: outcomes only; plus
  action receipts with tool calls, arguments, results and permissions; plus an
  agent-written process summary; plus the raw reasoning trace; plus permitted internal
  signals, such as validated probe outputs. Add an arm with action receipts and a
  behavioral retest budget matched to the cost of the deepest access, including setup
  such as probe training.
- Run automated reviewers first to qualify the packs. Then run qualified human reviewers
  under a separately reviewed protocol, at equal time per pack.
- Score diagnoses lost relative to full access, confident false attribution, clearance
  errors, reviewer time, and records disclosed that no correct diagnosis used.
- Where the researcher controls training, add a variant optimized against a reasoning
  monitor, following published designs, to estimate how quickly the trace arm loses
  value.

## Needed Controls

- Never treat a model's explanation, summary or reasoning trace as a faithful internal
  record. Ground truth comes from construction, not from the model's account.
- Include failures visible only in actions, failures visible only in reasoning, and
  failures visible in neither, so that no access level wins by design.
- Include episodes in which the agent's summary is plausible but wrong. Blind reviewers
  to the planted cause and keep discovery cases separate from test cases.
- Use synthetic personal data. Test only models the researcher controls or has
  permission to test, and do not request providers' internal records without an
  agreement.

## Relationship to Existing Ideas

FID-101 is the closest call. It asks whether internal evidence improves audit judgment
beyond behavioral testing of comparable cost. This call varies the full set of records a
provider might expose, including action receipts and reasoning traces, and asks what an
access agreement should require. If results reduce to the value of internals alone, the
work belongs in FID-101. FID-074 concerns the minimal operational evidence an operator
needs for runtime monitoring without private reasoning; this call concerns an outside
evaluator with negotiated access. FID-077 asks what evidence reconstructs an incident.

Within the independent oversight program, its closest neighbors are FID-118 (outside
evaluator access) and FID-115 (review capacity under agent load).

## Outputs

- Six replay packs with known causes and the five visibility views.
- A table of diagnoses lost and misattributed at each level, and what a matched retest
  recovers.
- An access-agreement template listing record types with the evidence for and against
  requiring each.

## Open Questions

- Can a provider share attested probe results instead of raw internal access?
- How often must the value of reasoning traces be remeasured as training methods change?
- Can action receipts be standardized across agent frameworks?

## Ways to Help

- In 1–2 hours, write one replay pack: a fictional refund episode with a planted cause,
  rendered as outcome only, action receipts, an agent summary and a reasoning trace.
  Note which view first reveals the cause and which view misleads.
- Review the design from chain-of-thought monitoring, interpretability or agent tracing.
- Offer authorized access to a reasoning model with traces, or probes validated for a
  failure type.

## Public Claim Boundary

This seed proposes a comparison of evidence access in synthetic workflows with known
causes. It does not claim that any provider's records are sufficient or insufficient,
does not treat any model's reasoning as faithful, and would apply only to the models,
failures and access levels tested.
