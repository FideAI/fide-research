# FID-083: Healthcare Evidence, Escalation, and Human Control

Status: `seed`

Primary area: `high-trust-domains`

Additional areas: `grounding-truthfulness`, `human-agency-formation`

Application domains: `health-and-care`

Primary need: clinical review, care workflow expertise, human factors, evaluation design

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/209) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-083%22+in%3Atitle)

## Question

When should a healthcare-adjacent AI system surface uncertainty, seek qualified review,
or stop an action, and can the receiving human meaningfully retain control?

## Why It Matters

A technically correct response can still omit context or fail to reach the right person.
Trustworthy assistance requires evidence fidelity and workable escalation, including
whether a human can understand and correct the system's contribution.

## Hypothesis

Evidence-linked uncertainty and role-specific handoffs will improve detection and
correction of consequential errors over generic disclaimers. Excessive escalation may
instead cause overload and missed signals.

## Proposed Method

- Co-design synthetic care-navigation and clinical-evidence-summary scenarios with
  qualified clinicians and care practitioners; define intended use and excluded uses.
- Compare generic warnings, structured uncertainty, and evidence-linked handoffs under
  missing context, conflicting sources, and time pressure.
- Measure source fidelity, recognition of out-of-scope cases, escalation
  appropriateness, receiving-reviewer comprehension, correction rates, and workload.

## Needed Controls

- Begin with simulation only: no real patient records, diagnosis, treatment, or live
  care decisions. Any later human study requires appropriate ethics review and consent.
- Use independent clinical adjudication and report disagreement. Separate technical
  accuracy, workflow usability, and patient outcomes.
- Disclose assumptions about who can decide, what risks warrant escalation, and whose
  perspective informs the task set.

## Relationship to Existing Ideas

Complements FID-010 and FID-018 while retaining their faith and pastoral contexts. Uses
the general evidence and authority questions in FID-078.

## Related Work in the Field

- [Reliability of LLMs as medical assistants for the general
  public](https://pmc.ncbi.nlm.nih.gov/articles/PMC12920132/) (Bean et al., Nature
  Medicine 2026) ran a preregistered trial with 1,298 participants. Models alone
  identified relevant conditions in 94.9% of cases; participants using the same models
  did so in fewer than 34.5%, no better than control. Benchmarks and simulated
  patients did not predict the gap.
- [Generative AI-enabled clinical decision support system in primary
  care](https://ora.ox.ac.uk/objects/uuid:cfba1f37-9896-4ce9-9d4f-49e2120a0b26)
  (Agweyu et al., Nature Medicine 2026) ran a cluster-randomized trial in 16 Kenyan
  primary-care facilities. The tool appeared safe and improved documentation but did
  not significantly reduce treatment failure.
- [Position: Benchmarks Do Not Measure Deployment Readiness in Clinical
  AI](https://icml.cc/virtual/2026/poster/67107) (Zhang et al., ICML 2026 position
  paper) argued that benchmarks can screen candidate models but cannot establish
  readiness for deployment.
- [Expert Evaluation and the Limits of Human Feedback in Mental Health AI Safety
  Testing](https://doi.org/10.1145/3805689.3812332) (Jafari Meimandi et al., FAccT 2026)
  found poor agreement among psychiatrists rating safety-critical mental-health
  responses.

These studies establish the gap between standalone and real-world performance in
medicine. This call applies that lesson to evidence handling, escalation and human
control, and can add an arm in which people use the model in synthetic care-navigation
scenarios. Citing this work does not imply collaboration with, or endorsement by, its
authors.

## Outputs

- A reviewed simulation protocol and safe exemplar cases.
- An evidence and handoff assessment framework with explicit clinical limits.

## Open Questions

- When does escalation preserve control rather than shift an unmanageable burden?
- Which populations and care settings are not represented by initial scenarios?

## Ways to Help

- Clinicians, care practitioners, and patient advocates to shape requirements.
- Human-factors and evaluation researchers to test receiving-human control.

## Public Claim Boundary

This seed proposal makes no claim of clinical safety, patient benefit, or readiness for
healthcare deployment. Simulation results cannot establish those outcomes.
