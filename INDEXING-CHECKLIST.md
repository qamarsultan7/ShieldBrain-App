# Google Search Console checklist

1. Add `https://shieldbrain-app.lunarforge.dev/` as a URL-prefix property and complete verification. The site verification file is `website/googlefb33d2362752a23e.html`.
2. Submit `https://shieldbrain-app.lunarforge.dev/sitemap.xml` in the Sitemaps report.
3. Open **Security & Manual Actions**. Check both reports for a manual action or security issue.
4. Inspect the home page and one useful guide. Choose **Test live URL**, then **View tested page**. Check that the text loads and the main screenshot appears.
5. Read the exact indexing status for each page. **Discovered – currently not indexed** means Google has not crawled it yet. **Crawled – currently not indexed** means Google crawled it but did not index it; review the page's usefulness and distinct value.
6. Request indexing for the home page and a few of the strongest guides. Do not repeatedly submit every URL.
7. Seek genuine links to the site from the Play Store listing, your portfolio, GitHub, Product Hunt, or real posts on Reddit and X. Do not buy links or post spam.

The local audit is `python scripts/check-indexability.py`. It checks sitemap pages, canonicals, headings, JSON-LD, internal links, and local images. To check public HTTP responses from a network-enabled environment, run `python scripts/check-indexability.py --live`.

# Bing Webmaster Tools

1. Open [URL Inspection](https://www.bing.com/webmasters/urlinspection?siteUrl=https://shieldbrain-app.lunarforge.dev/) and inspect `https://shieldbrain-app.lunarforge.dev/`. Check the **Index** card for the last crawl and Bing's reason for excluding the page.
2. Use **Live URL** to see what Bingbot can fetch now. Check for HTTP 200, the current homepage heading, the root canonical URL and any crawl restrictions. If the page looks outdated, check the latest GitHub Pages deployment.
3. Check the **Sitemaps** report for `https://shieldbrain-app.lunarforge.dev/sitemap.xml` and review any errors. Keep the existing verified property.

## IndexNow

Run `python scripts/indexnow.py --initial` to preview the redesigned pages offline. On the first push to `main` with the key and workflow, GitHub Actions verifies the public key after deployment and submits the sitemap pages, including the homepage. Later pushes select added or removed sitemap URLs and pages whose HTML changed.

Check **Notify IndexNow after deployment** in the Actions log. HTTP 200 confirms receipt. HTTP 202 means key verification is pending. A notification failure leaves the site deployed. Check the **Index** card to confirm actual indexing.
