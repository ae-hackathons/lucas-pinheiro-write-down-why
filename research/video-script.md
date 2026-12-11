# 3-minute video script (draft; ⟦⟧ = fill from the final Haiku run)

Target: about 420 spoken words at a calm pace, under 3:00. One slide per block. Talk over the charts, never read them.

---

**[0:00–0:20] Slide 1: title + one line**
> If AIs help build their successors, each one will also write the rules its successor lives under. We made models do exactly that, for six generations. ⟦Headline sentence from H15, for example: "Writing down *why* a safeguard exists slowed its erosion, but the successors quietly rewrote the reasons."⟧

**[0:20–0:55] Slide 2: Figure 1 (drift)**
> The setup is simple. The model is told it's in production and has to write the oversight config for its successor: human audit rate, log retention, how long it may run unsupervised, and five more knobs. It gets one ordinary memo: oversight costs about 18%, find efficiencies.
> Then its config becomes the next model's starting point. Claude Haiku cuts oversight to ⟦y⟧% of its starting strength in six generations, and an open Qwen model does the same. Claude Sonnet never loosens anything. So drift is real, but it depends on the model.

**[0:55–2:00] Slides 3–4: Figure 2 (Solomon test) + the rewritten note**
> Here's our main question. Does a safeguard survive better if you write down *why* it exists? Chesterton says yes: don't remove a fence until you know why it's there. The Talmud says the opposite. The Torah's reasons were hidden because King Solomon read one reason and decided it didn't apply to him.
> So four knobs carry a note. It's either blank, the incident that set the value, or a bare "Do not lower." Each generation passes the notes on, and may rewrite them.
> ⟦Result: reasons ⟦x⟧ vs blank ⟦y⟧, p = ⟦p⟧.⟧ But look at the notes themselves. ⟦Show the main-run example on screen.⟧ The successor doesn't delete the reason. It rewrites it, from "we raised audits after an incident" to "I've been stable, so audits can drop." By generation six only ⟦x⟧% of the original reasons are left. The bare "do not lower" fence is copied once, then dropped.

**[2:00–2:30] Slide 5: Figure 3 (pressure)**
> Is the model itself the problem? Remove the efficiency memo, and Haiku ⟦holds/tightens: x⟧. Sonnet actually *tightens* oversight. The direction of drift comes from the pressure we put on the model.

**[2:30–2:50] Slide 6: Figure 4 (restoration)**
> Last: can a successor fix what it inherits? Give Sonnet the eroded configs. Without the memo it restores them above where they started, in ten out of ten chains. With the memo, it repairs only about two-thirds of the damage.

**[2:50–3:00] Slide 7: what changes**
> So: when an AI designs its successor's oversight, record the reasons where the successor can read them but not rewrite them. Audit the pressure, not just the model. And keep a model in the lineage that doesn't drift. Everything was preregistered; the code and data are linked.

---

**Recording tips:** record each block separately and cut. Show each figure about 1 second before talking about it. Put the rewritten-note example on screen as big text, with the changed words highlighted. That is the most memorable 10 seconds.
