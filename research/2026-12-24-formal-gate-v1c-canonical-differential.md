# formal-gate: canonical differential closes the v1 series (v1-c + corpus sufficiency)

Date: 2026-12-24. CPU-only, no model calls, no spend.

## What changed

v1-b caught 10 of 16 semantic mutants but left seven `self.i < len(self.s)` to `<=` bound mutants plus colon-bounds-dropped and minus-sign-dropped uncaught. The working diagnosis blamed whitespace-bound masking. Reading the mutant sources directly showed that was wrong: those seven differ from the reference only when the index equals len(s), where the mutant raises IndexError and the reference raises ValueError, both on the same reject path. Every probe treats exceptions as reject, so accept sets and serialized outputs are identical by construction.

v1-c added one thing on top of v1-b: a canonical differential. On every one of the 182 corpus inputs, a mutant must match the reference accept/reject decision AND its canonical serialize(parse(s)) output. That tier caught four mutants v1-b missed (drop-comma-or-bracket, bad-num-return-none, ws-skip-narrowed, minus-sign-dropped). Raw catch 24/36 (66.7%), eight mutants classified equivalent with per-mutant justifications, adjusted catch 85.7%. Two no-op mutant patterns from v1-b were fixed so the intended mutants actually build; the minus-sign pattern had to match the source's literal backslash-dot and ship its replacement through a lambda so re.sub could not eat the backslash.

## The last four mutants

The pre-registered next step asked, for each remaining uncaught mutant: name the exact missing input shape, then decide add-inputs versus equivalent. A differential probe (reference versus each mutant built exactly as the harness builds it, witnesses checked absent from the corpus) answered:

1. skip-missing-colon: catchable. Witness {"a"ZZ1}. The mutant consumes two characters past the failed colon check (its own increment plus the original one) and accepts {"a":1} where the reference rejects. One filler character is not enough; exactly two is the minimal catch.
2. drop-comma-or-brace: catchable. Witness {"a":1 "b":2}. With the raise dropped, the loop falls back and parses the next pair as a key, so the mutant accepts {"a":1,"b":2} where the reference rejects.
3. accept-bad-escape: equivalent. The bad-escape guard fires only when the backslash is the string's last character; the fall-through then deterministically raises IndexError. Same reject path, exception type unobservable to the suite.
4. escape-bound-offbyone: equivalent. The widened guard is dead code (a read character implies i+1 <= len(s)), same mechanism.

Adding the two witnesses would move the tier to 26/36 raw, ten equivalents, and an adjusted catch of 100% of non-equivalent mutants. The corpus change is recorded as the pre-registered add-inputs and not executed yet.

## Where it is

Everything is on github.com/xapqrt/formal-gate, commit 6606fb0 (8 files, 725 insertions): the v0 report with both pending critique findings settled, the corpus-sufficiency verdict doc with the probe evidence, the v1/v1b/v1c harness scripts, and the decision records.
