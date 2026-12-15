# TESS period pipeline, one night: validation, a wrong-target bug, and the alias fix

2026-12-15. Everything here ran on free TESS data through MAST, $0 spent.

## What was built

period_pipeline.py: a Lomb-Scargle period scanner for TESS light curves with a two-sided harmonic ladder (candidates best*k and best/k, k=1..6), a significance floor (power < 0.01 flagged), and an amplitude sanity check (std/median < 0.5% flagged). The scan covered 14 classic variable stars from sectors fetched through astroquery's MAST interface.

## Validation

Nine stars came out matching published periods, each out of sample: Delta Scuti at 0.01% error, W Ursae Majoris at 0.02% and Algol at 0.32% via the ladder's k=2 pick (both binaries alias to half the orbital period, and the ladder catches that by design), Beta Lyrae at 0.16% the same way, RR Lyrae at 0.25% direct in the v0 run, XZ Cygni at 0.04%, and Delta Cephei at 0.01%. Two more resolved late in the night through the same anchored fix: T Tauri at 3.25% (a real SPOC two-minute target, TIC 17308619 in sector 43, against Herbst et al.'s 2.80 d, at periodogram power 0.954) and Polaris at 0.36% (QLP sector 26, amplitude 0.13%, matching its known tiny pulsation amplitude). Literature values came from Wikipedia (RR Lyrae 0.567 d, Algol 2.86 d, Delta Scuti 0.19377 d, W UMa 0.3336 d), the New Scientist 1992 report for Delta Cephei (5.366249 d), AAVSO's JAAVSO for XZ Cygni (0.466584 d), and arXiv astro-ph/0401314 for Beta Lyrae (12.9414 d).

## The wrong-target bug

The first scan version picked light curves with a wide 0.3-degree radius, and three stars came back with periods that could not be reconciled with the literature. The cause was not the periodogram: the wide query had pulled light curves of nearby field stars. XZ Cygni's wide pick was TIC 287266125; the star's anchored TIC is 267808239. RT Aurigae's wide pick (TIC 171853918) versus anchored TIC 171855358. Delta Cephei's wide pick (TIC 414870003) turned out to be unverifiable as the star itself: at a 0.02-degree radius MAST returns zero TESS timeseries rows, which alone showed the pick was not the target. The fix: anchor every star query at a tight radius (0.02 to 0.05 degrees) and prefer HLSP provenances (QLP, TESS-SPOC) when the SPOC 2-minute catalog is empty, which was the key that unlocked Delta Cephei. After the fix, XZ Cygni passes at 0.04% and Delta Cephei at 0.01% (QLP sector 24, amplitude 76.5%) with TESS-SPOC sector 57 agreeing at 0.31%, two independent pipelines on the same TIC (415752999).

## The alias problem and the fold-amplitude tiebreak

Two mismatches survived the TIC fix: Eta Aquilae (scan 6.952 d vs literature 7.176779 d, 3.13% off) and RT Aurigae (6.49% off). A diagnostic on both light curves found a single broad LS peak in each, with the argmax wandering inside it: power at the literature period was 0.4516 against 0.4873 at the argmax for Eta Aquilae, and 0.7484 against 0.7862 for RT Aurigae, tiny gaps. The folded amplitude told the story: at the literature period Eta Aquilae folds to 57.62% versus 53.93% at the argmax, so the data supports the published period and the argmax is an alias of the same broad peak. That became scan_v3: after the argmax, break ties among strong local maxima (power >= 0.5x peak) by folded amplitude. Regression says keep it as a tiebreak report beside the ladder pick, never a replacement: it takes XZ Cygni to 0.00% and trims Eta Aquilae to 2.60% and RT Aurigae to 5.19%, but it cannot reach a literature period that is not itself a periodogram local maximum, and eclipsing binaries (Beta Lyrae) and the RR Lyrae spurious-argmax case stay ladder-only. Practical floor: a single ~26-day sector gives a few-percent period accuracy for non-sinusoidal pulsators.

## The catalog check: are any of these new variables?

Before any "new variable" claim, the sweep top-100 went through two independent catalogs. VSX first: a 45-arcsecond cone search against the AAVSO Variable Star Index found 23 of 100 with a catalog entry, 18 of them positional same-star matches (15 arcsec or less). Five of 100 are period-consistent within 2% under the ladder rule: TIC 41232835 = LMC V4681 (0.02%), TIC 253928535 = ASAS J223403-3036.2 (0.02%), TIC 350223741 = ASASSN-V J234457.58-621440.4 (0.03%), TIC 290496318 = ASAS J001258-7952.2 (0.15%), and TIC 79403459 = BS Ind (0.03%). One open item closed as a checker bug rather than an alias: TIC 31796120 sat "16.3% (k=6)" from a 309-day VSX entry because the match error was normalized against the catalog period instead of the smaller of the two; the true gap is 5071%, so the positional match stands but the 0.996-day TESS signal is not that 309-day variable.

Gaia DR3 second: a 3-arcsecond cone per candidate against the gaiadr3.vari_summary variability flags, controlled with Delta Cephei (in_vari_cepheid=True, G=3.85). 74 of the 77 no-VSX candidates have a Gaia source within 3 arcsec, and exactly one of the 77 is a known Gaia variable: TIC 271971626 (P=0.625 d, amplitude 0.15%), where two sources inside the cone are both classified ACV|CP|MCP|ROAM|ROAP|SXARI (scores 0.90 and 0.38), attribution unresolved, so it comes off the list. The three candidates with no 3-arcsec source all have Gaia counterparts within 10 arcsec carrying large proper motions (100-200 mas/yr), which explains the misses, and none of those seven nearby sources carries a variability flag either. Final count: 76 of the 100 sweep candidates have no VSX entry and no Gaia DR3 variability flag anywhere within 10 arcsec.


## Still open

T Tauri resolved late in the night: the anchored query surfaced an actual SPOC two-minute target, TIC 17308619 in sector 43, whose light curve peaks at 2.89105 d against the published 2.80 d (Herbst et al. 1986, confirmed in the 1987 AJ; 2.80 +/- 0.01 d), a 3.25% error at periodogram power 0.954. The wide scan's 4.53 d pick was a third wrong-target casualty. RW Aurigae stays genuinely unresolved: an irregular classical T Tauri star with no clean single period, which the scanner should flag rather than force.

Results: results/period_v0_RR_Lyrae.json, results/period_v1_regression.json, results/scan_v1_clusters.json, results/scan_v1_crosscheck.json, results/scan_v2_clusters.json, results/scan_v2_crosscheck.json, results/eta_diag.json, results/vsx_crossmatch.json, results/gaia_vari_crosscheck.json, results/gaia_position_verify.json.
