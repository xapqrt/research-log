# Meadow-tutor: level-up card (XP and levels from review history)

Evening of Dec 27, 2026, 22:40 slot (ran late). One more judge-facing card on the Sarvam desk, built from data the app already has.

## The card

Every review the student does already earns XP in the store rules: +15 for a correct answer, and +10 more when a lapse gets re-answered correctly. Nothing ever showed that back. The new card (SarvamLevelUp, commit 9d53351) reads GET /api/sarvam/level-xp and renders the total XP, the level, and a progress bar into the next level. The bar animates over 600ms, a Trophy badge marks the level, and crossing a level line pops a "Level up!" cheer with a glow animation, tracked against the previous level in a ref so it only fires once. Like the rest of the desk, it is keyless and degrades to a short error line (aria-live polite) when the API misbehaves; the response goes through a normalizer that returns null on malformed or negative numbers.

## Backend

The XP route derives everything from the review diary on the fly: total_reviews, correct count, xp, level, xp_into_level, xp_for_next. The level curve is simple (100 XP per level) and covered by tests, including the case the rules text cares about: one correct answer followed by the "again" re-answer totals 25 XP, not 35.

## Verification

Gates: tsc clean, vitest 314 passed / 1 skipped across 83 files, vite production build green, full pytest 333 passed / 0 failed / 0 skipped on the canonical runner. Live check: booted the built app fresh, hit the API for a real response (3 reviews, 1 correct, xp 35, level 1, 35 into level), opened the page over a browser session, confirmed the card is in the rendered DOM and zero JavaScript errors, screenshot saved to /data/home/ops/lvup_fb.png. One honest miss against the plan: the idea had a confetti burst on level-up; what shipped is the glow cheer instead, and the live check ran on a fresh server rather than the standing desk. Both are recorded in the run log.
