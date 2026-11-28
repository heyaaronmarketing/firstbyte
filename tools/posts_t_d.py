"""Refresh batch (module t_d): three existing thin posts rewritten in place, same slugs.
1. ai-overviews-local-search-houston: data story on what AI Overviews, AI Mode, AI local packs and Ask Maps change
   for local search traffic, clicks and calls (the how-to for getting cited lives in show-up-in-chatgpt-ai-search-aeo).
2. performance-max-vs-search-campaigns-local: decision guide comparing PMax and Search for local businesses, with the
   2025-2026 PMax control changes and a setup checklist.
3. geo-fencing-ads-target-customers-nearby: how-to, cost and rules guide for geo-fencing vs. radius targeting.

Research, AI Overviews: Pew Research Center short read (July 22, 2025; 900 adults, March 2025 browsing; 8% vs 15% click
rate, 1% click a link in the summary, 26% vs 16% session ends, 18% of searches had a summary); Seer Interactive
September 2025 CTR update (published Nov 4, 2025; 3,119 informational queries, 42 orgs; AIO organic CTR 1.76% to
0.61%, paid 19.70% to 6.34%; cited vs not cited); Whitespark AI Overviews in local search study (May 12, 2025;
Houston, Phoenix, Denver; 540 queries; 68% overall; local intent 15% AIO vs 93% local pack; informational 92%/6%;
hybrid 97%/17%); BrightLocal local AI visibility study (Sept 16, 2026; ~200,000 prompts; Maps 66% vs 32-38% AI;
AI Mode/AIO share 29.3% of businesses; AIO avg 2.5 businesses; 71.7-78.2% of picks within 10 km; storefront 33.6% vs
SAB 29.4%; GBP ~28.5% of citations); Local Falcon study via GlobeNewswire (May 21, 2025; 60,000 searches, 4,423
businesses; 72.0% vs 68.5%; place names lower trigger rate); Search Engine Roundtable on AI local packs (Jan 16,
2026); Sterling Sky "AI is quietly taking over local SEO" (Sept 21, 2026; Places Scout ~8% of keywords; 1-2
businesses; 32% fewer unique businesses; missing call buttons; 179 GBPs with Jepto); Google Search I/O 2026 post
(May 19, 2026; AI Mode over one billion monthly users; Google calling businesses for home repair, beauty, pet care;
agentic booking for local services); Search Engine Roundtable on Ask Maps (Mar 12, 2026, US and India); PPC Land on
Ask Maps appointment finding (Nov 16, 2026); Google Business Profile help on automated calls (opt-out path); Search
Console Generative AI performance report help (AI Overviews + AI Mode, impressions only); Google Ads help on ads and
AI Overviews (Search, Shopping, PMax eligible; no opt-out; no segmented reporting).
PMax: Google Ads About Performance Max help (exact match Search keywords prioritized; search themes rank like phrase and
broad; objectives incl. Local store visits and promotions); Search Engine Land on PMax negatives 100 to 10,000 (March
2025); Google Ads help "Unlock more visibility and control in Performance Max" (Aug 7, 2025: shared negative lists,
search themes 25 to 50, search terms reporting, device and age controls, channel report); Google's 2026 PMax updates
article (Jan 9, 2026: audience exclusions, budget report, demographics, network segmentation); PPC Land and Search
Engine Journal on channel prioritization and budget allocation (Oct 14, 2026; rollout from Oct 15; Display and search
partners can be Low priority with a % cap incl. 0%; best-effort; Search Display Network setting retired Feb 2027);
Google AI Max for Search help; Optmyzr PMax study (June 16, 2025; 24,702 campaigns; 82% with other types; 10-25% budget
share; ~60 conversions a month).
Geo-fencing: Google Ads help on geographic targeting (radius at least 1 km; Presence vs Presence or interest); Meta
Marketing API basic targeting (custom location radius 0.63-50 miles, city radius 10-50 miles); Meta special ad
category docs (15-mile minimum for housing, employment, financial products and services); GroundTruth geofencing cost
FAQ ($3.50-$15 CPM industry mobile/desktop, $10-$15 events, $7-$12 video, $20-$50 CTV); Texas HB 4 enrolled text
(TDPSA: precise geolocation within 1,750 feet is sensitive data needing consent; effective July 1, 2024); Insurance
Journal on Texas v. Allstate/Arity (Jan 13, 2025; 45 million); TechCrunch on FTC InMarket order (Jan 19, 2024); Hunton
on Washington's health-facility geofence ban (2,000 feet, July 23, 2023); Google Ads store visit conversions help;
ABC13 on NRG Park becoming Reliant Park (Aug 1, 2026); 93Q Country on 2027 rodeo dates (March 2-21, 2027).
Left out because we couldn't verify: a 2026 independent figure for the share of Houston local searches showing AI
Overviews; smartphone GPS accuracy figures from gps.gov (page blocked); FTC press releases directly (site blocked,
used TechCrunch); the exact date Google began showing AI local packs in Houston; geo-fencing CPMs specific to Houston.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731
L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

SRC = {
    # AI Overviews
    "pew": A("https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/", "Pew Research Center"),
    "seer": A("https://www.seerinteractive.com/insights/aio-impact-on-google-ctr-september-2025-update", "Seer Interactive’s click-through study"),
    "ws": A("https://whitespark.ca/blog/case-study-the-prevalence-of-ai-overviews-in-local-search/", "Whitespark’s local AI Overviews study"),
    "bl": A("https://www.brightlocal.com/research/local-ai-visibility-study/", "BrightLocal’s local AI visibility study"),
    "bl2": A("https://www.brightlocal.com/research/local-ai-visibility-study/", "the same BrightLocal study"),
    "lf": A("https://www.globenewswire.com/de/news-release/2025/05/21/3085651/0/en/Local-Falcon-Study-Uncovers-How-Google-AI-Overviews-Are-Impacting-Local-Businesses.html", "a Local Falcon study"),
    "ser_pack": A("https://www.seroundtable.com/google-ai-overview-local-pack-drops-40773.html", "Search Engine Roundtable"),
    "ssky": A("https://www.sterlingsky.ca/ai-is-quietly-taking-over-local-seo/", "Sterling Sky"),
    "io26": A("https://blog.google/products-and-platforms/products/search/search-io-2026/", "Google’s I/O 2026 Search announcement"),
    "askmaps": A("https://www.seroundtable.com/ask-maps-google-gemini-41068.html", "rolled out on March 12, 2026"),
    "appt": A("https://ppc.land/google-maps-ai-now-calls-us-salons-groomers-and-garages-to-find-open-slots/", "PPC Land reported"),
    "autocalls": A("https://support.google.com/business/answer/7690269?hl=en", "Google’s help page on automated calls"),
    "gsc": A("https://support.google.com/webmasters/answer/16984139", "Search Console’s Generative AI performance report"),
    "adsaio": A("https://support.google.com/google-ads/answer/16297775?hl=en", "Google’s ads and AI Overviews help page"),
    "adsaio2": A("https://support.google.com/google-ads/answer/16297775?hl=en", "Google says"),
    # PMax
    "pmax": A("https://support.google.com/google-ads/answer/10724817?hl=en", "Google’s Performance Max help page"),
    "pmax2": A("https://support.google.com/google-ads/answer/10724817?hl=en", "Google’s own documentation"),
    "neg": A("https://searchengineland.com/google-ads-expands-negative-keyword-limits-pmax-453154", "Search Engine Land"),
    "pmax25": A("https://support.google.com/google-ads/answer/16451273", "Google’s August 2025 Performance Max update"),
    "pmax26": A("https://business.google.com/us/accelerate/resources/articles/new-performance-max-steering-and-reporting-updates-coming-in-2026", "Google’s 2026 Performance Max announcement"),
    "chan": A("https://ppc.land/google-ads-lets-advertisers-limit-display-and-partner-spend-by-percentage/", "PPC Land"),
    "sej": A("https://searchenginejournal.com/google-ads-introduces-channel-prioritization-and-budget-allocation/592833", "Search Engine Journal"),
    "aimax": A("https://support.google.com/google-ads/answer/15910187?hl=en", "Google’s AI Max help page"),
    "opt": A("https://www.optmyzr.com/blog/performance-max-2025-updates-study-analysis/", "Optmyzr’s study of 24,702 Performance Max campaigns"),
    "opt2": A("https://www.optmyzr.com/blog/performance-max-2025-updates-study-analysis/", "Optmyzr"),
    # geo-fencing
    "gloc": A("https://support.google.com/google-ads/answer/1722043", "Google’s location targeting help page"),
    "metab": A("https://developers.facebook.com/docs/marketing-api/audiences/reference/basic-targeting", "Meta’s targeting documentation"),
    "metasac": A("https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/special-ad-category", "Meta’s special ad category rules"),
    "gt": A("https://www.groundtruth.com/faq/how-much-does-geofencing-cost/", "GroundTruth’s pricing FAQ"),
    "gt2": A("https://www.groundtruth.com/faq/how-much-does-geofencing-cost/", "GroundTruth"),
    "tdpsa": A("https://capitol.texas.gov/tlodocs/88R/billtext/html/HB00004F.htm", "the Texas Data Privacy and Security Act"),
    "allstate": A("https://www.insurancejournal.com/news/southcentral/2025/01/13/808043.htm", "Insurance Journal"),
    "inmarket": A("https://techcrunch.com/2024/01/19/ftc-ban-inmarket-location-sale-sharing", "the FTC’s 2024 action against InMarket"),
    "wa": A("https://www.huntonprivacyblog.com/2023/07/06/new-washington-state-geofencing-ban-set-to-take-effect-in-july/", "Washington’s health-facility geofence ban"),
    "sv": A("https://support.google.com/google-ads/answer/6100636", "Google’s store visit conversion rules"),
    "reliant": A("https://abc13.com/post/nrg-stadium-home-houston-texans-rodeo-renamed-reliant-august-2026-company-announces/18893525/", "ABC13"),
    "rodeo": A("https://93qcountry.com/1705006/2027-houston-livestock-show-and-rodeo-dates/", "March 2 through 21, 2027"),
}

AIO = "/blog/ai-overviews-local-search-houston/"
PMAX = "/blog/performance-max-vs-search-campaigns-local/"
GEO = "/blog/geo-fencing-ads-target-customers-nearby/"
AEO = "/blog/show-up-in-chatgpt-ai-search-aeo/"

POSTS = [
    # ------------------------------------------------------------------ post 1: AI Overviews and local search
    {
        "slug": "ai-overviews-local-search-houston",
        "date": "2026-10-01",
        "modified": "2026-11-28",
        "title": "AI Overviews and Local Search in Houston: What Google’s AI Answers Are Doing to Your Clicks and Calls",
        "seo_title": "AI Overviews & Local Search: What Changes for Houston",
        "desc": "What Google AI Overviews, AI Mode and AI local packs are doing to clicks and calls for Houston and The Woodlands businesses, with the data and what to track.",
        "category": "SEO & AI search",
        "icons": ["Google", "Search Console", "Google Business Profile"],
        "art": "b3",
        "hero": "search",
        "hero_alt": "Illustration of a search bar for a report on Google AI Overviews and local search traffic in Houston and The Woodlands",
        "related": ["show-up-in-chatgpt-ai-search-aeo", "rank-in-google-map-pack-houston", "local-seo-myths-houston-the-woodlands"],
        "sections": [
            (None, f"""<p>8% versus 15%.</p>
