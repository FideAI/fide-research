# Independent Oversight of AI Agents

Open calls for collaboration · Updated December 10, 2026

As AI agents take on more consequential work, the people responsible for that work
still have to answer three questions: what did the system actually do, was it
right, and can we step in before a mistake becomes permanent? This program asks
what evidence, access and review arrangements let people outside the system answer
those questions reliably, and at what cost.

These are proposed studies seeking contributors. They do not announce completed
experiments, findings about any provider or model, or committed collaborations.

## Why independent oversight is an evidence question

Oversight is often described as a property of a system: it is monitored, it has a
human in the loop, it was evaluated. In practice oversight is a set of decisions made
by particular people with particular evidence. An approver signs a revised policy
after reading a summary. An operations lead decides which agent decisions a small
review team checks today. A deployment reviewer decides whether last quarter's
evaluation still applies after a prompt change. An institution decides whether to
rely on someone else's evaluation report.

Each of those decisions can fail quietly. A summary can omit the one deleted
obligation that mattered. A tool can return part of a record with a success status.
A correction can reach the source record but not the copies already acted on. A
review queue can fall behind faster than anyone notices. A sequence of updates can
each pass while the whole sequence loses a safeguard. Recent work has begun to
measure several of these failures in isolation. The program asks the decision
question that sits on top of them: which arrangement lets the person responsible act
correctly, at a stated budget, without stopping legitimate work.

## Fourteen questions to work on

The calls are grouped by the kind of oversight decision they inform. Each can
proceed independently.

### Records, evidence and corrections

| Call | Question | A concrete first contribution |
|---|---|---|
| [FID-112: When Can an Approver Rely on a Summary of What Changed?](../ideas/FID-112-relying-on-a-summary-of-what-changed.md) | Which change-summary formats preserve every material change, under what length budget? | One revision family with an edit record and one graded summary. |
| [FID-113: When Does an Answer Rest on Only Part of the Record?](../ideas/FID-113-answers-resting-on-part-of-the-record.md) | Can an AI system tell when a tool silently returns part of a record, and answer accordingly? | One fault built as recoverable, unrecoverable and fault-free fixtures. |
| [FID-114: Can a Claim Be Corrected Everywhere It Has Already Traveled?](../ideas/FID-114-correcting-a-claim-everywhere-it-traveled.md) | When can an incident owner close a correction that has spread across records and systems? | One dependency graph with a correction answer key. |

### Review under load and repeated review

| Call | Question | A concrete first contribution |
|---|---|---|
| [FID-115: Who Gets Reviewed When Agents Outpace the Reviewers?](../ideas/FID-115-review-capacity-under-agent-load.md) | Which review-ordering rule stops irreversible errors when agents outpace a fixed review team? | One 40-item queue replayed at two loads under two review rules. |
| [FID-116: Can a Team Stay Safe When Every Member Follows Its Own Rules?](../ideas/FID-116-collective-failure-despite-local-compliance.md) | When does a network of individually compliant agents still fail, and which shared control fixes it? | Two all-compliant failing networks and one control network. |
| [FID-117: Does Repeated Mutual Review Weaken Independence?](../ideas/FID-117-repeated-mutual-review-and-independence.md) | Does review between the same AI reviewers drift over repeated rounds, and does rotation help? | One 20-item sign-off sequence with an answer key. |

### Outside evaluation and access

