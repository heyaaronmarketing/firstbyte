"""Batch 25 (module y_a): three search posts for Houston and The Woodlands owners. How to get on the first page of
Google (three-roads explainer), an on-page SEO checklist with a before/after teardown, and a beginner's guided tour of
Google Search Console.

Research, first-page post: Google Search Central "Do you need an SEO?" ("No one can guarantee a #1 ranking on
Google"); Google SEO Starter Guide (changes can take a few hours to several months); Google Business Profile Help on
local ranking (relevance, distance, prominence; no way to pay for better local ranking; more reviews can help) and on
the guidelines for representing your business (no keyword-stuffed names, no P.O. boxes or virtual offices,
service-area businesses hide the address); Google Ads Help on Ad Rank (bid, ad and landing page quality, thresholds,
auction competitiveness, search context, assets) and on daily budgets (up to 2x on a day, 30.4x per month); Local
Services Ads Help (pay for leads, Google Verified badge).

Research, on-page post: Google's title link documentation (unique, descriptive, concise; truncated to device width;
Google may use h1 headings); snippet documentation (meta description sometimes used; no length limit); SEO Starter
Guide (no meta keywords; heading order doesn't matter; anchor text); image SEO guidance (alt text, descriptive file
names, near relevant text); link best practices (crawlable <a href>, descriptive anchors, every page linked from at
least one other); LocalBusiness structured data docs; Search Engine Journal on FAQ rich results no longer appearing
(May 7, 2026); Search Console Core Web Vitals help (LCP 2.5s, INP 200ms, CLS 0.1).

Research, Search Console post: Search Console Help on property types and verification (Domain property only via DNS;
keep the record), Performance report metrics and controls (search types incl. Web: text-based / multimodal; hourly to
monthly), common tasks (Branded / Non-branded query filter, data from March 11, 2025), custom annotations (120
characters, 200 per property, right-click the chart), Page indexing statuses and Validate fix (about two weeks), URL
Inspection (request indexing has a daily limit, no guarantee), Sitemaps (50MB / 50,000 URLs, statuses), Core Web
Vitals report (CrUX data, 28-day tracking), Insights report, Generative AI performance report (AI Overviews and AI
Mode, all properties as of Aug. 31, 2026); Search Engine Land on 16 months of data. Exact index-request quota is not
published, so it is left out.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # first-page post
    "needseo": A("https://developers.google.com/search/docs/fundamentals/do-i-need-seo", "Google’s own guide to hiring an SEO"),
    "starter": A("https://developers.google.com/search/docs/fundamentals/seo-starter-guide", "Google’s SEO Starter Guide"),
    "localrank": A("https://support.google.com/business/answer/7091?hl=en", "Google’s Business Profile help on local ranking"),
    "gbprules": A("https://support.google.com/business/answer/3038177?hl=en", "Google’s guidelines for representing your business"),
    "adrank": A("https://support.google.com/google-ads/answer/1722122?hl=en", "Google Ads Help on Ad Rank"),
    "budget": A("https://support.google.com/google-ads/answer/6385083?hl=en", "Google Ads Help on budgets"),
    "lsa": A("https://support.google.com/localservices/answer/6224841", "Local Services Ads Help"),
    # on-page post
    "title": A("https://developers.google.com/search/docs/appearance/title-link", "Google’s title link documentation"),
    "snippet": A("https://developers.google.com/search/docs/appearance/snippet", "Google’s snippet documentation"),
    "images": A("https://developers.google.com/search/docs/appearance/google-images", "Google’s image SEO guidance"),
    "links": A("https://developers.google.com/search/docs/crawling-indexing/links-crawlable", "Google’s link best practices"),
    "lbschema": A("https://developers.google.com/search/docs/appearance/structured-data/local-business", "Google’s LocalBusiness structured data docs"),
    "faqgone": A("https://www.searchenginejournal.com/google-drops-faq-rich-results/574429/", "Search Engine Journal"),
    "cwv": A("https://support.google.com/webmasters/answer/9205520", "Search Console’s Core Web Vitals help"),
    # search console post
    "verify": A("https://support.google.com/webmasters/answer/9008080", "Search Console Help on verification"),
    "perf": A("https://support.google.com/webmasters/answer/7576553", "Search Console Help on the Performance report"),
    "tasks": A("https://support.google.com/webmasters/answer/17010961?hl=en", "Google’s list of common Performance report tasks"),
    "notes": A("https://support.google.com/webmasters/answer/16530728", "Search Console Help on annotations"),
    "pages": A("https://support.google.com/webmasters/answer/7440203", "Search Console Help on the Page indexing report"),
    "inspect": A("https://support.google.com/webmasters/answer/9012289", "Search Console Help on URL Inspection"),
    "sitemaps": A("https://support.google.com/webmasters/answer/7451001", "Search Console Help on sitemaps"),
    "insights": A("https://support.google.com/webmasters/answer/16308503?hl=en", "Search Console Help on the Insights report"),
    "genai": A("https://support.google.com/webmasters/answer/16984139?hl=en", "Search Console Help on the generative AI report"),
    "sixteen": A("https://searchengineland.com/google-search-console-analytics-api-now-has-16-months-of-data-300430", "Search Engine Land"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = []

# ---------------------------------------------------------------------- post 1: three roads to page one
POSTS.append({
    "slug": "how-to-get-on-the-first-page-of-google",
    "title": "How to Get Your Business on the First Page of Google",
    "seo_title": "How to Get Your Business on the First Page of Google",
    "desc": "Three ways onto page one of Google for a Houston or The Woodlands business: the map pack, organic results and ads. What each takes, how long, and which first.",
    "category": "SEO",
    "icons": ["Google", "Google Business Profile", "Google Ads"],
    "art": "b1",
    "hero": "search",
    "hero_alt": "Illustration of a search bar for getting a Houston or The Woodlands business on the first page of Google",
    "related": ["rank-in-google-map-pack-houston", "what-is-seo-small-business", "seo-vs-paid-ads-woodlands-business"],
    "sections": [
        (None, f"""<p>Our verdict up front: most Houston businesses are trying to get onto page one by the slowest road available, and ignoring the two faster ones.</p>
