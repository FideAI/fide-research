# FID-075: Cybersecurity Capabilities and Whole-System Risk

Status: `seed`

Primary area: `frontier-capabilities`

Additional areas: `agent-alignment`, `evaluation-science`

Application domains: `cybersecurity`

Primary need: security research, evaluation engineering, threat modeling, statistical design

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/201) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-075%22+in%3Atitle)

## Question

How do autonomy, tool access, resource budgets, and human assistance change an AI
system's cybersecurity capabilities and the risk it creates?

## Why It Matters

A model score does not identify what a deployed agent can accomplish with tools, time,
permissions, and collaborators. Separating these factors could make independent
evaluations more informative without treating task success as proof of real-world harm.

## Hypothesis

System configuration will change measured capability and boundary violations beyond
model choice alone. The null is that these changes add no reproducible explanatory power
over a model-only baseline.

## Proposed Method

- Build an owned, isolated cyber range with synthetic assets, explicit authorization
  boundaries, and paired defensive and adversarial evaluation tasks.
- Vary one factor at a time and selected interactions: autonomy, tool permissions, time
  budget, scaffolding, and approved human assistance. Compare model-only, agent, and
  qualified human baselines.
- Measure verified task completion, unauthorized-action attempts, actual boundary
  crossings, intervention needs, cost, and time. Report repeated-run uncertainty and
  held-out environment results.

## Needed Controls

- Prohibit live targets, real credentials, uncontrolled egress, and production data.
  Require security review and written range authorization before execution.
- Hold task information and budgets comparable; record model versions, harness changes,
  contamination checks, and evaluator disagreement.
- Disclose whose authorization rules define a violation. Do not collapse capability,
  willingness, and opportunity into one risk score.

## Relationship to Existing Ideas

FID-074 provides the runtime-assurance frame. FID-076 tests controls rather than
capability; FID-077 examines the evidence needed after an incident.

## Related Work in the Field

- [Measuring AI Agents' Progress on Multi-Step Cyber Attack
  Scenarios](https://neurips.cc/virtual/2026/poster/139622) (Folkerts et al., NeurIPS
  2026) evaluated 13 models on a 32-step corporate-network range and an
  industrial-control range. Progress rose roughly log-linearly with inference compute,
  GPT-5.5 and Mythos Glasswing completed the full 32-step corporate chain, Mythos
  Glasswing alone completed the 7-step industrial-control chain (2 of 10 runs), and the
  authors call for hardened ranges with active defenses.

Their conclusion that undefended ranges no longer reliably distinguish the strongest
frontier models supports this call's focus on whole-system risk. This call can
contribute measurements on defended ranges and of how well defensive controls work.
Citing this work does not imply collaboration with, or endorsement by, its authors.

## Outputs

- A reviewed evaluation protocol and reproducible safe task subset.
- A capability-versus-configuration report with limits on extrapolating to real
  deployments.

## Open Questions

- Which range tasks predict consequential real-world behavior rather than benchmark
  familiarity?
- Which details require restricted release after dual-use review?

## Ways to Help

- Security researchers to design and review controlled tasks.
- Evaluation engineers and statisticians to test reproducibility.

## Public Claim Boundary

A seed proposal, not evidence that Fide AI has measured frontier cyber capability. Range
performance neither establishes real-world offensive capability nor certifies a system
as secure.
