---
name: github-branding
description: Prepare, apply or verify a GitHub organization avatar or profile README, repository Social preview, branded README banners and matching project favicons. Use for repository identity kits, localized covers, logo placement and missing link previews. Skip general README copy edits, GitHub Pages deployment, issue boards and social post publishing.
---

# GitHub branding

Answer in the user's language. Use the requested scope. If someone asks where an image appears, explain the surface first. Inspect only relevant settings and assets. Reuse an approved design and preserve unrelated files.

## Identify the surface

| Surface | What to check |
| --- | --- |
| Organization avatar | The owner profile image, distinct from a repository setting. Verify the public avatar at small sizes and with a circular crop. |
| Repository Social preview | The image advertised to services that unfurl repository links. A successful upload does not insert a banner in the README. |
| README banner | Markdown in each requested README. Confirm the image resolves from each file's directory. |
| Website favicon | Icon links in the served HTML and actual responses from the app, demo or static host. These do not change GitHub's own browser tab icon. |

Confirm the exact account, owner/repository, visibility and branch before external changes. Keep local editing, commits, pushes, profile uploads and site deployment within the user's authorization. Respect existing preview gates. Do not send test posts to external services without approval.

## Review localized READMEs

- Inventory each file before comparing languages. When a block is explicitly shared, count every image in every named file. Never assign badges to files based on language or link destination. If a combined list has no file mapping, report the ambiguity.
- Separate banners, navigation badges and other images. For linked images, distinguish the image source and alt text from the surrounding link target. Resolve both paths relative to the containing file and preserve filename case. Count repeated placements separately from unique assets.
- State what the evidence covers. An excerpt can establish placement but cannot prove a successful fetch. Matching social metadata identifies the advertised URL. If the image request fails, report the response and leave visual identity unverified.

## Prepare only requested assets

- Keep an editable master. Use a simple symbol without a wordmark for small icons. Check light and dark backgrounds, edge padding, contrast and recognizability at 16 and 32 pixels.
- For an avatar, export a full square with centered artwork and space around it. Inspect the square and circular crops before selecting a file.
- For a repository card, use a 1280 × 640 PNG under 1 MB by default. Check [GitHub's current upload guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview) before uploading. Keep essential text away from edges. Verify product claims against the repository. Do not imply a release or hosted service from a local prototype.
- For web icons, use a scalable SVG, a multi-size ICO fallback and an opaque home screen PNG when supported. Verify dimensions, transparent corners, file types and the contents of any delivery archive. Scope changes to the intended site. Check root and subpath builds when applicable.
- For a public README, use a reviewed public asset or an approved, self-contained local copy. Do not depend on private raw links, signed URLs, machine paths or a sibling checkout. Check metadata for sensitive data. Compare hashes if the exact uploaded image is requested. Different bytes alone do not prove a visual mismatch after re-encoding.
- Keep existing headings, badges, language navigation and anchors. Use localized descriptive alt text. Reuse one file when asked for the same cover. Flag embedded text in another language if localization matters. Verify filename case, ignore rules and the files that will travel with the Markdown. Check narrow screens and the rendered image, then review the diff.

## Organization profile

- For the public Overview, inspect the organization's public `.github` repository and its default branch. The file is `profile/README.md` there. A local workspace folder named `.github` or the product's README may be unrelated. Confirm the remote. If the repository is missing, distinguish preparing files from creating a public repository.
- Preserve existing content and anchors. For a new bilingual profile, give each language a short explanation, a concrete use case, current availability and public links. Keep existing translations in sync. Check which content is safe for anonymous visitors.
- For a wide cover, try 1600 × 400 with a short headline and a recognizable mark. Preview the actual README column on desktop and at phone width. If text shrinks too far, shorten or wrap it and keep the key message in Markdown. Replace a duplicate title only when approved. Provide meaningful alt text.
- After authorized publication, inspect the signed-out organization Overview itself. Verify the banner inside the rendered profile and fetch the image anonymously. A working file in the repository alone does not establish that the Overview displays it.

## Verify the published result

Use connected tools where available. If settings are missing, use authenticated GitHub CLI for read-only inspection. Replace the synthetic owner and repository below. Request only relevant fields.

```sh
gh api orgs/example-org --jq '.avatar_url'
gh api graphql -f query='{repository(owner:"example-org",name:"handbook"){usesCustomOpenGraphImage openGraphImageUrl}}'
```

For a public project, inspect the anonymous repository HTML for og:image and twitter:image and verify the actual returned image. Check the rendered README separately on the intended branch after a push. For a private repository, use authorized access and keep the result private. Never expose a credential or temporary access URL.

If GitHub serves the right image but a client shows an old one, distinguish cached previews from an incorrect repository setting. Check redirects and fetch access before recommending another upload. Report the exact file or URL for each requested surface, the checks performed, and any remaining publication or cache uncertainty.
