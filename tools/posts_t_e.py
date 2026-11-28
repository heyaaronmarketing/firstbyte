"""Refresh batch (module t_e): three existing thin posts rewritten in place, same slugs.

The three posts are related, so each targets a different search intent:
1. facebook-instagram-ads-local-businesses: "do Facebook and Instagram ads work for local businesses" (verdict +
   setup guide: costs, Ads Manager setup, targeting, creative, tracking, 90 days).
2. facebook-vs-instagram-vs-tiktok-local-business: "Facebook vs Instagram vs TikTok for a local business"
   (decision guide: audiences, platform fit by industry, content capacity, budget split).
3. retargeting-explained: "what is retargeting / how does retargeting work / is it worth it" (explainer +
   setup: windows, platforms, frequency, exclusions, rules that limit it).

Research:
- Pew Research Center, Americans' Social Media Use 2025 (Nov 20, 2025): Facebook 71%, Instagram 50%, TikTok 37%,
  YouTube 84% of US adults (survey Feb 5 to June 18, 2025, 5,022 adults); Facebook use highest among 30-49 (80%);
  about 80% of 18-29 use Instagram vs 19% of 65+; about half of adults visit Facebook daily; 24% use TikTok daily,
  roughly half of 18-29 vs 5% of 65+.
- Android Headlines (Sept 2025): Instagram reached 3 billion monthly active users.
- TechCrunch (Jan 21, 2026): Threads ads rolled out to all users worldwide.
- Axios (Jan 23, 2026): TikTok USDS Joint Venture LLC deal closed; Oracle, Silver Lake and MGX hold 45%, ByteDance
  just under 20%.
- TikTok Ads Manager help, About budgets: daily minimum more than $50 per campaign and more than $20 per ad group.
- TikTok help: Instant Forms for lead generation.
- PPC Land on WordStream/LocaliQ 2026 Facebook ads benchmarks (Sept 14, 2026): lead campaigns CTR 2.70%, CPC $1.80,
  CVR 8.54%, CPL $27.39; traffic CTR 1.93%, CPC $0.60; Home & Home Improvement CPL $42.95; Dentists CPL $61.56;
  Beauty CPL $50.91; Real Estate CPL $13.74.
- Meta for Developers, Removal of detailed targeting exclusions (Jan 21, 2025; deadline April 21, 2025).
- Search Engine Land: Advantage+ leads campaigns and streamlined Advantage+ setup for sales, app and leads.
- Jon Loomer, Special Ad Categories guide: housing, employment, financial products; 15-mile radius, no ZIP
  targeting, age 18-65+, all genders, no lookalikes.
- Search Engine Land: Meta health and wellness data restrictions (mid- and lower-funnel standard events blocked
  for optimization; custom parameters and URL parts restricted).
- Meta for Developers, Website Custom Audiences: retention between 1 and 180 days.
- Jon Loomer: purchase-event custom audiences retention to 730 days from May 18, 2026.
- Google Ads help, How your data segments work: max membership 540 days (Search, Display), default 30 days,
  100 active users in the last 30 days to serve.
- Google Ads personalized advertising policy: health and other sensitive categories can't use your data segments
  (remarketing), Customer Match or lookalikes.
- Google Privacy Sandbox blog (Oct 17, 2025): Chrome keeps user choice on third-party cookies; Privacy Sandbox
  technologies retired.
- Texas Attorney General, Texas Data Privacy and Security Act (effective July 1, 2024): opt-out of targeted
  advertising; SBA-defined small businesses generally exempt but need consent to sell sensitive data.
- Apple developer page on App Tracking Transparency.
- WordStream 2026 Google Ads benchmarks (median search conversion rate 8.18%).
Competitor/PAA phrasing read for "do facebook ads work for small business", "facebook ads for local business",
"facebook vs instagram vs tiktok for business", "which social media is best for local business", "what is
retargeting", "how does retargeting work", "is retargeting worth it".
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    "pew": A("https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/", "Pew Research Center’s 2025 social media survey"),
    "ig3b": A("https://www.androidheadlines.com/2025/09/instagram-hits-3-billion-monthly-active-users-milestone.html", "3 billion monthly users"),
    "threads": A("https://techcrunch.com/2026/01/21/threads-rolls-out-ads-to-all-users-worldwide", "rolled ads out to all Threads users"),
    "ttdeal": A("https://www.axios.com/2026/01/23/tiktok-deal-trump-app-ban", "closed in January 2026"),
    "ttbudget": A("https://ads.tiktok.com/help/article/budget?lang=en", "TikTok’s budget rules"),
    "ttform": A("https://ads.tiktok.com/resources/help/article/build-instant-form", "TikTok’s instant forms"),
    "fbbench": A("https://ppc.land/facebook-lead-costs-hold-at-27-39-as-traffic-clicks-drop-to-0-60/", "WordStream and LocaliQ’s 2026 Facebook ads benchmarks"),
    "dte": A("https://developers.facebook.com/blog/post/2025/01/21/removal-of-detailed-targeting-exclusions/", "removed detailed targeting exclusions"),
    "advplus": A("https://searchengineland.com/meta-advantage-campaign-setup-leads-campaigns-451713", "Advantage+ setup"),
    "sac": A("https://www.jonloomer.com/special-ad-categories-meta-ads/", "special ad category rules"),
    "health": A("https://searchengineland.com/meta-ads-restrictions-health-wellness-campaigns-453094", "health and wellness data restrictions"),
    "wca": A("https://developers.facebook.com/docs/marketing-api/audiences/guides/website-custom-audiences", "Meta’s website custom audience documentation"),
    "p730": A("https://www.jonloomer.com/chatgpt-ads-self-serve/", "730 days for purchase audiences"),
    "gseg": A("https://support.google.com/google-ads/answer/2472738?hl=en", "Google’s help page on your data segments"),
    "gpers": A("https://support.google.com/adspolicy/answer/143465?hl=en", "Google’s personalized advertising policy"),
    "cookies": A("https://privacysandbox.google.com/blog/update-on-plans-for-privacy-sandbox-technologies", "Google said in October 2025"),
    "tdpsa": A("https://www.texasattorneygeneral.gov/consumer-protection/file-consumer-complaint/enforcing-privacy-and-data-security-laws-protect-texans/texas-data-privacy-and-security-act", "the Texas Data Privacy and Security Act"),
    "att": A("https://developer.apple.com/app-store/user-privacy-and-data-use/", "App Tracking Transparency"),
    "gads": A("https://www.wordstream.com/blog/2026-google-ads-benchmarks", "WordStream’s 2026 Google Ads benchmarks"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

P1 = "/blog/facebook-instagram-ads-local-businesses/"
P2 = "/blog/facebook-vs-instagram-vs-tiktok-local-business/"
P3 = "/blog/retargeting-explained/"

POSTS = [
    # ------------------------------------------------------------------ post 1: do FB/IG ads work
    {
        "slug": "facebook-instagram-ads-local-businesses",
        "date": "2025-08-07",
        "modified": "2026-11-28",
        "title": "Do Facebook and Instagram Ads Work for Local Businesses? A Houston and The Woodlands Guide",
        "seo_title": "Do Facebook & Instagram Ads Work for Local Businesses?",
        "desc": "When Facebook and Instagram ads pay off for Houston and The Woodlands businesses: real costs, Ads Manager setup, local targeting, creative and tracking.",
        "category": "Paid social",
        "icons": ["Meta", "Facebook", "Instagram"],
        "art": "b3",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for a guide to Facebook and Instagram ads for local businesses in Houston and The Woodlands",
        "related": ["facebook-lead-ads-bad-leads-fix-quality", "geo-fencing-ads-target-customers-nearby", "meta-ad-account-disabled-restricted-fix"],
        "sections": [
            (None, f"""<p>Verdict first: yes, they work, for most local businesses, as long as you hire them for the right job. The owners who tell us “Facebook doesn’t work” almost always ran one boosted post for a week, judged it against Google search leads, and turned it off. That test was rigged from the start.</p>