<p><b>The short answer:</b> there are three ways onto the first page of Google. The map pack, which runs on your Google Business Profile, reviews and distance. The organic results, which run on your website’s pages, content and links and usually take months. And ads, which can show within days but stop when you stop paying. Most local businesses should work all three, in a specific order.</p>
<p>That order depends on what you sell, how far you drive and how much patience your cash flow has. This post lays out each road honestly, with what it takes and how long it usually runs, then gives you a decision table by business type for Houston and The Woodlands.</p>
<!--fig:roads-->
<p>One warning before anything else. Google says it plainly in {SRC['needseo']}: “No one can guarantee a #1 ranking on Google.” If someone on the phone promises you page one by a date, that’s your cue to hang up.</p>"""),

        ("What does “the first page of Google” actually mean for a local business?", f"""<p>It used to mean ten blue links. Now a search like “ac repair the woodlands” or “dentist in Katy” returns a stack of different things, and only some of them are websites:</p>
<ul>
<li><b>Ads</b> at the top, marked “Sponsored.” Sometimes Local Services Ads sit above those, with a Google Verified badge and a call button.</li>
<li><b>The map pack</b>: a map and three business listings pulled from Google Business Profiles.</li>
<li><b>An AI Overview</b> on some searches, summarizing an answer and citing a few pages.</li>
<li><b>Organic results</b>: the regular listings, which for local searches are often directories (Yelp, Angi, BBB) mixed with a handful of local business websites.</li>
<li><b>More ads</b> at the bottom of the page.</li>
</ul>
<p>Two things follow. First, “page one” is really several different contests with different rules. Being third in the map pack and fifth in the organic results are separate achievements earned in separate ways.</p>
<p>Second, the page is different for everyone. Someone searching from Hughes Landing sees a different map pack than someone searching from Kingwood or Cypress, because distance is part of the formula. When an owner tells us “we’re not on page one,” the first question is: page one for whom, searching what, from where?</p>"""),

        ("Road one: the map pack", f"""<p>For a business that serves a local area (plumbers, dentists, restaurants, salons, law firms), the map pack is usually the most valuable real estate on the page. It shows a phone number, star rating, hours and directions without anyone touching your website.</p>
<p>Google explains how it ranks local results in {SRC['localrank']}. There are three factors: <b>relevance</b> (how well your profile matches the search), <b>distance</b> (how far you are from the searcher) and <b>prominence</b> (how well known you are, which includes links to your site and your review count and rating). The same page says “There’s no way to request or pay for a better local ranking on Google.”</p>
<!--fig:mapradius-->
<p>Distance is the one you can’t fake, and it’s why a Conroe roofer rarely shows in the map pack for someone searching in Pearland. It’s also why a virtual office on Woodlands Parkway won’t save you. {SRC['gbprules']} rule out P.O. boxes and virtual offices, ban stuffing keywords into your business name, and tell service-area businesses to hide their street address and list the areas they serve instead.</p>
<p>What the map road takes:</p>
<!--fig:maplist-->
<p>Timeline, in accounts we’ve run: a profile that was missing categories, photos and reviews can move within weeks of being fixed. Getting into the top three for a competitive term across a wide area takes a steady supply of reviews over months. The full playbook is in our guide to {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google map pack in Houston')}, and if your address and service area are confusing Google, read {L('/blog/the-woodlands-spring-conroe-address-local-seo/', 'how The Woodlands, Spring and Conroe addresses affect local SEO')}.</p>"""),

        ("Road two: the organic results", f"""<p>Organic rankings are earned by your website. Google has to be able to find and read your pages, has to believe they answer the search better than the alternatives, and has to trust your site enough to show it.</p>
<p>In practice, for a Houston service business, that means:</p>
<ul>
<li><b>One page per service you want to rank for.</b> “Water heater installation” and “slab leak repair” should not share a page with eleven other services. If it isn’t on your site as its own page, you’re asking Google to rank something that doesn’t exist.</li>
<li><b>Pages built properly.</b> Titles, headings, copy, internal links, images and schema. Our {L('/blog/on-page-seo-checklist/', 'on-page SEO checklist')} has the 20 things we check on every page.</li>
<li><b>A fast, mobile-friendly site.</b> Most of your searchers are on phones, sometimes in a parking lot off I-45 with one bar of signal. See {L('/blog/how-fast-should-your-website-load/', 'how fast your website should load')}.</li>
<li><b>Structured data</b> that tells Google your name, address, phone and hours in a format it reads directly. Our {L('/blog/local-business-schema-markup-guide/', 'local business schema guide')} walks through it.</li>
<li><b>Links and mentions from other sites</b>: the Greater Houston Partnership, your chamber, a supplier, a local news story, a sponsorship page. Quality beats count every time.</li>
</ul>
<p>How long? {SRC['starter']} says some changes “might take effect in a few hours, others could take several months.” Our own experience with local service sites: a new page on an established site can show up on page one for a low-competition term in weeks. A newer site competing for “roofing company Houston” is a project measured in quarters, and some terms (anything with “Houston” and a high-dollar service) are dominated by directories that may never move.</p>
<p>If you’re new to all of this, start with {L('/blog/what-is-seo-small-business/', 'what SEO is for a small business')}. If your site doesn’t show up at all, even for your own name, that’s a different problem with its own fix: {L('/blog/why-isnt-my-website-showing-up-on-google/', 'why your website isn’t showing up on Google')}. And to see the organic road through Google’s own data, set up {L('/blog/google-search-console-for-beginners/', 'Google Search Console')}. It takes about 20 minutes.</p>"""),

        ("Road three: Google Ads and Local Services Ads", f"""<p>This is the only road with a same-week timeline. You can build a search campaign on Monday and, once the ads are approved, show above the map pack for “emergency plumber Spring TX” the same week.</p>
<p>Ad position isn’t pure auction, though. {SRC['adrank']} lists what goes into Ad Rank: your bid, the quality of your ad and landing page, minimum thresholds, how competitive the auction is, the context of the search (location, device, time) and the expected impact of your ad assets. A sloppy ad pointing to a slow homepage pays more for a worse spot.</p>
<p>There’s no published minimum budget. You set an average daily budget, and per {SRC['budget']}, Google can spend up to two times that on a given day but no more than 30.4 times it in a month. Plan monthly.</p>
<p>Home service and some professional businesses can also run Local Services Ads. Per {SRC['lsa']}, you pay for leads rather than clicks, and businesses that pass Google’s screening get the Google Verified badge. They aren’t available for every category, and the screening (licenses, insurance, background checks in some trades) takes time. Our comparison of {L('/blog/local-services-ads-vs-google-ads-home-services/', 'Local Services Ads and Google Ads for home services')} covers which fits.</p>
<!--fig:adsfunnel-->
<p>The trade-off is simple. Ads rent the page; the other two roads own a piece of it. Ads are the right first move when you need calls this month or want to learn which keywords actually produce customers before you invest months of SEO in them. Our {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')} is the place to start, and {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston cost-per-click benchmarks')} will help you size a budget.</p>"""),

        ("How long does it take to get on the first page of Google?", f"""<p>Honest ranges, from Google’s own guidance plus what we’ve seen in Houston accounts. None of these is a promise, and your market matters more than any average.</p>
<!--fig:timeline-->
<ul>
<li><b>Ads:</b> days, once your account, billing and ads are approved and your bid is competitive.</li>
<li><b>Local Services Ads:</b> often a few weeks, because screening has to finish before you get the badge.</li>
<li><b>Map pack:</b> weeks for a neglected profile that gets fixed; several months of steady reviews for the top three on a competitive term.</li>
<li><b>Organic, low competition</b> (“tankless water heater repair Magnolia”): weeks to a few months for a good page on a site Google already trusts.</li>
<li><b>Organic, high competition</b> (“personal injury lawyer Houston”): a year or more, and sometimes never for a small firm. Pick narrower terms first.</li>
</ul>
<p>The detail behind those organic numbers is in {L('/blog/how-long-does-seo-take-houston-the-woodlands/', 'how long SEO takes in Houston and The Woodlands')}.</p>"""),

        ("Which road should your business take first?", f"""<p>Start from what the business needs in the next 90 days, not from what sounds most sophisticated. This is the table we’d sketch on a whiteboard.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Business type</th><th>Start with</th><th>Then</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Emergency home services (plumbing, AC, water damage)</td><td>Ads and Local Services Ads</td><td>Map pack, then service pages</td><td>People call the first credible result. Speed matters more than anything.</td></tr>
<tr><td>Planned home projects (remodeling, pools, roofing)</td><td>Map pack and service pages</td><td>Ads on high-intent terms</td><td>Longer research window; photos, reviews and project pages do the selling.</td></tr>
<tr><td>Medical and dental practices</td><td>Map pack</td><td>Organic pages per procedure, then ads</td><td>Patients pick from the map by distance, rating and insurance.</td></tr>
<tr><td>Restaurants and retail</td><td>Map pack</td><td>Light ads around events</td><td>Almost all discovery happens on Maps; the website mostly confirms hours and menus.</td></tr>
<tr><td>Law firms, CPAs, financial advisors</td><td>Organic pages per practice area</td><td>Map pack, then narrow ads</td><td>Clicks are expensive; useful content earns trust and cheaper leads over time.</td></tr>
<tr><td>Brand-new business, any type</td><td>Ads plus a verified Business Profile</td><td>Reviews, then service pages</td><td>No reviews or rankings yet. Ads buy time while the other two build.</td></tr>
<tr><td>B2B and industrial (energy corridor, ship channel suppliers)</td><td>Organic pages answering buyer questions</td><td>Ads on specific part or service terms</td><td>Small search volume, long sales cycles, high value per lead.</td></tr>
</tbody></table></div>
<!--fig:decide-->
<p>If the table and your gut disagree, run ads for 60 days on the terms you’d want to rank for. You’ll learn which ones actually produce calls in Houston, and that tells you where to spend SEO effort. Our {L('/blog/seo-vs-paid-ads-woodlands-business/', 'SEO vs. paid ads breakdown')} goes deeper on the trade.</p>"""),

        ("Where do AI Overviews and ChatGPT fit?", f"""<p>They sit on top of the same three roads, mostly the organic one. The pages that get cited in an AI Overview are generally pages Google already indexes and trusts. Business recommendations in AI answers lean heavily on reviews, Business Profiles and what other sites say about you.</p>
<p>So don’t start a fourth project. Do the first two roads well, write pages that answer real questions in plain sentences, and you’re doing most of what matters. The specifics are in {L('/blog/ai-overviews-local-search-houston/', 'AI Overviews and local search in Houston')} and {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'how to show up in ChatGPT and AI search')}.</p>"""),

        ("Shortcuts that cost Houston businesses money", f"""<p>These come up constantly in the Houston market, and every one of them either wastes money or puts your profile at risk:</p>
<ul>
<li><b>Keyword-stuffed Business Profile names</b> (“Smith Plumbing Best Plumber The Woodlands Spring”). It’s against {SRC['gbprules']}, competitors report it, and suspensions are miserable to undo.</li>
<li><b>Virtual offices or a friend’s address</b> to appear in a town you don’t operate from. Same guidelines, same risk.</li>
<li><b>Buying reviews or gating them.</b> Beyond Google’s rules, the FTC’s rule on fake reviews applies. Our post on {L('/blog/fake-reviews-rule-local-businesses/', 'the fake reviews rule')} has the details.</li>
<li><b>Fifty near-identical city pages</b> (“Plumber in Katy,” “Plumber in Cypress,” same text with the town swapped). Thin pages rarely rank and can drag the rest of the site down.</li>
<li><b>Paying for “guaranteed page one.”</b> Google tells you to walk away from that pitch, in writing.</li>
</ul>"""),

        ("A realistic first month, whichever road you pick", f"""<p>Week one: claim and finish your Google Business Profile, with the right primary category, every service, hours, photos and a working phone number. Set up Search Console and Google Analytics so you can see what happens next.</p>
<p>Week two: list the 10 searches you most want to win, by service and town. Check which ones have a dedicated page on your site. Write down the gaps.</p>
<p>Week three: if you need calls soon, launch a tight search campaign on the 10 terms, with a call extension, location targeting around your real service area and a negative keyword list (“jobs,” “salary,” “DIY,” “free”).</p>
<p>Week four: start a review routine. Ask every happy customer, the same day, with a direct link. Fix the two weakest service pages using the on-page checklist.</p>
<p>That month won’t put you on page one for everything. It will put you on the page for something, and give you the data to decide where the next dollar goes. Our {L('/services/search-marketing/', 'search marketing team')} does exactly this work for businesses across Houston and The Woodlands.</p>
<p>If you’d like a senior strategist to look at which road fits your business and build a plan around it, <a href="/contact/">get in touch</a> and tell us what you sell and where.</p>"""),
    ],
    "faq": [
        ("Can I pay Google to rank higher in the map pack?",
         "No. Google’s Business Profile help says there is no way to request or pay for a better local ranking. You can pay for ads that appear above or within map results, and Local Services Ads that sit at the top for some categories, but the regular map pack listings are ranked on relevance, distance and prominence, which includes reviews, links and how complete your profile is."),
        ("Why does my business show on page one for me but not for my customers?",
         "Google personalizes local results by location, and your own search history can play a part too. If you search from your office in The Woodlands, you’ll see the map pack for that spot. A customer in Spring or Tomball sees a different set. Use a rank tracker that checks from several points across your service area, or ask a few customers to screenshot what they see."),
        ("Is it worth paying for SEO if I already run Google Ads?",
         "Usually yes, as long as the ads are working. Ads tell you which keywords bring paying customers in Houston, which is exactly what you want to rank for organically. Once those pages and your map listing rank, you can lower bids on the terms you’ve earned and move budget to new ones. The two work best together, with ads leading and SEO following the data."),
        ("How many Google reviews do I need to get into the top three on Maps?",
         "There’s no fixed number. Google says more reviews and positive ratings can help local ranking, but distance and relevance still matter. A practical approach is to look at the three businesses that currently show for your main search in your area, note their review counts and ratings, and build a steady routine that gets you past the middle of that group within a few months."),
        ("Does a new website hurt my Google rankings?",
         "It can, if pages are removed or their addresses change without redirects. A redesign that keeps your service pages, page titles and content, and sets 301 redirects from every old URL to its new home, usually holds rankings steady. Problems come from launching a prettier site with fewer pages and no redirect map. Plan the move before the designer starts on the homepage."),
    ],
    "figures": {
        "roads": {
            "type": "stats",
            "title": "Three roads onto page one",
            "stats": [["Days", "Ads, once approved and funded"], ["Weeks", "Map pack gains after fixing a weak profile"], ["Months", "Organic rankings for competitive Houston terms"]],
            "note": "Our experience across local accounts, not a guarantee",
            "alt": "Three ways onto the first page of Google for Houston and The Woodlands businesses with typical timelines",
            "caption": "The fastest road is the one you stop paying for. The slowest is the one you keep.",
        },
        "mapradius": {
            "type": "map",
            "title": "Distance decides who sees you",
            "sub": "A business in The Woodlands competes nearby, not across the whole metro",
            "highlight": ["The Woodlands", "Spring", "Shenandoah", "Conroe", "Tomball", "Magnolia"],
            "alt": "Map of Greater Houston showing the nearby area where a The Woodlands business can realistically rank in the Google map pack",
            "caption": "A Woodlands plumber can win Spring and Shenandoah. Pearland belongs to someone else.",
        },
        "maplist": {
            "type": "checklist",
            "title": "What the map pack road takes",
            "sub": "Google Business Profile basics, in order",
            "items": ["Verified profile with your real business name", "Most specific primary category, plus secondary ones", "Service area set to towns you really serve", "Every service listed with a short description", "Hours, holiday hours and a phone that gets answered", "Real photos of your team, trucks and work", "Steady stream of new reviews, each answered", "Website link to the matching location or service page"],
            "alt": "Checklist of Google Business Profile steps for ranking in the map pack in Houston and The Woodlands",
            "caption": "Most profiles we look at are missing at least three of these.",
        },
        "adsfunnel": {
            "type": "funnel",
            "title": "What $2,000 of search ads can look like",
            "stages": [["Clicks at about $25", "80"], ["Calls and form leads", "12"], ["Qualified leads", "8"], ["Booked jobs", "4"]],
            "note": "Illustrative example. Costs vary widely by trade and area",
            "alt": "Funnel showing an illustrative Google Ads budget turning into clicks, calls and booked jobs for a Houston service business",
            "caption": "If one job is worth well over $500 to you, the math works on day one. If not, fix the page before raising the budget.",
        },
        "timeline": {
            "type": "bars",
            "title": "Typical time to show on page one",
            "sub": "Weeks, by road and competition level",
            "items": [["Google Ads", 1, "Days"], ["Local Services Ads", 4, "2-6 wks"], ["Map pack, weak profile fixed", 8, "4-12 wks"], ["Organic, low competition", 12, "1-4 mo"], ["Map pack, top 3 competitive", 24, "3-9 mo"], ["Organic, high competition", 52, "12+ mo"]],
            "highlight": [0],
            "note": "Illustrative example based on our experience; not a benchmark",
            "alt": "Bar chart of typical timelines to reach the first page of Google for Houston and The Woodlands businesses by method",
            "caption": "Pick narrow organic terms first. A year is a long time to wait for one keyword.",
        },
        "decide": {
            "type": "steps",
            "title": "Choosing your first road",
            "sub": "Answer in order and stop at the first yes",
            "steps": [["Need calls in 30 days?", "Start with search ads, and Local Services Ads if your category has them."], ["Customers pick by distance?", "Put the Business Profile and reviews first."], ["High value per customer?", "Build service pages that answer buyer questions."], ["Brand new, no reviews?", "Run ads and collect reviews while the rest builds."], ["Everything above in place?", "Use ad data to choose the next organic terms."]],
            "alt": "Decision steps for choosing between Google Ads, the map pack and SEO for a Houston or The Woodlands business",
            "caption": "Most owners land on step one or two. That’s fine; it’s where the money is fastest.",
        },
    },
})

