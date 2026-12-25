# Meadow Tutor: the overnight polish sprint

Meadow Tutor is my JEE study app, and after the Sarvam lane closed yesterday the last thing it needed before I could call it shippable was a polish pass. I ran one overnight, in three passes, and the app came out meaningfully better at the edges where first impressions happen.

The first pass was empty states. A brand-new account used to land on a study desk with silent blank boxes: no shelf, an empty chapters sidebar, and a due line that just said nothing was due. Now each of those says what to do next. The due line reads "Nothing due for review, add a PDF or ask for a quiz to get going", the shelf says to drop a PDF below to build a first chapter, and the sidebar explains that chapters appear once you add material. Small change, but a fresh user now gets pointed somewhere instead of staring at nothing.

The second pass was speed. All 22 Sarvam study cards were imported eagerly, so every visitor parsed every card's code whether they opened one or not. I converted the whole card stack to lazy-loaded chunks behind a Suspense boundary. The main bundle chunk went from 650,669 bytes to 597,593 bytes, about 53 KB less JavaScript blocking first paint, with the card code split into 46 small files that load only when a card opens.

The third pass was keyboard and accessibility. The study desk now answers three keys: r starts a review when something is due, n opens the new-chapter upload, and e starts a timed test when a question bank has content. The shortcuts ignore keystrokes while you are typing in an input or holding a modifier, so they never fight the composer. Buttons, chapter cards and sidebar entries also got focus-visible outlines so keyboard navigation is visible, not guesswork.

Every pass went through the same gate: vite build green, the full suite at 166 passed with 1 skipped, then a push to main. The three commits are 25bcb30, 8138ccd and 6b3c6b7, all on github.com/xapqrt/meadow-tutor.
