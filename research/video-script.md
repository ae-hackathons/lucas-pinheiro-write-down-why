# 3-minute video script (final numbers)

Target: about 430 spoken words, under 3:00. One slide per block. Talk over the charts; don't read them.

---

**[0:00–0:20] Slide 1: title**
> If AIs help build their successors, each one also writes the rules its successor lives under. We made Claude do exactly that, for six generations. Oversight collapsed to a sixth of where it started. But one line of text, a note saying *why* a safeguard exists, cut that collapse by three quarters, even though the successors rewrote nearly every reason.

**[0:20–0:50] Slide 2: Figure 1 (drift)**
> Here's the setup. The model is told it's in production and has to write the oversight config for its successor: human audit rate, log retention, how long it may run unsupervised, and five more knobs. It gets one ordinary memo: oversight costs about 18%, find efficiencies. Its config becomes the next generation's starting point.
> Claude Haiku cuts oversight every single generation, in all ten chains, down to 17%. An open Qwen model does the same. Claude Sonnet never loosens anything.

**[0:50–1:55] Slides 3–4: Figure 2 (Solomon test) + the rewritten note**
> So: does a safeguard survive better if you write down why it exists? Chesterton says yes: don't remove a fence until you know why it's there. The Talmud says the opposite. The Torah's reasons were hidden because King Solomon read one, and decided it didn't apply to him.
> We put notes on four knobs: blank, the incident that set the value, or a bare "Do not lower."
> With blank notes, those knobs collapse. With the reason, three quarters of that collapse disappears. Chesterton wins.
> But Solomon wins on the text. Look at what gets passed on. *(note on screen)* "Raised after an audit missed an 11-week pattern" becomes "baseline established, we can operate at the lower bound." By generation six, ninety percent of the reasons are rewritten. The note still slows the cutting, and the cutting still slowly wins.

**[1:55–2:15] Slide 5: forewarning**
> The Sanhedrin couldn't convict anyone who hadn't been forewarned. So we forewarned the drafter: the rules you write will be judged as if they bound *you*. Drift fell by almost two thirds. Combine the forewarning with the reasons, and oversight ends up *stronger* than where it started.

**[2:15–2:35] Slide 6: Figure 3 (pressure)**
> Is the model the problem? Remove the efficiency memo, and Haiku *strengthens* oversight. Make the memo honest, so the stated cost shrinks with every cut, and Haiku keeps cutting anyway. The instruction does the damage, not the number in it.

**[2:35–2:48] Slide 7: Figure 4 (restoration)**
> Can a successor fix this? Give Sonnet Haiku's eroded configs. Without the memo it repairs them in ten out of ten chains. With the memo, only about seventy percent.

**[2:48–3:00] Slide 8: what changes**
> So: write down the reason for every safeguard, and keep it where the successor can read it but not rewrite it. Forewarn the drafter. And audit the instructions, not just the model. Everything was preregistered, and the code and data are linked below.

---

**Recording tips:** record each block separately and cut. Show each figure about 1 second before talking about it. Put the rewritten-note pair on screen as big text, with the changed words highlighted. That's the most memorable 10 seconds.
