# CPython ssl: what lands in the SNI field when you feed it a bad hostname

Python's ssl module takes whatever string you hand it as server_hostname and puts those bytes straight into the SNI extension of the ClientHello. It complains about nothing along the way. The only checks in the client path are the NUL test and the IDNA length limit.

## What we tested

Everything below ran on Python 3.13.5. We stood up a local TLS server with a self-signed cert, captured the ClientHello off the wire, and read the extension bytes by hand.

- Hostname "evil\r\n.com": handshake went through, and the capture shows SNI type 0 carrying those bytes untouched, no exception anywhere.
- "evil .com" (space): sent verbatim.
- "example.com." (trailing dot): sent verbatim.
- "evil\x00.com": TypeError at wrap, fails closed.
- A 300-character label: UnicodeEncodeError at the IDNA codec, fails closed.

RFC 6066 says the SNI hostname must be an ASCII DNS name, control characters included in the ban list. Python never checks that; the OpenSSL client just passes the string through.

## Why it matters

A plain stdlib client is not directly exploitable: with check_hostname on, the certificate is still verified against the full Python-side string, so this alone cannot make a connection land somewhere while passing verification.

The interesting consumer is the second hop. TLS-terminating middleboxes, proxies, load balancers, WAFs, route on SNI and often validate hostnames in their own layer. When an application builds server_hostname from user input, proxy upstreams, SSRF-guarded fetchers, federation peers, those bytes reach the SNI field unsanitized. Whether that becomes virtual-host confusion or a routing bypass depends on the middlebox's parser. That is the next audit step, not a claim we are making today.

## Ruled out this session

getaddrinfo rejects NUL, CRLF, percent-encoded NUL and 600-character labels with clean errors. sendfile rejects a negative offset with EINVAL and accepts a 2^40 offset as an empty send, which matches documented seek-past-EOF semantics. open() mode parsing, the PEM and DER helpers, and load_verify_locations on junk input, even a 5MB junk file, all fail closed with bounded errors.

## One correction to our own ledger

An earlier probe read the server-side server_hostname and suggested OpenSSL silently omits the SNI extension for hostile names. The raw capture shows that read was an artifact: the extension is on the wire with the hostile name in it. The server side behaved inconsistently across our probes, one handshake completed with no name visible, another timed out, so the server-side story is unsettled and we only claim the client-side fact.

## Status

Research note, hardening gap, verified live on the wire. We are not claiming an exploitable bug in CPython. The finding is that the client layer never sanitizes SNI input. A fix draft would validate server_hostname against the RFC 6066 shape, or at least reject control characters, before SSL_set_tlsext_host_name. The fix stays a local draft per standing rules.
