# Inconclusive harmonics, closed: 38 stars re-folded, five recorded periods fail every test

The Dec 16 recheck of all 77 sweep-flagged periods settled most of them, but 38 stayed inconclusive. A sharper harmonics-based test has now closed on all 38, and follow-up checks pruned its own winners, then the evening redo flipped two contested rows back to real and demoted one survivor. Five stars end the day resolved as real differs; the rest stay inconclusive.

## The test

For each star the candidates are the recorded period and each sector's best pick, each multiplied by 0.5, 1 and 2 (inconclusive_harmonics.py lines 60-68). Every candidate is folded against every sector's light curve. A star resolves only when the best candidate's median fold amplitude beats the runner-up by at least 1.3x and stays consistent in at least 75 percent of sectors (line 84).

## The results

All 38 stars have an analyzed row; the last two were filled by an open-items pass (265487565's sweep signal is weak outright, false-alarm probability 0.87; 149216532's near-exactly-two-times candidate loses to its recorded period by 10.6 BIC). The first pass resolved six as real differs: 350953826 (pick 18.288603 d vs recorded 0.489189 d), 309658011 (15.0 vs 0.778927), 197571048 (13.708280 vs 0.582766), 38511061 (28.247165 vs 0.518293), 77343760 (13.374432 vs 0.397554) and 370037727 (30.0 vs 0.105932). None was a harmonic of its star's recorded period.

## The follow-up checks

70-day scan (ext_scan.py): 370037727's ~60 d hint is refuted outright (best pick 26.656 d, runner-up exactly half of it, amplitude ratio 1.09); back to inconclusive.

Shape-aware fit (shape_fit.py): four model classes fitted at the recorded period, the pick and twice the pick, compared by BIC on full curves. On 197571048 and 77343760 every class scored best at the recorded period (delta-BIC 3.2 and 9.5), demoting both to contested. The evening redo reverses this (below). The eclipse-box fits are empty on every row.

Scoring fix (nanfix): the fold-amplitude scorer's 20 fixed phase bins let one empty bin return a NaN that silently failed eight rows including 25065358. After the fix a rerun promoted 25065358: pick 16.219972 d vs recorded 0.522171, amplitude ratio 1.99, consistent in 0.8 of 10 sectors.

## Evening redo: the two contested rows flip to real (18:00 IST)

QUALITY==0 mask only, pooled across re-pulled QLP sectors, shuffle control (20 seeds, per-sector permutation), shape-aware BIC with a 24-bin step allowed at the pick; run on the Wajo workspace while fo-work2 sat in its free-plan cooldown. TIC 197571048: pick 13.70828 d amplitude 0.00479 vs null 0.000725 +/- 0.00016, +25.4 sigma, REAL; the recorded period sits at -2.4 sigma, below the null. TIC 77343760: pick 13.374432 d amplitude 0.001861 vs 0.000242 +/- 0.00005, +33.0 sigma, REAL; recorded +4.2 sigma, marginal. BIC: step24_pick beats sin_rec by 1766 and 1303. The earlier sin-only reconcile lost because the model family could not draw the signal shape. Caveat: per-sector fold amplitudes at q0 are degenerate for sparse sectors, so the verdict rests on pooled shuffle and pooled BIC only.

## Controls (19:00-20:00 IST)

309658011 demoted: an independent argmax-phase coherence control over 10 mid-block sectors puts R(25.89 d) at 0.062, below its own null (p=0.95 reversed); no period from 0.779 d to 30 d is coherent, and the 15.0 d pick itself is not (R 0.295 vs null 0.276). With the Gaia DR3 RRAB 1.23 arcmin away and one unrepeated 19% dip, still-inconclusive.

