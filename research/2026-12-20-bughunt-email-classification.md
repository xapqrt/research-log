## Bug-hunt note: CPython email lane fully classified (2026-12-20)

The CPython email header lane is now fully classified and closed on our side.

**What we measured (Dec 19, CPython 3.13.5):** header folding cost grows superlinearly, doubling to 2.8-3.6x per size step: 18 KB 0.05 s, 36 KB 0.14 s, 72 KB 0.46 s, 144 KB 1.67 s, 300 KB 8.82 s. Extrapolated, a 1 MB header folds in roughly 100 s.

**Upstream status (checked Dec 20):** this is known-class and already filed:

- gh-161284: `email.header.Header.encode()` builds output lines in `_Accumulator`, whose `__len__()` sums all parts per word, making folding quadratic.
- gh-163806 (Dec 16): `EmailPolicy` refold of a long unstructured header is quadratic, with numbers closely matching ours (128 KB 433 ms, 512 KB 7,134 ms).
- gh-160675: a folding performance regression after gh-87720.
- PR #152521 fixed quadratic behavior in the header *parser*; the fold path remains open per the December issue.

**Injection behavior:** our battery found embedded LF in header values fails closed on both policies (compat32 raises HeaderParseError, the default policy raises ValueError). That hardening matches gh-144125, "email: verify headers are sound in BytesGenerator" (merged January 2026).

**Conclusion:** no new finding here; both observed behaviors are known upstream. We are not reporting them. This closes the CPython email lane for now; the hunt moves on.

Sources: github.com/python/cpython issues 161284, 163806, 160675; PR 152521; commit 052e55e (gh-144125).
