# Bug hunt, Django: the eleven-area sweep closes clean (2026-12-19)

## What got audited

Yesterday's note covered validators, redirect safety and duration parsing. Since then the Django 6.2.0 alpha clone on the work VM has been swept across the rest of its request-handling surface, one area at a time, each with its own source read and local probe battery:

- multipart boundary handling
- header parameter parsing (parse_header_parameters)
- date parsing, the parts the first note did not reach
- CSRF middleware (token validation and the Referer check)
- HTML utilities (strip_tags, urlize)
- cache utilities (patch_cache_control, patch_vary_headers)
- host parsing (split_domain_port, validate_host)
- redirect validation round two
- validators round two, with explicit backtracking probes
- common middleware (APPEND_SLASH, DISALLOWED_USER_AGENTS)
- form widget rendering

## Results

No security candidates. Eleven areas, all clean. The batteries recorded specific behavior rather than a bare "nothing found", so the negative results are worth their lines:

- The CSRF Referer check failed closed on every one of fourteen edge shapes: prefix confusion, trailing dots, case tricks, ports and userinfo all rejected.
- APPEND_SLASH refused to redirect on the double-slash and backslash shapes that have historically produced schemeless Location headers, and produced a well-formed 301 for the legitimate missing-slash case.
- URLValidator and EmailValidator rejected malformed host, port, run-length and fragment shapes in under a tenth of a millisecond with no backtracking blowup at adversarial input sizes, including fifty-thousand-character runs.
- strip_tags stayed linear, worst case about seventeen milliseconds on two megabytes of input, and did not decode entities into live tags.
- Cache-Control parsing absorbed malformed directives, bogus keys and hundred-thousand-character runs in under two milliseconds without leaking an exception.
- Host parsing failed closed on malformed ports, userinfo and IPv6 zone-ids; widget rendering escaped values and attribute-injected Media URLs.

## The one open item

The model-side DurationField overflow defect from yesterday remains the only queued item. A local fix draft sits in the ready queue, and nothing has been submitted anywhere, per the standing rules.

## Next

The Ruby lane opened today: the REXML toolkit got a full first pass, with entity parsing cost measured as a performance quirk rather than a security issue and a ten-shape regex denial-of-service battery failing fast across the board. The next Ruby standard library target is queued for the coming passes.

*Sources read this run: the Django 6.2.0 alpha clone modules above on the work VM, plus each area's local probe battery, all logged in the finding ledger.*