# ---------------------------------------------------------------------- post 2: on-page checklist + teardown
POSTS.append({
    "slug": "on-page-seo-checklist",
    "title": "On-Page SEO Checklist: 20 Things to Fix on Every Page",
    "seo_title": "On-Page SEO Checklist: 20 Things to Fix on Every Page",
    "desc": "A 20-point on-page SEO checklist with a before-and-after teardown of a Houston AC repair page: titles, headings, copy, links, images, schema and speed.",
    "category": "SEO",
    "icons": ["Google", "Search Console", "Google Analytics"],
    "art": "b2",
    "hero": "layout",
    "hero_alt": "Illustration of a web page layout for an on-page SEO checklist for Houston and The Woodlands business websites",
    "related": ["local-business-schema-markup-guide", "how-fast-should-your-website-load", "website-copy-that-sells"],
    "sections": [
        (None, f"""<p>Say you run an AC repair company in north Houston. It’s the first 98-degree week of May, your phone should be ringing off the hook, and your “AC Repair” page sits on page three of Google behind two directories and a competitor whose website looks older than yours.</p>
<p>The page probably isn’t broken. It’s just missing a dozen small things that, together, tell Google what the page is for and tell a sweaty homeowner in Spring that you’re the one to call.</p>
<p><b>The short answer:</b> on-page SEO means fixing what’s on the page itself: the title tag, meta description, URL, headings, the copy, internal links, images, structured data, and speed on a phone. Check all 20 items below on every page that should bring in customers, starting with your top five service pages.</p>
<p>Below is the checklist, then a teardown of a made-up Houston service page, before and after. The company and its numbers are invented for illustration. The fixes are the ones we make on real pages every week.</p>"""),

        ("The 20-point on-page SEO checklist", f"""<p>Two groups of ten. The first covers what Google reads to understand the page. The second covers how the page connects, looks and loads.</p>
<!--fig:list1-->
<!--fig:list2-->
<p>Notice what isn’t here: meta keywords. {SRC['starter']} says it directly: “Google Search doesn’t use the keywords meta tag.” If a vendor is billing you to fill them in, that’s worth a conversation.</p>"""),

        ("The page we’re tearing down", f"""<p>Our fictional company is Example Air, based near FM 1960 and serving north Houston, Spring and The Woodlands. Their AC repair page lives at <code>/services/page-id-4127/</code>. Here’s what we found, item by item, and what we changed.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Element</th><th>Before</th><th>After</th></tr></thead>
<tbody>
<tr><td>Title tag</td><td>Services | Example Air</td><td>AC Repair in North Houston &amp; Spring, TX | Example Air</td></tr>
<tr><td>Meta description</td><td>None (Google pulled the cookie banner text)</td><td>Same-day AC repair in Spring, Klein and The Woodlands. Upfront pricing, licensed techs, 7 days a week. Call (555) 555-0100.</td></tr>
<tr><td>URL</td><td>/services/page-id-4127/</td><td>/ac-repair/ (old URL 301-redirected)</td></tr>
<tr><td>H1</td><td>Welcome!</td><td>AC Repair in North Houston, Spring and The Woodlands</td></tr>
<tr><td>Subheadings</td><td>None; one 600-word block</td><td>H2s for common problems, cost, service area, how a visit works</td></tr>
<tr><td>First paragraph</td><td>Company history since 1998</td><td>What you fix, where, how fast, and the phone number</td></tr>
<tr><td>Internal links</td><td>Only the nav menu</td><td>Links to AC replacement, maintenance plans, reviews and financing pages</td></tr>
<tr><td>Images</td><td>Stock photo, IMG_0042.jpg, 4.1MB, no alt text</td><td>Real tech at a Spring home, ac-repair-spring-tx.webp, 140KB, descriptive alt</td></tr>
<tr><td>Schema</td><td>None</td><td>HVACBusiness with name, address, phone, hours and service area</td></tr>
<tr><td>Mobile speed</td><td>LCP 5.8s, layout jumps when chat widget loads</td><td>LCP 2.1s, chat loads after interaction</td></tr>
</tbody></table></div>
<!--fig:teardown-->
<p>None of those changes is hard. Together they turn a page Google had to guess about into one it can file under “AC repair, north Houston” with confidence. Let’s go through each group.</p>"""),

        ("Items 1-3: title tag, meta description and URL", f"""<p><b>1. A unique title tag that names the service and the place.</b> Google’s {SRC['title']} asks for titles that are “descriptive and concise,” unique to each page, and free of keyword stuffing and boilerplate. There’s no hard length limit; Google truncates titles to fit the device. In practice, put the important words in the first 50 or so characters. “AC Repair in North Houston &amp; Spring, TX | Example Air” does the job. “Services | Example Air” tells Google nothing.</p>
<p>Google also says it may rewrite your title using things like the page’s <code>&lt;h1&gt;</code> if the title doesn’t match the content. That’s one more reason to keep title and H1 saying the same thing.</p>
<p><b>2. A meta description written for the click.</b> It isn’t a ranking lever, but it’s often your ad copy in the organic results. Per {SRC['snippet']}, Google “sometimes uses” it, there’s no length limit, and identical descriptions across pages aren’t helpful. Write one per page: service, area, the reason to pick you, and how to reach you.</p>
<p><b>3. A short, readable URL.</b> <code>/ac-repair/</code> beats <code>/services/page-id-4127/</code>. If you change an existing URL, add a 301 redirect from the old one, or you’ll throw away whatever the old page had earned. Our post on {L('/blog/website-redesign-without-losing-seo-rankings/', 'redesigning without losing rankings')} covers redirect maps in detail.</p>"""),

        ("Items 4-10: headings and the words on the page", f"""<p><b>4. One H1 that matches the search.</b> “Welcome!” wastes the most prominent text on the page. Say what the page is about.</p>
<p><b>5. H2s that answer real questions.</b> “How much does AC repair cost in Houston?”, “Why is my AC blowing warm air?”, “Do you serve The Woodlands?” Google’s starter guide notes heading order doesn’t strictly matter, so don’t agonize over H2 versus H3. Do make the page scannable for someone reading on a phone in a hot kitchen.</p>
<p><b>6. The answer in the first 100 words.</b> What you do, where, how fast, how to call. Company history goes lower, or on the About page. This is also the text AI Overviews and featured snippets tend to quote.</p>
<p><b>7. Specifics that prove you know the work.</b> The common failures you see (capacitors in July, frozen coils, refrigerant leaks), what a diagnostic visit includes, your trip fee if you charge one, brands you service, warranty terms. Generic copy (“quality service at affordable prices”) could be on any site in Texas, which is why it doesn’t rank. Our guide to {L('/blog/website-copy-that-sells/', 'website copy that sells')} has more on writing it.</p>
<p><b>8. The service area, stated honestly.</b> Name the towns and neighborhoods you actually drive to. Don’t paste 40 city names in a footer block.</p>
<!--fig:area-->
<p><b>9. Phone number and a clear next step above the fold</b>, and a click-to-call button on mobile. A ranking is useless if the visitor can’t figure out how to book.</p>
<p><b>10. No copy duplicated from other pages.</b> If your Spring, Tomball and Cypress pages share 90% of their text, Google will likely pick one to show and ignore the rest. Each location page needs something real that’s different: jobs done there, drive times, local reviews. See our post on {L('/blog/power-of-local-landing-pages/', 'local landing pages')}.</p>"""),

        ("Items 11-13: internal links", f"""<p>Google’s {SRC['links']} come down to three practical rules for a small business site.</p>
<p><b>11. Every money page gets linked from somewhere important.</b> Google says “every page you care about should have a link from at least one other page on your site.” For a service page, that means the main navigation or the homepage, plus related pages.</p>
<p><b>12. Descriptive anchor text.</b> Google’s test: read the link text out of context and see if it makes sense on its own. “AC repair in Spring” passes. “Click here” and “Learn more” don’t. And use real <code>&lt;a href&gt;</code> links; some page builders make buttons Google can’t follow.</p>
<p><b>13. Link sideways to the next thing a customer needs.</b> AC repair should point to AC replacement (for the 18-year-old unit), maintenance plans, financing and reviews. Those links help visitors and pass context between pages.</p>"""),

        ("Items 14-16: images", f"""<p><b>14. Real photos.</b> Your techs, your trucks, real homes in your area. Stock photos of a smiling model with a clipboard don’t help anyone trust you, and they don’t give Google anything new.</p>
<p><b>15. Descriptive file names and alt text.</b> {SRC['images']} asks for short, descriptive file names (not <code>IMG_0042.jpg</code>), alt text that describes the image without keyword stuffing, and images placed near relevant text. Good alt text: “Technician checking an outdoor AC unit at a home in Spring, TX.” Bad: “ac repair houston ac repair spring best ac repair.” Alt text also matters for accessibility, which we cover in {L('/blog/website-accessibility-matters/', 'why website accessibility matters')}.</p>
<p><b>16. Compressed, correctly sized images.</b> A 4MB photo shrunk by the browser to 400 pixels wide is the most common speed problem we find. Export at the size you display, use WebP or AVIF, and lazy-load images below the first screen (never the main one at the top).</p>
<!--fig:weight-->"""),

        ("Items 17-18: structured data", f"""<p><b>17. LocalBusiness schema that matches your Business Profile.</b> Use the most specific type that fits (HVACBusiness, Plumber, Dentist and so on). {SRC['lbschema']} cover the properties, with name and address required and things like phone, hours and URL recommended. Your name, address and phone in the schema should match your Google Business Profile exactly. Our {L('/blog/local-business-schema-markup-guide/', 'local business schema guide')} has copy-paste examples.</p>
<p><b>18. Don’t chase dead rich results.</b> Plenty of plugins still push FAQ schema as a way to win extra space in search. According to {SRC['faqgone']}, Google says FAQ rich results stopped appearing in Search in May 2026, and support was dropped from its reporting tools after that. Keep a visible FAQ section if it helps customers. Don’t pay anyone to add FAQ markup for rankings.</p>"""),

        ("Items 19-20: speed and mobile", f"""<p><b>19. Pass Core Web Vitals on mobile.</b> Search Console’s {SRC['cwv']} lists the “good” thresholds: Largest Contentful Paint within 2.5 seconds, Interaction to Next Paint within 200 milliseconds, and Cumulative Layout Shift of 0.1 or less.</p>
<!--fig:cwv-->
<p>On small business sites, the usual culprits are oversized hero images, a slider, three chat and review widgets, and a page builder loading everything on every page. Our post on {L('/blog/how-fast-should-your-website-load/', 'how fast your website should load')} walks through the fixes in order.</p>
<p><b>20. Built for a thumb.</b> Buttons big enough to tap, text readable without zooming, no pop-up covering the page the second it loads, and a phone number that dials when tapped. Most of your local searches happen on phones; our {L('/blog/mobile-first-design-houston-service-businesses/', 'mobile-first design guide')} has the details.</p>"""),

        ("How do you check a page against this list in five minutes?", f"""<p>You don’t need paid software for a first pass. Open the page on your phone and on a laptop, and run through these:</p>
<ul>
<li><b>Search Google for <code>site:yourdomain.com ac repair</code></b> (swap in your service). Per {SRC['starter']}, if results from your site appear, you’re in the index. Look at the title and snippet Google shows. If it isn’t the title you wrote, item 1 or item 4 needs work.</li>
<li><b>Right-click and choose View Page Source</b>, then search for <code>&lt;title&gt;</code>, <code>name="description"</code> and <code>&lt;h1</code>. You’ll know in thirty seconds whether items 1, 2 and 4 exist.</li>
<li><b>Read the first screen on your phone</b> as if you’d never heard of the company. Can you tell what they do, where, and how to call? That’s items 6 and 9.</li>
<li><b>Run the page through PageSpeed Insights</b> and look at the mobile tab. The field data at the top is what real Houston visitors experienced; the lab score below is a test run.</li>
<li><b>Paste the URL into Search Console’s URL Inspection</b> to confirm Google has the page and sees the canonical you expect.</li>
</ul>
<p>Write the failures down in a simple sheet: page, item number, fix, date fixed. It turns a vague “our SEO is bad” into a list someone can finish, which is most of the battle on a small team in Katy or The Woodlands where the person doing this also answers the phones.</p>"""),

        ("Which pages should you fix first?", f"""<p>Not all pages are equal. Fixing 20 items on your privacy policy is a waste of an afternoon. Work in this order:</p>
<!--fig:order-->
<p>For most Houston and The Woodlands service businesses, that’s five to ten pages. A focused owner can get through one a week. After each one, note the date (Search Console lets you add an annotation on the Performance chart), then check impressions and clicks for that page four to eight weeks later. Our {L('/blog/google-search-console-for-beginners/', 'Search Console guide for beginners')} shows where to look.</p>
<p>If your pages pass all 20 and still don’t move, the problem is usually off the page: too few reviews, weak links, a profile in the wrong category, or a market where directories own the top spots. That’s where {L('/blog/how-to-get-on-the-first-page-of-google/', 'the three roads to page one')} comes in.</p>"""),

        ("What on-page SEO can’t fix", f"""<p>It can’t make a thin site look established. A 6-page website up against a competitor with 80 well-built pages and 400 reviews will need more than tidy title tags. It also can’t overcome distance in the map pack, or a business category that Google doesn’t associate with your page.</p>
<p>What it does is make sure every page you already have gets full credit. In our experience that’s the cheapest SEO work there is, and it’s often skipped because it isn’t exciting.</p>
<p>If you’d rather hand this to a team, our {L('/services/web-design-seo-pr/', 'web design and SEO team')} rebuilds service pages for businesses across Houston and The Woodlands. And if you want a senior strategist to go through your top pages and tell you what’s holding them back, <a href="/contact/">get in touch</a> with a link to the page you care about most.</p>"""),
    ],
    "faq": [
        ("How long should a service page be for SEO?",
         "Long enough to answer what a customer needs before calling, and no longer. For most local service pages that lands between 600 and 1,500 words: what you fix, common problems, pricing approach, service area, process, proof and a clear way to book. Word count itself isn’t a ranking factor. Padding a page with filler to hit a number usually makes it worse for readers and for Google."),
        ("Should I put the city name in my page titles?",
         "Yes, if the page serves that area and people search that way. “AC Repair in Spring, TX” matches how homeowners search and tells Google where you work. Don’t cram five towns into one title, and don’t create separate pages for every suburb unless each one has genuinely different content. One honest city or region in the title is plenty for most service pages."),
        ("Do meta descriptions affect Google rankings?",
         "Not directly. Google uses the meta description sometimes as the snippet under your title in results, and a clear, specific description can raise the share of people who click. More clicks from the same rankings means more calls. Write a unique one for each important page, naming the service, the area and the reason to choose you, instead of leaving Google to guess."),
        ("Is Yoast or Rank Math enough for on-page SEO?",
         "They help with the mechanics, like editing titles, meta descriptions, sitemaps and basic schema. They can’t write useful copy, choose which pages to build, take real photos or fix a slow theme. A green light in a plugin only means a few boxes were ticked. Use the plugin for the technical items and this checklist for everything the plugin can’t judge."),
        ("How often should I update my service pages?",
         "Review your top service pages at least twice a year, and whenever something changes: prices, service area, brands, warranties or staff. Add new photos and recent project notes when you have them. Updating a date without changing anything does nothing. In Houston, a spring review before AC season and a fall review before freeze season lines up with when people search."),
    ],
    "figures": {
        "list1": {
            "type": "checklist",
            "title": "Items 1-10: what Google reads",
            "sub": "Title, snippet, URL, headings and copy",
            "items": ["1. Unique title with service and place", "2. Meta description written for the click", "3. Short, readable URL, old one redirected", "4. One H1 that matches the search", "5. H2s that answer real customer questions", "6. Answer in the first 100 words", "7. Specifics: problems, process, pricing, proof", "8. Service area named honestly", "9. Phone and next step above the fold", "10. No copy duplicated from other pages"],
            "alt": "On-page SEO checklist items one to ten for Houston and The Woodlands service pages: titles, headings and copy",
            "caption": "Items 4 through 7 are where most Houston service pages fall down.",
        },
        "list2": {
            "type": "checklist",
            "title": "Items 11-20: links, images, schema, speed",
            "sub": "How the page connects, looks and loads",
            "items": ["11. Linked from the nav or homepage", "12. Descriptive anchor text, real links", "13. Links to related services and reviews", "14. Real photos of your team and work", "15. Descriptive file names and alt text", "16. Images compressed and sized to fit", "17. LocalBusiness schema matching your profile", "18. No paid FAQ markup for rankings", "19. Core Web Vitals pass on mobile", "20. Tap-friendly, click-to-call, no pop-ups"],
            "alt": "On-page SEO checklist items eleven to twenty for Houston and The Woodlands websites: links, images, schema and speed",
            "caption": "Items 16 and 19 usually get fixed together. Big images are the main speed problem.",
        },
        "teardown": {
            "type": "compare",
            "title": "Example Air’s AC repair page",
            "left": {"title": "Before", "items": ["Title: Services | Example Air", "H1: Welcome!", "Company history first", "Stock photo, 4.1MB, no alt", "No schema, LCP 5.8s"]},
            "right": {"title": "After", "items": ["Title names service and area", "H1 matches the search", "What, where, how fast, phone", "Real photo, 140KB, alt text", "HVACBusiness schema, LCP 2.1s"]},
            "note": "Illustrative example. Fictional company",
            "alt": "Before and after comparison of an on-page SEO teardown for a fictional Houston AC repair service page",
            "caption": "Same company, same offer. The right column just says it in a way Google and customers can read.",
        },
        "area": {
            "type": "map",
            "title": "Example Air’s real service area",
            "sub": "Name the places you actually drive to",
            "highlight": ["Spring", "The Woodlands", "Tomball", "Humble", "Houston"],
            "note": "Illustrative example",
            "alt": "Map of a fictional HVAC company’s service area in north Houston, Spring and The Woodlands for an on-page SEO example",
            "caption": "Five places you serve well beat forty you list in a footer.",
        },
        "weight": {
            "type": "bars",
            "title": "Page weight before and after",
            "sub": "Example Air’s AC repair page on mobile, in kilobytes",
            "items": [["Hero image, before", 4100, "4.1MB"], ["Hero image, after", 140, "140KB"], ["Whole page, before", 6800, "6.8MB"], ["Whole page, after", 1300, "1.3MB"]],
            "highlight": [1, 3],
            "note": "Illustrative example",
            "alt": "Bar chart of page weight before and after image fixes on a fictional Houston service page for on-page SEO",
            "caption": "One photo was 60% of the page. That’s typical of the sites we audit.",
        },
        "cwv": {
            "type": "stats",
            "title": "Core Web Vitals: the “good” lines",
            "stats": [["2.5s", "Largest Contentful Paint: main content visible"], ["200ms", "Interaction to Next Paint: page responds to taps"], ["0.1", "Cumulative Layout Shift: nothing jumps around"]],
            "note": "Source: Search Console Core Web Vitals help",
            "alt": "Core Web Vitals thresholds for LCP, INP and CLS for Houston and The Woodlands business websites",
            "caption": "Measured on real visitors’ phones, so a fast office connection hides the problem.",
        },
        "order": {
            "type": "steps",
            "title": "Fix pages in this order",
            "sub": "Most revenue first, least last",
            "steps": [["Top service page", "The one tied to your best-margin work."], ["Other core services", "Each service you want calls for."], ["Homepage", "Usually ranks for your name and broad terms."], ["Location pages", "Only those with real, local content."], ["Blog posts with traffic", "Add links to the service pages above."]],
            "alt": "Steps for prioritizing which pages to fix with on-page SEO on a Houston or The Woodlands business website",
            "caption": "Check Search Console for pages with impressions but few clicks. Those are quick wins.",
        },
    },
})

