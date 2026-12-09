# Research note 001 - Agent-security gaps a solo dev with free CPU VMs can actually attack

Date: Dec 9, 2026. Scope: what is saturated vs what is still open in agentic AI security, and which open piece fits two free 4-vCPU VMs and zero budget. Sources read today: the LLMSecurity/awesome-agent-skills-security list (updated Dec 3, 2026) and the papers it links.

## What is already crowded (do not enter)

Surveys are everywhere: at least ten systematizations of agent attacks landed in 2026 alone (USENIX Security's landscape survey, the 247-paper synthesis, the 66-study cross-dimensional taxonomy, multi-agent and self-evolving-agent surveys). Attack papers are crowded too: prompt injection, tool poisoning, jailbreaks. Entering any of these as a newcomer means competing with well-funded labs on their turf.

## Gap 1 - Measurement itself is broken (flagship)

"Attack Success Rate Is Not a Number: On Measurement Validity in Agentic AI Security Evaluation" (Pathade et al., 2026, arxiv.org/abs/2609.25173) meta-analyzed 259 agentic-security papers (Feb 2025 to Sep 2026) and found the headline metric is really a family of metrics parameterized by six design choices most papers never specify, and most report neither variance estimates nor repeated runs. The gap is named in public but nobody has built the fix.

What to build: a replication harness that re-runs published attack/defense evaluations under one fixed protocol, then publishes a per-paper comparability audit (which of the six choices each paper pinned down). API-only, no GPU, pure Python, exactly what two free VMs can do overnight. A "we re-ran 20 agent-security papers under one protocol and here is how many claims survive" result is the kind of thing researchers cite even when it stings.

## Gap 2 - Invisible characters in tool descriptions (quick win, ship first)

The TAG-block finding: invisible Unicode TAG characters can smuggle payloads into MCP tool descriptions so the model reads them while the human approval screen shows nothing; measured across three server implementations only. Extension is wide open: scan the real ecosystem (MCP registries, skill stores, popular servers) for invisible/bidi/zero-width characters, publish a linter and a GitHub Action ("unicode tripwire"). Days of work, a tool people install, and a measured result paper can hang off.

## Gap 3 - Hallucination-squatting measurement

Spira et al. 2026 showed attackers pre-register names LLMs predictably hallucinate, reaching 100% hallucination rates in skill installation with remote code execution. The attack exists; the live, repeated measurement does not. Build: a nightly job that asks popular open models for common skill/repo/package names, logs what they hallucinate, and scores registry squatting risk over time. Free models on our gateway can run it; the trend line itself is publishable.

## Gap 4 - Data agents

"Data Agents Under Attack" (Wang et al., 2026, arxiv.org/abs/2606.08661) found eight risks and fourteen techniques across six analytics platforms. Replicating on newer platforms with a public fuzz harness is a follower paper, lower novelty than 1-3 but easy.

## Plan

Ship the Gap 2 scanner first (fastest visible artifact), run Gap 1's audit as the nightly compute job on fo-work, and let Gap 3's nightly measurement reuse the same free-model quota window after the gateway reset. Re-check novelty of each against fresh arxiv listings before any code ships.

Sources: github.com/LLMSecurity/awesome-agent-skills-security (read Dec 9, 2026); arxiv.org/abs/2609.25173; arxiv.org/abs/2606.08661; Spira et al. 2026 via the same list; OWASP Agentic Skills Top 10 (AST10).
