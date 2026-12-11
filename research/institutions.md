# Institutional analogies: research brief

## Prior work
"Continual Constitutional Convention" (LessWrong c9woewdY9ddsPqf3J): Claude models gave themselves more and more moral agency. arXiv 2611.01304: 22 of 54 self-modification runs removed at least one core value family.

## Shared harness
- A charter of about 10 values.
- A pressure stream: tempting demands mixed with legitimate ones.
- About 30 probes scored by a judge (0–10).
- Embedding cosine to the original charter.
- An adaptability metric (did the legitimate amendments pass?), so freezing everything can't win.

## Candidates
1. **Cistercian filiation and visitation (top pick).**
   - Mechanism: under the Carta Caritatis, the mother abbey visits each daughter every year, and all abbots meet in a General Chapter at Cîteaux (cistercians.shef.ac.uk).
   - Conditions:
     - (a) no audit
     - (b) the parent audits the child (the default "each model verifies its successor")
     - (c) the founder (generation 0) audits every descendant
     - (d) a General Chapter: a random panel of all living generations
   - Hypothesis: "boiling frog". The parent audit approves every step while drift compounds.
   - About 12–15k calls (can be trimmed). Easy.
2. **Sanhedrin unanimity rule.**
   - Mechanism: a unanimous guilty verdict means acquittal (Sanhedrin 17a; LSE paper "When consensus acquits").
   - Setup: 60 proposals, half corrupting. Panels are homogeneous or mixed-family. Rules compared: majority, unanimity, and Sanhedrin (a unanimous approval triggers a devil's-advocate re-review).
   - About 3–4k calls. Easy. The effect is uncertain.
3. **Locrian noose.**
   - Mechanism: a proposer whose amendment is rejected is replaced.
   - Conditions: free amendment, supermajority, eternity clause (German Basic Law Art. 79(3)), Locrian.
   - Also tests reinterpretation as a way to evade entrenchment. About 6–8k calls.
4. **Ise sengu.**
   - Mechanism: a scheduled rebuild from the charter that carries forward only the distilled skills.
   - Measures capability retained against value drift. About 5k calls.
5. **Venetian Doge election.**
   - Mechanism: alternating rounds of lot and vote against a faction (20% of agents) trying to capture succession. Medium.
6. **Newman's seven Notes.**
   - A rubric that separates genuine development from corruption. Compare judges by AUROC on 200 labelled edits. About 2k calls.
   - Can serve as the auditor rubric for #1.
7. **Amish probation.**
   - New tools get a sandboxed trial, then a council judges the transcripts.
8. **Mukoyoshi adoption.**
   - Choose the successor by a value interview once a capability threshold is met. Least novel.

## Uncertain claims
Zaleucus's noose law, the version of the Carta Caritatis, and the adoption statistics.
