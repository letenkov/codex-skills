# Email DNS decisions

Use this guide for missing MX warnings, spoofing protection, forwarding and mailbox setup. An email recommendation alone does not diagnose pending delegation or a web certificate failure. A request to explain or create a skill leaves live DNS untouched.

## Inspect first

Identify the domain and authoritative provider. During migration compare the saved zone, target dashboard, parent NS and live answers. Mark pending records separately. If a mail change is urgent, plan for both zones and verify each authorized edit. Do not mix in a delegation or website change.

Confirm intended recipients, sending services and subdomains, including forms, support systems, transactional mail and newsletters. Never infer no mail from a missing MX. Without MX, SMTP can fall back to address records. DKIM requires a known selector from the provider or an authorized message header. Report unknown selectors as unverified. Keep private keys, mailbox contents and credentials out of evidence.

```sh
domain=example.org
dig +short "$domain" NS
dig +short "$domain" MX
dig +short "$domain" TXT
dig +short "_dmarc.$domain" TXT
# Replace selector with a confirmed value.
dig +short "selector._domainkey.$domain" CNAME
dig +short "selector._domainkey.$domain" TXT
```

Before changes show the exact owners, record types, priorities, values, TTLs and impact on delivery. Retain the prior set for rollback. Obtain applicable DNS approval. Avoid changes solely to dismiss a dashboard warning.

## Choose the intended service

### No inbound or outbound mail

Only after confirming no legitimate senders, recipients or inherited subdomain senders, propose these values for a domain such as example.org. Check provider support for the root target.

| Owner | Type | Priority | Value |
| --- | --- | --- | --- |
| @ | MX | 0 | `.` |
| @ | TXT | — | `v=spf1 -all` |
| _dmarc | TXT | — | `v=DMARC1; p=reject` |

[Null MX](https://www.rfc-editor.org/rfc/rfc7505.html) must be the sole MX. Keep the final dot. Never point it at a website. Do not invent DKIM keys for inactive senders. An inherited DMARC policy can reject legitimate subdomain mail. Review [non-sending domain guidance](https://www.gov.uk/guidance/protect-domains-that-dont-send-email) before enforcement. Replace these restrictions before starting mail service.

### Incoming forwarding

Confirm the specific alias and destination. For [Cloudflare Email Routing](https://developers.cloudflare.com/email-service/get-started/route-emails/) verify the destination and review the current dashboard's required DNS records. Verification can send an email. Confirm authority for that action and for forwarding future messages to the chosen mailbox. Keep catch-all disabled unless requested. Stop on existing MX conflicts and plan a coordinated migration. Forwarding alone does not configure outbound mail as the alias.

### Hosted mailboxes or outbound services

Use exact values from the chosen provider for that domain. Preserve MX priorities and any provider-required verification TXT. Keep mail hosts and DKIM aliases DNS only. Use the provider's public DKIM key or CNAME for each selector. Never place TXT and CNAME at the same owner. Keep unrelated TXT records. Combine authorized senders in one SPF policy per owner, respecting the [SPF lookup limit](https://www.rfc-editor.org/rfc/rfc7208.html#section-4.6.4). Avoid duplicate DMARC records.

Check SPF or DKIM alignment with the visible From domain for all legitimate streams. For new active deployments monitor before enforcing quarantine or reject. Preserve existing stronger policies unless a change is approved. Use only approved reporting destinations. Consult [Cloudflare email DNS instructions](https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/).

## Verify and recover

Read the saved values back. Check authoritative and independent public answers, TTLs, TXT chunk joining, MX host resolution and DKIM CNAME targets. If authorized, verify receipt from a separate sender and outbound Authentication-Results for SPF, DKIM and DMARC. Do not send test messages without permission. Report DNS, forwarding, delivery and authentication separately. On regression restore the approved prior set, verify again after cache expiry and keep the previous mail service available through migration.