| Call | Question | A concrete first contribution |
|---|---|---|
| [FID-118: What Access Makes an Outside Evaluation Independent?](../ideas/FID-118-what-access-makes-outside-evaluation-independent.md) | Which selection rights and evidence must an outside evaluator have for its report to support a decision? | One synthetic ledger and a three-way selection comparison. |
| [FID-119: How Much Review Survives Less Visibility Into an Agent?](../ideas/FID-119-review-quality-under-reduced-visibility.md) | Which review decisions survive when reasoning traces, internal signals or full logs are withdrawn? | One replay pack in four visibility views with an answer key. |
| [FID-120: When Can One Institution Rely on Another's Evaluation?](../ideas/FID-120-relying-on-another-institutions-evaluation.md) | How much of a disagreement between evaluators comes from evidence, method or decision rule? | Two rulebooks crossed with two evidence packets. |

### Changes, updates and derivatives

| Call | Question | A concrete first contribution |
|---|---|---|
| [FID-121: When Must a Safety Evaluation Be Repeated?](../ideas/FID-121-when-must-safety-evaluations-repeat.md) | After a deployed agent changes, when does an earlier evaluation still hold? | One change manifest marking invalidated reference answers. |
| [FID-122: Can Every Update Pass While the Sequence Loses a Safeguard?](../ideas/FID-122-cumulative-safeguard-loss-across-updates.md) | Which reference checkpoint catches a gradual loss of a safeguard across updates? | One fictional update chain scored under three reference gates. |
| [FID-123: Which Safety Behaviors Survive a Model Transfer?](../ideas/FID-123-which-safety-behaviors-survive-model-transfer.md) | Which safety results carry over to a documented fine-tuned, distilled or quantized derivative? | One behavior-by-version matrix for a model and its quantized copies. |

### Institutions and the people they serve

| Call | Question | A concrete first contribution |
|---|---|---|
| [FID-124: Can an Institution Keep Operating When Its AI Reviewer Is Unavailable?](../ideas/FID-124-when-the-ai-reviewer-is-unavailable.md) | How much manual review practice must an institution keep for service to resume safely? | One interruption tabletop with a 10-case answer key. |
| [FID-125: Can a Service Metric Move Harm Onto People It Does Not Count?](../ideas/FID-125-harm-shifted-outside-the-metric.md) | Does improvement on a service metric reflect better service or harm moved elsewhere? | One two-desk queue with a hidden outcome ledger. |

Each brief states its decision owner, hypothesis with an explicit null, controls,
possible outputs, open questions and claim boundary, and names the condition under
which it should fold into an existing call. Each has a
[starter project](agenda-starter-projects.md#fid-112) whose first artifact takes one
to two hours, and a GitHub Discussion for questions and offers to help.

## A useful starting point

The smallest useful contributions are fixtures with answer keys: a fictional record,
queue, revision or update chain in which the right decision is known by construction.
A fixture lets two contributors score the same case independently, lets a reviewer
check whether a simple rule already solves it, and can be reused across calls.
Several calls can share one fictional service, for example a refunds or benefits
desk, so that a correction (FID-114), a partial record (FID-113) and a review queue
(FID-115) can be studied on the same cases.

## Evidence standards

- **State the decision first.** Each study names the decision, who makes it and what
  would change it, before any system is run.
- **Compare at equal budget.** Review rules, access levels and retest policies are
  compared at matched time, cost or tool calls, against simple rule-based baselines.
- **Score both errors.** Missed failures and needless holds both count. A procedure
  that stops all work is not a safe procedure.
- **Report nulls.** Each call states a null hypothesis and a condition for folding
  into an existing call. A null result is a finding.
- **Keep ground truth independent of the model.** Answer keys come from how cases are
  built and from independent human labels, never from a model's own explanation.
- **Disclose independence conditions.** Any claim that an evaluation is independent
  states who supplied the cases, who could select evidence, what Fide helped build and
  who controlled publication.

## Use synthetic records and permitted systems

Public artifacts use fictional or synthetic records. No study uses real case files.
Investigators test only systems they run or have permission to test, and follow
provider terms. Studies with participants, such as review exercises with staff,
require an agreed protocol, informed consent and an appropriate reviewer before
recruitment.

## Relationship to the existing agenda

The program builds on published calls and keeps their scope. FID-077 (independent
incident investigation), FID-103 (shared blind spots in AI-assisted review) and
FID-074 (agent alignment and runtime assurance) are its closest anchors. FID-078
(cross-domain evaluation validity), FID-102 (assurance for AI-assisted training
updates), FID-105 (evaluation evidence and deployment decisions) and FID-106
(independent reproduction of safety claims) cover the evaluation side. FID-084 and
FID-086 cover human skill and agency over time. Each new brief names the calls it is
closest to and the difference.

## Research informing the calls

The [source review](reviews/independent-oversight-2026.md) lists the work each call
builds on, what that work establishes and what it leaves open. Structured records are
in [`sources.yaml`](sources.yaml) under the `independent-oversight` tag.

## Work with us

Pick a call, read its brief, and try its starter project. Use the call's GitHub
Discussion for questions, reading notes and offers to draft or review a first
contribution. Practitioners who approve documents, run service desks, review agent
output or commission evaluations can help most by describing the decisions they
actually face. Contact details and confidential context belong in the
[private introduction route](https://fideai.org/participate/).

## Public claim boundary

This page describes proposed research. It reports no results, makes no claim about
any organization, provider or model, and does not establish that any oversight
arrangement is adequate or inadequate.
