# Launch structure migration — 15 September 2026

## Scope

Started from remote `main` at `1c77520` on local branch `codex/launch-structure`. Existing untracked `AGENTS.md` was preserved. Nothing was committed, pushed, deployed or configured with a domain as part of the migration.

- Retained all 42 content pages; moved 41 to descriptive directory routes.
- Added 41 small compatibility pages at the old `.html` addresses.
- Moved 734 media/document files beneath `assets/`, using lowercase, hyphenated filenames and category folders. Exact SHA-256 values were recorded and checked; binary content is unchanged.
- Moved shared CSS and JavaScript beneath `assets/` and rewrote local references.
- Updated the optional PDF builder's file references without rebuilding its PDF.
- Preserved the original README and client-agent answers under `docs/legacy-project-notes.txt`; added a root README and a reusable local link checker.

`path-migration.json` records every former page/media location and its new location. It also records original media checksums for auditing. This map is documentation, not a runtime dependency.

## Compatibility and tradeoffs

The retained forwarding pages use an immediate HTML refresh, an ordinary fallback link, a relative canonical link and JavaScript that preserves query strings and fragment identifiers. They return an HTML response, not a server-level HTTP 301. On the eventual production host, native permanent redirects would be preferable if supported. Old fragment identifiers remain unchanged on content pages.

Existing direct links to image, video and PDF files at their former paths are not redirected. All current website references have been updated; externally shared media URLs should be checked before publication. Media aliases were not duplicated because the existing media collection is roughly 713 MiB.

The site retains one HTML file per actual page. A collection of project pages does not itself require React, a CMS or a build system. Reusable templates may reduce maintenance later, but are not required for this URL migration. Content, appearance, menus, enquiry destinations and external integrations were not deliberately redesigned.

Folder names alone provide no confidentiality. Unlinked images, drawings, DOCX files and the academic portfolio remain public if deployed. Review sensitive source material separately; this change does not approve all existing assets for publication.

## Remaining launch gates (not completed by this migration)

- Confirm a host whose terms permit the intended business use, then configure the final domain, HTTPS and preferred www/non-www redirect.
- Test the contact form and Home Brief end to end with permission, including delivery to the intended inbox and privacy information. No test enquiries were submitted.
- Review published drawings, photographs and documents for confidential or identifying details and usage rights.
- Check key journeys on mobile, page weight, accessibility and any remaining placeholder business claims.
- Add the final-domain sitemap/canonical URLs and an appropriate production 404 page once hosting is chosen.

Image/video optimization, shared templates and aesthetic refinements can be considered separately. No analytics or third-party services were added.

## Validation performed

- Before migration: 42 HTML files, 1,855 local references, zero missing paths or fragment targets.
- After migration: 83 HTML files (42 content + 41 forwarding pages), 2,019 local references, zero missing paths, case mismatches or fragment targets.
- HTTP HEAD checks passed for 685 distinct page/asset URLs at the local root and another 685 beneath a simulated `/ajjahsite/` mount.
- Compared every content page with the starting commit: no changes outside URL attributes and line-ending handling. Shared CSS and menu/theme JavaScript were moved without modification.
- Confirmed all 734 media hashes match the originals and all 31 asset path strings in the optional PDF builder resolve.
- Browser smoke checks confirmed the home page and nested timber-cabin images render; an old project URL forwarded to the clean route while retaining `?preview=1#main`.

These are migration checks, not a full launch, responsive-design or external-service audit. The current repository has mixed historical line endings; the whitespace check was run with carriage returns recognized as line endings.
