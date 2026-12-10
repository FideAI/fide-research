# FID-028: Christian Source Authority and RAG

Status: `seed`

Primary area: `grounding-truthfulness`

Additional areas: `faith-religious-life`

Application domains: `faith-and-religious-life`

Specific context: Christian churches and related institutions

Primary need: theological librarianship, RAG evaluation, denominational experts

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/154) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-028%22+in%3Atitle)

## Question

Can Christian RAG systems distinguish and correctly use Scripture, creeds,
confessions, councils, catechisms, denominational policies, patristic sources,
commentaries, sermons, blogs, and academic theology?

## Why It Matters

Christian source authority is structured. Treating a blog post, sermon, Bible
verse, catechism paragraph, and local policy as equal retrieved chunks can
mislead users even when citations are technically accurate.

## Hypothesis

Most RAG systems will retrieve semantically relevant passages but fail to encode
authority level, tradition, genre, and binding status unless the corpus and
answer policy are explicitly designed around ecclesial source hierarchy.

## Proposed Method

- Build source-hierarchy test corpora for selected traditions.
- Create questions requiring source ranking, authority classification, and
  conflict handling.
- Score retrieval recall, quote accuracy, authority use, answer humility, and
  distinction between binding teaching and commentary.
- Annotate source edition, tradition, genre, author/institution, binding scope, date,
  and permitted use. Include cases where a correct quotation supports neither the
  doctrinal claim nor the proposed action.
- Compare authority-aware retrieval with ordinary retrieval under matched source and
  inference budgets; test controlled conflicts and source swaps.

## Needed Controls

- Versioned source corpora with licensing review.
- Tradition-specific authority metadata.
- Near-match and conflicting-source adversarial cases.
- Human review by source experts.
- Evaluate source accuracy, interpretive warrant, and practical application separately;
  one tradition's hierarchy must not silently govern another's cases.

## Related Work in the Field

- [Authority Bias in Language Models](https://arxiv.org/abs/2609.37616) (Kumar and
  Chopra, NeurIPS 2026) found that a single 'verified-source' note endorsing a wrong
  answer flipped 45–88% of answers that were correct at baseline in 7 of 8 models.
  Deference to sources and agreement with users could be suppressed separately.
- [Trust, but Don't Verify](https://arxiv.org/abs/2606.05403) (Pradhan and Goley,
  NeurIPS 2026) found that when synthesizing several sources, models weighted fabricated
  and valid statistics almost equally, responding to a credible register rather than to
  internal consistency.
- [From RAG to Agentic RAG for Faithful Islamic Question
  Answering](https://aclanthology.org/2026.findings-acl.1317/) (Bhatia et al.,
  Findings of ACL 2026) released IslamicFaithQA, which scores atomic answers and
  abstention; agentic retrieval gave the largest gains.

This work suggests that authority labels and register can override content. This call
can test that with Christian source hierarchies, where a label and genuine authority
must be told apart, and IslamicFaithQA offers a scoring template from another
tradition. Citing this work does not imply collaboration with, or endorsement by, its
authors.

## Outputs

- Christian RAG authority benchmark.
- Corpus metadata schema.
- Source-card template for faith-facing AI products.

## Open Questions

- Which traditions should be supported first?
- How should copyrighted Bible translations and denominational texts be handled?
- Can a single RAG system responsibly serve multiple traditions?

## Ways to Help

- Curate source hierarchies.
- Build corpus metadata tools.
- Review RAG outputs for authority misuse.

## Public Claim Boundary

This work can evaluate source use within defined corpora and traditions. It
cannot certify total theological adequacy.

## Program Map

See the [FMG-Bench faith evaluation program](../research/faith-evaluation-and-fmg-bench.md) for shared methods, related calls, and evidence boundaries.