<p><b>Short answer:</b> Facebook and Instagram ads work for local businesses when they’re used to create demand, not just catch it. Expect cheaper clicks and leads than Google but lower intent per lead. They pay off with a tight service area, scroll-stopping local creative, a real offer, fast follow-up and tracking that counts booked jobs instead of likes.</p>
<p>This guide is the long version: which Houston businesses do well on Meta, what it costs in 2026, how to build the campaign in Ads Manager, how to target The Woodlands or Katy without wasting money in Galveston, what creative works in a local feed, and what to measure. If you haven’t picked a platform yet, start with our {L(P2, 'Facebook vs. Instagram vs. TikTok comparison')} and come back.</p>"""),

            ("Do Facebook and Instagram ads work for local businesses in Houston?", f"""<p>For most, yes. The clearer test is what job you need done. Search ads catch people already looking (“water heater repair Spring TX”). Meta ads interrupt people who weren’t looking and give them a reason to act now. Businesses with something visual, an offer worth stopping for, or a purchase people put off until reminded tend to do well. Businesses whose customers only think about them in an emergency do worse.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Business type</th><th>Fit on Meta</th><th>The job ads should do</th></tr></thead>
<tbody>
<tr><td>Restaurants, cafés, breweries</td><td>Strong</td><td>Fill slow nights, promote events, push direct ordering</td></tr>
<tr><td>Med spas, salons, fitness, Pilates</td><td>Strong</td><td>Intro offers, before-and-after (within policy), class launches</td></tr>
<tr><td>Remodelers, pool builders, outdoor living</td><td>Strong</td><td>Project photos, financing offers, seasonal pushes before spring</td></tr>
<tr><td>HVAC, plumbing, roofing</td><td>Mixed</td><td>Tune-up and maintenance offers, storm prep, retargeting. Search still catches the emergencies.</td></tr>
<tr><td>Dentists, chiropractors, clinics</td><td>Mixed</td><td>New-patient offers and awareness, with health data limits on tracking</td></tr>
<tr><td>Lawyers, CPAs, B2B services</td><td>Weaker</td><td>Mostly retargeting and authority content, not cold lead forms</td></tr>
<tr><td>Real estate, mortgage, hiring</td><td>Works, with rules</td><td>Special ad category limits on targeting apply</td></tr>
</tbody></table></div>
<!--fig:jobs-->
<p>The reach is there for nearly everyone. {SRC['pew']} found 71% of US adults use Facebook and 50% use Instagram, and in suburbs like The Woodlands, Kingwood and Sugar Land, the homeowners most local businesses want sit right in the age groups where Facebook use is highest.</p>
<p>A home service company is a good example of “mixed.” Nobody scrolls Instagram hoping for a slab leak. But plenty of Woodlands homeowners will book a $79 AC tune-up in April if an ad from a company they recognize shows up twice that week, and those tune-ups turn into replacement quotes in August.</p>"""),

            ("What social ads are good at, and what they’re bad at", f"""<p>The single biggest reason local Meta campaigns fail is a mismatch between the platform and the expectation. Meta is a demand-creation tool with a decent lead capture bolted on. Judge it like a search engine and it will look expensive. Judge it on new customers per dollar over a quarter and it often looks great.</p>
<p>Two other realities. Meta’s targeting is now mostly automated. Advantage+ audience is the default, and Meta {SRC['dte']} in 2025, so the old trick of carving audiences by interests matters much less than it used to. And Meta has pushed its {SRC['advplus']} so that sales, leads and app campaigns apply its automation by default. In practice the levers you still control are location, budget, the offer, the creative and what you tell Meta counts as a conversion.</p>
<p>That last one is the quiet killer. If you optimize for “leads” and every form fill counts, Meta will happily find you the people most likely to fill out forms, including the ones who never answer the phone. Our post on {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'fixing bad Facebook lead quality')} covers the settings that change that.</p>"""),

            ("How much do Facebook ads cost for a local business in Houston?", f"""<p>Start with the national numbers, then adjust. {SRC['fbbench']} put the median lead campaign at a 2.70% click-through rate, $1.80 per click, an 8.54% conversion rate and $27.39 per lead. Traffic campaigns ran $0.60 per click. Industry spread is wide: real estate lead costs were around $13.74, home and home improvement $42.95, beauty and personal care $50.91, and dentists $61.56.</p>
<!--fig:cpl-->
<p>Houston usually sits close to national averages on Meta, since you’re bidding against everyone trying to reach the same people, not just local competitors. Costs rise in November and December when national retailers flood the auction, and they bump during big local moments like rodeo season.</p>
<p>For budgets, here’s what we’ve seen work in accounts we’ve run. These are our ranges, not survey data.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Monthly ad spend</th><th>What it realistically supports</th></tr></thead>
<tbody>
<tr><td>Under $500</td><td>Retargeting plus one always-on offer in a tight radius. Too thin to test much.</td></tr>
<tr><td>$500 to $1,500</td><td>One prospecting campaign, one retargeting ad set, two or three creatives at a time.</td></tr>
<tr><td>$1,500 to $4,000</td><td>Separate campaigns by offer or service line, steady creative testing, enough data for Meta to learn.</td></tr>
<tr><td>$4,000+</td><td>Multiple locations or service areas, video production, Spanish-language ads, seasonal pushes.</td></tr>
</tbody></table></div>
<!--fig:budget-->
<p>Spend under $20 a day spread across three ad sets and none of them will get enough results for Meta’s optimization to settle. Fewer ad sets with more money each beats lots of tiny ones. Our {L('/blog/set-a-marketing-budget-small-business/', 'guide to setting a marketing budget')} covers how to size the total.</p>"""),

            ("Boost button or Ads Manager?", f"""<p>The Boost button on your Facebook Page or Instagram post is a simplified ad. It’s fine for pushing a popular post about a Saturday event to people nearby. It’s the wrong tool for leads or sales, because you get fewer controls over the objective, placements and conversion tracking.</p>
<p>Use Ads Manager for anything you’ll judge by calls, bookings or purchases. If you only remember one rule from this post, make it that one.</p>"""),

            ("How to set up a local campaign in Meta Ads Manager", f"""<p>Here’s the setup we use as a starting point for a single-location business in Greater Houston. Menu names drift as Meta updates the interface, but the structure has been stable.</p>
<!--fig:setup-->
<p><b>Before you start:</b> install the Meta pixel and, ideally, the Conversions API through your website platform or tag manager, then confirm in Events Manager that leads or purchases are firing. Check your Business Manager has two admins, your own email included. Account lockouts are common, and our {L('/blog/meta-ad-account-disabled-restricted-fix/', 'disabled ad account guide')} explains how to avoid them.</p>
<p><b>Campaign:</b> click <i>+ Create</i> and pick the objective that matches what you’re paying for. Leads for quote requests, Sales for online bookings or orders, Traffic only if you’re feeding a retargeting pool, Awareness for a grand opening.</p>
<p><b>Ad set:</b> choose the conversion location (website, instant form, Messenger, calls). Set the location, keep Advantage+ audience on with an age suggestion if your buyers skew one way, and leave Advantage+ placements on unless a placement is clearly wasting money in the breakdown report. Those placements now include Threads, since Meta {SRC['threads']} in January 2026.</p>
<p><b>Ads:</b> load three or four creatives that are actually different from each other: a photo, a short video, a carousel of jobs. Write the primary text so the first line works alone.</p>"""),

            ("How to target The Woodlands, Houston and nearby towns", f"""<p>Location is the lever you still fully control, so use it carefully. Drop a pin on your address and set a radius, or list the towns you really serve. Under location options, Meta generally targets people living in or recently in the area. Watch the estimated audience size: a 5-mile radius around Market Street is a very different pool from the whole of Montgomery County.</p>
<!--fig:area-->
<p>Three Houston habits help. Draw the radius around drive time, not miles. A Katy business may get customers from Fulshear and Cypress, but rarely from Pearland, even though the miles are similar. Split the city when it matters: if your crews are in Conroe and The Woodlands, a Sugar Land audience will cost the same and convert worse. And exclude the places you don’t want; you can still remove locations even though most detailed targeting exclusions are gone.</p>
<p>Special rules apply to real estate, mortgages and other financial products, and job ads. Meta’s {SRC['sac']} require at least a 15-mile radius, don’t allow ZIP code targeting, and lock age and gender. That catches more businesses than people expect. An HVAC company recruiting technicians has to run the hiring ad under the employment category, even if its customer ads don’t.</p>"""),

            ("What do good local Facebook and Instagram ads look like?", f"""<p>Creative does more work on Meta than targeting does. People scroll fast, and the ads that win in a local feed tend to look like they were made by a person in your town, not a stock photo library.</p>
