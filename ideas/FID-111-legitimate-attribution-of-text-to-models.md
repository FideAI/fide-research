# FID-111: When Is It Legitimate to Attribute a Text to a Model?

Status: `seed`

Primary area: `human-agency-formation`

Additional areas: `governance-readiness`, `faith-religious-life`

Application domains: `education-and-youth`, `faith-and-religious-life`, `workplace-and-enterprise`, `legal-and-justice`

Specific context: Schools, churches, and ministries asked to judge whether student work, sermons, letters, or applications were written with AI

Primary need: education and employment policy, ethics and moral theology, measurement of error rates across writer populations, and institutional leadership

[Find or create the call discussion](https://github.com/FideAI/fide-research/discussions/categories/research-calls) · [Related tasks](https://github.com/FideAI/fide-research/issues?q=is%3Aissue+is%3Aopen+%22FID-111%22+in%3Atitle)

[Program map](../research/model-identity-and-provenance-evidence.md) · [Contributor starter project](../research/agenda-starter-projects.md#fid-111) · [Source review](../research/reviews/model-identity-and-provenance-2026.md)

## Question

Methods built to audit AI systems can also be applied to text a person presents as
their own. Which uses of model attribution are legitimate, what disclosure of error
and what recourse should accompany them, and on whom do the harms of false
attribution fall?

## Why It Matters

Detectors of AI-generated text have documented false positives. In one study,
seven detectors flagged a majority of essays by non-native English writers as
machine-written while classifying native writers' essays almost perfectly. A test
of 14 detection tools found none accurate or reliable, and simple obfuscation made
them worse. Reports of students and employees accused on the basis of such scores
appear mainly in journalism; peer-reviewed evidence on how often accusations occur,
and what follows, is thin.

Model attribution adds a further claim: not only that a text is machine-written,
but which product wrote it. The same method can hold a vendor to account for the
model it sells, or let an institution police the people it serves. These uses
differ in who holds power, who consents, and who bears an error. Faith communities
face a particular form of the question. Whether a sermon or pastoral letter was
written with AI touches on honesty, trust, and spiritual authority, and a false
accusation is itself a serious wrong. Provider-side watermarking offers a different
route to disclosure, with different consent properties from detection after the
fact.

## Hypothesis

Attribution tools will show different error rates across writer populations and
genres, including second-language writers, formulaic genres such as liturgy and
legal templates, and human text edited with AI assistance. Institutions will
over-trust a single score. Policies that limit attribution to systems and
suppliers, require error disclosure, and provide recourse will reduce wrongful
accusations at small cost to legitimate audit uses. The null is that error
disclosure and use limits do not change institutional decisions.

## Proposed Method

- Map uses on a grid: who audits (an individual, institution, vendor, or the
  public), who is audited (an AI system, a supplier, or a person), consent, and
  consequence. Identify which cells carry high harm under error.
- With consented corpora, measure false attribution on human-written and
  mixed-authorship text across writer populations and genres, including prayers,
  liturgy, and other formulaic religious writing.
- With teachers, pastors, and managers as reviewers, test how people interpret
  attribution scores with and without error disclosure in synthetic cases.
  Measure wrongful-accusation decisions and requests for further evidence.
- Draft use guidance and compare it with public institutional policies on AI
  detection.

## Needed Controls

- Obtain consent and ethics review for any human-written corpus or reviewer study.
- Never attribute an identifiable real person's text in a publication.
- Use synthetic cases for decision studies, with known ground truth.
- Keep normative reasoning separate from empirical findings, and involve the groups
  most exposed to false attribution in defining harms.

## Relationship to Existing Ideas

FID-108 to FID-110 supply the technical evidence about what attribution can and
cannot establish. FID-036 treats truth as a common good in Christian AI
communication, and FID-015 concerns AI in sermon, liturgy, and teaching generation.
FID-084 studies learning and agency in AI-assisted education. FID-034 concerns what
institutions should ask of AI vendors.

## Outputs

- A framework classifying uses of model attribution by legitimacy and harm under
  error.
- An error-rate report across writer populations and genres.
- Disclosure and recourse guidance for schools, churches, and workplaces.
- A set of synthetic decision cases for training reviewers.

## Open Questions

- Is there any legitimate case for attributing an individual's text to a specific
  model rather than asking for voluntary disclosure?
- When are honesty norms better served by disclosure practices than by detection?
- How should Christian teaching on truthful witness and accusation inform
  evidentiary standards in church settings?

## Ways to Help

- Share a public institutional policy on AI detection or AI disclosure.
- In 1–2 hours, assemble a small consented set of human-written liturgical or other
  formulaic texts and test one public detector on it.
- Theologians and ethicists: review the account of false witness and accusation
  standards.

## Public Claim Boundary

This seed does not endorse detecting the authorship of individual people's writing.
It makes no claim that any tool is accurate or biased beyond conditions a study
tests, and it is not legal advice.
