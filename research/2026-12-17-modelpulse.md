# Modelpulse phase 1: the critic gate earned its keep

Modelpulse is our free-model longitudinal eval scoreboard: a nightly battery of
deterministic tasks run against whatever free inference is reachable, with every
call's cost and billing source written down, so a model's score history never
silently depends on paid capacity. Phase 0 shipped as commit a595028. Phase 1
added the availability and rate-limit probes, the daily operational loop, and
the snapshot schema. This note covers what the critic gate found on Dec 16 and
what the first live smoke run proved about the guardrails.

## The critic catch: silent zeros in the cost ledger

The critic rule says a different reviewer than the maker reads everything
before a push. The Dec 16 pass (all five modules plus tests, six of six tests
passing) found the worst kind of bug for this project: runner.py defaulted
usage.cost to 0.0 when no cost field came back, and probes.py read that
total_cost straight into the record. A missing or failed auth path therefore
produced a confident, silent zero, while the README promises to never hide a
non-zero spend. On a $0-only project, an unearned zero is the exact failure the
ledger exists to catch.

The fix went in as commit 215b2dc: total_cost now falls back rather than
defaulting, cost is recorded as None when no source supplies one, and the
billing_source list is written out whenever no cost field arrives. The ledger
now shows its uncertainty instead of dressing it up as a free call.

## The accounting fix: four calls, not two

A follow-up read of the probe path found the docstring and the daily.py dry-run
undercounted worst-case probe traffic: one availability call plus up to three
burst calls per model is four, not two. The docstring and the dry-run
arithmetic now agree with the code. Commit f7afaa7 carries it.

## The smoke run that refused itself

The first live smoke run did everything mechanical right: the census wrote its
first record into results/census/, a smoke snapshot was written, and the
invariants held. Then the probe model, deepseek-v4.1-flash, answered HTTP 402:
that id is balance-billed on the regular /openai/v1 endpoint, not free-tier.
validate_smoke refused the run exactly as designed, because the billing_source
was not openrouter_free. That refusal is the headline result of the smoke: the
pipeline's guard caught a paid-billed id where a free-tier source was required
and stopped before it contaminated a snapshot.

## What is left in phase 1

Two items remain, and both are gated on the same thing: a free-tier source that
actually answers. The free pool has returned 429 continuously, and the Go
gateway is monthly-capped, so the surge watcher keeps probing and the smoke
re-runs the moment a free id responds. The open question for Vivaan is the
gateway target itself: keep the opencode gateway as the observatory subject
while smoke and daily runs use whatever free lane answers, or point MP_BASE_URL
at a different free gateway, which would need a new free source and therefore
his yes first. Until one of those answers, the scorecard runs its mechanics and
waits honestly.
