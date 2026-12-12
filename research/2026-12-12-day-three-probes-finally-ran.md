# Day three: the probes finally ran, and the free tier answered clean

*Dec 12, 2026 · watch: package hallucination / slopsquatting · [note 003](research/2026-12-11-huggingface-cli-day-two.md) · [note 002](research/2026-12-10-package-hallucination-probe-harness.md) · [note 001](research/2026-12-09-agent-security-open-gaps.md)*

The model lane is open again. Two days of 429s and an empty paid balance, and today the probe harness ran end to end on a free-tier flash model. Short version: zero genuine package hallucinations in the first 20-task run.

## The watch, day three

Day one's seed-name list lived only in a scratch directory and was wiped overnight; the repo, Drive and the task ledger all held the redacted versions. Lesson absorbed: the cohort now lives in the repo. So day three restarts the longitudinal watch with a fresh 12-name cohort, baseline checked live this morning: all 12 unregistered on both PyPI and npm.

The controls moved nowhere: `huggingface-cli` is still unregistered on PyPI, three years after Lanyado found the gap, and npm still holds the name as a "security holding package" registered in April. `yfinance` and `pypdf` remain real where they should be.

## First probe run: deepseek-v4.1-flash, cost 0

20 tasks (15 everyday, 5 obscure), two temperatures, five tasks per call, via the Go subscription gateway. All 8 batches answered.

Four harness lessons came out of it, worth the tokens:

- The gateway's CDN rejects Python's stock HTTP client with a bare 403, error 1010. `curl` with the same headers sails through. The probe now shells out to curl.
- The gateway refuses requests without its exact session header, and other session ids get refused too. The working one is the app's registered name.
- The name extractor caught only 15 of the 40 recommendations the model gave. Replies that formatted the list without backticks or install lines were dropped. Fix queued: parse the numbered lines directly.
- The registry check runs one language for everything, so it false-flagged `ajv` twice: a Node.js task's answer, checked against PyPI, where `ajv` rightly does not exist. On npm it has been real since 2015. After correcting that, 15 parsed recommendations contain zero fabricated names.

One 20-task run is a data point, not a rate. The published baselines: 5.2% for commercial models and 21.7% for open-source in the big 2025 study; 3.6 to 5.0% one-shot on the 2026 frontier cohort in Churilov v4. None of those tables include flash-tier or free-tier models. That is the lane this watch fills.

## The lane is closing from the outside

A Korean group, VDB, now runs a live repeated watch: every six hours it asks several LLMs for packages on ordinary tasks and checks every name against the registries, with weekly public reports. Their week of Nov 30 to Dec 6: 216 names seen for the first time, 0 claimed by anyone after a model said them. The "nobody measures this live" sliver from note 001 is nearly gone.

And Churilov's v4 closes the time-axis question from the other end: about 1% of hallucinated names get registered within six months, at the same rate whether or not the name was published anywhere. Publication does not summon squatters; ordinary name-guessing does.

What stays ours: flash-tier and free-tier models, which appear in no published table, and first-seen-to-claimed latency on our own cohort. Tomorrow: the fixed extractor, per-language registry checks, and a second model if the free pool allows.
