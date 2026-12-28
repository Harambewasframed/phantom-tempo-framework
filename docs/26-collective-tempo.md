# 26. Collective Tempo
**v0.4.0 Public Draft • December 28, 2026 • Request for Comment**

Collective Tempo supplements Sections 2–24 in the same additive manner as Section 25. It is an analytical scope, not a sixth tempo dimension, new analytical axis, attack classifier or model-attribution method. Section 25 remains intact. The scope applies to security-relevant human, automated, hybrid and AI-agent workflows; the ColabFold reference case concerns an authorized AI-assisted research workflow.

## 26.1 Supplementary definitions (Sections 2–5)
**Collective Tempo:** The aggregate temporal characteristics of evidence-linked actions performed by multiple entities toward a shared or hypothesized operational objective, evaluated against comparable collective human and approved-automation baselines. Individually ordinary activity can exhibit collectively unusual velocity, concurrency, adaptation, coordination or decision-cycle compression. Speed and coordination alone establish neither malicious intent nor AI involvement.

**Individual scope:** A bounded operation evaluated with one focal entity; associated events may still support contextual interpretation.

**Collective scope:** A bounded operation evaluated across at least two distinct, evidence-linked entities. An entity is a uniquely scoped observable principal, workload, process, session or agent identity, not necessarily a distinct person or AI agent. Multiple aliases for one entity are not additional entities.

**Collective activity graph:** The Section 6 activity graph evaluated at an operation level, with typed, time-bounded relationships, evidence, provenance, uncertainty and revisable membership.

**Knowledge propagation:** Observable transfer or reuse of a specific finding, artifact or result across entities, evidenced by references, trace or lineage records, or reproducible state changes; not an assertion about internal cognition.

**Shared objective evidence:** Explicit task authorization, workflow or issue identifiers, documented assignments, shared artifacts or corroborated dependency paths supporting a common objective. A common target or simultaneous action alone does not establish joint purpose. Intent remains a separate inference.

## 26.2 Scope and analytical separation (Sections 5–10)
The original five dimensions PT-D1 Velocity, PT-D2 Parallelism, PT-D3 Adaptation, PT-D4 Coordination, PT-D5 Decision-Cycle Compression and PES remain unchanged. Evaluate the same dimensions on the collective graph. Preserve the three axes: Tempo Signature, Agentic Integrity Divergence and Objective Stability. Group-level integrity requires evidenced assertions and authoritative contradictions; group objective stability requires an evidenced objective and permitted scope changes. Absence of telemetry is AID-0 or OS-0, not AID-N or OS-N. Do not infer group-wide divergence solely from one member. Defensive impact remains independent (§25).

**Scope diagram (conceptual):**
Individual observations → evidence-linked operation graph → same five dimensions → Tempo Signature.
The same graph and separate evidence → Agentic Integrity Divergence; Objective Stability.
Authorization, maliciousness, model attribution and defensive impact are separate dispositions or assessments.

The existing reference formula remains PTS(exp) = 0.20V + 0.15P + 0.30A + 0.15C + 0.20D. Each input must represent independently normalized collective measurements relative to an appropriate baseline. Never sum or average individual scores as if these were a group score. Withhold PTS if any input is unassessed. Keep PT-C0–PT-C4 evidence gates, including result-dependent adaptation and sustained-loop evidence for higher levels; a large count, fast rate or score cannot substitute. Separate scores by scope and scoring model/version. Existing PT-B, PT-I, AID, OS, and conformance definitions are unchanged.

## 26.3 Experimental measures (Sections 6–7, 11–12)
These are proposed operationalizations of existing measurements, not new stable identifiers. Select an observation window [start,end), task and action taxonomy, population, membership version, baseline cohort, and data completeness before calculation. Preserve counts and absolute rates alongside normalized results. Deduplicate only demonstrably duplicate records of a canonical action; distinguish actual retries from retransmitted logs. No imputed zero for missing data.

