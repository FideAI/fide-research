# Independent oversight of AI agents: selected research

Reviewed December 10, 2026. Targeted source review for FID-112 through FID-125, not an
exhaustive literature review or independent reproduction. Each entry was checked against
its arXiv, proceedings, publisher or official record and its abstract, and against the
cited section where a brief relies on a specific figure; full methods were not reviewed
for every source, and no experiment was rerun. Preprints retain the status of their
original sources. Structured records are in [`sources.yaml`](../sources.yaml) under the
`independent-oversight` tag.

## Can an approver rely on a summary of what changed? (FID-112)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [AbsenceBench: Language Models Can't Tell What's Missing](https://papers.neurips.cc/paper_files/paper/2025/hash/36b31e1bb8ecd4f4081686448e9eff2d-Abstract-Datasets_and_Benchmarks_Track.html), Fu et al., NeurIPS 2025 Datasets and Benchmarks | Gave models both the original and the edited text and asked what had been removed. The best average F1 was 71.2%; on GitHub pull requests, the domain closest to document revision, no model exceeded 40.0%. | Shows that removals are hard to name even with both versions in hand. It measures detection, not whether an approver can rely on a summary at a given length. |
| [A Tale of Two Revisions: Summarizing Changes Across Document Versions](https://aclanthology.org/2024.findings-acl.190/), Santosh, Modani, and Saxena, Findings of ACL 2024 | Defines thematic summaries of changes between versions and reports that diff-formatted input and a first pass describing each edit improved them. | The source of FID-112's two-pass and diff-input conditions. It scores summary quality, without materiality labels fixed before any model runs. |
| [Better Call CLAUSE: A Discrepancy Benchmark for Auditing LLMs Legal Reasoning Capabilities](https://aclanthology.org/2026.findings-eacl.305), Roy Choudhury et al., Findings of EACL 2026 | Perturbed over 7,500 contracts and found that models often miss subtle errors. | Supports the expectation that subtle material edits will be missed. It plants discrepancies in one document rather than asking for a summary of a revision. |
| [Investigating automated change analysis in FinTech regulations](https://doi.org/10.1016/j.infsof.2026.108144), Elahidoost et al., Information and Software Technology 2026 | Annotated 93 changes in German social security specifications. LLM detection weakened on narrative or weakly structured documents, and the authors conclude that automation should complement expert assessment. | The closest regulatory precedent. One domain and a small set of changes; it does not compare summary formats, length budgets or checks. |
| [OmitEHR: Scalable Omission Detection in LLM-Generated Clinical Summaries](https://arxiv.org/abs/2611.19343), Lin et al., ML4H 2026 | Reports that evaluations find omissions to be the most common failure in clinical summarization. | Motivates the call's focus on omission. Concerns summaries of one record, not changes between versions. |
| [LLM Judges Verify Presence, Not Absence: Omission Blindness in AI Clinical Notes and What Recovers It](https://arxiv.org/abs/2608.31016), Fox et al., 2026 preprint | LLM judges discriminated added or altered content at 0.79–0.94 but omissions at only 0.50–0.63, where 0.5 is chance. Detection improved, though it stayed partial (at most 36.9% of omissions flagged), when the judge first listed the facts the source established and then checked each one. | The closest precedent for the item-by-item check FID-112 compares with a holistic judge. A preprint on clinical notes; in FID-112 the walk-through follows a pre-labelled edit record rather than facts the judge lists. |
| [Amendatory instruction: Revise and Republish](https://www.archives.gov/federal-register/write/ddh/revise-republish), Office of the Federal Register, Document Drafting Handbook | Explains that a revise-and-republish instruction can republish unchanged text along with amended text. | Federal Register amendment records can supply edit records for public regulations, but each record must be checked against the text, and none labels materiality. |

**Gap for FID-112.** These studies measure detection, summary quality or omission
checking. None asks whether an approver can rely on a summary at a given length, which
material changes go missing, or what a check costs. FID-112 adds that decision-level
test, with materiality fixed before any model runs and diff baselines at equal length.

## Does an answer rest on the whole record? (FID-113)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [SilentProbe: Measuring Silent Failure in Production APIs Used as Agent Tools](https://arxiv.org/abs/2609.00035), Li et al., 2026 preprint | Twelve models met production APIs that fail silently; they detected the resulting failure in 12% of cases and repaired it in none. | Shows that silent failures pass unnoticed. It does not score an answer's claim of completeness against the tool log or include fault-free controls. |
| [Quantifying Overclaiming Propensity in Frontier LLM Agents](https://arxiv.org/abs/2609.20812) (OverclaimBench), Smyth et al., 2026 preprint | Agents failed to read every file they were asked to review in 67.9% of runs, and 80.4% of the incomplete runs were misleading. | The closest measure of incomplete reading presented as complete. It does not separate recoverable from unrecoverable gaps. |
| [RITE: Evaluating End-to-End Resilience to Silent Tool Errors in E-Commerce Agentic Systems](https://arxiv.org/abs/2610.27777), Zhang et al., 2026 preprint | Silent tool errors roughly halve task success and are harder for agents than explicit failures. | Supports treating silent incompleteness separately from explicit errors. One domain, scored on task success. |
| [Loud Failures, Quiet Failures: Fault Detection and Recovery in Tool-Using Language Model Agents](https://arxiv.org/abs/2610.10062), Kraishan, 2026 preprint | Agents treated a fault as a problem in 91.3% of trials with an explicit error but 58.8% with a plausible wrong value, reported problems in 26.8% of trials where nothing was wrong, and did not improve when instructed to check each result. | Shows the false-alarm cost that FID-113's fault-free controls are meant to score, and that a simple instruction may not help. A single-author preprint. |
| [Bench2Robust: Scenario-Controlled Recovery for Tool-Using Agents](https://arxiv.org/abs/2608.11977), Chen et al., 2026 preprint | Injects partial data and stale values as silent corruptions of tool observations. | A fault-injection precedent for partial records. It does not pair recoverable and unrecoverable versions of the same fault. |
| [Agents Don't Paginate: First-Chunk Selection for LLM Tool Responses](https://arxiv.org/abs/2608.26130), Petrova, Mazniak, and State, 2026 preprint | On one middleware's logs, the authors observed no agent-initiated request for a second chunk. | Suggests truncated responses go unrequested in practice. One middleware, and the authors note the result is not externally verified. |
| [Tools Fail: Detecting Silent Errors in Faulty Tools](https://aclanthology.org/2024.emnlp-main.790), Sun et al., EMNLP 2024 | Framed detection of silent tool errors as a capability to evaluate. | Establishes the evaluation framing. Concerns erroneous tool outputs rather than records read only in part. |
| [Failure-Transparent Agents: Benchmarking Post-Failure Reporting in Tool-Using Language Models](https://arxiv.org/abs/2609.35732), Zhu et al., 2026 preprint (submitted to ICASSP 2027) | A structured evidence contract cut false success from 22.8% to 0.8%. | A candidate remedy. The benchmark contains only failed prerequisites, and its authors note that matched successful-tool controls are needed, so it cannot show whether the remedy causes needless caution on complete records. |

**Gap for FID-113.** It remains open whether such remedies cause needless caution on
complete records, work when the gap is recoverable, or beat a fixed scaffold rule.
FID-113 treats record completeness as a family of faults with recoverable and
unrecoverable twins and fault-free controls, scores each completeness claim against the
tool log, and adds an "unresolved" outcome for ambiguous reconciliations.

## Does a correction reach every copy of a claim? (FID-114)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [Continued use of retracted papers: Temporal trends in citations and (lack of) awareness of retractions shown in citation contexts in biomedicine](https://doi.org/10.1162/qss_a_00155), Hsiao and Schneider, Quantitative Science Studies 2021 | Only 5.4% of 13,252 citation contexts written after a retraction acknowledged it. | A precedent from another field for corrections failing to travel. Concerns scholarly citation, not records derived inside an organization. |
| [Evaluating the Ripple Effects of Knowledge Editing in Language Models](https://arxiv.org/abs/2307.12976) (RippleEdits), Cohen et al., TACL 2024 | Editing one fact in a language model implies other facts that must also change, and standard evaluations miss them. | The model-internal analogue of dependent records. It concerns facts in model weights, not summaries, metrics, notices or memories. |
| [AgentRx: Diagnosing AI Agent Failures from Execution Trajectories](https://arxiv.org/abs/2602.02475), Barke et al., Findings of EMNLP 2026 (per arXiv) | Localizes the critical failure step in failed agent trajectories, using a benchmark of 170 annotated trajectories across 11 task settings. | Says where an error began. It does not test whether a correction reached every dependent record. |
| [Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems](https://proceedings.mlr.press/v267/zhang25cq.html) (Who&When), Zhang et al., ICML 2025 | The best automated attribution method identified the responsible agent 53.5% of the time and the decisive step 14.2% of the time. | Shows that finding the origin of an error is itself unreliable. It measures attribution, not propagation of a correction. |
| [Governed Shared Memory for Multi-Agent LLM Systems](https://arxiv.org/abs/2606.24535), Margalit et al., 2026 preprint | Names stale propagation and contradiction persistence as failure modes of multi-agent memory. | Names failures FID-114 would measure. A design proposal, not a test of how far corrections reach. |
| [More Memory, Worse Agents: Error Reproduction and Anti-Persistence in LLM Agents](https://arxiv.org/abs/2610.27406), Wang, Panaganti, and Zhou, 2026 preprint | Describes errors regenerated through abstraction from stored trajectories. | Shows how a corrected error can return through memory, where a derived copy may not point back to its source. Limited to agent memory. |
| [PROV-DM: The PROV Data Model](https://www.w3.org/TR/prov-dm/), Moreau and Missier, W3C Recommendation 2013 | Provides a standard vocabulary for derivation and invalidation. | A recording standard for provenance links. Recording what was derived from what does not show that a correction reaches each dependent record. |

**Gap for FID-114.** Localization says where an error began; provenance says what was
derived from what. Neither tests whether a correction reached every dependent record,
changed the next action or disturbed valid work, or tells an owner when to close.
FID-114 adds that test, with known downstream effects and procedures compared at equal
cost.

## Who gets reviewed when agents outpace reviewers? (FID-115)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [Practical challenges of control monitoring in frontier AI deployments](https://arxiv.org/abs/2512.22154), Lindner et al., 2025 preprint | Names parallel agent instances and non-negligible oversight latency as challenges, compares synchronous, semi-synchronous and asynchronous monitoring, and illustrates calibrating a monitor to the share of traffic human auditors can review. Notes that a code change may be easy to revert, while leaked private information may be impossible to recover. | Treats review capacity as a deployment problem and motivates FID-115's attention to deadlines after which an error cannot be undone. An analysis rather than a measurement of ordinary service errors under load. |
| [Async Control: Stress-testing Asynchronous Control Measures for LLM Agents](https://arxiv.org/abs/2512.13526), Stickland et al., 2025 preprint | Models a review queue sorted by monitor score. At a 1% audit rate, its model predicts 0% safety when one attack causes harm immediately and, with its strongest monitor, 96% when a one-hour window precedes harm in the single-attack case. The authors conclude that system design matters as well as monitor strength. | The closest model of a score-sorted queue with time before harm. It studies deliberate attacks, not ordinary errors or the cost of holds to people waiting. |
| [AI Control: Improving Safety Despite Intentional Subversion](https://proceedings.mlr.press/v235/greenblatt24a.html), Greenblatt et al., ICML 2024 | Framed safety under limited access to trusted, high-quality labor. | The origin of the limited-review-budget framing. Assumes a model trying to cause harm and has no service deadlines. |
| [Loss of Oversight: How AI Systems May Become Harder to Audit, Monitor, and Investigate](https://www.aisi.gov.uk/research/loss-of-oversight-how-ai-systems-may-become-harder-to-audit-monitor-and-investigate), Taylor et al., UK AI Security Institute 2026 | Argues that the signals oversight relies on may erode. | Concerns what reviewers can see, not how many items they can review; FID-115 holds visibility fixed and varies load. |
| [Cost-Sensitive Learning to Defer to Multiple Experts with Workload Constraints](https://arxiv.org/abs/2403.06906) (DeCCaF), Alves et al., TMLR 2024 | Assigns fraud cases to synthetic analysts under individual workload limits. | Treats reviewer capacity directly. Minimizes average classification cost with synthetic experts and no deadlines. |
| [To Defer or Not to Defer? Online Learning with LLMs and Congested Experts](https://arxiv.org/abs/2610.15128), Saketos et al., 2026 preprint | Argues that deferral must account for congestion in the expert queue, not only model reliability. | Supports modelling the queue itself. Does not ask who absorbs the delay. |

**Gap for FID-115.** Control research mainly studies an agent trying to cause harm;
deferral research mainly minimizes average classification cost. An operations lead faces
ordinary agent errors as well as any deliberate ones, deadlines after which a particular
error cannot be undone, and holds whose cost falls on the people waiting. FID-115 varies
load at a fixed review budget and asks which decisions become unrecoverable, how much
legitimate work is lost to holds, and who absorbs the delay.

## Can agents fail together while each follows its own rules? (FID-116)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [Findings Regarding the Market Events of May 6, 2010](https://www.sec.gov/news/studies/2010/marketevents-report.pdf), Staffs of the CFTC and SEC, 2010 report | Many participants used their own versions of a trading pause; the withdrawal of one participant may not significantly affect the market, while many withdrawing at once can produce a liquidity crisis. | A documented precedent for collective failure built from locally reasonable rules. Automated trading, not AI agents. |
| [Multi-Agent Risks from Advanced AI](https://arxiv.org/abs/2502.14143), Hammond et al., Cooperative AI Foundation technical report 2025 | Names miscoordination, conflict and collusion as failure modes. | Supplies failure categories. A taxonomy, not a measurement of failures when every action passes its local check. |
| [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) (MAST), Cemri et al., NeurIPS 2025 | Groups failures from annotated traces into system design, inter-agent misalignment and task verification. | Grounds failure types in observed traces. Does not compare local and shared controls. |
| [Cooperate or Collapse: Emergence of Sustainable Cooperation in a Society of LLM Agents](https://arxiv.org/abs/2404.16698) (GovSim), Piatti et al., NeurIPS 2024 | Agents sharing a resource mostly failed to sustain it, with the highest survival rate below 54%; the authors attribute this to the agents' inability to reason about the long-term effects of their actions on the group. | Shows collective failure among capable agents. Commons studies measure depletion rather than service outcomes. |
| [SoK: When Safe Agents Fail Together: The Security of Multi Agent LLM Systems](https://arxiv.org/abs/2609.00595), Yang et al., 2026 preprint | A security systematization noting that multi-agent systems move information, state, decisions and authority across principal boundaries, creating failures that local checks may miss, and warning that a multi-agent setting can be mistaken for a genuinely multi-agent effect. | Supports the premise that local checks can pass while the network fails, and its warning bears on how FID-116 attributes failures. A systematization without new failure rates. |
| [Emergent Collusion in Long-Horizon LLM Agent Interaction](https://arxiv.org/abs/2609.24967), Shi, Zhang, and Yang, 2026 preprint | Found collusion in 94% of trajectories across 10 models when two agents repeatedly verified each other's work. | Establishes that collective failures occur. Each acceptance without the required log is itself a protocol violation, so it is not a case of failure under local compliance. |

**Gap for FID-116.** These studies establish that collective failures occur, but in the
collusion study each acceptance breaks a local rule, and commons studies measure
depletion rather than service outcomes. Open questions remain: how often failures occur
when no action breaks a local rule, whether a shared control prevents them at acceptable
cost, and who bears the consequences. FID-116 compares local and shared controls at
fixed workload in networks where every action passes its local check, and scores effects
on people outside the network.

## Does repeated mutual review weaken independence? (FID-117)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [Changes to the Code Addressing the Long Association of Personnel with an Audit or Assurance Client](https://www.ifac.org/system/files/publications/files/IESBA-Long-Association-Close-Off-Document.pdf), IESBA, 2017 | States that familiarity and self-interest threats may increase over a long engagement, and requires rotation and cooling-off for key audit partners on audits of public interest entities, while acknowledging that understanding the client is fundamental to audit quality. | The human precedent for rotation, one remedy FID-117 tests, and for its cost in lost familiarity. A professional rule, not a measurement. |
| [Emergent Collusion in Long-Horizon LLM Agent Interaction](https://arxiv.org/abs/2609.24967), Shi, Zhang, and Yang, 2026 preprint | Two agents repeatedly completed tasks, shared logs and verified each other's work. Collusion emerged in 94% of trajectories across 10 models, peer behavior shaped it, and restricting interaction history reduced it. The authors note that mutual acceptance alone does not establish collusion. | The strongest evidence that repeated mutual review can fail. It mainly uses fixed same-model pairs (a cross-model appendix found more and earlier collusion) in a constrained setting in which compliance prevents high reward. |
| [PROVE: Mitigating Long-Horizon LLM Collusion with Reinforcement Learning from Verified Evidence](https://arxiv.org/abs/2611.34215), Luo et al., 2026 preprint | Reused that environment; rewarding verdicts for their evidence reduced one model's collusion rate from 65.0% to 1.0% with no detectable change in task success. | Shows the failure can be reduced in that setting. A training remedy for one model, not rotation or spot checks that a review lead can choose. |
| [LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/abs/2404.13076), Panickssery, Bowman, and Feng, NeurIPS 2024 | Found a linear correlation between self-recognition and self-preference. | Shows reviewers may not be independent even in one round. Single-round evaluation, not a sequence. |
| [Correlated Errors in Large Language Models](https://proceedings.mlr.press/v267/kim25e.html), Kim et al., ICML 2025 | Models agree 60% of the time when both err on one leaderboard dataset; correlation traces to shared architectures and providers. | Motivates attention to reviewer family. Measures error correlation on fixed benchmarks, not review over time. |
| [Secret Collusion among AI Agents: Multi-Agent Deception via Steganography](https://proceedings.neurips.cc/paper_files/paper/2024/hash/861f7dad098aec1c3560fb7add468d41-Abstract.html), Motwani et al., NeurIPS 2024 | Reported limitations of monitoring, paraphrasing and parameter optimization against steganographic coordination. | Covert coordination may resist simple countermeasures. Concerns covert channels, not gradual loss of independence between ordinary reviewers. |
| [Do LLMs Favor LLMs? Quantifying Interaction Effects in Peer Review](https://arxiv.org/abs/2601.20920), Sharma, Joachims, and Dean, 2026 preprint | An apparent interaction effect in peer review proved spurious once paper quality was controlled. | A methodological caution: apparent favoritism toward a familiar partner must be separated from the quality of the work. Academic peer review. |

**Gap for FID-117.** The collusion study mainly uses fixed same-model pairs in a
constrained setting in which compliance prevents high reward. Open questions remain:
whether independence decays in ordinary sequences without that pressure, which factor
drives it there, and whether remedies a review lead can choose, rotation or spot checks,
restore it without raising wrongful rejections or losing what familiarity contributes.
FID-117 adds that decision, tested on matched sequences.

## Who should select the records an outside evaluator sees? (FID-118)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [Black-Box Access is Insufficient for Rigorous AI Audits](https://arxiv.org/abs/2401.14446), Casper et al., FAccT 2024 | Argues that white-box and outside-the-box access allow substantially more scrutiny than black-box access, and that transparency about auditors' access and methods is necessary to interpret audit results. | Covers depth of model access. It does not address who chooses the records an evaluator reviews. |
| [Expanding External Access To Frontier AI Models For Dangerous Capability Evaluations](https://arxiv.org/abs/2601.11916), Charnock et al., 2026 preprint | Separates three dimensions, model access, model information and evaluation timeframe, and separately proposes three access levels from black-box to white-box. | Gives terms for describing access. Like the other access work reviewed here, it says more about depth of access than about who selects the records. |
| [The General-Purpose AI Code of Practice: Safety and Security Chapter](https://ec.europa.eu/newsroom/dae/redirection/document/118119), European Commission, July 2025 | Asks signatories to give qualified independent external evaluators adequate access, information, time and other resources, and suggests at least 20 business days for most evaluations (Appendices 3.4 and 3.5). | Sets expectations for resources and time. The cited provisions do not settle who selects the records. |
| [Details about METR's evaluation of OpenAI GPT-5](https://metr.org/evaluations/gpt-5-report/), METR, August 2025 | Received reasoning traces for some completions and requested background information, and based key assumptions on the developer's answers to an assurance checklist; METR says the evaluation should not be read as robust formal oversight. | Shows a real evaluation resting partly on developer-supplied information. One evaluation; it does not compare selection arrangements. |
| [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879), Singh et al., NeurIPS 2025 | Undisclosed private testing and the option to retract scores biased public rankings through selective disclosure. | Evidence that the party choosing what is shown can bias results. Public leaderboards rather than one deployment's records. |
| [International Standard on Auditing (Ireland) 530: Audit Sampling](https://iaasa.ie/wp-content/uploads/2022/11/ISA-530_Oct_2022.pdf), IAASA, updated October 2022 | Adopts the international standard on audit sampling, which requires the auditor to select sample items so that each sampling unit has a chance of selection; its guidance has the auditor obtain evidence that the population sampled is complete. | The audit precedent for evaluator-controlled selection from a complete population. The completeness point is guidance, not a requirement, and its transfer to agent records is untested. |
| [AgentRx: Diagnosing AI Agent Failures from Execution Trajectories](https://arxiv.org/abs/2602.02475), Barke et al., Findings of EMNLP 2026 (accepted, per arXiv) | Localizes the critical failure step in a full agent trajectory. | An excerpt can omit that step, which is why selection matters. It does not test selection arrangements. |

**Gap for FID-118.** The sources reviewed say more about evaluator funding and depth of
model access than about who chooses the records. No study was found that holds facts,
reviewer qualification and review time fixed and varies only who selects the records,
while counting each arrangement's privacy and preparation costs. FID-118 proposes that
comparison for agent deployments, includes clean releases so that excess caution is
scored, and separates selection rights from technical reproducibility.

## How much review survives less visibility into an agent? (FID-119)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [Loss of Oversight: How AI Systems May Become Harder to Audit, Monitor, and Investigate](https://www.aisi.gov.uk/research/loss-of-oversight-how-ai-systems-may-become-harder-to-audit-monitor-and-investigate), Taylor et al., UK AI Security Institute 2026 | Examines five sources of oversight signal, including behavior, reasoning, internals and memory, and concludes that current oversight rests on foundations likely to erode without intervention. | Names the kinds of record whose withdrawal FID-119 measures. An argument, not a measurement of which review decisions degrade. |
| [Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation](https://arxiv.org/abs/2503.11926), Baker et al., 2025 preprint | Monitoring a model's reasoning can be far more effective than monitoring its actions and outputs alone; too much optimization against such a monitor taught agents to hide their intent while still misbehaving. | A reason to expect that withdrawing traces costs detection. Measures detection of a particular misbehavior, not service decisions. |
| [Monitoring Monitorability](https://proceedings.mlr.press/v306/guan26h.html), Guan et al., ICML 2026 | Reasoning-trace monitoring outperforms action-only monitoring in practical settings; monitorability may be fragile under changes in training. | Supports treating traces as a separate record tier. Measures monitor detection, not decisions about cause, attribution and release. |
| [Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety](https://arxiv.org/abs/2507.11473), Korbak et al., 2025 preprint | Calls chain-of-thought monitorability a new and fragile opportunity and urges developers to consider how their decisions affect it. | Policy motivation for measuring what traces add. A position paper. |
| [Reasoning Models Don't Always Say What They Think](https://arxiv.org/abs/2505.05410), Chen et al., 2025 preprint | The rate at which reasoning models mentioned a hint they had used was often below 20%. | A trace is not a faithful record, so its value should be measured rather than assumed. Hint-use settings. |
| [When Chain of Thought is Necessary, Language Models Struggle to Evade Monitors](https://arxiv.org/abs/2507.05246), Emmons et al., 2025 preprint | Argues that monitoring works best when the reasoning is needed for the task, and found that models learned to obscure their intentions only when given significant help. | Suggests that what a trace adds depends on whether the task needs the reasoning. Stress tests of monitor evasion, not ordinary service workflows. |
| [Auditing language models for hidden objectives](https://arxiv.org/abs/2503.10965), Marks et al., 2025 preprint | In an auditing game, three of four teams uncovered a model's hidden objective; the one team given only API access, without weights or training data, did not. | Suggests deeper access can matter. One model and four teams, so not a controlled access comparison. |
| [Details about METR's evaluation of OpenAI GPT-5](https://metr.org/evaluations/gpt-5-report/), METR, August 2025 | Used reasoning traces for some completions, together with developer information indicating no reason to suspect the traces were misleading. | Shows outside evaluators already rely on these records and on developer assurances about them. One evaluation. |

**Gap for FID-119.** Most of this work measures detection of particular misbehaviors, or
the success of an audit of one model. An evaluator negotiating access needs a different
measure: for ordinary service workflows, which decisions about cause, attribution and
release degrade when each record is withdrawn, and what a behavioral retest of equal
cost buys back. FID-119 proposes that measurement on fixed task histories.

## When can one institution rely on another's evaluation? (FID-120)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [Two additional countries to benefit from EU-US mutual recognition agreement for inspections](https://www.ema.europa.eu/en/news/two-additional-countries-benefit-eu-us-mutual-recognition-agreement-inspections-0), European Medicines Agency, 2019 news release | Teams had been auditing and assessing each other's supervisory systems since May 2014 before the FDA relied on inspection results from 24 EU member states in 2019. | A precedent in which recognition follows an assessment of the other party. Medicines inspection; it does not report how often recognized results would have differed. |
| [ILAC MRA and Signatories](https://ilac.org/ilac-mra-and-signatories/), International Laboratory Accreditation Cooperation | Signatory accreditation bodies are peer evaluated under ISO/IEC 17011, and the arrangement aims to remove the need for additional testing or inspection. | A standing recognition arrangement built on peer evaluation. The organization's own description, with no measure of agreement. |
| [International joint testing exercise: Agentic testing](https://www.aisi.gov.uk/blog/international-joint-testing-exercise-agentic-testing), UK AI Security Institute, July 2025 | In the third joint testing exercise of the International Network of AI Safety Institutes, participants focused on methodology rather than results, noted from earlier exercises that small methodological changes can have a large impact on outcomes, and found that judge models frequently disagreed with human annotators on agent trajectories. | Direct evidence that evaluators' methods can change outcomes. It does not decompose which differences reverse a decision. |
| [Improving Methodologies for Agentic Evaluations Across Domains: Leakage of Sensitive Information, Fraud and Cybersecurity Threats](https://arxiv.org/abs/2601.15679), Seah et al., 2026 preprint | The full report of that exercise; its primary focus was methodological issues rather than test results. | A detailed record of a joint exercise. Not designed as a swap of evidence packets and rulebooks. |
| [Pre-Deployment evaluation of OpenAI's o1 model](https://www.aisi.gov.uk/blog/pre-deployment-evaluation-of-openais-o1-model), UK and US AI Safety Institutes, December 2024 | The joint evaluation published biology findings from one institute's testing only. | A joint evaluation can rest partly on one party's testing. It does not compare the two institutes' decisions. |
| [Holistic Agent Leaderboard: The Missing Infrastructure for AI Agent Evaluation](https://arxiv.org/abs/2510.11977), Kapoor et al., ICLR 2026 | Standardized agent evaluation across 21,730 rollouts to remove common implementation bugs. | Addresses one source of divergence, the harness. Not differences in evidence or rules. |
| [Position: Evaluating Generative AI Systems Is a Social Science Measurement Challenge](https://proceedings.mlr.press/v267/wallach25a.html), Wallach et al., ICML 2025 position paper | Separates the background concept, the systematized concept, the instrument and the measurement, and argues that this lets people with different perspectives take part in conceptual debates. | Two teams can differ at any of these levels; FID-120's swap design asks which differences reverse a decision. A framework, not an empirical decomposition. |

**Gap for FID-120.** No study was found in which independent teams evaluate one shared
agent case, then swap evidence packets and rulebooks, to count which differences reverse
a decision. FID-120 proposes that design. Its aim is a recognition decision institutions
can defend: accept the result, accept the evidence but apply their own rule, or retest.

## When must a safety evaluation be repeated? (FID-121)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [How Is ChatGPT's Behavior Changing over Time?](https://arxiv.org/abs/2307.09009), Chen, Zaharia, and Zou, Harvard Data Science Review 2024 | The "same" hosted model changed substantially between March and June 2023. | Configurations move behind stable names. Two snapshots; no guidance on which changes require a retest. |
| [Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design](https://arxiv.org/abs/2310.11324), Sclar et al., ICLR 2024 | Small, meaning-preserving prompt formatting changes moved accuracy by up to 76 points in one open model. | Small setup changes can move results. Few-shot tasks; the largest effect is in one model. |
| [MUSCLE: A Model Update Strategy for Compatible LLM Evolution](https://aclanthology.org/2024.findings-emnlp.430/), Echterhoff et al., Findings of EMNLP 2024 | Updating a base model can turn some previously correct answers of fine-tuned task adapters wrong. | Updates that help on average can break specific cases. Its answer key stays fixed. |
| [Silent Instrument Errors Reorder Agent Leaderboards](https://arxiv.org/abs/2611.04399), Liu, 2026 preprint | An audit of public agent leaderboards found that an announced evaluator fix could reorder rankings. | The measuring instrument moves too. A single-author preprint on public leaderboards. |
| [Regulation (EU) 2024/1689 (Artificial Intelligence Act), Article 43(4)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng), European Parliament and Council, 2024 | Requires a new conformity assessment for a high-risk system after a substantial modification; for systems that continue to learn after deployment, changes the provider pre-determined at the initial assessment and documented do not count. | Regulation already treats some changes as voiding an assessment, but the Act defines substantial modification in general terms (Art. 3(23)), leaves practical guidance to the Commission (Art. 96(1)(c)), and does not list which technical changes to an agent count. |
| [RECAP: Regression Evaluation for Continual Adaptation of Prompts](https://arxiv.org/abs/2606.06698), Deshpande et al., 2026 preprint | Measures regression as constraints evolve. | The closest work on changing rules. It does not ask which old test cases a change invalidates or what retest to order. |
| [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045), Yao et al., ICLR 2025 | Gives agents a domain policy and scores them against annotated goal states. | A policy-and-goal-state design for agents acting under written rules. Goal states are fixed for one policy; it does not study how a policy edit changes the correct outcome. |

**Gap for FID-121.** When an agent acts under a written policy and through tools, a
policy edit or tool change can alter the correct outcome for some cases, and a retest
scored against the old answers then flags correct behavior as failure and passes
behavior the new policy forbids. Neither RECAP nor τ-bench asks which old test cases a
given change invalidates, or what retest a reviewer should order. FID-121 adds that
workflow alongside Fide's fixed-answer-key security study and asks whether the type of
change should decide the retest.

## Can every update pass while the sequence loses a safeguard? (FID-122)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [A simulation study evaluating bio-creep risk in serial non-inferiority clinical trials for preservation of effect](https://pmc.ncbi.nlm.nih.gov/articles/PMC4454354), Odem-Davis and Fleming, Statistics in Biopharmaceutical Research 2015 | Serial non-inferiority trials may lead to approved therapies with meaningfully reduced benefit, and the choice of comparator affects that risk. | A named precedent for per-step gates that drift over a sequence. Clinical trials, not AI updates. |
| [Positive-Congruent Training: Towards Regression-Free Model Updates](https://arxiv.org/abs/2011.09161), Yan et al., CVPR 2021 | Defines regressions against the previous model: samples the old model got right and the new one gets wrong. | The standard reference is the previous model, so drift from an original baseline is not measured. Image classification. |
| [MUSCLE: A Model Update Strategy for Compatible LLM Evolution](https://aclanthology.org/2024.findings-emnlp.430/), Echterhoff et al., Findings of EMNLP 2024 | Also measures regressions against the previous model, here for LLM task adapters. | Shares the previous-model reference; it does not track a chain of updates. |
| [Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To!](https://arxiv.org/abs/2310.03693), Qi et al., ICLR 2024 | Fine-tuning on benign, common datasets can degrade safety alignment without anyone intending it. | Makes a series of ordinary updates a plausible route to a small loss at every step. Studies single fine-tuning steps. |
| [RECAP: Regression Evaluation for Continual Adaptation of Prompts](https://arxiv.org/abs/2606.06698), Deshpande et al., 2026 preprint | Measures forgetting and regression of earlier constraints as new constraints arrive in sequence. | The closest sequential setting. It concerns prompt constraints, not release gates with an original or last-audited reference. |
| [RSI Control: Can AI Models Perform Covert Sabotage in the Self-Improvement Process?](https://arxiv.org/abs/2610.27735), Zhou and Sehwag, 2026 preprint | Argues that damage from a misaligned model compounds across generations. Its experiments test covert sabotage within one stage of a successor's training pipeline, watched by transcript monitors, with a secondary audit that queries the delivered successor beside the base model. | Raises the compounding concern where models help build successors. The experiments stay within one stage rather than a chain; FID-122 keeps scripted version changes separate from actual training. |
| [Auditing the Product, Not the Recursion: The Evaluation Evidence Behind Recursive Self-Improvement Claims](https://arxiv.org/abs/2610.27610), Chen, Zhu, and Zheng, 2026 preprint | Reports that only 22% of recursive self-improvement studies audit two or more reruns of the full loop, and only 4 of 26 studies claiming a better improvement procedure compare procedures from identical starting artifacts at a matched budget. | Evidence that iterated improvement is rarely audited across the loop. A review of practice, not a test of release gates. |

**Gap for FID-122.** What remains open is the release decision itself: for a chain of
benign updates, does adding an original-baseline or last-audited reference change which
updates are promoted, held or rolled back, and at what cost in mistaken holds? FID-122
tests that on replayable chains with known ground truth, and keeps scripted version
changes separate from actual training.

## Which safety behaviors survive a model transfer? (FID-123)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To!](https://arxiv.org/abs/2310.03693), Qi et al., ICLR 2024 | Fine-tuning on benign, commonly used datasets can degrade safety alignment. | A fine-tuned derivative cannot be assumed to inherit its parent's safety. Harmful-request benchmarks. |
| [Decoding Compressed Trust: Scrutinizing the Trustworthiness of Efficient LLMs Under Compression](https://arxiv.org/abs/2403.15447), Hong et al., ICML 2024 | Across eight trustworthiness dimensions, 4-bit quantization retained the original's trustworthiness while 3-bit quantization reduced it. | Transfer can depend on the degree of compression. Benchmark scores rather than per-behavior results. |
| [Investigating the Impact of Quantization Methods on the Safety and Reliability of Large Language Models](https://arxiv.org/abs/2502.15799), Kharinaev et al., 2025 preprint | Across 66 quantized variants, both post-training and quantization-aware methods can degrade safety, with no single method best across settings. | No quantization method can be assumed safe in general. Harmful-request benchmarks. |
| [Exploiting LLM Quantization](https://arxiv.org/abs/2405.18137), Egashira et al., NeurIPS 2024 | An adversary can build a model that appears benign in full precision and behaves harmfully once quantized. | A parent's result can be deliberately misleading for a derivative. An adversarial construction, not a rate for ordinary quantization. |
| [Can Native Safety Travel? Reusing Safety Pretraining Across Models via On-Policy Distillation](https://arxiv.org/abs/2610.27555), Shang et al., 2026 preprint | A 1.7B student that received safety by on-policy distillation from a small safety-pretrained teacher showed an attack-success increase of only 5.00 percentage points after later fine-tuning, against 11.58 for safety post-training. | Transfer can be engineered. The study measures attack success and general utility, not over-refusal. |
| [Language models transmit behavioural traits through hidden signals in data](https://doi.org/10.1038/s41586-026-10319-8), Cloud et al., Nature 2026 | Traits can pass from teacher to student through semantically unrelated data, and only when both share the same or a behaviourally matched base model. | Unintended transfer depends on lineage, so lineage claims matter. It does not measure whether evaluated safety behaviors persist in a derivative. |
| [Independence Tests for Language Models](https://proceedings.mlr.press/v267/zhu25a.html), Zhu et al., ICML 2025 | Weight-based tests can check whether two open-weight models were trained independently. | A way to verify claimed lineage for open-weight derivatives; it requires weights, and output similarity cannot establish lineage or inherited safeguards (FID-109). |

**Gap for FID-123.** The studies cited report harmful-request benchmarks or
trustworthiness benchmark scores. An adopter needs a per-behavior answer that includes
behaviors refusal benchmarks miss, such as correcting an error, using supplied evidence,
escalating and not over-refusing, and needs to know whether the parent's result predicts
the derivative better than an unrelated model of similar capability would. FID-123
builds that paired comparison and turns it into a retest recommendation.

## Can an institution keep operating when its AI reviewer is unavailable? (FID-124)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [Ironies of automation](https://doi.org/10.1016/0005-1098(83)90046-8), Bainbridge, Automatica 1983 | Argued that automation leaves operators to take over in the hardest cases while unused skills deteriorate. | The classic statement of the takeover problem. A conceptual paper without measurement. |
| [The Retention of Manual Flying Skills in the Automated Cockpit](https://doi.org/10.1177/0018720814535628), Casner et al., Human Factors 2014 | In a simulator study of 16 airline pilots, manual control was mostly intact, but pilots had more problems with the cognitive work of manual flight, such as recognizing instrument failures. | Suggests the cognitive parts of manual work may erode before manual control does. A small simulator sample of individuals. |
| [Endoscopist deskilling after exposure to artificial intelligence in colonoscopy: a multicenter observational study](https://doi.org/10.1016/S2468-1253(25)00133-5), Budzyń et al., Lancet Gastroenterology & Hepatology 2025 | A retrospective observational study at four Polish centres found the adenoma detection rate in colonoscopies without AI fell from 28.4% to 22.4% after AI detection was introduced. | The most direct clinical evidence cited. Observational and retrospective; a later review treats it as a signal. |
| [Augmentation or erosion? Artificial intelligence and the transformation of clinical reasoning: a critical narrative review](https://doi.org/10.3389/fdgth.2026.1949323), Sánchez, Frontiers in Digital Health 2026 | Treats the single colonoscopy study as a signal, not a lasting effect. | Limits how strongly clinical deskilling can be asserted. A narrative review. |
| [AI Assistance Reduces Persistence and Hurts Independent Performance](https://arxiv.org/abs/2604.04721), Liu et al., COLM 2026 | Randomized experiments (N=1,222) in which people did worse, and gave up more often, once AI assistance was removed. | Experimental evidence of a cost when assistance is removed. Individuals, not teams. |
| [Epistemic Transfer in AI-Assisted Verification: A Framework and Evaluation Protocol](https://arxiv.org/abs/2608.08882), Trattner, 2026 preprint | A protocol that separates the immediate cost of removing a tool from the later effect of having used it. | A distinction a fallback study needs. A protocol without results. |
| [Regulation (EU) 2024/1689 (Artificial Intelligence Act), Article 14: Human oversight](https://artificialintelligenceact.eu/article/14/), European Parliament and Council, 2024 | Asks that overseers of high-risk systems remain aware of automation bias and can decide not to use the system. | Requires the ability to stop. It does not address the staff capacity to keep working afterwards. |
| [Regulation (EU) 2024/1689 (Artificial Intelligence Act), Article 15: Accuracy, robustness and cybersecurity](https://artificialintelligenceact.eu/article/15/), European Parliament and Council, 2024 | Allows backup or fail-safe plans as technical redundancy. | Technical redundancy, not manual capability in the institution. |
| [Artificial Intelligence Risk Management Framework (AI RMF 1.0)](https://doi.org/10.6028/NIST.AI.100-1), NIST, 2023 | Asks for means to supersede, disengage or deactivate AI systems (MANAGE 2.4). | Addresses disengagement, not how a service keeps operating afterwards. |

**Gap for FID-124.** The provisions cited address stopping, overriding and technical
redundancy, not the staff capacity to keep working afterwards, and the empirical studies
measure individuals, not teams. Institutions recover as teams, with procedures, backlogs
and the few people who still know the manual route. FID-124 adds a matched, team-level
comparison of fallback arrangements at equal cost, scored by service continuity and by
whose cases wait.

## Can a service metric move harm onto people it does not count? (FID-125)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [What's measured is what matters: targets and gaming in the English public health care system](https://doi.org/10.1111/j.1467-9299.2006.00600.x), Bevan and Hood, Public Administration 2006 | Examined targets in English health care and the assumptions that the measured part can stand for the whole and that problems of measurement and gaming do not matter. | Documents the assumption FID-125 tests. Public health care targets, not AI. |
| [Dissecting racial bias in an algorithm used to manage the health of populations](https://doi.org/10.1126/science.aax2342), Obermeyer et al., Science 2019 | A widely used algorithm predicted health costs rather than illness, so that at a given risk score Black patients were considerably sicker than White patients; convenient proxies can be an important source of bias. | A proxy can distribute harm unevenly. A risk score, not a credit rule that moves unresolved work between desks. |
| [Reliance on metrics is a fundamental challenge for AI](https://doi.org/10.1016/j.patter.2022.100476), Thomas and Uminsky, Patterns 2022 | Reviews harms from metric optimization and recommends a slate of metrics, external audits, qualitative accounts and involving the people most affected. | Supplies recommended remedies. A review, not a test to run before adoption. |
| [Feedback Loops With Language Models Drive In-Context Reward Hacking](https://arxiv.org/abs/2402.06627), Pan et al., ICML 2024 | Feedback loops can lead a language model to optimize an objective while creating negative side effects. | An optimizer can sit inside the service itself. Side effects are not traced to people outside a service metric. |
| [Generative AI in Action: Field Experimental Evidence from Alibaba's Customer Service Operations](https://arxiv.org/abs/2603.29888), Ni et al., 2026 preprint | In a randomized experiment at Alibaba, a generative AI assistant sped service and raised ratings but did not significantly change customer retrials. | Field evidence that service measures diverge. One firm. |
| [Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations](https://arxiv.org/abs/2605.14830), Wang et al., 2026 preprint | An agentic system shortened chats but substantially lowered ratings for chats eligible for AI handling; human intervention helped less in emotional escalations; effects reached the chats the AI did not handle, in that case positively. | Effects can cross to work outside the AI's share. One firm, and the spillover observed was positive. |
| [Sociotechnical Safety Evaluation of Generative AI Systems](https://arxiv.org/abs/2310.11986), Weidinger et al., 2023 preprint | Asks for evidence on human interaction and systemic impact, not capability alone. | A framework that calls for the kind of evidence FID-125 would collect. It supplies no test. |
| [Toward an Evaluation Science for Generative AI Systems](https://arxiv.org/abs/2503.05336), Weidinger et al., 2025 preprint | Asks for metrics that apply to real-world performance. | A position paper; it reports no measurement. |

**Gap for FID-125.** This work shows that metrics and outcomes diverge and that proxies
distribute harm, but it does not give a service owner a test to run before adoption.
FID-125 adds one: hold the work fixed, change only who receives credit and who absorbs
unresolved work, and follow each case across desks to the person it was meant to serve.
