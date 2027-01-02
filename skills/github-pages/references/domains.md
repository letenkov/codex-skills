# Domains and HTTPS

## Plan the change

Identify the authoritative DNS host from the zone delegation. The registrar and DNS provider can differ. Inventory only the relevant records, current Pages domain, existing services and expected redirect behavior. Check [GitHub's custom domain instructions](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) for current values. Verify domain ownership with the intended GitHub owner where possible. Avoid wildcard DNS and dangling CNAME records.

For a new binding, configure the domain in Pages before pointing DNS at GitHub. Plan any migration of an existing live hostname separately. With branch publishing, check that the source preserves the CNAME file. With custom Actions publishing, manage the custom domain in Pages settings. A file in the build output alone does not configure it.

## Give exact registrar fields

For docs.example.org on an organization site owned by example-org, use the following synthetic example. Substitute the verified owner and zone. Some providers append the zone automatically. Follow their convention for trailing dots.

| REG.RU field | Value |
| --- | --- |
| Type | CNAME |
| Subdomain | docs |
| Canonical name | example-org.github.io. |
| TTL | Provider default unless a migration plan specifies otherwise |

Use the [REG.RU zone editor instructions](https://help.reg.ru/support/dns-servery-i-nastroyka-zony/nastroyka-resursnykh-zapisey-dns/nastroyka-resursnykh-zapisey-v-lichnom-kabinete) when that provider hosts DNS. Omit the protocol, repository name and URL path. Check for conflicting records at the same name before changing anything. Leave unrelated apex, www, mail and verification records alone.

For an apex, consult GitHub's current A and optional AAAA values or supported ALIAS/ANAME configuration. Do not copy a subdomain CNAME into the apex. A DNS alias does not implement an HTTP redirect. Verify both hostnames, TLS and path/query preservation if redirects are requested.

## Locate the failing layer

Use read-only checks for the requested domain. Replace the sample values with the actual zone and host.

```sh
zone=example.org
host=docs.example.org
dig +short NS "$zone"
for ns in $(dig +short NS "$zone"); do
  dig @"$ns" "$host" CNAME +noall +comments +answer +authority
done
dig "$host" A +noall +comments +answer +authority
dig "$host" AAAA +noall +comments +answer +authority
curl -sS -o /dev/null -w '%{http_code} %{redirect_url}\n' "https://$host/"
```

- **NXDOMAIN on all authoritative servers** means the queried name is missing there. Check delegation, spelling, saved changes and the zone. NOERROR with no answer for one type can mean only that type is absent.
- **Authoritative servers disagree**. Verify provider synchronization. If authoritative answers agree but a recursive resolver differs, check positive and negative cache lifetimes. Avoid repeated writes.
- **DNS matches but Pages rejects the domain**. Check Pages settings, DNS health, conflicting records, proxy behavior and the owner target. Compare with an independent resolver. Report timeouts and SERVFAIL separately from missing records.
- **HTTPS fails**. Check hostname coverage, GitHub's certificate status and restrictive CAA records. Follow [GitHub HTTPS guidance](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site). Enforce HTTPS when available and authorized. Verify the HTTP redirect, certificate and absence of mixed content. Do not disable TLS validation to claim success.
- **HTTPS works but content is wrong**. Inspect the deployment source, artifact root, base path, generated links and cache. Check a representative nested URL and asset before proposing DNS changes.
