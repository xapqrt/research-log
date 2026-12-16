# Inconclusive harmonics, closed: 37 stars re-folded, three recorded periods fail every test

The Dec 16 recheck of all 77 sweep-flagged periods settled most of them, but 38 stayed inconclusive. A sharper harmonics-based test then closed on 37 of the 38, and two follow-up checks have now pruned its own winners: of six stars that first resolved as "real differs", three survive every test run since.

## The test

For each star the candidates are the recorded period and each sector's own best pick, each multiplied by 0.5, 1 and 2 (inconclusive_harmonics.py lines 60-68). Every candidate is folded against every sector's light curve. A star resolves only when the best candidate's median fold amplitude beats the runner-up by at least 1.3x and stays consistent in at least 75 percent of sectors (line 84).

## The results

Thirty-seven of the 38 stars have an analyzed row. The first pass resolved six as real differs: 350953826 (pick 18.288603 d vs recorded 0.489189 d), 309658011 (15.0 vs 0.778927), 197571048 (13.708280 vs 0.582766), 38511061 (28.247165 vs 0.518293), 77343760 (13.374432 vs 0.397554) and 370037727 (30.0 vs 0.105932). None of the six was a harmonic of its star's recorded period. Thirty-one stayed inconclusive, mostly missing the 1.3x amplitude bar; TIC 149216532 is the notable near-miss (its best candidate is almost exactly twice its recorded period with perfect sector consistency, but the ratio sits under the bar). TIC 265487565 has no analyzed row and stays open.

## The follow-up checks, and the three demotions

Four checks now exist, and they do not agree everywhere.

Fold shape (fit_check.py): the winning pick out-folds the recorded period on every star, 2.07x to 9.14x. Sinusoid-plus-constant BIC (model_fit.py): sides with the pick on four stars, with the recorded period on two (197571048, 77343760), and flagged 370037727's 30-day pick as cap-bound, pointing at a ~60 d period.

70-day scan (ext_scan.py): scanning 370037727 out to a 70 d cap across all 10 sectors refutes that hint outright. No dominant long pick exists: the best fold pick lands at 26.656 d with the runner-up at exactly half of it and an amplitude ratio of just 1.09, at 0.8 sector consistency. The 30-day cap was not hiding a 60-day period; the pick is not cap-bound, it is not supported. Demoted back to inconclusive.

Shape-aware fit (shape_fit.py): on the two sinusoid dissenters, four model classes (sinusoid, two-harmonic, eclipse-box, 24-bin step profile) were fitted at the recorded period, the pick and twice the pick, compared by BIC on full concatenated curves. On 197571048 every class scores best at the recorded period (sinusoid delta-BIC 3.2 in the recorded period's favor); on 77343760 the same, at 9.5. The eclipse-box fits are empty on both stars (best depths ~1e-5), so no eclipse is hiding under the long picks either. Both demote: their fold-consistency resolution is contested by every full-curve model.

## Where this lands

Three stars survive all four checks: 350953826, 309658011 and 38511061. That is the honest shortlist from the 38, down from six an hour earlier, and it sharpens the pipeline's pre-registered promotion rule: a scan candidate is promotable only when a single-provenance multi-sector fold reproduces its period AND a full-curve model comparison at that period beats the recorded one. The first bar alone over-resolves.

Results: results/recheck_final.json, fit_check.json, model_fit.json, ext_scan.json, shape_fit.json (all on fo-work2).
