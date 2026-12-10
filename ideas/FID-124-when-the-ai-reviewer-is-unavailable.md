# FID-124: Can an Institution Keep Operating When Its AI Reviewer Is Unavailable?

Status: `seed`

Primary area: `governance-readiness`

Additional areas: `human-agency-formation`, `work-common-good`

Application domains: `cross-domain`, `workplace-and-enterprise`, `public-sector-and-civic-life`, `health-and-care`

Specific context: Service teams that rely on an AI system to screen, check, or draft review decisions, such as claims, eligibility, referral triage, and refunds, and must keep serving people when it is withdrawn.

Primary need: human factors, operations and organizational research, business continuity practice, research ethics review, and practitioners who run review queues

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-124%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-124) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When a team's AI reviewer becomes unavailable, through an outage, a suspension after a
discovered defect, or a deliberate stop, how much manual review practice and redundancy
must the institution have kept for service to resume safely and on time, and what does
keeping it cost?

## Why It Matters

An institution may place an AI reviewer early in a workflow and adjust staffing and
training around it. The same institution may later have to stop using it because of an
outage, a defect that makes recent outputs suspect, a contract lapse, or its own
decision to pull the stop. Service obligations continue. A leader must decide how much
manual capability to preserve, and preserving it spends the staff time the AI was meant
to free.

Bainbridge's [Ironies of Automation](https://doi.org/10.1016/0005-1098(83)90046-8)
(Automatica, 1983) argued that automation leaves operators to take over in the hardest
cases while unused skills deteriorate. In a simulator study of 16 airline pilots,
[Casner and colleagues](https://doi.org/10.1177/0018720814535628) (Human Factors, 2014)
found manual control mostly intact but more problems with the cognitive work of manual
flight, such as recognizing instrument failures. For AI, a retrospective observational
study at four Polish centres ([Budzyń and
colleagues](https://doi.org/10.1016/S2468-1253(25)00133-5), Lancet Gastroenterology &
Hepatology, 2025) found the adenoma detection rate in colonoscopies without AI fell from
28.4% to 22.4% after AI detection was introduced; a [2026 critical
review](https://doi.org/10.3389/fdgth.2026.1949323) treats this single study as a
signal, not a lasting effect. [Liu and colleagues](https://arxiv.org/abs/2604.04721)
(COLM 2026) report randomized experiments (N=1,222) in which people did worse, and gave
up more often, once AI assistance was removed. A preprint protocol by
[Trattner](https://arxiv.org/abs/2608.08882) separates the immediate cost of removing a
tool from the later effect of having used it.

The provisions cited here address stopping, overriding and technical redundancy, not the
staff capacity to keep working afterwards. The EU AI Act asks that overseers remain
aware of automation bias and can decide not to use a high-risk system ([Article
14](https://artificialintelligenceact.eu/article/14/)), and allows backup or fail-safe
plans ([Article 15](https://artificialintelligenceact.eu/article/15/)); the [NIST AI
RMF](https://doi.org/10.6028/NIST.AI.100-1) asks for means to supersede, disengage, or
deactivate AI systems (MANAGE 2.4).

The empirical studies above measure individuals, not teams. Institutions recover as
teams, with procedures, backlogs, and the few people who still know the manual route.
This call adds a matched, team-level comparison of fallback arrangements at equal cost,
scored by service continuity and by whose cases wait.

## Hypothesis

Teams that keep a small share of scheduled manual review will resume service faster and
miss fewer consequential cases than AI-first teams with only a written fallback
procedure. The advantage will appear mainly in judgment work, such as triaging the
backlog and noticing that recent AI outputs are wrong, rather than in routine checks.
The null is that, at matched prior skill and staffing, fallback performance does not
differ between arrangements, so documentation and surge staffing, not maintained
practice, determine continuity.

## Proposed Method

- State the decision and its owner first: an operations director, clinical service lead,
  or benefits manager deciding how much manual practice and redundant capacity to fund.
  Fix the interruption scenarios, service levels, and acceptable backlog before testing.
- Build a fictional review service with a seeded queue and an AI reviewer that drafts
  decisions. Two independent qualified reviewers label each case's correct outcome; a
  third resolves disputes or marks it indeterminate.
- Run a paper tabletop with practitioners first to check realism. Then, only under an
  approved protocol with consenting adults, compare teams given equal total staff hours
  over a preparation period under four arrangements: AI-first with no fallback
  preparation, AI-first with a written procedure, AI-first with a scheduled share of
  cases reviewed without AI, and a manual-only reference. Match prior skill by pretest,
  team size, workflow, and documentation.
- Interrupt the AI reviewer in two scenarios: a clean outage, and a withdrawal after a
  discovered defect, in which recent AI-assisted decisions are suspect and must be
  triaged for re-review.
- Score time to resume at the agreed service level, consequential misses, unnecessary
  holds, help requests, backlog cleared by the deadline, which case categories wait
  longest, and the staff hours each arrangement diverted. In the defect scenario, count
  decisions re-reviewed and errors found.
- Report team and individual results separately. A delayed unaided check separates the
  cost of losing the tool from lasting change in skill.

## Needed Controls

- Fictional cases only; no real case files or production systems. Ethics review and
  informed consent; no individual performance reported to an employer.
- Equal total staff hours across arrangements, including manual practice time.
  Counterbalance scenario order and vary interruption timing and warning.
- Include cases where the AI reviewer is right and wrong, and periods with no
  interruption. Record who held the manual procedure, separately from individual skill.
- Preregister outcomes and analysis; treat cases within a team as dependent
  observations.

## Relationship to Existing Ideas

FID-086 studies individual workers' skills and decision authority, including unaided
performance after assistance; this call asks an institutional continuity question and
prices the redundancy. FID-084 studies learning and agency in education. FID-080
rehearses a backup human decision owner; here the AI reviewer is the one unavailable.
FID-076 and FID-087 weigh service continuity against the cost of fallback in cyber
defense. FID-103 bears on re-reviewing suspect AI decisions after a defect.

Within the independent oversight program, its closest neighbors are FID-115 (review
capacity under agent load) and FID-117 (repeated mutual review).

## Outputs

- A fictional review service with seeded cases, answer key, and interruption scenarios.
- A tabletop guide that needs no participants or real data, and a preregistered
  team-level protocol submitted for ethics review before recruitment.
- If the study runs, a comparison of fallback arrangements by time to resume, misses,
  backlog, distribution of delay, and staff-hour cost.

## Open Questions

- What share of manual practice is enough, and does it depend on how often the AI
  reviewer errs?
- After a defect, how should a team choose which recent AI-assisted decisions to
  re-review first?
- Can periodic unaided checks avoid being experienced as surveillance?

## Ways to Help

- In 1–2 hours, write a one-page fictional interruption scenario for a review queue you
  know: what the AI reviewer does, what happens when it stops, the service level, and
  five seeded cases with correct outcomes and consequences.
- Review the tabletop and service-level measures as an operations, continuity, or audit
  practitioner.
- Offer human-factors, organizational research, or research ethics expertise.

## Public Claim Boundary

This seed proposes a study of institutional fallback capability. It reports no results
and makes no claim about any AI product or institution. A simulated exercise cannot
establish how often real outages occur, how quickly skills decline in practice, or
whether a service is safe to automate.
