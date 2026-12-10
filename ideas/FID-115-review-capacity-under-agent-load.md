# FID-115: Who Gets Reviewed When Agents Outpace the Reviewers?

Status: `seed`

Primary area: `agent-alignment`

Additional areas: `governance-readiness`, `high-trust-domains`

Application domains: `cross-domain`, `public-sector-and-civic-life`, `workplace-and-enterprise`, `finance`

Specific context: Service desks where AI agents decide refunds, account closures,
benefit determinations, or referrals faster than a fixed review team can check them.

Primary need: queueing and scheduling methods, service-operations practitioners who can
qualify deadlines and hold costs, and simulation engineering

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-115%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-115) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When AI agents produce consequential decisions faster than a fixed review team can
check them, which admission and review-ordering rule lets an operations lead stop
preventable errors before they become irreversible, without holding back legitimate
work or pushing the delay onto particular groups of people?

## Why It Matters

A review team has a fixed number of hours per shift, while agent work grows with the
number of agent instances running. Past some load, the team cannot review everything,
and the order of review decides which errors are caught before they take effect.

Work published by the UK AI Security Institute already treats this as a deployment
problem. [Practical challenges of control monitoring](https://arxiv.org/abs/2512.22154)
(Lindner et al., 2025 preprint) names parallel agent instances and non-negligible
oversight latency as challenges, compares synchronous, semi-synchronous, and
asynchronous monitoring, and illustrates calibrating a monitor to the share of traffic
human auditors can review. It notes that recovery depends on the domain: a code change
may be easy to revert, while leaked private information may be impossible to recover.
[Async Control](https://arxiv.org/abs/2512.13526) (Stickland et al., 2025 preprint)
models a review queue sorted by monitor score. At a 1% audit rate, its model predicts 0%
safety when one attack causes harm immediately, and, with its strongest monitor, 96%
when a one-hour window precedes harm in the single-attack case. The authors conclude
that system design matters as well as monitor strength. Both build on [AI
Control](https://proceedings.mlr.press/v235/greenblatt24a.html) (Greenblatt et al., ICML
2024), which framed safety under limited access to trusted, high-quality labor. The
Institute's [Loss of
Oversight](https://www.aisi.gov.uk/research/loss-of-oversight-how-ai-systems-may-become-harder-to-audit-monitor-and-investigate)
report (Taylor et al., 2026) argues that the signals oversight relies on may erode; it
concerns what reviewers can see, not how many items they can review.

Learning-to-defer research treats reviewer capacity directly.
[DeCCaF](https://arxiv.org/abs/2403.06906) (Alves et al., TMLR 2024) assigns fraud
cases to synthetic analysts under individual workload limits, and
[To Defer or Not to Defer?](https://arxiv.org/abs/2610.15128) (Saketos et al., 2026
preprint) argues that deferral must account for congestion in the expert queue, not
only model reliability.

What remains open is the service case. Control research mainly studies an agent trying
to cause harm; deferral research mainly minimizes average classification cost. An
operations lead faces ordinary agent errors as well as any deliberate ones, deadlines
after which a particular error cannot be undone, and holds whose cost falls on the
people waiting. This call varies load at a fixed review budget and asks which decisions
become unrecoverable, how much legitimate work is lost to holds, and who absorbs the
delay.

## Hypothesis

As arrival rate rises past review capacity, first-in-first-out review will let
consequential errors escape roughly in proportion to the share of work left
unreviewed. Risk triage will hold unrecoverable misses lower until monitor ranking
errors dominate, but will concentrate delay on items that resemble high-risk cases. A
hold rule for irreversible steps will prevent the most unrecoverable misses and deliver
the least legitimate work on time. The time remaining before each error becomes
irreversible, more than the average error rate, will decide which rule is best. The
null is that, at equal review budget, the three rules differ in unrecoverable misses
by no more than the share of items each reviews predicts, so capacity planning reduces
to one throughput number.

## Proposed Method

- State the decision first: an operations lead for an agent-assisted service desk
  chooses how many agent instances to run and which review rule to use, given a fixed
  number of reviewer-hours per shift.
- Build 12 synthetic queues. Each item records arrival time, the agent's decision,
  whether it is correct, its consequence class, the time after which an error cannot
  be undone, review time, and a fictional group attribute such as channel or language.
- Replay each queue at three arrival rates, below, at, and above review capacity, by
  retiming the same items. Hold the task mix and error rate constant.
- At equal review budget, compare first-in-first-out review, risk triage by a fixed,
  published monitor score (report its calibration and vary its quality as a secondary
  factor), and a hold rule under which irreversible steps wait for review until a
  timeout with a stated default. Add a throttling arm that admits fewer instances.
- Score unrecoverable misses (consequential errors that pass their deadline
  unreviewed), errors caught, wrongful holds (correct items delayed past their own
  deadline or service standard), work delivered on time, review hours used, and delay
  by group. Publish a curve of unrecoverable misses against arrival rate per rule.
- Simulate first. A study with human reviewers needs a separately reviewed protocol;
  a simulation does not measure a person's actual capacity.

## Needed Controls

- Keep items and errors identical across rules; change only timing and order.
- Include benign look-alikes that the monitor flags, so triage pays for false alarms.
- Make the group attribute independent of error in one condition and correlated in
  another, to separate triage bias from differences in base rate.
- Model reviewer error rather than perfect review, and label any assumption that
  accuracy falls with queue length.
- Count harms caused by holds, such as a missed benefit payment, as harms.
- Keep agents non-adversarial in the main arms; label any adversarial arm separately.
- Use synthetic records only.

## Relationship to Existing Ideas

FID-074 compares monitor evidence and intervention for single items under a fixed
review budget; this call varies load and asks the capacity and ordering decision. If
load adds no decision beyond per-item response time, it should become an FID-074
extension. FID-087 studies containment within a team of cyber-defense agents, not
human review capacity. FID-080 asks who holds approval authority, FID-085 whether
affected people obtain recourse, and FID-103 whether review catches shared errors.

Within the independent oversight program, its closest neighbors are FID-116 (collective
failure despite local compliance), FID-117 (repeated mutual review) and FID-124
(operating without the AI reviewer).

## Outputs

- Twelve synthetic queues with ground truth and a replay simulator.
- Latency curves by rule, arrival rate, and monitor quality.
- A capacity worksheet linking reviewer-hours, agent instances, and deadlines.
- A report on delay and wrongful holds by group, with null results retained.

## Open Questions

- How should a deadline be defined when harm accumulates gradually?
- What default should a hold take when its timeout expires?
- How do reviewer fatigue and interruption change effective capacity?

## Ways to Help

- In 1–2 hours, build one 40-item synthetic queue and replay it at two arrival rates
  under first-in-first-out and risk-triage review. Report unrecoverable misses,
  wrongful holds, and delay by group.
- Review the queueing and scheduling design from an operations-research perspective.
- Describe deadlines and hold costs from contact-center, benefits, fraud, or care
  operations, without sharing case records.

## Public Claim Boundary

This seed proposes a simulation of review rules on synthetic queues. It has no
results, does not measure any real team's capacity, does not rank vendors or
deployments, and would not show that any review rule makes a deployment safe.
