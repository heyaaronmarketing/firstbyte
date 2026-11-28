"""Refresh batch (module t_q): three existing thin website posts rewritten in place, same slugs.

The three posts are related, so each targets a different search intent:
1. how-fast-should-your-website-load: "how fast should a website load" / "Core Web Vitals good score"
   (benchmark scorecard + test-and-fix triage by metric, fix vs. rebuild).
2. mobile-first-design-houston-service-businesses: "mobile-first web design" / "mobile friendly website for
   service business" (thumb-by-thumb teardown of a phone visit: call buttons, forms, tap targets, indexing).
3. website-accessibility-matters: "does my small business website need to be ADA compliant" / "website
   accessibility lawsuits" (risk Q&A + WCAG basics + fix order, overlays, Title II dates for local governments).

Research:
- web.dev, Web Vitals: LCP 2.5 s, INP 200 ms, CLS 0.1 at the 75th percentile, mobile and desktop measured
  separately; INP replaced FID as a stable Core Web Vital in 2024.
- Google Search Central, Understanding Core Web Vitals and Google search results ("highly recommend site owners
  achieve good Core Web Vitals"; aligns with what core ranking systems reward; Search Console CWV report).
- HTTP Archive Web Almanac 2025, Performance chapter (July 2025 CrUX): good CWV 48% mobile / 56% desktop; good LCP
  62% / 74%; good INP 77% / 97%; good CLS 81% / 72%; good TTFB 44% mobile.
- Web Almanac 2025, Page Weight chapter: median mobile home page 2,559 KB, images 911 KB, JavaScript 632 KB.
- web.dev case study, Milliseconds Make Millions (Google, 55 and Deloitte; 37 brands, 30M+ sessions, end of 2019):
  0.1 s faster mobile load lifted retail conversions 8.4%, travel 10.1%, lead gen progression to form page 21.6%.
- Google Ads Help, Evaluate the performance of your landing pages: Landing pages report under Insights & reports,
  mobile-friendly click rate; "a 1-second delay in mobile can impact mobile conversions by up to 20 percent".
- Google Ads Help, About Quality Score (expected CTR, ad relevance, landing page experience).
- Utility Dive (July 9, 2024): more than 2.26 million CenterPoint customers lost power at Hurricane Beryl's peak.
- PPC Land on Google completing mobile-first indexing by July 5, 2024; sites entirely inaccessible on mobile likely
  dropped from the index.
- Search Engine Land: Mobile Usability report, Mobile-Friendly Test and API removed Dec 4, 2023; Lighthouse instead.
- Pew Research Center (Jan 8, 2026; survey Feb 5 to June 18, 2025): 91% of adults own a smartphone; 16% smartphone
  dependent (no home broadband); 27% of 18-29; 28% of Hispanic adults; 34% under $30,000 household income.
- Statcounter, US platform share October 2026: desktop 52.4%, mobile 45.43%, tablet 2.17%.
- W3C, What's New in WCAG 2.2 (Recommendation Oct 5, 2023; 2.5.8 Target Size Minimum 24x24 CSS px; nine new SC).
- Apple Human Interface Guidelines (44x44 pt hit targets); Android developer accessibility docs (48dp).
- Google Search Central, avoid intrusive interstitials.
- WebAIM Million 2026: 95.9% of home pages with detected WCAG 2 failures (94.8% in 2025), 56.1 errors avg; low
  contrast 83.9%, missing alt 53.1%, missing form labels 51%, empty links 46.3%, empty buttons 30.6%, missing
  document language 13.5%; pages with ARIA averaged 59.1 errors vs 42 without.
- UsableNet 2025 year-end report: 5,114 digital accessibility lawsuits; 3,195 federal; 1,427 against prior
  defendants; 64% of sued companies under $25M revenue; eCommerce 70%, food service 21%.
- ADA.gov, Guidance on Web Accessibility and the ADA (March 18, 2022), still posted; barrier examples.
- ADA.gov Title II web rule page and Federal Register interim final rule (April 20, 2026): compliance dates moved
  to April 26, 2027 (50,000+ population) and April 26, 2028 (smaller entities and special districts).
- FTC (April 22, 2025): final order, accessiBe pays $1 million over claims its widget made any site WCAG compliant.
- CDC (July 16, 2024): more than 1 in 4 US adults, over 70 million, reported a disability in 2022; 43.9% of 65+.
- 1 Tex. Admin. Code 206.50 (Justia): Texas state agency sites must meet WCAG 2.0 AA via Section 508.
Competitor/PAA phrasing read for "how fast should a website load", "good LCP score", "core web vitals for small
business", "what is a good page speed score", "mobile first web design", "mobile friendly website checklist",
"click to call button", "does my website need to be ADA compliant", "ADA website lawsuit small business",
"are accessibility overlays legal", "WCAG 2.2 checklist".
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # speed
    "vitals": A("https://web.dev/articles/vitals", "Google’s Web Vitals documentation"),
    "gcwv": A("https://developers.google.com/search/docs/appearance/core-web-vitals", "Google Search Central"),
    "almanac": A("https://almanac.httparchive.org/en/2025/performance", "HTTP Archive’s 2025 Web Almanac"),
    "weight": A("https://almanac.httparchive.org/en/2025/page-weight", "the Web Almanac’s page weight chapter"),
    "mmm": A("https://web.dev/case-studies/milliseconds-make-millions", "Milliseconds Make Millions study"),
    "gadslp": A("https://support.google.com/google-ads/answer/7543502?hl=en", "Google Ads help page on landing pages"),
    "qs": A("https://support.google.com/google-ads/answer/6167118?hl=en", "Google’s Quality Score help page"),
    "psi": A("https://pagespeed.web.dev/", "PageSpeed Insights"),
    "lcp": A("https://web.dev/articles/optimize-lcp", "Google’s guide to optimizing LCP"),
    "inp": A("https://web.dev/articles/inp", "Google’s INP documentation"),
    "beryl": A("https://www.utilitydive.com/news/texas-restoration-efforts-underway-beryl-almost-3-million-without-power/720816/", "Utility Dive"),
    # mobile
    "mfi": A("https://ppc.land/google-search-completes-transition-to-mobile-first-indexing-by-july-5-2024", "finished moving to mobile-first indexing"),
    "mu": A("https://searchengineland.com/google-officially-drops-mobile-usability-report-mobile-friendly-test-tool-and-mobile-friendly-test-api-435377", "retired the Mobile Usability report and Mobile-Friendly Test"),
    "pew": A("https://www.pewresearch.org/short-reads/2026/01/08/internet-use-smartphone-ownership-digital-divides-in-u-s/", "Pew Research Center"),
    "stat": A("https://gs.statcounter.com/platform-market-share/desktop-mobile-tablet/united-states-of-america", "Statcounter"),
    "wcag22": A("https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/", "WCAG 2.2"),
    "apple": A("https://developer.apple.com/design/human-interface-guidelines/accessibility", "Apple’s design guidelines"),
    "android": A("https://developer.android.com/guide/topics/ui/accessibility/apps", "Android’s accessibility guidance"),
    "interst": A("https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials", "Google’s guidance on intrusive interstitials"),
    # accessibility
    "webaim": A("https://webaim.org/projects/million/", "WebAIM Million 2026 report"),
    "usable": A("https://info.usablenet.com/2025-year-end-digital-accessibility-lawsuit-report-plain-text", "UsableNet’s 2025 year-end lawsuit report"),
    "adaweb": A("https://www.ada.gov/resources/web-guidance", "Justice Department’s web accessibility guidance"),
    "t2": A("https://www.ada.gov/title-ii-web-rule/", "ADA.gov’s Title II web rule page"),
    "ifr": A("https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web", "interim final rule published April 20, 2026"),
    "ftc": A("https://www.ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million", "the FTC’s final order against accessiBe"),
    "cdc": A("https://www.cdc.gov/media/releases/2024/s0716-Adult-disability.html", "the CDC"),
    "tac": A("https://regulations.justia.com/states/texas/title-1/part-10/chapter-206/subchapter-b/section-206-50", "1 Texas Administrative Code 206.50"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731
P1 = "/blog/how-fast-should-your-website-load/"
P2 = "/blog/mobile-first-design-houston-service-businesses/"
P3 = "/blog/website-accessibility-matters/"
WEB = "/services/web-design-seo-pr/"

POSTS = [
    # ------------------------------------------------------------------ post 1: how fast should a site load
    {
        "slug": "how-fast-should-your-website-load",
        "date": "2025-06-26",
        "modified": "2026-11-28",
        "title": "How Fast Should Your Website Load? Core Web Vitals Targets for Houston Businesses",
        "seo_title": "How Fast Should Your Website Load? Core Web Vitals",
        "desc": "How fast a business website should load in 2026: Core Web Vitals targets (LCP, INP, CLS), how to test on a real phone, and the fixes Houston sites need.",
        "category": "Websites",
        "icons": ["Google", "Search Console", "Google Analytics"],
        "art": "b2",
        "hero": "clock",
        "hero_alt": "Illustration of a clock for a guide to how fast a business website should load in Houston and The Woodlands",
        "related": ["website-maintenance-cost-houston", "wordpress-vs-wix-vs-squarespace-vs-webflow-small-business", "mobile-first-design-houston-service-businesses"],
        "sections": [
            (None, f"""<p>2.5 seconds. That's the number to remember.</p>
