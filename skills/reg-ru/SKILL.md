---
name: reg-ru
description: Use for REG.RU registrar operations such as inspecting a domain card, editing its hosted zone, changing or restoring delegation, checking parent DS, and resolving uncertain saves. A registrar mention alone is insufficient. Leave GitHub Pages record selection to github-pages and Cloudflare migration planning to cloudflare-dns unless the user also requests registrar steps.
---

# REG.RU domain operations

Respond in the user's language. For advice or troubleshooting, inspect without changing settings. Use a provider-specific skill only when the requested work involves that provider. A DS lookup alone does not identify a provider.

## Delegation decisions, including short advice

For every switch or rollback, explicitly address the **parent DS record** in the answer, even when giving advice only. A generic DNSSEC reminder is insufficient. Report DS as present, absent with evidence, or unknown. If present, verify compatibility with the destination signing keys and plan the DNSSEC transition before changing NS. If unknown, explain what to check and withhold a readiness verdict. Never assume a timeout or SERVFAIL means no DS. See [DNSSEC troubleshooting](https://developers.cloudflare.com/dns/dnssec/troubleshooting/).

Before recommending a cutover, compare the current parent NS and proposed set, destination authority, web aliases, mail (MX, SPF, DKIM and DMARC), verification records and child delegations against the source inventory. State missing evidence and how to restore the previous zone and delegation. For an explanation based on supplied facts, list checks without performing them.

## Read-only comparison

Use [check_dns.py](scripts/check_dns.py) with Python 3 and BIND dig for requested live checks only. Supply two trusted recursive resolver IPs and the exact domain. Replace these documentation addresses. Add each relevant alias or mail owner separately.

```sh
python3 scripts/check_dns.py example.org --resolver 192.0.2.1 --resolver 192.0.2.2 --owner www.example.org --owner _dmarc.example.org
```

The JSON compares observed record sets and DNSSEC signals. Exit 0 means matching observations, 1 means differences, and 2 means incomplete evidence or invalid input. Keep TXT values private. Recursive answers can be cached. Verify delegation and DS directly with the parent authority before acting. The AD flag reports the resolver's view. The script does not independently validate signatures, enumerate a zone or prove readiness.

## Identify the operation

- Match the user-supplied domain to the heading on the domain card. Watch for lookalike domains and account changes. A numeric card URL alone does not establish the target. Avoid bulk selection.
- Open the [registrar's nameserver instructions](https://help.reg.ru/support/dns-servery-i-nastroyka-zony/rabota-s-dns-serverami/kak-propisat-dns-dlya-domena-v-lichnom-kabinete-reg-ru) and compare the current panel labels. Under Management, open DNS servers and zone management. Several Edit buttons may be visible. Use the one adjacent to the current nameservers for delegation.
- Check parent NS and DS and identify the authoritative DNS host. If DNS is external, edit records at that host. For registrar-hosted records, review [zone editing](https://help.reg.ru/support/dns-servery-i-nastroyka-zony/nastroyka-resursnykh-zapisey-dns/nastroyka-resursnykh-zapisey-v-lichnom-kabinete). Record changes, delegation changes and registrar transfers are different operations.

## Resource records

For mail setup check the authoritative zone first. If Cloudflare serves the domain, use $cloudflare-dns for the email records. When REG.RU serves it, apply the same mail-provider checks in the registrar editor. A missing MX warning alone does not justify switching nameservers.

Compare exact owner, type, value, priority and TTL. Verify how the editor expands relative names, the apex marker and trailing dots. Preserve multi-value sets and unrelated verification, mail and child delegation records. Stop on a conflicting CNAME rather than deleting records to accommodate it. After authorized edits, read back the table and compare authoritative answers. Keep zone exports private.

## Delegation

1. Save the original NS set and zone inventory. Verify the destination panel holds every required record and that each new nameserver belongs to this domain. Check parent DS and coordinate DNSSEC before switching. A stale DS can break resolution. Confirm whether the previous host retains its zone after delegation changes.
2. Query each new server directly. For example, run `dig @ns1.example.net example.org SOA +norecurse` with the actual pair and domain. Check the AA flag and SOA owner. If the network substitutes synthetic IPs or returns identical cached responses for different targets, disclose the limitation and seek independent verification. Public recursive answers only show current delegation and cache state.
3. Present the exact old and new sets, consequences for all subdomains and mail, any verification gap and rollback path. Obtain required action-time confirmation before switching. For external service names select the custom nameserver list. Use bare hostnames without spaces, protocols or paths. Leave glue IPs empty for out-of-bailiwick servers. Do not mix the old and new sets or add apex NS rows in the resource editor.
4. Recheck the target and both values before submitting. Read any retention or deletion warning. Pause on newly disclosed risks. If the outcome is uncertain, reopen the domain card and inspect pending operations before retrying. In the answer, distinguish the panel’s saved or pending request, the delegation published by the parent and potentially cached recursive answers. A cached result cannot tell you whether Save succeeded.
5. Verify the saved set, parent delegation, destination activation, DNS answers through independent resolvers, DNSSEC state and the affected services separately. Report unresolved propagation explicitly. Never infer HTTPS success from the registrar save screen.

For an approved rollback, confirm the prior zone is intact or reconstruct it from the saved inventory before restoring the original delegation. Check DS compatibility first. Keep both zones available during cache expiry when supported. Verify service recovery.
