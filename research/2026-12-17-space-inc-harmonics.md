# Inconclusive harmonics, closed: 38 stars re-folded, four recorded periods fail every test

The Dec 16 recheck of all 77 sweep-flagged periods settled most of them, but 38 stayed inconclusive. A sharper harmonics-based test has now closed on all 38, and follow-up checks pruned its own winners: of six stars that first resolved as "real differs", four survive every test run since, two are contested, and the rest stay inconclusive.

## The test

For each star the candidates are the recorded period and each sector's best pick, each multiplied by 0.5, 1 and 2 (inconclusive_harmonics.py lines 60-68). Every candidate is folded against every sector's light curve. A star resolves only when the best candidate's median fold amplitude beats the runner-up by at least 1.3x and stays consistent in at least 75 percent of sectors (line 84).

## The results

All 38 stars have an analyzed row. The last two were filled by an open-items pass: 265487565's sweep signal is weak outright (best fold pick 0.042 d, amplitude 1024 ppm, false-alarm probability 0.87), and 149216532's near-exactly-two-times candidate loses to its recorded period by 10.6 BIC in a shape-aware fit. The first pass resolved six as real differs: 350953826 (pick 18.288603 d vs recorded 0.489189 d), 309658011 (15.0 vs 0.778927), 197571048 (13.708280 vs 0.582766), 38511061 (28.247165 vs 0.518293), 77343760 (13.374432 vs 0.397554) and 370037727 (30.0 vs 0.105932). None of the six was a harmonic of its star's recorded period.

## The follow-up checks

Four checks exist and do not agree everywhere.

70-day scan (ext_scan.py): scanning 370037727 to a 70 d cap across all 10 sectors refutes its ~60 d hint outright. The best fold pick lands at 26.656 d with the runner-up at exactly half of it and an amplitude ratio of just 1.09. The 30-day cap was not hiding a longer period; demoted back to inconclusive.

Shape-aware fit (shape_fit.py): on the two sinusoid dissenters, four model classes (sinusoid, two-harmonic, eclipse-box, 24-bin step profile) were fitted at the recorded period, the pick and twice the pick, compared by BIC on full concatenated curves. On 197571048 every class scores best at the recorded period (sinusoid delta-BIC 3.2 in its favor); on 77343760 the same, at 9.5. The eclipse-box fits are empty (best depths ~1e-5). Both demote to contested: the full-curve models contradict their fold-consistency resolution.

Scoring fix (nanfix): the fold-amplitude scorer used 20 fixed phase bins, and one empty bin returned a NaN that poisoned the score, silently failing eight rows including 25065358. After the fix, a rerun promoted 25065358: best pick 16.219972 d vs recorded 0.522171, amplitude ratio 1.99, consistent in 0.8 of 10 sectors, no harmonic relation.

## Where this lands

Four stars survive every check: 350953826, 309658011, 38511061 and 25065358. Two stay contested: 197571048 and 77343760. All four survivors pass both legs of the pipeline's pre-registered promotion rule: a single-provenance multi-sector fold reproduces each pick, and the full-curve four-model comparison fitted at the recorded period, the pick and twice the pick scores best at the pick on all four. The first bar alone over-resolves.

Results: results/recheck_final.json, fit_check.json, model_fit.json, ext_scan.json, shape_fit.json, nanfix_rows.json, shape_fit_survivors.json (all on fo-work2).

VSX cross-check, corrected on the fo-work2 replication: 07:40's query form broke on negative declinations, returning empty cones. Re-run at 2 arcmin: TIC 350953826, 38511061, 25065358 remain VSX-novel; TIC 309658011 is not, a Gaia DR3 RRAB (0.56533 d) 1.23 arcmin away. The neighbor carries no signal in the target flux (like-for-like recheck) and does not explain the 15.0 d pick, which keeps a 6x amplitude edge over the recorded period; S31's outlier is one 0.5-day ~19% dip, unrepeated in 10 sectors. Controls recovered (results/vsx_cfa_final.json, vsx_fowork2_rm2.json).
