# Frezilo — Google Search setup and sitemap fallback

Public website: https://toolforgehub.github.io/
Homepage: https://toolforgehub.github.io/
XML sitemap: https://toolforgehub.github.io/sitemap.xml
Text sitemap: https://toolforgehub.github.io/sitemap.txt
Robots file: https://toolforgehub.github.io/robots.txt
Repository: https://github.com/toolforgehub/toolforgehub.github.io

## What is already implemented

- Homepage has ordinary HTML anchor links to the main tools and every listed tool page.
- Category pages are linked from the homepage.
- Each tool remains a separate, directly accessible HTML URL.
- XML sitemap lists the site's canonical URLs.
- Plain-text sitemap lists one absolute URL per line as a second supported sitemap format.
- robots.txt allows crawling and advertises both sitemap files.
- Tool pages have page-specific titles, descriptions, canonical URLs and WebApplication structured data where present.
- Brand text has been updated to Frezilo while the existing GitHub Pages URL is preserved.

## If Search Console says "Couldn't fetch" for sitemap.xml

1. Open these URLs in a browser and check that each loads without a 404 or access-denied page:
   - https://toolforgehub.github.io/robots.txt
   - https://toolforgehub.github.io/sitemap.xml
   - https://toolforgehub.github.io/sitemap.txt
2. Confirm the Search Console property is exactly the HTTPS URL-prefix property:
   https://toolforgehub.github.io/
3. In Search Console, submit sitemap.txt as an alternate sitemap. It must contain only one absolute URL per line.
4. Use URL Inspection on the homepage and the important tool URLs below, then choose Request indexing where available.
5. If a sitemap fetch error persists, check the URL Inspection live test and the HTTP status/content type of the sitemap URL. A successful XML response in a browser does not prove Google's fetch request succeeded.
6. Do not repeatedly resubmit the same sitemap every few hours. Recheck after Google has had time to crawl.

## Priority URLs for URL Inspection

- https://toolforgehub.github.io/
- https://toolforgehub.github.io/qr-code-generator.html
- https://toolforgehub.github.io/password-generator.html
- https://toolforgehub.github.io/image-compressor.html
- https://toolforgehub.github.io/pdf-merge.html
- https://toolforgehub.github.io/jpg-to-pdf.html
- https://toolforgehub.github.io/pdf-to-jpg.html
- https://toolforgehub.github.io/word-counter.html
- https://toolforgehub.github.io/image-resizer.html
- https://toolforgehub.github.io/heic-to-jpg.html
- https://toolforgehub.github.io/age-calculator.html
- https://toolforgehub.github.io/unit-converter.html
- https://toolforgehub.github.io/text-to-speech.html
- https://toolforgehub.github.io/json-formatter.html

## Sitemap-independent discovery

Google can discover a small, well-linked site by following crawlable HTML links. Keep every important page reachable through:
- Homepage popular-tool links
- Homepage all-tools links
- Category pages
- Contextual "related tools" links on individual tool pages

Use standard <a href="..."> links with descriptive anchor text. Do not rely on JavaScript-only click handlers for navigation. Keep canonical URLs consistent and avoid publishing duplicate URL variants.

## Important SEO expectations

A sitemap and technical SEO do not guarantee crawling, indexing, traffic or rankings. Each tool page should provide genuinely useful instructions, examples, limitations and original explanatory content. Do not copy keyword lists into page text or create thin pages only to target search phrases. Use Search Console's Performance report to decide which tools and queries deserve more content.

Google references:
- Sitemap overview: https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
- Sitemap formats: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- Crawlable links: https://developers.google.com/search/docs/crawling-indexing/links-crawlable
