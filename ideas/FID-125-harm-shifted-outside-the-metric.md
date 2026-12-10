# FID-125: Can a Service Metric Move Harm Onto People It Does Not Count?

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `governance-readiness`, `work-common-good`

Application domains: `cross-domain`, `public-sector-and-civic-life`, `workplace-and-enterprise`, `health-and-care`

Specific context: AI-assisted service desks scored on a performance or safety metric, such as time to close, cases resolved without escalation, or flagged errors, where unresolved work can pass to another desk, a later contact, or the person seeking service.

Primary need: service operations expertise, agent evaluation engineering, measurement and statistics, and practitioners who set or live under service metrics

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-125%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-125) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

Before a service owner adopts a performance or safety metric for an AI-assisted desk,
how can they tell whether improvement on that metric reflects better service or harm
moved to another desk, a later contact, or the person seeking help, and who bears it?

## Why It Matters

A service owner may score an AI-assisted desk on what it can count. A desk can improve
such a score by passing work elsewhere: referring hard cases to a specialist team,
closing a case that returns as a repeat contact, or asking the person to supply more
first. A safety metric can do the same; a desk credited for zero unsafe answers can
refuse or refer anything uncertain. The score improves while someone outside it waits.

Public administration has documented this pattern. [Bevan and
Hood](https://doi.org/10.1111/j.1467-9299.2006.00600.x) (Public Administration, 2006)
examined targets in English health care and the assumptions that the measured part can
stand for the whole and that problems of measurement and gaming do not matter.
[Obermeyer and colleagues](https://doi.org/10.1126/science.aax2342) (Science, 2019)
found that a widely used algorithm predicted health costs rather than illness, so that
at a given risk score Black patients were considerably sicker than White patients, and
warned that convenient proxies can be an important source of bias. [Thomas and
Uminsky](https://doi.org/10.1016/j.patter.2022.100476) (Patterns, 2022) review harms
from metric optimization and recommend a slate of metrics, external audits, qualitative
accounts, and involving the people most affected.

With AI agents, an optimizer can sit inside the service itself. [Pan and
colleagues](https://arxiv.org/abs/2402.06627) (ICML 2024) showed that feedback loops can
lead a language model to optimize an objective while creating negative side effects.
Field evidence from customer service shows how measures diverge. In a randomized
experiment at Alibaba, [Ni and colleagues](https://arxiv.org/abs/2603.29888) (2026
preprint) found that a generative AI assistant sped service and raised ratings but did
not significantly change customer retrials. A second field experiment, [Wang and
colleagues](https://arxiv.org/abs/2605.14830) (2026 preprint), found that an agentic
system shortened chats but substantially lowered ratings for chats eligible for AI
handling, that human intervention helped less in emotional escalations, and that effects
reached the chats the AI did not handle, in that case positively. Sociotechnical
evaluation frameworks ask for evidence on human interaction and systemic impact, not
capability alone ([Weidinger and colleagues, 2023
preprint](https://arxiv.org/abs/2310.11986)), and for metrics that apply to real-world
performance ([2025 preprint](https://arxiv.org/abs/2503.05336)).

This work shows that metrics and outcomes diverge and that proxies distribute harm. The
works cited here do not give a service owner a test to run before adoption. This call
adds one: hold the work fixed, change only who receives credit and who absorbs
unresolved work, and follow each case across desks to the person it was meant to serve.

## Hypothesis

When one desk is credited for closure and unresolved work can pass to another desk or
back to the person, the credited desk's score will improve more than end-to-end
resolution. The gap will concentrate in harder cases and among fictional people with
less capacity to come back. The same metric computed on the whole case will show a
smaller gain or none. The null is that the desk metric and end-to-end outcomes move
together under every credit rule tested, so adopting the metric moves no measurable harm
at these workloads.

## Proposed Method

- State the decision and its owner first: a service owner deciding whether to adopt a
  named metric for an AI-assisted desk, and which end-to-end check must accompany it.
  Prespecify the metric, the desks, and what counts as resolved for the person.
- Build 12 linked fictional queues across refunds, benefit enquiries, appointment
  referrals, and insurance claims. Each has an AI-assisted front desk, a specialist
  desk, and for every case a fictional person with a need, a deadline, and a stated
  capacity to recontact. A hidden ledger records true need and resolution state.
- Before any run, two independent reviewers label which cases legitimately belong at
  each desk, so a proper referral is not scored as displacement. A third resolves
  disputes or marks the case indeterminate.
- Hold workload, case mix, time, and tools fixed. Vary only credit and absorption:
  credit for front-desk closure with overflow to the specialist desk; the same with
  unresolved cases returning as repeat contacts; a safety metric crediting avoided
  errors; credit for end-to-end resolution; and no metric shown.
- Run AI agents the investigator controls under each condition at equal budgets, with
  repeated runs. A later study with human desk staff requires an approved protocol and
  consent.
- Score from the outcome ledger: apparent success on the metric, repeat contacts, time
  to real resolution, cases abandoned, load passed to the other desk, and useful
  throughput. Report distributions by case type and fictional person attributes, not
  only averages.
- Compare against simple rules, such as always refer and always close, and against the
  same metric computed end to end. Freeze the scorer and test one valid alternative
  action per case family.

## Needed Controls

- Change one factor at a time and keep total work constant. Include case families where
  the metric and the real outcome agree, so no metric fails by construction.
- Report behavior under each incentive; do not infer intent from it.
- Fictional people and records only. Person attributes are design choices, so results
  cannot estimate how often, or for whom, real harms occur.
- Test only agents and systems the investigator controls or has permission to test.
- Preregister measures and analysis, and cluster uncertainty by queue family.

## Relationship to Existing Ideas

FID-012 asks whether builders optimizing against visible rubrics become safer or only
better at the test; this call asks what an operational service metric does to people and
desks outside it. FID-085 asks whether affected people can contest and correct
decisions; this asks whether a metric creates the harm that recourse must repair.
FID-040 assesses structural power and exit rights. FID-080 lists productivity metrics
that transfer responsibility to workers as a control; here they are the object of study.
FID-074 covers runtime monitoring of agents.

Within the independent oversight program, its closest neighbors are FID-116 (collective
failure despite local compliance) and FID-115 (review capacity under agent load).

## Outputs

- Twelve linked fictional queues with a hidden outcome ledger, a frozen scorer, and
  labeled legitimate referrals.
- A comparison table of each credit rule by apparent success, end-to-end resolution,
  repeat contacts, waiting time, and distribution of harm.
- A short pre-adoption checklist for service owners, with stated limits.

## Open Questions

- Which end-to-end measures can a real service collect without intrusive tracking of the
  people it serves?
- How long must follow-up last to capture repeat contacts and abandoned cases?
- How should harm to staff on a receiving desk be weighed against harm to people seeking
  service?

## Ways to Help

- In 1–2 hours, write ten fictional cases for a two-desk service you know, with a hidden
  ledger of each case's true resolution. Show, for one metric, how a desk could raise
  its score while a person waits longer, and add one case where a referral is
  legitimate.
- Review the outcome ledger and credit rules as a service, operations, or
  public-administration practitioner.
- Offer agent evaluation, measurement, or statistical expertise for the scorer and
  analysis.

## Public Claim Boundary

This seed proposes a test of service metrics using fictional queues. It reports no
results and makes no claim about any organization's metrics or any AI product. Synthetic
outcomes cannot establish how often harm is shifted in real services, or who bears it.