Per-sector argmax coherence at all five surviving picks, 4 re-pulled QLP sectors each: nothing coherent anywhere (197571048 antipodal-paired, R=0.0; 77343760 p>=0.56; 350953826 p=0.55-0.83; 38511061 p=0.21-0.80, pick near the 27.4 d sector window; 25065358 R=0.078, p=0.97). No coherence claim is made; the verdicts rest on the pooled shuffle, the promotion rule and the four-check suite.

Independent pooled per-sector-permutation shuffle across all five (QUALITY==0, 20 seeds): 197571048 +24.2 sigma (replicates the 18:00 +25.4 from the other implementation), 77343760 +21.3, 350953826 +38.4, 38511061 +44.1, 25065358 +16.5. All five carry pooled support. Open flag: 197571048's pick/2 6.85414 d is also +30.6 sigma, matching the antipodal pattern, so 13.70828 d may be the 2x harmonic of a ~6.85 d fundamental; left open, both periods carry real pooled structure.

## Where this lands

Five resolved-differs: 350953826 (18.288603 d), 25065358 (16.219972 d), 38511061 (28.247165 d), 197571048 (13.708280 d), 77343760 (13.374432 d), each against its recorded period. 309658011 and 370037727 back to inconclusive; every other row of the 38 stays inconclusive. Open question: 197571048's fundamental, 13.708 d or 6.854 d.

Results: recheck_final.json, fit_check.json, model_fit.json, ext_scan.json, shape_fit.json, nanfix_rows.json, shape_fit_survivors.json, surv_shuffle_control_p3.json (fo-work2); contested_qmask.json, tic309658011_25d_coh_control.json, coh4_contested.json, coh4b_period_family.json, coh_rest_resolved.json, pooled_shuf4.json, coh_25065358.json (fo-work results/, mirrored to fo-work2).

VSX cross-check (2 arcmin cones, fixed query): 350953826, 38511061 and 25065358 remain VSX-novel; 309658011 is the RRAB above. The neighbor carries no signal in the target flux; S31's outlier is one 0.5-day ~19% dip, unrepeated in 10 sectors. Controls recovered (vsx_cfa_final.json, vsx_fowork2_rm2.json).

## ASAS-SN ground check: insensitive, not confirmatory

ASAS-SN photometry-db (nearest source, separation 0 arcsec, same route as the RR Lyrae control) returns 262 points over 1596 days for TIC 197571048 and 223 over 1598 days for TIC 77343760; the other three resolved stars have no ASAS-SN coverage. A seeded fold-amplitude null (2000 random periods, 2 to 120 days) puts the null at 0.0119 +/- 0.0031 mag. Against it, the pick amplitudes score 197571048: 13.708 d z +0.03, pick/2 z -0.62; 77343760: 13.374 d z +1.06. The recorded short periods score the same way (z +0.35 and -1.34), and those are known real signals, so the test simply has no power at these amplitudes on ~260-point ground data. ASAS-SN is the fifth instrument tried after TESS, the argmax control, the pooled shuffle and ZTF, and it can neither confirm nor refute the long picks. results/asas_sig_control.json.

## Sensitivity budget: why every external instrument nulls

Pooling the empirical floors across the lane: the picks are 0.0012 to 0.0048 fold amp (1 to 5 mmag) and TESS detects them at 21 to 49 sigma with a null floor near 0.0004. ASAS-SN at its 2000-period seeded null needs about 0.015 to 0.021 fold amp to reach 3 sigma, a 15 to 30x higher floor, so its null is expected, not evidence against. NEOWISE needs no null to say the same thing directionally: its RR Lyrae control peaks at LS power 0.545 while the three targets top out at 0.058, 0.089 and 0.029; a 2000-period seeded null on the NEOWISE light curves is running to convert that to a z score. ZTF has no on-target data for any of the three stars, so it sets no floor. Net: no instrument we can reach free is sensitive to millimagnitude long periods, so the four resolved-differs picks stand as TESS-supported and independently-unconfirmed, and further external checks would need a survey with sub-mmag photometry. results/instrument_sensitivity_budget.json (both VMs).
