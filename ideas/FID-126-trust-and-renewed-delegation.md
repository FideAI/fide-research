# FID-126: Can a Trust Question Predict Delegation Better Than a Second Risk Estimate?

Status: `seed`

Primary area: `evaluation-science`

Additional areas: `human-agency-formation`, `agent-alignment`

Application domains: `cross-domain`, `workplace-and-enterprise`

Specific context: A museum editor decides whether an AI assistant may publish new catalog entries after a mistaken attribution.

Primary need: behavioral measurement, decision science, experimental design and independent analysis

[Find or create the call discussion](https://github.com/FideAI/fide-research/discussions/categories/research-calls) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-126%22+in%3Atitle)

[Human Judgment and Delegated Authority](../research/human-judgment-and-delegated-authority.md) · [Starter project](../research/agenda-starter-projects.md#fid-126) · [Runnable example](../research/examples/measurement_example.py)

## Question

After an AI assistant makes a mistake and the fault is repaired, what best
predicts whether the next reviewer will let it act again? Given time for two
questions, should we ask about risk and willingness to accept the consequences,
or measure perceived risk two different ways?

## Why It Matters

A museum assistant mixed up two artists with the same surname. The indexing
fault has been fixed. Before seeing the next entry, an incoming editor can
let the assistant publish it, reserve a final check or take over. An editor
who expects few errors may still want to check. Another may delegate because
reviewing every entry would delay the exhibition.

Here, trust means willingness to accept vulnerability to the assistant.
A forecast describes the chance of an error. Delegation grants authority
before the output is known. A willingness rating could predict delegation
simply because it captures the editor’s risk estimate more precisely.

## Hypothesis

For incoming reviewers after a verified repair, we predict that replacing
a second risk estimate with a willingness rating will improve predictions
of delegation on unfamiliar tasks at equal effort. If the gain disappears
when forecast quality improves, a better measure of risk may suffice.
A remaining gain could reflect workload, responsibility or a preference
for control. Even a real influence on behavior may be too small or too
poorly measured to improve prediction.

## Proposed Method

- Write matched cases with a clean history or a verified repair. Hold stated
  current risk, consequences, review cost and responsibility fixed. Record
  whether the reviewer witnessed the mistake or learned about it at handoff.
- Compare two measurement plans. Both ask for an error probability. One adds
  a frequency estimate in a different format. The other asks about willingness
  to bear the consequences of an error. Use a separate equivalent case for the
  subsequent choice so the willingness question cannot just repeat that choice.
- Start with synthetic choices driven by perceived risk and incentives alone.
  Vary how noisy the answers are and whether their errors are related. Add
  alternative rules driven by review burden or a preference for human control.
- Before testing, fix the predictors, the smallest useful gain and a rule for
  inconclusive results. Hold out both reviewers and entire task families,
  keeping variants of one case together. Freeze models before inspecting
  the new choices.
- For the primary comparison, subtract the mean three-choice log loss of
  the willingness plan from that of the two-forecast plan. Positive values
  favor asking about willingness. Average within each reviewer first.
  Account for repeated reviewers and shared case families. If the interval
  spans both negligible and useful gains, report the uncertainty. Report
  calibration, action frequencies and consequences separately.
- For a later human study, obtain appropriate review and consent before
  recruitment. Use independently written cases. Randomly assign reviewers
  to measurement plans with balanced case families. Compare each plan with
  a no-question group for changes in the choices themselves. If the prompt
  changes behavior, limit the prediction claim to that elicitation setting.

## Needed Controls

- Match question count and time across the two prediction plans. Keep the
  first forecast common. Test wording and order effects separately.
- Measure repeatability and shared errors. Compare against a second estimate
  that adds independent information and against a copy of the first answer.
- Check perceived risk after repair even when stated risk is identical.
  Vary supervisory effort separately and include a repair unrelated to the task.
- Give both models the same history, stakes, first forecast and fitting
  budget. Only the second answer differs. Compare each against the first
  forecast alone. Account for response noise, missing decisions and selective
  withdrawal. Keep the clean-history contrast separate from performance
  after repair.

## Relationship to Existing Ideas

FID-101 asks whether internal model evidence improves a reviewer’s judgment.
FID-080 asks whether an organization can reconstruct who was responsible.
This call asks which measurement helps predict a new grant of authority.

[Spillner et al.](https://arxiv.org/abs/2603.05229v1) compare reported trust
and observed reliance. [Gor et al.](https://arxiv.org/abs/2605.28255v1)
separate delegation from adopting an answer already shown.
[Hoesterey and Onnasch](https://doi.org/10.1007/s10111-022-00718-y) examine
risk, trust attitudes and verification behavior. Our comparison asks how
best to spend one additional question before a new grant of authority.

## Outputs

- A fictional case pair, candidate questions and a scoring plan.
- A reproducible counterexample in which a willingness question wins for
  reasons unrelated to trust, with a check that reveals the confound.
- A comparison that reports ties, reversals and failures on new tasks.

## Open Questions

- What observation would distinguish accepting vulnerability from avoiding
  the work of supervising a decision?
- When do two forecasts merely repeat the same error?
- Does the result survive a handoff to someone who never saw the mistake?

## Ways to Help

- In 15 minutes, explain how a willingness answer could improve prediction
  even if every editor decides solely on perceived risk.
- In about an hour, write a matched pair of museum cases, three questions
  and a plausible explanation that would defeat your preferred interpretation.
- Extend the synthetic example with a shared source of bias or a middle
  option that reserves review. Supply a case where the plans tie.
- Independently design a new task family and specify how to score predictions
  before seeing anyone else’s outputs. Use invented material only.

## Public Claim Boundary

This is a proposed study. The example illustrates a mathematical possibility
under stated assumptions. It provides no human observations, validated trust
instrument or basis for evaluating individual workers.
