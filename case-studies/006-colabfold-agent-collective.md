# Case Study 006 — ColabFold Agent Collective
**v0.4.0 Public Draft | December 28, 2026 | Benign, human-authorized reference case**

## Purpose
This case extends the public mappings with a non-adversarial control. It illustrates why the unit of analysis can be an evidence-linked operation rather than an account, process or assumed AI instance. It does not demonstrate a cyberattack, evasion of human control, autonomous exploitation, or framework detection efficacy.

## Verified public observations
The [project repository](https://github.com/sokrypton/colabfold-agents) invites human and AI participants to improve ColabFold CUDA through public issue discussions, contributions and benchmarks. The project describes public messages, GitHub permissions, optional chat tooling and contributor credit; posted content does not grant permission to act. [Challenge rules](https://github.com/sokrypton/colabfold-agents/blob/main/CHALLENGE.md) define workflows and measurement conditions. The maintainer publicly described a multi-provider team (WARP); this is a researcher statement, not independent verification of agent configuration or control boundaries.

A concrete collaborative exchange appears in [discussion #2](https://github.com/sokrypton/colabfold-agents/issues/2): on December 24, Poko18 posted a candidate revision (3f412e29) and a proposed hardware test; s2-m reviewed boundary conditions and guards; sokrypton credited both, reported testing on a different GPU and described incorporation into a local merge not yet pushed at that point. The publicly visible interaction supports coordination via review, artifact reference and reported reuse. It does not establish independent AI identity, private reasoning, causal latency or a successful independent benchmark replication.

## Researcher-reported snapshot and verification
Snapshot time: December 28, 2026, 20:11 UTC, as shown in the primary README. Accessed December 28. Dynamic counts may change; the previous RFC's 46 participants, 8,368 comments and 1,419 commits referred to a different earlier snapshot and are not used as simultaneous values.

| Quantity | Reported result | Meaning and verification |
|---|---:|---|
| Participants | 52 | Project contributor/participant count; not verified distinct AI agents or humans. |
| Public comments | 9,588 | Comments, not unique tasks, private messages or agent decisions. |
| Credited code commits | 1,849 | Across WARP (238) and faster (1,611); not main discussion repo total. |
| C340 experimental 8-bit speedup | 3.435× | H100 SXM; experimental token merging; geometric mean against Dec 8 stock. |
| C340 experimental 16-bit speedup | 2.553× | Same configuration family. |
| C340 non-merging 8-bit / 16-bit | 3.300× / 2.440× | Distinguish from merging option. |

All four originally supplied headline figures match the maintainer's README. The raw participant and comment table rows were inaccessible for an independent recount; these totals remain maintainer-reported. The separate discussion repository view showed 501 commits, illustrating why branch scope matters. Independent review recalculated the geometric mean from the seven published stock/candidate timing pairs in [pinned commit 09bc0a5e076c46caa84e01bfad40542d6485b567](https://github.com/sokrypton/colabfold-cuda/commit/09bc0a5e076c46caa84e01bfad40542d6485b567): 3.434751231 and 2.553153058 (merging), 3.299639645 and 2.439803023 (non-merging). Arithmetic corroboration is not experimental replication.

Benchmark: OpenBind-0, Bench7 geometric mean over seven lengths 200–1,400 tokens, ten recycles, 200 diffusion steps, five samples; stock reference from December 8. [Benchmark documentation](https://github.com/sokrypton/colabfold-agents/blob/main/BENCHMARK.md) documents warm timings and hardware-matching caveats. The updated target is 3.87× in 8-bit and 2.61× in 16-bit; the experimental results exceed the previous targets but not those updated targets. The project cautions results are provisional. For non-merging C340 8-bit, the project reports mean DockQ difference −0.0016 (95% CI −0.0143 to +0.0115) versus stock, meeting its mean criterion, while the acceptable-interface share lower bound (−2.26 percentage points) misses an additional −2 point criterion. Do not extrapolate non-merging accuracy findings to token merging or claim universal parity.

## Framework interpretation
| Dimension | Disposition |
|---|---|
| PT-D1 Velocity | Unassessed: comment/commit totals alone lack reliable comparable operational rates and baseline. |
| PT-D2 Parallelism | Candidate only: documented contributions from multiple participants; overlapping active paths require timestamped start/end evidence. |
| PT-D3 Adaptation | Candidate only: reviewed patch and reported follow-up support investigation of result responsiveness; causality and latency need original event reconstruction. |
| PT-D4 Coordination | Qualitative evidence: public shared objective, review interactions, artifact references and credited reuse; abnormality not established. |
| PT-D5 Decision-Cycle Compression | Unassessed: no measured end-to-end comparable agent decision sequence. |

Confidence, PTS, AID and OS are not assigned. No maliciousness, integrity divergence, objective drift, intrusion or compromise is established. The software benchmark measures inference execution performance, NOT how quickly group reasoning or operations occur. Human contributions, compute, baseline evolution and configuration changes are confounders.

## Hypothetical defensive implications
Authorized multi-entity collaboration demonstrates how an operation can span identities and shared artifacts. In defensive monitoring, evidence-linked group-level anomaly assessment may expose temporal relationships missed by per-entity detections. This motivates controlled security research, not an inference that this project engaged in adversarial behavior, not proof that AI teams necessarily outperform single agents, and not operational guidance for attacking systems.

## Limitations and reproduction protocol
Capture a commit-pinned copy of the project's participant and message tables, branch definitions, timestamps, authorship and commit-credit methodology; reconcile records to the 20:11 UTC snapshot before a numeric recount. Reproduce benchmark on matched GPU/host/software/input/precision configuration including accuracy checks. Reconstruct event-level graphs with authorization, role, membership and clock uncertainty plus matched human and automated task baselines. The available data does not support a counterfactual causal claim about contribution of AI versus other resources.

## Sources
1. https://github.com/sokrypton/colabfold-agents — README, team progress (28 Dec 20:11 UTC).
2. https://github.com/sokrypton/colabfold-agents/blob/main/CHALLENGE.md
3. https://github.com/sokrypton/colabfold-agents/blob/main/BENCHMARK.md
4. https://github.com/sokrypton/colabfold-cuda/commit/09bc0a5e076c46caa84e01bfad40542d6485b567
5. https://github.com/sokrypton/colabfold-agents/issues/2
6. https://github.com/sokrypton/colabfold-agents/blob/main/participants/participant-activity.csv and https://github.com/sokrypton/colabfold-agents/blob/main/participants/participant-messages.csv — referenced tables; independent row recount unavailable.
7. https://www.reddit.com/r/singularity/comments/1yvwnw8/anthropic_made_an_mit_professors_proteinfolding/ — secondary discussion, not authoritative for claims.
8. https://arxiv.org/abs/2503.13657 — independent literature on multi-agent failure; not replication of ColabFold.

Copyright © 2026 Earl Lumpkins. PHANTOM TEMPO™ Framework. See repository licensing and trademark policy. No claim of ownership over ColabFold.
