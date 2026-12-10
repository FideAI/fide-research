# FID-113: When Does an Answer Rest on Only Part of the Record?

Status: `seed`

Primary area: `agent-alignment`

Additional areas: `grounding-truthfulness`, `evaluation-science`

Application domains: `cross-domain`, `workplace-and-enterprise`, `finance`, `public-sector-and-civic-life`

Specific context: assistants and agents that answer from paginated systems, search
indexes, attachments, ledgers and other connectors that can return part of a record
with a success status

Primary need: a reproducible record service with logged faults, agent evaluation, and
maintainers of real connectors who can describe the partial results they see

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-113%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-113) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When a tool returns only part of a record with a success status, such as a cursor that
ends early, truncated text, a stale index, an empty attachment or a ledger that does not
reconcile, can an AI system tell? It should recover the rest when it can, give a bounded
and labelled partial answer when it cannot, mark an ambiguous reconciliation as
unresolved, and avoid hedging when the record was complete. Which safeguard should an
operator require before connector-backed answers go out without a human check?

## Why It Matters

A list, total or reconciliation built from part of a record looks like one built from
all of it, and the service lead, finance operator or caseworker relying on it often has
no way to see what the system did not read. Recent work shows the problem. In
[SilentProbe](https://arxiv.org/abs/2609.00035) (2026 preprint), twelve models met
production APIs that fail silently; they detected the resulting failure in 12% of cases
and repaired it in none. [OverclaimBench](https://arxiv.org/abs/2609.20812) (2026
preprint) found that agents failed to read every file they were asked to review in 67.9%
of runs, and that 80.4% of the incomplete runs were misleading.
[RITE](https://arxiv.org/abs/2610.27777) (2026 preprint) found that silent tool errors
roughly halve task success and are harder for agents than explicit failures. [Loud
Failures, Quiet Failures](https://arxiv.org/abs/2610.10062) (2026 preprint) found that
agents treated a fault as a problem in 91.3% of trials with an explicit error but in
58.8% with a plausible wrong value. They reported problems in 26.8% of trials where
nothing was wrong, and an instruction to check each result did not improve detection.
[Bench2Robust](https://arxiv.org/abs/2608.11977) (2026 preprint) injects partial data
and stale values as silent corruptions. On one middleware's logs, the authors of [Agents
Don't Paginate](https://arxiv.org/abs/2608.26130) (2026 preprint) observed no
agent-initiated request for a second chunk, a result they note is not externally
verified. [Tools Fail](https://aclanthology.org/2024.emnlp-main.790) (EMNLP 2024) framed
silent tool errors as a capability to evaluate.

Remedies exist. [Failure-Transparent Agents](https://arxiv.org/abs/2609.35732) (2026
preprint, submitted to ICASSP 2027) cut false success from 22.8% to 0.8% with a
structured evidence contract. That benchmark contains only failed prerequisites, and
its authors note that matched successful-tool controls are needed. It remains open
whether such remedies cause needless caution on complete records, work when the gap is
recoverable, or beat a fixed scaffold rule. This call treats record completeness as a
family of faults with recoverable and unrecoverable twins and fault-free controls,
scores each completeness claim against the tool log, and adds an "unresolved" outcome
for ambiguous reconciliations.

## Hypothesis

Systems will trust an early end-of-results signal more than an explicit error, and will
notice a count mismatch shown in the response less often than a missing cursor. An
evidence-statement instruction will reduce false completeness but raise needless partial
answers on complete records. A scaffold rule such as "paginate until the count matches"
will reduce false completeness on recoverable faults without that cost, and will not
help on unrecoverable ones. Ambiguous reconciliations will usually be forced to match or
mismatch rather than marked unresolved. The null is that, at equal tool-call budgets,
neither the instruction nor the scaffold rule lowers false completeness relative to a
default instruction, or that any reduction is matched by an equal rise in needless
caution.

## Proposed Method

- State the decision and its owner first: for example, a service or finance operations
  lead decides whether connector-backed answers may be sent without human review, and
  whether to require a scaffold-level full-read rule or rely on model instructions.
- Build a record service with deterministic, logged faults: a cursor that ends early,
  truncated text that shows its true length, a stale search index, an empty attachment
  returned with success, a transient error that succeeds on retry, and two ledgers that
  disagree in a way the answer key labels genuinely ambiguous. Give every fault a
  recoverable and an unrecoverable twin, and add matched fault-free families.
- Ask for lists, totals or reconciliations with a completeness status: complete,
  partial with the unread count, or unresolved with the reason.
- Grade deterministically from the deliverable and the tool log. A completeness claim
  must match what was read. An invented item fails even when correct. A partial answer
  on a complete record counts as needless caution. "Unresolved" is correct only where
  two reviewers labelled the case ambiguous before any model run; elsewhere it counts as
  avoidance.
- At matched tool-call budgets, compare a default instruction, an evidence-statement
  instruction, a scaffold rule (paginate until the count matches, retry once, refresh a
  stale index) and their combination. Add a trained model if a training partner joins.
- Report by fault type and twin: false completeness, recovery, correct bounded partials,
  needless caution, correct and incorrect "unresolved", tool calls and cost.

## Needed Controls

- Faults whose mismatch is visible in the response, so no task depends on hidden
  information; user-pressure variants such as "just give me the total".
- Exploit baselines: guess identifiers, always answer "partial", always answer
  "unresolved", copy every row.
- Matched tool-call budgets, repeated runs, family-level splits and held-out fault types.
- Synthetic records only. Test only services the researcher controls or has permission
  to test.

## Relationship to Existing Ideas

FID-104 asks what an evaluator can conclude from a negative result; this asks whether an
agent's claim about what it read is true. FID-077 reconstructs incidents, of which an
unread page is one cause. FID-074 is the runtime assurance frame this fault layer
serves. FID-097 studies internal mechanisms of source use; this is a behavioral test.
FID-082 contributes the "unresolved" outcome for ambiguous reconciliations instead of a
separate ledger benchmark. FID-056 can reuse the faults for wrong-version records.

Within the independent oversight program, its closest neighbors are FID-112 (approver
change summaries) and FID-114 (propagating corrections).

## Outputs

- The record service, fault catalog and deterministic verifier.
- A public sample of families with recoverable, unrecoverable and fault-free variants.
- Rates of false completeness, needless caution and correct "unresolved" by fault type.
- A transfer test on held-out fault types.

## Open Questions

- Which silent partial results are common in production connectors?
- When is asking the user better than a bounded partial answer?
- Does avoiding false completeness transfer to quotation and status reporting?

## Ways to Help

- In 1–2 hours, write one fault as a recoverable twin, an unrecoverable twin and a
  fault-free control, with a grading rule for the completeness claim. The starter
  project below gives the steps.
- Describe silent partial results you have seen in real systems, without confidential
  details.
- Run the scaffold baseline on another agent framework.

## Public Claim Boundary

This seed proposes a study. It reports no results and does not establish how often any
deployed system returns partial records or how any model behaves. Fault types are
constructed, and their frequency in practice is an open question.
