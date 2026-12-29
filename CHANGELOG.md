# Changelog

## Unreleased — portfolio redesign and evidence-led refinement

### Added

- Dedicated professional experience, case-study index and seven detailed case studies.
- Projects, beyond engineering, résumé and error pages in the shared layout.
- Public résumé PDF, canonical and social metadata, Person JSON-LD, robots.txt and sitemap.
- Standard-library validation and GitHub Actions checks.
- Local audit, implementation plan, notes, content verification and final review documents.

### Changed

- Restored scoped résumé-backed achievements and ownership statements throughout the homepage and experience page.
- Replaced generic technical notes with professional case-study narratives, including decisions, constraints and documented outcomes. Removed textbook filler and unsupported architecture details.
- Preserved the Inter and cool-blue design system; tightened mobile portrait layout and corrected case-index heading hierarchy.
- Kept essential navigation functional without JavaScript and related case-study reading optional.
- Removed Engineering Notes from navigation and the sitemap; retained its compatibility redirect.
- Reworked old software, machine learning, activity and blog routes into compatibility redirects to relevant destinations.
- Strengthened validation for metadata, tag structure, headings, sitemap, redirects and references to excluded materials.
- Completed README and publication maintenance instructions.

### Privacy and assets

- Removed employer-specific implementation detail and sensitive financial and incident figures from the public material; retained high-level résumé-grade metrics pending owner confirmation of publication clearance.
- Prepared a one-page public résumé; kept original source PDF ignored and excluded.
- Moved 31 previously tracked, excluded legacy files into a Git-ignored local archive. Their original contents are preserved locally, while the reviewable diff removes them from the current public tree. Prior commits remain unaffected.
- Removed third-party screenshot presentation and advertising from active pages.

### Validation

- Static validation: 22 pages, 13 indexable sitemap URLs and 8 compatibility redirects, zero issues.
- Chromium browser audit: 14 primary/error page types at seven viewport widths, 98 checks with no horizontal overflow or missing images; Inter loaded. Eight redirects and keyboard access to expandable experience links confirmed.
- Corrected one skipped heading level and adjusted the narrow-screen homepage portrait. Repeated static and browser checks.
- Public résumé rendered with Poppler and visually inspected; PDF structure passed.
- Current limitations: no full automated accessibility audit, Lighthouse scores, field performance data, deployed-site link validation or employer publication authorization. Git history is unchanged.
