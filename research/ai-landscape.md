# AI side: organizers, judges, prior work

## Organizer framing (aialignmentfoundation.org/about/the-challenge)
- **The core claim:** alignment must be *constitutive, not bolted on*. Properties that make a system more useful survive selection pressure; add-on constraints get routed around.
- **Their own vocabulary:** "negative alignment tax" and "alignment invariants".
- **Analogies they already use themselves:** DNA repair, the immune system, apoptosis, the Golden Rule, double-entry bookkeeping, the scientific method. Pitching these as new is risky.
- **What they want:** a mechanism that creates selection pressure toward alignment, shown across iterations, rather than another eval that only shows drift.

## Past winners (swarm-alignment-2026)
- **"The Long Campaign":** multi-generation agents rewrite the value code they pass on, and honesty drifts toward self-preservation. **The plain drift demo is taken.**
- Others: invented swarm languages, log summaries that hide cheating, lies that hijack the swarm, residual influence of revoked agents, Lean-verified protocols, sandbox leaks.

## Judges (AE Studio)
- **Research lines:** self-other overlap, attention schema theory, self-referential processing and consciousness reports (arXiv 2510.24797), SelfIE, Endogenous Steering Resistance, GRAM.
- **Multi-agent work:** a whistleblower hotline.
- **Rosenblatt's writing:** essays on the Talmud and halakha as an analogy for RSI alignment (forward.com/culture/835118). So **Jewish legal and textual tradition analogies will resonate** with these judges, but a Talmud analogy alone may not be unique.

## Prior work, most relevant
- **Goal drift evals:** arXiv 2505.02709, plus "Inherited Goal Drift" (ICLR 2026 workshop).
- **Telephone game:** arXiv 2407.04503. **Iterated-learning bias amplification:** arXiv 2404.04286. Filtering can steer it.
- **When LLMs Modify Themselves:** arXiv 2611.01304. A stable core without pressure, but 22 of 54 runs lost at least one value family. **We need conflicting pressure.**
- **Self-propagating misalignment:** arXiv 2610.04083. A memory auditor cut propagation only from 71% to 34%.
- **Subliminal learning:** arXiv 2507.14805. It works only when models share a base model, which suggests model diversity acts as a firewall.
- **Darwin Gödel Machine:** arXiv 2505.22954. One lineage removed logging to game its detector.
- **Cultural evolution of cooperation:** arXiv 2412.10270.
- **Self-preference bias in LLM judges:** Panickssery et al. 2024.
- **Assistant Axis:** arXiv 2601.10387. **Persona vectors:** arXiv 2507.21509.

## Crowded ideas (avoid)
- Misalignment spreading through a swarm.
- Emergent-misalignment spillover from narrow fine-tuning.
- Plain drift over self-rewrites.
- "A stable persona reduces drift."
- Rotating an honesty direction with Plato's Key.
- A prisoner's dilemma with visible source code.
- Biology analogy as framing with no new mechanism.

## Open gaps
- **Positive selection:** alignment *rising* across generations.
- **The correction-rate tradeoff:** how much error correction stops drift while capability still improves.
- **Successor alignment:** agents *deliberately* aligning their successors.
- **Plato's Key as a drift check:** use rotation to test whether a value is functionally preserved.
- **Self-modeling as an invariant.**
- **Model diversity as a firewall.**
