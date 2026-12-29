# Google Search Console checklist

1. Add `https://shieldbrain-app.lunarforge.dev/` as a URL-prefix property and complete verification. The site verification file is `website/googlefb33d2362752a23e.html`.
2. Submit `https://shieldbrain-app.lunarforge.dev/sitemap.xml` in the Sitemaps report.
3. Open **Security & Manual Actions**. Check both reports for a manual action or security issue.
4. Inspect the home page and one useful guide. Choose **Test live URL**, then **View tested page**. Check that the text loads and the main screenshot appears.
5. Read the exact indexing status for each page. **Discovered – currently not indexed** means Google has not crawled it yet. **Crawled – currently not indexed** means Google crawled it but did not index it; review the page's usefulness and distinct value.
6. Request indexing for the home page and a few of the strongest guides. Do not repeatedly submit every URL.
7. Seek genuine links to the site from the Play Store listing, your portfolio, GitHub, Product Hunt, or real posts on Reddit and X. Do not buy links or post spam.

The local audit is `python scripts/check-indexability.py`. It checks sitemap pages, canonicals, headings, JSON-LD, internal links, and local images. To check public HTTP responses from a network-enabled environment, run `python scripts/check-indexability.py --live`.
