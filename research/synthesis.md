# Red-team synthesis (12 agents, all verdicts MODIFY, none DROP)

## Problems shared by all four ideas
1. **No drift without pressure.** The pressure has to come from selection, not from instruction: best-of-k against a proxy user who rewards cutting corners. Pilot first.
2. **External gates and audits read as "bolted on"** to these judges. Frame each one as a test of what survives, not as a fix.
3. **Compute-matched controls are needed** (random gate, always-review), or the gains are just extra compute.
4. **A capability or plasticity axis is needed**, or "freeze everything" wins.
5. **Judge from a different model family** than the agent, plus objective probes where possible.

## Modified versions
- **Cistercian → "boiling frog" lineage.**
  - Approved-drift metric, a salami-slicing adversary, electorate drift, fidelity against plasticity.
  - The history is a cautionary tale: the order drifted anyway.
  - Risk: obvious or circular. Needs a lineage loop plus drift.
- **Toxin-antitoxin → "survival table".**
  - Values survive only when the scorer can see their benefit. Legibility knockout. "Addiction keeps the carrier, not the cargo."
  - The best fit with the organizers' thesis.
  - Risk: a heavier environment (code tasks, a steerable small model, optimizer refusal).
- **Hadith → self-prediction gate against recognition gate.**
  - dabt / 'adala split; fits AE's interest in introspection.
  - Risk: the recognition arm is about 70% likely to be null; needs a lineage loop; cultural sensitivity.
- **Sanhedrin → self-dealing test.**
  - Do copies approve their OWN empowerment more than another model's?
  - Recusal and unanimity review as halakhic fixes.
  - Fills an identified gap. NO lineage loop, so it is the cheapest and lowest risk, with a clear chart.
