---
name: cloudflare-dns
description: Stage or migrate an existing DNS zone to Cloudflare, including REG.RU delegation, BIND imports, DNSSEC checks, DNS-only GitHub Pages hosting and post-cutover verification. Use for Cloudflare nameserver or proxy decisions, email setup, missing MX warnings, Email Routing, SPF, DKIM and DMARC. For standalone Pages build errors use github-pages.
---

# Cloudflare DNS

Answer in the user's language. For an audit, inspect only. Distinguish a staged zone from a delegated zone and a working HTTPS site.

## Email and domain authentication

For mail warnings or configuration, follow the [email DNS guide](references/email.md). Determine whether the domain receives, forwards or sends mail before proposing changes. For an email-only request skip the delegation workflow.

## Establish the baseline

- Match the exact domain and registrar card to the intended Cloudflare account. Check existing zones and plan before onboarding. Use the existing-domain flow. A registrar transfer changes ownership administration and needs its own request.
- When given a reference site, inspect its proxy modes read-only. Reuse the pattern with the target's own addresses, aliases and verification values. Never copy account IDs, tokens, assigned nameservers or unrelated services.
- Export or transcribe the complete authoritative inventory, including wildcard and delegated names, mail, DKIM, SPF, DMARC, CAA, verification TXT, TTL and MX priorities. A public lookup or automatic scan can miss records. Retain the old zone and exact nameservers for rollback. Check whether the provider keeps serving them after delegation changes.
- Check parent NS and DS and compare authoritative answers with two public resolvers. If DS exists, follow a coordinated [DNSSEC transition](https://developers.cloudflare.com/dns/dnssec/) before switching. A stale parent DS can cause SERVFAIL.

## Stage and compare

1. Review the [full setup procedure](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/). Use the requested plan and confirm any expense. Keep the registrar delegation unchanged during preparation.
2. Follow [BIND import requirements](https://developers.cloudflare.com/dns/manage-dns-records/how-to/import-and-export/). Use absolute names with trailing dots where needed. Exclude provider-managed apex NS and SOA. Preserve child delegations. Compare scanned rows first and avoid duplicates. Check the proxy setting on import and again on every saved row.
3. For DNS-only GitHub Pages, verify current addresses and account aliases in the [Pages guide](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site). Preserve separate docs hosting. Leave relevant rows gray. The origin still needs its own certificate. If proxying is explicitly requested, verify origin TLS for each hostname before using Full (strict). Avoid Flexible as a workaround.
4. Compare the entire staged zone by owner, type, value, priority and proxy mode. Query both nameservers assigned to this zone. Distinguish pending activation, refusal, NXDOMAIN and missing record types. Stop on unresolved discrepancies. After an uncertain write, read back before retrying.

## Switch and verify

- Present the exact old and new nameserver sets, effects on subdomains and mail, and recovery path. Obtain required cutover approval. At REG.RU use the target domain's DNS server settings for external nameservers. Adding NS rows inside the old zone does not change parent delegation.
- Verify parent delegation, Cloudflare Active status, authoritative answers, independent resolver caches and DNSSEC validation. Restore DNSSEC through a matching parent DS when applicable. Check each service and verification record against the baseline.
- Check valid HTTPS, expected page content, redirect destination with path and query preserved, and a documentation page. For Pages compare the repository domain, Pages health and certificate state separately. An accepted health check or HTTP 200 cannot establish TLS success. Use github-pages for deeper diagnostics.
- If service regresses, compare old and new answers and fix missing records within scope. For approved rollback verify that the former servers still serve the complete zone and that parent DS will match before restoring delegation. Confirm recovery after cache expiry. Keep both zones available during propagation.