<p>That’s how often people clicked a regular search result when Google showed an AI summary at the top, compared with when it didn’t, in a March 2025 browsing panel tracked by {SRC['pew']}. Only 1% of those visits included a click on a link inside the summary itself. Roughly half the clicks, gone, on the searches where the summary appeared.</p>
<p>If you run a business in Houston or The Woodlands, the honest follow-up question is whether that’s your clicks. Sometimes it is. A lot of the time it isn’t, and the difference comes down to what kind of search a customer is doing.</p>
<p><b>Short answer:</b> AI Overviews mostly appear on informational and comparison searches, where they cut clicks to websites sharply. Plain “near me” searches still show the map pack most of the time. The newer risk is AI-generated local packs and AI Mode, which show fewer businesses, sometimes without a call button, so calls can drop while rankings look fine.</p>
<p>This page is the data side: where AI answers show up, how much traffic they take, which businesses feel it, and what to watch in your reports. If you want the how-to on getting your business cited, that’s in our {L(AEO, 'AEO playbook for Houston businesses')}.</p>"""),

            ("Do AI Overviews show up for local searches in Houston?", f"""<p>Less than people think for “plumber near me.” Far more than people think for everything around it.</p>
<p>The most useful data here happens to include Houston. {SRC['ws']}, published in May 2025, ran 540 searches by hand across Houston, Phoenix and Denver for six business types: plumbers, personal injury lawyers, dentists, optometrists, medical clinics and real estate agents. AI Overviews appeared on 68% of all those queries. But the split by intent is the part that matters.</p>
<!--fig:intent-->
<p>On searches with clear local intent, the classic map pack still showed up 93% of the time and an AI Overview only 15%. On informational searches, it flipped: AI Overviews on 92%, the map pack on 6%. The hybrid searches (questions with a local angle) showed AI Overviews 97% of the time.</p>
<p>Translate that to a Houston plumbing company and it looks like this:</p>
<ul>
<li><b>Local:</b> “plumber Spring TX” or “emergency plumber near me.” Mostly the map pack, ads and organic results. The old rules apply.</li>
<li><b>Informational:</b> “why does my water heater pop” or “signs of a slab leak.” Almost always an AI Overview, and the answer is usually good enough that nobody clicks.</li>
<li><b>Hybrid:</b> “how much does slab leak repair cost in Houston” or “best plumber in The Woodlands for older homes.” An AI Overview that may name businesses, sometimes with a map pack below it.</li>
</ul>
<p>The study also found prevalence varied more by industry than by city. Real estate was the outlier, with AI Overviews showing on up to half of local-intent searches. If you sell houses in Katy or Montgomery County, you’re further along this curve than a dentist is.</p>"""),

            ("How much traffic do AI Overviews take from local business websites?", f"""<p>On the searches where they appear, a lot. On the searches that turn into calls, less so far.</p>
<!--fig:ctr-->
<p>{SRC['seer']}, updated in November 2025, tracked 3,119 informational queries across 42 organizations. On queries with an AI Overview, organic click-through rate fell from 1.76% in June 2024 to 0.61% in September 2025, and paid click-through fell from 19.70% to 6.34%. Queries without an overview also lost clicks, but less: organic dropped 41% over the same stretch.</p>
<p>One finding gives you something to work with. Brands cited inside the AI Overview had about 35% higher organic click-through and 91% higher paid click-through than brands that weren’t cited. Seer is careful to say that’s a correlation, and we’d read it the same way. Brands that get cited tend to be brands people already recognize.</p>
<p>Pew’s numbers point the same direction from the user side. People ended their browsing session on 26% of visits to a results page with an AI summary, versus 16% without one. They got the answer and left.</p>
<p>So who loses traffic? Mostly the pages written to answer questions: the “how much does a new roof cost” blog post, the “what is a root canal” explainer, the hurricane prep checklist a Conroe generator dealer wrote in 2023. Those pages used to bring in readers who sometimes became customers. AI Overviews now answer the question on Google’s page. If your blog traffic dropped in 2025 and your phone didn’t, this is likely why.</p>"""),

            ("What is an AI local pack, and why are some calls dropping?", f"""<p>This is the change we’d actually worry about, because it hits the searches that make your phone ring.</p>
<p>Around the end of 2025, local search specialists started reporting that Google was replacing the classic three-business map pack with an AI-written version on some searches. {SRC['ser_pack']} covered it in January 2026, quoting reports of some businesses seeing visibility drop 50% or more. In September 2026, {SRC['ssky']} published a deeper look: these AI local packs appeared on roughly 8% of tracked keywords (citing Places Scout data) and rising, often showed only one or two businesses, surfaced 32% fewer unique businesses than the traditional pack, and in many versions dropped the call button.</p>
<!--fig:aipack-->
<p>Sterling Sky also looked at call data from 179 Business Profiles and found year-over-year call declines even for businesses ranking at the top. That’s the uncomfortable part. Most rank trackers can’t see the AI pack yet, so your report says you’re number one while fewer people tap to call.</p>
<p>For a Woodlands HVAC company, a missing call button on a July afternoon when someone’s upstairs unit quits is a real loss. Those searches are on a phone, and people call whoever is easiest to call.</p>
<p>What to take from it: ads still carry call buttons and still sit above both kinds of pack, which is part of why Sterling Sky reported better returns from Google Ads and Local Services Ads lately. Our {L('/blog/local-services-ads-vs-google-ads-home-services/', 'comparison of Local Services Ads and Google Ads')} covers which one fits a home service business.</p>"""),

            ("AI Mode, Ask Maps and Google calling businesses for customers", f"""<p>AI Overviews are one surface. Google now has several, and each one behaves differently with local businesses.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Surface</th><th>Where it shows up</th><th>What it does with local businesses</th><th>Can the customer call you from it?</th></tr></thead>