<!--fig:creative-->
<p>Sample copy for a pool service company, written the way we’d test it:</p>
<blockquote><p>“Green pool after that last storm? We clean, shock and balance pools across The Woodlands and Spring, usually within 48 hours. Text a photo and we’ll quote it from the truck.”</p></blockquote>
<p>Short, local, specific about speed and the next step. Compare that with “Your trusted pool experts for all your pool needs,” which could be from any company in America.</p>
<p>Refresh creative every few weeks. In a local audience of 150,000 people, the same ad reaches the same faces quickly, and when frequency climbs past four or five in a week, results usually sag. User-made video from customers often outperforms polished spots; our {L('/blog/ugc-vs-influencers-creator-content/', 'UGC vs. influencers post')} covers how to get it. For Spanish-speaking customers in Houston, run separate Spanish ads rather than auto-translated ones. Our {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Hispanic marketing guide')} goes deeper.</p>"""),

            ("Instant forms or your website?", f"""<p>Instant forms (lead forms that open inside Facebook or Instagram) produce cheap leads because they’re effortless. That’s also the problem. Prefilled names and phone numbers mean some people submit without really meaning it.</p>
<p>Our default for service businesses: start with the higher-intent form type, add one qualifying question (service needed, ZIP code, timeline), and call within five minutes. If quality still disappoints, send traffic to a fast landing page instead. You’ll pay more per lead and close more of them. Response time matters as much as form design, which is why we wrote a full post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')}.</p>"""),

            ("What to track so you know if it’s working", f"""<p>Meta’s dashboard will report results. Your job is to connect them to money. Log every lead with its source in a CRM or even a spreadsheet, mark which ones booked, and add up revenue. Track calls with a dedicated number on the ad and landing page; our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} shows how.</p>
<!--fig:math-->
<p>That illustrative example looks bad at the cost-per-lead line and fine at the cost-per-customer line. That’s typical for social. A lead from Instagram may cost a third of a Google lead and close at half the rate, which can still win. Our post on {L('/blog/understanding-cost-per-lead/', 'understanding cost per lead')} walks through the math.</p>
<p>Also remember the customers you don’t see. Plenty of people see your ad, don’t click, and Google you three days later. Watch branded search volume and direct calls while Meta is running, and keep a {L(P3, 'retargeting')} audience so the people who did click get a second look.</p>"""),

            ("Your first 90 days", f"""<div class="bp-tbl"><table>
<thead><tr><th>Window</th><th>What to do</th><th>What to judge</th></tr></thead>
<tbody>
<tr><td>Days 1 to 30</td><td>Pixel and Conversions API working, one offer, three or four creatives, one retargeting ad set</td><td>Is tracking accurate? Which creative gets the cheapest real leads?</td></tr>
<tr><td>Days 31 to 60</td><td>Cut losing creative, add two new ones, tighten the form or landing page, fix follow-up gaps</td><td>Cost per booked appointment, not cost per lead</td></tr>
<tr><td>Days 61 to 90</td><td>Scale the winning offer 20% at a time, test a second offer or service line, add seasonal timing</td><td>Cost per customer and revenue against spend</td></tr>
</tbody></table></div>
<p>Healthcare businesses get one extra wrinkle. Meta has rolled out {SRC['health']} that can block optimization for lower-funnel events and strip URL details from pixel data. If you run a dental office, med spa or clinic, expect to optimize for upper-funnel events or instant forms, and read our {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing post')} before installing a pixel on patient pages.</p>
<p>Mistakes we see most often in Houston accounts: boosting posts and calling it advertising, a 50-mile radius from downtown for a business that serves three ZIP codes, the same ad running for six months, optimizing for link clicks, and leads sitting in a Facebook inbox nobody checks. Each of those is fixable in an afternoon.</p>
<p>Our {L('/services/paid-social-advertising/', 'paid social team')} in The Woodlands builds and runs Meta campaigns for businesses across Greater Houston. If you’d like a senior strategist to look at your goals and lay out a custom plan, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much should a small business in The Woodlands spend on Facebook ads per month?",
             "In our experience, $500 to $1,500 a month in ad spend is a realistic starting point for a single-location business in The Woodlands or Houston. That supports one prospecting campaign, a retargeting ad set and a few creatives. Below about $500, you can run retargeting and one offer, but there isn't enough data for much testing. Multi-location businesses and anyone producing video usually spend $1,500 to $4,000 or more."),
            ("Are Instagram ads better than Facebook ads for a local business?",
             "They run from the same Meta Ads Manager account, so you rarely need to choose. With Advantage+ placements on, Meta shows ads wherever results are cheapest, across Facebook, Instagram, Messenger and more. Instagram tends to deliver younger audiences and suits visual businesses like restaurants, salons and remodelers. Check the placement breakdown after a few weeks and only cut a placement if it clearly underperforms on real leads."),
            ("Why are my Facebook ads getting clicks but no calls?",
             "Usually one of four things: the campaign is optimizing for link clicks instead of leads or purchases, the landing page is slow or confusing on a phone, the offer isn't strong enough to act on now, or calls aren't being tracked so they look like zero. Switch the objective to Leads or Sales, test the page on a phone, add a clear phone button and use a tracked number."),
            ("Can I target just one neighborhood in Houston with Facebook ads?",
             "Mostly yes. You can drop a pin on an address and set a small radius, or choose specific cities and ZIP codes, and Meta will show ads to people who live there or were recently there. The audience may get too small to optimize well, so many businesses widen to a few miles. Housing, financial and job ads are the exception: they require at least a 15-mile radius and no ZIP targeting."),
            ("How long does it take for Facebook ads to start working for a local business?",
             "Expect the first two weeks to be noisy while Meta's system learns who responds. Most local campaigns we run settle into a predictable cost per lead within 30 to 45 days, if the budget is concentrated in a few ad sets and tracking is accurate. Judge the campaign on booked customers after about 60 to 90 days, not on the first week's results."),
        ],
        "figures": {
            "jobs": {
                "type": "compare",
                "title": "Search ads vs. social ads: different jobs",
                "left": {"title": "Google search ads", "items": ["Catch people already looking", "High intent, higher cost per click", "Best for emergencies and urgent needs", "Text-first, keyword driven", "Results stop when you stop paying"]},
                "right": {"title": "Facebook and Instagram ads", "items": ["Reach people before they search", "Cheaper clicks, lower intent per lead", "Best for offers, visuals and reminders", "Creative-first, location driven", "Builds recognition that lifts other channels"]},
                "alt": "Comparison of Google search ads and Facebook and Instagram ads for local businesses in Houston and The Woodlands",
                "caption": "Most local businesses in Houston do best running both, each judged on its own job.",
            },
            "cpl": {
                "type": "bars",
                "title": "Facebook lead ad cost per lead by industry",
                "sub": "Median cost per lead in 2026 benchmark data",
                "items": [["Real estate", 13.74, "$13.74"], ["All industries", 27.39, "$27.39"], ["Home and home improvement", 42.95, "$42.95"], ["Beauty and personal care", 50.91, "$50.91"], ["Dentists and dental services", 61.56, "$61.56"]],
                "highlight": [1],
                "note": "Source: WordStream and LocaliQ 2026 Facebook ads benchmarks via PPC Land. Houston costs vary by season and offer.",
                "alt": "Bar chart of Facebook ads cost per lead by industry for local businesses comparing to Houston and The Woodlands budgets",
                "caption": f"Benchmarks from {SRC['fbbench']}. Treat them as a sanity check, not a target.",
            },
            "budget": {
                "type": "stats",
                "title": "What $1,500 a month can look like on Meta",
                "stats": [["$50", "a day in ad spend, roughly"], ["2 to 3", "ad sets at most, so each gets data"], ["4", "creatives live, refreshed monthly"], ["~55", "leads a month at $27 per lead"]],
                "note": "Illustrative example. Your cost per lead depends on industry, offer and creative.",
                "alt": "Stats showing an illustrative $1,500 monthly Facebook and Instagram ad budget for a business in The Woodlands, Houston",
                "caption": "Concentrating budget in fewer ad sets helps Meta’s optimization settle faster.",
            },
            "setup": {
                "type": "steps",
                "title": "A local campaign in Meta Ads Manager",
                "sub": "The structure we start with for one location",
                "steps": [["Tracking first", "Pixel and Conversions API live; test a lead in Events Manager."], ["Objective", "Leads for quotes, Sales for bookings or orders. Not Traffic for leads."], ["Location", "Pin and radius around your real service area, out-of-area places excluded."], ["Audience and placements", "Advantage+ audience and placements on; add an age suggestion if needed."], ["Creative", "Three or four genuinely different ads: photo, short video, carousel."], ["Follow-up", "Leads to your CRM or phone instantly; call within five minutes."]],
                "alt": "Six steps to set up a Facebook and Instagram ad campaign in Meta Ads Manager for a business in Houston or The Woodlands",
                "caption": "Get step one wrong and every later decision is made on bad data.",
            },
            "area": {
                "type": "map",
                "title": "A service area drawn by drive time",
                "sub": "Example targeting for a home service company based in The Woodlands",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Shenandoah", "Tomball", "Magnolia"],
                "note": "Illustrative example. Exclude areas your crews don’t serve, even if they’re close in miles.",
                "alt": "Map of a Facebook ad targeting area around The Woodlands, Spring, Conroe, Tomball and Magnolia in Greater Houston",
                "caption": "A tight, honest service area costs the same per impression and converts far better.",
            },
            "creative": {
                "type": "checklist",
                "title": "What wins in a local Facebook or Instagram feed",
                "sub": "Check each ad before it goes live",
                "items": ["Real photos or video of your team, work or space", "Local cue in the first line or first frame", "One clear offer or reason to act now", "Price or price range where you can", "Vertical video for Reels and Stories", "Captions on video, since most watch muted", "A specific next step: call, text, book", "New creative every three to five weeks"],
                "alt": "Checklist for Facebook and Instagram ad creative for local businesses in The Woodlands and Houston",
                "caption": "Creative usually moves results more than targeting changes do.",
            },
            "math": {
                "type": "funnel",
                "title": "From ad spend to customers",
                "stages": [["$1,500 ad spend", "1 month"], ["55 leads at $27", "55"], ["60% reached by phone", "33"], ["40% book an estimate", "13"], ["Half become customers", "~$230 each"]],
                "note": "Illustrative example. Plug in your own close rates and job value.",
                "alt": "Funnel showing how Facebook ad leads turn into customers for a local business in Houston and The Woodlands",
                "caption": "Judge Meta on cost per customer. Cost per lead alone hides follow-up problems.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: FB vs IG vs TikTok
    {
        "slug": "facebook-vs-instagram-vs-tiktok-local-business",
        "date": "2026-10-01",
        "modified": "2026-11-28",
        "title": "Facebook vs. Instagram vs. TikTok for Local Businesses in Houston and The Woodlands",
        "seo_title": "Facebook vs. Instagram vs. TikTok for Local Businesses",
        "desc": "Which social platform should a Houston or The Woodlands business use? Facebook, Instagram and TikTok compared by audience, industry, content and budget.",
        "category": "Paid social",
        "icons": ["Facebook", "Instagram", "TikTok"],
        "art": "b5",
        "hero": "play",
        "hero_alt": "Illustration of a video play button for a comparison of Facebook, Instagram and TikTok for local businesses in Houston",
        "related": ["tiktok-ads-local-business-houston", "social-media-management-cost-houston", "ugc-vs-influencers-creator-content"],
        "sections": [
            (None, f"""<p>71, 50, 37. Those are the shares of American adults who use Facebook, Instagram and TikTok, according to {SRC['pew']}. If you stopped reading there, you’d pick Facebook and be right more often than you’d guess. But usage isn’t the same as fit, and the platform your customers use isn’t always the one where your business can show up well.</p>
<p><b>Short answer:</b> for most local businesses in Houston and The Woodlands, Facebook and Instagram together are the foundation, because they share one ad account and reach the widest local audience. Add TikTok if you sell something visual or experiential, your customers skew under 40, and someone on your team can make short videos every week.</p>
<p>This is a decision guide, not a how-to. When you’ve picked, our {L(P1, 'Facebook and Instagram ads setup guide')} and {L('/blog/tiktok-ads-local-business-houston/', 'TikTok ads guide for Houston businesses')} cover the campaign build.</p>"""),

            ("Which social media platform is best for a local business?", f"""<p>The one where three things overlap: your customers spend time there, your content looks natural there, and you can keep posting there. Here’s how the three compare on what matters to a local owner.</p>
<div class="bp-tbl"><table>
<thead><tr><th></th><th>Facebook</th><th>Instagram</th><th>TikTok</th></tr></thead>
<tbody>
<tr><td>US adults using it (Pew, 2025)</td><td>71%</td><td>50%</td><td>37%</td></tr>
<tr><td>Strongest age group</td><td>30 to 49 (80% use it)</td><td>18 to 29 (about 80%)</td><td>18 to 29 (about half use it daily)</td></tr>
<tr><td>Best content</td><td>Offers, events, updates, reviews, community posts</td><td>Photos, Reels, Stories, behind the scenes</td><td>Short, native-feeling video</td></tr>
<tr><td>Organic reach for a new account</td><td>Low</td><td>Medium, mostly through Reels</td><td>Highest, since the feed is interest-based</td></tr>
<tr><td>Local targeting in ads</td><td>Excellent</td><td>Excellent (same system)</td><td>Good, broader by design</td></tr>
<tr><td>Lead ads</td><td>Mature instant forms</td><td>Same instant forms</td><td>Instant forms available</td></tr>
<tr><td>Minimum to run ads</td><td>Low daily minimums</td><td>Same as Facebook</td><td>Over $50 a day per campaign, $20 per ad group</td></tr>
<tr><td>Effort to do well</td><td>Low to medium</td><td>Medium</td><td>High: steady video</td></tr>
</tbody></table></div>
<!--fig:usage-->
<p>One thing the table hides: Facebook and Instagram aren’t really separate choices on the paid side. One Meta campaign can run on both, with the system shifting budget toward whichever placement gets cheaper results. The real decision for most owners is “Meta, or Meta plus TikTok.”</p>"""),

            ("Facebook: who’s still there, and why it matters in The Woodlands", f"""<p>Facebook’s reputation as the platform for parents and grandparents undersells it. Pew found 80% of adults 30 to 49 use it and that about half of all US adults visit daily. For many Houston-area businesses, that 30-to-64 band is the buyer: homeowners, parents choosing a daycare or orthodontist, people booking a remodel.</p>
<p>The local life on Facebook happens in places a business page doesn’t control: neighborhood groups for Creekside Park or Kingwood, school parent groups, Marketplace, and event listings. A business can’t advertise inside a group, but owners who answer questions helpfully as themselves get recommended there for years. That word of mouth is hard to buy anywhere else.</p>
<p>Weak spot: organic reach for business pages is low. Posting three times a week to your page is good for credibility when someone checks you out. It won’t reach new people by itself. Plan on ads to do that.</p>
<!--fig:daily-->"""),

            ("Instagram: the storefront people check before they visit", f"""<p>Instagram hit {SRC['ig3b']} worldwide in 2025, and for a local business its main job is quieter than that number suggests. It’s where people go to look you over. Before booking a facial on Research Forest or trying a new taco spot in Spring, a lot of customers scroll your grid and recent Reels. A stale feed reads like a closed business.</p>
<p>Reels are where Instagram still gives new accounts some reach beyond followers. Collaborations with local creators work well here, especially for restaurants, boutiques and studios. Meta also {SRC['threads']} in January 2026, and those placements run from the same ad account, so they cost you nothing extra to test.</p>
<p>Day to day, the two Meta apps are easy to run together. Meta Business Suite puts Facebook and Instagram messages and comments in one inbox and lets you schedule posts to both at once, which matters when the person posting is also the person answering the phone. Instagram DMs are where a lot of local customers ask about prices and availability, so someone needs to check that inbox daily, not weekly.</p>
<p>Weak spot: Instagram punishes inconsistency more than Facebook does. If you can’t produce decent photos or short clips at least weekly, a lightly maintained Instagram paired with Facebook ads is better than a neglected one.</p>"""),

            ("Is TikTok worth it for a small local business in Houston?", f"""<p>For some businesses, very much. TikTok’s feed shows videos based on interest, not followers, so a new account can reach thousands of people nearby with a single good video. Pew found about half of adults 18 to 29 use it daily, against 5% of adults 65 and older. Plenty of younger customers use it to search for food, things to do and services.</p>
<p>The ownership question that hung over the app for years is settled for now: the deal creating TikTok USDS Joint Venture LLC {SRC['ttdeal']}, with Oracle, Silver Lake and MGX holding 45% and ByteDance just under 20%. Ads kept running throughout.</p>
<p>Two practical barriers. Money: {SRC['ttbudget']} require a daily budget of more than $50 at the campaign level and more than $20 per ad group, so a serious test costs at least $1,500 a month. And content: TikTok rewards native, quick, slightly rough video. A polished TV spot cut to 30 seconds usually sinks. {SRC['ttform']} exist for lead generation, but we see more local wins from awareness and traffic campaigns paired with Spark Ads that boost your best organic posts.</p>
<!--fig:meta_tiktok-->"""),

            ("Which platform fits your industry?", f"""<p>A rough guide from what we see working across Greater Houston. Treat it as a starting hypothesis to test, not a rule.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Industry</th><th>Lead platform</th><th>Second</th><th>Why</th></tr></thead>
<tbody>
<tr><td>HVAC, plumbing, roofing, pest</td><td>Facebook</td><td>Instagram</td><td>Homeowner audience; offers and storm messaging; TikTok rarely earns the effort</td></tr>
<tr><td>Remodeling, pools, outdoor living</td><td>Instagram</td><td>Facebook</td><td>Visual projects; Facebook reaches the 35-to-64 buyers</td></tr>
<tr><td>Restaurants, bars, coffee</td><td>Instagram</td><td>TikTok</td><td>Food is visual and shareable; TikTok drives first visits from younger diners</td></tr>
<tr><td>Med spas, salons, lash, nails</td><td>Instagram</td><td>TikTok</td><td>Before-and-after storytelling and creator partnerships</td></tr>
<tr><td>Fitness, Pilates, yoga, martial arts</td><td>Instagram</td><td>Facebook</td><td>Community and class energy; Facebook reaches parents for kids’ programs</td></tr>
<tr><td>Dental, chiro, medical, therapy</td><td>Facebook</td><td>Instagram</td><td>Families and adults 30+; health rules limit tracking on every platform</td></tr>
<tr><td>Law, CPA, insurance, B2B</td><td>Facebook</td><td>LinkedIn</td><td>Retargeting and authority content; TikTok only with a natural on-camera person</td></tr>
<tr><td>Events, entertainment, retail</td><td>TikTok</td><td>Instagram</td><td>Discovery-driven purchases from younger buyers</td></tr>
</tbody></table></div>
<!--fig:split-->"""),

            ("Can you actually feed the platform?", f"""<p>This is the question owners skip, and it decides more than demographics do. Each platform has a content appetite. Facebook is happy with a photo and two sentences. Instagram wants decent visuals and Reels. TikTok wants frequent video that feels made for TikTok.</p>
<!--fig:capacity-->
<p>If you checked fewer than four, start with Meta and come back to TikTok when you have someone who enjoys filming. That person matters more than the budget. Hiring content help is an option, and our {L('/blog/social-media-management-cost-houston/', 'social media management cost guide')} lays out what that runs in Houston. Creator partnerships are another route; see {L('/blog/ugc-vs-influencers-creator-content/', 'UGC vs. influencers')}.</p>"""),

            ("How to choose in four questions", f"""<!--fig:choose-->
<p>Picture a pool builder in Magnolia and a dessert shop near Market Street. The pool builder sells to homeowners 35 and up, has gorgeous project photos and no interest in dancing on camera. Meta, with Instagram leading on creative. The dessert shop sells to teens, college students and young families, its product looks great in a 10-second clip, and an employee already posts on TikTok for fun. TikTok and Instagram, with Facebook for event promotion.</p>
<!--fig:radius-->
<p>Geography plays in too. A destination business (a venue, a unique restaurant, a specialty retailer) can pull from across the metro, which suits TikTok’s broader reach. A home service company with crews in Montgomery County needs tight targeting, which Meta handles better.</p>"""),

            ("How should you split organic posting and paid ads?", f"""<p>Organic posts and paid ads do different jobs on each platform, and owners often over-invest in the wrong one. Organic content builds credibility and gives people something to find when they check you out. Paid ads reach new people on demand. Here’s a realistic weekly cadence for a small local team, from our experience.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Platform</th><th>Organic cadence that’s enough</th><th>What paid does that organic can’t</th></tr></thead>
<tbody>
<tr><td>Facebook</td><td>2 to 3 posts a week, plus replies in local groups as yourself</td><td>Reach homeowners and parents in a tight radius with an offer</td></tr>
<tr><td>Instagram</td><td>2 Reels and a few Stories a week, a tidy grid</td><td>Put your best Reel in front of non-followers nearby</td></tr>
<tr><td>TikTok</td><td>3 to 5 short videos a week</td><td>Spark Ads to push a post that’s already working</td></tr>
</tbody></table></div>
<p>The cheapest paid test on any of the three is the same: take the organic post that already got the best response and put money behind it in a local radius. Proven content almost always beats an ad made from scratch for the ad.</p>
<p>Hurricane season is a Houston-specific reason to keep Facebook active even if Instagram is your lead platform. When the power is out after a storm, people check Facebook pages and neighborhood groups for who’s open, who has generators and who can tarp a roof. A page that hasn’t posted since spring looks closed. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season marketing playbook')} covers what to post and when.</p>"""),

            ("What about Nextdoor, YouTube and LinkedIn?", f"""<p>They aren’t part of this comparison, but they come up in every conversation, so briefly.</p>
<p><b>YouTube</b> has the widest reach of all: Pew puts it at 84% of US adults. It’s strongest for video ads aimed at homeowners and for retargeting people who visited your site. Costs and setup are in our {L('/blog/youtube-ads-cost-local-business-houston/', 'YouTube ads guide')}.</p>
<p><b>Nextdoor</b> is hyperlocal by design, which sounds perfect for home services in master-planned communities like The Woodlands, Cinco Ranch or Bridgeland. Results vary a lot by neighborhood. We wrote up {L('/blog/is-nextdoor-advertising-worth-it/', 'whether Nextdoor advertising is worth it')}.</p>
<p><b>LinkedIn</b> is for B2B: energy services, industrial suppliers, commercial contractors and firms selling to companies along the Energy Corridor or in the Woodlands business districts. It’s expensive per click and rarely right for consumer businesses. See our {L('/blog/linkedin-ads-b2b-houston/', 'LinkedIn ads guide for Houston')}.</p>"""),

            ("Common mistakes when choosing a platform", f"""<p>The mistakes we see repeat across industries.</p>
<p>Choosing by the owner’s own habits. If you love TikTok but your customers are 55-year-old homeowners in Kingwood, your taste isn’t the target. The reverse happens too: owners who don’t use Instagram skip it even though their customers live there.</p>
<p>Copying a competitor’s platform without knowing whether it works for them. A busy Instagram account in your category tells you they post. It doesn’t tell you it brings in customers.</p>
<p>Posting the same content everywhere. A horizontal Facebook video cross-posted to TikTok looks like an ad from 2015. Film vertical, then trim it per platform.</p>
<p>Quitting after a month. Organic reach builds slowly on Facebook and Instagram, and TikTok can take dozens of videos before one hits. Give a platform at least 90 days of steady effort before deciding.</p>"""),

            ("What should you measure on each platform?", f"""<p>Likes, views and followers tell you whether content resonates. They don’t tell you whether it pays. Measure the same business outcomes everywhere: calls, form fills, bookings, orders, store visits you can attribute through offer codes. Use separate tracked numbers or links per platform so you can compare.</p>
<p>Expect TikTok to look worse on last-click reports and better on “how did you hear about us?” Video discovery tends to send people to Google or Instagram to check you out before they act. Ask every new customer that question and write down the answer. It’s the cheapest attribution tool there is.</p>
<p>Whichever platforms you choose, set up {L(P3, 'retargeting')} so the people who watched or clicked see you again. That’s where much of social’s payoff shows up.</p>
<p>Not sure where to put your social budget? Our {L('/services/paid-social-advertising/', 'paid social team')} in The Woodlands runs Meta and TikTok for businesses across Greater Houston. <a href="/contact/">Get in touch</a>, tell us about your customers and goals, and a senior strategist will lay out a custom plan.</p>"""),
        ],
        "faq": [
            ("Should a small business in Houston be on Facebook, Instagram and TikTok all at once?",
             "Usually not at first. Most small businesses in Houston do better being consistent on one or two platforms than thin on three. Facebook and Instagram can be run together because they share one ad account and similar content. Add TikTok once you can post short video regularly and have budget for its ad minimums of more than $50 a day per campaign. Spreading too thin is the most common mistake."),
            ("Is Facebook still worth it for businesses in The Woodlands in 2026?",
             "Yes for most. Pew's 2025 survey found 71% of US adults use Facebook and about half visit daily, with the highest use among adults 30 to 49. That's the core buyer for home services, healthcare, family services and remodeling in The Woodlands. Organic reach for business pages is low, so treat Facebook as an ad platform plus a credibility check, and take part in local groups as yourself."),
            ("Is TikTok advertising more expensive than Facebook advertising?",
             "TikTok has higher minimums: more than $50 a day per campaign and more than $20 per ad group, so a real test costs about $1,500 a month or more. Per-view costs can be low, but local lead campaigns often cost more per qualified lead than on Meta in our experience. TikTok tends to pay off through awareness and discovery for visual businesses aimed at people under 40."),
            ("Do I need separate ads for Facebook and Instagram?",
             "No. One Meta Ads Manager campaign can run on Facebook, Instagram, Messenger and Threads, and Advantage+ placements shifts budget to wherever results are cheapest. You should still upload vertical versions of your creative so Reels and Stories look right. Check the placement breakdown after a few weeks, and only split them out if one placement is clearly wasting money on low-quality leads."),
            ("Which social media platform is best for a restaurant in Houston?",
             "Instagram is usually the base for Houston restaurants, because diners check photos and Reels before visiting. TikTok is a strong second if you can post short videos of food, events and staff, especially for younger diners. Facebook still matters for events, local groups and reaching families and older regulars. Most restaurants run Meta ads on Facebook and Instagram together and test TikTok during launches or busy seasons."),
        ],
        "figures": {
            "usage": {
                "type": "bars",
                "title": "Share of US adults who use each platform",
                "sub": "Pew Research Center survey, February to June 2025",
                "items": [["YouTube", 84, "84%"], ["Facebook", 71, "71%"], ["Instagram", 50, "50%"], ["TikTok", 37, "37%"]],
                "highlight": [1],
                "note": "Source: Pew Research Center, Americans’ Social Media Use 2025",
                "alt": "Bar chart of Facebook, Instagram, TikTok and YouTube usage among US adults for local businesses in Houston and The Woodlands",
                "caption": f"Data from {SRC['pew']}. YouTube is shown for context; see our {L('/blog/youtube-ads-cost-local-business-houston/', 'YouTube ads guide')}.",
            },
            "daily": {
                "type": "stats",
                "title": "Who shows up every day",
                "stats": [["~50%", "of US adults visit Facebook daily"], ["58%", "of adults 30 to 49 visit Facebook daily"], ["24%", "of US adults use TikTok daily"], ["5%", "of adults 65+ use TikTok daily"]],
                "note": "Source: Pew Research Center, frequency survey February 24 to March 2, 2025",
                "alt": "Stats on daily use of Facebook and TikTok by age, relevant to local businesses in Houston and The Woodlands",
                "caption": "Daily habits matter for local ads: the more often people open the app, the cheaper it is to reach them repeatedly.",
            },
            "meta_tiktok": {
                "type": "compare",
                "title": "Advertising on Meta vs. TikTok",
                "left": {"title": "TikTok ads", "items": ["Over $50 a day per campaign minimum", "Wide reach, looser local targeting", "Needs steady native video", "Strong for discovery and launches", "Lead forms work, quality varies"]},
                "right": {"title": "Meta ads (Facebook + Instagram)", "items": ["Low daily minimums", "Tight radius and town targeting", "Photos, carousels and video all work", "Strong for offers, leads and retargeting", "One account covers four apps"]},
                "alt": "Comparison of TikTok ads and Meta ads on Facebook and Instagram for small businesses in Houston and The Woodlands",
                "caption": "For most local service businesses Meta is the default; TikTok earns a test when video comes easily.",
            },
            "split": {
                "type": "columns",
                "title": "How we might split a $3,000 social budget",
                "sub": "Share going to TikTok by business type (rest on Meta)",
                "labels": ["Home services", "Dental", "Remodeling", "Fitness", "Med spa", "Restaurant", "Events"],
                "values": [0, 0, 10, 20, 30, 35, 50],
                "highlight": [5, 6],
                "y_label": "% to TikTok",
                "note": "Illustrative example based on our experience. TikTok needs about $1,500 a month to test properly.",
                "alt": "Column chart of how a Houston or The Woodlands business might split social ad budget between Meta and TikTok by industry",
                "caption": "Zero is a valid answer. A thin TikTok test teaches you little.",
            },
            "capacity": {
                "type": "checklist",
                "title": "Are you ready for TikTok?",
                "sub": "Check what’s true for your business today",
                "items": ["Someone on the team likes being on camera", "You can film 2 to 3 short videos a week", "Your product or service is visual or fun to watch", "Many customers are under 40", "You can spend at least $1,500 a month on ads", "You can reply to comments within a day", "You’re fine with casual, imperfect video", "You have something to show, not just say"],
                "alt": "Checklist to decide if a local business in Houston or The Woodlands is ready for TikTok",
                "caption": "Fewer than four checks? Build on Facebook and Instagram first.",
            },
            "choose": {
                "type": "steps",
                "title": "Pick your platform in four questions",
                "steps": [["Who buys?", "Under 35 points to Instagram and TikTok. 35 to 64 points to Facebook and Instagram."], ["What can you show?", "Visual, fun or surprising work suits Reels and TikTok. Offers and services suit Facebook."], ["What can you keep up?", "Weekly video is the price of TikTok. Photos and short clips work on Meta."], ["How local are you?", "Tight service areas favor Meta. Destination businesses can use TikTok’s broader reach."]],
                "alt": "Four questions to choose between Facebook, Instagram and TikTok for a local business in Houston or The Woodlands",
                "caption": "Answer honestly; most businesses land on Meta first.",
            },
            "radius": {
                "type": "map",
                "title": "Destination vs. service-area businesses",
                "sub": "A dessert shop near Market Street can pull from far wider than a pool builder’s crews travel",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Kingwood", "Cypress", "Humble", "Houston"],
                "note": "Illustrative example. Service-area businesses should target where they can actually work.",
                "alt": "Map of Greater Houston showing a wide destination audience around The Woodlands versus a tight service area",
                "caption": "The wider your natural draw, the better TikTok’s broad delivery fits.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: retargeting
    {
        "slug": "retargeting-explained",
        "date": "2025-09-04",
        "modified": "2026-11-28",
        "title": "Retargeting Explained: How to Turn Website Visitors Into Customers (Houston Guide)",
        "seo_title": "Retargeting Explained: Turn Visitors Into Customers",
        "desc": "What retargeting is, how it works on Meta and Google, how long to follow visitors, what to spend and the rules that limit it, for Houston businesses.",
        "category": "Paid ads",
        "icons": ["Meta", "Google Ads", "Google Analytics"],
        "art": "b6",
        "hero": "filter",
        "hero_alt": "Illustration of a filter for a guide to retargeting ads for businesses in Houston and The Woodlands",
        "related": ["geo-fencing-ads-target-customers-nearby", "landing-pages-101", "clicks-to-customers-conversion-funnel"],
        "sections": [
            (None, f"""<p>8.18%. That’s the median conversion rate for Google search ads in {SRC['gads']}. Flip it around and roughly 92 of every 100 people who click a paid search ad leave without calling or filling out a form. On social traffic and organic visits, the share that leaves is usually higher.</p>
<p>Most of them aren’t gone for good. They were comparing, waiting for payday, checking with a spouse, or got distracted by a kid in the back seat on the Grand Parkway. Retargeting is how you get a second chance at them.</p>
<p><b>Short answer:</b> retargeting (also called remarketing) shows ads to people who already visited your website, watched your video or engaged with your social pages. A small tracking tag adds visitors to an audience list, and platforms like Meta and Google show them your ads later. It usually costs less per result than cold ads because the audience already knows you.</p>"""),

            ("How does retargeting work?", f"""<!--fig:how-->
<p>The mechanics are simpler than the jargon. Your site carries tags from the ad platforms: the Meta pixel, the Google tag, maybe TikTok’s pixel. When someone visits, the tag reports it, and the platform adds that person to an audience you defined, such as “visited any page in the last 30 days” or “viewed the financing page but didn’t submit a form.”</p>
<p>You then point a campaign at that audience. The ads only show to people on the list, wherever that platform serves ads: Facebook and Instagram feeds, YouTube, Gmail, sites in Google’s display network, TikTok.</p>
<p>Audiences don’t need a website at all. Meta can build them from people who watched 50% of a video, messaged your page or opened an instant form. Google can build them from YouTube viewers. And you can upload customer lists, which matters for the exclusions we’ll get to.</p>"""),

            ("Retargeting vs. remarketing vs. geofencing", f"""<p>Three terms that get mixed up in sales pitches.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Term</th><th>Who sees the ad</th><th>Based on</th><th>Example</th></tr></thead>
<tbody>
<tr><td>Retargeting</td><td>People who interacted with you</td><td>Site visits, video views, page engagement</td><td>Someone priced a fence on your site, sees your fence ad on Instagram</td></tr>
<tr><td>Remarketing</td><td>Same idea; Google’s word for it (and email marketers’ word for win-back emails)</td><td>Your data segments in Google Ads, or your email list</td><td>A YouTube ad to people who visited your service pages</td></tr>
<tr><td>Geofencing</td><td>People in or recently in a place</td><td>Phone location</td><td>Ads to people who attended a home show at NRG Park</td></tr>
</tbody></table></div>
<p>Geofencing finds new people by where they’ve been. Retargeting re-reaches people by what they did with you. Our {L('/blog/geo-fencing-ads-target-customers-nearby/', 'geofencing guide')} covers the first in detail.</p>"""),

            ("Where can a Houston business retarget, and for how long?", f"""<p>Each platform keeps visitors on a list for a period you set, up to a limit.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Platform</th><th>Where the ads show</th><th>How long people stay on the list</th><th>Minimum to serve</th></tr></thead>
<tbody>
<tr><td>Meta</td><td>Facebook, Instagram, Messenger, Threads, Audience Network</td><td>Up to 180 days for website visitors; up to 730 days for purchase-based audiences since May 2026</td><td>Meta doesn’t publish a number; tiny lists struggle to deliver</td></tr>
<tr><td>Google Ads</td><td>Display network, YouTube, Gmail, and Search (bid adjustments on past visitors)</td><td>Up to 540 days; default 30</td><td>100 active users in the last 30 days</td></tr>
<tr><td>TikTok</td><td>TikTok feed</td><td>Set per audience</td><td>Needs a meaningful list, plus TikTok’s daily budget minimums</td></tr>
</tbody></table></div>
<!--fig:limits-->
<p>The Meta limits come from {SRC['wca']}, which caps retention at 180 days, and an update covered by Jon Loomer that raised the cap to {SRC['p730']}. Google’s numbers are on {SRC['gseg']}, which also notes new lists can take 48 to 72 hours to fill.</p>
<p>The 100-user minimum is why retargeting isn’t for everyone. A brand-new site getting 300 visits a month may barely qualify. If that’s you, spend on getting traffic first. Our {L('/blog/small-business-guide-google-ads-2026/', 'Google Ads guide for small businesses')} is a reasonable place to start.</p>"""),

            ("How long should a retargeting window be?", f"""<p>Match it to how long your customers take to decide. Someone looking for a lunch spot decides today. Someone choosing a pool builder may take four months and three spouse conversations.</p>
<!--fig:windows-->
<p>Longer isn’t automatically better. A 180-day window for a restaurant means paying to remind people who already forgot why they visited, or who live in Dallas and read your menu once. Shorter windows also make frequency easier to control, because the list stays smaller.</p>
<p>For businesses with long cycles, we like to split the window: days 1 to 7 get the direct offer, days 8 to 30 get reviews and project photos, days 31 to 90 get a lighter seasonal reminder at a lower budget.</p>"""),

            ("What should retargeting ads say?", f"""<p>The person has already met you, so skip the introduction. Answer the reason they didn’t act. Price worries get financing or a price range. Trust worries get reviews and photos of real work. Timing worries get a reason to act now.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Window</th><th>Job of the ad</th><th>Sample copy (a fence company in Cypress)</th></tr></thead>
<tbody>
<tr><td>Days 1 to 7</td><td>Remove the friction</td><td>“Still thinking about that fence? Send us your address and we’ll text a price range today. Most Cypress quotes take about 10 minutes.”</td></tr>
<tr><td>Days 8 to 30</td><td>Build trust</td><td>“412 Google reviews from Cypress, Katy and Tomball homeowners. Here’s a cedar job we finished on Barker Cypress last month.”</td></tr>
<tr><td>Days 31 to 90</td><td>Give a reason to act now</td><td>“Spring installs are booking out. Lock in a March slot with a deposit by February 15.”</td></tr>
</tbody></table></div>
<p>(The review count and dates in that example are made up. Use your own.) Then send each click to a page that matches the ad, not your homepage. If the ad talks about cedar fences in Cypress, the page should too. Our {L('/blog/landing-pages-101/', 'landing pages guide')} and {L('/blog/power-of-local-landing-pages/', 'local landing pages post')} cover how to build those.</p>"""),

            ("How to set up a retargeting audience on Meta and Google", f"""<p>On Meta, open Ads Manager, go to <i>Audiences</i>, click <i>Create audience</i>, then <i>Custom audience</i>, then <i>Website</i>. Pick your pixel, choose “All website visitors” or “People who visited specific web pages,” set the retention in days and name it clearly (“Web – service pages – 30d”). Build a second one for people who reached your thank-you page; that’s your exclusion list. Make video and page-engagement audiences the same way by choosing those sources instead of Website.</p>
<p>On Google Ads, the path is <i>Tools</i>, then <i>Shared library</i>, then <i>Audience manager</i>, then <i>Your data segments</i>. Add a website visitors segment, set the pages and the membership duration, and attach it to a Display, Demand Gen or YouTube campaign as targeting, or to a Search campaign as an observation with a higher bid. Remember lists take up to three days to fill, so build them the week before you need them.</p>
<p>If your site runs on Squarespace, Wix, Shopify or WordPress, each has a built-in field or plugin for the Meta pixel and Google tag, so you rarely need a developer for this part.</p>"""),

            ("Frequency, exclusions and not being creepy", f"""<p>Retargeting has a reputation problem, and most of it is earned. The pair of boots that follows you for six weeks after you bought them is a settings failure, not a law of nature.</p>
<!--fig:respect-->
<p>The single biggest waste we see is advertising to people who already bought. Exclude converters by building an audience of people who reached your thank-you page or booking confirmation, and upload your customer list monthly as an exclusion. Exclude employees too. In a 20-person company, staff visiting the site daily can make up a real slice of a small retargeting list.</p>
<p>Frequency tells you whether you’ve crossed from reminder to nuisance. On Meta, check frequency per week in the reporting columns. For a small local list, three to six impressions a week per person is plenty in our experience. If it creeps to 10 or more, cut the budget or widen the window. On Google, you can set frequency caps on Display and video campaigns.</p>"""),

            ("Keep the list inside your service area", f"""<p>A Houston-specific trap: your website gets visitors from everywhere. Blog posts, a viral Reel, people researching a move from Ohio. Retargeting all of them spends money on people you can’t serve.</p>
<!--fig:area-->
<p>The fix is to add location to the retargeting ad set or campaign, so the ad only shows to list members who live in your actual service area. On Meta, combine the website audience with a location setting. On Google Ads, campaign location targeting does the same job. It also helps after hurricanes and big storms, when your site traffic spikes from everywhere and you only want to follow up with people in the ZIP codes you can reach.</p>"""),

            ("Rules that limit retargeting: health, housing and Texas privacy law", f"""<p>Retargeting is restricted in more businesses than owners realize. The short version, from the platforms’ own rules:</p>
<!--fig:rules-->
<p><b>Health on Google.</b> {SRC['gpers']} lists health among its sensitive interest categories. If you promote health products or services, you can’t use your data segments (remarketing), Customer Match or lookalike segments. That covers far more than hospitals, so check before you build lists for a dental, chiropractic or therapy practice.</p>
<p><b>Health on Meta.</b> Meta rolled out {SRC['health']} affecting health and wellness advertisers: custom URL parameters may be stripped, and optimizing for lower-funnel events like purchases can be blocked. Some audiences shrink or stop working. Our {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing post')} covers what Houston clinics can still do.</p>
<p><b>Housing, credit and jobs on Meta.</b> The special ad category rules require broader targeting and rule out lookalikes. Custom audiences are allowed, but Meta requires that they don’t discriminate.</p>
<p><b>Texas privacy law.</b> Under {SRC['tdpsa']}, in effect since July 1, 2024, Texans can opt out of having their data processed for targeted advertising, and companies that use data for targeted ads must disclose it and explain how to opt out. Businesses that meet the SBA’s small business definition are generally exempt, though they still need consent to sell sensitive data. Either way, say in your privacy policy that you use advertising pixels. We’re marketers, not lawyers, so confirm your obligations with yours.</p>"""),

            ("Do cookies and iPhones still let retargeting work?", f"""<p>Mostly, with gaps. {SRC['cookies']} that Chrome would keep letting users choose whether to allow third-party cookies and retired most of its Privacy Sandbox technologies, so the long-predicted end of cookies in Chrome didn’t happen. Safari and Firefox already restrict third-party cookies, and Apple’s {SRC['att']} lets iPhone users block apps from tracking them across other companies’ apps and sites.</p>
<p>The practical effect: your lists are smaller than your real visitor count, and some conversions go unreported. Two fixes help. Send events server-side with Meta’s Conversions API and Google’s enhanced conversions, and build more audiences from on-platform behavior (video views, page engagement, instant form opens), which don’t depend on cookies at all. Our {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking setup guide')} covers the Google side.</p>"""),

            ("How much should a small business spend on retargeting?", f"""<p>Less than people think. A retargeting campaign can only spend as much as its audience can absorb before frequency gets silly. The math is easy enough to do on a napkin.</p>
<!--fig:budget-->
<p>In practice, local businesses we work with usually end up spending 10% to 20% of their paid media on retargeting. If yours is much higher, you’re probably hammering a small list. If it’s zero, you’re paying to bring visitors to your site once and letting them walk.</p>"""),

            ("Retargeting mistakes we see in Houston accounts", f"""<p>Sending every retargeted click to the homepage, which makes the visitor start over. Running one generic ad for every visitor, whether they read a blog post or got halfway through a booking form. Leaving out the people who called instead of filling out a form; if calls aren’t tracked, they get treated as non-converters and keep seeing ads. And never checking the audience size, so a campaign meant to retarget silently runs to nobody because the list is under the minimum.</p>
<p>One more, specific to service businesses: forgetting that a phone call is the conversion. Track calls from the site with a tracking number so callers can be excluded too.</p>"""),

            ("Is retargeting worth it for a small business?", f"""<p>Yes, if three things are true: your site gets at least a few hundred visits a month from your service area, the page people land on can close the deal, and you’re already paying to bring traffic in. Retargeting makes good marketing work harder. It can’t rescue a site that loads slowly on a phone or an offer nobody wants.</p>
<p>If you’re running Meta ads, start with our {L(P1, 'guide to Facebook and Instagram ads for local businesses')}. If you’re still choosing platforms, see {L(P2, 'Facebook vs. Instagram vs. TikTok')}. And if you’d like a senior strategist to build a custom plan that ties retargeting into your {L('/services/search-marketing/', 'search')} and {L('/services/paid-social-advertising/', 'paid social')} campaigns, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much does retargeting cost for a small business in Houston?",
             "Retargeting budgets are capped by audience size. A Houston business with 2,000 monthly visitors from its service area typically needs only a few hundred dollars a month to show each visitor several ads a week. In our experience, local businesses spend about 10% to 20% of their paid media on retargeting. Costs per impression are similar to other Meta or Google ads, but results per dollar are usually better."),
            ("How many website visitors do I need for retargeting to work?",
             "Google Ads needs at least 100 active users in the last 30 days before a remarketing list will serve on Search, Display or YouTube. Meta doesn't publish a minimum, but very small lists struggle to deliver. As a rule of thumb, a few hundred monthly visitors from your service area is where retargeting starts to make sense. Below that, spend on getting traffic first."),
            ("Can dentists and medical practices in The Woodlands use retargeting?",
             "Often not in the usual way. Google's personalized advertising policy bars health advertisers from using website remarketing lists, Customer Match and lookalikes. Meta restricts health and wellness advertisers' data and lower-funnel optimization. Practices in The Woodlands can still reach people with location targeting, broad awareness ads, video and search ads, and should check HIPAA rules before installing any tracking pixel on patient-facing pages."),
            ("Is retargeting legal in Texas?",
             "Yes. The Texas Data Privacy and Security Act, in effect since July 1, 2024, lets consumers opt out of processing for targeted advertising and requires covered companies to disclose it and explain how to opt out. Businesses that meet the SBA small business definition are generally exempt, but still need consent to sell sensitive data. Disclose your ad pixels in your privacy policy and check with a lawyer for your specifics."),
            ("How do I stop retargeting ads from showing to people who already bought?",
             "Create an audience of people who reached your thank-you or booking confirmation page and exclude it from the retargeting campaign. Upload your customer list regularly as an exclusion too, and exclude employees. On Meta, add these under the audience exclusions in the ad set. On Google Ads, add the converter segment as an exclusion on the campaign or ad group so past buyers stop seeing the ads."),
        ],
        "figures": {
            "how": {
                "type": "steps",
                "title": "How retargeting works",
                "steps": [["Visit", "Someone in Spring visits your site from a Google ad or a Reel and leaves."], ["Tag", "The Meta pixel and Google tag record the visit and the pages viewed."], ["List", "The platforms add them to audiences you defined, like “viewed pricing, 30 days.”"], ["Ad", "Your retargeting ads show to that list on Facebook, Instagram, YouTube or Display."], ["Return", "They click back to a matching page and call, book or buy. Then they’re excluded."]],
                "alt": "Five steps showing how retargeting ads work for a local business in Houston and The Woodlands",
                "caption": "The last step, excluding converters, is the one most accounts skip.",
            },
            "limits": {
                "type": "stats",
                "title": "Retargeting limits to know",
                "stats": [["180", "days max for Meta website audiences"], ["730", "days for Meta purchase audiences"], ["540", "days max for Google Ads lists"], ["100", "active users for a Google list to serve"]],
                "note": "Sources: Meta for Developers, Jon Loomer, Google Ads Help",
                "alt": "Stats on retargeting audience limits on Meta and Google Ads for businesses in Houston and The Woodlands",
                "caption": f"Google’s limits are on {SRC['gseg']}.",
            },
            "windows": {
                "type": "columns",
                "title": "Suggested retargeting windows by business type",
                "sub": "Days a visitor stays on the main retargeting list",
                "labels": ["Restaurant", "Salon", "HVAC repair", "Dental", "Remodel", "Pool build"],
                "values": [7, 14, 21, 45, 90, 100],
                "highlight": [4, 5],
                "y_label": "Days (0 to 100)",
                "note": "Illustrative example based on our experience. Pool builds often run past 100 days; match your own sales cycle.",
                "alt": "Column chart of suggested retargeting windows by business type for local businesses in Houston and The Woodlands",
                "caption": "Longer decisions deserve longer windows, with lighter spend in the later days.",
            },
            "respect": {
                "type": "checklist",
                "title": "Retargeting without annoying people",
                "sub": "Set these up before launch",
                "items": ["Exclude people who reached your thank-you page", "Upload and exclude your customer list monthly", "Exclude employees and your own office", "Keep weekly frequency around 3 to 6", "Rotate creative every few weeks", "Limit to your real service area", "Match the ad to the page they viewed", "Disclose ad pixels in your privacy policy"],
                "alt": "Checklist for respectful retargeting ads for local businesses in The Woodlands and Houston",
                "caption": "Most retargeting complaints trace back to the first two items.",
            },
            "area": {
                "type": "map",
                "title": "Retarget only where you can serve",
                "sub": "Example: a fence company based in Cypress",
                "highlight": ["Cypress", "Katy", "Tomball", "Fulshear", "Spring"],
                "note": "Illustrative example. Visitors outside these areas stay on the list but never see the ads.",
                "alt": "Map of a retargeting service area around Cypress, Katy, Tomball and Fulshear in Greater Houston",
                "caption": "Adding location to a retargeting campaign stops spend on out-of-town blog readers.",
            },
            "rules": {
                "type": "compare",
                "title": "Where retargeting is open vs. restricted",
                "left": {"title": "Restricted or limited", "items": ["Health on Google: no remarketing lists", "Health and wellness on Meta: data limits", "Housing, credit, jobs on Meta: broad targeting", "Texans can opt out of targeted ads", "Safari and iPhone tracking limits"]},
                "right": {"title": "Generally open", "items": ["Home services: HVAC, roofing, fencing", "Restaurants, retail and events", "Fitness and studios (check wellness rules)", "Professional and B2B services", "Video and page-engagement audiences"]},
                "alt": "Comparison of businesses where retargeting is open versus restricted for Houston and The Woodlands advertisers",
                "caption": "Check the platform rules for your category before building lists.",
            },
            "budget": {
                "type": "funnel",
                "title": "Napkin math for a retargeting budget",
                "stages": [["2,000 monthly visitors in area", "2,000"], ["About 60% reachable on Meta", "1,200"], ["5 impressions a week each", "~26K/mo"], ["At about $12 per 1,000", "~$310/mo"]],
                "note": "Illustrative example. Match rates and costs per 1,000 impressions vary by audience and season.",
                "alt": "Funnel showing how to estimate a retargeting budget for a small business in Houston and The Woodlands",
                "caption": "Retargeting budgets are set by list size. Spend beyond that only raises frequency.",
            },
        },
    },
]