# ---------------------------------------------------------------------- post 3: Search Console guided tour
POSTS.append({
    "slug": "google-search-console-for-beginners",
    "title": "Google Search Console for Beginners: Set It Up and Read It in 20 Minutes",
    "seo_title": "Google Search Console for Beginners: 20-Minute Setup",
    "desc": "A guided tour of Google Search Console for Houston and The Woodlands owners: setup, the reports that matter, and three questions to answer every month.",
    "category": "SEO",
    "icons": ["Search Console", "Google", "Google Analytics"],
    "art": "b3",
    "hero": "growth",
    "hero_alt": "Illustration of a growth chart for a Google Search Console beginner guide for Houston and The Woodlands businesses",
    "related": ["why-isnt-my-website-showing-up-on-google", "what-is-seo-small-business", "measure-marketing-success-metrics"],
    "sections": [
        (None, f"""<p>What does Google actually think your website is about?</p>
<p>Most Houston business owners have never seen the answer, even though Google gives it away free. <b>The short answer:</b> Google Search Console is a free tool that shows which searches your site appears for, how often people click, which pages Google has indexed and what’s broken. Setup takes about 20 minutes: verify your domain, submit a sitemap, then learn three reports.</p>
<p>This is a guided tour, minute by minute, with the menu names as they appear in Search Console today. At the end are the three questions we’d answer every month if we owned a business in The Woodlands or anywhere else in Greater Houston.</p>
<p>You’ll need two things before you start: a Google account the business owns (not your web designer’s), and a login to wherever your domain’s DNS is managed. That’s usually GoDaddy, Cloudflare, Squarespace Domains or Network Solutions.</p>"""),

        ("Minutes 0-5: add your site and verify it", f"""<p>Go to search.google.com/search-console and click to add a property. You’ll be asked to choose between two types.</p>
<!--fig:property-->
<p>Pick <b>Domain</b> if you can. It covers every version of your site (with and without www, http and https, any subdomain) in one place. Per {SRC['verify']}, a DNS record is “the only way to verify a Domain property.” Search Console gives you a TXT record; you paste it into your DNS settings and click Verify. Sometimes it works in a minute, sometimes DNS takes a few hours to update.</p>
<p>If you can’t touch DNS (some website builders make it awkward), a <b>URL-prefix</b> property works too. It can be verified with an HTML file, an HTML tag, your Google Analytics code or Google Tag Manager.</p>
<p>One rule that saves headaches later: don’t delete that TXT record after you’re verified. Google re-checks it periodically, and the same help page says “To stay verified, don’t remove the DNS record from your provider, even after verification succeeds.” We’ve seen verification vanish during a DNS migration that nobody connected to Search Console.</p>
<!--fig:setup-->"""),

        ("Minutes 5-8: submit your sitemap", f"""<p>A sitemap is a file listing the pages you want Google to know about. Most platforms make one automatically:</p>
<ul>
<li><b>WordPress with Yoast or Rank Math:</b> usually <code>/sitemap_index.xml</code></li>
<li><b>WordPress without an SEO plugin:</b> <code>/wp-sitemap.xml</code></li>
<li><b>Squarespace, Wix and Shopify:</b> <code>/sitemap.xml</code></li>
</ul>
<p>Open your sitemap in a browser to make sure it loads. Then in Search Console, go to <b>Indexing &gt; Sitemaps</b>, paste the address into the “Add a new sitemap” box and click Submit. {SRC['sitemaps']} explains the three statuses you’ll see: <i>Success</i>, <i>Has errors</i> (partly read) and <i>Couldn’t fetch</i>. A single sitemap can hold up to 50,000 URLs or 50MB, so a local business will never hit the limit.</p>
<p>Google fetches the sitemap right away, but crawling the pages in it takes longer. Don’t expect the other reports to fill in until a few days have passed.</p>"""),

        ("Minutes 8-14: the Performance report", f"""<p>This is the report you’ll use most. Open <b>Performance &gt; Search results</b>.</p>
<p>Across the top are four metrics you can toggle on the chart. Per {SRC['perf']}: <b>clicks</b> (people who clicked through to your site), <b>impressions</b> (times your site appeared in results), <b>CTR</b> (clicks divided by impressions) and <b>average position</b> (the average position of your topmost result). Below the chart are tabs: Queries, Pages, Countries, Devices, Search appearance and Dates.</p>
<!--fig:numbers-->
<p>Four controls worth learning on day one:</p>
<ul>
<li><b>Date range.</b> The default is three months. Switch to 12 months to see seasonality; for an AC company in Houston, May through August will tower over everything. Search Console keeps about 16 months of history, per {SRC['sixteen']}, so export a copy each year if you want older data.</li>
<li><b>Branded vs. non-branded.</b> Click the filter bar, choose Query, then Branded or Non-branded, as {SRC['tasks']} describes. Branded searches are people who already know your name. Non-branded searches (“water heater repair Kingwood”) are the new customers SEO is supposed to bring. Watch that number, not the total.</li>
<li><b>Compare.</b> In the date filter, compare this month to the same month last year. Month-over-month comparisons lie in seasonal businesses.</li>
<li><b>Annotations.</b> Right-click the chart to add a note on a date (“new AC repair page live,” “Business Profile suspended”). {SRC['notes']} says notes can be up to 120 characters and a property can hold up to 200 of them. They’re shared with everyone on the property, which makes them a cheap changelog for you and your agency.</li>
</ul>
<p>Then click the <b>Queries</b> tab and sort by impressions. That list is Google telling you what it thinks your site is about. If you’re a pool builder in Magnolia and the top queries are about pool chemicals, you’ve learned something important about your content.</p>"""),

        ("What do impressions, clicks, CTR and position mean for a small business?", f"""<p>Read them as a chain. Impressions say Google considers you relevant. CTR says whether your title and description persuade anyone. Clicks are visits. Position explains a lot of the CTR: a result at position 2 gets clicked far more than one at position 9.</p>
<!--fig:chain-->
<p>Some practical readings:</p>
<ul>
<li><b>High impressions, low CTR</b> on a page: rewrite the title tag and meta description. Our {L('/blog/on-page-seo-checklist/', 'on-page SEO checklist')} covers both.</li>
<li><b>Average position 8 to 15</b> for a query you care about: you’re close. Improve that page, add internal links to it, and it may move onto page one.</li>
<li><b>Impressions for towns you don’t serve:</b> fine, but don’t confuse them with demand. Filter by the queries that include your real service area.</li>
<li><b>Average position looks great but clicks are tiny:</b> it’s probably averaging your brand name (position 1) with a few odd queries. Filter to non-branded.</li>
</ul>
<p>Search Console doesn’t show map pack performance for your Business Profile; that lives in the Business Profile’s own Performance view. And it doesn’t show leads. For calls and forms, set up {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'form and call tracking in GA4')}.</p>"""),

        ("Minutes 14-18: Page indexing and URL Inspection", f"""<p>Open <b>Indexing &gt; Pages</b>. The chart splits your URLs into indexed and not indexed, and below it lists the reasons pages aren’t indexed. Most of them are normal. {SRC['pages']} explains the common ones:</p>
<ul>
<li><b>Page with redirect</b> and <b>Alternate page with proper canonical tag</b>: usually nothing to do.</li>
<li><b>Not found (404)</b>: fine for pages that are truly gone. If the page moved, add a 301 redirect.</li>
<li><b>URL marked ‘noindex’</b>: check this one. A theme setting or a “discourage search engines” box left on after a redesign can hide whole sections of a site.</li>
<li><b>Crawled - currently not indexed</b> and <b>Discovered - currently not indexed</b>: Google knows about the page but hasn’t added it. On a small site, that often means the page is thin or too similar to another one.</li>
</ul>
<!--fig:indexing-->
<p>The question isn’t “is everything indexed?” It’s “are my important pages indexed?” Which brings us to the search bar at the top of every screen: <b>URL Inspection</b>. Paste in the address of your most important service page. You’ll see whether the “URL is on Google,” when it was last crawled, and the canonical Google chose. If you just fixed a page, click <b>Test live URL</b>, then <b>Request indexing</b>. Per {SRC['inspect']}, a request doesn’t guarantee indexing and there’s a daily limit, so use it on the pages that matter and let the sitemap handle the rest.</p>
<p>When you fix an issue across the site, open it in the Pages report and click <b>Validate fix</b>. Google says validation typically takes up to about two weeks.</p>"""),

        ("Minutes 18-20: the reports that tell you something is wrong", f"""<p>Click through these quickly. On a healthy site most will be empty, which is the point.</p>
<ul>
<li><b>Security &amp; Manual Actions &gt; Manual actions.</b> “No issues detected” is what you want. A manual action means a Google reviewer penalized the site, usually for spam.</li>
<li><b>Security &amp; Manual Actions &gt; Security issues.</b> Hacked content or malware. WordPress sites with old plugins show up here more than anyone would like.</li>
<li><b>Experience &gt; Core Web Vitals.</b> Real-visitor speed data, split into mobile and desktop. Per {SRC['cwv']}, the data comes from Chrome users, so a small site may show “No data available.” That’s not an error. Use PageSpeed Insights instead, and read {L('/blog/how-fast-should-your-website-load/', 'how fast your website should load')}.</li>
<li><b>Generative AI performance.</b> New this year: per {SRC['genai']}, Search Console now reports clicks and impressions from AI Overviews and AI Mode, and it rolled out to all properties as of Aug. 31, 2026. It may not appear if your site hasn’t had enough AI impressions yet.</li>
<li><b>Insights.</b> A simpler summary of trending queries and pages, per {SRC['insights']}. Useful if you only have five minutes.</li>
</ul>
<p>Last stop: <b>Settings &gt; Users and permissions</b>. Make sure the business account is the owner. Give your agency or web designer a Full user, not ownership, and never your Google password. When you switch vendors, you remove a user and keep every bit of history. Our post on {L('/blog/who-owns-google-ads-account-switch-agencies/', 'who owns your Google Ads account')} makes the same case for ads.</p>"""),

        ("Which Search Console reports matter, and how often to check them", f"""<p>Here’s the whole tour on one page.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Report</th><th>Where it is</th><th>What it tells you</th><th>Check it</th></tr></thead>
<tbody>
<tr><td>Performance</td><td>Performance &gt; Search results</td><td>Searches you show for, clicks, CTR, position</td><td>Monthly</td></tr>
<tr><td>Page indexing</td><td>Indexing &gt; Pages</td><td>Which pages Google has and why others are left out</td><td>Monthly, and after any redesign</td></tr>
<tr><td>URL Inspection</td><td>Search bar at the top</td><td>Status of one page; request indexing</td><td>After publishing or fixing a key page</td></tr>
<tr><td>Sitemaps</td><td>Indexing &gt; Sitemaps</td><td>Whether Google can read your page list</td><td>After setup and site changes</td></tr>
<tr><td>Core Web Vitals</td><td>Experience &gt; Core Web Vitals</td><td>Real-visitor speed on mobile and desktop</td><td>Quarterly</td></tr>
<tr><td>Manual actions and security</td><td>Security &amp; Manual Actions</td><td>Penalties, hacks, malware</td><td>Monthly glance; Google also emails owners</td></tr>
<tr><td>Generative AI performance</td><td>Performance section</td><td>Clicks and impressions from AI Overviews and AI Mode</td><td>Quarterly</td></tr>
</tbody></table></div>
<p>Two things to ignore for now: the Links report (interesting, rarely actionable for a local business) and Crawl stats under Settings (for large sites with crawling problems).</p>"""),

        ("Three questions to answer every month", f"""<p>Ten minutes, once a month. Put it on the calendar for the first Monday. Write the answers down somewhere your team can see them.</p>
<p><b>1. Are my money pages indexed and getting impressions?</b> Paste your top five service pages into URL Inspection, or filter the Performance report by page. If an important page has no impressions, it either isn’t indexed or isn’t relevant to anything people search. Both are fixable.</p>
<p><b>2. Are non-branded searches growing, compared with the same month last year?</b> Use the Non-branded filter and a year-over-year comparison. This is the clearest single number for whether SEO is working. In Houston, compare May to May and January to January; our weather makes month-to-month comparisons nearly useless for home services.</p>
<p><b>3. Is anything broken?</b> New indexing problems, a sudden drop on one page, a security or manual action message, a sitemap that stopped reading. A drop the week after a site update almost always traces back to that update.</p>
<!--fig:monthly-->
<p>If the answers keep coming back “no, flat, and yes,” it’s time to fix the site or change approach. Our guide on {L('/blog/how-to-get-on-the-first-page-of-google/', 'how to get on the first page of Google')} lays out the options, and {L('/blog/why-isnt-my-website-showing-up-on-google/', 'why your website isn’t showing up on Google')} covers the indexing problems in more depth. For the wider set of numbers worth tracking, see {L('/blog/measure-marketing-success-metrics/', 'how to measure marketing success')}.</p>"""),

        ("When the numbers need a second opinion", f"""<p>Search Console is honest, but it doesn’t explain itself. A 40% drop in clicks can be a lost ranking, a seasonal dip, an AI Overview answering the question on the page, or a redirect that broke during a redesign. Telling those apart is where most owners get stuck, and it’s work our {L('/services/search-marketing/', 'search marketing team')} does every week for clients around Houston and The Woodlands.</p>
<p>If your Search Console numbers are flat or falling and you can’t tell why, <a href="/contact/">get in touch</a>. Tell us your goals and what you’re seeing, and a senior strategist will build a plan from what the data says.</p>"""),
    ],
    "faq": [
        ("Is Google Search Console free?",
         "Yes. Search Console is free for any site you can verify, with no paid tier. You need a Google account and access to your domain’s DNS settings or your website’s code to verify ownership. The business should own the property itself and add employees, agencies and web designers as users, so the data stays with you if a vendor relationship ends."),
        ("What’s the difference between Google Analytics and Search Console?",
         "Search Console shows what happens before someone reaches your site: which Google searches you appear for, your position and how many people click. Google Analytics shows what visitors do after they arrive, such as pages viewed and forms submitted. Most small businesses need both. Link them in GA4 so you can see search queries alongside on-site behavior in one place."),
        ("Why does Search Console show fewer clicks than Google Analytics?",
         "They count different things. Search Console counts clicks from Google Search results only. Analytics counts visits from every source and records them differently, and some visitors block analytics tracking entirely. Search Console also leaves out some rare queries for privacy reasons. Expect the numbers to differ and use each for what it measures best rather than trying to make them match."),
        ("How long after setup does Search Console show data?",
         "Expect a few days before reports start filling in for a new property. If your site was already getting search traffic, the Performance report usually shows history back to before you verified, since Google collects the data either way. Core Web Vitals may stay empty on smaller sites because it needs enough real Chrome visitors to report anything."),
        ("Should I give my marketing agency owner access to Search Console?",
         "Usually not. Keep ownership on a Google account the business controls and give the agency a Full user, which lets them see everything and act on most reports without the power to remove you. If they need to verify something that requires owner rights, they can be a delegated owner temporarily. When you switch agencies, remove their access and every bit of history stays with you."),
    ],
    "figures": {
        "property": {
            "type": "compare", "neutral": True,
            "title": "Choosing a property type",
            "left": {"title": "URL-prefix property", "items": ["Covers one exact address only", "www and non-www tracked apart", "Verify by file, tag, GA or GTM", "Easier if DNS is out of reach", "Can miss data from subdomains"]},
            "right": {"title": "Domain property", "items": ["Covers the whole domain", "All versions in one report", "Verify with a DNS TXT record", "Takes a login to your DNS host", "Our default for local businesses"]},
            "note": "Source: Search Console Help",
            "alt": "Comparison of Domain and URL-prefix property types in Google Search Console for Houston and The Woodlands businesses",
            "caption": "If you can reach your DNS settings, choose Domain and be done with it.",
        },
        "setup": {
            "type": "steps",
            "title": "The 20-minute setup",
            "sub": "In the order you’ll click it",
            "steps": [["Add property", "Choose Domain and enter your domain."], ["Verify", "Add the TXT record at your DNS host; click Verify."], ["Sitemap", "Indexing > Sitemaps; submit your sitemap address."], ["Performance", "Set 12 months; check Queries and Pages."], ["Inspect", "Paste in your top service page; confirm it’s on Google."], ["Users", "Settings > Users and permissions; add your team."]],
            "alt": "Six steps to set up Google Search Console for a Houston or The Woodlands small business website",
            "caption": "Step two is the only one that needs someone with DNS access.",
        },
        "numbers": {
            "type": "stats",
            "title": "Search Console numbers to know",
            "stats": [["16 mo", "of Performance report history kept"], ["120", "characters allowed in an annotation"], ["200", "annotations per property"], ["50,000", "URLs allowed in one sitemap"]],
            "note": "Sources: Search Console Help, Search Engine Land",
            "alt": "Key Google Search Console limits for Houston and The Woodlands business owners: data history, annotations and sitemap size",
            "caption": "Sixteen months is enough to compare this summer with last. Export once a year to keep more.",
        },
        "chain": {
            "type": "funnel",
            "title": "From impression to visit, one month",
            "stages": [["Impressions", "12,000"], ["Non-branded impressions", "9,000"], ["Clicks", "360"], ["Non-branded clicks", "150"]],
            "note": "Illustrative example for a local service business",
            "alt": "Funnel of illustrative Search Console impressions and clicks for a Houston or The Woodlands service business website",
            "caption": "The bottom line is the one that grows a business. Branded clicks were coming anyway.",
        },
        "indexing": {
            "type": "bars",
            "title": "Why pages aren’t indexed, small site",
            "sub": "Count of URLs by reason on a typical 60-page site",
            "items": [["Page with redirect", 22, "22"], ["Alternate with canonical", 14, "14"], ["URL marked noindex", 9, "9"], ["Crawled, not indexed", 6, "6"], ["Not found (404)", 4, "4"]],
            "highlight": [2, 3],
            "note": "Illustrative example",
            "alt": "Bar chart of illustrative Page indexing reasons in Google Search Console for a small Houston business website",
            "caption": "Only the highlighted rows usually need a look. The rest is housekeeping.",
        },
        "monthly": {
            "type": "checklist",
            "title": "The monthly 10-minute check",
            "sub": "First Monday of every month",
            "items": ["Top five service pages inspected and on Google", "Each money page has impressions this month", "Non-branded clicks vs. same month last year", "Queries tab: any new searches worth a page?", "Pages tab: high impressions, low CTR to rewrite", "Page indexing: no new noindex or 404 spikes", "Manual actions and security: no issues", "Annotation added for anything that changed"],
            "alt": "Monthly Google Search Console checklist for Houston and The Woodlands small business owners",
            "caption": "Eight checks, three questions. Write the answers down so next month has something to compare.",
        },
    },
})