<tbody>
<tr><td>Classic map pack</td><td>Regular Google results, Maps</td><td>Three businesses, ratings, hours</td><td>Yes, call button on mobile</td></tr>
<tr><td>AI Overview</td><td>Top of regular results</td><td>Summarizes, sometimes names two or three businesses</td><td>Sometimes, through links to the profile</td></tr>
<tr><td>AI local pack</td><td>In place of the map pack on some searches</td><td>Often one or two businesses with AI-written blurbs</td><td>Not always; some versions drop the button</td></tr>
<tr><td>AI Mode</td><td>Its own tab and the new Search box</td><td>Conversational answers, follow-up questions, local lists</td><td>Through profile links and Google’s own calling</td></tr>
<tr><td>Ask Maps</td><td>Google Maps app</td><td>Gemini-powered recommendations and, since November 2026, appointment finding</td><td>Google may call you for the customer</td></tr>
</tbody></table></div>
<p>AI Mode is no longer a side experiment. {SRC['io26']} on May 19, 2026 said it had passed one billion monthly users a year after launch, and announced that for categories like home repair, beauty and pet care, people in the U.S. could ask Google to call businesses on their behalf. Ask Maps, the conversational version inside Google Maps, {SRC['askmaps']} in the U.S. and India. In November 2026, {SRC['appt']} that it now checks online availability and phones beauty, pet care, auto and home repair businesses to find open slots.</p>
<p>That means some of the calls your front desk gets in 2027 will be from a machine asking about price and availability. Train whoever answers the phone to treat those like a customer, because the answer goes straight back to one.</p>
<p>You can control this. Per {SRC['autocalls']}, a verified business can go to its Business Profile, choose More, then Business Profile settings, then Advanced settings, and under “Google automated calls and text messages” turn off bookings and inquiries. We’d leave it on for most service businesses and make sure the phone gets answered.</p>"""),

            ("Which Houston businesses lose the most, and which barely notice?", f"""<p>The newest large dataset is {SRC['bl']}, published in September 2026 from roughly 200,000 local, non-branded prompts across ChatGPT, AI Mode and AI Overviews. A few findings explain who’s exposed.</p>
<ul>
<li><b>Maps is still more reliable.</b> Google Maps showed a tracked business in 66% of searches. The AI surfaces showed it 32% to 38% of the time, and results changed a lot between repeat runs.</li>
<li><b>The two Google AI surfaces disagree.</b> AI Mode and AI Overviews shared only 29.3% of the businesses they named. Showing up in one tells you little about the other.</li>
<li><b>Fewer slots.</b> AI Overviews averaged 2.5 businesses per answer. AI Mode averaged 3.5.</li>
<li><b>Storefronts did a little better</b> than service-area businesses: a 33.6% mention rate versus 29.4%.</li>
<li><b>Proximity still rules.</b> Between 71.7% and 78.2% of the businesses Google’s AI picked sat within 10 km, about six miles, of the search point.</li>
</ul>
<!--fig:map-->
<p>That last point matches {SRC['lf']} from 2025, which found nearby businesses were included more often (72.0% versus 68.5% for ones a bit farther away) and that adding a place name to the search often made an AI Overview less likely to appear at all. “Dentist Sugar Land” behaves more like the old search than “best dentist for kids near me.”</p>
<p>Putting the studies together with what we see in Houston-area accounts, here’s our rough read on exposure. Treat it as judgment. Nobody has measured this cleanly yet.</p>
<ul>
<li><b>Most exposed:</b> real estate agents, remodelers, pool and outdoor living builders, med spas, cosmetic dentists and law firms. Their customers research for weeks before they call, and that research is exactly the kind of search AI answers well.</li>
<li><b>Middle:</b> general dentists, clinics, physical therapy, restaurants and retail. Plenty of “near me” traffic, but also a lot of “best” and “which is better” searches.</li>
<li><b>Least exposed, for now:</b> emergency plumbing, HVAC repair, locksmiths and towing. The person with water on the kitchen floor in Pearland isn’t reading a summary. The AI local pack is the risk to watch here, not AI Overviews.</li>
</ul>"""),

            ("How do you tell if AI Overviews are hurting your business?", f"""<p>Not from a rank tracker. You’ll need four reports side by side.</p>
