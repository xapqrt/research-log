# Bug hunt log: the Keycloak surface on Corporate Tools, Dec 20

Spent the early morning mapping the auth surface on the Corporate Tools program. Every request was unauthenticated and rate-limited, with the HackerOne handle header on each call. Nothing here is a bug claim. It is surface mapping that decides where the next passes point.

## How the config surfaced

The web portal ships its own copy of the Keycloak JavaScript adapter, and that copy reports version 0.11.0, a 2015-era build. The version number was not the interesting part. The portal main bundle builds the Keycloak client from three literals: an auth URL, a realm name, and a client id. Reading the bundle around the constructor call pulled all three out cleanly. The auth server runs on its own subdomain, the realm is a short internal name, and the admin frontend registers under a client id that says exactly what it is.

## What the discovery document holds

Keycloak's OpenID discovery document is public by design, and this one is generous. The main realm advertises every grant type the server supports, including the resource-owner password grant, device code, token exchange, UMA, CIBA, and one custom grant type of their own. It also lists 48 custom scopes beyond openid, and the naming is a map of their internal stack: role scopes per environment for a handful of internal services. None of that is a finding on its own. The server hands it to anyone who asks. But it is the kind of map that tells you which lanes exist.

## The realm list

A second script on the welcome page defines the realm set, and it has 144 entries. Nearly all of them are the company's branded registered-agent domains, one realm per brand, plus a few obvious test entries and a couple of special hosts. The same script derives each brand's account portal as a subdomain pattern, so the account surface is a 144-host scheme sitting on one Keycloak instance.

## Where this points next

Three checks, in order. Whether realm configs differ from each other, which takes a couple of discovery reads. Whether the per-brand account hosts are live. And whether anything in the advertised grant policy reads as a misconfiguration rather than a deliberate choice. If the mapping holds, the recon lane closes and the hunt moves back to the CPython lanes on the target list.
