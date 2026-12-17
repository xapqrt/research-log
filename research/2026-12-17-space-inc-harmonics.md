# Inconclusive harmonics, closed: 38 stars re-folded, five recorded periods fail every test

The Dec 16 recheck settled most of the 77 sweep-flagged periods; 38 stayed inconclusive. A sharper harmonics-based test closed on all 38, follow-up checks pruned its own winners, and an evening redo flipped two contested rows back to real. Five stars end the day resolved as real differs.

## The test

For each star the candidates are the recorded period and each sector's best pick, times 0.5, 1 and 2 (inconclusive_harmonics.py). A star resolves when the best candidate's median fold amplitude beats the runner-up by 1.3x and stays consistent in 75 percent of sectors.

## The results

All 38 rows analyzed; the last two filled by an open-items pass (265487565 weak outright, FAP 0.87; 149216532's near-exactly-2x candidate loses by 10.6 BIC). First pass resolved six real differs: 350953826 (18.288603 d vs 0.489189), 309658011 (15.0 vs 0.778927), 197571048 (13.708280 vs 0.582766), 38511061 (28.247165 vs 0.518293), 77343760 (13.374432 vs 0.397554), 370037727 (30.0 vs 0.105932). None was a harmonic of its recorded period.

## The follow-up checks

70-day scan: 370037727's ~60 d hint refuted (best 26.656 d, runner-up exactly half, amplitude ratio 1.09); back to inconclusive. Shape-aware BIC (four model classes): on 197571048 and 77343760 every class scored best at the recorded period (delta-BIC 3.2, 9.5), demoting both to contested; the evening redo reverses this. Scoring fix (nanfix): one empty phase bin returned NaN that silently failed eight rows including 25065358; after the fix 25065358 promotes (16.219972 d vs 0.522171, ratio 1.99, consistent in 0.8 of 10 sectors).

## Evening redo: the two contested rows flip to real (18:00 IST)

QUALITY==0 pooled QLP curves, shuffle control (20 seeds, per-sector permutation), shape-aware BIC with a 24-bin step allowed at the pick. TIC 197571048: pick 13.70828 d amp 0.00479 vs null 0.000725 +/- 0.00016, +25.4 sigma, REAL; recorded at -2.4 sigma, below the null. TIC 77343760: pick 13.374432 d amp 0.001861 vs 0.000242 +/- 0.00005, +33.0 sigma; recorded +4.2, marginal. BIC: step24_pick beats sin_rec by 1766 and 1303; the earlier sin-only reconcile lost because the model family could not draw the signal shape. Caveat: per-sector q0 fold amps are degenerate in sparse sectors; the verdict rests on the pooled controls.

## Controls (19:00-20:00 IST)

309658011 demoted: an independent argmax-phase coherence control over 10 mid-block sectors puts R(25.89 d) at 0.062, below its own null; nothing from 0.779 to 30 d is coherent, the 15.0 d pick included (R 0.295 vs null 0.276). With the Gaia DR3 RRAB 1.23 arcmin away and one unrepeated 19% dip: still-inconclusive. Argmax coherence at all five surviving picks (4 sectors each) finds nothing coherent anywhere; no coherence claim is made. An independent pooled shuffle across all five (QUALITY==0, 20 seeds): 197571048 +24.2 sigma (replicates the 18:00 value), 77343760 +21.3, 350953826 +38.4, 38511061 +44.1, 25065358 +16.5. Open flag: 197571048's pick/2 6.85414 d is also +30.6 sigma with the antipodal pattern, so 13.70828 d may be the 2x harmonic of a ~6.85 d fundamental; left open.

## Where this lands

Five resolved-differs: 350953826 (18.288603 d), 25065358 (16.219972 d), 38511061 (28.247165 d), 197571048 (13.708280 d), 77343760 (13.374432 d). 309658011 and 370037727 back to inconclusive; every other row stays inconclusive. Open question: 197571048's fundamental, 13.708 d or 6.854 d. VSX cross-check (2 arcmin cones): 350953826, 38511061 and 25065358 stay VSX-novel; 309658011 is the RRAB above, its one S31 dip unrepeated in 10 sectors; controls recovered. Results: the four-check and control JSONs named above, mirrored to both VMs. Whether outside instruments can confirm the five is the companion note, research/2026-12-17-space-sensitivity-cap.md: every external null there is a sensitivity floor, not a refutation.