<!--fig:track-->
<p>Two of those are new. {SRC['gsc']} now shows how often links to your site appeared in AI Overviews and AI Mode. It reports impressions only, no clicks, but it tells you which pages Google’s AI is pulling from. Compare that against your regular performance report and you’ll often see the pattern below: impressions holding or rising while clicks per impression slide.</p>
<!--fig:pattern-->
<p>The other report that matters is the one people skip: Business Profile calls compared with your call tracking. If your call tracking shows calls from Google organic and the profile dropping while rankings look the same, the AI pack is the first suspect. Our guide to {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking that shows which ads ring the phone')} covers the setup.</p>
<p>For paid search, {SRC['adsaio']} says text and Shopping ads from existing Search, Shopping and Performance Max campaigns can appear inside AI Overviews in the U.S., that you can’t opt out, and that there’s no segmented reporting for those placements. So if your paid click-through rate drops on informational keywords, that may be AI Overviews too, and there’s no report that will confirm it. Our {L(PMAX, 'Performance Max vs. Search comparison')} gets into which campaign types are eligible.</p>"""),

            ("What should a Houston business change because of AI search?", f"""<p>Less than the panic suggests. The things that get you named in AI answers are mostly the things that already won the map pack: a complete Business Profile, steady reviews that mention specific services and neighborhoods, and clear service and city pages. BrightLocal found the Business Profile was the single largest source cited by Google’s AI surfaces, at about 28.5% of citations, with business websites making up most of the rest.</p>
<p>What does change is where you put effort:</p>
<ul>
<li><b>Stop measuring blog posts by traffic alone.</b> A “how much does a pool cost in Houston” page that gets half the clicks but gets cited in the AI answer may be doing more than it used to.</li>
<li><b>Give people a reason to click that a summary can’t satisfy.</b> Real prices, online booking, project photos from Cypress and Tomball, a financing calculator. AI can describe you. It can’t show your calendar.</li>
<li><b>Protect the calls.</b> If your business depends on phone calls from mobile searches, paid search and Local Services Ads carry call buttons the AI pack may not. That’s insurance, and it’s measurable.</li>
<li><b>Answer the phone.</b> Google calling on a customer’s behalf only works for you if someone picks up.</li>
<li><b>Track four reports, monthly.</b> Rankings alone will tell you everything’s fine right up until it isn’t.</li>
</ul>
<!--fig:plan-->
<p>The step-by-step side of this (crawler access, how to phrase service pages, getting mentioned in the places AI tools read) lives in our {L(AEO, 'AEO playbook')}, and the map pack fundamentals are in our {L('/blog/rank-in-google-map-pack-houston/', 'Houston map pack guide')}. If you’d like a senior strategist to look at your own traffic and calls and build a plan that fits your business, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Do AI Overviews replace the Google map pack in Houston?",
             "Not on most local searches yet. In Whitespark’s study, which included Houston, the map pack appeared on 93% of clearly local searches and AI Overviews on only 15%. The bigger change is the AI local pack, an AI-written version of the map pack that Sterling Sky found on about 8% of keywords in 2026. It often shows one or two businesses instead of three and sometimes has no call button."),
            ("Why did my website traffic drop but my phone calls didn’t?",
             "Most likely because AI Overviews are answering the informational searches that used to bring readers to your blog or guides. Studies from Pew and Seer Interactive show clicks fall sharply when an AI summary appears, and those summaries show up mostly on question-style searches. Searches for a service plus a town, like AC repair Spring, still lean on the map pack and ads, so calls hold up better."),
            ("Can I see AI Overview traffic in Google Search Console?",
             "Partly. Search Console’s Generative AI performance report shows impressions when links to your site appear in AI Overviews and AI Mode, broken down by page, country, date and device. It doesn’t show clicks from those features separately. Compare it with your regular performance report and your Business Profile calls to see whether impressions are holding while clicks and calls fall."),
            ("Is Google calling my business on behalf of customers?",
             "It may be. Google announced in 2026 that people in the U.S. can ask it to call businesses in categories like home repair, beauty and pet care to check prices and availability, and Ask Maps began calling businesses to find appointment slots in November 2026. You can turn off booking and inquiry calls in your Business Profile under Business Profile settings, then Advanced settings."),
            ("Do Google Ads show up in AI Overviews in Houston?",
             "Yes. Google says text and Shopping ads from existing Search, Shopping and Performance Max campaigns are eligible to appear in AI Overviews in the U.S., and also above and below them. You can’t opt out of the AI Overview placement, and Google Ads doesn’t offer separate reporting for it, so watch click-through rate on informational keywords for unexplained drops."),
        ],
        "figures": {
            "intent": {
                "type": "bars",
                "title": "What shows up, by type of search",
                "sub": "Share of local business searches showing each feature (Houston, Phoenix and Denver, 540 queries)",
                "items": [["Local intent: map pack", 93, "93%"], ["Local intent: AI Overview", 15, "15%"], ["Informational: AI Overview", 92, "92%"], ["Informational: map pack", 6, "6%"], ["Hybrid: AI Overview", 97, "97%"], ["Hybrid: map pack", 17, "17%"]],
                "highlight": [0, 1],
                "alt": "Bar chart of how often AI Overviews and the map pack appear on local, informational and hybrid searches including Houston",
                "caption": f"Source: {SRC['ws']} (May 2025). Plain “service + town” searches still mostly get the map pack.",
            },
            "ctr": {
                "type": "stats",
                "title": "What AI summaries do to clicks",
                "stats": [["8%", "of visits clicked a result when an AI summary showed"], ["15%", "clicked when there was no summary"], ["-61%", "organic click-through on AI Overview queries, mid-2024 to Sept 2025"], ["-68%", "paid click-through on the same queries"]],
                "note": "Pew: 900 U.S. adults, March 2025. Seer: 3,119 informational queries across 42 organizations.",
                "alt": "Statistics on how Google AI Overviews reduce clicks to websites, relevant to Houston and The Woodlands businesses",
                "caption": f"Sources: {SRC['pew']} and {SRC['seer']}.",
            },
            "aipack": {
                "type": "compare",
                "title": "Classic map pack vs. AI local pack",
                "left": {"title": "Classic map pack", "items": ["Three businesses", "Call button on mobile", "Stars, hours and distance up front", "Visible in rank trackers", "Ranking mostly tracks the profile"]},
                "right": {"title": "AI local pack (plan for it)", "items": ["Often one or two businesses", "Call button sometimes missing", "AI-written blurb about each business", "Most rank trackers can’t see it yet", "32% fewer unique businesses surface"]},
                "alt": "Comparison of the classic Google map pack and the AI local pack for local searches in Houston and The Woodlands",
                "caption": f"Based on reporting by {SRC['ssky']} and {SRC['ser_pack']}.",
            },
            "map": {
                "type": "map",
                "title": "How close the AI’s picks tend to be",
                "sub": "72% to 78% of businesses named by Google’s AI sat within 10 km (about 6 miles) of the search point",
                "highlight": ["The Woodlands", "Shenandoah", "Spring"],
                "note": "10 km is roughly six miles, inside the first ring. Distances are approximate.",
                "alt": "Map of The Woodlands and north Houston showing the roughly six-mile radius where most AI search recommendations come from",
                "caption": f"Source: {SRC['bl']} (September 2026). A Conroe or Tomball business rarely gets named for a search made in Shenandoah.",
            },
            "track": {
                "type": "checklist",
                "title": "The monthly AI search check",
                "sub": "Four reports, side by side, once a month",
                "items": ["Search Console: clicks and impressions by page", "Search Console: Generative AI report impressions", "Business Profile: calls, website clicks, directions", "Call tracking: calls by source (organic, profile, ads)", "Paid search: click-through on informational keywords", "Manual check: your top five searches from three ZIP codes", "CRM: leads and booked jobs by source"],
                "alt": "Checklist of reports to track AI Overview impact for a Houston or The Woodlands business each month",
                "caption": "Rankings alone won’t show an AI local pack replacing your map listing.",
            },
            "pattern": {
                "type": "columns",
                "title": "The pattern to look for in Search Console",
                "sub": "Clicks per impression on a service site’s how-to pages, indexed to January 2025 = 100",
                "labels": ["Jan ’25", "Apr ’25", "Jul ’25", "Oct ’25", "Jan ’26", "Apr ’26", "Jul ’26", "Oct ’26"],
                "values": [100, 92, 81, 72, 66, 61, 58, 55],
                "highlight": [5, 6, 7],
                "y_label": "Index",
                "note": "Illustrative example, not client data",
                "alt": "Column chart showing falling click-through on informational pages for a Houston service business after AI Overviews",
                "caption": "Impressions steady, clicks sliding: that’s usually AI Overviews, not a ranking loss.",
            },
            "plan": {
                "type": "steps",
                "title": "A 60-day response plan",
                "steps": [["Week 1", "Set up the four-report check. Note which pages have the biggest click drops."], ["Week 2", "Search your top services from The Woodlands, Spring and Katy ZIPs. Screenshot what shows: map pack, AI pack, AI Overview."], ["Weeks 3-4", "Fill every Business Profile field. Ask recent customers for reviews that name the service and area."], ["Weeks 5-6", "Add prices, booking and real photos to the pages AI keeps citing."], ["Weeks 7-8", "If calls from organic fell, test paid search or Local Services Ads on your top services."]],
                "alt": "Steps in a 60-day plan for a Houston or The Woodlands business responding to Google AI Overviews",
                "caption": "Most of this is work that also helps the map pack, so none of it is wasted if AI search changes again.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: Performance Max vs Search
    {
        "slug": "performance-max-vs-search-campaigns-local",
        "date": "2026-09-23",
        "modified": "2026-11-28",
        "title": "Performance Max vs. Search Campaigns for Local Businesses in Houston: Which Should You Run?",
        "seo_title": "Performance Max vs. Search for Local Businesses (Houston)",
        "desc": "Performance Max or Search for a Houston or The Woodlands local business? What each does, the 2025-2026 PMax changes, a setup checklist and a budget split.",
        "category": "Paid ads",
        "icons": ["Google Ads", "Google Analytics", "Tag Manager"],
        "art": "b5",
        "hero": "filter",
        "hero_alt": "Illustration of a filter funnel for a Performance Max vs. Search campaign comparison for Houston and The Woodlands businesses",
        "related": ["small-business-guide-google-ads-2026", "google-ads-not-converting-clicks-no-calls", "google-ads-cost-per-click-houston-benchmarks"],
        "sections": [
            (None, f"""<p>Verdict first: most local service businesses in Houston and The Woodlands should start with Search and earn their way into Performance Max.</p>
<p>That’s not a knock on Performance Max. It can be very good. But it optimizes toward whatever you tell it counts as a conversion, it spends across channels a plumber in Tomball doesn’t need, and it needs a steady flow of real conversion data before its automation has anything to learn from. A new or small account usually has none of those.</p>
<p><b>Short answer:</b> run Search first if you’re a local service business with a limited budget, because you control keywords, locations and messages and can see every search term. Add Performance Max once tracking counts only qualified leads or sales and you have steady conversion volume. Retailers, restaurants and multi-location brands can start PMax sooner.</p>
<p>Below: what each campaign type actually does, the 2025 and 2026 changes that made PMax easier to control, how the two campaigns split traffic, and a setup and budget plan.</p>"""),

            ("What’s the difference between Performance Max and Search?", f"""<p>Search shows text ads when people search terms you choose. Performance Max takes your goals, budget, creative and audience hints, and lets Google decide where to show ads across nearly all of its inventory. {SRC['pmax']} lists the channels: Search, YouTube, Maps, Gmail and Discover (grouped as “Google channels”), plus the Display Network and search partner sites.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Question</th><th>Search campaign</th><th>Performance Max</th></tr></thead>
<tbody>
<tr><td>Where ads run</td><td>Google Search (and search partners if you leave them on)</td><td>Search, Maps, YouTube, Gmail, Discover, Display, search partners</td></tr>
<tr><td>What triggers an ad</td><td>Your keywords and match types</td><td>Google’s read of your assets, landing pages, search themes and signals</td></tr>
<tr><td>Location control</td><td>Full, including radius and “presence” settings</td><td>Same location settings, less control over which surfaces use them</td></tr>
<tr><td>Search terms visibility</td><td>Full search terms report</td><td>Search terms reporting since 2025, less granular than Search</td></tr>
<tr><td>Negative keywords</td><td>Campaign, ad group and lists</td><td>Up to 10,000 per campaign plus shared lists since 2025</td></tr>
<tr><td>Creative needed</td><td>Headlines and descriptions</td><td>Headlines, descriptions, images, logos, ideally video</td></tr>
<tr><td>Best at</td><td>Catching people already looking for the service</td><td>Finding extra conversions across channels once it has data</td></tr>
<tr><td>Main risk</td><td>Missing demand you didn’t think to bid on</td><td>Spending on cheap placements and junk “conversions”</td></tr>
</tbody></table></div>
<p>For a business where the buying moment is a search (“AC repair Spring,” “dentist open Saturday Kingwood,” “roof leak repair Pearland”), Search does the core job directly. Performance Max adds reach around that moment. Whether the extra reach is worth it depends almost entirely on what you’re measuring.</p>"""),

            ("What changed in Performance Max in 2025 and 2026?", f"""<p>If you tried PMax in 2022 or 2023 and gave up because it was a black box, it’s worth another look. Google has added most of the controls advertisers complained about.</p>
<!--fig:timeline-->
<p>In March 2025, the negative keyword limit for PMax went from 100 to 10,000 per campaign, per {SRC['neg']}. {SRC['pmax25']} in August added shared negative keyword lists, raised search themes from 25 to 50 per asset group, made search terms reporting available, and rolled out device and age controls and a channel performance report. {SRC['pmax26']} in January added customer list exclusions, a budget report and demographic breakdowns.</p>
<p>The biggest change for local advertisers came in October 2026. Per {SRC['chan']} and {SRC['sej']}, Google introduced channel prioritization and budget allocation: you can mark the Display Network and search partners as low priority and cap their share of the daily budget, down to 0%. Google calls the cap best-effort, not a hard limit, and the Google-owned channels (Search, YouTube, Maps, Gmail, Discover) still can’t be ranked separately. It’s rolling out over the following months, so check whether your account has it.</p>
<p>For a Woodlands med spa or a Katy roofing company, that Display cap matters. In accounts we’ve audited, a meaningful share of junk PMax leads traced back to Display and partner placements. Being able to turn those down without killing the campaign is new.</p>"""),

            ("Does Performance Max steal traffic from your Search campaigns?", f"""<p>It can, but the rules are clearer than people assume.</p>
<p>{SRC['pmax2']} says Search campaigns with an exact match keyword are prioritized over Performance Max when the query matches that keyword. Search themes inside PMax are treated the same as phrase and broad match keywords. So if you have “water heater repair the woodlands” as an exact match keyword and someone searches exactly that, your Search campaign should get it.</p>
<p>Where overlap happens is everything else: close variants, broad match, long questions, map searches, and brand searches. Three settings stop most of the cannibalizing we see:</p>
<ul>
<li><b>Brand exclusions in PMax.</b> Otherwise it happily takes credit for people searching your company name, which they’d have found anyway. Run brand in its own Search campaign.</li>
<li><b>Exact match on your money terms in Search.</b> The terms you can’t afford to lose control of (“emergency plumber Conroe,” “Invisalign Sugar Land”) should exist as exact match in Search.</li>
<li><b>A shared negative list on both.</b> Jobs, careers, salary, training, DIY, parts, “how to,” free, and any service you don’t offer.</li>
</ul>
<p>If you’ve turned on AI Max in a Search campaign, note one wrinkle from {SRC['aimax']}: broad keywords there aren’t treated as exact match for prioritization. To keep the priority, add exact match copies of your key terms.</p>"""),

            ("Which gets better leads, Performance Max or Search?", f"""<p>For local lead generation, Search usually wins on quality, and the data backs that more than you’d expect.</p>
<!--fig:optmyzr-->
<p>{SRC['opt']} found 82% of advertisers ran PMax alongside Search, Shopping or Display, and that Search showed clear wins next to it. Its data hinted that conversion rate and cost per acquisition looked better when PMax stayed around 10% to 25% of budget, and it suggested PMax’s automation works best with roughly 60 or more conversions a month. Most Houston service businesses spending a few thousand a month don’t have that.</p>
<p>The deeper issue is what PMax is told to chase. It will find more of whatever you count as a conversion. If that’s every form fill, including the spam and the “do you sell parts” inquiries, it will find more of those, often cheaply, often on Display.</p>
<!--fig:quality-->
<p>That’s why we treat conversion tracking as the real decision, ahead of which campaign type to run. Count calls over 60 seconds instead of all calls. Import qualified leads or booked jobs from your CRM so Google learns which clicks became revenue. Our guide on {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls in GA4 and Google Ads')} walks through it, and {L('/blog/google-ads-click-fraud-spam-leads/', 'our post on spam leads')} covers the junk-filtering side.</p>"""),

            ("When does Performance Max make sense for a local business?", f"""<p>There are businesses in Greater Houston where we’d run PMax early.</p>
<!--fig:fit-->
<ul>
<li><b>Retail and restaurants with walk-in goals.</b> PMax has a “Local store visits and promotions” objective and shows on Maps, where people deciding where to eat or shop near Market Street or First Colony actually look.</li>
<li><b>Multi-location brands.</b> A franchise with ten locations from Cypress to League City has more data and more creative, which PMax needs.</li>
<li><b>Ecommerce with a product feed.</b> Shopping inventory runs through PMax, and the case for it is stronger there.</li>
<li><b>Businesses with real video and photos.</b> Without them, Google generates assets for you, and they look like it.</li>
<li><b>Accounts where Search is maxed out.</b> If your Search campaigns already capture most of the available demand at a good cost, PMax is a reasonable next dollar.</li>
</ul>
<p>And a few where we wouldn’t: a brand-new account, a single-truck service business on $1,500 a month, any business still counting page views or “contact page visits” as conversions, and regulated categories where you need tight control over where ads appear.</p>"""),

            ("How to set up Performance Max for a local service business", f"""<p>If you’ve decided to run it, this is the setup we’d use. Most of these settings are off by default.</p>
<!--fig:setup-->
<p>Two points deserve more explanation. First, location. Use “Presence: people in or regularly in your included locations” rather than the default “presence or interest,” which per {SRC['gloc']} also reaches people who’ve shown interest in your area from elsewhere. A Woodlands HVAC company doesn’t need clicks from someone in Ohio researching a move. Our {L(GEO, 'guide to geo-fencing and radius targeting')} covers the location side in more depth.</p>
<p>Second, final URL expansion. Left on, PMax can send people to any page on your site, including the careers page and a 2021 blog post. Turn it off, or use URL exclusions, until you’re confident your site has only pages you’d want an ad to land on.</p>
<p>Here’s how the same Woodlands HVAC company might set up each campaign:</p>
<div class="bp-tbl"><table>
<thead><tr><th>Setting</th><th>Search campaign</th><th>Performance Max</th></tr></thead>
<tbody>
<tr><td>Goal</td><td>Calls 60s+ and booked-job imports</td><td>Same conversions, nothing softer</td></tr>
<tr><td>Targeting</td><td>Exact and phrase: “ac repair the woodlands,” “ac repair spring tx”</td><td>Search themes: AC repair, heater repair, new system install</td></tr>
<tr><td>Locations</td><td>The Woodlands, Spring, Conroe, Magnolia ZIPs; presence only</td><td>Same list, presence only</td></tr>
<tr><td>Negatives</td><td>Shared list: jobs, training, parts, DIY, window unit, “how to”</td><td>Same shared list, plus brand exclusion</td></tr>
<tr><td>Channels</td><td>Search only, partners off</td><td>Display and partners set to low priority, capped</td></tr>
<tr><td>Assets</td><td>Ad copy with town names and response times</td><td>Real truck and tech photos, a 15-second phone video</td></tr>
</tbody></table></div>
<p>The account structure and keyword side of Search is covered in our {L('/blog/small-business-guide-google-ads-2026/', 'Google Ads guide for Houston small businesses')}.</p>"""),

            ("How much budget do you need for Performance Max?", f"""<p>Google’s budget panel in the PMax setup suggests low, medium and high daily budgets, and per {SRC['pmax2']} the low one is the minimum it recommends. In practice, the question is less about PMax’s minimum and more about whether Search has room to grow first.</p>
<p>If your Search campaigns are limited by budget on high-intent terms, adding PMax splits the same money across more places. Fix Search first. Our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston cost-per-click benchmarks')} will tell you roughly what those clicks cost in your category.</p>
<p>Once Search is healthy, we usually phase PMax in rather than flipping a switch:</p>
<!--fig:split-->
<p>That ramp keeps PMax inside the 10% to 25% range that looked strongest in {SRC['opt2']}’s data while it learns, and gives you a few months of side-by-side cost per qualified lead. If PMax can’t beat or match Search on that number after a fair test, it goes back to zero. No hard feelings.</p>
<p>One more thing to know about budget: your PMax and Search ads can both appear in AI Overviews now, and {SRC['adsaio']} says there’s no separate reporting for that placement. Our {L(AIO, 'post on AI Overviews and local search')} covers what that’s doing to click-through rates.</p>"""),

            ("Should you use AI Max instead of Performance Max?", f"""<p>For a lot of local businesses, AI Max is the more interesting option, because it adds some of PMax’s automation without giving up the Search campaign you already understand.</p>
<p>Per {SRC['aimax']}, AI Max isn’t a separate campaign type. It’s a set of features you switch on inside an existing Search campaign: search term matching (broad match plus matching based on your assets and landing pages), text customization (Google writes ad variations from your site and existing ads), and final URL expansion (Google picks the landing page). You keep keywords, ad groups and the search terms report.</p>
<p>The controls are the part we like. You can set brand inclusions and exclusions, use locations of interest at the ad group level, and include or exclude specific URLs as landing pages. Google also notes AI Max won’t be effective if the campaign is limited by budget, which is the same lesson as PMax: automation needs room to test.</p>
<p>Our usual order for a Houston service business is plain Search first, then AI Max on the campaign with the most conversion data, then PMax if there’s still budget and demand left. AI Max keeps the experiment inside a structure where you can see what it’s doing, and if text customization starts writing claims you can’t back up (“same-day service in Katy” when you can’t promise it), you can add text guidelines or switch it off.</p>"""),

            ("A 90-day plan for Search and Performance Max", f"""<p>If you’re starting from scratch, or restarting an account that’s been running PMax alone, this is the order we’d go in.</p>
<!--fig:plan-->
<p>Most of the money in local Google Ads is still made or lost in tracking and search terms, whichever campaign type you pick. If your current account has clicks but no calls, start with our {L('/blog/google-ads-not-converting-clicks-no-calls/', '12-point Google Ads audit')}. Our {L('/services/search-marketing/', 'search marketing team')} runs both campaign types for Houston businesses, and if you’d like a senior strategist to look at your account and goals and build a plan around them, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Is Performance Max better than Search for local businesses in Houston?",
             "Usually not as a starting point. Search lets a local service business control keywords, locations and messages and see every search term, which matters on a limited budget. Performance Max works better once your tracking counts only qualified leads or sales and you have steady conversion volume. Retailers, restaurants and multi-location brands can often start it sooner because they have more data and creative."),
            ("Should I run Performance Max and Search campaigns at the same time?",
             "Often, yes, once Search is working. Google prioritizes Search campaigns with an exact match keyword when the query matches, so keep your most valuable terms as exact match in Search. Add brand exclusions to Performance Max, share one negative keyword list across both, and compare cost per qualified lead over a few months before shifting budget."),
            ("Can you stop Performance Max from showing on the Display Network?",
             "Partly. Since October 2026 Google has been rolling out channel prioritization, which lets you mark Display and search partners as low priority and cap their share of daily budget, including at 0%. Google says the cap is best-effort, not guaranteed. A full on-off switch for Display and partners has only been in a limited pilot, so check what your account shows."),
            ("Why is Performance Max getting me spam leads?",
             "Usually because it’s optimizing toward a conversion that’s too easy to trigger, such as every form submission. Performance Max finds more of whatever you count, often on cheaper Display and partner placements. Count only qualified actions like calls over 60 seconds, import qualified leads or booked jobs from your CRM, add spam protection to forms, and lower the priority of Display and partners."),
            ("How many conversions does Performance Max need to work?",
             "Google doesn’t publish a hard minimum. Optmyzr’s study of 24,702 Performance Max campaigns suggested around 60 or more conversions a month for its automation to work well. Many small Houston and The Woodlands service businesses get fewer than that, which is one reason we usually start them with Search and add Performance Max once volume and tracking are solid."),
        ],
        "figures": {
            "timeline": {
                "type": "steps",
                "title": "How Performance Max got more controllable",
                "steps": [["March 2025", "Negative keyword limit rises from 100 to 10,000 per campaign."], ["August 2025", "Shared negative lists, 50 search themes per asset group, search terms reporting, device and age controls."], ["January 2026", "Customer list exclusions, a budget report and demographic breakdowns announced."], ["October 2026", "Channel prioritization: Display and search partners can be set to low priority and capped, down to 0%."], ["February 2027", "Google retires the old Search campaign Display Network allocation setting."]],
                "alt": "Timeline of Performance Max changes in 2025 and 2026 relevant to Houston and The Woodlands advertisers",
                "caption": f"Sources: {SRC['neg']}, {SRC['pmax25']}, {SRC['pmax26']} and {SRC['sej']}.",
            },
            "optmyzr": {
                "type": "stats",
                "title": "What a large PMax study found",
                "stats": [["24,702", "Performance Max campaigns analyzed"], ["82%", "of advertisers ran PMax alongside other campaign types"], ["10-25%", "PMax budget share where conversion rate and CPA looked best"], ["60+", "conversions a month suggested for PMax to work well"]],
                "note": "2024 campaign data, published June 2025",
                "alt": "Statistics from a study of Performance Max campaigns, relevant to Houston and The Woodlands local advertisers",
                "caption": f"Source: {SRC['opt']}.",
            },
            "quality": {
                "type": "funnel",
                "title": "PMax finds more of whatever you count",
                "stages": [["All form fills and all calls", "Easy to game"], ["Calls over 60 seconds", "Better"], ["Qualified leads from your CRM", "Good"], ["Booked jobs or sales, imported", "Best"]],
                "alt": "Funnel showing better conversion actions for Performance Max campaigns for Houston and The Woodlands businesses",
                "caption": "The further down this funnel your conversion goal sits, the safer PMax becomes.",
            },
            "fit": {
                "type": "compare",
                "title": "Where to start, by business type",
                "left": {"title": "Start with PMax", "items": ["Retail and restaurants chasing store visits", "Multi-location brands with lots of data", "Ecommerce with a product feed", "Accounts where Search is already maxed"]},
                "right": {"title": "Start with Search", "items": ["Single-location service businesses", "Budgets under a few thousand a month", "New accounts with no conversion history", "Regulated or sensitive categories", "Anyone still tracking soft conversions"]},
                "alt": "Comparison of which Houston and The Woodlands businesses should start with Performance Max or Search campaigns",
                "caption": "Most local service businesses land on the right-hand side.",
            },
            "setup": {
                "type": "checklist",
                "title": "PMax setup checklist for a local service business",
                "items": ["Conversion goal set to qualified calls or imported leads only", "Brand exclusions on; brand runs in Search", "Shared negative keyword list applied", "Location set to presence only", "Display and search partners set to low priority with a cap", "Final URL expansion off or URL exclusions set", "One asset group per service line", "Real photos and a short video uploaded", "Customer list added as a signal or exclusion", "Search themes for each service, up to 50"],
                "alt": "Checklist for setting up Performance Max for a local service business in Houston and The Woodlands",
                "caption": "Several of these are off or set loosely by default, so check each one.",
            },
            "split": {
                "type": "columns",
                "title": "A typical PMax ramp alongside Search",
                "sub": "Performance Max share of total Google Ads budget, by month",
                "labels": ["Mo 1", "Mo 2", "Mo 3", "Mo 4", "Mo 5", "Mo 6"],
                "values": [0, 0, 10, 15, 20, 25],
                "highlight": [2, 3, 4, 5],
                "y_label": "% of budget",
                "note": "Illustrative example. PMax goes back to zero if it can’t match Search on cost per qualified lead.",
                "alt": "Column chart of how a Houston or The Woodlands business might phase Performance Max budget in beside Search",
                "caption": "Two months of clean Search data first, then a gradual test.",
            },
            "plan": {
                "type": "steps",
                "title": "A 90-day Search and PMax plan",
                "steps": [["Days 1-14", "Fix tracking: calls 60s+, form spam filters, CRM lead import. Build the shared negative list."], ["Days 15-45", "Run tight Search campaigns: brand, top services as exact and phrase, presence-only locations."], ["Days 46-60", "Review search terms weekly. Note cost per qualified lead by service and town."], ["Days 61-75", "Launch PMax at 10% of budget with brand exclusions, low-priority Display and real assets."], ["Days 76-90", "Compare cost per qualified lead. Scale the winner, cut or rebuild the loser."]],
                "alt": "Steps in a 90-day plan for running Search and Performance Max for a Houston or The Woodlands local business",
                "caption": "The comparison that matters is cost per qualified lead, not Google’s reported conversions.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: geo-fencing
    {
        "slug": "geo-fencing-ads-target-customers-nearby",
        "date": "2026-09-20",
        "modified": "2026-11-28",
        "title": "Geo-Fencing Ads in Houston and The Woodlands: How to Reach Customers Near Your Store, What It Costs and the Rules",
        "seo_title": "Geo-Fencing Ads: Reach Customers Near Your Store (Houston)",
        "desc": "How geo-fencing ads work for Houston and The Woodlands businesses: radius vs. true geo-fences, what they cost, Texas privacy rules and how to measure visits.",
        "category": "Paid ads",
        "icons": ["Meta", "Google Ads", "Instagram"],
        "art": "b6",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for a guide to geo-fencing ads that reach customers near stores in Houston and The Woodlands",
        "related": ["retargeting-explained", "tiktok-ads-local-business-houston", "streaming-tv-ads-worth-it-small-business"],
        "sections": [
            (None, f"""<p>Three different products get sold as “geo-fencing,” and most of the confusion (and most of the wasted money) comes from not knowing which one you’re buying.</p>
<ol>
<li><b>Radius targeting</b> in Google Ads or Meta. You pick a point and a distance. Cheap, simple, available to anyone.</li>
<li><b>True geo-fencing</b> through a programmatic ad vendor. A polygon drawn around a specific building or lot, using location data collected from phone apps.</li>
<li><b>Geo-fence retargeting</b>, sometimes called conquesting. Phones that were inside the fence get ads for days or weeks afterward, wherever they go.</li>
</ol>
<p><b>Short answer:</b> geo-fencing shows ads to people whose phones are, or recently were, inside an area you choose, such as your neighborhood, an event or a competitor’s location. For most Houston-area small businesses, radius targeting on Meta and Google does most of the job. True geo-fences make sense for events, trade shows and conquesting, at roughly $3.50 to $15 per thousand impressions.</p>
<p>This guide covers how each works, what they cost, where they work around Houston and The Woodlands, the Texas privacy rules vendors don’t always mention, and how to tell whether any of it brought people through the door.</p>"""),

            ("How do geo-fencing ads actually work?", f"""<p>The radius version is simple: Google or Meta already knows roughly where its users are from their devices and accounts, and you tell it which area to serve. The programmatic version has more moving parts, and they matter when you’re judging a vendor’s claims.</p>
<!--fig:how-->
<p>A few practical limits follow from that chain. The fence only “sees” phones running an app that shares location data with the vendor’s supply. Location accuracy drops indoors and between tall buildings, so a fence around one office floor at Hughes Landing or one storefront in a strip center on FM 1960 will catch neighbors and passersby too. And because the ads run later in apps and on websites, the person sees your ad at home that evening, not standing in the parking lot.</p>
<p>None of that makes it useless. It means a geo-fence builds an audience you reach later. Nobody gets a tap on the shoulder. Treat it like {L('/blog/retargeting-explained/', 'retargeting')} with a location filter, because that’s close to what it is.</p>"""),

            ("Google and Meta radius targeting vs. true geo-fencing", f"""<p>Here’s how the options compare for a local business.</p>
<div class="bp-tbl"><table>
<thead><tr><th></th><th>Google Ads radius</th><th>Meta radius</th><th>Programmatic geo-fence</th></tr></thead>
<tbody>
<tr><td>Smallest area</td><td>1 km radius</td><td>0.63 miles around an address or pin</td><td>A drawn polygon, as small as one building</td></tr>
<tr><td>Who it reaches</td><td>People in, or interested in, the area (your choice)</td><td>People Meta places in the area</td><td>Phones seen inside the fence, often with lookback</td></tr>
<tr><td>Where ads show</td><td>Search, Maps, YouTube, Display</td><td>Facebook, Instagram, Messenger, Audience Network</td><td>Apps and websites through ad exchanges, sometimes CTV</td></tr>
<tr><td>Restrictions</td><td>Sensitive categories limited</td><td>15-mile minimum for housing, jobs and financial ads</td><td>Depends on vendor; Texas privacy law applies</td></tr>
<tr><td>Minimum spend</td><td>None</td><td>None</td><td>Vendor minimums are common</td></tr>
<tr><td>Measurement</td><td>Calls, forms, store visits if eligible</td><td>Leads, messages, offline conversions</td><td>Vendor-reported visits; verify with a holdout</td></tr>
</tbody></table></div>
<p>The limits come from {SRC['gloc']}, which requires a radius of at least 1 km and warns small radiuses may show ads only intermittently, and {SRC['metab']}, which allows a custom location radius from 0.63 to 50 miles. If your ads are for housing, employment or financial products and services (loans, credit and the like), {SRC['metasac']} set a 15-mile minimum around any address or pin in the U.S., and ZIP code targeting isn’t allowed. A Montgomery County home builder can’t fence one subdivision on Meta. It can target a 15-mile radius around The Woodlands.</p>
<p>One Google setting causes more wasted local spend than any geo-fence: location options. The default reaches people who’ve shown interest in your area. Switch to presence only if you want people physically there. We cover that in more detail in our {L(PMAX, 'Performance Max vs. Search comparison')}, since it applies to both campaign types.</p>"""),

            ("How much do geo-fencing ads cost in Houston?", f"""<p>Programmatic geo-fencing is usually sold by the thousand impressions (CPM). {SRC['gt']} puts industry pricing for mobile and desktop at $3.50 to $15 CPM and connected TV at $20 to $50, and recommends $10 to $15 for event and short-flight campaigns. Some vendors also sell on cost per visit.</p>
<!--fig:cpm-->
<p>We couldn’t find Houston-specific CPM data we’d trust, and pricing varies by vendor, data layers and how small the fence is. Small fences with short flights cost more per impression because there are fewer phones to reach.</p>
<p>What a budget buys is simple arithmetic. Here’s a sample month:</p>
<!--fig:math-->
<p>Roughly 18,000 people seeing your ad eight times in a month is real reach for a single location in Spring or Sugar Land. It’s also not many people if your fence is a hospital-sized footprint near the Galleria. Size the budget to the fence, not the other way around.</p>
<p>For comparison, Meta radius campaigns have no minimum and you can test one with a few hundred dollars. Vendors selling true geo-fences often have monthly minimums plus a management fee on top. Ask for both numbers in writing, and ask what share of your spend goes to media versus fees.</p>"""),

            ("Where geo-fencing works around Houston and The Woodlands", f"""<p>The best fences have a reason to exist: a crowd that’s there for something related to what you sell, at a time you can plan for.</p>
<!--fig:map-->
<ul>
<li><b>Events at Reliant Park.</b> NRG Park became Reliant Park on August 1, 2026, per {SRC['reliant']}, and the 2027 rodeo runs {SRC['rodeo']}. A western wear shop, a steakhouse off the 610 Loop or a hotel can fence the grounds during the run. Our {L('/blog/rodeo-season-marketing-houston-the-woodlands/', 'rodeo season marketing guide')} covers the rest of that calendar.</li>
<li><b>Trade shows.</b> A B2B company fencing the George R. Brown Convention Center during an industry show reaches attendees for weeks after with a lookback.</li>
<li><b>Competitor locations.</b> A dental practice in Kingwood fencing the other practices near Kingwood Drive. Legal, common, and only worth it with a real offer.</li>
<li><b>Complementary businesses.</b> A smoothie bar fencing gyms around Research Forest, or a landscaper fencing the model homes in a new Conroe or Magnolia community.</li>
<li><b>Your own new location.</b> A radius around a new store on Grand Parkway for six weeks before opening.</li>
</ul>
<!--fig:fences-->
<p>Fences that rarely work: whole cities (use regular targeting, it’s cheaper), residential neighborhoods (that’s just radius targeting with extra fees), and anywhere people are dealing with something private. More on that next.</p>"""),

            ("Is geo-fencing legal in Texas?", f"""<p>Yes, but the data behind it is regulated, and Texas is enforcing.</p>
<p>Under {SRC['tdpsa']}, in effect since July 1, 2024, “precise geolocation data” (location accurate within a 1,750-foot radius) is sensitive data, and a business that controls it can’t process it without the consumer’s consent. That law mostly falls on the companies collecting and selling location data, not a restaurant buying ads. But it’s why the source of your vendor’s data matters.</p>
<p>The Texas Attorney General has already used it. On January 13, 2025, Texas sued Allstate and its subsidiary Arity, alleging they paid apps to embed tracking software and collected location and driving data from more than 45 million people, per {SRC['allstate']}. Nationally, {SRC['inmarket']} banned the company from selling products that target phones based on sensitive location data, after the FTC called its consent prompts misleading. And {SRC['wa']}, in effect since July 2023, prohibits geofences within 2,000 feet of in-person health care providers used to track or advertise to people seeking care. That’s a Washington law, but if you run a multi-state healthcare brand, it applies to your locations there.</p>
<p>Our practical rules, which aren’t legal advice:</p>
<!--fig:vendor-->
<p>Don’t fence hospitals, clinics, pharmacies, places of worship, schools, shelters or courthouses. Even where it’s technically allowed, the ads read as creepy, and a screenshot of “we noticed you at the ER” travels faster than any campaign you’ll run. Avoid copy that implies you know where someone was. “Stuck in rodeo traffic? We’re open till midnight on Kirby” works. “We saw you at the rodeo” doesn’t.</p>"""),

            ("What should a geo-fenced ad say?", f"""<p>The fence is the targeting. The ad still has to give a nearby person a reason to come in, ideally one they can act on this week.</p>
<ul>
<li><b>Restaurant near an event:</b> “Rodeo night? Skip the line. Order ahead for pickup on Kirby, ready in 15 minutes.”</li>
<li><b>Med spa conquesting:</b> “New to us? Your first facial is [your price]. Book online for this week, two minutes off Market Street.” (Check Texas medical advertising rules first; our {L('/blog/med-spa-marketing-the-woodlands-houston/', 'med spa marketing guide')} covers them.)</li>
<li><b>Home services near model homes:</b> “Just bought in Woodforest? Get your gutters and irrigation set up before the first storm.”</li>
<li><b>Retail around an office park:</b> “Lunch break on Research Forest? Grab coffee two minutes away. Show this ad for a free size upgrade.”</li>
</ul>
<p>Creative from local creators usually beats polished brand creative on these placements, because the ads run in social feeds and apps where people scroll past anything that looks like an ad. In our {L('/case-studies/skinlab-by-dr-roth/', 'SkinLab by Dr. Roth work')}, creator videos ran as Reels and TikTok ads geo-fenced within 10 miles of Market Street and Kirby Drive. For more on that side, see our {L('/blog/tiktok-ads-local-business-houston/', 'TikTok ads guide for Houston businesses')}.</p>"""),

            ("How do you measure whether geo-fencing brought in customers?", f"""<p>Carefully, because the easiest numbers to get are the least trustworthy.</p>
<!--fig:measure-->
<p>Vendor visit reports work by checking whether phones that saw your ad later showed up inside your location fence. The trouble is that many of those people would have come anyway, especially if the fence is around your own neighborhood. Ask the vendor to hold out a control group that matches the exposed group but sees no ads, and judge the campaign on the difference in visit rates. If they can’t run a holdout, discount their visit numbers heavily.</p>
<p>Google’s own store visit reporting is more conservative but harder to get. Per {SRC['sv']}, it’s modeled from signed-in users with location history on, requires enough clicks, impressions and foot traffic to pass privacy thresholds, and needs your locations verified in Business Profile. Many single-location Houston businesses won’t qualify. The more locations you have, the more likely you are to.</p>
<p>So build your own proof:</p>
<ul>
<li>A promo code or “show this ad” offer only used in geo-fenced creative.</li>
<li>A dedicated call tracking number on the landing page (see our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')}).</li>
<li>Point-of-sale or booking data compared against the same weeks last year, adjusted for weather. A Houston summer heat wave or a tropical storm week will swamp any ad effect.</li>
<li>For events, compare sales on event days you fenced against similar days you didn’t.</li>
</ul>"""),

            ("A first-month geo-fencing test for a local business", f"""<p>If you’ve never run location-based ads, don’t start with a vendor contract. Start with a test you can read.</p>
<ol>
<li><b>Week 1:</b> pick one goal (event sales, walk-ins at a new location, or conquesting) and one offer that only appears in these ads. Set up a promo code and a tracking number.</li>
<li><b>Week 2:</b> launch a Meta radius campaign of one to three miles around the place that matters, with creative that names the area. On Google, check that location options are set to presence.</li>
<li><b>Weeks 2-4:</b> if the goal is an event or a competitor, get quotes from two programmatic vendors, with the answers to the checklist above, and run a short flight with a holdout.</li>
<li><b>End of month:</b> count redemptions and tracked calls, compare against the same weeks last year, and decide whether the fence earned a second month.</li>
</ol>
<p>A test like this costs a few hundred dollars on Meta and tells you more than a 40-page vendor deck.</p>"""),

            ("Mistakes we see with geo-fencing in Houston", f"""<p>Most of these come from buying the product before deciding what it’s for.</p>
<ul>
<li>Fencing your own neighborhood with a programmatic vendor when Meta radius targeting does the same thing for less.</li>
<li>Paying for a 30-day lookback on a competitor fence with no offer in the ad. People need a reason to switch.</li>
<li>Judging the campaign on vendor-reported visits with no control group.</li>
<li>Using Google’s default location setting and paying for clicks from people outside Texas.</li>
<li>Running a housing or lending ad on Meta with a 3-mile radius, getting rejected, and losing a week.</li>
<li>Fencing sensitive locations because a vendor said it was allowed.</li>
<li>Copy that tells people you know where they’ve been.</li>
</ul>
<p>If you want help deciding whether geo-fencing fits your business, and which of the three versions to use, our {L('/services/paid-social-advertising/', 'paid social team')} builds these campaigns for Houston and The Woodlands businesses. Tell us about your locations and goals and a senior strategist will build a custom plan, so <a href="/contact/">get in touch</a>. And if your customers find you through Google more than social feeds, our {L(AIO, 'look at AI Overviews and local search')} covers what’s changing there.</p>"""),
        ],
        "faq": [
            ("How much does geo-fencing advertising cost for a small business in Houston?",
             "Programmatic geo-fencing is usually priced per thousand impressions. GroundTruth lists industry ranges of $3.50 to $15 CPM for mobile and desktop and $20 to $50 for connected TV, with $10 to $15 typical for events. Many vendors add monthly minimums and management fees. Meta and Google radius targeting have no minimum, so most small businesses should test those first with a few hundred dollars."),
            ("Can I geo-fence a competitor’s location in The Woodlands?",
             "Yes, it’s a common tactic called conquesting, and programmatic vendors can draw a fence around a competitor’s building and show ads to phones seen there. It only works with a strong reason to switch, such as a first-visit offer. Avoid copy that implies you know where someone was, and don’t fence sensitive locations like clinics or places of worship."),
            ("What is the smallest radius I can target on Facebook and Google Ads?",
             "Meta allows a custom location radius from 0.63 to 50 miles around an address or dropped pin, and 10 to 50 miles around a city. Google Ads requires a radius of at least 1 kilometer and warns that very small areas may show ads only intermittently. Housing, employment and financial services ads on Meta need at least a 15-mile radius in the U.S."),
            ("Is geo-fencing legal under Texas privacy law?",
             "Geo-fencing ads are legal in Texas, but the Texas Data Privacy and Security Act treats precise geolocation within 1,750 feet as sensitive data that requires consumer consent to process. The Texas Attorney General sued Allstate and Arity in January 2025 over location data collected through apps. Ask vendors how their data is sourced and consented, and avoid fencing sensitive locations. This isn’t legal advice."),
            ("Does geo-fencing actually increase foot traffic?",
             "It can, but vendor visit reports often overstate it, because many people who saw the ad would have visited anyway. Ask for a holdout control group, use a promo code only in geo-fenced ads, and compare sales against matched weeks. Google’s store visit reporting is more conservative but needs enough traffic to pass privacy thresholds, so many single-location businesses won’t qualify."),
        ],
        "figures": {
            "how": {
                "type": "steps",
                "title": "How a programmatic geo-fence works",
                "steps": [["Location data", "Apps on a phone share location with data partners, with whatever consent the app collected."], ["The fence", "The vendor draws a polygon around a venue, store or lot."], ["Matching", "Devices seen inside the fence during your dates join an audience."], ["Serving", "Those devices get your ads in apps and on websites, often for days or weeks after."], ["Attribution", "The vendor checks whether exposed devices later appear at your location."]],
                "alt": "Steps showing how programmatic geo-fencing ads work for businesses in Houston and The Woodlands",
                "caption": "Every step depends on the quality of the location data in step one.",
            },
            "cpm": {
                "type": "bars",
                "title": "Typical geo-fencing CPM ranges",
                "sub": "Cost per thousand impressions, industry ranges and vendor recommendations",
                "items": [["Mobile and desktop, industry range", 15, "$3.50-15"], ["Event or short-flight campaigns", 15, "$10-15"], ["Video", 12, "$7-12"], ["Connected TV, industry range", 50, "$20-50"]],
                "highlight": [0, 1],
                "note": "Bars show the top of each range. National pricing, not Houston-specific.",
                "alt": "Bar chart of geo-fencing advertising CPM ranges for Houston and The Woodlands businesses",
                "caption": f"Source: {SRC['gt2']}. Fees and minimums are on top of media cost.",
            },
            "math": {
                "type": "stats",
                "title": "What one month of geo-fencing buys",
                "stats": [["$1,500", "monthly media budget"], ["$10", "CPM, mid-range for events"], ["150K", "impressions"], ["18.7K", "people reached at 8 views each"]],
                "note": "Illustrative example. Real reach depends on fence size, app coverage and frequency caps.",
                "alt": "Example budget math for a geo-fencing ad campaign in Houston or The Woodlands",
                "caption": "Simple arithmetic, but it tells you quickly whether a fence is too small for the budget or the other way around.",
            },
            "map": {
                "type": "map",
                "title": "Where Houston-area fences tend to earn their keep",
                "sub": "Event venues, office parks and growing communities with a clear reason to target",
                "highlight": ["The Woodlands", "Houston", "Kingwood", "Conroe", "Magnolia", "Katy", "Sugar Land", "Spring"],
                "note": "Illustrative example",
                "alt": "Map of Houston and The Woodlands areas where geo-fencing ads can work, including Kingwood, Conroe, Katy and Sugar Land",
                "caption": "Pick a fence for the crowd it holds and the week it holds them.",
            },
            "fences": {
                "type": "compare",
                "title": "Fences worth testing vs. fences to skip",
                "left": {"title": "Skip these", "items": ["Whole cities or ZIP codes", "Residential neighborhoods (use radius)", "Hospitals, clinics and pharmacies", "Places of worship, schools, shelters", "Your own store, with a paid vendor"]},
                "right": {"title": "Worth testing", "items": ["Event venues during the event", "Convention center trade shows", "Competitor locations, with an offer", "Complementary businesses nearby", "A new location before opening"]},
                "alt": "Comparison of good and bad geo-fencing targets for businesses in Houston and The Woodlands",
                "caption": "A good fence has a relevant crowd and a reason for them to come to you.",
            },
            "vendor": {
                "type": "checklist",
                "title": "Questions to ask a geo-fencing vendor",
                "items": ["Where does your location data come from?", "How do those apps get consent for ad use?", "Which sensitive locations do you exclude by default?", "What’s the monthly minimum and the fee on top of media?", "How small can a fence be before reach falls apart?", "How long is the lookback window, and can I change it?", "Will you run a holdout control group for visits?", "Can I see placements, or at least the app list?"],
                "alt": "Checklist of questions to ask a geo-fencing ad vendor for a Houston or The Woodlands business",
                "caption": "A vendor that can’t answer the first two clearly is a vendor to skip.",
            },
            "measure": {
                "type": "funnel",
                "title": "From impressions to proof",
                "stages": [["Impressions served", "Vendor report"], ["People reached", "Vendor report"], ["Visits, modeled or matched", "Verify with a holdout"], ["Promo codes and tracked calls", "Your data"], ["Sales against matched weeks", "Your data"]],
                "alt": "Funnel showing how to measure geo-fencing ads from impressions to sales for a Houston or The Woodlands business",
                "caption": "The bottom two rows are the ones to trust. The top three are where inflated numbers live.",
            },
        },
    },
]
