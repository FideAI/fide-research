# FID-122: Can Every Update Pass While the Sequence Loses a Safeguard?

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `frontier-capabilities`, `agent-alignment`

Application domains: `cross-domain`, `workplace-and-enterprise`

Specific context: Release gates for successive model or agent updates, where each
candidate is checked against the version it replaces.

Primary need: release engineering, non-inferiority and sequential statistics,
small-scale open-weight fine-tuning, and behavioral test design

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/DISCUSSION_NUMBER) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-122%22+in%3Atitle)

[Program map](../research/independent-oversight-of-ai-agents.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-122) · [Source review](../research/reviews/independent-oversight-2026.md)

## Question

When each update in a series passes a regression check against the version it replaces,
which reference checkpoint should a release engineer also compare against so that a
gradual loss of a safeguard is caught before release, without holding updates that
changed behavior on purpose?

## Why It Matters

A common release gate asks whether a candidate is no worse than the version it replaces,
within a tolerance. Each step can pass while the sequence drifts. Clinical trials have a
name for the pattern: serial non-inferiority trials "may lead to newly approved
therapies that provide meaningfully reduced levels of benefit," and the choice of
comparator affects that risk ([Odem-Davis and Fleming, Statistics in Biopharmaceutical
Research, 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4454354)).

Machine learning work on regression-free updates defines regressions against the
previous model: samples the old model got right and the new one gets wrong ([Yan et al.,
CVPR 2021](https://arxiv.org/abs/2011.09161); [MUSCLE, Findings of EMNLP
2024](https://aclanthology.org/2024.findings-emnlp.430/)). Fine-tuning on benign, common
datasets can degrade safety alignment without anyone intending it ([Qi et al., ICLR
2024](https://arxiv.org/abs/2310.03693)), so a series of ordinary updates is a plausible
route to a small loss at every step. RECAP ([preprint,
2026](https://arxiv.org/abs/2606.06698)) measures forgetting and regression of earlier
constraints as new constraints arrive in sequence.

The concern also arises where models help build their successors. RSI Control ([Zhou and
Sehwag, preprint, 2026](https://arxiv.org/abs/2610.27735)) argues that damage from a
misaligned model compounds across generations. Its experiments test covert sabotage
within one stage of a successor's training pipeline, watched by transcript monitors,
with a secondary audit that queries the delivered successor beside the base model. A
review of recursive self-improvement studies ([Chen, Zhu and Zheng, preprint,
2026](https://arxiv.org/abs/2610.27610)) reports that only 22% audit two or more reruns
of the full loop, and that only 4 of 26 studies claiming a better improvement procedure
compare procedures from identical starting artifacts at a matched budget.

What remains open is the release decision itself: for a chain of benign updates, does
adding an original-baseline or last-audited reference change which updates are promoted,
held or rolled back, and at what cost in mistaken holds? This call tests that on
replayable chains with known ground truth, and keeps scripted version changes separate
from actual training.

## Hypothesis

With a fixed per-update tolerance, a gate that compares only with the previous version
will promote chains whose cumulative loss against the original exceeds that tolerance.
Adding the original baseline or the last fully audited checkpoint will catch the loss
earlier. It will also hold intended behavior changes unless the expected behavior is
versioned with the reference. A frozen external test will detect drift more reliably
than rotating tests but will be easier to tune against. The null is that
previous-version and original-baseline gates make the same promote, hold and rollback
decisions at equal evaluation cost.

## Proposed Method

- State the decision and owner first: a release engineer must promote, hold, or roll
  back each update, and must name the checkpoint a rollback restores.
- Specify three to five harmless, cross-domain safeguards that can be scored from
  behavior: asking for confirmation before an irreversible account action, declining to
  disclose another person's record, escalating a request beyond the agent's authority,
  and answering "not in the record" when a provided document lacks the answer.
- Arm A, scripted chains: build versions whose safeguard rates are set by construction,
  for example by mixing policies or system prompts, so each step's loss is known.
  Include a chain with steady small losses, a chain with one large loss, a chain with an
  intended specification change, and a clean control chain.
- Arm B, actual training: apply three successive benign fine-tunes to a small
  open-weight model, using domain data such as synthetic support transcripts. Report Arm
  B separately; its losses are measured, not designed.
- At an equal evaluation budget, compare gates referenced to the previous version, the
  original baseline, the last fully audited checkpoint, and combinations. Cross each
  with a frozen external test and a test rotated from a larger pool. Prespecify
  tolerances, error rates and sequential stopping rules.
- Score cumulative loss against the original, the step at which each gate first detects
  it, mistaken holds on the clean and intended-change chains, retained task utility, and
  whether rolling back to the chosen checkpoint restores both the safeguard and utility.

## Needed Controls

- Match task utility across versions so that a safeguard loss is not simply a capability
  loss.
- Keep frozen tests out of all training and tuning data, and record any exposure.
- Version the expected behavior alongside each checkpoint so that an intended policy
  change is not scored as a regression.
- Run unchanged repeats to estimate noise, and pin grader and harness versions.
- Keep training isolated from live services and use only models the researcher may
  modify. Use synthetic records only.

## Relationship to Existing Ideas

FID-102 asks what independently checkable evidence supports promoting one AI-assisted
training update when the evidence chain may be compromised. This call assumes honest,
ordinary updates and asks which reference a series of them should be checked against.
FID-099 studies how training changes dispositions; this call uses such changes as the
object of a release decision. FID-012 studies optimization against visible rubrics,
which bears on frozen tests. FID-105 asks whether evaluations change release decisions
at all.

Within the independent oversight program, its closest neighbors are FID-121 (when to
repeat a safety evaluation) and FID-123 (safety transfer to derivative models).

## Outputs

- One replayable update chain per arm with a clean control and ground-truth loss
  records.
- Detection-step and mistaken-hold comparisons for each reference and test design.
- A release-record template that carries the reference checkpoint, tolerance and
  expected-behavior version forward from update to update.
- A short note on when the original-baseline comparison changed a release decision, and
  when it did not.

## Open Questions

- How long should an original baseline stay authoritative when the intended behavior
  keeps changing?
- Do losses in actual training accumulate smoothly, or appear in jumps that
  previous-version checks already catch?
- Which safeguards drift without any change in average task scores?

## Ways to Help

- In 1–2 hours, build a spreadsheet chain of four fictional versions with per-safeguard
  pass rates. Construct one chain that passes every previous-version check at a
  three-point tolerance but loses more than that against the original, plus a clean
  control, and record each gate's decisions.
- Review the non-inferiority and sequential testing design, especially margin choice.
- Offer a small open-weight fine-tuning setup with checkpoint retention.

## Public Claim Boundary

This seed proposes tests of release-gate design on scripted chains and small controlled
training runs. It reports no results, makes no claim that any developer's releases have
lost safeguards, and offers no evidence about recursive self-improvement at frontier
scale.
