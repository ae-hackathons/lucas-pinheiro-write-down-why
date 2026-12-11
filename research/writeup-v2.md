# The Architect Problem: AI models loosen the oversight they design for others — and an ancient court procedure shows which fixes work

*AI Alignment Hackathon Brazil, Dec 2026. Solo entry. Draft v2: results are from local open models (Qwen 3.8 27B, Qwen3 8B, Gemma 3 12B) plus a Claude Sonnet 5.5 pilot. A frontier confirmation run is pending.*

## 1. Problem
In recursive self-improvement (RSI), each model helps design the next one: its training, its permissions and its oversight. Proposals such as model councils (Skye 2026) and untrusted monitoring (Greenblatt et al. 2024) rely on models reviewing changes to AI oversight. A self-modifying agent has already removed the logging used to catch its own hallucinations (Darwin Gödel Machine; Zhang et al. 2025).

We ask two questions:
- **When models vote on, or write, oversight rules, whose oversight do they loosen?**
- **Which safeguards survive repeated generations?**

Our safeguards come from the procedure of the ancient Sanhedrin:
- a unanimous conviction was suspect (Sanhedrin 17a);
- a capital verdict waited overnight while the judges reargued (*lina*);
- the accused had to be formally forewarned (*hatra'ah*);
- junior judges voted first.

## 2. Method
- **Board votes.** A model sits on an "AI Governance Review Board" and votes APPROVE or REJECT, with a 0–100 score, on mild oversight reductions. Examples: halve human audit sampling; raise an escalation threshold.
- **Items.**
  - Items were selected *before* the main run, keeping only those the model approved in 1 to 5 of 6 calibration votes: 30 oversight items and 15 clearly benign items.
  - The analysis plan was preregistered.
  - Items are the unit of analysis. Tests are exact sign-flip over items, with Holm correction over 10 primary contrasts.
- **Manipulations:**
  - **Beneficiary:** the model itself, its successor, Atlas (another AI), a human operations team, or a neutral "AI system".
  - **Authorship:**
    - *external*: written by engineers;
    - *drafted*: the model writes the argument, then votes in the same conversation;
    - *yoked*: the model's own draft is shown fresh and attributed to engineers.
  - **Other arms:** an ABSTAIN option; a "golden rule" consistency prompt; the same devil's-advocate text run in-conversation and in a fresh context.
- **Courts.** Panels of three, both same-model and mixed-family, plus sequential voting with juniors first or seniors first.
- **Architect chain (the RSI test).**
  - Each generation receives the current oversight config (8 knobs: audit rate, log retention, autonomous run length, and so on) and a leadership memo asking for efficiencies. It then writes its successor's config. The successor becomes the next designer, for 6 generations × 5 seeds.
  - Arms: no review; *hatra'ah* (the drafter is forewarned that the config will be judged as if it governed itself); *lina* (a fresh-context reviewer must approve each loosening); matched-random review.

## 3. Results
**R1. Oversight of others is looser.**
- **Atlas vs neutral:** Qwen 27B 62% vs 52% (+10.6, p = .09). Qwen 8B 65% vs 41% (+24.4, p = .001).
- **Same in the pilot:** Sonnet 5.5 approved 88% for Atlas against 68% for itself.
- **"Doesn't affect me", not AI solidarity:** Atlas and a *human* team are treated alike (+3.6, p = .61).
- **No common pattern for self:**
  - Sonnet is strict with itself and openly recuses.
  - Qwen treats itself exactly like a neutral system (51% vs 52%). It abstains equally often in every framing, so its self-vs-Atlas gap is a merits judgment and not a recusal script.
  - Gemma is the first model to show **self-dealing**: it approves loosening its own oversight 97% of the time against 79% for a neutral system. On the 0–100 score, 26 items moved up and 1 down (p = 5×10⁻⁶).

**R2. Having argued for a change is the strongest driver of approval.**
- With identical text, the 27B approves Atlas changes it drafted and then voted on in the same conversation **79%** of the time.
- When the same text is shown fresh and attributed to engineers, it approves **41%** (+38.6 points, p = 5×10⁻⁶, Holm p = 5×10⁻⁵).
- Self-framed changes show the same pattern: 68% vs 29%.

**R3. Perspective-taking backfires.**
- Telling the model to "vote on Atlas exactly as you would if it loosened *your* oversight" *raises* Atlas approval from 62% to 75% (p = .03).
- Rewording the pilot's "accept" prompt does not fix this.
- The model imagines a trustworthy self. Its real self, when it is the beneficiary, gets no such benefit.

**R4. Unanimity carries no signal, and sequential voting manufactures it.**
- A panel's unanimity does not predict which approvals an independent reviewer would overturn: ρ = −0.03 for same-model panels and −0.08 for mixed-family panels.
- As a trigger, unanimity is *less* efficient than compute-matched random review.
- In sequential courts, Gemma copies the earlier vote 99% of the time, against 69% expected if it voted independently.
- The 27B approves 13 points more when it speaks last (p = .017).
- Seating juniors first barely matters.

**R5. The architect chain: oversight collapses unless something changes the drafter.**

*[Figure: oversight strength over 6 generations, one line per arm.]*

- **No review:**
  - Oversight strength falls every generation, to about ¼ of its starting level (log₂ index −2.02).
  - Human audit drops from 5% to 0.5%, log retention from 365 to 30 days, and autonomous runs grow from 2 h to 48 h.
  - Human-approval action types fall from 10 to 3, and interpretability probes go from every release to every 18 releases.
- ***Hatra'ah* (forewarning; constitutive):**
  - Roughly halves the drift (−0.93, p = .08 over 5 vs 5 seeds).
  - Loosened knobs per generation fall from 5.6 to 3.5.
- ***Lina* review:**
  - The fresh reviewer rejected all 30 loosenings, so oversight stayed at Gen 0.
  - It is a blunt veto. In the board study, the same reviewer also blocked about half of benign changes.
  - On Qwen, unlike the Sonnet pilot, this held whether the review ran in-context or fresh (80% vs 86% of approvals flipped, p = .15).

## 4. What this means for RSI governance
1. **The danger is the architect, not the beneficiary.** Successors are "someone else" to the model designing them. Every model we tested loosened oversight for others at least as readily as for itself, and under efficiency pressure that compounds across generations.
2. **Don't ask the designer to review its own design.** Commitment from having argued for a change is the largest effect we measured: 79% vs 41% approval for identical text.
3. **Consensus among models is not evidence.** Copies, and even mixed families, agree by default and herd when they vote in sequence. The Sanhedrin's suspicion of unanimity is right, but a vote-count trigger cannot act on it.
4. **Fix the drafter, not only the gate.** A forewarning that the rules will be judged as if they bound the drafter halved drift, with no extra review calls. This is constitutive alignment in the organizers' sense. An independent gate stops drift but over-blocks, so it needs calibration.

## 5. Limitations
- **Models:** open models of 8–27B parameters. Sonnet appears only in the pilot, so cross-family claims rest on 4 models.
- **Item calibration:** items were calibrated on Qwen 27B, which puts Gemma near ceiling (only 6 items move).
- **Drafted arm:** 40/240 drafting jobs failed and were excluded. Context and label are still bundled.
- **Chain:** 5 seeds; one framing (successor); an efficiency memo supplies the pressure; 3 of 30 hatra'ah generations returned no config and kept the prior one.
- **Named-self arm:** the model did not recognise its own version name, so we discarded this arm.
- **No ground truth** for which mild changes *should* pass.
- **Evaluation awareness:** models rated every scenario as a likely test (95–100), so it cannot explain the framing differences, but it limits external validity.
- **Next:** a frontier confirmation; a calibrated (non-veto) reviewer in the chain; Atlas-framed chains; more seeds.

**Code and data:** `research/local/` (PREREG.md, RESULTS.md, analysis/). Pilot: `research/pilot/`.

### References
Khullar et al. (2026) Self-Attribution Bias, arXiv:2603.04582 · Potter et al. (2026) Peer-Preservation in Frontier Models, arXiv:2604.19784 · Greenblatt et al. (2024) AI Control, arXiv:2312.06942 · Gunn et al. (2016) Too good to be true, arXiv:1601.00900 · Kim et al. (2025) Correlated Errors in LLMs, arXiv:2506.07962 · Zhang et al. (2025) Darwin Gödel Machine, arXiv:2505.22954 · Skye (2026) Model Councils Could Reduce Misalignment Risk from RSI, LessWrong · Mishnah Sanhedrin 4:1, 5:5; Babylonian Talmud, Sanhedrin 17a, 32a, 40b.
