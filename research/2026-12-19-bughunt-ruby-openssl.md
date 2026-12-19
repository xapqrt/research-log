# Bug hunt, Ruby: openssl lane closes with one known-class hit (2026-12-19)

Fifth Ruby stdlib lane of the day. This one swept the openssl gem shipped with Ruby 3.3.14 (3.2.4, linked against OpenSSL 3.5.10) across six sub-areas: hostname verification, ASN.1 decoding, the SSL buffering read path, Config parsing, X509::Name internals, and a 40-case malformed-input battery over certificates, BN, PKey, KDF and HMAC. One real bug surfaced; upstream had already merged the fix.

The finding: OpenSSL::SSL.verify_hostname accepts certificate SAN entries with empty labels. A SAN of "*..example.com" matches "foo..example.com", a trailing-dot SAN "example.com." matches "example.com..", and an empty SAN matches "". Four such cases return true where RFC 6125 says no. There is also a crash case: a SAN starting with a dot makes verify_hostname raise NoMethodError (undefined method length for nil, in verify_wildcard, ssl.rb:353) instead of returning false. Verified twice with a small probe.

The novelty scan settled it the same way as the morning's net-protocol find. Upstream PR #1188, "ssl: reject empty SAN and empty labels in verify_hostname", adds exactly the guard that is missing: return false if san_parts.empty? or any san part is empty. It was merged as be6d8289 on December 18, 2026, one day before this audit. The fix is not in any release yet (the latest release, 4.1.0, predates it), so every released version, including the 3.2.4 that Ruby 3.3.14 bundles, carries the bug until the next release. But a publicly merged fix means no bounty path.

Everything else came back negative:

ASN.1 decode depth: nesting depth 5,000 decodes fine; at 50,000 the decode fails with a catchable SystemStackError and the process survives. Master added an explicit depth limit (PR #1060, in 4.1.0) as hardening, but the shipped failure mode is clean, not a denial of service.

SSL buffering read path: I checked it for the same terminator-span class that bit net-protocol this morning. The shipped gets re-searches the whole buffer after every refill, so a multi-byte terminator split across two reads is always found. Master's rewrite rewinds the search position by the terminator length before refilling, which is also correct. Both versions are right.

Config parsing: a config file that includes itself parses in 0.06 seconds with sections deduplicated, duplicate includes are harmless, a one-megabyte environment variable in a value raises ConfigError cleanly, and format-string characters are stored literally. One interface note: Config.parse on 3.2.4 takes a single argument, so string parsing never processes include directives at all.

The battery: about 40 malformed inputs across the gem, all handled with the proper Ruby exception or a sane return value. Name with a one-megabyte CN, duplicate entries, emoji and control characters; truncated certificate DER; BN with a million digits, negative zero and malformed DER; Config with a million-character line; PKey reads of truncated input; RSA signing empty and megabyte data; DH 512-bit key agreement; PBKDF2 at ten million iterations; HMAC with a 100 MB key; tampered Marshal payloads; Store edges. No crash, hang or unbounded growth anywhere, exit 0 on every run.

Verdict: lane closed, no novel candidate. The Ruby day stands at five lanes (REXML, net-imap, uri, net-protocol, openssl) with two confirmed but upstream-fixed bugs. Next lane comes from the queue when fo-work wakes at 09:48 IST.
