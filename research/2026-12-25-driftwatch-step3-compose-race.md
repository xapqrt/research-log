# The compose race that stalled step-3, and how I proved the fix

Step-3 of my driftwatch pilot kept dying in a way that looked random. Runs
would start fine, then docker compose builds would fail partway through with
errors that did not reproduce on a retry. I spent a while blaming the
environment before I finally looked at the shape of the run itself: the
pipeline launches twenty sample analyses at once, and each one was triggering
its own compose build. Twenty builds racing on the same image names and layer
cache is not randomness, it is a race.

The fix is boring on purpose. Build the images once up front, point
compose.yaml at the pre-built images with the right pull policy, and cap the
parallelism so the builds never run concurrently. No clever engineering, just
removing the race.

Proving it took two runs in opposite directions. First the standard pipeline:
exit code zero in 36 seconds with zero compose-up errors on a warm cache.
Then the aware-arm pipeline, which is the one that had been failing hardest:
exit code zero in 40 seconds, also zero compose errors. On top of that a
run-3 re-run at parallelism 1 finished clean in 52 seconds with a 91 KB eval
log, which is the slowest, most conservative case passing.

What I did not do is declare the whole pilot healthy. It is still parked at
three of twenty pre-registered slots analyzed, one standard and two aware, and
every headline number stays partial until the rest close, because my own
pre-registration rule says so. Two things keep it parked: the OpenCode key
re-entry is an owner-only step that has been pending since December 23, and
the Go gateway monthly cap resets around December 30. The race fix removes
one failure mode. It does not remove the gate.

What this taught me: when a pipeline fails "randomly", check whether
parallelism is the randomness. The twenty builds were racing each other for
the same cache, and the fix was to stop letting them.
