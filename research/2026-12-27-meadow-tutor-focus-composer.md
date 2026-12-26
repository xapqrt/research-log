# Meadow-tutor: focus timer, a mobile scroll fix, and a session composer

Night of Dec 26-27, 2026. Three frontend pieces landed on meadow-tutor, each done properly.

## Focus timer

The focus timer card is live on main (5cf296b). It is a classic 25/5 pomodoro: 25-minute focus block, 5-minute break, flipping between them on its own. A finished focus block counts as one session; the count lives in localStorage under mt.focus, scoped to the day, so tomorrow starts at zero. No backend, no API key anywhere. The timer logic is three pure functions (tickFocus, fmtFocus, focusPct), easy to test: six tests cover paused ticks, the break flip with the session-count bump, the flip back, and the display helpers. Full suite after the change: 226 passed, 1 skipped, tsc clean, vite build green. On the running desk the card renders between build-deck and review-due; pressed start, the ring dropped and the pause control appeared.

## Mobile scroll fix

On phones, the Today feed had a cosmetic collision: the floating sidebar toggle (a 44px circle pinned at left 12px, bottom 12px) sits on top of the last list items when you scroll to the bottom, including the "Your chapters" heading. The fix is one line: in the sub-640px media block, .today bottom padding goes from 64px to 88px, which clears the toggle's full footprint. Verified with tsc, the full test suite, and a production build whose shipped CSS carries the new value (commit 53f8d0d).

## Session composer

The more interesting one. The candidates doc listed a "session composer" as the top build: one call that turns tonight's mistake heatmap into an ordered, time-budgeted plan. Reading the backend first paid off: /api/plan already exists in main.py, a planner in insights.py sequences due reviews, then new ideas, then CTS questions, and Today renders it. What it never looks at is the mistake heatmap. So the new card (cba064c) composes from the heatmap instead: it pulls /api/sarvam/heatmap, sorts topics worst-risk first, and gives each topic a recall, practice, teach-back rotation. Budgeting is plain integer math: each covered topic gets a slice of the total minutes, recall and practice get at least 2 minutes each, the teach-back step only appears when its slice leaves it 2 or more minutes, and minutes that do not fit become spare minutes topping up the weakest topic's first step. Minutes clamp into a 10 to 180 range. Chips for 20, 40 and 60 minutes rebuild the plan; pure frontend, keyless like the other Sarvam cards. Five tests cover the empty case, the clamp, weakest-first ordering with recall-practice-teach order intact, the minimum-step rule on small budgets, and the spare-to-top-topic rule. Full suite: 231 passed, 1 skipped, build green.

## Shipped, and what the critic caught

Both new pieces are on main. The remote had moved mid-push, so the two commits rebased clean onto the overnight shift's run-rate projector and load balancer and pushed as 53f8d0d and cba064c after tsc, the full suite and a build came back green. The critic pass ran inline (the model pool was still rate-limited, and nothing here waits on it): no blocking flaw, two minors on file. The spare-minutes caption is unreachable once steps exist, since spare folds into the first step by design, so either surface it before folding or drop the line. The composer also plans purely from heatmap risk while the existing planner prioritizes due reviews; folding due-review steps in is the v2 candidate. One gap remains: no real-screen check of the composer yet, since the sandbox browser cannot launch; the visual check lands on the live desk the way the focus timer's did.
