# Param Bhatt — Engineering portfolio

A static, backend-engineering portfolio at [param-bhatt.github.io](https://param-bhatt.github.io/). It presents professional roles, selected engineering case studies, early projects, education and interests, and a public résumé.

## Architecture

The site uses semantic HTML and one shared CSS design system. Essential navigation and expandable case-study links work without JavaScript. Inter is loaded from Google Fonts with Arial/Helvetica fallbacks. GitHub Pages serves the website; there is no frontend build pipeline or application server.

- `index.html` — landing page with scoped professional achievements.
- `experience.html` — chronological experience, contributions, technologies and optional related reading.
- `case-studies/index.html` and seven detail pages — résumé-backed professional case studies.
- `projects/index.html`, `about.html`, `resume.html` — personal work, interests and public résumé.
- `css/portfolio.css` — layout, typography, colors, responsive components and focus styles.
- `images/` and `logo.png` — currently referenced visual assets.
- `documents/Param-Bhatt-Public-Resume.pdf` — public-facing résumé.
- `softwareDev.html`, `webDev.html`, `ML.html`, `others.html`, `blogs.html`, `blogs/`, and `engineering-notes/` — compatibility pages.
- `404.html`, `robots.txt`, `sitemap.xml`, `_config.yml` — routing, search metadata and publishing exclusions.
- `scripts/validate.py`, `.github/workflows/validate.yml` — dependency-free static validation.
- `docs/` — local audit, implementation plan, notes, verification ledger and final review. These files are ignored because they contain source comparisons and publication decisions.

## Local development

From the repository root, run:

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/`. Serving over HTTP allows directory URLs and the root-relative error-page links to work. The simple development server does not apply Jekyll exclusions, so keep it bound to loopback.

Run deterministic checks before publishing:

```sh
python scripts/validate.py
```

The validator covers structural markup, one primary heading and main landmark, heading levels, favicon and CSS references, image alt attributes, duplicate IDs, internal paths and fragments, redirects, excluded-file references, metadata and sitemap consistency. It does not measure visual, keyboard, external-link or real-user performance behavior. The workflow runs the same command on push and pull request.

## Content maintenance

### Add or update a case study

Use an existing `case-studies/*.html` page as a template. Set a unique title, description, canonical URL, social metadata and one primary heading. Explain personal ownership, constraints, decisions, trade-offs and measured outcomes at a publishable level. Use `../` for root assets and `index.html` for the case-study index. Add a card to the index, link from the appropriate experience section and include the canonical URL in `sitemap.xml`. Editorially distinguish platform results, team outcomes and personal contributions. Never add proprietary code, internal schemas, security configuration, customer records or unapproved financial metrics.

### Update experience or résumé

Update dates and official titles consistently in `experience.html`, homepage summaries and the public PDF. Verify numeric claims against the latest owner-provided résumé or other approved evidence. Update the local verification ledger before publishing a changed claim. Keep the public PDF path stable and validate it after replacement; keep original or sensitive résumé files outside the publishable tree.

### Images

Use personal or licensed visual assets with confirmed publication rights. Provide meaningful alt text, native dimensions and lazy loading where appropriate. Optimize image files and use exact case-sensitive filenames. Avoid screenshots of internal systems, customer data and third-party assets without authorization. Older excluded materials are preserved in a Git-ignored local archive.

## Design system

`css/portfolio.css` defines a cool-neutral light theme with navy typography, soft blue accents and borders, Inter, responsive grids, understated cards, visible focus and reduced-motion support. Reuse `.shell`, `.section`, `.story-card`, `.button`, `.case-page`, `.role-card` and `.collection-page` for new material. Avoid adding dependencies or unrelated visual styles.

## Deployment

After local validation and owner content review, commit the intended public changes to the branch configured in GitHub Pages Settings. Keep `_config.yml` and the Jekyll publishing mechanism active so excluded files stay outside site output. Review `git status`, the pending diff and the Pages publishing configuration before committing. After deployment, verify the home, experience, deep case-study URLs, PDF, legacy redirects and sitemap on the live domain. Deployment is intentionally separate from local development.

The original source résumé, private audit records and archived materials are excluded and ignored. Earlier public Git history may still contain legacy material and needs separate review if removal from historical commits is required.
