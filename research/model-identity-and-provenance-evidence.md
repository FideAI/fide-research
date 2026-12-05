# Model Identity and Provenance Evidence

Open calls for collaboration · Updated December 4, 2026

Evaluation results, incident reports, vendor contracts, and public claims each name
a model. Few records show independently that the named model produced the outputs.
We invite collaborators to study what evidence about model identity suffices for
which decision, what resemblance between models establishes, how far attribution
results transfer, and where using attribution on people becomes illegitimate.

These are proposed studies seeking contributors. They do not announce completed
experiments, findings about any provider or model, or committed collaborations.

## Why model identity is an evidence question

A claim that a model is safe, capable, or compliant is a claim about a particular
system. If no one can check which system produced the outputs behind the claim, the
evidence has a missing link. The link is weak in practice. Model names usually come
from the request, the provider's metadata, or the operator's account. Providers
update models behind stable names, route requests between versions, and change
serving settings. Distillation and shared synthetic data make models resemble one
another, and studies find growing homogeneity across developers' outputs.

Telling models apart from text is possible to a degree. Prior work separates
developers' models with high accuracy, and audits of API endpoints have found
outputs that differ from the reference model. A public 2026 competition asks
thousands of teams to attribute short passages to one of 18 current models.
Classification accuracy, however, is not the question a decision-maker faces. The
program asks what evidence supports a decision, at what identity level, with what
error rates, and for whom.

## Four questions to work on

| Call | Question | A concrete contribution |
|---|---|---|
| [FID-108: Which Model Served This Answer?](../ideas/FID-108-which-model-served-this-answer.md) | What evidence confirms or rejects a claim about which model produced a set of outputs, at what identity level, and with how many samples? | Generate passages from sibling versions and different families with full receipts, and test whether siblings separate as well as families. |
| [FID-109: Does Stylistic Similarity Establish Model Lineage?](../ideas/FID-109-stylistic-similarity-and-model-lineage.md) | What separates distillation from shared data, shared synthetic data, or convergent training? | Fine-tune a small open model on another model's outputs and on matched human text, then test what an attribution classifier concludes. |
| [FID-110: What Survives From an Attribution Leaderboard?](../ideas/FID-110-what-survives-from-an-attribution-leaderboard.md) | How much of a competition's winning performance transfers to an auditor's conditions? | Score a released solution with each passage processed independently after the competition closes. |
| [FID-111: When Is It Legitimate to Attribute a Text to a Model?](../ideas/FID-111-legitimate-attribution-of-text-to-models.md) | Which uses of attribution are legitimate, with what disclosure and recourse, and who bears false attribution? | Test one public detector on consented liturgical or other formulaic human writing. |

