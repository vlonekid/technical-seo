---
name: "Technical SEO"
description: "Audit and implement technical SEO for real sites: titles and meta descriptions, heading structure, canonicals, robots and sitemap, URL structure and redirects, hreflang and RTL metadata, structured data (Product, Breadcrumb, Organization), Open Graph, internal linking, and migration safety. Use before launch, after a redesign, or when rankings drop."
license: MIT
compatibility: OpenCode, Claude Code, Codex, Cursor
metadata:
  version: "1.0.0"
  skill: "technical-seo"
  part: "09/13 — Website Builder Skills"
  tags: "seo, technical-seo, schema, structured-data, redirects, sitemap, canonical, opengraph, migration"
---

# Technical SEO

Make the site understandable and trustworthy to search engines without sacrificing usability. This is the technical layer: crawlability, metadata, structure, canonicalization, redirects, and schema. Content strategy and link building are separate.

## When to use this skill

- Before launching any new site or store.
- After a redesign, CMS migration, or URL change.
- Search Console reports coverage, canonical, or structured-data issues.
- Product pages do not show rich results / stars / price.
- You need a redirect map for old URLs.

## Non-negotiables

1. **No accidental `noindex`.** Check staging and production robots meta and `X-Robots-Tag`.
2. **Never launch a redesign without a 301 redirect map** for changed URLs.
3. **One canonical URL per page**, self-referencing where appropriate.
4. **Titles and descriptions are unique and human-written**; no keyword stuffing.
5. **Structured data matches visible content.** Do not fake ratings or prices in schema.
6. **Sitemap lists canonical, indexable, 200-status URLs only.**
7. **Test rendered HTML** (view-source or curl), not only what a JS-heavy browser shows.

## Workflow

### 1. Crawl and inventory

- List all URLs, status codes, titles, descriptions, H1s, canonicals, robots directives.
- Map templates and identify duplicate/thin pages.
- Compare old vs new URLs for migrations.
- Check `robots.txt`, sitemap, and Search Console coverage.

### 2. Metadata and structure

- Unique `<title>` (roughly 50–60 chars) and meta description (roughly 140–160 chars).
- One H1; logical H2/H3 order.
- Descriptive URLs; lowercase; hyphens; stable.
- Canonical link on every indexable page.
- `lang` and `dir` on `<html>`; hreflang only if multiple language versions exist (with return links).
- Open Graph/Twitter tags for shareable pages.

### 3. Redirects and URL changes

- 301 every changed URL to the closest equivalent; avoid redirect chains and loops.
- Keep redirects for at least a year; monitor 404s after launch.
- Update internal links to final URLs; redirects are a safety net, not the plan.
- Use `templates/redirect-map.csv` to track old → new.

### 4. Structured data

- `Organization` / `WebSite` on home.
- `BreadcrumbList` on inner pages.
- `Product` on product pages: name, image, description, SKU, brand, offers (price, priceCurrency, availability), aggregateRating only when real reviews exist.
- `Article`/`BlogPosting` on posts.
- `LocalBusiness` for physical stores.
- Validate with Rich Results Test / Schema Markup Validator; fix errors before warnings.

### 5. Indexing controls

- `robots.txt` should not block CSS/JS needed to render the page.
- `noindex` pages (cart, checkout, account, search results, thank-you pages) and keep them out of sitemaps.
- Sitemap includes only canonical indexable pages; submit in Search Console.
- Canonicalization: HTTPS, preferred host (www/non-www), trailing slash consistency, no mixed HTTP/HTTPS.
- Pagination: indexable with self-canonical or a deliberate strategy; load-more should still expose crawlable links.

### 6. Launch checks

- Remove staging `noindex`.
- Verify HTTPS and redirects.
- Submit sitemap and check coverage.
- Check analytics and conversion tracking.
- Monitor 404s and Search Console for two weeks.

## References and scripts

| File | Use |
|---|---|
| `references/technical-seo.md` | Full checklist, WordPress/WooCommerce specifics, schema examples, migration playbook |
| `templates/redirect-map.csv` | Old URL → new URL map template |
| `scripts/seo_lint.py` | Fetch pages and check title, description, canonical, robots, H1, lang/dir, OG, image alt, structured data |

## Output contract

Report: pages checked, metadata issues fixed, canonical/indexing decisions, redirect count, schema types validated, sitemap status, and open items requiring content/business decisions. Do not promise rankings.
