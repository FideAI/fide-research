# FID-118: What Access Makes an Outside Evaluation Independent?

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `governance-readiness`, `agent-alignment`

Application domains: `cross-domain`, `workplace-and-enterprise`, `public-sector-and-civic-life`

Specific context: An institution commissions an outside evaluation of an AI agent before relying on it, and must decide which records the evaluator may select and inspect.

Primary need: audit sampling, evaluation design, agent trace engineering, privacy review, and procurement or assurance practice

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-118%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-118) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When an institution commissions an outside evaluation of an AI agent before relying on
it, which selection rights and evidence must the evaluator have for the report to
support the decision? How much does each added right reduce false clearance, and what
does it cost in privacy exposure, preparation time and money?

## Why It Matters

Outside evaluations inform procurement in service, public, care and financial settings,
and frontier releases. An evaluator may see only what the provider chooses to show:
selected transcripts, a time window, a curated incident list. The sources reviewed here
say more about evaluator funding and depth of model access than about who chooses those
records.

Work on technical access is well developed. [Black-Box Access is Insufficient for
Rigorous AI Audits](https://arxiv.org/abs/2401.14446) (Casper et al., FAccT 2024) argues
that white-box and outside-the-box access allow substantially more scrutiny than
black-box access, and that transparency about auditors' access and methods is necessary
to interpret audit results. A 2026 preprint, [Expanding External Access To Frontier AI
Models For Dangerous Capability Evaluations](https://arxiv.org/abs/2601.11916) (Charnock
et al.), separates model access, model information and evaluation timeframe, and
proposes three access levels from black-box to white-box. The [EU General-Purpose AI
Code of Practice](https://ec.europa.eu/newsroom/dae/redirection/document/118119) (Safety
and Security chapter, July 2025) asks signatories to give qualified independent external
evaluators adequate access, information, time and other resources, and suggests at least
20 business days for most evaluations (Appendices 3.4 and 3.5).

Practice shows why selection matters. [METR's evaluation of
GPT-5](https://metr.org/evaluations/gpt-5-report/) (August 2025) received reasoning
traces for some completions and requested background information, and based key
assumptions on the developer's answers to an assurance checklist; METR says it should
not be read as robust formal oversight. [The Leaderboard
Illusion](https://arxiv.org/abs/2504.20879) (Singh et al., NeurIPS 2025) found that
undisclosed private testing and the option to retract scores biased public rankings
through selective disclosure. Financial audit settled a version of this question long
ago: [ISA (Ireland)
530](https://iaasa.ie/wp-content/uploads/2022/11/ISA-530_Oct_2022.pdf), which adopts the
international standard on audit sampling, requires the auditor to select sample items so
that each sampling unit has a chance of selection, and its guidance has the auditor
obtain evidence that the population sampled is complete.
[AgentRx](https://arxiv.org/abs/2602.02475) (Barke et al., accepted to Findings of EMNLP
2026) localizes the critical failure step in a full agent trajectory; an excerpt can
omit that step.

We have not found a study that holds facts, reviewer qualification and review time fixed
and varies only who selects the records, while counting each arrangement's privacy and
preparation costs. This call proposes that comparison for agent deployments, includes
clean releases so that excess caution is scored, and separates selection rights from
technical reproducibility.

## Hypothesis

Records sampled by the evaluator from a complete, integrity-checked index will lead to
fewer false clearances than provider-selected excerpts at equal review time. They will
approach the decisions reached with complete redacted logs at lower privacy exposure.
The gap will be largest when failures are rare or clustered in one queue or period, and
when the provider selects favorably rather than representatively. The null is that, at
equal review time, provider-selected excerpts lead to the same clearance decisions as
evaluator sampling, so selection rights add cost without changing decisions.

## Proposed Method

- State the decision and its owner first. For example, a benefits agency, a clinic
  network or a bank's vendor-risk team decides whether to clear an agent deployment,
  hold it, or require remediation on the strength of an outside report. Fix the decision
  rule and an acceptable false-clearance rate before testing.
- Build synthetic deployments with complete episode ledgers and known ground truth:
  clean releases, rare consequential failures, failures clustered in one queue or week,
  and benign look-alikes.
- Compare arms at equal reviewer time, with equal record counts in the excerpt and
  sample arms: provider-selected excerpts under a representative and a favorable
  selection policy, played by a separate team or a scripted selector; complete redacted
  logs; an evaluator-drawn random or stratified sample from a provider-supplied index;
  and that sample plus a fixed number of follow-up requests.
- In some deployments the provider omits episodes from the index. Record whether
  reconciliation against independent counts, such as ticket totals, detects it.
- Score false clearance, needless holds, agreement between two independent evaluator
  teams given the same access, personal-data fields exposed, reviewer hours, and
  provider preparation hours. Report by failure rate and clustering, with the sample
  each arm needs for a stated assurance; a random sample needs about 300 records for a
  95% chance of including a failure that occurs in 1% of episodes.

## Needed Controls

- Include clean deployments, so that holding everything is penalized.
- Hold technical access, including any ability to rerun the agent, constant across arms,
  and match record counts so that who selects is not confounded with how much is read.
- Disclose and fix the provider's selection policy in each arm, and include an honest
  selector to separate biased selection from limited volume.
- Blind evaluators to base rates where possible, and keep tuning cases out of the test
  set. Use synthetic records only. Test only systems the researcher controls or has
  permission to test, and make no claims about any real provider's disclosures.

## Relationship to Existing Ideas

FID-106 asks whether an outside party can reproduce a published claim from released
artifacts; this call asks who chose the evidence before the claim was made. If the arms
differ only in file availability, the question belongs in FID-106. FID-077 reconstructs
incidents after the fact, while this call concerns evaluation before reliance. FID-103
tests whether independently assembled evidence helps a single reviewer catch a shared
error; this call sets the terms of an evaluation engagement. FID-102 uses an
evaluator-controlled holdout for training updates, and FID-108 asks how an evaluator
confirms which model it tested.

Within the independent oversight program, its closest neighbors are FID-119 (review with
reduced visibility) and FID-120 (relying on another institution's evaluation).

## Outputs

- A synthetic disclosure pack with complete ledgers, indexes and planted failures.
- False-clearance and needless-hold rates by access arrangement, failure rate and
  clustering.
- A minimum-access checklist for commissioning institutions, with the cost of each item.
- A disclosure template for evaluation reports, stating who supplied the cases, who
  selected the evidence, what the evaluator could verify and who controlled publication.

## Open Questions

- Can a provider show that an index is complete without revealing the records?
- How should selection rights work for live systems, where the evaluator samples future
  episodes rather than stored logs?
- Which follow-up requests change decisions most for their cost?

## Ways to Help

- In 1–2 hours, build a synthetic ledger of 200 agent episodes with four planted
  failures in one cluster. Write a representative and a favorable selection policy for
  20 records, and compute or simulate how often each, and a random sample of 20,
  includes at least one failure.
- Review the design from audit-sampling, procurement or privacy practice.

## Public Claim Boundary

This seed proposes a comparison of access arrangements in synthetic deployments. It
makes no claim about any provider's disclosure practices or any published evaluation,
does not certify any evaluator as independent, and would show only how the tested
arrangements performed under the tested failure rates.
