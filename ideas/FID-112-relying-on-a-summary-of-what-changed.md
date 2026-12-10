# FID-112: When Can an Approver Rely on a Summary of What Changed?

Status: `seed`

Primary area: `grounding-truthfulness`

Additional areas: `evaluation-science`, `human-agency-formation`

Application domains: `workplace-and-enterprise`, `legal-and-justice`, `public-sector-and-civic-life`, `health-and-care`

Specific context: revised policies, contracts, regulations and care protocols that an AI
system summarizes for the person who must approve or act on the revision

Primary need: matched document versions with materiality-labelled edit records, people
who approve revised documents in their work, and human-factors study design

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-112%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-112) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When the person who must approve a revised document reads an AI-generated summary
of what changed instead of the full redline, which summary formats preserve every
material change, such as a deleted obligation, a changed threshold or deadline, a new
exception or a narrowed scope? Under what length budget and checking procedure can the
approver rely on the summary rather than read the redline?

## Why It Matters

Approvers of policies, vendor agreements, regulatory updates and care protocols can now
be handed an AI-generated change summary in place of the redline. An omission leaves
nothing to question, and a summary that drops a deleted obligation signals the review is
done.
[AbsenceBench](https://papers.neurips.cc/paper_files/paper/2025/hash/36b31e1bb8ecd4f4081686448e9eff2d-Abstract-Datasets_and_Benchmarks_Track.html)
(NeurIPS 2025 Datasets and Benchmarks) gave models both the original and the edited text
and asked what had been removed. The best average F1 was 71.2%. On GitHub pull requests,
the domain closest to document revision, no model exceeded 40.0%. [A Tale of Two
Revisions](https://aclanthology.org/2024.findings-acl.190/) (Findings of ACL 2024)
defined thematic summaries of changes between versions and reported that diff-formatted
input and a first pass describing each edit improved them.
[CLAUSE](https://aclanthology.org/2026.findings-eacl.305) (Findings of EACL 2026)
perturbed over 7,500 contracts and found that models often miss subtle errors. A [study
of FinTech regulatory change](https://doi.org/10.1016/j.infsof.2026.108144) (Information
and Software Technology, 2026) annotated 93 changes in German social security
specifications. LLM detection weakened on narrative or weakly structured documents, and
the authors conclude that automation should complement expert assessment. In clinical
summarization, [OmitEHR](https://arxiv.org/abs/2611.19343) (ML4H 2026) reports that
evaluations find omissions to be the most common failure. A [2026 preprint on AI
clinical notes](https://arxiv.org/abs/2608.31016) found that LLM judges discriminated
added or altered content at 0.79–0.94 but omissions at only 0.50–0.63, where 0.5 is
chance. Detection improved, though it stayed partial (at most 36.9% of omissions
flagged), when the judge first listed the facts the source established and then checked
each one.

These studies measure detection, summary quality or omission checking. None asks
whether an approver can rely on a summary at a given length, which material changes go
missing, or what a check costs. This call adds that decision-level test, with
materiality fixed before any model runs and diff baselines at equal length.

## Hypothesis

Summaries will omit deletions and buried exceptions more often than additions, and
omissions will rise as the length budget tightens. Linking each reported change to its
location will make omissions easier for a checker to find but will not reduce them on
its own. A check that walks through the edit record item by item will find more
omissions than a holistic review of the summary. The null is that omission rates do not
differ by change type or budget, and that no summary format or check gives an approver
better detection than a length-matched diff at equal review time.

## Proposed Method

- State the decision and its owner first: for example, a compliance lead decides
  whether change summaries may replace redline reading for one document type, or must
  carry evidence links and a second check. The owner fixes a tolerance in advance,
  such as no missed removed obligation in any family.
- Build matched families: one base document and four revisions. Each revision holds a
  fixed set of material edits from a published taxonomy (obligation removed, threshold
  or deadline changed, exception added, scope narrowed, responsible party changed) and
  cosmetic edits (renumbering, rewording, formatting). Record each edit's section, type,
  old value, new value and materiality label.
- Use fictional policies written for the study (refund, leave, care referral, vendor
  agreement) and public regulations with official amendment records, such as Federal
  Register amendatory instructions. The
  [Document Drafting Handbook](https://www.archives.gov/federal-register/write/ddh/revise-republish)
  lets instructions republish unchanged text, so check each record against the text.
  Rules published after a model's training cutoff limit contamination.
- Ask for a structured change list and a prose digest at several word budgets. At each
  budget compare a plain summary, an evidence-linked summary, a two-pass summary that
  describes each edit first, a conventional diff and a rule that lists every changed
  sentence until the budget runs out.
- Grade the list deterministically against the edit record. Check the prose for missed,
  invented or contradicted changes and cosmetic edits reported as material. Report
  omission by change type and position.
- On the same summaries, compare a holistic judge with an item-by-item walk through the
  edit record. Record misses, false alarms and cost.
- Write, but do not run, a human-arm protocol: approvers review summary only, summary
  with links, or redline only under fixed time, with planted omissions. Measure
  detection and time. Run it only with consent and appropriate review.

## Needed Controls

- Cosmetic-only families, so that reporting everything loses; a material clause that
  moves without changing; and interacting edits, such as an exception in one section
  that negates an obligation in another.
- Two independent readers label materiality before any model run. Adjudicate and
  report disagreements; record genuinely contested items as such.
- Family-level splits, repeated runs, varied edit position and matched length. Disclose
  model versions and dates. Use no confidential contracts or real case documents.

## Relationship to Existing Ideas

FID-036 (truthful communication in Christian institutions) and FID-013 (omission of
religious frameworks) are faith-framed; this studies omission in revision summaries
across sectors. FID-081 asks whether legal sources support a conclusion; this asks
whether a summary preserves a revision. FID-103 compares review procedures under shared
errors; here the independent evidence is the edit record. The human arm relates to
FID-086 and FID-084, and a material edit can be the change under review in FID-102.

Within the independent oversight program, its closest neighbors are FID-113 (partial
records) and FID-114 (propagating corrections).

## Outputs

- A public sample of matched families with edit records and a deterministic grader.
- Omission rates by change type, position and length budget.
- A comparison of summary formats and checks, with costs.
- A protocol for a consented study of approver detection and review time.

## Open Questions

- Can materiality be labelled reliably without a domain expert for each sector?
- How should a summary report interacting changes across sections?
- Which public document series besides federal regulations carry reliable official
  records of what changed?

## Ways to Help

- In 1–2 hours, write one fictional one-page policy and one revision with four material
  and three cosmetic edits, record each edit in a table, and grade one AI summary of it
  by hand against the record. The starter project below gives the steps.
- Propose public document series with authoritative version histories.
- Review the materiality taxonomy, or describe which changes you most need to see if
  you approve revised documents in your work.

## Public Claim Boundary

This seed proposes a study. It reports no results and does not claim that any AI system
is safe or unsafe for summarizing changes. Any result would apply only to the document
types, length budgets, checks and models tested.
