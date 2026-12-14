# Technical SEO Reference

## 1. Page-level checklist

- [ ] `<title>` unique, descriptive, ~50–60 characters; brand included sensibly.
- [ ] `<meta name="description">` unique, ~140–160 characters, written to earn clicks.
- [ ] Exactly one `<h1>`; heading order logical.
- [ ] `<link rel="canonical" href="...">` self-referencing or pointing to the preferred URL.
- [ ] `<meta name="robots" content="index, follow">` on indexable pages; `noindex` only where intended.
- [ ] Open Graph: `og:title`, `og:description`, `og:type`, `og:url`, `og:image` (1200×630).
- [ ] Twitter card: `summary_large_image`.
- [ ] `lang` and `dir` correct on `<html>`.
- [ ] Images have meaningful alt text.
- [ ] Internal links use descriptive anchor text and point to canonical URLs.
- [ ] Structured data valid and visible on the page.
- [ ] Status 200; no redirect chains; HTTPS.

## 2. Indexing controls

### robots.txt

```text
User-agent: *
Disallow: /wp-admin/
Allow: /wp-admin/admin-ajax.php
Disallow: /cart/
Disallow: /checkout/
Disallow: /my-account/
Disallow: /wp-json/
Sitemap: https://example.com/wp-sitemap.xml
```

- Never block CSS/JS needed for rendering.
- Do not use robots.txt to hide pages you also want excluded from indexes; use `noindex` for that (a blocked page can still be indexed as a URL).
- For non-WordPress sites, list the sitemap URL.

### noindex candidates

Cart, checkout, order received, account pages, internal search results if thin/duplicative, thank-you pages, staging.

### WordPress/WooCommerce

- **Settings → Reading:** discourage search engines only on staging; ensure production is unchecked.
- **Settings → Permalinks:** `/%postname%/` or a clean structure; save once after theme activation.
- WooCommerce: hide out-of-stock products from catalog if the business requires; avoid indexing thin variation URLs; keep canonical product URL.
- SEO plugin (Yoast/Rank Math) optional but useful for titles, schema, sitemaps, redirects. Do not install two SEO plugins.
- Avoid duplicate content between shop archive and category archives; use canonical/noindex intentionally.
- Ensure shop filters (`?vp_cat=`, price, orderby) do not create indexable duplicate pages: canonicalize to the base shop/category URL, or `noindex` filtered views, and keep crawlable category links.

## 3. Structured data

### Product (WooCommerce usually outputs this; verify)

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "نام محصول",
  "sku": "VP-101",
  "image": ["https://example.com/img/product.webp"],
  "description": "توضیح محصول",
  "brand": { "@type": "Brand", "name": "برند" },
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/product/vp-101/",
    "priceCurrency": "IRT",
    "price": "490000",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition"
  }
}
```

Rules:

- Price and availability in schema must match the page.
- Include `aggregateRating` only if real approved reviews exist; do not invent ratings.
- Use `Review` only for real reviews.
- For variable products, price should be the actual range or the selected offer; test with Rich Results Test.
- Currency code must be valid ISO 4217 (`IRT` is not standard in some validators; Toman vs Rial — check how your SEO plugin handles it; `IRR` is the official code, but many Iranian sites display Toman. Be consistent and test).

### Breadcrumb

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "خانه", "item": "https://example.com/" },
    { "@type": "ListItem", "position": 2, "name": "فروشگاه", "item": "https://example.com/shop/" },
    { "@type": "ListItem", "position": 3, "name": "پاد", "item": "https://example.com/product-category/pods/" }
  ]
}
```

