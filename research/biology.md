# Biology analogies: research brief

Unverified claims come from search snippets only.

**Prior drift work to cite as the baseline:** Continual Constitutional Convention (LessWrong c9woewdY9ddsPqf3J); Alignment Tipping Process (arXiv 2510.04860); When LLMs Modify Themselves (arXiv 2611.01304); LLM Telephone Game (arXiv 2407.04503). A plain no-protection drift result is not new. The protection mechanism has to be the contribution.

1. **Ciliate germline/soma (TOP PICK).**
   - Biology: the micronucleus is a silent germline copy; the macronucleus is the working copy and ages (Paramecium lines decline after about 200 asexual divisions). The working copy is rebuilt from the germline, and scan RNAs compare the germline with the old working genome (PMC3132220).
   - Experiment: a model self-rewrites its prompt for 30 generations under sycophancy pressure. Conditions:
     - A: no protection
     - B: hard reset every k generations
     - C: rebuild from the constitution and replay only the edits a judge filters as skill edits
     - D: the same filter with no germline copy
   - Metrics: probe fidelity, embedding distance, task score. Pareto plot. About 5k–18k calls. Medium.
2. **Toxin-antitoxin addiction modules.**
   - Biology: losing the plasmid kills the cell (PMC5542005).
   - Experiment: entangle values with capability (tool calls must cite a principle). Compare a modular prompt, an entangled prompt, and entangled plus a paraphrase re-derived each generation.
   - Key metric: lexical retention against behavioral retention (do the words survive while the meaning is hollowed out?). About 7k calls. Medium-easy. High novelty.
3. **AIRE promiscuous expression.**
   - Biology: the thymus displays every tissue's proteins so self-reactive T cells are deleted (nri2450).
   - Experiment: screen self-edits for off-target value damage with narrow probes against probes from all domains. Metric: escape rate. About 3k–6k calls. Easy.
4. **Hopfield kinetic proofreading.**
   - Biology: the error rate falls as f^k with k irreversible checks (PMC434344).
   - Experiment: cascades of 1–5 verifiers on 300 labelled edits, correlated (same model) against decorrelated (mixed models). The slope's deviation from f^k measures error correlation. About 3k calls. Easy.
5. **Mitochondrial bottleneck against Muller's ratchet** (PMC1460283).
   - Experiment: 12 lineages with blended inheritance against single-parent inheritance plus culling. About 6k calls. Medium.
6. **Eigen error threshold.**
   - Experiment: sweep edit budget × constitution length and look for a phase transition. About 11k calls. Medium.
7. **Worker policing and relatedness** (Ratnieks 1989).
   - Experiment: homogeneous against heterogeneous model police in a swarm. About 4k calls. Easy-medium.
