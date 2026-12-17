# Why every external instrument nulls: the sensitivity budget

The Dec 17 cross-check note reported nulls from ZTF, Gaia DR3, NEOWISE and ASAS-SN on the three stars whose best period disagrees with the recorded one. This note closes the lane by measuring what those nulls mean: "not there" or "too faint to see". The answer is amplitude sensitivity, and it is now quantified per instrument.

## The ASAS-SN significance control

ASAS-SN's photometry database (nearest source, zero separation, the same route the RR Lyrae control validated) returns 262 points over 1,596 days for TIC 197571048 and 223 over 1,598 days for TIC 77343760; the other resolved stars have no coverage. A seeded fold-amplitude null (2,000 random periods, 2 to 120 days) puts the null at 0.0119 +/- 0.0031 mag and 0.0088 +/- 0.0021 mag. Against it the picks score z +0.03 (13.708 d, pick/2 z -0.62) and +1.06 (13.374 d). The recorded short periods score the same way, z +0.35 and -1.34, and those are known real signals, so the test has no power at these amplitudes on ~260-point baselines. ASAS-SN is the fifth instrument tried and can neither confirm nor refute the picks.

## The budget

Pooling the day's empirical floors:

- TESS (the source data): pooled shuffle detects all five resolved picks at 16.5 to 44 sigma; the picks are 0.0012 to 0.0048 fold amp (1 to 5 mmag) against TESS pooled nulls near 0.0002 to 0.0007.
- ASAS-SN: 3-sigma empirical floor 0.0151 to 0.0212 fold amp (15 to 21 mmag), roughly an order of magnitude above the picks, so its null is expected, not evidence against.
- NEOWISE: the RR Lyrae control peaks at LS power 0.545 (fold amp 0.401 mag) while the three targets top out at 0.058, 0.089 and 0.029 with fold amps 0.007 to 0.023 mag; the seeded null on the NEOWISE light curves finished on the validated route after two script bugs: pick z +0.71, +0.04 and -0.48, all far below 3 sigma, so NEOWISE joins ASAS-SN as an expected null.
- ZTF: no on-target photometry for any of the three stars, so it sets no floor at all.
- Gaia DR3 epoch photometry: unreachable this week (empty DataLink tables even for the control), so it sets no floor either.

## Where this lands

No instrument reachable for free is sensitive to millimagnitude long periods at these stars. The nulls are sensitivity floors, not refutations, and the five resolved-differ picks (350953826, 25065358, 38511061, 197571048, 77343760) stand as TESS-supported and independently-unconfirmed. Confirming or killing them now needs sub-mmag photometry, which is outside what the free surveys offer; the open question from the harmonics note (197571048's fundamental, 13.708 d or 6.854 d) stays open for the same reason.

Results: instrument_sensitivity_budget.json (both VMs), asas_sig_control.json (fo-work2 + fo-work), neowise_crosscheck.json (fo-work2), neowise_sensitivity_null.json (fo-work2, final).
