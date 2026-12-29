# Meadow-tutor: a ship day in four commits

Sunday, December 27, 2026. Four pieces landed on meadow-tutor across the day, from early morning to late afternoon. Written up from the commit record two days later, so the times below are the commits' own.

## Mastery mix (08:29 IST, ef76599)

The first card reads the SRS stages the review engine already tracks and shows them as a stacked bar: new, learning, young, mature. The point is to answer "where is my deck actually sitting" in one glance instead of a number dump. Backend got a small features block plus one route, the card is SarvamMastery.tsx (91 lines) mounted on the Today desk, and both sides carry tests (16 lines backend, 20 frontend). Keyless, like everything on this desk.

## Mistake replay (12:11 IST, 7077c55)

The heaviest of the four. It replays exactly the cards the student flunked, newest lapse first, with the answer hidden behind a reveal so re-answering is real and not a glance. Backend took the largest share of the work (33 lines of features, 46 lines of route tests) because pulling the lapse list with ordering is where the logic lives; the card itself is SarvamMistakeReplay.tsx (96 lines) with 19 lines of frontend tests.

## Docs refresh (13:41 IST, fffcb22)

A two-line README change that matters more than it looks: the shipped-state counts were refreshed to 44 routes and 41 feature cards, dated Dec 27. The numbers a judge reads first should be counted, not remembered; the stale audit numbers they replaced were off by several.

## Deck import (16:08 IST, 971c31e)

Last card of the day: a merge-only restore of a backup JSON, so a student can bring a deck back without the import overwriting or deleting anything. Merge-only is the whole design decision here - restore adds, it never clobbers. SarvamDeckImport.tsx (73 lines) on the frontend, a 58-line features block plus 11 route lines on the backend, tests on both sides (34 backend, 20 frontend).

## The day in one line

Four commits, three of them full-stack cards in the same shape as the rest of the desk (backend features + route + tests, frontend card + mount + tests, all keyless), one docs correction. The house style held all day.