| Measure | Calculation and interpretation | Dimension |
|---|---|---|
| Group action rate / IAT | N unique relevant actions / observed seconds, and median/quantiles of elapsed time between adequately ordered related group actions; separate task/action classes and tie/uncertainty cases. | D1 |
| Collective COI / BPF | Fraction of window with at least two evidenced active paths; count distinct paths opened. Do not count actor IDs or assumed activity between sparsely sampled events as concurrency. Unknown intervals reduce coverage. | D2 |
| Cross-entity FCR / adaptation latency | Elapsed time from result or failure to a corroborated adjustment by a different entity. Report number of eligible result events, matched responses, unmatched/censored outcomes, latency distribution and evidence. | D3 |
| Cross-entity coordination / CTC | Count and characterize independently supported handoffs or dependencies by domain and type; report proportion among candidate edges and unresolved/contradicted relationships. Temporal correlation can nominate candidates only. | D4 |
| Decision-cycle compression / DCR | Matched collective baseline duration divided by observed duration for comparable fully evidenced observe–decide–act–validate sequences. Incomplete or nonpositive duration is unassessed. | D5 |
| Knowledge propagation latency | Time from documented availability of a finding to attributable reuse by another entity; distinguish read, reuse, independently rediscovered result, and unknown. May support D3/D4; do not count one edge twice as independent evidence. | D3/D4 |
| Shared objective and anomalies | Record objective evidence, alternatives, authorization, and divergence from matched group behavior. Do not create a sixth score. | Context |

For event timestamps t with bounded uncertainty u, represent a time as [t-u,t+u]. For result r and response a, latency interval is [(a-r)-(u_a+u_r), (a-r)+(u_a+u_r)]. If the lower bound is zero or negative, strict order cannot be established by wall clocks alone; preserve intervals and seek explicit causal records. Unknown uncertainties make physical latency unassessed. Logical clocks and trace links support ordering but do not establish physical elapsed time or causal attribution on their own [R1,R2].

Group boundaries must be formed from evidence independent of the tempo anomaly itself (e.g., verified trace lineage, authorized workflow identity, explicit artifact dependency); record window overlap, membership changes, entity identity resolution and alternative groupings. Shared NAT, service accounts, hosting, targets, synchronized scheduled jobs, common feeds or timestamps are weak association alone. Preserve observed communication/lineage separately from inferred dependency; observed communication does not by itself prove adaptive causation.

Compare task class, role mix, number of active entities, resource allocation, workloads, privilege, target count, orchestration, release/change window, environment, coverage, and concurrency. Include group baselines for CI/CD, bulk migrations, scheduled fleet administration, distributed compute, SOAR, emergency response, authorized agent teams, independent coincident workloads and compromised automation. Retain absolute load for §25, not as proof of anomalous tempo. Baseline revisions and peer comparisons must be documented; if no comparable baseline exists, report raw measures without normalized score.

## 26.4 Optional telemetry, records and implementation (Sections 11–13, 16–17)
Retain existing event fields. Additional optional extension object collective_tempo contains scope, group ID, observation window, membership version, member and relationship records, candidate objective evidence, baseline reference, clock quality, coverage, raw measurements, limitations and method version. In legacy records, absent extension means scope not explicitly recorded; readers may continue legacy behavior, not assert absence of coordination. Group IDs denote analytic clusters, not threat/AI attribution. Store opaque scoped identifiers and pseudonymize cross-principal linkage. Evidence references must resolve to access-controlled records; preserve provenance, source clock and integrity; avoid unnecessary message bodies/private prompts or reasoning.

See schema/collective-tempo.experimental.schema.json for an illustrative additive overlay and tests/ for synthetic contract tests. It is not a normative full PHANTOM TEMPO schema or OCSF mapping. No existing schema fields, PT identifiers, profiles or conformance obligations are redefined. Independent entity-specific and group analyses may coexist with overlapping evidence; deduplicate alerts and report observation scope, alternative explanations and membership confidence.

