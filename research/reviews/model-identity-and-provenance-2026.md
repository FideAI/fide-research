# Model identity and provenance: selected research

Reviewed December 4, 2026. Targeted source review for FID-108 through FID-111, not
an exhaustive literature review or independent reproduction. Each entry was checked
against its arXiv, proceedings, or publisher record and its abstract; full methods
were not reviewed for every source, and no experiment was rerun. Preprints and
workshop papers retain the status of their original sources. Structured records are
in [`sources.yaml`](../sources.yaml) under the `model-provenance` tag.

## Which model is an API serving? (FID-108)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [Model Equality Testing: Which Model Is This API Serving?](https://arxiv.org/abs/2410.20247), Gao, Liang, and Guestrin, ICLR 2025 | Treats detection of a quantized, watermarked, or fine-tuned substitute as a two-sample test and reports that several commercial endpoints for an open model served distributions different from the reference weights. | The strongest baseline for FID-108's behavioral arm. It needs a reference model to sample from, which closed models do not offer an outside auditor. |
| [Are You Getting What You Pay For? Auditing Model Substitution in LLM APIs](https://arxiv.org/abs/2504.04715), Cai, Shi, Zhao, and Song, 2025 workshop paper | Tests detectors against quantization, randomized substitution, and benchmark evasion; finds software-only checks unreliable and argues for hardware attestation. | Sets the adversarial threat model. FID-108 should not claim behavioral tests defeat a determined substitute; its contribution is the decision standard and the passive, after-the-fact case. |
| [Auditing Black-Box LLM APIs with a Rank-Based Uniformity Test](https://arxiv.org/abs/2506.06975), Zhu et al., 2025 | A query-efficient test against a locally run reference, designed to resist rerouting when a provider detects testing. | A second active baseline. Also assumes an authentic local reference. |
| [LLMmap: Fingerprinting for Large Language Models](https://arxiv.org/abs/2407.15847), Pasquini, Kornaropoulos, and Ateniese, USENIX Security 2025 | Identifies the model behind an application from a few crafted queries, with an open-set variant. | Shows what active probing achieves. Many records that matter, such as completed evaluation runs, cannot be re-queried. |
| [TRAP: Targeted Random Adversarial Prompt Honeypot](https://aclanthology.org/2024.findings-acl.683), Gubri et al., Findings of ACL 2024 | Identifies a specific reference model from one interaction using optimized prompts. | Useful when the question is "is this exactly model X"; less so for distinguishing many candidates. |

**Gap for FID-108.** These methods detect differences. None sets out which identity
level a decision needs, what records make training labels trustworthy, or how
passive evidence from existing outputs compares with metadata and attestation for a
stated decision.

## Does similarity establish lineage? (FID-109)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [Idiosyncrasies in Large Language Models](https://arxiv.org/abs/2502.12150), Sun et al., ICML 2025 | Separates several developers' chat models with high accuracy; the signal survives rewriting, translation, and summarization. | Establishes that output fingerprints are partly semantic, not only surface style. Does not test sibling versions or known lineages. |
| [Independence Tests for Language Models](https://arxiv.org/abs/2502.12292), Zhu, Ahmed, Kuditipudi, and Liang, ICML 2025 | Exact tests, using weights, of whether two models share an initialization. | A weight-access comparator. Shared initialization is a different question from training on another model's outputs. |
| [Model Provenance Testing for Large Language Models](https://arxiv.org/abs/2502.00706), Nikolić, Baluta, and Saxena, NeurIPS 2025 | Black-box test of whether a model was fine-tuned from a given base, across hundreds of models. | Addresses fine-tuning lineage; distillation from outputs remains open. |
| [Knowledge Distillation Detection for Open-weights Models](https://arxiv.org/abs/2510.02302), Shi et al., NeurIPS 2025 | Detects distillation given the student's weights and access to the teacher. | Demonstrated on image models, not language models; a method to adapt rather than a result to cite for LLMs. |
| [Quantification of Large Language Model Distillation](https://arxiv.org/abs/2501.12619), Lee et al., 2025 preprint | Estimates distillation among public LLMs from identity-claim contradictions and response similarity. | An example of the similarity-based lineage inference FID-109 proposes to test against known lineages. Its conclusions should not be repeated as findings. |
| [Artificial Hivemind](https://arxiv.org/abs/2510.22954), Jiang et al., NeurIPS 2025 Datasets and Benchmarks | Finds different models give strikingly similar open-ended responses. | A rival explanation for resemblance: convergence without direct lineage. Does not establish causes. |
| [Great Models Think Alike and this Undermines AI Oversight](https://arxiv.org/abs/2502.04313), Goel et al., ICML 2025 | Reports that models' mistakes grow more similar with capability and that model judges favor similar models. | Motivates FID-109's optional arm. Measures similarity of mistakes, not of writing style. |

**Gap for FID-109.** No source found compares direct distillation, shared synthetic
data, and convergent training under known lineages, or reports false attribution
among independently trained models.

## Do attribution results transfer? (FID-110)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [M4](https://aclanthology.org/2024.eacl-long.83), Wang et al., EACL 2024 | Detectors generalize poorly to unseen domains and generators. | Predicts the direction of FID-110's shifts; mainly human-versus-machine detection. |
| [M4GT-Bench](https://aclanthology.org/2024.acl-long.218), Wang et al., ACL 2024 | Includes a task attributing text to its generator and reports sharp drops on unseen domains and generators. | The closest benchmark precedent for model attribution; generators predate current frontier models. |
| [RAID](https://aclanthology.org/2024.acl-long.674), Dugan et al., ACL 2024 | Detectors are fooled by adversarial attacks, decoding changes, and unseen generators. | Supplies shift categories such as decoding settings; evaluates detection rather than attribution. |
| [MAGE](https://aclanthology.org/2024.acl-long.3), Li et al., ACL 2024 | Detection is hardest for out-of-domain text and unfamiliar models. | Reported headline accuracy differs between paper versions; cite the version used. |
| [Authorship Attribution in the Era of LLMs](https://arxiv.org/abs/2408.08946), Huang, Chen, and Shu, SIGKDD Explorations | Surveys attribution of LLM-generated text and names generalization and explainability as open challenges. | A map of methods; reports no new experiments. |
| [Paraphrasing evades detectors of AI-generated text](https://arxiv.org/abs/2303.13408), Krishna et al., NeurIPS 2023 | Paraphrasing sharply reduces detector and watermark accuracy. | A shift FID-110 can add; tools tested predate current models. |

**Gap for FID-110.** Prior benchmarks report shifts for detectors; none measures how
a large competition's winning attribution solutions transfer, or separates gains that
depend on the test set's structure.

## Harms and alternatives (FID-111)

| Source | What it contributes | Implication and limit for the call |
|---|---|---|
| [GPT detectors are biased against non-native English writers](https://doi.org/10.1016/j.patter.2023.100779), Liang et al., Patterns 2023 | Seven detectors misclassified a majority of non-native writers' essays as machine-written while classifying native writers' essays almost perfectly. | The central evidence that error falls unevenly. Detectors and essays from 2023. |
| [Testing of detection tools for AI-generated text](https://doi.org/10.1007/s40979-023-00146-z), Weber-Wulff et al., International Journal for Educational Integrity 2023 | Found none of 14 tools accurate or reliable, with obfuscation worsening results. | Supports error disclosure requirements; tools change over time. |
| [A Watermark for Large Language Models](https://arxiv.org/abs/2301.10226), Kirchenbauer et al., ICML 2023 | Detectable watermark applied during sampling. | A provider-side alternative with different consent properties; paraphrasing can weaken it. |
| [Scalable watermarking for identifying large language model outputs](https://www.nature.com/articles/s41586-024-08025-4), Dathathri et al., Nature 2024 | A sampling watermark evaluated on live production traffic and deployed in a commercial model. | Shows watermarking at scale; it does not attribute unwatermarked text. |

**Gap for FID-111.** Reports of students and employees accused on the basis of
detector scores appear mainly in journalism. This review found no peer-reviewed
evidence on how often accusations occur or what follows, and none on formulaic
religious genres such as liturgy and prayer.

## The 2026 competition

Kaggle's [Name That LLM](https://www.kaggle.com/competitions/name-that-llm/overview)
competition (October 2026 to January 2027) asks participants to attribute passages
of 40 to 250 words to one of 18 named models, scored by balanced accuracy. The host
permitted solutions to use relationships among hidden test passages, and prize
winners must release their code under an open license. Competition data may not be
redistributed to non-participants. FID-110 depends on released solutions and a newly
generated evaluation set; it does not reuse competition data outside the
competition's terms.
