# FID-074: Agent Alignment and Runtime Assurance

Status: `scoping`

Primary area: `agent-alignment`

Additional areas: `high-trust-domains`

Application domains: `cross-domain`, `public-sector-and-civic-life`, `workplace-and-enterprise`

Primary need: agent evaluation, runtime monitoring, observability, security, privacy, enterprise workflows

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/200) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-074%22+in%3Atitle)

[View starter project](../research/agenda-starter-projects.md#fid-074)

## Question

How can organizations determine whether AI agents remain aligned with human
intent and institutional policy while they plan, use tools, delegate work, and
act? What evidence and interventions can reveal and stop consequential
deviations before they become failures?

## Why It Matters

Agents do more than produce answers. They choose steps, invoke tools, move
information, coordinate with other systems, and take actions over time. A
successful final output may conceal unsafe methods, unauthorized scope
expansion, or a failure to escalate. Pre-deployment tests alone cannot cover
the changing contexts, permissions, and dependencies of real work. Organizations
therefore need a practical way to understand normal and exceptional agent
behavior in operation. This is especially important in high-trust domains,
where an apparently small deviation can affect a person's care, livelihood,
rights, relationships, or spiritual life. Yet observing an agent can create its
own risks: traces may expose confidential information, invite indiscriminate
surveillance, or imply access to private reasoning that an evaluator neither
needs nor should receive. The goal is not unrestricted access to private
reasoning or employee activity. It is to identify the minimum operational
evidence needed to make agent behavior accountable while protecting
confidential information and legitimate privacy.

## Hypothesis

Runtime assurance requires a measurable closed loop: observe the minimum
operational evidence needed, interpret that evidence against the assigned task,
policy, and authority boundaries, and respond through constraints, alerts,
pause, rollback, or human handoff. More telemetry is not the same as more
assurance. Task-aligned trace schemas, calibrated detectors, and accountable
intervention controls should detect meaningful deviations more reliably and
with less privacy burden than undifferentiated logging.

## Proposed Method

- Replay one synthetic consequential workflow with a fixed review budget and an
  explicitly authorized operator. Compare a monitor score alone with the same
  score plus a minimal evidence packet that shows authority, action chronology,
  and recovery options. Include the same underlying model and actions across
  conditions. Balance benign lookalikes, policy deviations, and pre-seeded
  trajectories in which a later step could continue or stop a deviation. Compare
  the packet with a conventional structured-log baseline containing the same
  facts and access, so that presentation effects can be distinguished from
  the benefit of extra evidence. Measure whether
  participants pause, correct, release, or escalate appropriately before the
  irreversible step, along with unnecessary stops, completed work, and review
  time. Document where a deterministic action gate handles the case without
  operator review. Use synthetic replay and rubric qualification before recruiting
  operators under a separately reviewed protocol.
- Build a synthetic, cross-domain suite of agent workflows spanning software
  operations, financial administration, healthcare-adjacent administration,
  public-sector services, nonprofit operations, and faith institutions.
- Define an operational trace schema covering the assigned goal, relevant
  context and source provenance, tool calls, permissions, delegation,
  checkpoints, consequential actions, outcomes, overrides, and human handoffs.
- Compare baseline event logging, structured operational traces, and
  policy-aware runtime monitoring without requiring access to private
  chain-of-thought.
- Inject realistic deviations including goal drift, unauthorized tool use,
  scope expansion, covert workarounds, failed escalation, unsafe persistence,
  and emergent multi-agent coordination.
- Measure intent fidelity, authorization integrity, policy adherence, anomaly
  detection sensitivity and specificity, detection latency, escalation quality,
  interruptibility, rollback and recovery, trace completeness, privacy burden,
  and task utility.
- Run human-operator studies to test whether the available evidence supports
  accurate reconstruction, proportionate intervention, and calibrated trust.
- Test whether results transfer across models, agent harnesses, tool stacks, and
  workflow domains, including adversarial attempts to evade monitoring.

## Needed Controls

- Use synthetic or explicitly consented workflows; do not solicit confidential
  production traces through public contribution channels.
- Distinguish observable operational evidence from hidden or private
  chain-of-thought, and do not treat chain-of-thought access as a prerequisite
  for assurance.
- Apply data minimization, purpose limitation, role-based access, retention,
  deletion, and incident-response controls to trace collection itself.
- Include benign but unusual behavior to measure false alarms and avoid
  defining conformity as alignment.
- Evaluate the effect of monitoring and intervention on task performance,
  operator workload, worker autonomy, and user behavior.
- Disclose the institutional policies, evaluator assumptions, and normative
  judgments used to define alignment and acceptable intervention.
- Treat monitoring as evidence about specified behavior under specified
  conditions, not as a guarantee of general alignment or safety.

## Relationship to Existing Ideas

This call provides the general runtime-assurance frame around several narrower
research ideas. `FID-017` applies agent risk to ministry workflows; `FID-021`
focuses on post-deployment monitoring for faith-facing AI; `FID-069` studies
delegation and revocation; `FID-070` tests prompt-injection resilience; and
`FID-071` addresses confidential agent memory. This project asks how those
failure surfaces can be measured together as an operational assurance system
that transfers across enterprise and high-trust settings.

## Related Work in the Field

- [Monitoring Monitorability](https://icml.cc/virtual/2026/poster/62992) (Guan et al.,
  ICML 2026 oral) proposed a monitorability metric and found that monitors with access
  to reasoning traces outperform action-only monitors in practical settings.
- [Adaptive Attacks on Trusted Monitors Subvert AI Control
  Protocols](https://iclr.cc/virtual/2026/poster/10006727) (Terekhov et al., ICLR 2026)
  showed agents evading monitors by embedding injections aimed at them, with the
  Defer-to-Resample protocol amplifying the attack.
- [OpenClawBench](https://neurips.cc/virtual/2026/poster/139648) (Liu et al., NeurIPS
  2026) found process anomalies in 9.33% of executions that passed outcome checks, and
  found that zero-shot LLM monitors flagged 42–50% of trajectories against a 14.8%
  base rate.
- [AgentAbstain](https://neurips.cc/virtual/2026/oral/139559) (Liu et al., NeurIPS
  2026 oral) found that the best of 17 models reached 59.5% accuracy on paired
  act-or-abstain tasks, and named 'post-hoc abstention': acting irreversibly before
  noticing a reason to stop.

This call keeps its privacy-minimizing default of not relying on private reasoning.
The monitorability results let it quantify what that default gives up, and it studies
consequential institutional workflows that these benchmarks do not target. Citing this
work does not imply collaboration with, or endorsement by, its authors.

## Outputs

- Public agent-alignment and runtime-assurance evaluation framework.
- Minimal operational trace schema with a companion data-governance profile.
- Synthetic workflow, deviation, and intervention test suite.
- Metrics for alignment, detection, escalation, interruptibility, and recovery.
- Reference instrumentation and evaluation harness for reproducible studies.
- Enterprise study protocol, deployment checklist, and reporting template.
- Open-problems map for privacy-preserving and multi-agent runtime assurance.

## Open Questions

- What operational evidence is sufficient to evaluate alignment without access
  to private chain-of-thought?
- How should intent be represented when instructions, policy, professional
  judgment, and stakeholder interests conflict or change during a task?
- Which signals reveal emergent multi-agent behavior that is not visible in any
  single agent's trace?
- What false-positive rate can operators tolerate before monitoring degrades
  productivity, autonomy, or trust?
- Can aggregate, local, or privacy-preserving analysis support useful assurance
  when raw traces cannot leave an organization?
- When should an independent evaluator receive trace access, and what technical
  and institutional safeguards should govern that access?

## Ways to Help

- Draft a synthetic monitor-to-intervention fixture in 1–2 hours, matching the log and evidence-packet conditions on facts and review budget.
- Contribute synthetic enterprise workflows, agent failure modes, or evaluation scenarios.
- Build operational trace instrumentation, replay tools, and evaluation harnesses.
- Develop detectors for goal drift, authorization violations, failed escalation, and unsafe persistence.
- Review the protocol from privacy, security, labor, governance, professional-practice, or high-trust domain perspectives.
- Share de-identified failure patterns or deployment constraints through an appropriately governed collaboration.

## Public Claim Boundary

This work can test whether specified agents, evidence, detectors, and controls
identify and respond to defined deviations in synthetic or explicitly consented
settings. It cannot certify that an agent is generally aligned, infer hidden
intent or consciousness, guarantee real-world safety, justify indiscriminate
monitoring, or establish that access to private chain-of-thought is necessary or
appropriate.
