# ShieldBrain homepage review · 29 December 2026

Implemented and tested locally. No commit, push, live deployment, Play Console change or indexing request was made. The public domain, verification file and routes are intact.

[Desktop before](before-full-1440.jpg) · [Desktop after](after-full-1440.jpg) · [Phone before](before-full-390.jpg) · [Phone after](after-full-390.jpg) · [Reminder example](reminder-390.png)

## What changed

The first screen asks “How many reels are enough?” and uses a real ShieldBrain dashboard with Brainy. The page follows a reply to a friend into an unplanned scroll. Readers can try a 10, 15 or 20 video limit without granting permissions. The demo works entirely in memory. The landscape is an illustration, and the reminder uses a sample goal. The full app also lets users continue. The page explains that choice.

The homepage compares minutes with videos, explains the five supported viewers and shows two details from the original app screens. It includes the developer’s support address, a practical FAQ and three direct download links. The heading, explanation, platform links, screenshots, privacy disclosures and FAQ are in the initial HTML. Without JavaScript, a written example replaces the demo and the mobile navigation remains available.

## Product evidence and release checks

The [Google Play listing](https://play.google.com/store/apps/details?id=com.LunarForgeLabs.ShieldBrain) confirms Android, in-app purchases, video counting, a selected limit, interruption, Accessibility use, the developer and the support email. The listing returned by the web tool said it was updated on 15 October 2026. The available Android source in `D:/Develop/MyApplication` identifies itself as 1.1.8, code 8. The local source was used for details the public description does not cover. Its equivalence to the currently distributed binary could not be established.

| What needed checking | Finding and editorial decision |
| --- | --- |
| Limits | `DreamScreen.kt`, `DreamRepository.kt` and `DreamInterventionEngine.kt` use a shared daily count from 10 to 500. A saved Dream and enabled interruptions are required. The first reminder needs three counted videos in a row, with gaps no longer than 20 seconds. Later reminders have a cooldown. The simulation assumes continuous viewing and starts at zero. A five-video option would misrepresent this build. |
| Interruption | `DreamInterventionOverlay.kt` shows the goal and count. The close action opens the Android home screen. There is also a typed continuation flow and a timeout. The demo models the exit path and doesn’t collect text. |
| Feed detection | `SupportedApps.kt`, the five screen detectors, `ReelCounterEngine.kt` and `DoomAccessibilityService.kt` support Instagram Reels, YouTube Shorts, TikTok, Facebook Reels and Snapchat Spotlight. Detection considers screen structure and viewing duration. A fast swipe can be missed. No independent per-feed lock switches were verified. Corrected the former switch instructions and the promise of instant blocking. |
| Access | The app’s tracking and reminder gates accept trial or paid access. See `LOCAL_TRIAL.md`, Settings and the service. The website avoids a fixed trial duration, price, or claim of unlimited free usage. Check the actual regional offer in the release build. |
| Privacy | `PrivacyPolicyScreen.kt`, `POSTHOG.md` and the Android analytics implementation distinguish local screen recognition and count history from setup, permission and purchase events. Android backup can include app data. Google Play and RevenueCat handle subscriptions. The website privacy page now mirrors the in-app disclosure dated 14 October 2026. |
| Artwork | The phone and detail views are optimised crops from the supplied store graphics, with their sample numbers preserved. The original Today artwork predates the Dream tab. Verify visual parity and capture a new production dashboard and reminder when the release build is available. |

**Check before publishing.** The Play listing displayed “No data collected” and “No data shared with third parties”. The local release source enables PostHog events by default. Review the actual release, applicable Play disclosures and the [separately hosted policy](https://docs.google.com/document/d/1tERAzQCv3wYLjsUUwbkrkjmR51xxsXTrVOjlMtM-qXs/edit?usp=sharing) together. Its Google Docs shell opened but its body could not be verified. Confirm that the site policy matches the version distributed to users. The old internal `app.md` still describes an earlier build, domain, pricing and privacy model.

The Android app timer explanation was checked against [Google’s Digital Wellbeing instructions](https://support.google.com/android/answer/9346420?hl=en). No phone was used for an end-to-end app test. No website analytics or conversion scripts were present in the previous homepage. None were added. Play clicks and installs are therefore not measured here.

## Technical SEO audit

The supplied Search Console snapshot reports nine crawled exclusions, eight discovered exclusions, 16 sitemap URLs and a successful fetch with matching canonicals for the inspected homepage. These observations do not establish a penalty or explain why Google excluded a particular URL. Compare the actual excluded URLs with the sitemap since the totals differ.

- The initial repository check failed for three pages. The local homepage, guides hub and blog hub declared explicit `index.html` canonicals while the sitemap and Open Graph used directory URLs. They now consistently use [the root](https://shieldbrain-app.lunarforge.dev/), [guides](https://shieldbrain-app.lunarforge.dev/guides/) and [blog](https://shieldbrain-app.lunarforge.dev/blog/). Both file and directory routes are preserved. No redirects were added. This was a source inconsistency and does not contradict the owner’s earlier live inspection. See [Google’s canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls).
- The original HTML already had a heading and JSON-LD. Its schema included a zero-dollar offer, a duplicate FAQ and broad data claims. The revised graph connects Organization, WebSite and MobileApplication and omits prices, ratings and reviews. The graph parses locally. No rich result eligibility is implied.
- The primary title is “ShieldBrain – Reels Blocker & Video Counter for Android” (55 characters). The description is “Choose a daily video limit with ShieldBrain, a reels blocker for Android. Count Instagram Reels, YouTube Shorts and more, then pause for a reminder.” (148 characters). The page has one H1 and an original 1200 × 630 social image.
- The initial automated copy scan scored 81/100 and reported a 208-character description, weak exact-phrase coverage and missing trust signals. It also missed the existing JSON-LD. Source inspection took precedence. The main phrase appears in the eyebrow, title and description. Product evidence, an honest pricing answer and support details replace unsupported assurances. The root URL and human question remain intact.
- No sitemap page was orphaned before or after the changes. The deployment copy uses directory URLs. Local HTML links directly to index files, so opening from disk works without a server or JavaScript. Homepage sections restore old destinations including `#features`, `#how-it-works`, `#screenshots`, `#what-is-shieldbrain`, `#block` and `#faq`. The sitemap retains all 16 URLs. Modification dates reflect substantive changes. The existing robots file allows Googlebot and names the correct sitemap.
- The homepage owns product and download intent. Platform guides own setup questions. The counter guide covers reading counts and the Android guide compares time controls. The doomscrolling guide overlaps with the ten-tactics blog post. The comparison post overlaps with the Android guide. Keep the former focused on choosing a tool and the latter on Android settings. Review query-level evidence before consolidation. No pages were removed.
- Some legacy articles still contain unsupported health, recovery timeline, comparison and third-party settings claims. They need a separate evidence review, especially the brain-effects article and detox guide. This pass focused on the homepage, linked setup steps, privacy and pricing.

## QA and performance

The workflow runs `python3 scripts/check-indexability.py --pages-dir pages-output` and uploads the resulting `pages-output/` directory. This repository has no compilation step, separate linter or application test suite. The local workflow check passed with 16 pages and zero issues. `node --check website/js/home.js` and Git whitespace checks passed.

| Local check | Result |
| --- | --- |
| Local file preview | Reproduced the FAQ logo opening a folder listing. Updated 170 directory links. Chrome resolved all 469 local link occurrences across 16 pages to files and valid fragments. Home, Guides, Blog and section navigation passed in both file and HTTP tests. Mobile file navigation also passed with JavaScript off. |
| HTTP crawl | All 16 sitemap URLs returned 200 at their requested paths. The three index aliases, verification file, robots, sitemap and CNAME were readable. A missing path returned 404. No local HTTP noindex headers. |
| Site links and initial HTML | 524 anchor occurrences, 25 distinct referenced resources and all section destinations checked. All 48 Play links point to the same verified package. All 16 pages have parseable structured data, matching Open Graph and canonical URLs. |
| Browser | Headless Google Chrome with Playwright. No console or page errors during homepage tests. Checked 26 widths from 320 to 2560 pixels for overflow and headline wrapping. All seven requested viewport pairs were captured and inspected. |
| Keyboard and reduced motion | Skip link, mobile menu, Escape, FAQ disclosure, radio arrows, Tab, Enter, Space, count progression, skip to last, interruption, exit, retry, reset and changing limit passed. Tested reduced motion at 390 and normal motion at 1440. JavaScript disabled at 360 and 1024 passed navigation, content, native FAQ and fallback checks. |
| Lighthouse 13.4.1 | Accessibility, best practices and SEO each scored 100 on both mobile and desktop. CLS was 0.06 on mobile and 0 on desktop. The installed DevTools bundle omits several performance audits and weights only CLS for that category, so a full performance score would be misleading. Automated checks do not establish WCAG conformance. |
| Local Chrome performance traces | Three fresh-cache runs per viewport with PerformanceObserver. At 390 px, 4× CPU slowdown, 100 ms latency and 1.6 Mbps download, LCP was 2172, 1332 and 1300 ms. At 1440 px unthrottled, it was 440, 516 and 404 ms. The phone image was the LCP element in all six runs. Local CLS was below 0.001. The longest observed demo interaction in those samples was 88 ms. This is not a field INP measurement. |

The original dashboard PNG was 1,412,587 bytes. The homepage WebP is 56,040 bytes. The homepage preloads that image and the primary display font. It uses local fonts, fixed image dimensions, lazy loading below the fold and 2,924 bytes of deferred JavaScript. The performance data above is from localhost. Real-world LCP, INP and CLS remain unmeasured.

The public homepage and Play listing opened through the web tool. It could not retrieve all production subpages, robots or sitemap or verify raw public response headers. The old report’s live results were not reused. Production HTTP status, redirects, headers and Google-selected canonicals must be checked again after an authorised deployment.

## After deployment

1. Run `python scripts/check-indexability.py --live` with network access. Inspect the live robots file, sitemap, redirects, headers and social preview. Verify that the deployed HTML is the new version.
2. In Search Console, check Manual actions, Security issues and the sitemap’s last read. Compare both exclusion lists against all 16 preferred paths and any `index.html` variants.
3. Inspect the homepage, both hubs, the Instagram guide and at least one example from each exclusion group. Use **Test live URL** and view the smartphone rendering and HTML, including the main image and links. Compare user-declared and Google-selected canonicals in indexed inspection data.
4. Request indexing once for priority pages that pass live inspection. Track crawl dates, exclusions, queries and impressions weekly. Review field Core Web Vitals when enough traffic exists. [Google’s recrawl instructions](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl) explain the limits of requests. Indexing, ranking and conversion outcomes remain uncertain.

## Screenshots

| Viewport | Before | After |
| --- | --- | --- |
| 360 × 800 | [Before](before-360.jpg) | [After](after-360.jpg) |
| 390 × 844 | [Before](before-390.jpg) | [After](after-390.jpg) |
| 430 × 932 | [Before](before-430.jpg) | [After](after-430.jpg) |
| 768 × 1024 | [Before](before-768.jpg) | [After](after-768.jpg) |
| 1024 × 768 | [Before](before-1024.jpg) | [After](after-1024.jpg) |
| 1440 × 900 | [Before](before-1440.jpg) | [After](after-1440.jpg) |
| 1920 × 1080 | [Before](before-1920.jpg) | [After](after-1920.jpg) |

Full pages are saved for [390 before](before-full-390.jpg), [390 after](after-full-390.jpg), [1440 before](before-full-1440.jpg) and [1440 after](after-full-1440.jpg). The demo’s reminder is shown at [390](reminder-390.png) and [1440](reminder-1440.png).

## Files changed or added

- `website/index.html`, `website/css/landing.css`, `website/js/home.js`
- `website/images/home/` contains `mark.webp`, `today.webp`, `brainy.webp`, `by-app.webp`, `week.webp`, `grain.svg` and `share.jpg`
- `website/fonts/` contains `sora_bold.woff`, `manrope_medium.woff`, `manrope_bold.woff` and `OFL.txt`
- `README.md`, `.github/workflows/deploy-pages.yml`, `website/sitemap.xml`, `scripts/check-indexability.py`, `website/faq.html`, `website/privacy-policy.html`
- `website/guides/` includes `index.html`, `dopamine-detox-guide.html`, `how-to-block-facebook-reels-snapchat-spotlight.html`, `how-to-block-instagram-reels.html`, `how-to-block-tiktok-scrolling.html`, `how-to-block-youtube-shorts.html`, `how-to-stop-doomscrolling.html`, `reduce-screen-time-android.html` and `reels-counter-how-many-reels-do-i-watch.html`
- `website/blog/` includes `index.html`, `how-to-stay-away-from-reels-and-shorts.html`, `shieldbrain-vs-other-app-blockers.html` and `what-doomscrolling-does-to-your-brain.html`
- `reports/homepage/` contains this review and the 20 linked captures. It sits outside the deployment directory.

The pre-existing `INDEXING-CHECKLIST.md` and `website.zip` were left untouched. That archive does not contain the redesign.
