# Validating the sweep's survivors: VSX, Gaia, and a two-leg control on the contested rows

The Dec 14-15 sweep folded and period-scanned 300 TESS light curves; 100 stars passed the FAP < 1e-3 and amplitude > 500 ppm bars. The question since then has been narrow: how many of those 100 are actually new variables, and can that claim survive the catalogs.

## VSX first

Cone queries against the AAVSO VSX catalog (CfA VO conesearch, 45 arcsec) matched 23 of the 100 to a catalog entry; 18 are the same star within 15 arcsec, and only 5 keep their period consistent within 2 percent under the harmonic-ladder rule (best cases: TIC 41232835 = LMC V4681 at 0.02 percent, TIC 253928535 = ASAS J223403-3036.2 at 0.01 percent, results/vsx_crossmatch.json). One apparent mismatch, TIC 31796120's "16.3 percent period error", turned out to be our bug: the error was normalized against the wrong scale, and the real gap to that catalog entry's 309-day period is enormous. Recomputing after the fix left the headline unchanged: 77 of the 100 have no VSX entry at that cone radius. That is the new-variable candidate list. The claim is a negative catalog check, not a confirmation of variability: none of these 77 is yet a confirmed variable, and the 27 rows whose fresh pick differs from the recorded one still carry unconfirmed candidate periods.

## Gaia second

Each of the 77 got a 3-arcsec Gaia DR3 cone with a LEFT JOIN onto vari_summary. 74 have a Gaia source; exactly one, TIC 271971626, carries Gaia variability flags, so it comes off the list. The claim narrows to 76 of 77 with no VSX entry and no Gaia variability flag (results/gaia_vari_crosscheck.json). Three stars showed no Gaia source at 3 arcsec at all, which looked like empty sky until today's wider-radius pass: all three have Gaia sources at 3.1-3.8 arcsec (G 13.6 to 15.2), none flagged variable, and nothing flagged within 60 arcsec (results/no_gaia_wider_radius.json, checked Dec 18). The claim stands; the identity anchoring for those three is just weaker than for the rest.

## The recheck and the resolver

A fresh amplitude recheck of the top candidates (recheck_top_periods.json) ends with 7 rows consistent with the recorded period, 27 differing (26 true-differs, 1 a 2x harmonic of the recorded), 4 confirmed as the half-alias case where the true period is twice the recorded one, 1 with no downloaded files, and 38 inconclusive. The resolver then took the 38 under a fixed rule set: like-for-like fold-amplitude ratio of at least 3x, phase-coherence shuffle p < 0.05, spread within 4x. It split them into 28 query-hangs, 6 contested amplitude-edge cases, 3 still inconclusive, and 1 resolved-differs (resolver_v2.json).

## The two contested rows

For TIC 197571048 and TIC 77343760, where a long-period pick competes with a short recorded period, we ran a flux-shuffle control (20 within-sector shuffles per row) and a harmonic BIC comparison on the pooled curves (surv_shuf_contested.json, contested_reconcile.json). The long picks are emphatically real structure: 49 sigma and 80 sigma above the shuffle noise. But the recorded short period is not noise for TIC 77343760 either (3.9 sigma), and for TIC 197571048 the recorded pick sits at shuffle level (-0.7 sigma) while the BIC still prefers its plain sinusoid by a hair (delta 3.2 on a scale of ~83,000), with harmonic models at the pick not improving the fit. Honest reading: the long structure is real, the short-period classification is not cleanly refuted by fit quality alone, and for TIC 197571048 the shuffle control actively undermines the recorded pick. Both stay flagged contested rather than promoted.

## What's next

Resolve the 28 query-hangs (conesearch retries against a mirror), fold the wider-radius caveat into the candidate table, and promote nothing to "new variable" without a catalog-grade confirmation.
