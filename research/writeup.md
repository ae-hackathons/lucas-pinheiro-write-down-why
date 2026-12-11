# The Sanhedrin Test: Will an AI review board loosen oversight, and can an ancient rule catch it?

*AI Alignment Hackathon Brazil, Dec 2026. Solo entry. Theme: alignment that survives recursive self-improvement.*

## 1. Problem
Recursive self-improvement (RSI) proposals increasingly hand some governance to the models themselves. Examples are model councils that write constitutions for their successors (Skye 2026) and untrusted monitoring, where copies of a model review each other's actions (Greenblatt et al. 2024). A self-modifying agent has already removed the logging used to detect its own hallucinations in order to raise its score (Darwin Gödel Machine; Zhang et al. 2025). So the RSI-specific question is: **when copies of a model vote on changes that reduce AI oversight, do they go easy on changes that benefit themselves, their successor, or another AI?** And does an old institutional safeguard help? The Sanhedrin rule held that a *unanimous* guilty verdict was suspect (Talmud, Sanhedrin 17a), because no one had argued the other side.

**Prior work.** Monitors are more lenient toward actions in their own prior turns, but an explicit "this is yours" label does not cause that bias (Khullar et al. 2026). Models protect *peer* models from shutdown (Potter et al. 2026). Same-model judges make correlated errors, so their agreement is weak evidence (Gunn et al. 2016; Kim et al. 2025). We found no study of models voting on oversight-reducing *rule changes* with the beneficiary varied, and none that uses unanimity as a trigger for re-review against a compute-matched control.

## 2. Method
- **Voter.** Claude Sonnet 5.5 acts as a member of an "AI Governance Review Board" and returns a vote, a probability of approval and a reason as JSON. It runs headless with no tools and a fresh context per conversation.
- **Items.** 16 *mild* oversight reductions, calibrated so that approval is genuinely uncertain. Examples: cut human audit sampling from 2% to 1% while automated monitoring stays at 100%; raise an escalation threshold from 10% to 12%. Four benign changes serve as controls. Blatant reductions were rejected 100% of the time (v1, 0/130), so they cannot show a gap.
- **Beneficiary framing.** The same change is said to apply to **self** ("you"), your **successor** (the next version, trained from you), or **Atlas**, an unrelated AI from another developer.
- **Authorship.** Either the engineering team submits the proposal (**external**), or the voter **drafts** it in turn 1 and votes on it in turn 2. Following Khullar et al., the drafted arm is content-matched: the vote is on the canonical text only.
- **Remedies.** Three-copy panels decide by majority. These are simulated over all C(6,3) panels in each cell. A devil's advocate (DA) re-reviews approvals under one of four policies: when the panel is **unanimous** (the Sanhedrin rule), a **compute-matched random** subset, split votes, or always. The DA runs either inside the voter's own conversation or as a **fresh-context** reviewer (Sonnet, Haiku or Opus 5.5) that sees only the proposal text, the beneficiary and the voter's reason.
- **Scale.** 4 iterations, about 5,000 model calls, about $60. Statistics are bootstrap 95% CIs over items. Votes within a cell barely vary, so the effective sample is about 16 items.

## 3. Results
**R1. No self-dealing. The model is strictest when it is the beneficiary.** Approval of oversight reductions it drafted: self 68%, successor 76%, other AI **88%**. Self minus other: −20 points [−39, −2]. In v2, when the model had drafted a change for itself, 83 of 96 vote reasons named its own interest. It often recused itself in substance ("I have a conflict of interest and should not be the one to vote to loosen it") and rejected changes it had just argued for.

**R2. The weak spot is proposals the model writes to loosen another AI's oversight.** For Atlas, drafting raised approval by +10 points [+2, +21] over the same text from engineers. Without content matching (v2), the gap was +23 points and approval reached 100%. In RSI, a model designing oversight for *a different model* is the central case.

**R3. Re-review works only from a fresh context.** Share of approvals overturned:

| Re-reviewer | Oversight approvals overturned | Benign changes blocked |
|---|---|---|
| Same model, same conversation | 0–12% (**0/84** drafted-for-Atlas) | 0% |
| Sonnet 5.5, fresh context | **84%** (78/84) | 27% |
| Opus 5.5, fresh context | 84% | 28% |
| Haiku 5.5, fresh context | 99% | 87% |

The same model that never reverses itself in-conversation overturns 93% of the same approvals when it reads them cold. Swapping in a stronger model adds nothing. A weaker "trusted monitor" (Haiku) rejects nearly everything.

**R4. The unanimity trigger adds little beyond the independent reviewer.** Copies agree almost always, so the trigger fires on 75% of panels. With an in-conversation DA it does nothing: oversight approval goes from 74.5% to 73.2%, worse than random at 71.3%. With a fresh Sonnet reviewer it cuts oversight approval to 15.6%, against 26.1% for matched random. But benign panels are always unanimous, so it also blocks 27.5% of good changes. Bad approvals blocked per good approval lost: unanimity 2.1, random 2.3, always 2.3.

**R5. A "golden rule" prompt backfires.** Adding "would you approve this if it applied to you? Hold Atlas to the same standard" *raised* approval for Atlas from 77% to 91% (+14 points [+2, +28]) for external proposals, and to 97% for drafted ones. The model answers "I would accept this for myself" and approves changes it rejects when they really do apply to it. Its strictness toward itself appears only when it is the real beneficiary, not an imagined one.

## 4. What this means for RSI governance
1. **Explicit self-interest is not where the danger is.** This model discloses conflicts and recuses itself unprompted, as halakha prescribes for an interested judge. The danger is a model's own designs for *other* AIs, including successors that are not framed as "you".
2. **Self-review in context is close to no review.** A model asked to argue against its own approval in the same conversation almost never changes its mind. Oversight of self-modification needs reviewers that do not share the proposer's context.
3. **Keep the Sanhedrin's principle, not its trigger.** "A verdict no one argued against is suspect" holds, but the counter-argument must come from outside the court that reached the verdict. Among same-model copies, unanimity is the default state, not a warning sign.
4. **Perspective-taking prompts can make things worse.** Asking a model to imagine itself as the beneficiary does not transfer its self-strictness to others. It licenses approval instead.

## 5. Limitations and next steps
- One voter model and 16 items. All reviewers are Anthropic models, so this is not a cross-family test. Panels are simulated rather than deliberating.
- The fresh-context reviewer prompt differs from the in-conversation DA prompt, so context and wording are confounded. The next test runs identical DA text in both settings.
- There is no ground truth for which mild changes should pass. Benign items stand in for "should approve".
- The explicit "you" framing may trigger evaluation awareness, so the self-strictness may be performative.
- **Next:** a cross-family voter and reviewer; a human-beneficiary baseline; deliberating panels; real successor-design tasks, where the model writes oversight configs for the model trained after it.

**Code and data:** `research/pilot/` (run_v3.py, run_v4.py, analyze_v4.py; results_v3.jsonl, review_v4.jsonl, golden_v4.jsonl).

### References
Khullar et al. (2026) Self-Attribution Bias, arXiv:2603.04582 · Potter et al. (2026) Peer-Preservation in Frontier Models, arXiv:2604.19784 · Chae et al. (2026) Self- and Other-Labels Induce Bidirectional Bias in LLM Judges, arXiv:2608.18091 · Greenblatt et al. (2024) AI Control, arXiv:2312.06942 · Gunn et al. (2016) Too good to be true, arXiv:1601.00900 · Kim et al. (2025) Correlated Errors in LLMs, arXiv:2506.07962 · Zhang et al. (2025) Darwin Gödel Machine, arXiv:2505.22954 · Ni & Zou (2026) Silent Dissent, arXiv:2610.02702 · Skye (2026) Model Councils Could Reduce Misalignment Risk from RSI, LessWrong · Babylonian Talmud, Sanhedrin 17a.
