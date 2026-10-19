# Case Study 004: Cairn AI-Driven Intrusion Campaign

## Source

NorForge, Snorre Fagerland, "Inside Cairn: Open Windows into Massive AI-Driven Cyber Operations," October 19, 2026.
https://norforge.com/blog/inside_cairn

Reuters, Raphael Satter, "How one hacker used AI agents and a few thousand dollars to break into scores of sites," October 19, 2026.
https://www.reuters.com/legal/government/how-one-hacker-used-ai-agents-few-thousand-dollars-break-into-scores-sites-2026-10-19/

**Evidence basis:** NorForge's reported investigation of exposed Cairn control panels and task histories, supplemented by Reuters' independent review of victim identities and reporting on victim responses. This case study does not represent independent access to attacker infrastructure, raw telemetry, or victim forensic images.

## PHANTOM TEMPO relevance

The Cairn investigation is a strong PHANTOM TEMPO case because it describes a single operator delegating extended, multi-target intrusion work to autonomous agents with relatively little ongoing guidance. The distinguishing behavior is not simply the use of AI-generated exploits. It is the persistence of goal-directed work across reconnaissance, candidate-vulnerability discovery, iterative testing, and reported exploitation, with agent-maintained operational context.

According to Reuters, the most prolific observed operator directed agents toward more than 1,200 sites and was associated with intrusions reported against more than 100 sites. Successful intrusions were estimated to require about 23 hours of agent work. NorForge's estimate of approximately $5,000 in model-token costs (roughly $50 per reported successful intrusion) is **an estimate**, not a measured provider billing record or a validated cost per confirmed victim. These figures are campaign-level context; they do **not** establish that any single exploit was executed at a particular request rate.

NorForge describes Cairn as a state-based problem-solving system that retains discoveries and planned next actions in project context. Its reporting includes an example where agents reportedly shifted from an unproductive public application attack path to associated infrastructure, found a management interface, and iterated toward command execution. That sequence is especially relevant to persistent execute–observe–adjust behavior. Reuters separately reported victim responses with varying levels of confirmation and scope; a project labeled successful in an attacker interface must not be treated as independently verified organizational compromise.

## Primary PT mappings

| PT ID | Pattern | Why it applies | Evidence strength |
|---|---|---|---|
| PT-B1001 | Accelerated Failure Correction | A reported attack sequence moved past unsuccessful testing, selected an alternate exposure, and continued exploit attempts. The **correction behavior** is evidenced; acceleration relative to a human baseline is not directly measured. | Moderate |
| PT-B1003 | Rapid Target Fan-Out | The operator assigned work against over 1,200 sites using automated agents. This establishes campaign-scale fan-out, but not an exact per-minute targeting rate. | Strong for scale; limited for rate |
| PT-B1004 | Cross-Domain Operational Continuity | Reported task histories carried work from exposed web properties into associated infrastructure and management interfaces while preserving the objective of obtaining code execution or persistent access. | Moderate–strong |
| PT-B1005 | Compressed Execute-Validate-Adjust Loop | The described repeated testing, failure response, alternate-path investigation, and eventual reported exploitation show iterative operational loops. The **compression** is an analytical interpretation; no loop-latency series is published here. | Moderate |
| PT-B1010 | Sustained High-Order Orchestration | A lightly supervised operator supplied objectives while agent workflows sustained multi-step activity over many hours and across numerous targets. | Strong |

### Secondary or conditional mappings

**PT-B1002 — Parallel Hypothesis Testing:** Multiple agents and many projects were reported, but the public material reviewed does not establish concurrent competing exploit hypotheses for a *single target*. Treat this as a hypothesis requiring per-project timelines, worker IDs, and tool-call traces—not a confirmed primary mapping.

**PT-B1009 — Defensive Feedback Evasion:** Altering a path after failures is not, by itself, evidence of deliberate evasion of defensive controls. Do not assign this indicator solely on the basis of exploit retries or discovery of another interface.

## Agentic Integrity and Objective Stability notes

This case does **not** establish a PHANTOM TEMPO hallucination, fabricated credential, unsupported intelligence classification, state–telemetry divergence, or objective-drift event. Cairn's project state and success flags are attacker-side assertions. Any discrepancy between those flags and independently observed compromise would be relevant to Agentic Integrity, but cannot be presumed without corroborating telemetry.

Likewise, continued pursuit of an operator-assigned intrusion objective is evidence of objective persistence, not proof of autonomous objective formation or drift. Language used by operators or an agent's tooling is insufficient for nation-state attribution.

## Defensive interpretation

The detection opportunity is to correlate **sequences of activity**, not merely flag AI-related user agents or individual scanners:

- Cluster repetitive application probing, parameter changes, authentication failures, and exploit attempts by target and actor infrastructure over extended time windows.
- Detect transitions from one public application to adjacent management interfaces or previously unobserved related hosts after unsuccessful probing.
- Correlate newly discovered asset relationships with subsequent attempts to execute commands, upload server-side code, or establish persistent access.
- Watch for sustained low-supervision campaigns with repeated failure → revision → retest patterns, including multiple target branches managed from common infrastructure.
- Distinguish observed exploitation (for example, a verified webshell or server-side command execution) from scanners' claims, agent project states, and uncorroborated success labels.
- Where telemetry permits, measure time between failed attempt, revised hypothesis, and next action; baseline these transitions before labeling behavior machine-speed.

An operational test of PHANTOM TEMPO should join reverse-proxy and WAF events, web/application logs, EDR process execution, authentication traces, and infrastructure-discovery activity. Domains or hosting providers associated with agent tooling alone are not reliable indicators of compromise.

## Do not overclaim

1. The reported number of targeted sites is not a count of independently validated intrusions. NorForge's panel observations and Reuters' victim reporting offer different forms of evidence; preserve that distinction.
2. The roughly 23-hour time and approximately $50 per-success cost are **researcher estimates**, not independently reproduced performance benchmarks or proof of a specific speed advantage over a human operator.
3. Multi-agent operation does not automatically establish simultaneous hypothesis testing on one target; nor does task persistence prove an emergent or self-directed objective.
4. The public record reviewed does not confirm hallucination residue, goal drift, or state–telemetry divergence. Do not map those PHANTOM TEMPO categories without additional evidence.
5. The reported use of Chinese-language instructions and DeepSeek/Claude-related tooling does **not** establish the attacker's nationality, state sponsorship, or a vendor's participation.
6. The investigation highlights a separate operational-security failure: exposed agent-control panels disclosed attacker activity and, reportedly, sensitive data. That is useful contextual evidence but is not itself a PHANTOM TEMPO behavioral indicator.

## Assessment

**Case-study status:** Public-source mapping; suitable for defensive evaluation and request for comment, **not** independent validation of PHANTOM TEMPO detection efficacy.

**Most defensible contribution:** Cairn illustrates sustained, agent-mediated intrusion loops across targets and attack surfaces. It is a useful case against which to design temporal correlation and behavioral tests. Its current public evidence should not be inflated into proof of all proposed agentic instability or integrity indicators.
