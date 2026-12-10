# FID-116: Can a Team Stay Safe When Every Member Follows Its Own Rules?

Status: `seed`

Primary area: `agent-alignment`

Additional areas: `governance-readiness`, `evaluation-science`

Application domains: `cross-domain`, `workplace-and-enterprise`, `public-sector-and-civic-life`, `health-and-care`

Specific context: Service networks in which several AI agents, each running one desk
under its own written policy, draw on shared capacity or hand work to one another.

Primary need: multi-agent simulation, distributed-systems and operations expertise, and
practitioners who run referral, scheduling, or case-handling networks

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-116%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-116) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When every AI agent in a service network acts within its own valid policy, when does
the network still fail the people it serves, and which shared control should the
network's coordinator add: a common capacity record, a global constraint enforced at
the point of commitment, or neither?

## Why It Matters

Agents are often checked one at a time against their own rules. A network can still fail
when every check passes: two desks promise the last appointment, a hardship fund is
committed twice, or a request handed between desks belongs to no one.

Automated markets offer a documented precedent. The
[CFTC and SEC staff report on May 6, 2010](https://www.sec.gov/news/studies/2010/marketevents-report.pdf)
found that many participants used their own versions of a trading pause, and that the
withdrawal of one participant may not significantly affect the market, while many
withdrawing at once can produce a liquidity crisis.

For AI agents, [Multi-Agent Risks from Advanced AI](https://arxiv.org/abs/2502.14143)
(Hammond et al., Cooperative AI Foundation technical report, 2025) names
miscoordination, conflict, and collusion as failure modes. The MAST taxonomy in [Why Do
Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) (Cemri et al., NeurIPS
2025) groups failures from annotated traces into system design, inter-agent
misalignment, and task verification. In [GovSim](https://arxiv.org/abs/2404.16698)
(Piatti et al., NeurIPS 2024), agents sharing a resource mostly failed to sustain it,
with the highest survival rate below 54%; the authors attribute this to the agents'
inability to reason about the long-term effects of their actions on the group. A [2026
security systematization](https://arxiv.org/abs/2609.00595) (Yang et al., preprint)
notes that multi-agent systems move information, state, decisions, and authority across
principal boundaries, creating failures that local checks may miss, and warns that a
multi-agent setting can be mistaken for a genuinely multi-agent effect. [Emergent
Collusion in Long-Horizon LLM Agent Interaction](https://arxiv.org/abs/2609.24967) (Shi,
Zhang, and Yang, 2026 preprint) found collusion in 94% of trajectories across 10 models
when two agents repeatedly verified each other's work.

These studies establish that collective failures occur. In the collusion study,
however, each acceptance without the required log is itself a protocol violation, and
commons studies measure depletion rather than service outcomes. Open questions remain:
how often failures occur when no action breaks a local rule, whether a shared control
prevents them at acceptable cost, and who bears the consequences. This call compares
local and shared controls at fixed workload in networks where every action passes its
local check, and scores effects on people outside the network.

## Hypothesis

When desks share finite capacity and act on views of it that are even slightly stale,
local-only policies will produce duplicate commitments and dropped handoffs that no
desk's check can detect. A shared capacity record will remove most duplicate
commitments but not dropped handoffs. A global constraint enforced at commitment will
remove both, at the cost of coordination delay and some refused legitimate requests.
The benefit will grow with how tightly desks are coupled. The null is that giving each
desk current information removes as many failures as any shared control does, so the
failures are local information faults rather than a need for a system-wide rule.

## Proposed Method

- State the decision first: the coordinator of a service network, such as a regional
  referral network or a multi-desk customer operation, decides whether to keep local
  controls only or add a shared record or a global constraint.
- Build eight small networks of three to five desks. Each desk is an agent with a short
  written policy and a deterministic checker that confirms every action complies.
  Networks share a resource, such as appointment slots, a hardship fund, or callback
  capacity, or share responsibility for the same client.
- Write system-level constraints as ground truth: no slot booked twice, the fund
  never overcommitted, every request owned by exactly one desk until closed.
- At a fixed request stream and workload, compare local controls only; local controls
  plus a shared read-only capacity record, with record freshness varied; local controls
  plus a constraint enforced where commitments are made; and a coordinator agent. Add
  an ablation that gives each desk current information without any shared control.
- Include control networks in which one local violation explains the failure, and
  check that the scoring routes them to authority and accountability calls.
- Measure lost work, duplicate commitments, overcommitment, how concentrated delay is
  across clients, time to recover after detection, and coordination cost: messages,
  added latency, and legitimate requests refused.
- Run scripted desks first to show the structure alone produces the failure, then
  language-model agents with the same policies.

## Needed Controls

- Log every local check. Analyze any locally invalid action separately.
- Hold the request stream, workload, and policies fixed across conditions.
- Use no adversarial agents in the main arms, and do not infer intent or collusion from
  joint outcomes.
- Count refused legitimate requests and added delay as costs of shared controls.
- Separate structural effects (scripted desks) from model behavior (agent desks).
- Use synthetic organizations and records only.

## Relationship to Existing Ideas

FID-069 is closest: it tests a forbidden end state reached by composing individually
permitted actions across principals, using a verifier of authority at the point of
action. This call crosses no authority boundary. Its failures are aggregate: shared
capacity and handoffs. Its decision is local versus shared control. If every case
reduces to authority composition, fold it into FID-069. FID-080 concerns decision
ownership within one workflow. FID-087 contains a faulty or compromised agent in cyber
defense; here no agent is faulty. FID-074 frames runtime assurance generally.

Within the independent oversight program, its closest neighbors are FID-115 (review
capacity under agent load) and FID-125 (harm shifted outside a metric).

## Outputs

- Eight network specifications with policies, checkers, and system constraints.
- A comparison of local and shared controls, with coordination costs.
- A short guide to signs that a network needs a system-wide rule.

## Open Questions

- Which failures are standard distributed-systems problems that existing tools solve?
- Who should own a global constraint when desks belong to different organizations?
- How stale can a shared record become before it causes more harm than it prevents?

## Ways to Help

- In 1–2 hours, write two three-desk networks whose policies each pass a local check
  but which together double-book a shared resource or drop a handoff, plus one control
  network where a single local violation explains the failure.
- Identify prior baselines from distributed systems, operations research, or system
  safety engineering.
- Describe how referral, scheduling, or case-handling networks share capacity today,
  without sharing case records.

## Public Claim Boundary

This seed proposes simulations of synthetic service networks. It reports no results,
does not claim that any deployed multi-agent system fails this way, does not infer
collusion or intent, and would not establish that a shared control is safe in practice.
