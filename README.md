# AJJAH Architecture website

Plain HTML, CSS and JavaScript. No build step or package installation is needed to edit or preview the website.

## Project layout

```text
index.html                     Home page
about/index.html               /about/
services/index.html            /services/
contact/index.html             /contact/
projects/index.html            /projects/
projects/architecture/         Built-project hub and individual project folders
projects/academic/             Academic hub and individual project folders
projects/creative/             Creative hub and individual project folders
assets/css/styles.css          Shared styles
assets/js/main.js              Shared menu and theme behaviour
assets/js/legacy-redirect.js    Compatibility with former page addresses
assets/images/                 Images grouped by category
assets/videos/                 Videos grouped by category
assets/documents/              Downloadable documents
scripts/                       Optional maintenance tools; not needed by visitors
docs/                          Working notes and migration records
```

Each content page lives in its own descriptive, lowercase, hyphen-separated folder containing `index.html`. For example, `projects/architecture/transportable-timber-cabin/index.html` is served at `/projects/architecture/transportable-timber-cabin/`.

The old root-level `.html` files are small forwarding pages, not additional content to maintain. Keep them while old bookmarks or search results may still exist. Edit the corresponding folder's `index.html` instead. See [the complete path map](docs/path-migration.json).

Image categories are `architecture`, `academic`, `creative`, `branding`, `shared` (cross-category/general use), and `library` (not referenced by current HTML). Library files have been preserved, not approved for publication or deleted. Existing short asset identifiers were retained where their subjects were unclear. No image or video was recompressed in this migration.

## Local preview and checks

Open the repository folder in VS Code and choose **Open with Live Server** on the root `index.html`. Open the resulting HTTP address, typically `http://127.0.0.1:5500/`. Do not use a `file://` preview: directory-style navigation expects an HTTP server.

Keep links relative to the current page. For example, About links to `../assets/css/styles.css` and `../services/`. This supports both the existing `/ajjahsite/` project URL and a future custom domain at `/` without rewriting every link. Use trailing slashes for directory pages.

With Python 3 installed, run:

```sh
python scripts/check_site.py
```

This checks local HTML/CSS references, exact path casing and HTML fragments. It does not test external services, submitted enquiries, accessibility or image privacy. Headers and footers are still repeated in the HTML; changes to shared navigation need to be applied to every content page.

`scripts/build_bas_portfolio_pdf.py` is an optional PDF-generation tool requiring Pillow and ReportLab. Its asset references and output path have been updated; the existing downloadable PDF has not been regenerated.

## Collaboration and publication

The client's agent reports that it prepares changes in task-specific local copies and publishes through GitHub's web editor. Older task copies may be stale. Its full answers are preserved in [the historical project notes](docs/legacy-project-notes.txt); some other notes there are outdated proposals, not current instructions.

Check local changes and fetch the latest remote state before beginning work. Coordinate who is editing, and start the client's next task from the reorganized version after it is published; uploading old copies can restore obsolete paths.

Follow `AGENTS.md` for the current development and approval workflow. Changes are reviewed locally before publication. According to the client's README answers, changes reaching `main` trigger the current GitHub Pages deployment. No deployment settings were changed for this migration.

## Domain and launch follow-up

`ajjaharchitecture.co.nz` is proposed, not configured here. This source does not depend on that name. Confirm the final domain and production host before adding DNS settings, host redirects, canonical domain URLs and a sitemap.

GitHub Pages has [commercial-use restrictions](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits#prohibited-uses); do not rely on the older notes' blanket claim that it is unrestricted business hosting. Confirm hosting suitability before the business launch. These static files can be deployed to another static host without a framework conversion.

The AJJAH Home Brief is a separate externally hosted application and has not been changed. Check its end-to-end enquiry flow and privacy handling separately before launch. Every file deployed as a public static asset is public: a `library` folder or an unlinked portfolio is not access control.
