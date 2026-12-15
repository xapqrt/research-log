# Multi-sector period recovery: when stacking TESS sectors actually helps

## What we ran

The single-sector pipeline left each Cepheid at its own error floor, so the
follow-up question was mechanical: pull every available SPOC/QLP sector for
one star, median-normalize each segment, stagger them on a 10-day grid, and
run one Lomb-Scargle over the stitched light curve. Does the period beat the
best single sector? Three targets, three answers.

## The results

**RT Aurigae** (TIC 171855358, literature period 3.486481 d per GCVS) is the
headline. Single sectors land anywhere from 3.10% off the literature period
(the best segment) to 8.4% off, with typical sectors sitting 6-8% out.
Stitching all twelve SPOC+QLP segments puts the combined argmax at 3.50419 d,
0.508% off, with the fold-amp picker agreeing at the same value. An order-of-magnitude improvement over the typical single sector, from free MAST data.

**Eta Aquilae** (TIC 111010123, lit 7.176779 d, AAVSO JAAVSO) is the middle
case: two sectors (s54, s81), 25,486 points. Individually they read 54.77%
and 5.06% off; the combined argmax is 6.99894 d, 2.48% off. A real gain, and
a reminder of how badly a single sparse sector can mislead: s54 alone was
wrong by half the true period.

**Delta Cephei** (TIC 415752999, lit 5.366341 d, GCVS) is the honest
counterexample. QLP FFI cutouts at 30-minute cadence, seven sectors, about
33,000 points. Here the per-sector sampling was already sharp (sector 16
alone: 0.227% off), and the stitched argmax came out worse than the best
single sector (1.88% vs 0.227%). The fold-amp picker rescued the combined run
at 5.35524 d, 0.21% off. Stacking bought accuracy only through the tiebreak
step, not the periodogram itself.

## The lesson

Stacking is not uniformly magic; it buys accuracy roughly in proportion to
how starved the individual sectors were. Poor coverage per segment leaves
single-sector Lomb-Scargle aliasing against its own window, and stitching
fixes exactly that; a bright, well-sampled target like Delta Cep gains
little, and the stitched periodogram can even dilute a sharp single-sector
peak. The stitching is also fragile: a leave-one-out sweep
over RT Aur's twelve segments showed four of twelve single-segment dropouts
flip the combined argmax to an alias near 1.86-1.88 d at about 46% error, and
the fold-amp tiebreak is what carries the fit (its pick stayed within 0.5% of the literature period in three of the four big flips: 3.504193 d for QLP-44 and SPOC-45, 3.503065 d for SPOC-20; SPOC-71 picked 3.720 d, 6.7% off). Sparse QLP cutouts
added nothing on top of SPOC in two of three checks (dropping them returns
the identical combined result), though QLP-44's presence is what keeps the
RT Aur argmax from collapsing.

A control run sharpens this: the same leave-one-out sweep on Delta Cep
seven QLP FFI segments (well-sampled 30-minute data) shows no dropout
flips its argmax (worst case 4.25% off; fold picks 0.2-2.6% from
literature), so the fragility tracks how starved the individual sectors
are, not stacking itself.

## Three data-hygiene traps worth recording

The MAST obs table for RT Aurigae lists one 120 s segment labelled sector
"1751" (obs date Jan 2026), outside any sane TESS sector numbering. We
excluded it and re-ran: the SPOC-only fit agrees with it included, so the
anomaly segment is not material. Second, our own v5 run keyed downloaded
files on (TIC, sector) only, so a QLP download for a sector hit the cached
SPOC file and every segment silently duplicated; provenance-keyed filenames
(v6) fixed it. Third, QLP FFI products end in _llc.fits rather than
_lc.fits, and the obs-table route must key on target_name (there is no target_id column).

Results: results/multisector.json, results/multisector_deltacep.json,
results/multisector_rtaur_v6.json, results/loo_rtaur.json.