### Organization / WebSite

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "نام فروشگاه",
  "url": "https://example.com/",
  "logo": "https://example.com/logo.png",
  "sameAs": ["https://instagram.com/...", "https://t.me/..."]
}
```

```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "نام سایت",
  "url": "https://example.com/",
  "inLanguage": "fa-IR",
  "potentialAction": {
    "@type": "SearchAction",
    "target": "https://example.com/?s={search_term_string}",
    "query-input": "required name=search_term_string"
  }
}
```

## 4. RTL and multilingual

- `<html lang="fa-IR" dir="rtl">` on Persian pages.
- If English or other language versions exist, use `hreflang` with self-referencing and return links:
  ```html
  <link rel="alternate" hreflang="fa-IR" href="https://example.com/">
  <link rel="alternate" hreflang="en" href="https://example.com/en/">
  <link rel="alternate" hreflang="x-default" href="https://example.com/">
  ```
- Do not use `hreflang` for regional variants that show identical content unless intentional.
- Persian URLs: readable slugs are fine; avoid mixing Persian characters and random IDs inconsistently. English/Latin slugs are also fine if consistent.

## 5. Migration playbook

1. **Crawl the old site:** all URLs, status, titles, H1, canonical, sitemap, robots, analytics.
2. **Keep a URL inventory.** Mark: keep, redirect, remove.
3. **Map every changed URL to the closest new URL** with 301 (not 302).
4. **Avoid chains:** old → final URL directly.
5. **Implement redirects** in one place (WordPress redirect plugin or server config), versioned and reviewed.
6. **Update internal links** to final URLs.
7. **Migrate content** with real titles, descriptions, alt text, and structured data.
8. **Pre-launch staging tests:** status codes, search for old URLs, redirects, no `noindex`.
9. **Launch:** remove staging `noindex`, check robots.txt, submit sitemap.
10. **Post-launch:** monitor 404s, coverage, traffic, conversions for 2–4 weeks; fix missing redirects.
11. **Keep old sitemap** accessible briefly or submit both; do not delete redirects after a week.

## 6. WordPress/WooCommerce specifics

- Use one SEO plugin or the theme's own meta output, not both. Duplicate meta tags are worse than none.
- Check `wp_head()` output for duplicate title/canonical/description tags.
- Ensure theme templates output a single `<h1>`: shop archive title, product title, page title.
- Product categories should have editable descriptions for SEO copy.
- Out-of-stock products: keep the page (if returning) with proper availability; avoid soft-404s.
- Pagination: `rel=next/prev` is no longer used by Google, but crawlable paginated links and a clear archive structure still matter.
- Site search results: `noindex` if they create infinite thin pages.
- Filtered URLs with query params: canonical to the base archive; prevent crawling of parameter combinations via robots/canonical strategy; do not block the filter UI itself.
- Image sitemap/alt: use descriptive file names and alt text.
- Sitemap: WordPress core `wp-sitemap.xml` or plugin sitemap; include products, pages, posts; exclude noindex pages.
- Permalinks: save once after activation; verify product, category, and page URLs before launch.

## 7. Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Staging `noindex` left on | Site disappears from search | Check robots meta and `X-Robots-Tag` |
| No redirect map | Lost rankings/traffic | 301 map before launch |
| Multiple SEO plugins | Duplicate tags, conflicting canonicals | One source of truth |
| Fake aggregateRating | Manual action risk | Only real reviews |
| All pages same title | Poor relevance | Per-page titles |
| Blocking CSS/JS in robots.txt | Google cannot render | Allow assets |
| Indexing cart/checkout | Thin/duplicate pages | `noindex` |
| Filter URLs indexed | Duplicate shops | Canonical/noindex strategy |
| Product schema missing price | No rich results | Match visible price and currency |
| Orphan pages | Not discovered | Internal links + sitemap |

## 8. Exit gate

- [ ] Titles/descriptions/H1s unique and reviewed on key pages.
- [ ] Canonical tags correct; no accidental noindex.
- [ ] robots.txt and sitemap valid; sitemap submitted.
- [ ] Old URLs 301 to final URLs; no chains/loops.
- [ ] Product, breadcrumb, organization schema validated.
- [ ] OG/Twitter tags render correctly.
- [ ] Filter/search/cart/checkout indexing policy applied.
- [ ] Search Console and analytics verified post-launch.
