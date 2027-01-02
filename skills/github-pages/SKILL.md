---
name: github-pages
description: Configure or troubleshoot GitHub Pages for static sites, including branch publishing, Actions deployments, custom domains, registrar DNS, HTTPS and broken project paths. Use for Pages setup, migration, preview or deployment verification. Skip unrelated DNS work, GitHub Projects boards, package releases and standalone copy edits.
---

# GitHub Pages

Respond in the user's language. Reuse known repository and domain choices. For a narrow question, answer the relevant part directly. For a review or a request for registrar fields, stay read-only. Distinguish a local preview, a pushed workflow, a successful deployment and a verified public site.

## Establish the target

Identify the owner, repository, intended hostname, base path and branch. Check repository instructions, local changes, remotes, build scripts and existing workflows. Preserve unrelated work. If the apex hosts another service, keep that service and its www alias independent from a docs subdomain.

Prefer the connected GitHub tools. If Pages details are missing, use authenticated GitHub CLI when available. For example, set repo to the verified owner/name and inspect only relevant fields.

```sh
repo=example-org/handbook
gh api "repos/$repo/pages" --jq '{html_url,build_type,source,cname,https_enforced,status}'
gh api "repos/$repo/deployments?environment=github-pages&per_page=5" --jq '.[] | [.id,.sha,.created_at]'
gh run list -R "$repo" --limit 5 --json workflowName,headSha,status,conclusion,url
```

Check the actual environment name. A deployment record can be pending or failed. Inspect its latest status and job logs. A 404 from an authenticated API can mean insufficient access. Verify identity and permissions before concluding Pages is disabled. Never print tokens or dump environment variables.

## Select the publishing source

- Retain the current [publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) when it fits. Branch publishing serves a selected branch at its root or /docs. Check the entry file, generated assets and Jekyll processing.
- For a custom build, inspect the lockfile, toolchain, build command and actual static output. Pages cannot run a persistent application server or database. Keep backend deployment separate.
- Derive the base path from the effective URL. A default project site usually needs /handbook/ while an owner site or a dedicated custom hostname generally uses /. Check inherited domains and existing redirects. Test every supported base independently and package the intended build last or isolate outputs.
- For domains, certificate issues, DNS errors or registrar instructions, read [Domain setup and diagnosis](references/domains.md).

## Prepare and test Actions

Follow the current [Pages workflow guide](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages). Check action releases and repository pinning conventions. Reuse CI checks and avoid duplicate deploy triggers.

1. Build with read-only repository access. Use the project's reproducible install command. Test a clean build and preview its static output. Check direct navigation, assets, internal links, search, mobile layout, locale switching and the missing-page response as applicable.
2. Inspect the output tree and search index for unexpected content, secrets and private documents. Include only the reviewed static directory with an entry page at its root. Reject symlinks and hard links. Use actions/upload-pages-artifact. Never upload the checkout as a shortcut.
3. Make the deploy job depend on passing checks and the intended artifact. Restrict it to the approved repository and trusted ref. Keep pull requests build-only. Use the intended Pages environment and deployment branch policy. Grant pages write and id-token write only to the deploy job. Serialize deployments, check the target and use actions/deploy-pages. Validate workflow syntax with actionlint when available.
4. Check whether a push, merge, dispatch or rerun would immediately publish. Honor existing approval gates. When only preparation is authorized, leave deployment inactive. Show the preview, intended URL, revision and any required artifact digest before a gated publication. Use already granted approvals within their scope.

## Verify and recover

After authorized changes, re-read settings. Follow the run for the exact revision and verify the deploy job actually ran. Check the final URL without credentials for a public site. Verify TLS, expected content or a build marker, a deep link and a static asset. For access-controlled sites, verify the expected access boundary.

Report observed results, pending checks, changes made and the next concrete action. A green build, redirect or HTTP 200 alone cannot identify the deployed revision. On an uncertain write, inspect state before retrying. For a failed release, identify the previous verified source and recovery path. Preserve DNS ownership during rollback and obtain authorization for any uncovered changes.
