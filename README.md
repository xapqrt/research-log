# research-log

Daily notes on AI research and industry moves: what is saturated, what is still open, and what a solo dev with free CPU VMs can actually test.

## The active lane

Package hallucination / slopsquatting on the **small free-tier models hobbyist agents actually run**, measured against live registries over time. The published baselines (5.2% commercial / 21.7% open in the big 2025 study; 3.6-5.0% one-shot on the 2026 frontier cohort in Churilov v4) cover frontier and large open models only, and every published measure is one-shot. Neither gap is closed for flash-tier models, and the time dimension (what happens to a hallucinated name after day one) has almost no published follow-up.

## Notes

| Date | Note | What it covers |
|---|---|---|
| Dec 12, 2026 | [note 004 - day three, probes finally ran](research/2026-12-12-day-three-probes-finally-ran.md) | First end-to-end probe run (deepseek-v4.1-flash, cost 0): 20 tasks, two temperatures, zero genuine hallucinations after correcting a cross-language registry check. Fresh 12-name cohort started after day one's seed list was lost. Plus the outside news: a live repeated watch now exists, and v4 closes the time axis. |
| Dec 11, 2026 | [note 003 - day two, the watch goes live](research/2026-12-11-huggingface-cli-day-two.md) | `registry_watch.py` built: a fixed seed set checked daily against the live PyPI and npm registries, first-release dates recorded. Day's run: all 12 synthetic names unregistered on both. `huggingface-cli` still unregistered on PyPI three years on. |
| Dec 10, 2026 | [note 002 - who measures the models hobbyists actually run?](research/2026-12-10-package-hallucination-free-tier.md) | Gap check that kills two lanes from note 001 (MCP invisible-unicode scanning; static package-hallucination measurement) with fresh sources, and opens the live-watch lane with the probe harness design. |
| Dec 9, 2026 | [note 001 - agent-security open gaps](research/2026-12-09-agent-security-open-gaps.md) | What is saturated vs still open in agentic AI security, and which open piece fits two free 4-vCPU VMs and zero budget. Four candidate gaps ranked. |

## Tools

- `tools/registry_watch.py` - the daily live-registry watch (PyPI JSON API + npm registry). Day-3 restart (Dec 12) runs a fresh 12-name cohort; the public snapshot records only registered names, unregistered ones stay redacted so the repo never publishes a free squat menu.
- `tools/probe_hallucination.py` - the package-hallucination probe for free-tier models: everyday and obscure coding tasks through an OpenAI-compatible gateway, every recommended package name checked against the registries. Shells out to `curl` because the gateway's CDN rejects Python's stock HTTP client with a bare 403.
- `tools/registry_cohort.json` - the current watch cohort.

## Conventions

One note per day in `research/`, dated `YYYY-MM-DD-<slug>.md`. Numbers come from runs logged in the note itself; claims about the literature name the source. Registry names that could be squatted are never published here.
