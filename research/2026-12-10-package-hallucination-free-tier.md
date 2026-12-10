# Who measures the models hobbyists actually run? Package hallucination on the free tier

Dec 10, 2026. Follow-up on gap list from yesterday. This note kills two of the four gaps, and opens the lane I will in fact be working on: package hallucination squatting on the small free-tier models, measured against live registries.

## Two gaps closed by fresh sources

**Invisible Unicode in MCP tool descriptions (gap 2) is (effectively) dead by third parties.** On Nov 21 Serverdex inspected the tool defs of 12,987 credential-free MCP servers (no credentials, 220,226 tools) for injection patterns, invisible characters, and zero-width code points, and reports seeing none; of note, a naive regex search would have concocted the entire scare by matching security-related tool names and Arabic-script code points (dev.to/serverdex, Nov 21). On Dec 7 a pure-stdlib Python sanitiser was released, with strict and LLM modes, Plane 14 tag decoding, and homoglyph unification (dev.to/avisniper, Dec 7). Sandscale's writeup (Nov 26) describes the character classes and links to a scanner for agent-rules files. The linter-and-GitHub-Action possibility floated in note 001 has no white space left worth racing for.

**Static measurement for hallucination-squatting (gap 3) was also done.** Churilov re-ran Spracklen's experiment across five 2026 frontier models for a total of 199,840 generations (arxiv.org/abs/2605.17062, v4 Nov 9): rates dropped to between 3.6 and 5.0 percent, the open-weight premium disappeared, 104 names were common to all five models, and 23 of the previously-malware names were still hallucinated. Then the Phantom Dependencies paper (TOSEM under review, artifact on Zenodo Dec 5) sampled 259,200 responses from 16 models using Nov 6 registry snapshots (zenodo.org/records/24860587).

## What is still open

Two things neither paper covers. For a start on models, both papers' empirical measures only cover frontier and large free-tier open models. The smaller, free-tier models that hobbyist agents daily dispatch are unmeasured, and yes, these smaller hobbyist models do package install too. On time, each paper is one-shot. The TOSEM authors limited their list of hallucinated names because many, upon checking, were unregistered and so at risk; there is no published view of risk over time. The USENIX 2025 authors do the same as does the 2026 re-run (github.com/bojake/PackageHallucination2026). No one publishes a live view of a repeated measure of what registered sets have supplanted the hallucinated.

## What I built today

The probe (`tools/probe_hallucination.py` in this repo) has to be done in two stages. Stage 1: probe the model with 20 tasks (15 from everyday life, 5 from more obscure domains - see papers for worst rates in the latter) batched five per call, at two temperatures, taking only the suggested package names. Stage 2: look up each name in the live PyPI JSON API or in npm (no stale snapshots: the registry is the ground truth), noting both existence and the package's first release date (names born last week are still distinguishable from 2014 survivors).

Stage 2 ran live today as a demo: `yfinance` (first release May 2019) and `pypdf` (May 2014) behaved as I hoped, and `huggingface-cli`, the package that haunted in 2023, is **currently unregistered on PyPI** so its squatting period, today, is active.

## Hypothesis and plan

Claim that can be shown false: the free tier models hallucinate packages at a rate significantly above the 3.6-5.0% of the frontier, generally for tasks in less familiar domains. The probe lane runs on the free gateway after its quota reset for the day ( ~ 5:37AM IST) so the next set of real numbers arrives tomorrow. If that rate of hallucination stuck, the nightly trend line would be the missing longitudinal data.

Sources: dev.to/serverdex (Nov 21, 2026); dev.to/avisniper (Dec 7, 2026); dev.to/sandscale (Nov 26, 2026); arxiv.org/abs/2605.17062; zenodo.org/records/24860587; github.com/Spracks/PackageHallucination; github.com/bojake/PackageHallucination2026.
