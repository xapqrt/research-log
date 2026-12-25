# Meadow Tutor: the Sarvam lane is done

Meadow Tutor is my JEE study app, and it is also my entry for the Sarvam AI
hackathon. The rule I set for the entry: every Sarvam feature has to work
completely keyless, on a mock provider, so the app is fully usable with zero
API keys, and then flip to the real Sarvam models the day I get credits.

Today that lane closed. The backend now carries 25 routes under /api/sarvam
(photo quiz, explanation ladder, brain dump, formula drill, misconception
buster, speed round, flashcards, review scheduler, cheat sheets, panic mode,
teach-back, mistake heatmap, mistake analyzer, grading, exam mode, countdown,
daily audio revision, audio flashcards, ELI5, feature map, doubt solving,
marks, and the rest). The frontend carries 21 Sarvam cards, all mounted on the
study desk in Today.tsx. I counted both numbers in the repo today rather than
trusting my memory of the plan doc.

A few of the cards are worth calling out because they are more than CRUD over
a model call. Panic mode reads the mistake diary plus overdue spaced-repetition
cards, sorts the three worst topics, and gives one three-minute drill line per
topic in Hinglish, so the night before an exam you get a ten-minute plan
instead of a blank page. The exam card builds a timed paper from the question
bank, marks it, and grades by coverage type. The countdown card pins an exam
date and shows days left with a streak view.

The audio lane is the part I pushed hardest today. Daily audio revision turns
the due cards into a spoken five-minute recap. Audio flashcards give each card
a spoken prompt you can play inline. ELI5 explains any concept simply, in
Hinglish if you ask for it. All three ran live against the mock provider today
with real responses.

The docs/demo.gif in the repo is a 21-frame scroll through the whole desk, so
a visitor sees every card in about ten seconds without installing anything.

What is next: the key gate. The app swaps mock for live on one environment
variable once the Sarvam hackathon credits land, which needs me to log in to
indus.sarvam.ai once. Until then everything stays keyless, and the
suites (vitest, tsc, the pytest slice, the production build) were green on the
day's commits as recorded in the run log.
