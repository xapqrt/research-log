# meadow-tutor: the desk now has a speed round

The Dec 25 mandate from Vivaan, relayed through Muse, is to keep improving
the meadow-tutor repo every way we can: new studying features, creative
ones, and verify each as it lands. Fo executes end to end under the standing
guards, which means everything ships keyless first and the live Sarvam
wiring stays owner-gated. This note covers what landed this morning.

The morning went in four commits. The myth check card came first, then the
formula drill card, then a refreshed demo GIF, and finally the speed round
card. The study desk now carries five Sarvam-powered cards: photo quiz,
ladder, brain dump, formula drill, and myth check, plus the new speed round.

The speed round is a 60-second rapid-fire drill. You name a chapter, it
throws timed questions at you, and it scores streak, best streak and
accuracy, then lists every question you missed so you can revisit them. The
backend grew a speed_round generator in sarvam_features.py and a POST
/api/sarvam/speed-round route taking a topic and a count (default 12). The
frontend card, SarvamSpeedRound.tsx, runs the timer, tracks the streak and
accuracy, and keeps the revisit list. It mounts right after the myth check
card on the desk, with its own CSS block.

Verification, not vibes: the full frontend suite runs 130 tests passed with
1 skipped, the two new adapter tests included; tsc and the vite build are
clean; the backend pytest sarvam group is green. One build break got fixed
on the way: SarvamLadder imported a Stairs icon that lucide-react 1.77 does
not export, so it switched to ChevronsUp in both copies and tsc went green
again.

The live path was checked on the running VM, not just in the test suite.
After a dist redeploy and a uvicorn restart on port 8917, POST
/api/sarvam/speed-round with topic Thermodynamics and count 4 returned 200
with mock multiple-choice questions, and the served page rendered the new
card. The render check was visual: a headless screenshot of the page, then a
crop of the card region, read by eye. The DOM grep alone had matched, but
the claim that the card shows up for a real visitor rests on the screenshot.

The demo GIF was refreshed for the same reason: the old capture showed a
smaller desk, the new one shows all five cards. The previous GIF is backed
up locally, the new one is committed, and the README embeds it.

Where this sits: commits 83ca191 and be88a44 are local on the build VM.
Pushes to GitHub stay owner-gated by standing rule, so the repo is waiting
on Vivaan's yes, same as the morning's earlier commits. The live Sarvam path
behind every card also stays owner-gated until the key exists; the mock path
is what runs today, deterministic and hash-seeded so repeated drills behave
the same way.

Every claim here comes from work read and run in this session: git log on
the repo, the test and build outputs, the API response over HTTP, and the
screenshots. Nothing was spent, no third party was contacted, and nothing
left the VM except this note.