<p><b>Short answer:</b> your website should show its main content within 2.5 seconds, respond to a tap within 200 milliseconds, and not jump around while it loads (a layout shift score under 0.1). Google measures those three Core Web Vitals on real visitors' phones and computers, and a page passes only when 75% of visits hit all three.</p>
<p>That's the benchmark. The rest of this page is the part most speed articles skip: how to test your own site so the number means something, what actually slows down the sites we see from Houston and The Woodlands businesses, which fixes are worth paying for, and when a slow site is cheaper to rebuild than to patch.</p>
<p>This post is about speed. If your site is fast but awkward on a phone, our {L(P2, 'mobile-first design guide')} covers buttons, forms and layout. If you're worried about ADA lawsuits and screen readers, see {L(P3, 'why website accessibility matters')}.</p>"""),

            ("How fast should a website load in 2026?", f"""<p>Google's targets haven't moved in a while, and they're the closest thing the web has to an official answer. Per {SRC['vitals']}, here's what “good” means for each metric, measured at the 75th percentile of page loads and separately for mobile and desktop.</p>
<!--fig:targets-->
<div class="bp-tbl"><table>
<thead><tr><th>Metric</th><th>What it measures, in plain English</th><th>Good</th><th>Usual cause on a small business site</th><th>First fix</th></tr></thead>
<tbody>
<tr><td>Largest Contentful Paint (LCP)</td><td>How long until the big thing on screen (hero photo, headline) appears</td><td>2.5 s or less</td><td>A 4 MB hero photo or slider, slow hosting, fonts loading late</td><td>Resize and compress the hero image, preload it, drop the slider</td></tr>
<tr><td>Interaction to Next Paint (INP)</td><td>How quickly the page reacts when someone taps a button or opens the menu</td><td>200 ms or less</td><td>Chat widgets, review carousels, page builders running heavy JavaScript</td><td>Remove or delay third-party scripts, simplify the menu</td></tr>
<tr><td>Cumulative Layout Shift (CLS)</td><td>Whether things jump while loading, so you tap the wrong button</td><td>0.1 or less</td><td>Images without set sizes, cookie bars and promo banners that push content down</td><td>Set image dimensions, reserve space for banners</td></tr>
</tbody></table></div>
<p>INP replaced the older First Input Delay metric in 2024, so any article still telling you to watch “FID” is out of date. INP is stricter. It looks at every tap during the visit, not just the first one.</p>
<p>There's also an older rule of thumb that people leave after three seconds. It's directionally right and impossible to pin to a current, solid source, so we don't lean on it. The 2.5-second LCP target is the one worth managing to.</p>"""),

            ("Does page speed affect Google rankings?", f"""<p>Yes, but less than most speed-tool vendors imply. {SRC['gcwv']} says it “highly recommend[s]” good Core Web Vitals and that they line up with what its core ranking systems reward. Google has also been clear for years that relevance comes first. A slow page with the best answer can still outrank a fast page with a thin one.</p>
<p>Where speed really costs a local business is after the click. Google and Deloitte's {SRC['mmm']} tracked 37 brands and more than 30 million mobile sessions and found that a 0.1-second improvement in mobile load time lifted retail conversions 8.4% and travel conversions 10.1%. For lead generation sites, visitors reaching the form page rose 21.6%. Those were big brands, so treat the exact figures with some caution for a plumber in Spring. The direction holds up in every account we've looked at.</p>
<p>Speed also touches paid search. The {SRC['gadslp']} warns that a one-second delay on mobile can cut mobile conversions by up to 20%, and landing page experience is one of the three parts of Quality Score, per {SRC['qs']}. A slow landing page can mean paying more per click and converting fewer of them. If your Google Ads clicks aren't turning into calls, speed is one of the first things we'd check, alongside the issues in our post on {L('/blog/google-ads-not-converting-clicks-no-calls/', 'clicks with no calls')}.</p>"""),

            ("How many websites actually pass Core Web Vitals?", f"""<p>Fewer than you'd think, which is partly good news: passing puts you ahead of a lot of competitors. {SRC['almanac']}, using real Chrome user data from July 2025, found only 48% of sites had good Core Web Vitals on mobile, against 56% on desktop.</p>
<!--fig:passrate-->
<p>LCP is where most sites fail. Only 62% of mobile pages had a good LCP, compared with 77% for INP and 81% for CLS. In other words, the big first image is usually the problem. That matches what we see on Houston service business sites: a giant drone shot of a finished pool in Katy, a full-width team photo, or an autoplay video at the top of the homepage.</p>
<p>Pages have also gotten heavy. Per {SRC['weight']}, the median mobile home page weighed about 2.6 MB in 2025, with roughly 911 KB of images and 632 KB of JavaScript. A local service homepage has no reason to weigh that much. Most of what it needs to do is show a headline, a phone number, a few photos and a form.</p>
<!--fig:weight-->"""),

            ("How to test your website speed the right way", f"""<p>Most owners run their homepage through a speed test once, on office Wi-Fi, see a score of 42, panic, and email their web designer. That test told you very little. Here's the order we use.</p>
<!--fig:testing-->
<p><b>1. Start with real-user data.</b> Paste your URL into {SRC['psi']}. The top section, “Discover what your real users are experiencing,” is field data from Chrome users. That's what Google uses. The colored score below it is a lab simulation on a throttled phone, and it bounces around from run to run.</p>
<p><b>2. Check Search Console.</b> Open Search Console, go to <i>Experience &gt; Core Web Vitals</i>, and look at the Mobile report. It groups your URLs into Poor, Needs improvement and Good, and tells you which metric is failing. Sites without enough traffic will show “no data,” which is common for small businesses. In that case, lean on the lab numbers and your own phone.</p>
<p><b>3. Test on an actual phone, off Wi-Fi.</b> Take a mid-range Android phone (not the newest iPhone), turn off Wi-Fi, stand in your parking lot and open the site from a Google search. Count. If you can't see your phone number or main headline by the count of three, neither can your customers.</p>
<p><b>4. Test the pages that earn money.</b> Your homepage may not be your most important page. If you run Google Ads, test the landing pages. If most leads come from a “water heater repair” service page, test that one. In Google Ads, the Landing pages report under <i>Insights &amp; reports</i> lists the pages your ads actually send people to.</p>
<p>A Houston-specific note. After Hurricane Beryl, more than 2.26 million CenterPoint customers lost power at the peak, per {SRC['beryl']}. For days, people searched for tree crews, generator installers and roofers on phones, over cell networks everyone in the region was hammering at once. A site that loads fine on fiber in an office on Research Forest can crawl on one bar of LTE in a dark house in Kingwood. That's the visit that matters most for storm-season businesses, and it's the one most sites are slowest for. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season marketing playbook')} has more on planning for those weeks.</p>"""),

            ("What slows down small business websites?", f"""<p>The same handful of things, over and over. Roughly in the order we find them:</p>
<!--fig:culprits-->
<p><b>Images.</b> A phone photo straight from the camera can be 4 to 6 MB. Upload six of those to a gallery and the page outweighs most apps. Resize to the largest size the layout actually shows (usually under 2,000 pixels wide for a full-width hero), export as WebP or AVIF, and lazy-load anything below the first screen. Never lazy-load the hero image itself. That delays the very thing LCP measures.</p>
<p><b>Sliders and autoplay video.</b> Homepage carousels load five big images to show one. Video backgrounds load megabytes before anyone presses play. Pick your best photo and use that.</p>
<p><b>Third-party scripts.</b> Chat widgets, review badges, heatmap tools, three different tracking pixels, a booking widget, an accessibility overlay. Each one adds JavaScript that competes for the phone's processor, which is what drags INP down. Audit them every year. If nobody has opened the heatmap tool since 2024, remove it.</p>
<p><b>Page builders and heavy themes.</b> Some WordPress themes and drag-and-drop builders load code for every feature on every page. You can tune them a bit. You can't make them light. Our {L('/blog/wordpress-vs-wix-vs-squarespace-vs-webflow-small-business/', 'website platform comparison')} goes through how each platform handles this.</p>
<p><b>Cheap shared hosting.</b> If the server takes a second just to start sending the page, everything else waits. The Web Almanac found only 44% of mobile pages had a good time to first byte. A caching layer and a CDN fix most of this for a few dollars a month.</p>
<p><b>Fonts.</b> Four weights of two custom fonts, loaded from someone else's server, often hold up the headline. Two weights, self-hosted, with <code>font-display: swap</code>, is plenty.</p>"""),

            ("Quick wins you can make this week", f"""<p>None of these need a rebuild. A competent web developer can do most of them in a day, and on WordPress some are plugin settings.</p>
<!--fig:wins-->
<p>For LCP specifically, {SRC['lcp']} breaks the delay into parts: server response, how soon the browser discovers the image, how long it takes to download, and how long until it's painted. That's useful because it tells you whether to fix hosting, the image or the code in front of it. For tap delays, {SRC['inp']} explains how long JavaScript tasks block the page from responding.</p>
<p>Then retest the same pages on the same phone. Field data in Search Console updates on a rolling 28-day window, so give it four weeks before you judge.</p>"""),

            ("Is it worth fixing a slow website, or should you rebuild?", f"""<p>This is the question owners actually face, and the honest answer depends on what's underneath.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Situation</th><th>Our usual call</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Decent platform, failing mostly on LCP from big images</td><td>Fix in place</td><td>Image work and caching often get you to good in a few days of work</td></tr>
<tr><td>Failing INP with lots of plugins and widgets</td><td>Fix in place, cut scripts</td><td>Removing third-party code is cheap and usually fixes it</td></tr>
<tr><td>Heavy page builder, 60+ plugins, theme from 2018</td><td>Rebuild</td><td>You'll pay for tuning every year and still sit in Needs improvement</td></tr>
<tr><td>Site also fails on phone usability and looks dated</td><td>Rebuild</td><td>Speed, mobile layout and conversion work get done once</td></tr>
<tr><td>Site you can't log into or don't own</td><td>Rebuild, carefully</td><td>Get your domain and content back first, then move</td></tr>
</tbody></table></div>
<p>If you do rebuild, protect your rankings on the way out with proper redirects. Our {L('/blog/website-redesign-without-losing-seo-rankings/', 'redesign without losing rankings')} guide covers that, and {L('/blog/how-much-does-a-website-cost-the-woodlands/', 'what a website costs in The Woodlands')} gives you realistic budgets. If you're keeping the site, speed upkeep belongs in your monthly care plan; {L('/blog/website-maintenance-cost-houston/', 'website maintenance costs in Houston')} explains what that should include.</p>
<p>Picture a pest control company in Conroe with a WordPress site. Their homepage has a five-image slider, a chat widget, a reviews carousel and a Facebook feed embed. That's a very fixable site. Kill the slider, delay the chat widget until someone scrolls, replace the live Facebook embed with a static image linking to the page, and LCP could plausibly drop by half without touching the design. Now picture the same company on a builder theme where every page loads a megabyte of animation code. That one is a rebuild.</p>"""),

            ("What we'd track after the fixes", f"""<p>Speed is a means. Track the things it's supposed to move.</p>
<!--fig:impact-->
<p>Watch the Core Web Vitals report in Search Console monthly. In GA4, compare mobile engagement rate and conversions before and after, on the same pages. Track phone calls from the site, since a faster page should mean more taps on the phone number; our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls in GA4')} shows how. If you run ads, watch landing page experience in the Quality Score columns over the next month.</p>
<p>Mistakes we see most: chasing a 100 lab score on the homepage while service pages stay slow, installing three “speed” plugins that fight each other, testing only on desktop, and letting a marketing tool vendor add a script “just to try it” that never gets removed.</p>
<p>We build sites in The Woodlands that are fast by default, because performance is much cheaper to design in than to add later. If you'd like a senior strategist to look at your site and goals and lay out a custom plan, <a href="/contact/">get in touch</a>. You can also read more about our {L(WEB, 'web design and SEO work')}.</p>"""),
        ],
        "faq": [
            ("What is a good PageSpeed Insights score for a small business website?",
             "The 0 to 100 score is a lab simulation, so treat it as a guide. Above 90 is good, 50 to 89 needs work, and below 50 is poor. What matters more is the real-user section at the top of the report: LCP under 2.5 seconds, INP under 200 milliseconds and CLS under 0.1. A site can score 70 in the lab and still pass Core Web Vitals for real Houston visitors."),
            ("Why is my website fast on my computer but slow on my phone?",
             "Your office computer has a fast processor and usually a wired or Wi-Fi connection. A phone on cellular data has less processing power and a slower, less stable connection, so heavy images and JavaScript hurt far more. Google judges your site mainly on mobile, so test on a mid-range phone with Wi-Fi off. The gap you notice is the gap your customers feel."),
            ("How long does it take Google to see Core Web Vitals improvements?",
             "Search Console's Core Web Vitals report uses Chrome field data over a rolling 28-day window, so a fix usually takes about four weeks to show fully. You can confirm the fix right away with lab tests in PageSpeed Insights, then use Search Console's Validate Fix button and wait for the field numbers to catch up. Don't judge results in the first week."),
            ("How much does it cost to speed up a website in Houston?",
             "In our experience, basic speed work on a decent WordPress site, such as image compression, caching, removing unneeded plugins and setting up a CDN, runs from a few hundred dollars to about $2,000 depending on how many pages and templates are involved. If the theme or page builder is the problem, tuning gets expensive and a rebuild is often the better value. Ask for before and after Core Web Vitals numbers."),
            ("Do website speed plugins actually work?",
             "Caching and image optimization plugins help, especially on WordPress, and one good plugin of each kind is usually enough. They can't fix a heavy theme, a slider loading five giant photos or a pile of third-party widgets. Running several speed plugins at once often causes conflicts and broken pages. Fix the biggest causes first, then use one plugin to handle caching and compression."),
        ],
        "figures": {
            "targets": {
                "type": "stats",
                "title": "Core Web Vitals: the targets to hit",
                "stats": [["2.5s", "Largest Contentful Paint or faster"], ["200ms", "Interaction to Next Paint or faster"], ["0.1", "Cumulative Layout Shift or less"], ["75%", "of visits must meet all three"]],
                "note": "Source: Google Web Vitals documentation. Mobile and desktop are measured separately.",
                "alt": "Core Web Vitals targets for business websites in Houston and The Woodlands: LCP 2.5 seconds, INP 200 milliseconds, CLS 0.1",
                "caption": "These are Google’s published thresholds. Pass all three at the 75th percentile and the page counts as good.",
            },
            "passrate": {
                "type": "bars",
                "title": "Share of websites with good Core Web Vitals",
                "sub": "Real Chrome user data, July 2025",
                "items": [["All three metrics, mobile", 48, "48%"], ["All three metrics, desktop", 56, "56%"], ["Good LCP, mobile", 62, "62%"], ["Good INP, mobile", 77, "77%"], ["Good CLS, mobile", 81, "81%"]],
                "highlight": [0, 2],
                "note": "Source: HTTP Archive Web Almanac 2025, Performance chapter.",
                "alt": "Bar chart of how many websites pass Core Web Vitals on mobile and desktop, context for Houston and The Woodlands business sites",
                "caption": "LCP, the big first image or headline, is the metric most sites fail.",
            },
            "weight": {
                "type": "bars",
                "title": "Where the weight goes on a typical mobile homepage",
                "sub": "Median mobile home page, 2025, in kilobytes",
                "items": [["Whole page", 2559, "2,559 KB"], ["Images", 911, "911 KB"], ["JavaScript", 632, "632 KB"], ["A lean service-business homepage", 900, "~900 KB"]],
                "highlight": [3],
                "note": "First three rows: Web Almanac 2025. Last row is an illustrative example of a target, not a measured median.",
                "alt": "Bar chart of median mobile web page weight compared with a lean service business homepage in Houston and The Woodlands",
                "caption": "A local service homepage rarely needs more than a third of the median page’s weight.",
            },
            "testing": {
                "type": "steps",
                "title": "How to test your site speed so the result means something",
                "steps": [["Field data first", "PageSpeed Insights top section: what real Chrome users experienced."], ["Search Console", "Experience > Core Web Vitals, Mobile report, failing metric by URL group."], ["A real phone", "Mid-range Android, Wi-Fi off, opened from a Google search."], ["Money pages", "Ad landing pages and top service pages, not just the homepage."], ["Retest in 28 days", "Field data is a rolling 28-day window. Judge after a month."]],
                "alt": "Five steps to test website speed for a Houston or The Woodlands business using PageSpeed Insights, Search Console and a real phone",
                "caption": "Lab scores move around from run to run. Real-user data is what Google ranks on.",
            },
            "culprits": {
                "type": "compare",
                "title": "Slow site vs. fast site: what’s usually different",
                "left": {"title": "What slow sites carry", "items": ["Camera-size photos and a homepage slider", "Autoplay background video", "Chat, reviews, heatmap and pixel scripts", "Heavy page builder theme", "Cheap shared hosting, no caching", "Four custom font weights"]},
                "right": {"title": "What fast sites do", "items": ["One compressed, preloaded hero image", "Video only when someone taps play", "Scripts audited yearly, extras delayed", "Lean theme or custom build", "Caching plus a CDN", "Two font weights, self-hosted"]},
                "alt": "Comparison of what makes small business websites slow versus fast for companies in Houston and The Woodlands",
                "caption": "Most slow local sites are slow for the same five or six reasons.",
            },
            "wins": {
                "type": "checklist",
                "title": "Speed fixes that don’t need a rebuild",
                "sub": "Ordered by how often they move the needle",
                "items": ["Resize and compress every image, serve WebP or AVIF", "Preload the hero image, never lazy-load it", "Lazy-load images below the first screen", "Replace the slider with one strong photo", "Remove scripts nobody uses; delay chat widgets", "Turn on page caching and a CDN", "Set width and height on images and embeds", "Cut fonts to two weights, self-hosted"],
                "alt": "Checklist of website speed fixes for small business sites in Houston and The Woodlands",
                "caption": "Work top to bottom and retest after each change so you know what helped.",
            },
            "impact": {
                "type": "funnel",
                "title": "What a slow landing page can cost from ad clicks",
                "stages": [["1,000 mobile ad clicks", "1,000"], ["Page loads in time to be seen", "880"], ["Visitor scrolls or taps", "620"], ["Calls or submits a form", "62"], ["Booked job", "~25"]],
                "note": "Illustrative example. Every lost visitor at the top was a click you already paid for.",
                "alt": "Funnel showing how page speed affects leads from Google Ads clicks for a Houston or The Woodlands service business",
                "caption": "Speed losses happen at the top of the funnel, before anyone sees your offer.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: mobile-first design
    {
        "slug": "mobile-first-design-houston-service-businesses",
        "date": "2025-07-03",
        "modified": "2026-11-28",
        "title": "Mobile-First Web Design for Houston Service Businesses: The Phone Visitor Checklist",
        "seo_title": "Mobile-First Web Design for Houston Service Businesses",
        "desc": "Mobile-first web design for Houston and The Woodlands service businesses: tap-to-call, short forms, thumb-sized buttons and a phone test you can run today.",
        "category": "Websites",
        "icons": ["Google", "Google Ads", "Google Business Profile"],
        "art": "b4",
        "hero": "phone",
        "hero_alt": "Illustration of a smartphone for a guide to mobile-first web design for Houston and The Woodlands service businesses",
        "related": ["how-fast-should-your-website-load", "what-makes-a-homepage-convert", "turn-your-website-into-a-lead-machine"],
        "sections": [
            (None, f"""<p>Picture a homeowner in Cypress at 6:40 on a July evening. The upstairs AC just quit, it's 94 degrees outside, and she's searching “AC repair near me” on her phone with one hand while holding a toddler with the other. She'll give your site about as long as it takes to find a phone number. If she has to pinch, zoom or hunt, she hits back and calls the next company.</p>
<p>That visit is the one your website exists for.</p>
<p><b>Short answer:</b> mobile-first web design means planning every page for a phone screen and a thumb first, then adapting it for larger screens. For a service business, that means a tap-to-call button that's always visible, your service area and proof on the first screen, forms with four fields or fewer, and buttons big enough to hit without zooming.</p>
<p>This guide walks through a phone visit, screen by screen, with what to put where. It's about layout and the path to a call. For load times, see {L(P1, 'how fast your website should load')}. For screen readers and ADA risk, see {L(P3, 'why website accessibility matters')}.</p>"""),

            ("Why mobile-first matters more for service businesses", f"""<p>Nationally, phones aren't as dominant as people assume. {SRC['stat']} put US web traffic in October 2026 at about 52% desktop and 45% mobile. That figure includes everyone at a desk all day. Local service searches skew much harder toward phones, and in home service accounts we've run, phones usually account for well over half of site visits and an even larger share of calls. Check your own GA4 under <i>Reports &gt; Tech &gt; Tech details</i>, broken down by device category.</p>
<!--fig:pew-->
<p>Some of your customers don't have a computer at all. {SRC['pew']} found 91% of US adults own a smartphone and 16% are “smartphone dependent,” with no home broadband. That rises to 27% of adults under 30, 28% of Hispanic adults and 34% of adults in households earning under $30,000. In a metro as large and as Hispanic as Houston, a big slice of your market may only ever see the phone version of your site. If you run Spanish ads, the Spanish pages need the same mobile care; our {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Hispanic marketing guide')} covers that side.</p>"""),

            ("Does Google rank my site based on the mobile version?", f"""<p>Yes. Google {SRC['mfi']} by July 5, 2024, which means it crawls and indexes the smartphone version of your pages for nearly every site, even for searches on a desktop. Content that's hidden or missing on your mobile version is, for Google's purposes, mostly missing.</p>
<p>That has practical consequences. If your desktop service page has 800 words about drain cleaning and the mobile version cuts it to a headline and a button “to keep it clean,” Google mostly sees the short version. Accordions and tabs are fine (Google reads content inside them), but deleting content for mobile is not.</p>
<p>One thing that changed: Google {SRC['mu']} in December 2023. There's no official “mobile-friendly” badge to chase anymore. Lighthouse in Chrome and your own thumb are the tests now. Google still penalizes intrusive pop-ups on mobile; its {SRC['interst']} specifically calls out pop-ups that cover the main content right after someone arrives from search.</p>"""),

            ("The 10-second phone test", f"""<p>Before any redesign, run this on your own site. Use your phone, Wi-Fi off, starting from a Google search for your main service and town, like “roof repair Kingwood” or “pool cleaning The Woodlands.” Better yet, hand the phone to someone who's never seen your site and watch them.</p>
<!--fig:test-->
<p>Most sites fail at step two or three. The phone number is in the header as plain text that isn't tappable, or it's tappable but tiny and next to the menu icon. The first screen is a stock photo of a smiling family and the word “Welcome.” Nobody can tell what town you serve.</p>"""),

            ("What should be on the first screen of a mobile site?", f"""<p>The first screen on a phone is roughly 390 by 700 pixels on a common iPhone and similar on Android. After the browser bar and your header, you get maybe five or six lines of text and one button. Spend them carefully.</p>
<!--fig:firstscreen-->
<p>A good first screen for, say, a garage door company in Pearland reads something like this:</p>
<blockquote><p>“Garage door repair in Pearland, Friendswood and Clear Lake. Same-day service, 1,200+ Google reviews. [Call (281) ...] [Get a quote]”</p></blockquote>
<p>Service, towns, proof, two ways to act. Compare that with a full-screen video of a garage door opening and closing slowly, with “Quality You Can Trust” over it. Same company, very different phone calls.</p>
<p>Keep the hero photo, if you use one, short and real: your truck, your crew, a finished job. On a phone, a tall hero image pushes everything useful below the fold. Our post on {L('/blog/what-makes-a-homepage-convert/', 'what makes a homepage convert')} goes deeper on the copy.</p>"""),

            ("How to set up tap-to-call and click-to-text the right way", f"""<p>A phone number on a mobile site should always be a link. In HTML that's <code>&lt;a href="tel:+17135550100"&gt;</code>, written in full international format so it dials correctly from any phone. Most website builders have a phone button block that does this for you.</p>
<p>Details that matter more than they look:</p>
<ul>
<li>Make a sticky call bar: a slim bar fixed to the bottom of the screen with “Call” and “Text” or “Get a quote.” The thumb lives at the bottom of the phone. Top-right corners are the hardest place to reach one-handed.</li>
<li>Use the same number everywhere, matching your Google Business Profile. If you use call tracking, use a tracking setup that swaps numbers dynamically so your listing and site stay consistent. Our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} explains how.</li>
<li>Label the button with what happens: “Call now, we answer 24/7” or “Call the office (8 to 6).” If nobody answers after hours, say so and offer a form or text.</li>
<li>Add click-to-text if you can answer texts. A lot of people under 40 would rather text a photo of the leak than talk. Use an <code>sms:</code> link or a texting service, and make sure someone is watching that inbox.</li>
<li>Track every tap as a conversion in GA4 and Google Ads. Otherwise your best leads look like zero.</li>
</ul>
<p>If calls do come in, the clock starts. Our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} covers what happens next.</p>"""),

            ("How big should buttons be on a mobile website?", f"""<p>Bigger than your designer thinks. The accessibility standard {SRC['wcag22']} sets a minimum target size of 24 by 24 CSS pixels for anything you tap, with exceptions for links inside text. The platform makers ask for more: {SRC['apple']} recommend at least 44 by 44 points, and {SRC['android']} says 48 by 48 density-independent pixels.</p>
<!--fig:targets-->
<p>We treat 24 pixels as the floor and 44 to 48 as the target for anything that matters, like call buttons, menu toggles, form fields and the submit button. Give them space too. Two small links stacked tightly in a footer (“Privacy” and “Terms”) are fine. The “Call” and “Directions” buttons side by side with three pixels between them are not.</p>
<p>Body text should be at least 16 pixels. That's also the size at which iPhones stop auto-zooming when someone taps into a form field, which is a quiet reason so many mobile forms feel broken: the font in the input is 14 pixels, the page zooms in, and the submit button disappears off the side of the screen.</p>"""),

            ("Mobile forms that people actually finish", f"""<p>Every field you add costs you leads. On a phone, it costs more, because typing is slow and autocorrect fights you on street names like Kuykendahl.</p>
<!--fig:form-->
<p>Rules we follow on mobile forms for service businesses:</p>
<ul>
<li>Four fields or fewer to start: name, phone, ZIP or town, and what you need. Get the address on the call.</li>
<li>Use the right input types so the phone shows the right keyboard. <code>type="tel"</code> gives a number pad, <code>type="email"</code> puts the @ in reach, and <code>autocomplete</code> attributes let the phone fill in name and phone in one tap.</li>
<li>Use buttons or a dropdown for “What do you need?” instead of a blank box. “AC not cooling / Maintenance / New system / Other” is faster than typing.</li>
<li>Put labels above fields, not inside them as placeholder text that vanishes once you start typing.</li>
<li>Show errors next to the field, in words, and keep what the person already typed.</li>
<li>Skip the CAPTCHA puzzle if you can; use invisible spam protection instead.</li>
<li>After submitting, show a real confirmation with what happens next and the phone number again.</li>
</ul>
<p>Picture a remodeler in Sugar Land whose quote form has eleven fields, including budget, square footage and “how did you hear about us.” On a desktop, a determined homeowner might finish it. On a phone, most will quit around field four. Cut it to four and ask the rest on the call. That's the trade we recommend almost every time. For form tracking, see our guide on {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls')}.</p>"""),

            ("Desktop-first vs. mobile-first: what changes on the page", f"""<p>Most service business sites in Houston were designed on a big monitor and then “made responsive,” which usually means the columns stack. Stacking isn't the same as designing for a phone.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Page element</th><th>Desktop-first habit</th><th>Mobile-first version</th></tr></thead>
<tbody>
<tr><td>Header</td><td>Logo, eight menu items, phone number as plain text</td><td>Small logo, menu icon, tappable call button</td></tr>
<tr><td>Hero</td><td>Full-screen photo or video with a slogan</td><td>Short image, service plus towns, proof, two buttons</td></tr>
<tr><td>Services</td><td>Three-column grid of icons</td><td>Stacked list with short descriptions and links to each service page</td></tr>
<tr><td>Reviews</td><td>Auto-rotating carousel</td><td>Three short reviews, static, with names and towns</td></tr>
<tr><td>Service area</td><td>Embedded Google map</td><td>A plain list of towns and ZIPs (faster, and Google can read it)</td></tr>
<tr><td>Contact</td><td>Long form at the bottom of the page</td><td>Sticky call bar plus a four-field form</td></tr>
<tr><td>Pop-ups</td><td>Newsletter pop-up after 5 seconds</td><td>None on arrival; a small banner at most</td></tr>
</tbody></table></div>
<!--fig:compare-->"""),

            ("Service area pages built for phone searches", f"""<p>Phone searches are local by nature. “Near me” queries and town names come from people standing in the area they want served. A Woodlands-based company that also works in Spring, Conroe, Tomball and Magnolia should have a page for each town it genuinely serves, each one fast and useful on a phone.</p>
<!--fig:area-->
<p>Each town page should open with the service and town, show reviews from customers in that area if you have them, list the neighborhoods (Creekside Park, Gleannloch Farms, Grand Central Park), give real drive or response times, and put the call button on screen. Don't copy the same text and swap the town name; Google sees through that and so do customers. Our guide to {L('/blog/power-of-local-landing-pages/', 'local landing pages')} has a template, and {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the map pack')} covers the Google Business Profile side, which is where many phone searchers call you without visiting your site at all.</p>"""),

            ("A first-month plan for a mobile-first refresh", f"""<p>You don't need a full redesign to fix most of this. Here's how we'd sequence it for an existing site.</p>
<p><b>Week 1:</b> run the phone test on your homepage and top three service pages. Pull GA4 device data and Google Ads device reports to see how much traffic and how many conversions come from phones. Set up call-tap and form tracking if it's missing.</p>
<p><b>Week 2:</b> fix the header and first screen. Tappable number, sticky call bar, service plus towns in the first lines, one short real photo. Remove the arrival pop-up.</p>
<p><b>Week 3:</b> cut forms to four fields, fix input types and font sizes, and check every button against the 44-pixel target. Replace carousels with static content.</p>
<p><b>Week 4:</b> fix speed issues on those same pages (see {L(P1, 'our speed guide')}), then compare calls and form fills from mobile against the month before.</p>
<p>If the site fights you at every step, it may be time for a rebuild; {L('/blog/signs-your-website-needs-a-redesign/', 'signs your website needs a redesign')} will help you decide. Mistakes we see most: a sticky bar that covers the cookie notice and the submit button at once, chat widgets that pop over the call button, tracking numbers that don't match the Google listing, and mobile pages with half the content of desktop.</p>
<p>Our team in The Woodlands designs sites phone-first for service businesses across Greater Houston as part of our {L(WEB, 'web design and SEO work')}. If you'd like a senior strategist to look at your site and goals and put together a custom plan, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is the difference between responsive design and mobile-first design?",
             "Responsive design means a site adjusts its layout to fit any screen size, usually by stacking columns. Mobile-first is a way of planning: you decide what a phone visitor needs first, design that, then add to it for bigger screens. Most mobile-first sites are responsive, but plenty of responsive sites were planned on a desktop and simply shrink, which is why their phone versions feel cramped and buried."),
            ("Should my phone number be at the top of my website on mobile?",
             "Yes, and it should be tappable. Put a call button in the header and, for most service businesses, a slim sticky bar at the bottom of the screen with Call and Quote buttons, since that's where the thumb reaches easily. Use the same number as your Google Business Profile, and track taps as conversions in GA4 and Google Ads so you can see which pages produce calls."),
            ("How many fields should a contact form have on a mobile website?",
             "For a Houston service business, start with four or fewer: name, phone, ZIP code or town, and what the customer needs, ideally as buttons rather than a blank box. Ask for the address, budget and details on the phone. Use phone and email input types so the right keyboard appears, keep labels above fields and make text at least 16 pixels so iPhones don't zoom in."),
            ("Do pop-ups hurt my website on mobile?",
             "Pop-ups that cover the main content as soon as someone lands from Google can hurt both rankings and leads. Google's guidance specifically warns against intrusive interstitials on mobile. Legally required notices like cookie consent are treated differently. If you want to promote an offer, use a small banner that doesn't block the page, or show it after someone has scrolled and read for a while."),
            ("How do I check if my website is mobile friendly now that Google's test is gone?",
             "Google retired its Mobile-Friendly Test and the Search Console Mobile Usability report in December 2023. Use Lighthouse in Chrome's developer tools for an automated check, the Core Web Vitals report in Search Console for real-user speed, and most importantly your own phone. Search for your service and town, open your site with Wi-Fi off and see if you can call within ten seconds."),
        ],
        "figures": {
            "pew": {
                "type": "stats",
                "title": "Who relies on a phone to get online",
                "stats": [["91%", "of US adults own a smartphone"], ["16%", "are smartphone-only, no home broadband"], ["28%", "of Hispanic adults are smartphone-only"], ["34%", "in homes under $30K are smartphone-only"]],
                "note": "Source: Pew Research Center, survey Feb. 5 to June 18, 2025, published Jan. 8, 2026.",
                "alt": "Statistics on smartphone ownership and smartphone-only internet users relevant to mobile web design for Houston and The Woodlands businesses",
                "caption": "For a share of Houston customers, the phone version is the only version of your site.",
            },
            "test": {
                "type": "steps",
                "title": "The 10-second phone test",
                "sub": "Wi-Fi off, starting from a Google search for your service and town",
                "steps": [["Does it load?", "Headline and phone number visible by the count of three."], ["What and where?", "Service and towns readable without zooming."], ["Can I call?", "A tappable call button within thumb reach."], ["Can I trust you?", "Reviews, license or years in business on screen one or two."], ["Can I ask?", "A short form or text option that works one-handed."]],
                "alt": "Five-step mobile website test for service businesses in Houston and The Woodlands",
                "caption": "Hand your phone to someone who hasn’t seen your site and watch where they get stuck.",
            },
            "firstscreen": {
                "type": "checklist",
                "title": "What belongs on the first screen of a phone visit",
                "items": ["Service in plain words, not a slogan", "The towns you serve", "Proof: review count, rating or license", "A tappable call button", "A second action: quote, book or text", "One short, real photo, or none", "No arrival pop-up", "Hours or “answering now” if true"],
                "alt": "Checklist of what to put on the first mobile screen of a service business website in Houston and The Woodlands",
                "caption": "On a phone you get about five lines and one or two buttons above the fold.",
            },
            "targets": {
                "type": "bars",
                "title": "How big a tap target should be",
                "sub": "Minimum sizes from the standards and platform guidelines",
                "items": [["WCAG 2.2 minimum (AA)", 24, "24 px"], ["Apple guideline", 44, "44 pt"], ["Android guideline", 48, "48 dp"]],
                "highlight": [1, 2],
                "note": "Sources: W3C WCAG 2.2, Apple Human Interface Guidelines, Android developer docs. Units differ slightly but are roughly comparable.",
                "alt": "Bar chart of minimum tap target sizes for mobile buttons on Houston and The Woodlands service business websites",
                "caption": "Treat 24 pixels as the floor and 44 to 48 as the target for call and submit buttons.",
            },
            "form": {
                "type": "funnel",
                "title": "Why short forms win on a phone",
                "stages": [["Visitors who start the form", "100"], ["Finish a 4-field form", "~60"], ["Finish an 11-field form", "~20"]],
                "note": "Illustrative example. Measure your own completion rate in GA4 before and after cutting fields.",
                "alt": "Funnel comparing mobile form completion for short and long forms on a Houston or The Woodlands service website",
                "caption": "Get the essentials on the form and the rest on the phone.",
            },
            "compare": {
                "type": "compare",
                "title": "Squeezed desktop site vs. mobile-first site",
                "left": {"title": "Desktop design, squeezed", "items": ["Phone number as plain text", "Full-screen video hero", "Rotating review carousel", "Embedded map as the service area", "Eleven-field form at the bottom", "Pop-up on arrival"]},
                "right": {"title": "Designed for the phone", "items": ["Sticky Call and Quote bar", "Service, towns and proof on screen one", "Three static reviews with towns", "Plain list of towns served", "Four-field form with the right keyboards", "No pop-up blocking the page"]},
                "alt": "Comparison of a desktop-first website and a mobile-first website for a Houston or The Woodlands service business",
                "caption": "Stacking columns isn’t the same as designing for a thumb.",
            },
            "area": {
                "type": "map",
                "title": "One town page for each place you really serve",
                "sub": "Example service area for a home service company based in The Woodlands",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Magnolia", "Shenandoah"],
                "note": "Illustrative example. Build pages only for towns your crews actually cover.",
                "alt": "Map of service area pages for a mobile-first website covering The Woodlands, Spring, Conroe, Tomball and Magnolia near Houston",
                "caption": "Phone searches include a town name or “near me,” so each real service town deserves a fast page.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: accessibility
    {
        "slug": "website-accessibility-matters",
        "date": "2026-04-09",
        "modified": "2026-11-28",
        "title": "Website Accessibility: Why It Matters for Houston Businesses (ADA, SEO and What to Fix First)",
        "seo_title": "Website Accessibility: Why It Matters for SEO and the ADA",
        "desc": "Does your Houston or The Woodlands business website need to be ADA accessible? Lawsuit data, WCAG basics, overlay risks, SEO overlap and what to fix first.",
        "category": "Websites",
        "icons": ["Google", "Search Console", "YouTube"],
        "art": "b6",
        "hero": "shield",
        "hero_alt": "Illustration of a shield for a guide to website accessibility and ADA risk for Houston and The Woodlands businesses",
        "related": ["how-fast-should-your-website-load", "mobile-first-design-houston-service-businesses", "website-copy-that-sells"],
        "sections": [
            (None, f"""<p>Myth: accessibility lawsuits are a big-company problem.</p>
<p>In 2025, 64% of the companies hit with digital accessibility lawsuits had under $25 million in annual revenue, according to {SRC['usable']}. Plaintiffs' firms use automated scanners, and scanners don't check your revenue first.</p>
<p><b>Short answer:</b> yes, if your business serves the public, your website should be accessible to people with disabilities. The Justice Department's position is that the ADA applies to businesses' websites, and the common benchmark is WCAG 2.1 or 2.2 Level AA. Fixing contrast, alt text, form labels and keyboard access covers most of the risk, and it helps SEO too.</p>
<p>This post covers the risk, the rules and the fix list. We're marketers, not lawyers, so treat this as a practical guide and talk to an attorney about your specific exposure. Two related guides: {L(P1, 'how fast your website should load')} and {L(P2, 'mobile-first design for service businesses')}. Several of the fixes overlap.</p>"""),

            ("Does my small business website need to be ADA compliant?", f"""<p>The ADA doesn't contain a line saying “websites must meet WCAG.” What exists is the Justice Department's view, laid out in its {SRC['adaweb']} from March 2022, that businesses open to the public must provide full and equal access to their goods and services, and that this applies to what they offer online. As of late 2026, that guidance is still posted on ADA.gov.</p>
<p>The guidance doesn't mandate one technical standard for private businesses. It gives flexibility and points to WCAG and the federal Section 508 standards as helpful benchmarks. In practice, courts, settlement agreements and plaintiffs' demand letters almost always reference WCAG Level AA, so that's the target we build to.</p>
<p>The guidance also lists the barriers it has in mind, and they're refreshingly concrete: poor color contrast, using color alone to show information, images without alt text, videos without captions, forms without labels or clear error messages, and menus that only work with a mouse.</p>
<p>For a Houston service business, “the public” means your customers. A dental office in Sugar Land, a restaurant on Market Street and an HVAC company in Humble all offer services to the public, and their websites are how many people book.</p>"""),

            ("How common are website accessibility lawsuits?", f"""<!--fig:lawsuits-->
<p>Common, and concentrated. UsableNet counted 5,114 digital accessibility lawsuits in 2025: 3,195 in federal court and 1,919 in New York and California state courts. About 1,427 targeted companies that had been sued before, so fixing your site after the first demand letter matters as much as before it.</p>
<p>Most suits land on online sellers. eCommerce made up 70% of filings and food service 21%, with healthcare, fitness and most other categories at 2% or less. New York and Florida lead in volume. The report doesn't break out Texas, and a plumbing company in Tomball with no online store is at lower risk than a boutique in The Woodlands that ships nationwide. Lower isn't zero, and anyone who sells or books online to customers in New York, Florida or California should take this seriously.</p>
<!--fig:industry-->"""),

            ("What do the WebAIM numbers say about the average website?", f"""<p>Most sites fail, and the failures are boringly predictable. The {SRC['webaim']} tested the home pages of the top million websites in February 2026 and found detectable WCAG failures on 95.9% of them, up from 94.8% the year before. The average page had 56.1 errors.</p>
<!--fig:errors-->
<p>Six error types account for the vast majority of what automated tools find, and every one of them is something a decent web designer can fix. Low-contrast text was on 83.9% of home pages. Missing alt text, 53.1%. Form fields without labels, 51%. Links and buttons with no text (often an icon-only phone or social link) were close behind.</p>
<p>One finding we found telling: pages using ARIA, the code meant to help screen readers, averaged 59.1 errors versus 42 on pages without it. Bolted-on accessibility code done badly makes things worse. That's a theme you'll see again below.</p>"""),

            ("What is WCAG, and which version should I follow?", f"""<p>WCAG (Web Content Accessibility Guidelines) is the W3C's standard. It has three levels: A (the basics), AA (the standard most laws and settlements reference) and AAA (stricter, rarely required for whole sites).</p>
<p>{SRC['wcag22']} became a W3C Recommendation on October 5, 2023. It adds nine success criteria to 2.1, including a minimum tap target size of 24 by 24 pixels, focus indicators that aren't hidden behind sticky headers, and logins that don't depend on solving a puzzle or remembering a code. It also dropped one obsolete criterion about code parsing. Build to 2.2 AA and you also meet 2.1 AA.</p>
<div class="bp-tbl"><table>
<thead><tr><th>WCAG principle</th><th>What it means</th><th>Typical fix on a service business site</th></tr></thead>
<tbody>
<tr><td>Perceivable</td><td>People can see or hear the content in some form</td><td>Alt text on job photos, captions on YouTube and Reels videos, text contrast of at least 4.5:1</td></tr>
<tr><td>Operable</td><td>Everything works with a keyboard and without precise tapping</td><td>Menu opens with Tab and Enter, visible focus outline, call buttons 24 px or larger</td></tr>
<tr><td>Understandable</td><td>Content and forms are predictable and clear</td><td>Labels on every form field, errors explained in words, page language set</td></tr>
<tr><td>Compatible (WCAG's fourth principle)</td><td>Works with assistive tech like screen readers</td><td>Real buttons and links instead of clickable divs, headings in order, ARIA only where needed</td></tr>
</tbody></table></div>"""),

            ("When do Houston-area governments have to comply?", f"""<p>Government websites now have a specific legal standard, and it's useful context even for private businesses. In April 2024, the Justice Department adopted a Title II rule requiring state and local government websites and apps to meet WCAG 2.1 AA. An {SRC['ifr']} pushed the deadlines back a year. Per {SRC['t2']}, governments with a population of 50,000 or more now have until April 26, 2027, and smaller governments and special district governments until April 26, 2028.</p>
<!--fig:map-->
<p>Around Houston, that puts the City of Houston, Harris County, Montgomery County and larger cities like Sugar Land, Pearland, League City, Conroe and Baytown on the 2027 date. Smaller cities like Tomball, Magnolia, Montgomery and Humble fall under the 2028 date. Texas state agencies have had their own rule for years: {SRC['tac']} requires WCAG 2.0 AA.</p>
<p>Why should a private business care? Two reasons. If you sell to local governments, school districts or utility districts, expect accessibility language in contracts and RFPs. And when government sites standardize on WCAG 2.1 AA, that becomes the obvious yardstick everyone else gets measured against.</p>"""),

            ("Do accessibility overlay widgets make my website compliant?", f"""<p>No. Overlays are the little toolbar icons, usually a wheelchair symbol in a corner, sold on the promise that one line of code makes your site compliant. They don't fix the underlying code, and screen reader users often turn them off because they interfere with the tools they already use.</p>
<p>The Federal Trade Commission agreed in a very concrete way. In April 2025, {SRC['ftc']} required the company to pay $1 million and barred it from claiming its automated tool could make any website WCAG compliant without evidence. The FTC also said the company presented reviews as independent without disclosing its connections to the reviewers.</p>
<!--fig:overlay-->
<p>Overlays don't stop lawsuits either. UsableNet's monthly figures show well over a thousand 2025 lawsuits filed against sites that had an accessibility widget installed. They also add JavaScript, which hurts tap response times and speed, as we explain in {L(P1, 'our page speed guide')}.</p>"""),

            ("Does website accessibility help SEO?", f"""<p>Much of it does, because Google and screen readers read pages in similar ways. Both rely on text, structure and clear labels rather than visuals.</p>
<ul>
<li><b>Alt text</b> tells screen readers and Google Images what a photo shows. “Pool resurfacing project with tan pebble finish in Kingwood” helps both. “IMG_4471” helps neither.</li>
<li><b>Headings in order</b> (one H1, then H2s and H3s) let screen reader users jump between sections and help Google understand the page.</li>
<li><b>Descriptive link text</b> like “see our drain cleaning prices” beats “click here” for both audiences.</li>
<li><b>Captions and transcripts</b> make video content readable by search engines and people watching muted, which is most people on a phone.</li>
<li><b>Real text instead of text baked into images</b> means Google can read your offer and so can a screen reader.</li>
</ul>
<p>Accessible pages also tend to be clearer and easier to use, which helps conversion. It isn't a ranking shortcut. It's sound page building that happens to line up with what search engines need. For writing the words on those pages, see {L('/blog/website-copy-that-sells/', 'website copy that sells')}, and for AI search, our guide to {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT and AI search')} covers why clean structure matters there too.</p>"""),

            ("How to check your website's accessibility in one afternoon", f"""<p>You won't catch everything without an expert audit, but you can find the biggest problems yourself in a couple of hours.</p>
<!--fig:check-->
<p>Start with an automated checker like WAVE or Lighthouse's accessibility audit in Chrome. Then do the manual tests the tools can't: put the mouse away and Tab through your homepage, zoom to 200%, and turn on VoiceOver (iPhone: <i>Settings &gt; Accessibility &gt; VoiceOver</i>) or TalkBack on Android and listen to your contact page. Automated tools catch maybe a third to half of real issues in our experience. Keyboard and screen reader tests catch the rest of the important ones.</p>
<p>Who's on the other end of those tests? {SRC['cdc']} reported that more than 1 in 4 US adults, over 70 million people, had a disability in 2022, and 43.9% of adults 65 and older. If you serve retirees in The Woodlands, Kingwood or Montgomery, a large share of your customers deal with low vision, hand tremors or hearing loss. Bigger text and clear buttons are good customer service for them, legal risk aside.</p>"""),

            ("Who is responsible if my site is built on Wix, Squarespace or WordPress?", f"""<p>You are. The platform gives you the building blocks, and some are better than others, but the courts and the plaintiffs' firms look at the site your customers use, which carries your name.</p>
<p>Each platform shifts the work around. Hosted builders like Squarespace and Wix handle some basics in their templates, such as page language and reasonable heading structure, and leave contrast, alt text and form labels to whoever builds the pages. WordPress depends almost entirely on the theme and plugins, which range from careful to careless. A custom build is only as accessible as the developer's habits.</p>
<p>Practical steps: before you pick a theme or template, run a demo page through an automated checker. Ask your web designer, in writing, which WCAG level they build to and how they test. If they say “we install a plugin for that,” keep asking. And own your site's logins, so you can fix things fast if a letter arrives; our post on {L('/blog/get-website-domain-back-from-web-designer/', 'getting your domain back from a web designer')} explains why that matters. The {L('/blog/wordpress-vs-wix-vs-squarespace-vs-webflow-small-business/', 'platform comparison')} covers the rest of the trade-offs.</p>"""),

            ("What to fix first, in order", f"""<p>If you can't fix everything at once, here's the order we'd work in for a typical small business site. It's weighted toward what automated scanners flag (where demand letters come from) and what blocks people from calling or booking.</p>
<!--fig:fixorder-->
<p>Picture a med spa in The Woodlands with a booking widget from a third-party vendor. The site's own pages can be fixed by your web team, but the booking widget belongs to the vendor. Ask the vendor for its accessibility conformance report (often called a VPAT or ACR). If they don't have one, that's useful to know before a customer can't book.</p>
<p>Then add an accessibility statement page: what standard you aim for, when you last reviewed the site, and a phone number and email for anyone who has trouble. It's a good-faith signal, and it gives a customer a way to reach you before they reach a lawyer.</p>
<p>Keep it up. Every new blog post, photo and landing page can add errors. Put a quick check in your monthly maintenance routine; our guide to {L('/blog/website-maintenance-cost-houston/', 'website maintenance costs in Houston')} covers what a care plan should include.</p>
<p>We build accessibility into every site we design in The Woodlands rather than selling it as an add-on, because fixing it later costs more. If you'd like a senior strategist to review your site and goals and put together a custom plan, <a href="/contact/">get in touch</a>, or read about our {L(WEB, 'web design and SEO work')}.</p>"""),
        ],
        "faq": [
            ("Can a small business in Texas be sued over website accessibility?",
             "Yes. Federal ADA lawsuits can be filed against businesses anywhere in the country, including Houston and The Woodlands, and most website suits target companies with under $25 million in revenue. Volume is highest in New York, Florida and California, and online stores and restaurants are hit most. A local service business without online sales faces lower risk, but fixing common WCAG errors is cheap insurance. Ask an attorney about your situation."),
            ("How much does it cost to make a small business website accessible?",
             "In our experience, fixing the common issues on a typical 10 to 30 page small business site, such as contrast, alt text, form labels, headings and keyboard menus, runs from a few hundred dollars to a few thousand, depending on the platform and how many templates need changes. A formal audit by an accessibility specialist costs more. Building accessibility into a new site from the start costs far less than retrofitting."),
            ("Is WCAG 2.1 or WCAG 2.2 required for business websites?",
             "No law names a specific WCAG version for private business websites. The Justice Department points to WCAG as a helpful standard, and its rule for government sites uses WCAG 2.1 AA. Most settlements and demand letters reference 2.1 AA. WCAG 2.2, published in October 2023, adds nine criteria on top of 2.1, so building to 2.2 AA covers both and is what we recommend for new sites."),
            ("Do I need captions on my business's Facebook and YouTube videos?",
             "Captions on videos embedded on your website are part of WCAG AA, and they're on the Justice Department's list of common barriers. YouTube's automatic captions are a start but often garble names, street names and technical terms, so review and correct them. Captions also help with social video, since most people scroll with the sound off. Upload a corrected caption file or edit the auto captions before publishing."),
            ("What should I do if I get an ADA website demand letter?",
             "Don't ignore it and don't panic. Call an attorney who handles ADA defense before you respond or pay anything. Meanwhile, have your web team run an automated scan and fix the clear issues the letter cites, document what you changed and when, and add an accessibility statement with contact information. Don't rely on installing an overlay widget; companies using them still get sued."),
        ],
        "figures": {
            "lawsuits": {
                "type": "stats",
                "title": "Digital accessibility lawsuits in 2025",
                "stats": [["5,114", "lawsuits filed over websites and apps"], ["3,195", "in federal court"], ["1,427", "against companies sued before"], ["64%", "of defendants under $25M revenue"]],
                "note": "Source: UsableNet 2025 year-end digital accessibility lawsuit report.",
                "alt": "Statistics on 2025 website accessibility lawsuits relevant to small businesses in Houston and The Woodlands",
                "caption": "Small companies make up most defendants, and repeat suits are common.",
            },
            "industry": {
                "type": "bars",
                "title": "Which businesses get sued most",
                "sub": "Share of 2025 digital accessibility lawsuits by industry",
                "items": [["eCommerce", 70, "70%"], ["Food service", 21, "21%"], ["Healthcare, fitness, others", 2, "≤2% each"]],
                "highlight": [0, 1],
                "note": "Source: UsableNet 2025 year-end report.",
                "alt": "Bar chart of website accessibility lawsuits by industry, context for Houston and The Woodlands retailers, restaurants and service businesses",
                "caption": "Online stores and restaurants carry the most risk. Everyone else is a smaller target, not an exempt one.",
            },
            "errors": {
                "type": "bars",
                "title": "The six most common accessibility errors",
                "sub": "Share of the top million home pages with each error, February 2026",
                "items": [["Low-contrast text", 83.9, "83.9%"], ["Images missing alt text", 53.1, "53.1%"], ["Form fields without labels", 51.0, "51.0%"], ["Empty links", 46.3, "46.3%"], ["Empty buttons", 30.6, "30.6%"], ["Missing page language", 13.5, "13.5%"]],
                "highlight": [0, 1, 2],
                "note": "Source: WebAIM Million 2026.",
                "alt": "Bar chart of the most common website accessibility errors for business sites in Houston and The Woodlands",
                "caption": "All six are fixable by a web designer without a rebuild.",
            },
            "map": {
                "type": "map",
                "title": "Title II web accessibility deadlines around Houston",
                "sub": "Highlighted: governments over 50,000 population, due April 26, 2027",
                "highlight": ["Houston", "Sugar Land", "Pearland", "League City", "Conroe", "Baytown"],
                "note": "Smaller cities such as Tomball, Magnolia, Montgomery and Humble have until April 26, 2028. Harris and Montgomery counties are on the 2027 date. Check your entity's population.",
                "alt": "Map of ADA Title II website accessibility deadlines for Houston, Sugar Land, Pearland, Conroe and other Greater Houston governments",
                "caption": f"Dates per {SRC['t2']} after the April 2026 extension.",
            },
            "overlay": {
                "type": "compare",
                "title": "Overlay widget vs. fixing the site",
                "left": {"title": "Accessibility overlay", "items": ["One script added on top of the site", "Underlying code stays broken", "Can conflict with screen readers", "Adds JavaScript and slows taps", "Sites using them still get sued", "Monthly fee that never ends"]},
                "right": {"title": "Fixing the site itself", "items": ["Contrast, labels and alt text corrected", "Keyboard-friendly menus and forms", "Works with the tools people already use", "Often makes the site faster", "Documented fixes and a statement page", "Mostly a one-time cost plus upkeep"]},
                "alt": "Comparison of accessibility overlay widgets and real website accessibility fixes for Houston and The Woodlands businesses",
                "caption": "The FTC fined one overlay vendor $1 million over its compliance claims in 2025.",
            },
            "check": {
                "type": "steps",
                "title": "A one-afternoon accessibility check",
                "steps": [["Automated scan", "WAVE or Chrome Lighthouse on your top five pages."], ["Keyboard only", "Tab through the menu, forms and call button. Can you see where you are?"], ["Zoom to 200%", "Text reflows, nothing overlaps, no sideways scrolling."], ["Screen reader", "VoiceOver or TalkBack on your contact page and booking path."], ["Videos and PDFs", "Captions checked, PDFs readable or replaced with pages."]],
                "alt": "Five-step website accessibility check for small business sites in Houston and The Woodlands",
                "caption": "Automated tools catch part of the problem. The keyboard and screen reader tests catch the parts that block customers.",
            },
            "fixorder": {
                "type": "checklist",
                "title": "Accessibility fixes in priority order",
                "sub": "For a typical small business site",
                "items": ["Text contrast of at least 4.5:1", "Alt text on every meaningful image", "Labels on every form field", "Text or labels on icon-only links and buttons", "Menu and forms usable by keyboard, focus visible", "Headings in a logical order", "Captions on website videos", "Page language set; accessibility statement added"],
                "alt": "Priority checklist of website accessibility fixes for businesses in Houston and The Woodlands",
                "caption": "The first four cover most of what automated scanners flag.",
            },
        },
    },
]
