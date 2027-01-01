# Human Judgment and Delegated Authority

When an AI assistant makes a mistake, who can stop it, who can put it back
to work, and what would justify either decision?

Imagine a museum preparing a new exhibition. Its catalog assistant confuses
two artists with the same surname. An editor fixes the index and asks the
team to hold an announcement already in the queue. A colleague takes over.
The software reports that the last release passed its checks.

Three people need different evidence. **The editor** must decide whether to
let the assistant publish the next entry. **The dispatcher** must know whether
the notice may still go out. **The release reviewer** must decide whether the
earlier tests still support today's decision.

These are proposed studies. The worked examples use invented records and
stipulated rules. They make no claim about a real institution, person or system.

## Try one decision

| Start with | First 15 minutes | A useful contribution |
|---|---|---|
| [FID-121 · Check a passing report](agenda-starter-projects.md#when-does-evidence-expire) | Compare four records that all say “passed.” | Identify a missing observation that changes the decision. |
| [FID-126 · Predict renewed delegation](agenda-starter-projects.md#fid-126) | Explain why two editors who expect the same error rate might act differently. | Construct a case where a willingness question wins because it measures risk better. |
| [FID-069 · Stop a queued notice](agenda-starter-projects.md#did-withdrawal-reach-the-first-dispatch) | Compare withdrawal before the first send with withdrawal before a retry. | Show when a worker can prove permission but cannot prove delivery. |

Use the linked tables on paper, or run these commands from the repository
root with Python 3.10 or later. The examples run offline using the standard
library. They send no messages and collect no responses.

```sh
python3 -B research/examples/notice_review.py
python3 -B research/examples/measurement_example.py
```

[Notice rules](examples/notice_review.py) · [Measurement calculation](examples/measurement_example.py)

## What could fool us?

### Permission, dispatch and receipt

At 09:03, the museum withdraws permission for list A. Both A and B have
a send scheduled at 09:04. A blanket stop prevents the prohibited send
but also blocks the approved one. A scoped check lets B proceed. Can you
tell whether B actually received the notice? That requires another record.

A worker who checks permission at every attempt can still send twice on
retry. Suppressing duplicates alone cannot stop the first send after
withdrawal. The [dispatch exercise](agenda-starter-projects.md#did-withdrawal-reach-the-first-dispatch)
asks which observations distinguish these failures.

### A passing report and a changed release

A successful rerun can test current behavior while leaving an earlier
incident unresolved. If only the report typeface changed, the underlying
evidence still applies. If the part that enforces the pause changed, retest
that part. If the rule changed, check the expected answer first.
[Try the four records](agenda-starter-projects.md#when-does-evidence-expire)
before reading the key. A passing trace supports a narrow claim about that
trace. It cannot establish safety across the whole release.

### Can a trust question win when only risk drives the decision?

Suppose an editor perceives either low or high risk, each equally likely.
Under low risk the chances of delegating, reserving review and taking over
are 80%, 15% and 5%. Under high risk they are 20%, 35% and 45%. A first
question identifies the perceived risk category correctly 75% of the time.
Only perceived risk drives choices in this first example.

| Second answer | Three-choice log loss | Binary Brier score |
|---|---:|---:|
| Copy of the first | 0.991266 | 0.227500 |
| Copy half the time, otherwise independent at 75% accuracy | 0.979424 | 0.222308 |
| Independent risk estimate at 75% accuracy | 0.959401 | 0.214000 |
| Willingness rating that reads risk at 90% accuracy | 0.901106 | 0.188929 |
| Willingness rating that reads risk at 75% accuracy | 0.959401 | 0.214000 |

Lower is better within each column. Log loss scores the probability assigned
to the actual choice using negative natural logs. The binary score measures
squared prediction error for delegating versus either kind of oversight.
The program averages over all answer pairs with the stated probabilities.

For a hand check, a single low-risk answer makes low perceived risk 75%
likely. The best delegation forecast is 0.75 × 0.80 + 0.25 × 0.20 = 0.65.
An exact copy adds no information. The expected binary error is
0.65 × 0.35 = 0.2275. The same calculation holds for a high-risk answer
with the complementary forecast.

The willingness rating can win by reading the same belief more accurately.
The two equally accurate independent readings tie by construction.

### Can a trust question lose when a second influence really matters?

Now give half the editors an extra reason for caution, independent of
perceived risk. A cautious editor redirects some otherwise delegated work to
review. Compare a second risk estimate with a rating that detects caution.
Each detects its own target correctly 75% of the time.

| Share redirected by a cautious editor | Second risk estimate, log loss | Caution rating, log loss |
|---|---:|---:|
| Half | 1.019067 | 1.033217 |
| All | 0.985307 | 0.957561 |

The best second question changes with the strength of the effect. A loss
for the caution rating does not rule out caution. A win cannot tell us
whether it reflects trust, workload or accountability. These calculations
assume known probabilities. A future study must estimate them and test
predictions on new people and tasks.

## Eight connected research calls

| Decision | Call | What would challenge the proposed approach? |
|---|---|---|
| Renew authority | [FID-126 · Trust and a second risk estimate](../ideas/FID-126-trust-and-renewed-delegation.md) | An equally precise forecast predicts delegation just as well. |
| Withdraw permission | [FID-069 · Verifiable delegation](../ideas/FID-069-verifiable-delegation-revocation-multi-agent-networks.md) | Existing controls already block expired authority while preserving valid work. |
| Intervene in time | [FID-074 · Runtime assurance](../ideas/FID-074-agent-alignment-runtime-assurance.md) | An ordinary alert gives the operator enough information and time to act. |
| Hand off responsibility | [FID-080 · Enterprise accountability](../ideas/FID-080-enterprise-agent-accountability.md) | A simple assignment record closes the same gaps at lower cost. |
| Verify independently | [FID-103 · Shared blind spots](../ideas/FID-103-shared-blind-spots-in-ai-assisted-review.md) | Another reviewer repeats the same mistaken premise. |
| Close a correction | [FID-114 · Correcting a claim](../ideas/FID-114-correcting-a-claim-everywhere-it-traveled.md) | Correcting the source alone prevents the same downstream mistakes. |
| Reuse earlier evidence | [FID-121 · Retesting](../ideas/FID-121-when-must-safety-evaluations-repeat.md) | A short checklist reaches the same retest decision as a full review. |
| Detect gradual loss | [FID-122 · Cumulative changes](../ideas/FID-122-cumulative-safeguard-loss-across-updates.md) | Comparing adjacent releases catches every meaningful loss in the sequence. |

## Offer a counterexample

Choose one call. Describe a fictional decision, the evidence available at the
time, the cheapest reasonable rule and one change that defeats it. Include the
case where the rule still works. A tie or a cheaper solution is useful.

Follow the [contributor guide](../CONTRIBUTING.md) to check for overlapping
work and agree on a small output, review route and credit. Start with a
[research discussion](https://github.com/FideAI/fide-research/discussions/categories/research-calls)
or [propose a specific contribution](https://github.com/FideAI/fide-research/issues/new?template=claim-research-idea.yml).
Use invented material only. Keep personal details and institutional records
out of GitHub. Human studies require separate review and consent.