Each brief states its hypothesis, controls, possible outputs, open questions, and
claim boundary. The calls can proceed independently. Each has a
[starter project](agenda-starter-projects.md#fid-108) with a first artifact that
takes one to two hours, and a GitHub Discussion for questions and offers to help.

## What "which model" means

A claim about identity can be made at several levels. Each level supports
different decisions and calls for different evidence. The program asks every study
to state the level its decision needs before testing.

| Level | Example claim | A decision that may need it | Evidence that may reach it |
|---|---|---|---|
| Developer or family | "This came from one developer's models." | Characterizing a public text corpus | Behavioral attribution, if the family is in the reference set |
| Named model | "This route serves the model the vendor named." | Procurement and vendor accountability | Behavioral tests over many responses; provider metadata |
| Dated snapshot | "This evaluation ran on the snapshot of a given date." | Reproducing or comparing evaluations | Provider metadata and receipts; behavioral tests against siblings, possibly weak |
| Serving configuration | "Same weights, same precision, same system prompt." | Auditing an evaluation's conditions | Attestation or provider disclosure; behavioral tests for some changes |
| Exact weights | "These exact parameters produced this output." | Disputes over integrity or tampering | Cryptographic or hardware attestation |

The right-hand column states hypotheses for the calls to test, not findings.
Lineage, whether one model was trained on another's outputs, is a separate
question from any of these levels and is the subject of FID-109.

## A useful starting point

Two pieces of work help every call. The first is a provenance-receipt schema for
generated text, proposed in FID-108. Any attribution dataset is only as good as its
labels. The labels themselves depend on records showing which model produced each
passage, and public attribution datasets have needed label corrections. The second
is FID-110. Once the 2026 competition's winning solutions are released, a bounded
transfer study can test whether a well-publicized result supports verification
claims.

## Evidence standards

1. State the decision and the identity level before testing.
2. Label only passages with corroborated provenance, and report how many labels
   survive that rule.
3. Group every split by prompt, and hold out prompt families and styles.
4. Report calibrated error rates and samples to decision, not only accuracy. A
   per-passage accuracy does not establish how reliable a decision about a route
   will be, especially when substitution is rare.
5. Test models outside the candidate set. A closed-set result does not show that a
   method can recognize an unknown model.
6. Date every result. Models are updated and withdrawn; record what can no longer
   be queried, and treat a fingerprint as decaying evidence.
7. Keep behavioral evidence, provider metadata, and attestation distinct, and
   state the threat model each one addresses.
8. Make no claim that a named commercial model was substituted or derived from
   another without a separate, reviewed publication that supports it.

## Audit systems and suppliers, not people

The same methods that hold a vendor accountable can be turned on people. A tool
that checks whether a route serves the model a contract names can also be used to
accuse a student, an employee, or a pastor of using AI. Detectors of AI-generated
text already have documented false positives that fall disproportionately on some
writers. The program studies attribution for auditing AI systems and their
suppliers. FID-111 examines the boundary directly: which uses are legitimate, what
disclosure and recourse they require, and how Christian teaching on truthful
witness bears on accusation. Studies under this program should not build or
validate tools for attributing an identifiable person's writing.

## Relationship to the existing agenda

The program extends Fide's evaluation-science work on evidence sufficiency. FID-077
asks what evidence reconstructs an incident, FID-102 what evidence supports a
model-update decision, FID-105 when evaluations change deployment decisions, and
FID-106 whether reviewers can reproduce a safety claim. Each of these needs to know
which model the evidence describes. FID-069 asks which principal is acting in a
delegation chain, and FID-034 what institutions can ask of vendors. FID-103's
question about shared blind spots connects to the homogeneity arm of FID-109.
FID-036, FID-015, and FID-084 frame the honesty and dignity questions in FID-111.

The program uses existing research areas and application domains. Model
attribution is a method spanning them, not a new application domain.

## Research informing the calls

The [source review](reviews/model-identity-and-provenance-2026.md) annotates the
prior work for each call, with its implications, limits, and the gap each call
addresses. [`sources.yaml`](sources.yaml) holds the structured records under the
`model-provenance` tag. They cover:

- API auditing and substitution: Model Equality Testing, rank-based uniformity
  tests, LLMmap, TRAP, and work on auditing model substitution that argues for
  hardware attestation.
- Lineage and similarity: studies of output idiosyncrasies, independence tests,
  model provenance testing, distillation detection and quantification, and
  homogeneity across models.
- Transfer: generator-attribution and detection benchmarks, including M4,
  M4GT-Bench, RAID, and MAGE, and a survey of authorship attribution for LLM text.
- Harms and alternatives: evidence on detector bias against non-native English
  writers, tests of detection tools in education, and watermarking.

Source inclusion is not endorsement or independent replication.

## Work with us

Choose a call and open a [Claim or help with an idea issue](https://github.com/FideAI/fide-research/issues/new?template=claim-research-idea.yml).
Include the FID identifier, the contribution you can make, relevant expertise, and
any model access, data, or compute you can offer. A methodological objection or a
small replication is welcome; a complete protocol is not required.

For institutional or sensitive collaboration context, use
[Fide's participation page](https://fideai.org/participate/) rather than posting
private information in a public issue. See the [contribution guide](../CONTRIBUTING.md)
for other paths.

## Public claim boundary

This program proposes research on evidence about model identity. It makes no claim
that any provider has substituted a model, that any model was derived from
another, or that any attribution tool is reliable. It does not support attributing
individual people's writing to AI.
