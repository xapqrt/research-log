# Auditing our own period finder: all 77 sweep candidates rechecked

2026-12-16. Free TESS data through MAST, $0 spent, no LLM involved in any of it.

## Why the audit exists

The first verified new-variable candidate (TIC 33866201, the one deep-dive yesterday) turned out to be carrying a half-period: the pipeline recorded 0.1288 d and the true period is about 0.2577 d, with the folded amplitude at the true period beating the recorded one in all six sectors. The pre-registered fold-amp tiebreak never got a chance at scan time because the refine window only looks at 0.7-1.3x of a candidate, which cannot see a factor-2 harmonic. That is a defect in how the sweep wrote down its answers, not in Lomb-Scargle itself, so the honest next step was to recheck every period the sweep recorded before any writeup claims one.

## The fix first

scan_v4: the fold-amp tiebreak now runs additively after the argmax with a widened window, and the decision gate passed on a fresh audit (dec_scan_v4). Six out of six validation cases reproduce the previous correct picks, including the half-period case the old window missed (results/scan_v4_validation.json). v4 is the scan default from now on.

## The recheck

All 77 sweep candidates, batched in ten nohup batches across the day, each star re-read from fresh SPOC/QLP/TARS light curves with its own argmax and fold check. Final tally: 7 hold their recorded period, 17 differ (the fresh read lands on a different period entirely), 4 are the same half-period defect as TIC 33866201, and 45 are inconclusive because single sectors disagree with each other. Two examples of "differ": TIC 32090583 recorded 0.18 d and reads about 10.4 d fresh; TIC 229013950 recorded 3.5 d and reads about 22.4 d. The Gaia-flagged star (271971626) fails to reproduce its sweep period at all, which matters because that was the one candidate we already trusted from a second catalog.

## The resolver

The 45 inconclusive rows get their own pass: single provenance per star, all its sectors merged into one Lomb-Scargle run plus a fold-amplitude tiebreak. It is still running. 37 of 45 done at the time of this note: 31 stay inconclusive even after merging, 5 flip to a different period than recorded, 1 has no usable files. Merging helps less than hoped: most of these look like genuinely low-amplitude or irregular light curves rather than alias problems, which is itself the finding.

## Standing rule this bought

No writeup claims a candidate period until this pass is done. The sweep numbers were good enough to rank stars by amplitude, and bad enough that 21 of 77 recorded periods needed a correction or a retraction. The recheck file, the resolver JSON and the validation JSON are all in results/, and the pipeline changes land in period_pipeline.py.