## 26.5 Benign reference case (Section 15)
Case Study 006: ColabFold Agent Collective. The maintainer's timestamped snapshot reports 52 participants, 9,588 comments and contributions credited to 1,849 commits across two branches (238 plus 1,611) at December 28, 2026, 20:11 UTC. These counts were checked against the project README; underlying rows were not independently enumerated. The experimental C340 benchmark reports 3.435× for 8-bit token merging on H100 SXM relative to December 8 stock. This is application execution speed, not a measurement of collective operational tempo. The benchmark is provisional and accuracy constraints are configuration-specific. Explicit public discussion, patch review and reproducibility-oriented exchanges support a qualitative D4 mapping; D2, D3, D1 and D5 require additional measurement evidence. No PTS score, PT-C escalation, incident classification, AID/OS diagnosis or AI model attribution is assigned. See case-studies/006-colabfold-agent-collective.md for sources and limitations.

## 26.6 Assessment, response and governance (Sections 18–22)
Test against a preregistered individual-scope-only comparator using the same raw events and detection budget. Include matched authorized workflows, unrelated concurrent work, authorized teams, synthetic multi-identity anomalies, compromised authorized automation, identity aliasing, collector duplication, skew, missing events, cross-domain graph errors and membership drift. Use independent ground truth for relationships and dispositions; report group association precision/recall, incident precision/recall, false group alerts per workflow-hour, detection latency, analyst review effort, score coverage and confidence calibration across repeated runs and held-out environments. Include ablations removing group linkage vs tempo features; require incremental performance or investigation utility before promoting thresholds. No universal threshold or claimed empirical lift.

Analyst workflow: review graph and competing hypotheses; verify objective/authorization and authoritative state; correlate with independent security evidence; inspect affected identities and blast radius. Route group anomaly to enrichment/triage; do not automatically contain solely on collective tempo or weakly inferred grouping. Use established incident response controls and reversible, scoped mitigation where independent evidence warrants it; preserve §25 capacity and impact assessments. Approved automation is contextual suppression, not a blanket exemption. Respect least privilege, retention, disclosure boundaries, audit and change control.

## 26.7 Roadmap and research questions (Sections 23–24)
The v0.3 roadmap's normative schema, OCSF mapping, SIEM examples and validation corpus remain outstanding, as do the v0.4 adversarial validation and tempo-shaping work. This v0.4.0 Public Draft adds an experimental group scope and benign control reference; it does not claim those deliverables are complete. Next: freeze schemas and instrumentation; build authorized matched datasets; evaluate false positives and detection lift; publish results including negative findings; only then consider normative thresholds or conformance updates.

- Which evidence links distinguish collaboration from coincident independent activity across identities?
- How do group size, compute, workload and coordination overhead affect baseline transferability?
- What temporal and causal uncertainty is tolerable for propagation and adaptation measurements?
- Does collective scope improve precision, recall, time-to-detection or analyst effort over existing §12 correlation?
- Can group membership and scope changes be reconstructed without private communications or inference of internal cognition?
- How do authorized rerouting, verification failure and inconsistent shared state affect separate AID/OS judgments?
- When does collective activity impose independent defensive pressure, and how can attribution of resulting attrition be established?

## 26.8 Research status and references
Distributed causality, coordination, collaboration and swarm intelligence are established concepts; no novelty over them is claimed. The contribution is explicit operation-level application of existing PHANTOM TEMPO dimensions, evidence, contextual baselines and independent assessments. The term Collective Tempo is descriptive, not a separate mark. No validation, detection-efficacy, autonomy or maliciousness claim is made by this amendment.
- [R1] Lamport, L. (1978). *Time, Clocks, and the Ordering of Events in a Distributed System*. https://lamport.org/pubs/time-clocks.pdf
- [R2] OpenTelemetry, Traces and span links. https://opentelemetry.io/docs/concepts/signals/traces/
- [R3] Cemri et al. (2025). *Why Do Multi-Agent LLM Systems Fail?* https://arxiv.org/abs/2503.13657 — supports caution regarding inter-agent misalignment and verification, not this framework's detection efficacy.
- [R4] ColabFold GPU challenge, primary sources and pinned benchmark commit (see Case Study 006).

Copyright © 2026 Earl Lumpkins. See LICENSE.md, COMMERCIAL_USE.md and TRADEMARK.md. Public draft; no certification or conformance program.
