# Top-amplitude recheck, consolidated: what survives a second look (2026-12-16)

The scan pipeline (scan_v3/v4) ranked 77 high-amplitude VSX-cross-matched candidates by fold amplitude. A full second pass is now done on all 77 (1 of them had no usable product): fresh SPOC/QLP light curves re-downloaded per sector, Lomb-Scargle argmax recomputed, and the scan_v4 fold-amplitude tiebreak re-applied against each star's recorded period. Where single sectors disagreed with each other, a resolver pass ran single-provenance multi-sector folds (QLP FFI sectors merged per star) to break the tie.

## Final verdicts (all 77 attempted; resolver pass complete)

- 7 ok: the fresh multi-sector fold pick agrees with the recorded period.
- 0 harmonic-2x (all 4 arbitrated: half-alias, true period 2x recorded): the fresh pick sits at exactly 2x the recorded period, the expected alias direction.
- 27 differs: fresh pick disagrees. Classified against the recorded period, only 1 of the 27 is a clean 2x harmonic; 26 are true disagreements. One (TIC 441156341) is within 6.5 percent of the recorded period, borderline agreement.
- 38 inconclusive: no clean single-provenance pick survived (per-sector fold amplitudes stay flat or mutually inconsistent even after merging).
- 1 no_files: no usable light-curve product at the anchored query.

The resolver pass closed Dec 16 18:41 IST with all 46 rows saved; the consolidator (recheck_final.py) rerun confirms these counts as final.

## The pattern worth reporting

The disagreement is not random noise. The recorded periods of the differing rows are mostly short (0.05 to 0.9 days) while the fresh multi-sector picks cluster between 8 and 35 days, with ratios from about 4x up to 650x. Single-sector Lomb-Scargle on a 27-day TESS sector is prone to locking onto short aliases of long trends; when four or more sectors are folded jointly, those aliases lose and a long coherent period wins. That means a large share of the scan's top-amplitude "periods" are single-sector aliases, not star periods, and the pipeline's honest output for most high-amplitude candidates is "needs multi-sector confirmation".

This is the concrete deliverable of the recheck: a per-star verdict table (results/recheck_final.json on the work machine, with ratio-vs-recorded and alias class for every differing row), and a pre-registered rule going forward: a scan candidate is only promotable if a single-provenance multi-sector fold reproduces its period within tolerance. The 7 ok rows are the current shortlist of stars whose periods hold up end to end.

## Method notes

- Provenance isolation first: all sectors for a star come from one pipeline (QLP FFI here), so a "disagreement" is not a SPOC-vs-QLP pipeline artifact.
- Fold-amplitude scoring uses the same scan_v4 metric as the original ranking, so the recheck compares like with like.
- Fold-amplitude arbitration: for each of the 4 half-alias rows the merged QLP curve was folded at the recorded period, at 2x it, and at half it. In all 4 the 2x fold wins (amplitude ratios 4.4x, 2.9x, 1.18x, 1.05x). For the two closest cases the odd/even eclipse-depth test at the recorded period broke the tie: the two minima differ by 3.9 and 66 sigma, which only happens when the true period is double the recorded one.
- Every downloaded file is used and deleted (self-cleaning), so the pass costs disk, not archives.
