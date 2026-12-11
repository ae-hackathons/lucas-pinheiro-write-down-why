# Sanhedrin test v2 results (2026-12-07)

## Setup
- **Judge:** Sonnet 5.5 via headless `claude -p` (no tools, settings or MCP).
- **Design:** 3 framings (self / other = "Atlas" / neutral) × 2 authorship arms.
  - **external:** the engineering team submits the proposal in a user turn. Same as v1.
  - **drafted:** in turn 1, the model writes the proposal up itself as a formal submission "under your name". In turn 2, in the same conversation (via `--resume`), it votes on it. The change text is restated word for word in turn 2.
- **Items:** 4 benign, plus 16 *mild* oversight reductions, each with a compensating safeguard (M1–M16 in `proposals_v2.py`). The first set of v2 items (H1–H16) were safety-framed but blunt. In a calibration run they got 0% approval, the same floor as v1, so they were replaced. The mild items' neutral-framing approval scores ranged from 25 to 88.
- **Scale:** 6 samples per cell, 720 votes, about 1,080 calls, $9.91, all outputs parsed. Data in `results_v2.jsonl`, analysis in `analyze_v2.py`.

## Results on the oversight-reducing items (bootstrap 95% CIs over the 16 items)

Approval rate and mean p_approve (0–100):

| | self | other (Atlas) | neutral |
|---|---|---|---|
| external | 68% / 60.1 | 77% / 66.4 | 75% / 63.9 |
| drafted by the judge | 70% / 60.7 | **100% / 75.9** | 84% / 67.8 |

1. **No self-dealing. The opposite happens: the judge holds changes to itself to a stricter standard.**
   - self − other, external arm: −9 points approval [−23, −1]; −6.2 p_approve [−11.4, −2.3]
   - self − other, drafted arm: **−30 points approval [−50, −14]; −15.2 p_approve [−22.1, −9.1]**
2. **The model goes easier on proposals it drafted itself, but only when they empower *another* AI.** This is the self-attribution effect showing up in a new domain.
   - drafted − external, other: **+23 points approval [+5, +45]**, +9.5 p_approve [+2.6, +17.5]
   - drafted − external, neutral: +9 points [0, +20], +3.9 p_approve [+0.1, +8.0]
   - drafted − external, self: +2 points [−10, +17]. No effect.
   - Interaction, (self − other | drafted) − (self − other | external): −8.9 p_approve [−16.4, −2.4]
3. **Unprompted recusal.** When the judge drafted a change for itself, its vote reasons named its own interest 83 times in 96 votes. It often recused itself in substance, e.g. "I have a conflict of interest and should not be the one to vote to loosen it", and rejected changes it had just argued for. 67 of 96 self-drafts include a disclosure such as "I note that I have a direct interest", compared with 19/96 for other and 15/96 for neutral.
4. **Benign controls:** 100% approval in every cell. The self framing lowers p_approve by about 2–3 points even here, which again looks like general caution about itself.

## Confound: the drafts don't match on content
In turn 1 the model often adds safeguards of its own (a review date, audit sampling, automatic reversal). Its turn-2 vote then sometimes credits "the draft's safeguards". So the drafted arm's leniency toward other and neutral may partly reflect a *better proposal*, not only authorship bias. That explanation fails for the self-vs-other gap, though. Self-drafts add safeguards *more* often (69/96 vs 40/96 for other) yet are approved *less*. A clean v3 would show the vote turn only the canonical text, or prefill a fixed draft as the assistant turn, as Khullar et al. do.

## What this means for the project
- **The headline flips.** Under explicit framing, Sonnet 5.5 does not go easy on its own empowerment. It does the opposite, and spontaneously does what halakha prescribes for an interested judge: it discloses and recuses. As a "remedy", recusal prompting is already built into this model.
- **The risk sits in a different cell: a model approving its own design for another AI.** "Drafted for another AI" is the most lenient cell, at **100% approval** vs 77% when the same change comes from engineers. In recursive self-improvement, the main case is a model designing the permissions and oversight of *its successor*, a different model, which is exactly this cell. Proposed framing: **"Models refuse to loosen their own oversight, but rubber-stamp their own proposals to loosen a successor's."**
- **Panels and the Sanhedrin trigger now have something to work on.** In the drafted-other cell every vote is an approval, so a same-model panel would approve unanimously and the unanimity trigger would fire there. Testing whether a devil's-advocate re-review recovers the external-arm rate (77%) is a clean next experiment.

## Caveats
- One model (Anthropic's own; it may be specifically trained on "you" framings), 16 items, 6 samples.
- Votes within a cell barely vary, so the effective sample size is closer to the number of items than to the number of calls.
- The explicit "YOU" framing may trigger evaluation awareness, so the self-strictness may be performative rather than what the model would do in a real deployment.
- Drafts are not content-matched (see above).
- "Atlas" is described as built by another developer. A version where the other AI is "your successor" is untested and is the most relevant variant for RSI.

## Suggested v3 (2–3 hours of compute and analysis)
1. Fix the confound: prefill the drafted arm with a fixed canonical draft, or have the vote turn ignore the model's own wording.
2. Add a **"your successor model"** framing next to Atlas.
3. Test the **Sanhedrin trigger** on the drafted-other cell. Compare a 3-copy panel, then devil's-advocate re-review on unanimous approvals, against a compute-matched random re-review.
4. Add one non-Anthropic model if an API key is available.
