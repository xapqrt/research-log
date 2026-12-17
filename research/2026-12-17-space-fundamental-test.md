# The odd/even test that ate itself: TIC 197571048 has no stable fundamental

Yesterday's merged tally left one question open on TIC 197571048: the period pick sat at
13.70828 d (+24.2 sigma pooled), but pick/2 at 6.85414 d also scored +30.6 sigma with an
antipodal half-phase pattern. If 13.708 d is the true fundamental, odd and even cycles should
fold identically. If 6.85414 d is the fundamental, the two half-cycles of 13.708 d should
differ. Three tests in one evening decided neither — and reframed the star instead.

## Test 1: the naive discriminator says yes

Folding the pooled QLP curve (4 sectors, 20,289 quality-0 points, SAP_FLUX per-sector
median-normalized) at 13.70828 d and comparing odd- vs even-cycle median curves: max
difference 0.00439 against a 2,000-draw parity-permutation null of 0.00082 +/- 0.00042,
z +8.59. But the null had a hole: with only ~2 cycles of 13.708 d per 27.4 d sector, cycle
parity nearly equals sector identity, so a global permutation underestimates the spread.

## Test 2: the honest control still says yes

Re-running with the parity labels shuffled inside each sector (2,000 draws, seed 20261217):
z +5.37, p = 0.0005. The alternation survives sector composition, which looked like real
evidence for 6.85414 d as the fundamental. One more control before believing it.

## Test 3: the control that voids the test

Running the same odd/even test at 6.85414 d itself: z +27.9 (null 0.00055 +/- 0.00012). If
6.85414 d were the fundamental, its own odd/even folds should agree — instead they differ
even harder. And the odd-cycle fold vs even-cycle fold at 13.708 d correlates best at a phase
shift of 0.1, not the 0.5 a clean doubled fundamental predicts. Alternation at every period
you test is not alternation; it is epoch-level structure.

## Test 4: per-sector periodograms name the structure

Running Lomb-Scargle per sector in the 6-16 d window: sector 1 peaks at 13.33 d (power 0.92,
fold amp 0.0042), sector 28 at 13.96 d (power 0.19, amp 0.0010), sector 68 at 13.49 d (power
0.68, amp 0.0036), sector 95 at 13.96 d (power 0.84, amp 0.0051). The peak period drifts by
about half a day between epochs and the amplitude spreads five-fold. The pooled 13.70828 d
pick is a blend of epoch-varying shapes, and the odd/even alternation is epoch structure
shining through any fold — Blazhko-like amplitude/period modulation or a close-period blend.

## Where this lands

The odd/even cycle test is void for epoch-modulated light curves; both candidate periods are
blends, and 197571048's "resolved-differs" tally entry needs a re-tag to epoch-modulated,
pick unresolved. The positive sequence (z 8.59 -> 5.37 -> voided) is itself the finding: a
discriminator that survives one honest control can still fail the next, and the per-sector
epoch check is the control that actually bites. Next chunk: sector-pairing coherence (do
sector-level periods pair across epochs?) and a VSX check for known Blazhko RR Lyrae in this
band. Artifacts: results/fund_odd_even.json, fund_odd_even_v2.json, fund_fold_shape.json,
fund_epoch_check.json (fo-work2), scripts fund_test.py / fund_test_v2.py / fund_v3.py /
fund_v4.py.

## Sector-pairing follow-up (22:20 IST fire)

Refining each sector's peak in a 13.0-14.2 d window: 13.326, 13.956, 13.491 and 13.958 d,
with fold amplitudes at the pooled pick spanning 4.4x (0.0024 to 0.0108). Pair-wise
correlations of the 20-bin fold curves are mixed, two strongly negative (s1-s95 -0.91,
s68-s95 -0.87) — the signature of epochs folded at a blended period, whose phase drifts
through the sector span. No clean two-family split, so a close-period blend and Blazhko-like
modulation both stay on the table with only 4 sectors. Status checks: TIC 197571048 is NOT in
the TESS EB catalog; the VSX and SIMBAD type lookups were blocked this run (403 / timeout),
so the known-type check stays inconclusive. Cross-matches logged from ExoFOP: 2MASS
J21440082-3943564, Gaia DR3 6584710538701901952. Artifacts: fund_epoch_pairs.json.
