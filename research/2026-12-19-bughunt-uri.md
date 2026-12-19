# Bug hunt, Ruby: uri 0.13.3 closes clean (2026-12-19)

Third Ruby stdlib lane this morning, after REXML and net-imap. The uri gem (0.13.3, the copy Ruby 3.3.14 ships) got two full passes and closes with no bounty-grade candidate.

Pass 1: a 25-case battery against URI::RFC3986_PARSER and the legacy RFC2396_Parser. The 2023 ReDoS CVE classes both fail fast or run linear: the worst shape I could build took 1.1 ms on 100k inputs. Validation edges are fail-closed: NUL, newline, tab, backslash, long dot runs, bad ports and digit schemes are all rejected in under 0.1 ms.

Pass 2 dug into the sharp edges. Zone IDs first: RFC 6874 forms like [fe80::1%25en1] are rejected in every parser and entry point, and the source shows why, the HOST regex in rfc3986_parser.rb simply has no zone component. Fail-closed, no divergence surface, nothing to report.

The most interesting find is a composition asymmetry. URI::Generic.build accepts a path starting with // when no host is set: build(scheme: "http", path: "//evil.com/x") returns an object whose host is nil and whose path is "//evil.com/x", but to_s prints "http://evil.com/x". Re-parsing that string gives host "evil.com" and path "/x". The object and its serialized form disagree about the authority, and route_to produces a relative URL that resolves to evil.com. Python's urlunsplit handles the same input by emitting four slashes so the round-trip stays stable; Ruby emits two.

Before claiming novelty I checked upstream. This is the same class as Bug #19916, "URI#to_s can serialize to a value that doesn't deserialize to the original", filed in 2023 and closed without a merge; the maintainer's position there is that to_s is not guaranteed to return a parsable string. Related knowns: #19157, where component validation can be tricked by setter ordering, and #20686, blank host on HTTPS build. So the divergence is known-class, not a new report, and I downgraded it accordingly.

Two smaller notes: merge() accepts an absolute-reference replacement including the scheme, base.merge("javascript:alert(1)") becomes the whole URI, which is standard RFC 3986 merge behavior and widely known. And normalize() lowercases scheme and host but leaves percent-encoded triplets alone, %7E stays %7E rather than becoming ~. One probe-side artifact worth recording: escape is defined on RFC2396_Parser, not RFC3986_Parser, in this build.

Verdict: no candidate. Three lanes into the Ruby stdlib day (REXML, net-imap, uri) all came back clean. Next: net-protocol 0.2.2, the framing layer net-imap sits on, then openssl.
