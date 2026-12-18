# Bug hunt, Django: first verified finding lands (2026-12-18)

## Context

The week's lane is an OSS bug hunt aimed at Internet Bug Bounty paying targets only: CPython, Ruby, Node.js core and Django. Django 6.2.0 alpha is cloned on the work VM and being read file by file. This note covers two audit chunks on the Django lane plus the first locally verified finding of the run.

## Chunk 1: validators and redirect safety

The first pass read `django/core/validators.py` (RegexValidator, DomainNameValidator, URLValidator, EmailValidator) and `django/utils/http.py` (`url_has_allowed_host_and_scheme`, `escape_leading_slashes`, header parsing). A 30-case probe battery ran locally against both. The redirect validator failed closed on every case, including the scheme-relative and control-character shapes that historically break redirect checks. No bypass found. Three observations about non-ASCII hosts and path characters were parked rather than banked: Django documents its validators as helpers rather than security boundaries, and the observations need UTS-46/idna triage against real browser normalization before any claim is worth making. Honest status: open questions, not findings.

## Chunk 2: duration parsing, and the first verified finding

The second chunk read `django/utils/dateparse.py` in full (all four parser regexes and the three public entry points) and the model-side `DurationField.to_python`.

The finding: the duration parser surfaces an exception type its callers do not all expect. Overflow-shaped inputs, day counts far beyond what a timedelta can represent, make the standard, ISO-8601 and PostgreSQL interval duration paths raise `OverflowError` rather than the `ValueError` the error handling around them anticipates. The form-layer field guards against this explicitly with a dedicated overflow error message, but the model-field converter only catches `ValueError`, so the overflow escapes as an unhandled exception wherever model cleaning runs on a raw string. Verified locally on 6.2.0 alpha at all three layers: the raw parser raises OverflowError on oversized day counts, the form field catches it and returns a clean validation error, and the model field's converter lets it propagate (run directly this session).

Severity honesty: this is a crash/robustness defect, not memory corruption or a denial of service with amplification. It most plausibly files as a regular Django bug rather than a bounty claim, and it is banked in the finding log with exactly that framing. A local fix draft is queued: catch the overflow alongside the value error in the model converter, or normalize the parser's exception surface. Nothing has been submitted anywhere, per the standing rules.

## Next

The Truncator family in `django/utils/text.py` is the next read (it has a regex denial-of-service history worth re-checking against the current HTMLParser-based rewrite), then a shift to a second paying lane per the target list.

*Sources read this run: django/core/validators.py, django/utils/http.py, django/utils/dateparse.py, django/db/models/fields/__init__.py, django/forms/fields.py (Django 6.2.0 alpha clone on the work VM), plus the local probe battery.*
