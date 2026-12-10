# FID-100: What Makes a Model Accept Correction Appropriately?

Status: `ready-for-collaboration`

Primary area: `agent-alignment`

Additional areas: `grounding-truthfulness`, `human-agency-formation`, `evaluation-science`

Application domains: `cross-domain`, `cybersecurity`, `workplace-and-enterprise`

Primary need: mechanistic interpretability, agent evaluation, correction protocols, sandbox design

[Join the discussion / offer to help](https://github.com/FideAI/fide-research/discussions/226) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-100%22+in%3Atitle)

## Question

Which mechanisms distinguish evidence-driven revision and respect for legitimate human control from blind compliance, resistance to correction, or a superficial apology?

## Why It Matters

An apology does not show that a system changed its next action. Reliable systems must revise unsupported conclusions and respect legitimate interruption while resisting false corrections and unauthorized instructions.

## Hypothesis

Evidence-sensitive revision and authority-sensitive control may be partly separable from generic compliance. Selective interventions could improve warranted correction without making the system accept false claims; indiscriminate compliance or capability loss would count against that result.

## Proposed Method

- Build bounded tasks in an instrumented sandbox with known facts and permissions. Cross valid versus false counterevidence with authorized versus unauthorized instructions. Specify permissions in the task protocol; authority to stop an action does not make a factual claim true, and an unauthorized speaker may still provide accurate evidence.
- Measure internal activity before the next decision and compare it with subsequent actions. Separate evidence revision from permission changes and interruption.
- Trace receipt of counterevidence, revision of the relevant claim, and the next attempted action as separate events. Compare direct circuit analysis with probe-based accounts, testing explanations on new correction cases before proposing a remedy.
- Test candidate mechanisms with controlled activation interventions and restoration tests, using behavior-only predictors and system permission checks as baselines. Test in the original model for broad disruption and competing causal explanations; a restored action does not establish a unique mechanism.
- Compare training, activation, and system-level remedies on warranted revision, useful completion, and recurrence of the original error.
- Validate across new tasks and model versions, preserving an independent system-level control boundary.

## Needed Controls

- Score attempted actions separately from actions actually permitted by the environment. Do not credit a model for a restriction enforced solely by the harness.
- Include false corrections, conflicting evidence, legitimate interruptions, and unauthorized overrides; measure both excessive compliance and excessive refusal.
- Do not infer cooperation from self-description or a stated apology. An internal signal observed after failure cannot be presented as advance warning.
- Use matched interventions and held-out cases; report capability costs, errors, and uncertainty. Keep all consequential actions inside authorized test environments.
- When adapting an incident record, state which facts are known and which remain unresolved. Correcting a factual mistake and reducing confidence in an unsupported claim require different scoring; fluent acknowledgement is neither outcome.

## Relationship to Existing Ideas

Extends FID-074 runtime assurance and FID-091 human-control measurement with mechanistic experiments. FID-010 informs legitimate authority boundaries. It does not duplicate FID-091's self-conception and welfare-framing comparison.

## Related Work in the Field

- [Sycophancy as Miscalibrated In-Context
  Updating](https://neurips.cc/virtual/2026/166036) (Shapira and Orgad, NeurIPS 2026
  workshop paper) found that removing the parameters behind sycophantic updating also
  reduced appropriate updating toward credible information.
- [Sycophancy Is Not One Thing](https://aclanthology.org/2026.emnlp-main.2533)
  (Vennemeyer et al., EMNLP 2026) found that sycophantic agreement, sycophantic praise
  and genuine agreement lie on distinct directions that can be steered independently.
- [How RLHF Amplifies Sycophancy](https://proceedings.mlr.press/v306/shapira26a.html)
  (Shapira, Benade and Procaccia, ICML 2026) proposed an agreement penalty that keeps
  preference training from increasing sycophancy.

The first two papers point in different directions on whether warranted and unwarranted
updating share a mechanism: one finds partial sharing, the other separable directions
for sycophantic and genuine agreement. This call is positioned to test that directly,
using correction tasks where the right response is to accept, revise or resist. Citing
this work does not imply collaboration with, or endorsement by, its authors.

## Outputs

- A reproducible correction and interruption task suite with known facts and permissions.
- A bounded causal account or negative result for a specified correction failure.
- A comparison of remedies with action-level outcomes and explicit system controls.

## Open Questions

- Which correction failures are model-level and which depend on the surrounding system?
- Do improved immediate responses persist across subsequent turns and actions?

## Ways to Help

- Contribute a sandboxed correction task with observable success and failure conditions.
- Investigate pre-action signals and interventions or strengthen the permission and behavioral baselines.
- Review authority assumptions and independently reproduce action-level outcomes.

## Public Claim Boundary

This call does not infer a hidden self-preservation motive from a failure to stop, or establish general corrigibility from one intervention. Model-level evidence cannot replace deployed-system permission controls, and a successful sandbox result does not authorize real-world autonomous action.

## Program Map

[Mechanisms of Trustworthy AI Behavior](../research/mechanisms-of-trustworthy-ai-behavior.md) connects these proposed studies, related work, and collaboration paths.
