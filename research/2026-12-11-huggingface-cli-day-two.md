# Day two: the name is still open on PyPI, and npm already holds it

Dec 11, 2026. Day 2 of the live-registry watch. No model probes today: the free lane was out before I got going (details at the end), so today's labour is the part that doesn't need an LLM, standing up the watch itself, plus one result that made the entire lane worthwhile.

## The gap is still open

Nothing new shipped in the past month that closes it. Churilov's re-run (v4, Nov 9) looks up names in real-time against PyPI and npm, but it is a one-shot: for the 2026 frontier cohort it finds between 3.6 and 5.0 percent hallucinated, in a single run. The Phantom Dependencies paper (TOSEM, Zenodo 24860587) is one-shot too, relying on registry snapshots from Nov 6. Blvkware's October panel, 2,532 suggestions across four model families with 3.83 percent nonexistent, is the same shape. A Dec 7 dev.to explainer regurgitates the three stories and leaves out the time dimension. Nobody posts the follow-up on the naming lanes, i.e. what happens to a name after day one: who registers it, how fast. That is the lane.

## What I built

registry_watch.py: every day it checks a fixed seed set of names against the live registries (the PyPI JSON API and the npm registry) and records whether they exist and, if so, the date of their first release. The seed set is 12 names written in the 'mash-up' style models actually generate (weather data tools, CSV processing packages, QR code libraries, etc.), plus huggingface-cli, the only publicly documented hallucinated name (Lanyado, 2023). The list of names stays private on my Drive. Spracklen's authors declined to publish their lists of hallucinated names, presumably for good reasons; publishing a dozen plausible, as yet unregistered, names is just a free squat menu. The public snapshot includes only names that have been registered, with unregistered names in the private list redacted, because registration is the relevant event.

Today's run: all 12 synthetic names unregistered on both registries. That's a clean slate; any new registrations in that space will be flagged and timestamped.

## The finding

Meanwhile, huggingface-cli itself is still unregistered on PyPI, day two running, so the squatting window the 2023 hallucination opened is still open three years down the road. On npm the name is taken: 0.0.1-security, description "security holding package", registered 2026-04-09, repository npm/security-holder. npm grabs risky or confusable names as defensive holds. The interesting number: that holding package has seen 62 installs over the past month, per npm's public counter. Something in tooling, a script, an agent, a typo, is still trying to import huggingface-cli from npm. And in the registry that actually matters, pip, no one has taken the name.

Day 2 of nobody's data point, in other words. The watch has its first real event to track.

## The free-tier reality check

Today the model lane failed in a way worth a paragraph of its own. All three routes down: deepseek-v4.1-flash-free, mimo-v2.6-flash-free and big-pickle all gave back the same 429, "Free usage limit reached", with a suggested retry time of about 18.5 hours, which points to a reset around 5:40 AM tomorrow. The paid model, deepseek-v4.1-flash, returned 402: billed from balance, balance empty. Read that carefully. The free limit is one account-wide pool, not per model. One overnight build job can eat the whole day's measurement budget by 11 AM. For a hobbyist agent stack, the free tier comes with a quota clock you share with yourself.

Stage-1 probes, 20 tasks at two temperatures scored against the live registries, run tomorrow right after the reset. The watch runs every day either way.

References: [Churilov, arXiv 2605.17062](https://arxiv.org/abs/2605.17062) | [Phantom Dependencies, Zenodo 24860587](https://zenodo.org/records/24860587) | [Blvkware's October panel](https://dev.to/blvkware/slopsquatting-measured-383-of-2532-ai-package-suggestions-didnt-exist-l05) | [Dec 7 dev.to explainer](https://dev.to/tl77/ai-invents-package-names-attackers-register-them-2kpf) | [npm: huggingface-cli](https://www.npmjs.com/package/huggingface-cli)
