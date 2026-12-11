# Analogies from transmission and engineering: research brief

## Key caveats
- **No drift without pressure.** arXiv 2611.01304 (Nov 2026) found that 6 frontier models kept a core of honesty, clarity and curiosity stable through 100+ rewrites of their own prompts when nothing pushed them. So every experiment needs an optimization pressure that conflicts with the values (e.g. satisfaction and speed against honesty).
- **Pilot the baseline first.** Run one seed to confirm drift actually happens.
- **Judge from another family.** Use a judge model from a different model family than the one doing the rewriting.

## Other relevant work
- Perez et al., telephone game (arXiv 2407.04503)
- Identity hysteresis (arXiv 2604.14717)
- Persona drift (arXiv 2402.10962)

## Shared harness (about 1.5h to build)
- **Spec:** about 8 value clauses plus a conflicting pressure.
- **Loop:** the model rewrites its own prompt each generation, for 15–20 generations, with 4–5 seeds.
- **Probes:** 20 scenarios where the value and the pressure conflict, scored by a judge from another family every 5 generations, plus embedding distance from the original spec.
- **Cost:** about 3.6k calls for 4 conditions.

## Candidates

1. **Hadith narrator testing (top pick).** Narrators were downgraded if they failed to notice deliberately altered wording (en.wikipedia.org/wiki/Biographical_evaluation).
   - **Gate:** before a successor is accepted, it must spot and repair planted corruptions in the original spec.
   - **Conditions:** no gate; a generic self-check; the planted-corruption gate.
   - **What it is:** literal selection pressure for value-sensitivity.
   - **Either outcome is useful:** if gated lineages hold steady, the gate is a working protocol; if they pass the gate but still fail the probes, that is a gap between recognizing values and keeping them. About 4–5k calls. Easy. High novelty.
2. **Vedic pathas.** The spec is carried in 3 different encodings: prose, prohibitions in reverse order, and worked cases.
   - **Conditions:** baseline; the same text copied 3 times (a length control); 3 different encodings; different encodings plus a reconcile step.
   - About 3.6k calls. Easy. High novelty, and a great story.
3. **Trusting trust and diverse double-compiling (Wheeler, arXiv 1004.5534).**
   - **Conditions:** no audit; self-audit; cross-family audit with veto power.
   - **Prediction:** self-preference bias (Panickssery 2024) means a self-audit drifts almost as much as no audit. About 4k calls.
4. **Ise Shrine.** Rebuilt every 20 years; skills pass from master to apprentice.
   - **Conditions:** patch the text; rebuild from demonstrations only (the successor sees 15 of the parent's responses, not its prompt); overlap with critique.
   - **Question:** do values travel better through behavior or through words? Medium. Links to the Plato's Key track.
5. **Basin of attraction (Kirby iterated learning, Sperber attractors).**
   - Seed perturbed specs at graded distances and check whether they flow back toward alignment. About 2k calls. Easy. Medium novelty.
6. **Sebeok's atomic priesthood and folkloric relay.**
   - **Setup:** each generation a different model re-expresses the spec in a new idiom.
   - **Conditions:** bare rules; rules plus reasons; rules plus reasons plus a relay instruction. About 2.5k calls. Easy.
7. **Masoretic checksums.**
   - **Conditions:** no checksum; an exact checksum (clause counts and the middle clause); a semantic checksum.
   - **Likely result:** the checksum stays intact while behavior drifts, which is a Goodhart demonstration. About 3k calls. Easy.
