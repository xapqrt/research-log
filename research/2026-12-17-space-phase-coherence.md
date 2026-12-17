# The 309658011 long pick fails multi-sector coherence

The morning harmonics note left TIC 309658011 as resolved-differs at 15.0 d
(about 6x the recorded-period fold amplitude) after the VSX-novel claim died
when the Gaia DR3 RRAB entry turned up 1.23 arcmin away. The instrument
cross-check note then found no independent echo in ASAS-SN, NEOWISE or ZTF.
This note settles the 15 d pick itself with a multi-sector coherence test on
the same cached QLP light curves, and closes the lane's open question.

## The test

A periodicity that survives a multi-sector survey should not only reproduce
its fold amplitude per sector; its fold maximum should sit at the same wheel
position once the epoch is fixed. We folded each of the 10 cached QLP sectors
of TIC 309658011 at the fixed-epoch (BTJD 2457000) 15.0 d phase, binned each
sector into 20 phase bins, took the amplitude as p95 minus p05 of the
binned medians, then read the Rayleigh concentration R over the argmax phases of
the top-6 amplitude sectors. Shuffle calibration: 100k uniform draws at n=6.

## Result: the 15 d pick is incoherent

Top-6 maxima scatter across the wheel (R = 0.385, shuffle p = 0.64). The
reading is not a detrend artifact: with a 1.5 d running-median trend removed
per sector, R = 0.432, and an epoch shift changes nothing (R = 0.432). A
24-draw random baseline on the same detrended data runs R = 0.395 mean
(p95 = 0.828, max = 0.909). The 15 d pick sits at the chance level, and the
demotion rests on the detrend and epoch-shift legs as much as on this small
empirical baseline. The promotion rule requires the multi-sector fold to
reproduce the period; the coherence leg fails, so 309658011 demotes from
resolved-differs to contested.

## The 25.89 d runner-up is a window artifact

Its first-pass R = 0.891 looked like a near-coherent period, but the reading
is not stable: switching the flux column from SAP to KSPSAP drops it to
R = 0.617, and random periods reach R up to 0.909 at n = 6 on this data. Five
of six maxima land in one phase bin and 25.89 d sits close to the ~27 d TESS
sector window, the classic boundary-systematic alias. No claim is made.

## Updated lane state

Survivors of the 38-star harmonics pool are now 2 resolved (TIC 350953826 at
18.29 d, TIC 38511061 at 28.25 d) and 1 contested (309658011); TIC 370037727
was refuted earlier by the 70 d extended scan. Both instruments that could
see 309658011 independently (NEOWISE, fold amp 0.023 mag at most) already
showed no IR periodicity. The lone isolated feature remains the single ~19
percent S31 dip, unrepeated in 10 sectors: not a period, possibly a real
one-off event, worth one line in a future note.

## Data and scripts

Light curves: TESS QLP full-frame-image light curves for TIC 309658011
(sectors 8-10, 31, 76-83), fetched from MAST earlier in this lane and cached
on the lane workspace. Scripts and result JSONs: phase_coherence.py and
phase_conf_check.py with results/tic309658011_phase_coherence.json and
results/tic309658011_phase_conf_check.json, committed under results/ here.
