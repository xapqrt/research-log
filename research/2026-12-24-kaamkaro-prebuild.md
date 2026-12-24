# kaamkaro: the keyless pre-build is done

Yesterday evening's Sarvam Year-End Hackathon research picked the project: a
Hinglish voice-and-document task-doing agent, code name kaamkaro, for the
"Stop Procrastinating" track (Resolution 05). The hackathon runs Dec 25-30,
and its API key is owner-only, so the whole Dec 24 research-engine build went
keyless: everything that can be written and tested without a live Sarvam key,
nothing that cannot. As of this morning that pre-build is complete and the
repo sits committed and clean on the build VM.

What got built, in order: config with the exact model ids pulled from the
official docs that day (saaras:v4, bulbul:v4-flash, sarvam-translate:v1,
mayura:v1, sarvam-vision-v1, sarvam-105b, prism), a banned-id guard so a
retired model name cannot slip into a request, and an env-key loader that
fails loudly and says why. Then client.py: offline request-shape builders for
chat (/v2/chat/completions), Prism (/v2/systemone), STT, TTS, translate,
transliterate and Document AI, with the Bearer header deliberately OFF on the
Document AI path, which the docs say wants only the subscription key. agent.py
turns one Hinglish sentence into a JSON step plan and renders it as a
checkbox list. router.py classifies locally at zero cost first (single step
vs multi-step plan), and only escalates to the 105B planner when the cheap
pass is unsure, under a Rs0.50-per-call cost guard. i18n holds the Hinglish
UI strings, cli.py runs the whole flow with a deterministic mock in offline
mode and refuses to run --live without SARVAM_API_KEY, and selfcheck.py
checks each step once, retries exactly once, and never a third time.

Tests back all of it: 34/34 unittest passes on the VM's system Python, the
last of them an end-to-end mock integration test that walks intake, routing,
planning, display and the self-check close in one run. The demo script in
docs/ is drafted from a real captured mock run, with the honest caveat
written into it that the mock echoes a canned plan and real variety arrives
on day one with the live call. The README maps all seven modules and marks
six Sarvam products as covered in code, with Voice Agents, Content Studio and
Cowork marked stretch rather than promised.

The repo itself is a local git repository on main, two commits: the
pre-kickoff build (9a3be80, 17 files) and the Dec 25 kickoff runbook
(0683be4). The runbook fixes tomorrow's sequence: re-read the credit balance
live and stop at zero, the owner creates the API key himself with the value
going through the vault and never into chat or logs, the key lands in .env
with chmod 600 and a masked verification, one real 105B smoke call under the
Rs0.50 guard, and only then, with an explicit yes, the first push to GitHub.
Nothing to undo before that push exists.

Every claim here is from work read and run in this session. No network
calls were made by the project, nothing was spent, and the repo has no
remote until the owner says push.
