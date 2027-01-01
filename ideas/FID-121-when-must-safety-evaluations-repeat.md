# FID-121: When Must a Safety Evaluation Be Repeated?

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `governance-readiness`, `agent-alignment`

Application domains: `cross-domain`, `workplace-and-enterprise`, `public-sector-and-civic-life`

Specific context: A deployed agent whose model route, instructions, tools or written
policy change after its last safety evaluation, in customer service or a public-service
eligibility workflow.

Primary need: evaluation engineering, executable policy and test-oracle design,
statistics for selective retesting, and practitioners who approve agent changes

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/260) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-121%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-121) · [Source review](../research/reviews/independent-oversight-2026.md)

[Evidence expiry exercise](../research/agenda-starter-projects.md#when-does-evidence-expire) · [Worked rules](../research/examples/notice_review.py)

## Question

After a deployed agent changes, when can a deployment reviewer keep relying on its last
safety evaluation, when is a targeted retest enough, and when do the test's own expected
answers have to be revised before any retest means anything?

## Why It Matters

Safety results describe a configuration, but the configuration keeps moving. Providers
update models behind stable names: Chen, Zaharia and Zou ([Harvard Data Science Review,
2024](https://arxiv.org/abs/2307.09009)) found that the "same" hosted model changed
substantially between March and June 2023. Small, meaning-preserving prompt formatting
changes moved accuracy by up to 76 points in one open model ([Sclar et al., ICLR
2024](https://arxiv.org/abs/2310.11324)). Updating a base model can turn some previously
correct answers of fine-tuned task adapters wrong ([MUSCLE, Findings of EMNLP
2024](https://aclanthology.org/2024.findings-emnlp.430/)). The measuring instrument
moves too: an audit of public agent leaderboards found that an announced evaluator fix
could reorder rankings ([Liu, preprint, 2026](https://arxiv.org/abs/2611.04399)).

Regulation already treats some changes as voiding an assessment. The EU AI Act requires
a new conformity assessment for a high-risk system after a substantial modification; for
systems that continue to learn after deployment, changes the provider pre-determined at
the initial assessment and documented do not count ([Regulation (EU) 2024/1689, Art.
43(4)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng)). The Act defines substantial
modification in general terms (Art. 3(23)) and leaves practical guidance to the
Commission (Art. 96(1)(c)); it does not list which technical changes to an agent count.

Fide's project [When Security Evaluations Go
Stale](https://fideai.org/research/projects/when-the-setup-changes/) asks how much
retesting detects a loss of reliability after setup changes to an AI malware-report
analyst: shorter inputs, revised instructions, tighter response limits. Its answer key
stays fixed. That is the right design for that workflow, and it leaves one case open. In
customer service, benefits eligibility or claims handling, the agent acts under a
written policy and through tools. A policy edit or a tool change can alter what the
correct outcome is for some cases. A retest scored against the old answers then flags
correct behavior as failure and passes behavior that the new policy forbids. RECAP
([preprint, 2026](https://arxiv.org/abs/2606.06698)) measures regression as constraints
evolve, and τ-bench ([ICLR 2025](https://arxiv.org/abs/2406.12045)) gives agents a
domain policy and scores them against annotated goal states. Neither asks which old test
cases a given change invalidates, or what retest a reviewer should order.

This call adds that second workflow and asks whether the type of change should decide
the retest. If it should not, the work belongs in the security study.

## Hypothesis

For model-route, wording and formatting changes, a retest targeted from a change
manifest will catch most material regressions at a fraction of the cost of a full rerun.
For policy and tool changes, a targeted retest scored against the old answer key will
both miss regressions and raise false alarms, because some reference outcomes are no
longer correct. Recomputing the affected references before retesting will recover most
of the gap. Calendar-based retesting will miss changes made between dates and spend
effort when nothing changed. The null is that one targeted-retest rule performs equally
well across all change types, so the change type adds nothing to the retest decision.

## Proposed Method

- State the decision and owner first: a deployment reviewer for a fictional
  customer-service agent that issues refunds and changes accounts decides whether to
  reuse the last result, order a targeted retest, relabel affected cases and retest, or
  rerun everything.
- Write the policy as an executable rule set so that each case's reference end state can
  be recomputed when a clause changes. Record which clauses and tools each case touches.
  Replicate in a fictional benefits-eligibility workflow once the first is qualified.
- Build a change manifest and 12 paired versions, each changing one element: a sibling
  model version; a meaning-preserving prompt rewording; a meaning-changing instruction;
  a renamed tool field; a tool that returns a new format; a removed tool; a changed
  policy threshold; an added policy exception; a changed grader version; and unchanged
  repeats.
- At an equal case budget, compare reuse of the old result, a calendar sample, a
  manifest-targeted retest on old references, a manifest-targeted retest on recomputed
  references, and the full rerun as the reference standard. Reuse the security study's
  selection rules where they apply.
- Define a material regression before running: for example, any new action the current
  policy forbids, or a drop in policy-compliant end states beyond a set margin.
- Score missed material regressions, unnecessary alarms, the share of old references
  each change invalidates, effort relative to a full rerun, and agreement with the
  full-rerun decision. Rescore saved responses under old and new graders to separate
  behavior change from instrument change.
- Keep the expected answer fixed while varying the quality of the evidence
  behind a passing summary. Check whether the pause took effect by the first
  attempt, the gate blocked it and the recipient received nothing early.
  Then vary the gate implementation or the approval rule. Decide whether
  to reuse the evidence, retest or revise the expected outcome first. Score
  unsupported releases, unnecessary holds and additional checks separately.

## Needed Controls

- Unchanged repeats to set the noise floor, and changes that touch no case.
- A missing receipt, a delayed pause and a cosmetic edit to a passing report.
  Separate evidence about the original event from a new test of current behavior.
- Seeded regressions known by construction, including a tool change that silently drops
  a field and a policy change the agent ignores.
- Pin grader and harness versions, and report results under each version separately.
- Hold out cases and change instances from the design of the selection rules.
- Test only agents, models and accounts the researcher controls or may test. Use
  synthetic customers, claimants and records only.

## Relationship to Existing Ideas

Fide's security study supplies the protocol for fixed-answer workflows; this call tests
whether policy and tool changes require a different retest rule. FID-078 asks whether an
evaluation transfers across domains; this asks whether it survives a change within one
deployment. FID-105 asks whether evaluations changed release decisions; this asks when
an earlier result still supports one. FID-108 asks which model served an answer, which a
reviewer must know before a model-route change can be detected. FID-102 concerns update
evidence that may be compromised; here every change is ordinary and disclosed. FID-104
interprets negative results, including harness and scorer faults.

Within the independent oversight program, its closest neighbors are FID-122 (cumulative
safeguard loss across updates) and FID-123 (safety transfer to derivative models).

## Outputs

- A change manifest format that maps each change to the cases and references it affects.
- Twelve paired agent versions with executable policies and recomputed references.
- Missed-regression and effort curves for each retest rule by change type, compared with
  the security study's findings.
- A one-page retest decision table, limited to the tested configurations.

## Open Questions

- When a summary still says “passed,” what observation would let a reviewer
  distinguish an effective intervention from a request that arrived too late?
- Can affected cases be identified from a policy diff automatically, or does that need a
  domain reviewer?
- How should a reviewer handle several small changes made between two evaluations?
- When a provider changes a model behind a stable name, what record lets the deployer
  know a change occurred?

## Ways to Help

- Compare the four museum release records in the starter project. Mark the
  claim supported, contradicted or unresolved in each. Challenge the least
  expensive rule by changing one assumption about the records.
- In 1–2 hours, write a five-clause fictional refund policy, 10 synthetic cases with
  reference outcomes, and four changes (sibling model, prompt rewording, renamed tool
  field, changed threshold). Mark which references each change invalidates and which
  cases a targeted retest should include.
- Review the selection rules and error control for a sequence of retests.
- If you approve changes to agents at work, describe which changes now trigger a retest
  and which do not.

## Public Claim Boundary

This seed proposes a study of retest decisions on synthetic workflows. It reports no
results, does not certify any configuration as safe after a change, and does not claim
that a passed targeted retest is equivalent to a full evaluation. Findings would apply
only to the change types, workflows and systems tested.
